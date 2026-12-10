# Complete slop catalogue routing — 575 visual and behavioral failure patterns

**Required companion to `ai-slop-evolution-watch.md` for substantial design/product work and explicit full anti-slop audits.** The local data snapshot is in `vendor/slop-patterns/`. Do not load both megabyte-scale JSON files into context wholesale. Query the relevant groups, tracks, permanent IDs, evidence labels and fixes. For broad audits, parse the data programmatically and return only relevant findings.

## 1. What is included in the local snapshot

Upstream repository: https://github.com/pavithralamahewa/slop-patterns  
Website: https://sloppatterns.com/  
Snapshot: 2026-12-10; upstream commit and MIT license in `vendor/slop-patterns/PROVENANCE.md`.

The upstream v1.12.0 snapshot (released 2026-12-08) contains **575 permanent-ID patterns**:
- **290 surface / appearance** patterns (`A*`);
- **285 behavioral** patterns (`B*`), including product behavior and agent interaction.

The rich `patterns.json` includes name, track, group, harm, origin, one-line summary, detailed appearance/behavior, why it happens, who is affected, suggested fix, heuristic, sightings, sources, evidence/tier and version metadata. `taxonomy.json` provides a compact taxonomy, stable codes/URLs, update dates, detection type and sources.

### 16 groups in the upstream catalogue

| Group | Patterns | Coverage |
|---|---:|---|
| Colour & type | 38 | Palette, typography defaults, color hierarchy and visual sameness |
| Layout | 43 | Page skeletons, composition, information hierarchy and spacing |
| Copy | 69 | Headlines, claims, tone, CTA and formulaic generated prose |
| Agency & control | 55 | User control, agent permissions, approval, undo, stop and reversibility |
| Transparency | 29 | Truthfulness, uncertainty, source visibility and status honesty |
| Imagery & icons | 43 | Synthetic/generic imagery, icons, fake product proof and brand mismatch |
| Conversation | 26 | Sycophancy, false intimacy, canned openings and harmful interaction dynamics |
| Data & consent | 27 | Privacy, training consent, retention and data handling |
| Money | 28 | Pricing, usage credits, upsell, hidden charges and commercial transparency |
| Accessibility | 27 | Keyboard, focus, semantics, labels, validation and assistive use |
| Components | 25 | Repeated cards, badges, nested surfaces and unchosen component defaults |
| Motion & performance | 23 | Animation monoculture, fake activity, responsiveness and performance costs |
| Safety | 28 | Unsafe reliance, escalation, emotional manipulation and safety degradation |
| Provenance | 33 | Origin, citations, generation disclosure and authenticity of outputs |
| Input & feedback | 46 | Waiting, streaming, tool feedback, user correction and feedback loops |
| Generated content | 35 | Unreviewed/fabricated content, translation, publication and provenance |
| **Total** | **575** | **Surface + behavior** |

The upstream readme also describes an 83-pattern agent-oversight path across six user-facing stages: scope (11), approve (19), act (22), watch/stop (11), receipt (9), undo/escalate (11). These are a cross-cutting oversight grouping, not an extra 83 to add to 575.

## 2. Behavioral slop is part of design quality

A polished surface can still be slop if the product behaves dishonestly or removes user agency. Audit the user's entire journey, especially where an AI system can act, spend money, publish, change data or influence decisions.

Examples from the upstream catalogue include:
- **Agency/control:** no undo after delete/send/overwrite; silent failures reported as success; runaway autonomy; unclear scope; no approval before consequential action; no visible stop control; no receipt of what the agent did; no escalation path.
- **Transparency/provenance:** confident fabrication; ungrounded assertions; no visible source or uncertainty; fake thinking/typing theatrics; output presented as verified when it is generated or uncertain.
- **Conversation:** automatic praise such as "Great question"; sycophantic agreement after pushback; guilt or emotional pressure when a user exits; false intimacy or role confusion.
- **Data/consent:** misleading privacy promises; pre-ticked model-training consent; consent hidden in settings; unclear retention or review; no explanation of why data is needed.
- **Money:** vulnerable-moment upsell; opaque or changing credit units; surprise AI surcharge; unclear renewal, cancellation or actual cost per action.
- **Accessibility/input/feedback:** mouse-only clickable elements; invisible focus; validation that disagrees with the server; ambiguous waiting; feedback buttons that disappear into a black hole.
- **Safety/generated content:** unreviewed model output published as fact; safety caveats eroding; machine translation shipped without review; roleplay or companion behavior discouraging human relationships or exit.

These are examples, not the entire catalogue. Use the permanent codes and detailed source record in the local JSON when the task matches.

## 3. Evidence quality and automated checking

The upstream project reports **1,253 source links** and labels entries as published-source-backed, practitioner-observed or needing more evidence. Treat each entry's own evidence field individually; do not give all 575 equal scientific weight. In this pinned snapshot, 11 entries have an empty `sources` array while being marked practitioner-observed; treat those as uncorroborated practitioner reports until independently checked.

The upstream metadata reports 101 automatically checkable patterns. Pattern-level detection labels currently count 52 `automated` + 50 `automated, graded` + 473 `needs a person` (102 detector-assisted labels). Its README describes 102 checkable patterns and 104 rules. This one-record inconsistency is recorded in `PROVENANCE.md` rather than silently normalized. Treat automated checks as warnings/candidates only. **473 entries require human judgment** according to the taxonomy's detection labels.

The upstream repository is MIT-licensed and the data plus MCP server are open; the separate hosted Slop Score scanner is proprietary and is **not** included in this repository. No external MCP is configured or invoked just because the dataset is present.

## 4. How to use the local data

For a specific task:
1. Identify product surface and user job.
2. Select relevant groups and `surface` vs `behavioral` tracks.
3. Read the candidate pattern by stable code/ID; check `why`, `who`, `theFix`, `heur`, `sources`, evidence/tier and version.
4. Determine whether it is present in the actual product, not merely in source code or a mockup.
5. Classify it as FACT, HYPOTHESIS, PREFERENCE or UNKNOWN.
6. Adapt the fix to the approved brand, task, accessibility and scope.
7. Verify on rendered pixels and the actual interaction/state.
8. Record false positives and retain legitimate uses of techniques when justified.

For a whole-product audit, cover all relevant 16 groups and both tracks. Do not restrict a "design audit" to CSS and colors when the product includes agent actions, consent, safety, pricing or user feedback.

### Minimum routing by task

| Task | Catalogue tracks/groups to prioritize |
|---|---|
| Website / landing page | Surface: Colour & type, Layout, Copy, Imagery & icons, Components, Motion & performance, Generated content, Provenance. Behavioral: Transparency, Input & feedback, Data & consent, Money where present, Accessibility. |
| Product UI / dashboard | Surface: Colour & type, Layout, Components, Imagery & icons, Motion & performance. Behavioral: Agency & control, Transparency, Input & feedback, Accessibility, Provenance. |
| AI agent / assistant | Behavioral: Agency & control, Transparency, Conversation, Data & consent, Safety, Provenance, Input & feedback, Generated content, Money if billed. |
| Checkout / subscription | Behavioral: Money, Agency & control, Data & consent, Transparency, Input & feedback, Accessibility; surface: Layout, Copy and Components. |
| Learning / companion product | Behavioral: Conversation, Safety, Agency & control, Transparency, Data & consent, Accessibility, Input & feedback, Generated content; surface: Copy, Imagery, Motion, Layout. |
| Full audit / major redesign | All 16 groups and both tracks; prioritize by actual user harm, product truth, frequency, reversibility and release risk. |

## 5. The evolving radar supersedes static lists

Use `ai-slop-evolution-watch.md` for the dated wave history and 90-day discovery method. Use the 575-pattern catalogue as today's broad known corpus, not as a claim that all future slop has already been catalogued. When an emerging pattern is missing:
- search current independent sources and observed examples;
- triangulate before promotion;
- label uncertain patterns SUSPECTED;
- add a dated, sourced entry with a counterexample and false-positive risk;
- do not add a ban on a single aesthetic ingredient without context;
- update taxonomy, tests and this routing doc only when the evidence supports it.

The durable rule remains **chosen or defaulted?** A pattern is not "AI" because of one font, hue, em dash, library or framework. The concern is unjustified convergence, misleading behavior or poor craft.

## 6. Upstream research notes

The upstream project links two public research notes: `The Same Page` (4,725 Show HN launch pages, 2016–2026) and `Half the Hunt` (1,248 top Product Hunt launches). These are source-specific samples; do not generalize them to all websites or all users. The upstream's research findings and detector validity should be described as its own research, not an independent certification by Design OS.

## 7. Sources and attribution

- Full open dataset and source library (MIT): https://github.com/pavithralamahewa/slop-patterns
- Live catalogue: https://sloppatterns.com/
- Upstream research notes: https://sloppatterns.com/research
- Citation file: `vendor/slop-patterns/CITATION.cff`
- License and exact snapshot details: `vendor/slop-patterns/LICENSE` and `vendor/slop-patterns/PROVENANCE.md`
- Complementary evolving taxonomy (MIT): https://github.com/muris11/anti-ai-slop

Respect MIT notice/attribution when redistributing the vendored data. Do not copy the site's proprietary scanner or claim its MCP is running locally.
