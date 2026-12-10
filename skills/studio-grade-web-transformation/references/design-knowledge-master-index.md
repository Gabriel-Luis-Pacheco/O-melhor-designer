# Complete design knowledge system — master index

**Revision:** 2026-12-10 · Additive to Design OS Prime v14.0.0.

This is the canonical map of the design knowledge integrated into Design OS. It consolidates the principles, research methods, disciplines, laws, craft practices, tools, references and evaluation methods gathered for high-quality digital products. It is deliberately **modular**: the knowledge belongs to this skill, but a task should load the modules that materially affect its decisions rather than flood every context with every discipline.

## 1. What this system covers

| Domain | Complete module | Existing operational guides to combine |
|---|---|---|
| Design laws, perception and cognition | `design-laws-and-principles-atlas.md` | taste-research-sourcebook.md; ethical-user-psychology.md; attention-architecture-and-density.md |
| Visual design, composition, typography, color and imagery | `visual-design-composition-typography-color.md` | typography-layout-craft.md; art-direction-and-optical-craft.md; reading-and-information-design.md |
| Branding, identity and art direction | `brand-identity-and-art-direction-system.md` | brand-canon.md; brand-affinity-and-desire.md; visual-direction-and-anti-slop-atelier.md |
| Interaction design, UX research and information architecture | `interaction-ux-research-and-information-architecture.md` | advanced-product-ux-operations.md; system-user-journeys-and-transactions.md; user-research-and-proof.md |
| Design methodologies and operations | `design-methodologies-and-operating-model.md` | component-first-design-orchestration.md; competency-stage-production.md; precision-design-operations.md |
| Motion, animation and character craft | `motion-animation-and-character-craft.md` | motion-studio-pack-2026.md; motion-3d-engineering-cookbook.md; creative-technology-playbook.md |
| Copywriting, conversion and behavioral design | `conversion-copywriting-and-ethical-behavioral-design.md` | positioning-and-copywriting.md; copy-lab-and-ethical-psychology.md; full-funnel-commercial-orchestration.md; funnel-measurement-experiments-and-release.md |
| Learning experience and game UX | `learning-experience-and-game-ux.md` | competency-stage-production.md; activation-retention-and-ethical-engagement.md |
| Design systems, accessibility, performance and QA | `design-systems-accessibility-performance-and-quality.md` | visual-regression-harness.md; visual-craft-acceptance.md; commercial-launch-evidence.md; native-interface-discipline.md |
| Reference research, components and ready-made assets | `reference-and-asset-sourcing-atlas.md` | reference-led-visual-intelligence.md; design-system-extraction.md; ethics-and-licensing.md; complete-skill-packs-routing.md |
| AI design quality, anti-slop and visual evaluation | `ai-design-quality-and-visual-evaluation.md` + `ai-slop-evolution-watch.md` + `complete-slop-catalog-routing.md` | 575-pattern visual/behavioral dataset in `vendor/slop-patterns/`; complementary P0–P6 snapshot in `vendor/anti-ai-slop-muris11/`; anti-slop-composition.md; independent-critique-and-evidence-learning.md; eval-harness.md; render-critique-repair-contract.md |

The anti-slop watch is **always-on for design work**. The 575-pattern corpus contains both surface and behavioral slop; consult its routing guide for broad audits and use the JSON progressively by category/ID rather than loading the full 1.6 MB dataset into every context. Other modules are loaded by the task matrix below. Existing guides remain authoritative where they provide more specific execution contracts; this canon adds foundational explanations and connections without replacing proven scripts, schemas, licenses or project-specific rules.

## 2. Load by task — not one giant checklist

| Task | Required knowledge before decisions |
|---|---|
| Tiny PATCH | Read only the exact relevant rule/component state and apply the always-on slop filter proportionately. No competitor research or full-canon preload. |
| Visual polish / refinement | Master index + anti-slop watch + visual design + relevant brand or interaction module + visual craft acceptance. |
| New landing / major marketing redesign | Master index + anti-slop watch + laws + visual design + brand/art direction + interaction/IA + conversion/copy + reference/assets + AI evaluation. Add methodology and design-system modules when implementation is substantial. |
| Whole product / app redesign | Master index + anti-slop watch + laws + visual design + brand + interaction/IA + methodology + design-system/accessibility/quality + AI evaluation. Add learning/game UX for educational products and conversion for commercial surfaces. |
| Brand identity / rebrand | Laws + anti-slop watch + visual design + brand/art direction + reference/assets + AI evaluation. |
| Motion-heavy website or character animation | Laws + anti-slop watch + visual design + brand + motion/character + design-system/accessibility/performance + AI evaluation. |
| Educational product | Laws + anti-slop watch + visual design + interaction/IA + learning/game UX + accessibility/quality + brand. |
| Dashboard / data-heavy product | Laws + anti-slop watch + visual design + interaction/IA + design systems/accessibility/quality, plus data-visualization guidance. |
| Pricing, checkout, onboarding or acquisition funnel | Laws + anti-slop watch + interaction/IA + conversion/copy/behavior + ethics + design systems/quality + competitor reconstruction. |
| Research-only request | Relevant laws, methods, reference/assets and research sources; report only what was actually inspected. |

For flagship redesigns, read the relevant module bodies; the table is not a substitute. For small patches, read only the pertinent subsection. A catalog entry or upstream link is not a tool that has been installed or executed.

## 3. Evidence classes — do not flatten knowledge into "laws"

- **STANDARD / REQUIREMENT:** formal criterion or platform specification, such as WCAG. Verify current version and applicable conformance level.
- **EMPIRICAL EFFECT:** finding observed under specified conditions. State context and limitations; it does not guarantee the same effect in every product.
- **USABILITY HEURISTIC:** practical review rule that helps detect risk. It is not proof of user failure.
- **DESIGN PRINCIPLE:** normative craft concept such as contrast, hierarchy, rhythm or balance. It guides judgment; it is not a behavioral law.
- **MODEL / FRAMEWORK:** structured reasoning method such as Jobs to Be Done, Double Diamond or AIDA. It is useful where appropriate, not a universal formula.
- **CONVENTION / MENTAL MODEL:** pattern users may already know. Keep familiar controls predictable unless evidence supports changing them.
- **AESTHETIC HYPOTHESIS / TASTE:** creative preference or art-direction proposal. Judge it against the brief and rendered artifact, not as science.

Do not call every mnemonic, marketing maxim or historical observation a scientific law. Do not quote an effect without describing its mechanism and a possible failure mode.

## 4. Universal application contract

For each consequential design decision, trace:
1. **User/job:** who is doing what, in what context?
2. **Observed issue/opportunity:** what was actually seen, measured or supplied?
3. **Principle:** which principle, standard, pattern or hypothesis applies?
4. **Mechanism:** how should it improve understanding, action, trust, memory, learning or delight?
5. **Implementation:** what changed in the rendered interface?
6. **Countercheck:** when could this principle be harmful or inappropriate?
7. **Evidence:** screenshot, browser interaction, assistive technology, human research or analytics.

A principle that cannot change an implementation decision or test is name-dropping. Not every pixel needs a citation; major decisions need a clear rationale.

## 5. Design as a connected system

Design quality emerges from strategy (purpose, audience, category, differentiation and honest value); perception (attention, hierarchy, visual encoding and cognitive load); expression (brand, art direction, typography, color, form, imagery and motion); behavior (affordances, interaction, navigation, state, feedback and error recovery); communication (information design, UX writing, product copy and proof); learning (motivation, practice, feedback, progression and transfer); engineering (tokens, components, responsive behavior, accessibility, performance and reliability); and evidence (research, testing, observation, comparison and measured outcomes).

A change in one layer must be checked against the others. Animated hero may improve brand memory while worsening comprehension, accessibility or performance. The right outcome depends on the actual job and evidence.

## 6. Conflict resolution

Use this order:
1. User's explicit brief, protected identity, scope and authorized constraints.
2. Product truth, safety, privacy, rights, accessibility and technical invariants.
3. Verified user evidence, task performance and applicable standards.
4. Approved product/brand/design canon.
5. Context-specific research and competitor observations.
6. General principles, heuristics and frameworks.
7. Individual taste and speculative trends.

A "law" never overrides user agency, truth, accessibility or the actual task. Competitor popularity never proves its design is right. A skill or website is input, not authority.

## 7. Completion bar

The design is not complete until the intended task works; hierarchy and brand expression are visible in rendered pixels; relevant empty/loading/error/offline/permission/long-content states are addressed; applicable principles are applied contextually; keyboard, assistive technology, contrast and reduced-motion requirements are checked; performance and runtime errors are checked; external components/assets have verified licenses and provenance; the result is compared to real references without copying protected expression; the evaluator inspects rendered results and reports limitations; and claims distinguish self-review, independent review, user research and measured outcomes.

## 8. Core source paths

For visual perception/usability, start with NN/g and Laws of UX. For accessibility, W3C WCAG 2.2 and WAI-ARIA Authoring Practices. For product interaction, combine Apple HIG, Material Design, GOV.UK and IBM Carbon. For brand, use the approved brand canon and distinctive-asset research. For education, use CEFR and learning-science sources. For motion, combine classic animation principles with platform interaction guidance. For implementation, use web.dev, MDN and current stack documentation.

See each module for source lists, application rules and limitations. See `reference-and-asset-sourcing-atlas.md` for inspiration galleries, product-flow libraries, component registries and asset sources. See `ai-slop-evolution-watch.md` for the evolving anti-slop taxonomy, source confidence, third-wave caveats and update protocol.
