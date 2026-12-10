# Design systems, accessibility, performance and implementation quality

Load for design-system creation, component libraries, full product implementation, responsive interfaces, accessibility review, visual regression, production readiness and maintainability. Combine with **visual-regression-harness.md**, **commercial-launch-evidence.md**, **native-interface-discipline.md**, **implementation-quality.md** and the current stack's official documentation.

## 1. Design-system architecture

A design system connects design decisions to reusable implementation. It is more than a component library or token file.

Typical layers:
1. **Foundations:** color primitives, typography, spacing, grid, shape, elevation, motion, icon and illustration rules.
2. **Semantic tokens:** text, surfaces, actions, borders, status, focus, selection and domain-specific meaning.
3. **Component tokens:** local values where a component genuinely needs a stable variant.
4. **Primitives:** accessible controls and layout elements.
5. **Components:** composed elements with documented anatomy, variants and states.
6. **Patterns:** repeated solutions to user jobs, such as forms, pricing, navigation and lesson flows.
7. **Templates / pages:** full experiences assembled for a task and content model.
8. **Governance:** ownership, versioning, deprecation, documentation and migration.

Use token names that describe role rather than appearance. Keep primitive values distinct from semantic meaning: `gold-500` is primitive; `action-primary` is semantic.

## 2. Components and variants

For every shared component, document purpose and when not to use it, anatomy/content constraints, variants/sizes, responsive behavior, interaction states, keyboard/screen-reader behavior, loading/error/disabled/success, motion/reduced-motion, localization/long content, test cases and owner.

Avoid too many tiny components that cannot be maintained and one generic component overloaded with dozens of unclear booleans. Use composition and clear APIs. Reuse patterns where user jobs are equivalent. Do not force every page into the same card or section template.

## 3. Design-system methods

- **Atomic Design:** atoms/molecules/organisms/templates/pages; a mental model, not an engineering law.
- **Design tokens:** portable decisions shared across tools and layers.
- **Design Tokens Community Group / DTCG:** standard vocabulary and interchange format; verify current spec.
- **Component-driven development:** isolate, document and test meaningful components/states.
- **Headless primitives:** separate interaction/accessibility from presentation when appropriate.
- **Composition patterns:** build complex experiences from interoperable pieces rather than one monolith.
- **Single source of truth:** approved brand/tokens should not drift between design and code.
- **Governance:** document changes and migrate deliberately; do not silently break shared components.

## 4. Accessibility as a design constraint, not a final audit

Use WCAG 2.2 at the required conformance level and platform conventions. Check:
- semantic structure and headings;
- accessible names, roles, values and state;
- keyboard access and visible focus;
- logical focus order and focus management in dialogs;
- text/non-text contrast;
- color not used as the only signal;
- reflow and zoom without loss;
- target size and spacing under applicable criteria;
- captions, transcripts and alternatives for media;
- reduced motion;
- form labels, instructions and error identification;
- screen-reader announcements for dynamic status;
- accessible authentication and recovery;
- localization, bidirectional text and language attributes.

Automated tools catch some issues only. Combine automated scanning, keyboard-only interaction, screen-reader checks when available and human task review. Do not claim full WCAG compliance because an axe scan passes.

## 5. Responsive and adaptive implementation

Design content-first breakpoints. Test real small devices/viewport widths, long translations, zoom, touch and keyboard. Recompose hierarchy rather than shrinking desktop. Avoid horizontal overflow, fixed-height clipping, sticky elements hiding actions, hover-only affordances and unusable mobile nav.

## 6. Performance is part of visual quality

Optimize perceived and actual performance:
- image format, responsive sizing, compression and appropriate loading priorities;
- avoid layout shifts and oversized media;
- reserve dimensions for content that loads later;
- reduce unnecessary JS, fonts and animation engines;
- use GPU-heavy effects only when they justify the cost;
- lazy-load non-critical assets without delaying above-the-fold proof;
- honor network/device constraints;
- measure Core Web Vitals in the appropriate environment.

A local Lighthouse run is not field CWV. Report lab data and real-user data separately.

## 7. Visual and functional QA

Inspect real rendered pixels at representative viewport sizes and states. Test navigation, forms, success/error/recovery, empty/loading, permissions, offline/slow network where relevant, reduced motion, focus, zoom, long content, translations and real tasks.

A successful build/test suite is not evidence that the design is beautiful, usable, accessible in every case or commercially effective. Visual regression detects differences, not quality. Human/expert review and user research remain distinct.

## 8. Sources

- W3C WCAG 2.2: https://www.w3.org/TR/WCAG22/
- WAI-ARIA Authoring Practices: https://www.w3.org/WAI/ARIA/apg/
- Apple HIG: https://developer.apple.com/design/human-interface-guidelines/
- Material Design: https://m3.material.io/
- IBM Carbon: https://carbondesignsystem.com/
- Atlassian Design System: https://atlassian.design/
- Adobe Spectrum: https://spectrum.adobe.com/
- GitHub Primer: https://primer.style/
- GOV.UK Design System: https://design-system.service.gov.uk/
- Design Tokens Community Group: https://www.designtokens.org/
- web.dev performance: https://web.dev/learn/performance/
- MDN Web Docs: https://developer.mozilla.org/
