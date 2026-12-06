# Web Performance in Action — Chapter-by-Chapter Synthesis

**Source:** Jeremy L. Wagner, *Web Performance in Action: Building Fast Web Pages*, 2017, Manning Publications. Source identity and bibliographic details are recorded in the source register.

**Locator convention:** 1-based PDF physical pages in the supplied PDF. Chapter-start headings and opening text were checked in the extracted text layer. The book's toolchain and protocol examples are historical; use current browser and web-platform guidance before implementation.

## Chapter 1 — Understanding Web Performance
**Evidence:** PDF p. 23. The chapter introduces performance as part of user experience and demonstrates a baseline/optimization workflow using a sample site.

**Synthesis:** Performance should be measured against the user experience and the actual delivery path. A baseline is required before optimization; otherwise a developer cannot tell whether a change helped.

**Apply:** Record real-user and lab metrics, device/network conditions, page weight, request behavior and key rendering milestones. Optimize the largest measured bottleneck first. Keep visual and functional quality as guardrails.

**Check:** Is the baseline reproducible? Did the change improve the intended user outcome without degrading content or behavior?

## Chapter 2 — Using Assessment Tools
**Evidence:** PDF p. 45. The chapter surveys performance assessment, browser tooling, network requests, rendering profiles and JavaScript benchmarking.

**Synthesis:** Tools reveal different layers of the performance problem. A score alone is not a diagnosis; network timing, main-thread work, layout, paint and real-user data provide different evidence.

**Apply:** Use current Lighthouse/PageSpeed, browser DevTools, WebPageTest and field data where available. Record test conditions and repeat measurements. Profile the actual slow interaction rather than optimizing by intuition.

**Check:** Does the chosen tool measure the suspected bottleneck? Are lab and field data interpreted separately?

## Chapter 3 — Optimizing CSS
**Evidence:** PDF p. 73. The chapter promotes concise, maintainable CSS and discusses reducing unnecessary work and improving responsiveness to user input.

**Synthesis:** CSS performance is connected to maintainability, selector behavior, style calculation and rendering. Shorter code is not automatically faster; the goal is simpler, measurable styles and less unnecessary rendering work.

**Apply:** Remove dead CSS, avoid costly or unnecessary visual effects, keep selectors understandable and profile interaction/animation performance. Prefer modern layout primitives over historical hacks.

**Check:** Did CSS complexity or style recalculation actually cause the measured problem? Did the change preserve responsive and accessible behavior?

## Chapter 4 — Understanding Critical CSS
**Evidence:** PDF p. 105. The chapter explains above-the-fold content, render-blocking styles and separating critical from noncritical CSS.

**Synthesis:** Rendering can be delayed by resources needed before the browser can paint. Prioritizing styles for the initial viewport can improve perceived loading, but extracting critical CSS adds build and maintenance complexity.

**Apply:** Measure render-blocking resources first. Use modern bundling, route/component CSS strategies and resource hints where appropriate. Avoid brittle hand-maintained critical CSS unless a measured benefit justifies it.

**Check:** Does the technique improve current Core Web Vitals and first render on target devices? Is CSS still correct across routes, themes and breakpoints?

## Chapter 5 — Making Images Responsive
**Evidence:** PDF p. 125. The chapter compares image scaling and pre-sized responsive imagery and discusses device-specific image delivery.

**Synthesis:** Images often dominate page transfer and rendering cost. Responsive delivery should provide an appropriate source for viewport, density and content role rather than downloading an unnecessarily large asset.

**Apply:** Use responsive image markup, accurate intrinsic dimensions, modern formats where supported and appropriate compression. Preserve quality for meaningful imagery and avoid lazy-loading the primary above-the-fold image.

**Check:** Is the browser selecting an appropriately sized source? Are dimensions reserved to prevent layout shift? Does image quality remain adequate?

## Chapter 6 — Going Further with Images
**Evidence:** PDF p. 153. The chapter covers image sprites, reducing image size, WebP encoding and lazy loading.

**Synthesis:** Asset optimization is a balance between bytes, decode/render cost, quality and compatibility. Techniques that were useful under older browser and request models may be unnecessary or counterproductive today.

**Apply:** Prefer modern image pipelines and browser-native loading features. Use SVG for suitable vector artwork, raster formats for photography and lazy loading for offscreen content. Do not build custom lazy loaders or sprite systems without a measured need.

**Check:** Is the image format appropriate? Are offscreen images deferred without harming discovery or accessibility? Are fallbacks and dimensions correct?

## Chapter 7 — Faster Fonts
**Evidence:** PDF p. 187. The chapter covers font selection, variants, compression and subsetting.

**Synthesis:** Fonts affect both transfer size and perceived rendering. Shipping many weights or unused glyphs increases cost; poor fallback metrics can create layout shifts.

**Apply:** Use licensed, subsetted fonts and only needed weights. Set robust fallback stacks and appropriate font-display behavior. Preload only critical fonts and avoid preloading every variant.

**Check:** Does text render immediately with a suitable fallback? Are layout shifts controlled? Are all required scripts and glyphs included?

## Chapter 8 — Keeping JavaScript Lean and Fast
**Evidence:** PDF p. 219. The chapter discusses render-blocking scripts, reducing dependencies and using browser APIs for efficient interaction/animation.

**Synthesis:** JavaScript can delay parsing, execution and rendering, and can block the main thread. Reducing unnecessary code and work is usually more valuable than micro-optimizing syntax.

**Apply:** Split code by route/task, defer noncritical scripts, remove unused dependencies and measure long tasks. Use native platform APIs where appropriate and keep interaction handlers short. Avoid unnecessary client-side work.

**Check:** Does the change reduce transfer, parse or execution cost? Does it improve responsiveness on lower-powered devices?

## Chapter 9 — Boosting Performance with Service Workers
**Evidence:** PDF p. 245. The chapter explains how service workers intercept requests and cache assets for offline use and repeat visits.

**Synthesis:** Service workers can improve resilience and repeat-visit performance, but caching introduces lifecycle, staleness and update complexity. Offline capability must be designed around user tasks and data consistency.

**Apply:** Use a deliberate cache strategy by resource type. Version caches, handle updates and provide clear offline states. Never treat cached sensitive data as harmless; consider privacy and account boundaries.

**Check:** Can users tell when data is stale or offline? Do updates activate safely? Can old cached assets be removed without breaking the application?

## Chapter 10 — Fine-Tuning Asset Delivery
**Evidence:** PDF p. 265. The chapter examines compression and server-side delivery choices, emphasizing that compression must suit the file type and use case.

**Synthesis:** Delivery optimization spans asset formats, compression, caching, server configuration and network conditions. More compression is not always better; it can increase CPU cost or damage quality.

**Apply:** Use current Brotli/gzip guidance, immutable caching for fingerprinted assets and correct content types. Measure transfer and CPU trade-offs. Avoid compressing already-compressed formats unnecessarily.

**Check:** Are cache headers correct? Is compression appropriate for each asset? Does the configuration work through the actual CDN/proxy path?

## Chapter 11 — Looking to the Future with HTTP/2
**Evidence:** PDF p. 297. The chapter explains HTTP/1 bottlenecks and HTTP/2 multiplexing and discusses how optimization assumptions change with protocol capabilities.

**Synthesis:** Network protocol changes alter the cost model of asset delivery. The book's discussion of HTTP/2 Server Push is obsolete for modern browser delivery; do not implement it as a current optimization. HTTP/3 and current CDN/browser behavior also need consideration.

**Apply:** Optimize using current protocol support, caching and request prioritization rather than blindly following old advice to concatenate or push every asset. Measure on the real deployment path.

**Check:** Are protocol assumptions verified in current browsers/CDNs? Does bundling or splitting help under the actual HTTP/2/HTTP/3 environment?

## Chapter 12 — Automating Optimization with Gulp
**Evidence:** PDF p. 325. The chapter automates image, CSS and JavaScript optimization through a Gulp task pipeline.

**Synthesis:** Reproducible automation prevents manual optimization from drifting. The durable lesson is to make asset processing repeatable and testable; the specific Gulp plugins and minification workflow are dated.

**Apply:** Use the project's current build tool and lockfile to automate compression, minification, image processing and budget checks. Keep source assets and generated output separate. Fail CI when meaningful performance budgets regress.

**Check:** Is the pipeline deterministic? Are source assets preserved? Does the built output actually meet the budget on target pages?

## Cross-chapter synthesis

1. Establish a reproducible baseline and diagnose the real bottleneck (Chapters 1–2).
2. Reduce unnecessary CSS and render-blocking work (Chapters 3–4).
3. Deliver images and fonts sized for actual contexts (Chapters 5–7).
4. Minimize JavaScript work and design offline caching deliberately (Chapters 8–9).
5. Optimize delivery and automation for current protocols and tools, not 2017 assumptions (Chapters 10–12).

## Evidence boundaries

- Chapter-start physical pages are checked against the extracted PDF text layer; not every subsection, code sample or figure has been reviewed.
- The book is from 2017. Its HTTP/2 Server Push discussion, Gulp tooling, PageSpeed/Analytics workflow and image formats are historical examples, not current recommendations.
- Use current Core Web Vitals, browser DevTools, HTTP/2/HTTP/3, current image/font formats and current bundler documentation before shipping.
