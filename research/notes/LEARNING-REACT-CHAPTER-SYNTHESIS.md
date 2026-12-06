# Learning React — Chapter-by-Chapter Synthesis

**Source:** Alex Banks and Eve Porcello, *Learning React: Modern Patterns for Developing React Apps*, second edition, 2020, O'Reilly Media. Edition and source identity are confirmed in the source register.

**Locator convention:** 1-based PDF physical pages in the supplied PDF. Chapter-start headings and opening text were checked in the extracted text layer. This is a concise original synthesis, not a substitute for current React documentation.

## Chapter 1 — Welcome to React
**Evidence:** PDF p. 20. The chapter frames library selection around whether a tool helps build the intended product and introduces React's role in building user interfaces.

**Synthesis:** A UI library is valuable when its model supports the product's complexity, team and delivery constraints. React's central abstraction is composing interfaces from reusable components that respond to data.

**Apply:** Choose React based on product needs, ecosystem and team capability—not popularity alone. Define component boundaries around meaningful UI responsibilities and user-visible behavior.

**Check:** Does the architecture reduce complexity, or merely move it into indirection and tooling?

## Chapter 2 — JavaScript for React
**Evidence:** PDF p. 30. The chapter reviews JavaScript's evolution and the language features needed for React development.

**Synthesis:** React code depends on modern JavaScript fundamentals: functions, objects, arrays, modules, destructuring, spread, promises and immutable data transformations. Framework fluency cannot compensate for weak language understanding.

**Apply:** Keep data transformations explicit and testable. Use modern syntax where it improves clarity, and understand asynchronous control flow and module boundaries.

**Check:** Can a developer explain the data transformation and async behavior without attributing it to React magic?

## Chapter 3 — Functional Programming with JavaScript
**Evidence:** PDF p. 68. The chapter introduces functional techniques such as mapping and reducing arrays and connects them to React's declarative style.

**Synthesis:** Pure functions and immutable transformations make UI behavior easier to reason about and test. Side effects and mutation create hidden coupling and make render behavior less predictable.

**Apply:** Prefer pure calculations for derived UI, immutable updates for state and small composable functions. Isolate effects at clear boundaries. Do not adopt functional style dogmatically when a simple imperative operation is clearer.

**Check:** Can the same input produce the same output? Are mutations and side effects visible and controlled?

## Chapter 4 — How React Works
**Evidence:** PDF p. 109. The chapter moves from JavaScript foundations into React's component model and element rendering.

**Synthesis:** React describes UI as a function of data. Components compose into trees; rendering produces a description of the interface, while React coordinates updates. Understanding this model is more durable than memorizing syntax.

**Apply:** Keep components focused, use props for inputs and state for local changing data, and avoid treating the DOM as the source of truth. Use stable keys for collections and preserve component identity intentionally.

**Check:** Can the team explain why a component rerenders and what data changed?

## Chapter 5 — React with JSX
**Evidence:** PDF p. 130. JSX is introduced as a readable syntax for describing React element trees and composing components.

**Synthesis:** JSX is syntax transformed into JavaScript expressions; it is not HTML embedded directly in the browser. Component composition, expression boundaries and correct list identity matter.

**Apply:** Use semantic HTML elements inside JSX, keep render logic readable, extract repeated patterns and provide stable keys. Do not use JSX as a reason to place every concern in one component.

**Check:** Does the rendered DOM have correct semantics, labels and keyboard behavior? Are keys stable across reordering?

## Chapter 6 — React State Management
**Evidence:** PDF p. 171. The chapter describes state as the data that makes components useful and explains manipulating and changing application data.

**Synthesis:** State represents information that changes over time and affects UI. State should be minimal, owned at the lowest common appropriate level and updated immutably. Derived values should generally be calculated rather than duplicated.

**Apply:** Model state transitions explicitly. Separate server data, URL state, form state and transient UI state where appropriate. Avoid duplicated sources of truth and stale derived state.

**Check:** Is every state variable necessary? Can updates be reasoned about as clear transitions? What happens with concurrent or delayed responses?

## Chapter 7 — Enhancing Components with Hooks
**Evidence:** PDF p. 221. The chapter explains rendering in response to props/state and introduces Hooks as mechanisms for describing state, effects and reusable behavior.

**Synthesis:** Hooks let components coordinate state and external systems. Their call order must remain stable. Effects are for synchronization with external systems, not for every calculation or user event.

**Apply:** Follow current Rules of Hooks. Keep calls unconditional and top-level. Prefer derived values and event handlers; use effects for subscriptions, browser APIs and imperative integrations, with cleanup. Extract custom Hooks for coherent reusable behavior.

**Check:** Does each effect synchronize with an external system? Can it be removed in favor of derived state or an event handler?

## Chapter 8 — Incorporating Data
**Evidence:** PDF p. 262. The chapter treats data as the value flowing through components, including data collected, created and sent over the network.

**Synthesis:** UI components are not valuable in isolation; they present and manipulate meaningful data. Data fetching introduces latency, errors, cancellation, stale results and consistency concerns.

**Apply:** Model loading, success, empty, error and retry states. Validate server responses, handle race conditions and avoid leaking stale results into a new selection. Prefer framework-supported data loading patterns where applicable.

**Check:** Does every data-dependent view explain its state? Can users recover from failed or slow requests?

## Chapter 9 — Suspense
**Evidence:** PDF p. 331. The chapter itself warns that the React Suspense/concurrent-mode landscape was changing while the book was written.

**Synthesis:** Suspense coordinates UI around work that is not yet ready, but its exact data-fetching and framework integration are version-dependent. The book's 2020 examples are not a current implementation prescription.

**Apply:** Use Suspense only in supported, documented framework/library contexts. Understand fallback boundaries, error boundaries and server/client rendering behavior. Follow current React and framework documentation rather than copying historical experimental patterns.

**Check:** Are loading boundaries placed around coherent tasks? Are errors handled separately from pending states? Does the implementation match the current React version?

## Chapter 10 — React Testing
**Evidence:** PDF p. 366. The chapter presents unit testing as a way to move quickly while checking that application units behave as intended, and notes the testability of pure functions and small components.

**Synthesis:** Tests should protect user-visible behavior and important logic, not freeze internal implementation details. Pure functions are straightforward to test; interaction tests need realistic semantics and accessible queries.

**Apply:** Test critical component behavior, keyboard interactions, form validation, asynchronous states and error recovery. Prefer queries by role and accessible name. Keep a small number of high-value end-to-end flows.

**Check:** Would a refactor that preserves behavior still pass? Do tests detect broken tasks rather than merely changed implementation details?

## Chapter 11 — React Router
**Evidence:** PDF p. 415. The chapter explains the web's URL, browser history, back/forward and deep-link expectations.

**Synthesis:** Routing is part of the user experience and web platform contract. A route should be bookmarkable, reloadable and navigable with browser history. The specific router APIs in the 2020 book are version-specific.

**Apply:** Use the current router version and its recommended data/navigation APIs. Preserve meaningful URLs, handle not-found and loading states, restore focus where appropriate and ensure deep links work on refresh.

**Check:** Do back/forward, refresh, deep links and keyboard navigation behave as expected? Does route change communicate the new page to assistive technology?

## Chapter 12 — React and the Server
**Evidence:** PDF p. 437. The chapter explains that React is a view layer and that most real applications require a backend and a deliberate client/server structure.

**Synthesis:** The server is responsible for authoritative data, authorization and durable operations. A React client should not be trusted to enforce permissions. Rendering and data boundaries must be chosen according to product needs.

**Apply:** Keep authorization and validation server-side. Define API contracts, loading/error behavior and data ownership. Treat the chapter's older server-rendering patterns as historical context; use current framework guidance for Server Components, SSR, streaming and hydration.

**Check:** Can a user bypass client-side restrictions? Are secrets and privileged operations kept off the client? Does hydration and navigation preserve accessible state?

## Cross-chapter synthesis

1. Learn the language and functional foundations before framework-specific patterns (Chapters 1–3).
2. Model the interface as a component tree driven by explicit data (Chapters 4–6).
3. Use Hooks and effects with clear lifecycle and ownership (Chapter 7).
4. Treat data, loading and failures as first-class UI states (Chapters 8–9).
5. Test user-visible behavior and preserve web navigation semantics (Chapters 10–11).
6. Keep server authorization authoritative and use current framework architecture (Chapter 12).

## Evidence boundaries

- Chapter-start physical pages are checked against the extracted PDF text layer; every subsection and code sample has not been reviewed.
- The source is from 2020 and predates current React 19 and framework guidance. Verify APIs, rendering models, data fetching and recommended patterns against current official documentation before implementation.
- The book's examples are educational; do not assume they are production-ready without security, accessibility, performance and failure-state review.
