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

## Accessibility tree follow-up

**Run date** 4 December 2026, Asia/Dubai. Playwright inspected the live preview at 390 CSS pixels in Chrome with standard colors and Edge with browser-emulated forced colors. Both browser checks used Chromium on Windows and were repeated in English and Arabic.

| Check | Observed result in both languages |
| --- | --- |
| Skip link and search | The accessibility tree exposed the translated link and the named searchbox. Activating the link moved focus to the searchbox. |
| Result-count semantics | The status node exposed a polite, atomic live region. The accessible result text updated when a query returned one match, when a query returned none, and when clearing restored 38. |
| Focus indicator | The focused searchbox retained a solid 3 px outline in both runs, including Edge forced-colors emulation. |
| Related-area labels | All five section links showed the same generic wording in each language. Their names should identify their section or destination for people scanning links out of context. |

This run measures browser accessibility semantics and simulated forced colors. It does not establish audible screen-reader announcements, pronunciation, or results with a non-Chromium engine. The earlier NVDA report used an older dashboard and a silent synthesizer.

## Named dashboard destinations

**Verified 4 December 2026, Asia/Dubai.** The local Docker build and the public Render preview at `5903a9f97cd2ae944a8b95cf4b10ed3d41a58df3` passed the link checks in Playwright with Chrome on Windows at 320 CSS pixels.

The five register links now show their destinations. Each accessible name includes its visible destination and the section heading, so the three links to Security center can be distinguished by their register section. English and Arabic use directional arrows that are hidden from the accessibility tree.

The browser exposed five distinct names and the expected paths in each language. The register rendered all 38 entries without horizontal overflow. Activating the search shortcut, entering the matching bilingual query, and pressing Tab then Enter opened Procurement in both languages. Audible announcements were outside this browser run.

## Portal source integration review

**Verified 4 December 2026, Asia/Dubai.** [Draft PR #18](https://github.com/shah-hussain-bangash/nawa-document-intelligence/pull/18) proposes the bilingual page search, dashboard search shortcut, and named destinations for the separate portal source branch at `4f40b8ba1216dbc7ff10245abef67d7041109148`. The reviewed diff contains three frontend files.

A local Docker frontend build and isolated Compose rehearsal passed. The portal exposed its existing **Enter workspace** sign-in and normal demo authentication configuration. The browser checks verified the shortcut, search by English and Arabic page names, five distinct link names, navigation to Procurement by keyboard, and a register that fit at 320 CSS pixels. GitHub Actions separately reported success for all three workflows. [Portal reference checks](https://github.com/shah-hussain-bangash/nawa-document-intelligence/actions/runs/47290698163)

The draft and CI logs require access to the private application repository.
