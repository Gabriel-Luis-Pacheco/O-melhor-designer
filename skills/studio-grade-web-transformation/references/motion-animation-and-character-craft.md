# Motion design, interface animation and character craft

Load for motion systems, animated websites, transitions, microinteractions, product feedback, mascots, character animation, 2D/3D scenes or video-like web experiences. Combine with **motion-studio-pack-2026.md**, **motion-3d-engineering-cookbook.md**, **creative-technology-playbook.md** and the current platform documentation.

## 1. The purpose of motion

Every meaningful animation should have a causal sentence:

"When the user does X, element Y changes in order to communicate Z."

Valid purposes include acknowledgement, cause/effect, system status, spatial continuity, hierarchy, attention, product demonstration, emotion and brand expression, or explanation of temporal/spatial processes.

If no user or communication value can be stated, remove or simplify the motion. Motion is not a mandatory decoration layer.

## 2. Four practical motion classes

| Class | Purpose | Examples | QA |
|---|---|---|---|
| **Microinteraction** | Tiny feedback and control response. | Pressed state, selection, toggle, validation, progress tick. | Immediate, precise, controllable? |
| **Transition** | Explain a change of view, state or hierarchy. | Page, modal, tab, shared-element, expand/collapse. | Is continuity clear and interruption safe? |
| **Macro / narrative motion** | Tell a product story or create a memorable moment. | Hero sequence, scroll-tied demo, scene transition, celebration. | Does it earn attention and work without motion? |
| **Character / object animation** | Express intention, physicality and response. | Speaking, listening, jumping, balancing, gestures, reactions. | Do silhouette, weight, timing and state make sense? |

A page can use more than one class, but motion must follow its attention and performance budget.

## 3. The twelve classic animation principles

The classic Disney principles are a vocabulary for believable movement. Adapt them to interface and character goals; do not copy them mechanically.

1. **Squash and stretch:** communicate flexibility, impact and energy while preserving volume and identity.
2. **Anticipation:** prepare the viewer for an action so movement is readable.
3. **Staging:** frame and pose the action so the intended idea is clear.
4. **Straight ahead and pose to pose:** choose between sequential spontaneous motion and planned key poses.
5. **Follow-through and overlapping action:** parts continue or settle at different times rather than stopping together.
6. **Slow in and slow out:** acceleration and deceleration create natural timing.
7. **Arcs:** organic movement often follows curved trajectories rather than rigid straight lines.
8. **Secondary action:** smaller movement reinforces the primary action without stealing focus.
9. **Timing:** frame count and duration determine weight, mood, urgency and personality.
10. **Exaggeration:** emphasize an action enough to read at display size without destroying identity.
11. **Solid drawing / dimensional construction:** maintain believable structure, volume, balance and perspective.
12. **Appeal:** keep shape, pose, expression and design clear and engaging for the intended audience.

These are craft principles, not an instruction to exaggerate every UI control.

## 4. Interface-motion fundamentals

- **Continuity:** explain where an element came from and where it went.
- **Hierarchy:** motion should reinforce, not replace, visual hierarchy.
- **Spatial logic:** maintain believable direction and relative position.
- **State clarity:** the final state must be understandable if motion is missed.
- **Feedback:** movement should correspond to a real input or system event.
- **Interruptibility:** avoid locking users into unnecessary sequences.
- **Control:** provide pause, replay, stop or skip when the experience requires it.
- **Restraint:** do not animate every object or repeat ambient motion indefinitely.
- **Consistency:** similar actions should have related timing and easing.
- **Reduced motion:** provide a usable non-animated or reduced-motion experience.
- **Performance:** preserve input responsiveness and stable layout.
- **Loading honesty:** never animate progress that does not correspond to actual work.

## 5. Timing and easing

Timing is contextual. A tiny pressed state and a large scene transition should not share one duration. Create named motion tokens for immediate feedback, small state transitions, component expansion, page/scene transition and narrative/character motion.

Choose easing by behavior:
- ease-out for elements arriving or responding;
- ease-in for elements leaving;
- ease-in-out for movement between states;
- spring for physical, interruptible motion where it improves feedback;
- linear for continuous data/media progression, not every UI animation.

Avoid the universal use of one spring, one duration or one fade-up entrance. Avoid `transition: all` when it unintentionally animates layout or unrelated properties. Test perceived motion at real speed; inspect frames only when diagnosing.

## 6. Scroll and cinematic experiences

Scroll-linked motion can create narrative pacing when scroll remains the control. Preserve natural scroll; do not trap the wheel or hijack direction; keep the user oriented; provide static and reduced-motion states; avoid long scroll-jacking; never hide the main action until an intro ends; verify mobile, low-power and no-GPU behavior.

A cinematic intro must not block the first useful route. Use WebGL/3D only where a spatial idea requires it. A precise typographic reveal or art-directed still may be stronger, faster and more accessible than 3D.

## 7. Character animation pipeline

A character must preserve canonical identity, silhouette, proportions, color, materials and expression rules. Before production, document canonical reference images and approved variants, body-part construction and pivots, skeletal hierarchy, joint ranges, face/eye/mouth systems, reusable poses, state machine, audio/lip-sync inputs, movement style and export/runtime constraints.

### Body mechanics

For a jump:
1. grounded idle and weight distribution;
2. anticipation: knees/body compress, balance shifts, attention points toward the action;
3. takeoff: body extends, arms and legs contribute;
4. airborne arc: center of mass follows a readable path;
5. landing: contact and compression;
6. recovery: balance correction, secondary arm movement and settling;
7. return to a stable pose.

A one-leg landing must communicate the supporting foot, hip balance, center of gravity, arms counterbalancing and recovery. Translating or rotating one flattened PNG does not create believable body mechanics.

### Facial and speech animation

Define neutral, listening, thinking, speaking, happy, uncertain, surprised, corrective and resting states. Keep eye direction, blink and brows synchronized with intent. Use mouth shapes / visemes appropriate to the target language and audio timing. Distinguish a visual speech animation from true phoneme-level lip sync. Captions/transcript should remain available when speech carries important information. Avoid mouth motion without active speech. Provide pause, replay, slower playback and text where the product supports them.

### Technical alternatives

Choose the smallest technology that reaches the desired quality:
- CSS transitions/keyframes for simple UI states;
- SVG with grouped articulated shapes for lightweight 2D rigs;
- Rive for interactive vector rigs and state machines where available;
- Lottie for authored vector playback, with interaction limits understood;
- sprite sheets for discrete authored poses;
- canvas/WebGL/Three.js for spatial scenes that need them;
- GSAP or Motion for complex timeline and interface choreography.

If a preferred tool is unavailable, evaluate viable alternatives before falling back to a static asset. Never distort a flattened PNG to fake articulated motion. A high-quality static pose is acceptable only when motion is not required or a documented runtime constraint makes alternatives infeasible.

## 8. Sound design

Sound can communicate state and brand, but keep sound off by default until user intent/platform policy allow it; provide controls and visible feedback; keep short sounds proportionate; avoid repetitive or punishing sound; support mute and text alternatives; verify license; never rely on sound alone for status or correctness.

## 9. Motion quality assurance

Capture video or frame sequences at real speed. Check trigger/event correspondence, duration/easing, spatial continuity, pose/silhouette, body mechanics, hierarchy, text readability, keyboard/pointer/touch control, reduced motion, no-GPU and low-power fallback, layout stability, input responsiveness and actual audio/viseme synchronization when claimed.

Do not claim "60 fps" unless measured. Do not report Rive/GSAP/Three integration merely because documentation was consulted.

## 10. Sources

- Frank Thomas and Ollie Johnston, *The Illusion of Life*.
- Adobe animation principles: https://www.adobe.com/creativecloud/animation/discover/12-principles-of-animation.html
- Apple HIG motion: https://developer.apple.com/design/human-interface-guidelines/motion
- Material motion: https://m3.material.io/styles/motion/overview
- Motion for React: https://motion.dev/
- GSAP: https://gsap.com/docs/
- Rive: https://rive.app/docs/
- Lottie: https://lottiefiles.com/
- Three.js: https://threejs.org/docs/
- MDN prefers-reduced-motion: https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
