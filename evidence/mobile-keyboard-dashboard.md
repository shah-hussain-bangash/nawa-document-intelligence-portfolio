# NAWA dashboard narrow-screen and keyboard checks

**Run date** 4 December 2026, Asia/Dubai. Playwright drove Chrome on Windows against the [public NAWA demo](https://nawa-document-intelligence-demo.onrender.com/) with the seeded analyst role. The layout checks used 320 and 390 CSS-pixel desktop browser viewports. Keyboard navigation was tested at 390 CSS pixels.

| Check | English | Arabic |
| --- | --- | --- |
| 320 and 390 CSS-pixel layout | All 38 register entries rendered. The document, register, and rows showed no horizontal overflow at either width. | Same results. The page reported language Arabic and right-to-left direction. |
| Skip to content | The first Tab reached the visible skip link. Enter moved focus to the main region. | Same keyboard behavior before switching the dashboard to Arabic. |
| Register search | `currency and vat` returned one item. The search had a solid 3 px keyboard focus outline, and the status region reported **1 of 38 items**. | `العملة والضريبة` returned one item. The search had the same focus outline, and the status region reported **1 من ٣٨ بنداً**. |
| Follow the result's section link | Tab reached the visible related-area link. Enter opened Procurement. | Tab and Enter opened the same route from the Arabic register. |

### Earlier keyboard navigation gap

The search field took 27 Tab presses after using the main-content skip link in English. In the Arabic run it took 29 after using the header language switch. These counts use different starting points. A direct jump to the capability register would reduce the number of steps in both views.

**Capability 34 remains partly implemented.** This run covers the live dashboard and its register in one browser. It checked status-region markup and text. It did not test spoken screen-reader announcements, real mobile devices, other browsers, or other portal routes. [Archived 38-item review](https://github.com/shah-hussain-bangash/ai-testing-prompts/blob/main/projects/nawa-document-intelligence/dashboard-capability-review.md)

## Direct keyboard access to register search

**Verified 4 December 2026, Asia/Dubai.** The local Docker build and the public Render preview at `8bcc49fdbaf4c0b72edfd6b078905f5555735b24` passed a 390 CSS-pixel Chrome keyboard check.

- **Skip to content** remains the first dashboard skip link. **Skip to capability search** is the next tab stop. Pressing Enter focuses the register search and brings it into view.
- The Arabic link, **انتقل إلى بحث سجل القدرات**, behaved the same way after switching the dashboard language. Both languages could type directly into the focused field and filter the 38 items to one expected result.
- The Documents route kept its standard navigation without the dashboard-only link. The public sign-in regression check also passed.

This closes the long tab sequence for the tested dashboard. It does not extend the earlier evidence to spoken screen-reader output or physical mobile devices.
