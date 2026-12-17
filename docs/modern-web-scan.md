# Modern web guidance scan

Scanned on 2026-12-17 with `npx modern-web-guidance@latest legacy-scan .`. It checks 38 of its guides with fixed rules (about 20% of its guidance), so a clean scan is not a full audit.

## What it found, and what was done

| Finding | Where | Decision | Why |
|---|---|---|---|
| A click listener that only calls `dialog.close()` (declarative-dialog-popover-control) | `js/script.js`, lightbox close button | **Taken** | The button now has `commandfor="lightbox" command="close"`. Invoker commands are Baseline since 2025-12-12 (Chrome/Edge 135, Firefox 144, Safari 26.2). The click listener stays, but only when `commandForElement` is missing, so older browsers still close the lightbox. No polyfill: the site has no build step, and the old listener is the fallback. |
| A manual "click outside closes the dialog" listener (dialog → `closedby="any"`) | `js/script.js`, lightbox | **Skipped** | The lightbox `<dialog>` fills the screen (`css/styles.css`, `.lightbox`), so the dark area around the screenshot is the dialog itself, not its backdrop. `closedby="any"` closes only on backdrop clicks, so it would stop that click from closing the lightbox. |
| `:nth-child()` rules that only stagger delays (dynamic-sibling-animations) | `css/styles.css`, mobile menu items | **Taken** | `transition-delay: calc((sibling-index() - 1) * 50ms)` inside `@supports`, with the old `:nth-child()` rules inside `@supports not` as the fallback. `sibling-index()` is Baseline since 2026-08-18. Same delays as before: 0, 50, 100, 150 ms. |
| `:nth-child()` rules that stagger the "How it works" numbers | `css/styles.css`, `.process li .process-num` | **Skipped** | The delay is set on `.process-num`, a child of the counted `li`. `sibling-index()` would count `.process-num` inside its `li`, not the `li` itself, and the workaround (a registered custom property) adds more CSS than it removes. |
| An `IntersectionObserver` scrollspy (scrollspy → `scroll-target-group`) | `js/script.js`, legal-page contents | **Skipped** | `scroll-target-group` and `:target-current` work only in Chrome and Edge 140+. Firefox and Safari would still need the observer, so nothing would be removed. Revisit when it reaches Baseline. |

The queue entry also named the header's scroll listener, the scroll reveal and the carousel buttons. The scan did not flag them, so they are unchanged.

## Checked

- Built-in browser (Chromium, invoker commands supported): a screenshot click opens the lightbox; arrow keys and the previous/next buttons change the image; the close button and a click on the dark area close it; a click on the image does not; focus goes back to the screenshot.
- The menu stagger computes 0s, 0.05s, 0.1s and 0.15s, as before.
- Not checked: Safari, Firefox, and an older browser that takes the fallback paths.
