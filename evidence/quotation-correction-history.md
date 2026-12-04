# Reopen a saved NAWA quotation correction

**Run date** 4 December 2026, Asia/Dubai. Playwright drove Chrome on Windows against the [public Render demo](https://nawa-document-intelligence-demo.onrender.com/). The test used the bundled Arabic quotation and two successive fresh browser contexts with the same seeded analyst role.

1. Upload the [Arabic sample](https://nawa-document-intelligence-demo.onrender.com/samples/scanned-quotation-ar.pdf) as a synthetic quotation. Wait for OCR and open **Extract from source** in an unsaved procurement form.
2. Confirm the original source hash and the blank tax and validity fields. Enter **5.00%** and **2027-12-31**, add a reason, and apply the draft. The save returned HTTP 201.
3. Close that session. In a fresh browser context, sign in again, open the document under **Documents**, and choose **Extraction history**. The saved reason, both corrected values, and source version 1 appeared. The history API returned the same review record and confirmed that the version 1 SHA-256 matched the original bundled PDF.

**Capability 6 — working end to end in the tested public demo scope.** The previous review classified it as partly implemented because it lacked a fresh-session check. This follow-up verified reopening one correction and confirming its source revision. The procurement form stayed unsubmitted. Restart durability and edits to a saved correction were outside this run. [Archived 38-item review](https://github.com/shah-hussain-bangash/ai-testing-prompts/blob/main/projects/nawa-document-intelligence/dashboard-capability-review.md)
