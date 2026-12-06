# Motion Design and Animation

Use motion to explain change, preserve spatial context, signal state and direct attention. Motion is not a substitute for clear hierarchy.

## Define the role
Classify motion as functional feedback, spatial transition, narrative animation or decoration. State the user benefit and trigger. If the information is clearer without movement, remove the animation.

## Specify behavior
Document trigger, initial/final state, duration, easing, delay, interruption behavior, reduced-motion alternative and performance budget. Use consistent motion tokens. Avoid delaying task completion; long sequences need user control and a reason to exist.

## Respect preferences
Honor the prefers-reduced-motion media feature and provide a static or low-motion equivalent. Avoid flashing and vestibular-triggering large panning, zooming or parallax. Keep essential information available in text or a stable frame.

## Production and validation
Storyboard keyframes and timing. Prototype with representative content, test on low-powered devices and inspect frame pacing. Profile rather than assume performance. Test reduced motion, keyboard focus, interruptions, slow loading and high-contrast modes. Check that motion does not obscure text or hide status. Record environment for performance claims.

## Acceptance
Motion has a purpose; timing is consistent and interruptible; reduced-motion alternative exists; no essential information exists only in motion; unsafe flashing/autoplay is absent; performance is profiled; rights and source projects are retained.

## References
- MDN prefers-reduced-motion: https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- W3C Animation from Interactions: https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html
