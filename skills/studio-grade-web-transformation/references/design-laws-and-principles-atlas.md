# Design laws, principles, heuristics and cognitive effects — complete practical atlas

This atlas is a working reference for product, web, interface, brand and learning design. It intentionally includes many named ideas because no single rule explains human perception or behavior. **The word "law" is often informal.** A named effect may be context-sensitive, contested, difficult to reproduce or useful only as a heuristic. Never apply the catalog as a checklist or claim that it predicts conversion.

## 1. Evidence and language

Use the evidence classes in **design-knowledge-master-index.md**. In practice:

- **Formal requirement:** WCAG success criterion, HTML semantics, platform behavior or legal requirement. Verify exact version and scope.
- **Research finding:** empirical result under defined task, participant and environment conditions.
- **Heuristic:** useful warning signal, to be tested against a real task.
- **Principle:** visual or interaction craft standard.
- **Framework:** a structured way to explore, not a law of nature.
- **Taste:** a creative judgment that must survive actual rendering and critique.

A named law does not tell you the right color, layout or number of cards. It suggests a mechanism to consider.

## 2. Gestalt principles and perceptual grouping

| Principle | Mechanism | Application | Misuse to avoid |
|---|---|---|---|
| **Proximity** | Nearby elements are perceived as related. | Put a label close to its field, explanation close to the control and feedback close to the answer. | Using spacing alone when the relationship is ambiguous. |
| **Similarity** | Shared visual properties suggest shared function or category. | Consistent treatment for equivalent actions, states and content types. | Making distinct actions look identical. |
| **Common region / enclosure** | Elements inside a shared boundary are grouped. | Use a panel or background when a real group needs containment. | Putting every item in a bordered card. |
| **Connectedness** | Visually connected elements are perceived as related. | Connect steps, routes or data points where the relationship matters. | Drawing decorative lines that imply false relationships. |
| **Good continuation / continuity** | The eye follows aligned paths and edges. | Align navigation, timelines, reading paths and related objects. | Forcing a line or scroll path that confuses task order. |
| **Closure** | People mentally complete incomplete forms. | Use simplified icons and diagrams that remain recognizable. | Removing essential detail from unfamiliar symbols. |
| **Figure–ground** | Attention separates a focal object from its background. | Make the current task, key content or primary action clearly distinct. | Low contrast, noisy textures or competing focal objects. |
| **Common fate** | Elements moving together appear related. | Animate objects together when they share one state or destination. | Synchronizing unrelated items merely for spectacle. |
| **Prägnanz / good form** | Perception tends toward simpler, stable organization. | Simplify complex information into a coherent form. | Equating simplicity with minimalism or hiding necessary complexity. |
| **Symmetry and order** | Balanced forms are easier to organize perceptually. | Use symmetry for calm, stability and comparison. | Making every page symmetrical and monotonous. |
| **Emergence** | A whole pattern can be perceived before its parts. | Make a route, diagram or identity recognizable as a whole. | Assuming a decorative collage communicates itself. |
| **Invariance** | Recognition persists despite changes in size, position or context. | Preserve recognizable brand and icon forms across responsive states. | Distorting canonical marks or characters beyond recognition. |

Gestalt is a family of perceptual principles, not one universally fixed numbered list. Combine several principles when helpful; do not force every one into a screen.

## 3. Core visual-design principles

| Principle | What it controls | Useful review question |
|---|---|---|
| **Contrast** | Difference in size, weight, color, shape, texture or space. | Is the most important information distinguishable from its surroundings? |
| **Hierarchy** | The order in which information is likely to be noticed and understood. | Can a first-time user identify the primary message, supporting proof and next action? |
| **Scale** | Perceived importance and spatial relationships. | Does the visual size reflect the content's importance and role? |
| **Alignment** | Relationships and order through shared edges, centers and baselines. | Are unrelated edges creating visual noise? |
| **Proximity** | Relationship through distance. | Are related elements closer than unrelated groups? |
| **Repetition** | Consistency and rhythm through recurring visual patterns. | Does repetition create recognition without making every section identical? |
| **Balance** | Distribution of visual weight. | Does the composition feel stable, intentionally tense or unintentionally lopsided? |
| **Emphasis / focal point** | The element that receives priority. | What is the one dominant focal point in this viewport? |
| **Movement** | The path the eye or body follows. | Does the composition guide a meaningful reading or interaction path? |
| **Rhythm** | Repetition and variation over a sequence. | Do section density, media and pacing evolve with the story? |
| **Unity** | Coherence among elements. | Does everything look like part of the same visual grammar? |
| **Variety** | Difference that sustains attention and communicates distinctions. | Are differences meaningful or merely decorative? |
| **Proportion** | Relative dimensions among elements. | Are text, image, whitespace and controls balanced for this task? |
| **Negative space** | Separation, focus and breathing room. | Does empty space organize something, or does it merely leave a gap? |
| **Pattern** | Repeated structure or behavior. | Is the pattern recognizable and consistent, with exceptions where content requires them? |
| **Figure / ground** | Focal separation. | Does foreground content remain readable over surfaces and images? |

The CRAP mnemonic — Contrast, Repetition, Alignment, Proximity — is a teaching aid, not a complete design system. It does not replace narrative, content, brand, accessibility or interaction analysis.

Composition tools such as the rule of thirds, golden ratio, diagonal axes, symmetry, asymmetric balance and modular grids are optional ways to explore a frame. None is a universal law. Use the composition that best serves the content.

## 4. Interaction and UX laws

| Law / concept | Practical meaning | Apply carefully |
|---|---|---|
| **Hick–Hyman Law** | Decision time can increase with the information/uncertainty in a choice set. | Group, label and sequence choices. Do not hide necessary options or confuse choice count with choice difficulty. |
| **Fitts's Law** | Time to acquire a target depends on target size and distance. | Make frequent touch targets comfortably large and place primary actions sensibly. Platform and accessibility minimums are separate requirements. |
| **Jakob's Law** | Users transfer expectations from familiar products and conventions. | Preserve recognizable navigation, form and control patterns unless a well-tested improvement justifies deviation. |
| **Tesler's Law / Conservation of Complexity** | Every system has irreducible complexity; it can be distributed between user and system. | Automate repetitive complexity where safe; do not conceal decisions users must control. |
| **Miller's 7±2 observation** | A historical observation about immediate memory capacity, not a universal limit on menu items or UI chunks. | Chunk meaningful information, but do not enforce seven items as a design rule. Contemporary memory research is more nuanced. |
| **Doherty Threshold** | Responsiveness influences the feeling of direct control; the historical 400 ms figure is not a universal modern performance target. | Respond immediately to input, show truthful progress and optimize latency. Never fake progress. |
| **Recognition over recall** | Visible options reduce the need to remember commands or hidden paths. | Show context, recent choices, examples and clear navigation. |
| **Progressive disclosure** | Reveal secondary complexity when it becomes relevant. | Keep the current task clear while preserving discoverability and user control. |
| **Mental models** | People interpret interfaces through expectations about how the system works. | Use labels, metaphors and behavior consistent with the user's task and experience. |
| **Affordance** | The possible action an object supports. | Ensure controls physically/semantically support the action users need. |
| **Signifier** | A perceivable cue showing where and how to act. | Use labels, focus, shape, icons and placement to communicate affordance. |
| **Mapping** | Relationship between a control and its effect. | Keep control-to-result relationships predictable. |
| **Constraints** | Limit invalid or impossible actions. | Prevent errors without needlessly removing agency. |
| **Feedback** | The system communicates the result of an action. | Provide timely, specific and accessible responses. |
| **Gulf of execution** | The gap between what a user wants and how to do it. | Make possible actions visible and understandable. |
| **Gulf of evaluation** | The gap between system state and user understanding of what happened. | Show status, outcome, error and next step in plain language. |
| **Mental-model consistency** | Similar actions should have understandable, stable behavior. | Use coherent language, navigation, state and component behavior. |
| **Match with the real world** | The interface should use language and sequences meaningful to the user. | Use customer terminology, not internal database or team labels. |

### Nielsen's ten usability heuristics

1. **Visibility of system status:** show what is happening, especially after consequential actions.
2. **Match between system and real world:** use familiar terms and natural order.
3. **User control and freedom:** offer cancel, undo, back and recovery where safe.
4. **Consistency and standards:** do not make equivalent things behave differently without reason.
5. **Error prevention:** prevent predictable mistakes before relying on error messages.
6. **Recognition rather than recall:** expose necessary choices and context.
7. **Flexibility and efficiency of use:** support novice guidance and expert shortcuts where useful.
8. **Aesthetic and minimalist design:** remove irrelevant competition, not necessary information.
9. **Help users recognize, diagnose and recover from errors:** state the problem and a useful next step.
10. **Help and documentation:** provide contextual assistance for complex or infrequent tasks.

These are heuristics for inspection. A successful heuristic pass does not prove usability; test representative people performing representative tasks.

## 5. Attention, perception and memory effects

| Effect / concept | What it suggests | Practical use and caution |
|---|---|---|
| **Preattentive processing** | Some visual features such as size, orientation, motion and color contrast can be noticed quickly. | Use a small number of signals for priority, state or anomaly. Avoid turning every element into an alarm. |
| **Signal detection theory** | Detection depends on signal strength, noise and the cost of misses/false alarms. | Critical status must be distinguishable without making ordinary content noisy. |
| **Selective attention** | People cannot process every competing stimulus equally. | Sequence content and protect focus. |
| **Inattentional blindness** | A visible object may go unnoticed when attention is elsewhere. | Do not assume an important badge or warning will be seen merely because it is present. |
| **Change blindness** | Changes can go unnoticed without a clear visual or contextual cue. | Use targeted transition or status feedback when an important state changes. |
| **Banner blindness** | Repeated ad-like patterns can be ignored. | Do not disguise important product content as advertising-like decoration. |
| **Cognitive load theory** | Working memory is limited; irrelevant complexity consumes capacity. | Reduce extraneous load, sequence intrinsic complexity and support the task. The three-load framing is a useful model, not a precise UI meter. |
| **Chunking** | Meaningful groups can make information easier to process. | Group by task or concept, not arbitrary card counts. |
| **Processing fluency** | Easy-to-process content often feels more familiar or credible. | Use clear wording and structure, but never make a false claim feel true through polish. |
| **Aesthetic–usability effect** | Attractive interfaces may be perceived as easier to use. | Visual quality matters, but task completion and accessibility must be tested separately. |
| **Von Restorff / isolation effect** | A distinct item can be more memorable in a uniform set. | Reserve strong contrast for the most meaningful exception; too many exceptions cancel the effect. |
| **Serial-position effect** | Recall can differ for items at the beginning and end of a sequence. | Put essential information at salient positions, but do not bury critical terms in the middle or rely on memory alone. |
| **Zeigarnik effect** | In some conditions, interrupted or incomplete tasks may remain mentally salient. | Help users resume meaningful work; evidence and generalization to product retention are limited. Never manufacture anxiety or guilt. |
| **Peak–End Rule** | Retrospective evaluation can be influenced by emotionally salient moments and endings. | Make completion and recovery humane. Do not let a celebratory ending conceal a poor overall experience. |
| **Mere-exposure effect** | Familiarity from repeated exposure can influence preference. | Repeat distinctive brand cues consistently; avoid repetitive interruptions. |
| **Choice overload / paradox of choice** | More options can increase effort or dissatisfaction in some contexts. | Curate, explain and compare meaningful options; do not remove control for the sake of fewer choices. |
| **Ambiguity effect** | Uncertainty about outcomes can discourage a choice. | Clarify price, terms, data use, limits and what happens after a CTA. |
| **Default effect** | Defaults influence selection because changing them requires effort. | Use user-beneficial defaults and disclose them; never hide consent or make cancellation difficult. |

## 6. Behavioral, motivation and decision effects

| Effect / model | Ethical design use | Abuse to avoid |
|---|---|---|
| **Anchoring** | Give a truthful reference point when comparing plans or quantities. | Inflated crossed-out prices or fabricated reference prices. |
| **Framing** | Explain the same true information in a way that makes consequences understandable. | Hiding material conditions by selective wording. |
| **Loss aversion / prospect theory** | Explain genuine losses or consequences clearly. | Fear-based messaging, shame or exaggerated urgency. |
| **Social proof** | Use verifiable reviews, adoption or testimonials with provenance. | Invented users, reviews, logos or popularity. |
| **Authority** | Identify real credentials, standards or expertise. | Borrowed prestige, fake endorsements or unverifiable certificates. |
| **Scarcity** | Communicate actual limited capacity or deadline. | Fake countdowns and resettable deadlines. |
| **Reciprocity** | Give a real useful sample or free learning value. | Bait-and-switch or hidden obligations. |
| **Commitment and consistency** | Help users define a chosen goal and continue voluntarily. | Trapping users in commitments they cannot easily change. |
| **Endowment effect** | Let users personalize and build a useful workspace or learning history. | Obstructing data export or account deletion. |
| **Decoy effect** | Explain meaningful plan differences transparently. | Creating a deliberately misleading plan solely to force the desired choice. |
| **Goal-gradient effect** | Show real, attainable progress toward a user-chosen goal. | Fake progress, artificial urgency or endless completion bars. |
| **Endowed progress** | Give credit for genuinely completed setup or learning steps. | Claiming progress for actions the user did not complete. |
| **Effort justification** | Reflect real effort and learning achievements. | Making users pay more or continue just because they already invested. |
| **Labor illusion** | Explain meaningful work the system is actually doing when it helps trust. | Fake typing, fake analysis or fabricated processing states. |
| **Self-Determination Theory** | Support autonomy, competence and relatedness. | Controlling behavior through shame, social pressure or coercive streaks. |
| **Fogg Behavior Model** | Understand behavior as a conjunction of motivation, ability and prompt. | Increasing prompts or pressure instead of making the task easier and more useful. |
| **Flow theory** | Balance challenge, feedback and skill; keep goals clear. | Treating uninterrupted engagement as proof of benefit. |
| **Sunk-cost fallacy** | Help users make decisions based on future value. | "You've come this far, don't quit" messages that exploit past investment. |
| **Peak–End Rule** | Design a clear, respectful finish to a meaningful task. | A reward animation that masks an error or missing result. |

## 7. Information and content principles

- **Information scent:** labels and previews should help users predict where a path leads.
- **Progressive disclosure:** reveal detail at the moment it is needed, with a clear way to access it later.
- **Chunking:** group by semantic relationship and user job.
- **Pyramid / inverted-pyramid writing:** state the main point early; put details and qualifications nearby.
- **Plain language:** prefer familiar user vocabulary over internal terminology.
- **Information hierarchy:** use headings, lists, examples, labels and tables according to the structure of the material.
- **Redundancy:** repeat information only when it helps safety, recall or comprehension; avoid conflicting duplicate sources of truth.
- **Wayfinding:** make location, next step and return path clear.
- **Recognition:** make options visible and discoverable rather than requiring memory.
- **Progressive complexity:** introduce prerequisite concepts before advanced detail.

## 8. Learning-science and multimedia principles

Use the learning module for the complete explanation. The main transferable concepts are:

- **Retrieval practice / testing effect:** remembering by attempting to retrieve can strengthen learning more than repeatedly rereading alone.
- **Spacing effect:** distribute practice over time rather than massing every repetition in one session.
- **Interleaving:** mix related categories when it helps learners discriminate; it is not always preferable to blocked practice for novices.
- **Feedback:** informative, timely feedback can correct errors and guide the next attempt.
- **Scaffolding:** provide support that can be reduced as competence grows.
- **Worked examples:** demonstrate a solution when the learner lacks a mental model, then move toward independent practice.
- **Elaboration and self-explanation:** prompt learners to explain why an answer works.
- **Multimedia coherence:** remove irrelevant sounds and visuals; every stimulus should serve learning.
- **Signaling:** highlight the information that matters.
- **Spatial/temporal contiguity:** align explanations with the relevant visual or spoken material.
- **Segmenting and pretraining:** break complex material into manageable pieces and introduce unfamiliar components before the full lesson.
- **Personalization and conversational language:** use human wording without sacrificing accuracy.

These principles do not justify decorative gamification or constant motion. Measure actual understanding and transfer, not only clicks or streaks.

## 9. How to apply any principle without cargo-culting it

For every selected principle, answer:

1. What specific user problem does it address?
2. What is its mechanism?
3. What observable implementation follows from it?
4. What counterexample or trade-off could make it harmful?
5. What will be tested, at which viewport/state, and by whom?
6. What evidence would make us remove or change it?

If the answer is only "because this is a UX law", it is not a valid rationale.

## 10. Reference sources

- Laws of UX: https://lawsofux.com/
- Nielsen Norman Group — visual design principles: https://www.nngroup.com/articles/principles-visual-design/
- NN/g — 10 usability heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/
- NN/g — minimize cognitive load: https://www.nngroup.com/articles/minimize-cognitive-load/
- NN/g — visual hierarchy: https://www.nngroup.com/articles/visual-hierarchy-ux-definition/
- NN/g — progressive disclosure: https://www.nngroup.com/articles/progressive-disclosure/
- W3C WCAG 2.2: https://www.w3.org/TR/WCAG22/
- Don Norman, The Design of Everyday Things: https://jnd.org/
- Gestalt psychology overview and primary literature should be distinguished from later popular summaries; do not attribute every contemporary interface rule to the original Gestalt school.
- Mayer, Multimedia Learning: https://www.cambridge.org/core/books/multimedia-learning/
- Dunlosky et al., effective learning techniques: https://doi.org/10.1111/j.1539-6053.2012.01038.x

This atlas is a map of relevant knowledge, not a claim that all effects have equal evidence or that all linked books/articles were read in full.
