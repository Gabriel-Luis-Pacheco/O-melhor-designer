# Visual design, composition, typography, color and graphic craft

Load this guide for visual redesign, art direction, layout, component styling, brand systems and full-page composition. For execution details, also use **typography-layout-craft.md**, **art-direction-and-optical-craft.md**, **reading-and-information-design.md** and **visual-craft-acceptance.md**.

## 1. Start with meaning, not decoration

Before choosing a font, color or grid, define:
- the user and task;
- the most important message or content object;
- the intended reading/interaction order;
- the brand's confirmed visual assets and constraints;
- the evidence or demonstration that makes the content credible;
- the emotional register appropriate to the task;
- the responsive and accessibility constraints.

The form should emerge from content, product behavior, audience and brand. A visual treatment that could be copied unchanged to five unrelated products is probably generic.

## 2. Hierarchy and composition

Build a perceptual order:
1. primary focal point;
2. contextual explanation;
3. supporting evidence or secondary controls;
4. next action;
5. details available when needed.

Use scale, contrast, position, grouping, color, density, image crop and alignment intentionally. A viewport should not contain multiple unrelated elements shouting equally loudly.

Composition vocabulary:
- **Symmetrical balance:** stable, calm and orderly.
- **Asymmetrical balance:** distributes unequal visual weights with intention; useful for narrative tension and distinctive art direction.
- **Radial composition:** directs attention around a center; useful for maps, systems and circular processes when it matches content.
- **Grid composition:** aligns repeated content and relationships.
- **Editorial composition:** combines text and media in an intentional reading sequence.
- **Dynamic composition:** uses directional lines, movement and scale to communicate energy.
- **Frame within frame:** uses nested visual boundaries to focus attention; avoid endless nested cards.
- **Negative space:** creates separation, contrast and room for focus.
- **Visual rhythm:** variation of section density, scale, media, background and pace across a page.
- **Optical balance:** adjusts visually perceived alignment rather than trusting equal numeric offsets alone.

Rule of thirds, golden ratio and modular ratios are exploratory aids, not quality guarantees. Use the composition that communicates the content best.

## 3. Grid, spacing and rhythm

Choose a grid that supports the content:
- column grids for page structure;
- baseline grids for typographic alignment;
- modular grids for repeated content;
- nested grids for complex layouts;
- asymmetric grids when the story needs unequal emphasis.

Use a spacing scale as a system, but allow documented exceptions for optical alignment, text wrapping, touch targets and content fit. Group related content more tightly than unrelated groups. Do not use identical section padding throughout a long page merely because it is easy to code.

Responsive design is not a desktop page compressed into a column. Reconsider:
- reading order;
- crop and focal point;
- interaction type;
- navigation;
- hierarchy;
- text measure;
- sticky elements;
- density;
- thumb reach and keyboard behavior.

Breakpoints should respond to content failure and layout transitions, not arbitrary device names. Test at least narrow mobile, common mobile, tablet, laptop and wide desktop; include the project's real supported widths.

## 4. Typography as voice and information architecture

Understand the anatomy and behavior of type:
- **x-height:** apparent height of lowercase forms; affects small-size legibility.
- **cap height:** height of uppercase forms.
- **ascenders/descenders:** influence line rhythm and clipping.
- **kerning:** spacing adjustment between specific glyph pairs.
- **tracking:** overall letter spacing.
- **leading / line-height:** vertical distance between lines.
- **measure:** line length.
- **weight:** stroke darkness; perceived size changes with weight.
- **optical size:** drawing adjustments for different sizes, where supported.
- **variable axes:** weight, width, optical size and other supported dimensions.
- **figures:** proportional or tabular numbers; tabular figures help align price, time and progress columns.
- **language coverage:** glyph, diacritic, punctuation, symbol and script support.

Define type roles before choosing a family:
- display / marketing headline;
- page and section titles;
- body reading;
- UI labels and controls;
- captions and metadata;
- numbers and data;
- language-learning examples, phonetics and IPA where needed.

Choose families for voice, legibility, character, language coverage, loading and license. A popular font is not automatically wrong; a less common font is not automatically distinctive. Test real content and long translations. Avoid arbitrary line breaks, widows, cramped UI, excessive all-caps and too many near-identical sizes.

Use optical alignment deliberately: icon baselines, button labels, punctuation, title edges, visual centers, optical margins and asymmetric shapes may require small corrections. Validate with real text, not placeholder copy.

## 5. Color theory and color systems

Analyze color using:
- **Hue:** color family.
- **Lightness/value:** perceived brightness.
- **Chroma/saturation:** intensity.
- **Contrast:** perceptual difference that supports hierarchy and readability.
- **Temperature:** warm/cool relationships, interpreted within context.
- **Simultaneous contrast:** surrounding colors influence perception.
- **Color harmony:** relationships such as complementary, analogous, triadic and split complementary; useful exploration, not rigid formula.
- **Semantic color:** meaning attached to action, text, status and surfaces.
- **Cultural and contextual meaning:** color associations vary by audience and context.

Build palettes from a brand premise and actual use cases. OKLCH can help create perceptually more even color scales, but it is not a replacement for human visual review or contrast testing.

Use color in layers:
1. primitive palette;
2. semantic roles — canvas, surface, text, border, action, focus, success, warning, danger, information, selection and domain-specific states;
3. component tokens only when useful.

Do not assign meaning by hue alone. Pair status colors with text, icon, shape or other signal. Test normal text, large text, controls, borders, focus and disabled states against applicable WCAG criteria. Test color combinations in context and with common color-vision deficiencies.

The 60/30/10 rule, warm-vs-cool stereotypes and universal color psychology are heuristics, not laws. Avoid choosing color solely from a trend or from the competitor's palette.

## 6. Surface, shape, depth and materials

Use form as a consistent visual language:
- corner radii should have a small purposeful scale;
- nested surfaces should obey concentric geometry where appropriate;
- borders, backgrounds, spacing and shadows should not all be used to separate the same group;
- shadows should indicate a believable layer or depth relationship;
- gradients should communicate light, depth, transition, brand or data — not simply decorate empty space;
- blur and glass effects require legibility, performance and a real spatial reason;
- texture and noise should support the concept and not harm text contrast;
- shape language should be consistent across logo, illustration, controls, cards and motion.

A component library default is not a visual identity. Apply a designed skin and meaningful states.

## 7. Imagery, photography, illustration and icons

Choose a medium that carries the message:
- authentic product UI for product proof;
- photography for real human context, atmosphere or place;
- illustration for concepts, characters, education or emotional storytelling;
- diagrams for relationships and mechanisms;
- data visualization for quantitative evidence;
- 3D or motion for a physical, spatial or temporal idea;
- icons for recognizable actions and compact categories.

Image art direction specifies subject, framing, light, background, lens/angle, palette, texture, crop, depth, gesture and context. Use one repeatable illustration grammar for character, line weight, material, light and proportion. Avoid mixing unrelated stock illustrations, synthetic people and inconsistent AI imagery.

Icons need a consistent system and purpose. Use labels when an icon is ambiguous. Do not sprinkle decorative icons on every feature card. Inspect icon optical size and alignment; identical SVG viewBox dimensions do not guarantee equal perceived size.

Verify asset provenance, copyright, licenses, model/property releases where relevant, attribution and modification rights. A reference screenshot is inspiration, not a reusable production asset.

## 8. Data visualization and dense information

Design charts around the decision:
- identify the comparison, trend, distribution, relationship or part-to-whole question;
- choose the simplest chart that faithfully answers it;
- label axes, units, timeframe, source and relevant uncertainty;
- use appropriate scales and disclose truncation or transformations;
- avoid 3D effects that distort values;
- annotate key changes rather than relying on color alone;
- use a table when exact lookup matters more than pattern recognition;
- keep dashboards focused on user decisions, not decorative KPIs.

Visual integrity matters more than an impressive chart. Never invent values to fill an empty state or imply measured performance.

## 9. Responsive and multimodal visual craft

Check:
- 320–360 px narrow viewports without horizontal overflow;
- 390 px common mobile;
- tablet and laptop;
- wide desktop;
- 200% text zoom and browser zoom;
- long and short translations;
- keyboard open on mobile;
- focus and hover differences on touch devices;
- reduced-motion mode;
- dark mode only if deliberately supported;
- low-bandwidth and image-failure states.

The visual language should remain recognizable even when composition changes. Do not force the exact desktop column structure to remain on mobile.

## 10. Anti-patterns — diagnose causes, not ingredients

Potential problems include:
- identical two-column sections repeated all the way down;
- every benefit rendered as the same icon card;
- random font pairings and too many font weights;
- color accents used without semantic meaning;
- excessive borders, shadows, badges and pills;
- huge centered slogans that say little;
- images too small to prove anything;
- decorative empty space that hides content;
- inconsistent icon style;
- fake product screenshots;
- unreadable overlays and moving backgrounds;
- text that is too small or too wide;
- fixed heights that clip real content;
- components copied from a library without brand adaptation.

No individual ingredient is categorically forbidden. Gradients, cards, glass, large type, editorial serifs, maximalism, asymmetry, 3D and animation can be excellent when they express a coherent concept and survive the actual task, accessibility and performance checks.

## 11. Source paths

- NN/g visual principles: https://www.nngroup.com/articles/principles-visual-design/
- NN/g visual hierarchy: https://www.nngroup.com/articles/visual-hierarchy-ux-definition/
- Practical Typography: https://practicaltypography.com/
- Utopia fluid type and space: https://utopia.fyi/
- Refactoring UI: https://www.refactoringui.com/
- Material Design foundations: https://m3.material.io/foundations
- Apple Human Interface Guidelines: https://developer.apple.com/design/human-interface-guidelines/
- W3C WCAG 2.2: https://www.w3.org/TR/WCAG22/
- web.dev performance: https://web.dev/learn/performance/
