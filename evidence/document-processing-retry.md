# NAWA document processing failure and retry

**Run date** 4 December 2026, Asia/Dubai. Playwright drove Chrome on Windows against a disposable portal v0.6.6 install with PostgreSQL, a separate worker, and Docker Compose 5.6.0. The test used the bundled synthetic English quotation. The public Render demo was outside this run.

| Step | Observed result |
| --- | --- |
| Upload with the worker stopped | Intake returned HTTP 202. The source viewer showed **Queued** and web readiness remained healthy. |
| Start the worker while the test original is temporarily unavailable | The parser failed on its first attempt. The viewer updated to **Failed**, displayed **No extracted text available**, and offered **Retry processing**. |
| Restore the exact original and click **Retry processing** | The endpoint returned HTTP 202. With the worker temporarily stopped, reopening the viewer showed **Queued**. |
| Start the worker again | The viewer updated to **Ready** and displayed OCR text. The source stayed at version 1. Downloaded bytes matched the original SHA-256. |

### Reproduce in a disposable environment

Create a fresh, separate-worker Compose project. Keep the web and API services running and leave its worker stopped. Sign in as the seeded analyst and upload the bundled English sample. Move only that new synthetic original out of its expected path in the disposable evidence volume, keeping the bytes available to restore. Start the worker and confirm the failed state in the source viewer. Restore the original to the same path, stop the worker, click **Retry processing**, then restart the worker. Verify the final status, OCR page, version, and original hash.

**Capability 3 — working end to end for the tested local retry workflow.** This checks the browser status changes and the analyst retry action after one real parser failure. The interface offers a generic failure message. Detailed parser diagnostics, other failure modes, and this workflow on the public preview were outside the test. [Archived 38-item review](https://github.com/shah-hussain-bangash/ai-testing-prompts/blob/main/projects/nawa-document-intelligence/dashboard-capability-review.md)

### Local images

- API `sha256:917b668fb72f56c6da7f463041ee2863f595c4b3ad374ab9b09dc3d789430b8b`
- Worker `sha256:1d5ce42902b7998b64bceb9c9db96b43a71011a3c020e4d82d461ca918da674e`
- Web `sha256:25524f545eaac15e5773ccb405438d0ac483f344dd263f02b5dd0abce1f03c74`
