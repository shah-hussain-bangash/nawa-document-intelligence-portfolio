"""Local, vendor-neutral NAWA ECM workflow using synthetic text quotations."""

from contextlib import contextmanager
from dataclasses import dataclass
from decimal import Decimal
import hashlib
import re
import sqlite3
import unicodedata


@dataclass(frozen=True)
class Actor:
    role: str
    workspace: str


ACTORS = {
    "analyst": Actor("submit", "procurement"),
    "reviewer": Actor("review", "procurement"),
    "buyer": Actor("read", "procurement"),
    "other-buyer": Actor("read", "operations"),
}
LABELS = {
    "supplier": {"supplier", "المورد"},
    "reference": {"quotation", "عرض السعر"},
    "total": {"total", "الإجمالي"},
}
AED_AMOUNT = re.compile(r"^AED\s+([0-9]+(?:\.[0-9]{1,2})?)$", re.IGNORECASE)
SAFE_ID = re.compile(r"^[A-Z0-9-]{1,40}$")


class AccessDenied(Exception):
    pass


class ReviewRequired(Exception):
    pass


def labeled_values(text, field):
    for line, raw in enumerate(text.splitlines(), 1):
        label, separator, value = raw.partition(":")
        if separator and label.strip().casefold() in LABELS[field]:
            yield line, value.strip()


def total_candidates(text):
    candidates = {}
    for line, value in labeled_values(text, "total"):
        value = unicodedata.normalize("NFKC", value).replace("٫", ".")
        value = "".join(str(unicodedata.decimal(c)) if c.isdecimal() else c for c in value)
        match = AED_AMOUNT.fullmatch(value)
        if match:
            candidates[line] = format(Decimal(match.group(1)), ".2f")
    return candidates


def single_field(text, field):
    values = [value for _, value in labeled_values(text, field) if value]
    if len(values) != 1:
        raise ValueError(f"Supply exactly one {field} field.")
    return values[0]


class Workspace:
    def __init__(self, database):
        self.database = str(database)
        with self.connect() as db:
            db.executescript("""
                CREATE TABLE IF NOT EXISTS versions (
                    workspace TEXT NOT NULL,
                    reference TEXT NOT NULL,
                    version INTEGER NOT NULL,
                    source_sha TEXT NOT NULL,
                    source_text TEXT NOT NULL,
                    supplier TEXT NOT NULL,
                    uploader TEXT NOT NULL,
                    status TEXT NOT NULL CHECK (status IN ('pending','published','superseded')),
                    accepted_line INTEGER,
                    accepted_total TEXT,
                    PRIMARY KEY (workspace, reference, version),
                    UNIQUE (workspace, reference, source_sha)
                );
                CREATE UNIQUE INDEX IF NOT EXISTS one_publication
                    ON versions (workspace, reference) WHERE status = 'published';
                CREATE TABLE IF NOT EXISTS audit (
                    event_id INTEGER PRIMARY KEY,
                    workspace TEXT NOT NULL,
                    reference TEXT NOT NULL,
                    version INTEGER NOT NULL,
                    action TEXT NOT NULL,
                    actor TEXT NOT NULL,
                    source_sha TEXT NOT NULL,
                    detail TEXT NOT NULL,
                    recorded_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                );
                CREATE TRIGGER IF NOT EXISTS append_only_update BEFORE UPDATE ON audit
                    BEGIN SELECT RAISE(ABORT, 'audit is append-only'); END;
                CREATE TRIGGER IF NOT EXISTS append_only_delete BEFORE DELETE ON audit
                    BEGIN SELECT RAISE(ABORT, 'audit is append-only'); END;
            """)

    @contextmanager
    def connect(self, write=False):
        db = sqlite3.connect(self.database)
        db.row_factory = sqlite3.Row
        try:
            with db:
                if write:
                    db.execute("BEGIN IMMEDIATE")
                yield db
        finally:
            db.close()

    @staticmethod
    def actor(name, role):
        actor = ACTORS.get(name)
        if actor is None or actor.role != role:
            raise AccessDenied("This action is unavailable to the current role.")
        return actor

    @staticmethod
    def event(db, workspace, reference, version, action, actor, source_sha, detail=""):
        db.execute(
            """INSERT INTO audit (workspace, reference, version, action, actor, source_sha, detail)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (workspace, reference, version, action, actor, source_sha, detail),
        )

    def ingest(self, actor_name, source):
        actor = self.actor(actor_name, "submit")
        if not 1 <= len(source) <= 32_768:
            raise ValueError("Quotation must contain 1 to 32,768 UTF-8 bytes.")
        text = source.decode("utf-8")
        supplier = single_field(text, "supplier")
        reference = single_field(text, "reference")
        if not SAFE_ID.fullmatch(reference):
            raise ValueError("Use an uppercase quotation reference with letters, digits or hyphens.")
        source_sha = hashlib.sha256(source).hexdigest()
        with self.connect(write=True) as db:
            prior = db.execute(
                "SELECT version FROM versions WHERE workspace=? AND reference=? AND source_sha=?",
                (actor.workspace, reference, source_sha),
            ).fetchone()
            if prior is not None:
                return reference, prior["version"]
            version = db.execute(
                "SELECT COALESCE(MAX(version), 0)+1 FROM versions WHERE workspace=? AND reference=?",
                (actor.workspace, reference),
            ).fetchone()[0]
            db.execute(
                """INSERT INTO versions
                   (workspace, reference, version, source_sha, source_text, supplier, uploader, status)
                   VALUES (?, ?, ?, ?, ?, ?, ?, 'pending')""",
                (actor.workspace, reference, version, source_sha, text, supplier, actor_name),
            )
            self.event(db, actor.workspace, reference, version, "submitted", actor_name, source_sha)
        return reference, version

    def review(self, actor_name, reference, version):
        actor = self.actor(actor_name, "review")
        with self.connect() as db:
            row = self.get_version(db, actor, reference, version)
            return {
                "document_type": "supplier_quotation",
                "reference": row["reference"],
                "supplier": row["supplier"],
                "version": row["version"],
                "source_sha": row["source_sha"],
                "status": row["status"],
                "source_lines": row["source_text"].splitlines(),
                "total_candidates": total_candidates(row["source_text"]),
            }

    @staticmethod
    def get_version(db, actor, reference, version):
        row = db.execute(
            "SELECT * FROM versions WHERE workspace=? AND reference=? AND version=?",
            (actor.workspace, reference, version),
        ).fetchone()
        if row is None:
            raise AccessDenied("This quotation version is unavailable in the current workspace.")
        return row

    def approve(self, actor_name, reference, version, source_sha, *, line=None, reason):
        actor = self.actor(actor_name, "review")
        reason = reason.strip()
        if not 1 <= len(reason) <= 500:
            raise ValueError("Provide a review reason of 1 to 500 characters.")
        with self.connect(write=True) as db:
            row = self.get_version(db, actor, reference, version)
            if row["uploader"] == actor_name:
                raise AccessDenied("A separate reviewer must approve the quotation.")
            latest = db.execute(
                "SELECT MAX(version) FROM versions WHERE workspace=? AND reference=?",
                (actor.workspace, reference),
            ).fetchone()[0]
            if row["status"] != "pending" or version != latest or source_sha != row["source_sha"]:
                raise ReviewRequired("Review the latest pending revision and its source hash.")
            candidates = total_candidates(row["source_text"])
            if line is None and len(set(candidates.values())) == 1:
                line = next(iter(candidates))
            if line not in candidates:
                raise ReviewRequired("Choose a source line with a valid total before approval.")
            previous = db.execute(
                "SELECT version, source_sha FROM versions WHERE workspace=? AND reference=? AND status='published'",
                (actor.workspace, reference),
            ).fetchone()
            if previous is not None:
                db.execute(
                    "UPDATE versions SET status='superseded' WHERE workspace=? AND reference=? AND version=?",
                    (actor.workspace, reference, previous["version"]),
                )
                self.event(db, actor.workspace, reference, previous["version"],
                           "superseded", actor_name, previous["source_sha"])
            db.execute(
                """UPDATE versions SET status='published', accepted_line=?, accepted_total=?
                   WHERE workspace=? AND reference=? AND version=?""",
                (line, candidates[line], actor.workspace, reference, version),
            )
            self.event(db, actor.workspace, reference, version, "published",
                       actor_name, source_sha, f"line {line}: {reason}")

    def search(self, actor_name, query):
        actor = self.actor(actor_name, "read")
        query = query.strip().casefold()
        if not 1 <= len(query) <= 100:
            raise ValueError("Use a search term of 1 to 100 characters.")
        with self.connect() as db:
            rows = db.execute(
                """SELECT reference, supplier, version, source_sha, source_text, accepted_line
                   FROM versions WHERE workspace=? AND status='published'
                   ORDER BY reference""",
                (actor.workspace,),
            ).fetchall()
        results = []
        for row in rows:
            source_line = row["source_text"].splitlines()[row["accepted_line"] - 1]
            if any(query in value.casefold() for value in (row["reference"], row["supplier"], source_line)):
                results.append({
                    "reference": row["reference"],
                    "supplier": row["supplier"],
                    "version": row["version"],
                    "source_sha": row["source_sha"],
                    "line": row["accepted_line"],
                    "excerpt": source_line,
                })
        return results

    def audit(self, actor_name, reference):
        actor = self.actor(actor_name, "review")
        with self.connect() as db:
            rows = db.execute(
                """SELECT event_id, version, action, actor, source_sha, detail, recorded_at
                   FROM audit WHERE workspace=? AND reference=? ORDER BY event_id""",
                (actor.workspace, reference),
            ).fetchall()
        return [dict(row) for row in rows]
