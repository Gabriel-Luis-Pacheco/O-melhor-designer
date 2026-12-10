# Interaction design, UX research and information architecture

This is the foundational playbook for interfaces, product flows, complex apps, onboarding, forms, navigation, settings, account areas and system states. Use with **advanced-product-ux-operations.md**, **system-user-journeys-and-transactions.md**, **user-research-and-proof.md**, **reading-and-information-design.md** and **privacy-trust-and-consent-ux.md**.

## 1. Start from people and tasks

Define:
- user groups and relevant abilities;
- real context, device and constraints;
- primary job and desired outcome;
- frequency, risk and reversibility;
- current alternatives and workarounds;
- what users know before arrival;
- what they need to know to act safely;
- what success means in observable terms.

Use Jobs to Be Done as a lens on context, progress and alternatives; do not force every request into a slogan. Distinguish the user's job from the product's feature list.

## 2. Research methods and when to use them

| Method | Best for | Important limit |
|---|---|---|
| Desk research / support log review | Understanding known issues, terminology and existing evidence | Existing data may be biased or outdated. |
| Stakeholder interview | Discovering constraints, goals and decision context | A stakeholder is not automatically the end user. |
| User interview | Exploring motivations, language and workarounds | Self-report does not prove actual behavior. |
| Contextual inquiry / observation | Seeing tasks in the real environment | Requires consent, privacy care and suitable sampling. |
| Diary study | Understanding behavior over time | High participant burden; interpretation needs care. |
| Survey | Quantifying answers to well-defined questions | Poor sampling or question wording can mislead. |
| Usability test / think-aloud | Finding task friction and comprehension failures | Small qualitative samples diagnose; they do not estimate market-wide rates. |
| First-click test | Checking whether users find a target action | It does not prove the whole journey is usable. |
| Five-second test | Checking first-impression comprehension | It is not a complete brand or conversion measure. |
| Card sorting | Exploring how people group and label concepts | Results depend on participant mix and task. |
| Tree testing | Testing information architecture without visual styling | It does not test full interaction or visual hierarchy. |
| Heuristic evaluation | Finding known usability risks | It is an expert review, not a user test. |
| Cognitive walkthrough | Predicting learnability for a defined first-time task | Findings are hypotheses to validate. |
| Analytics / funnel analysis | Locating drop-off and behavioral patterns | Correlation does not explain why people leave. |
| A/B experiment | Comparing variants under controlled conditions | Needs sufficient sample, valid instrumentation and guardrails. |
| Accessibility audit | Identifying technical and usability barriers | Automated scans alone are incomplete. |

Always record sample, method, date, task, environment, uncertainty and consent. Never invent users or describe an agent simulation as user research.

## 3. Product discovery and service design

Use methods as appropriate:
- **Double Diamond:** discover, define, develop, deliver; diverge and converge deliberately.
- **Design Thinking:** understand people, frame the problem, explore, prototype and test.
- **Lean UX:** formulate assumptions, build the smallest useful experiment and learn from evidence.
- **Jobs to Be Done:** understand the progress a person seeks in a context and the alternatives they compare.
- **Journey mapping:** describe stages, tasks, questions, emotions, barriers and handoffs.
- **Service blueprint:** connect the visible interface to backstage people, processes, systems and failure points.
- **Task analysis:** break a user goal into actions, decisions, dependencies and exceptions.
- **Cognitive walkthrough:** simulate whether a first-time user can identify the correct action and understand feedback.

Do not run a workshop ritual for its own sake. Choose the smallest method that resolves the actual uncertainty.

## 4. Information architecture and navigation

Organize around user goals, not internal org charts or the number of features.

Build:
- content and object inventory;
- relationships, prerequisites and permissions;
- task architecture;
- navigation labels;
- routes and deep links;
- search and filtering where needed;
- cross-links and return paths;
- empty, missing and error states.

Evaluate task, progressive and hybrid navigation architectures when a whole product is hard to understand. Use card sorting and tree testing when user-facing categories are genuinely uncertain. Check information scent: does the label predict what is behind it?

Keep primary navigation small enough to understand, but do not enforce a fixed number if the product's real jobs require more. Icons should support labels, not replace ambiguous language. Always communicate location, available actions and what happens next.

## 5. Interaction design fundamentals

For every control, define:
- semantic role and intended action;
- default and selected states;
- hover only where hover exists;
- focus-visible and keyboard behavior;
- pressed/active feedback;
- disabled state and reason;
- loading and pending behavior;
- success and error response;
- reversibility, cancel and undo;
- persistence and refresh behavior;
- permission and offline behavior;
- mobile/touch behavior;
- accessible name and status announcement.

Use native links for navigation and buttons for actions. Do not make a decorative div clickable. Match control to task: radio for one choice, checkbox for independent choices, switch for immediate binary settings, segmented control for a small number of mutually exclusive views, tabs for related peer content, dialog for a focused interruptive task.

## 6. Forms and decision flows

- Ask only for information that changes the experience or transaction.
- Explain why sensitive or unusual information is needed.
- Group fields by meaning and sequence.
- Use the correct input type, autocomplete and mobile keyboard.
- Label fields explicitly; placeholders are not labels.
- Validate at an appropriate moment and preserve valid input.
- Put errors beside the affected field and in a summary where needed.
- State how to recover from failure.
- Disclose required terms before commitment.
- Avoid resetting a form after a recoverable error.
- Use a confirmation only for high-impact or irreversible actions.
- Show the actual outcome after submission.

A short form is not automatically better if it hides price, consent, eligibility or consequences.

## 7. Feedback, errors and recovery

Make the difference clear between:
- user input error;
- business-rule restriction;
- network/service failure;
- permission denial;
- unavailable device;
- empty data;
- asynchronous processing;
- successful completion.

Feedback must be specific, near the relevant action, timely and accessible. Preserve work after recoverable errors. Avoid false progress indicators, fake typing, endless spinners and generic "something went wrong" messages when the cause is known.

For voice and media input, design permission-pending, denied, unavailable-device, recording, processing, playback, interruption and retry states. Visual status must correspond to real system events, not demonstration timers.

## 8. Design for trust, privacy and control

Users should understand:
- what data is collected;
- why it is needed;
- how audio, camera, location or files are used;
- whether the interaction is recorded or retained;
- which actions are reversible;
- what payment, renewal and cancellation mean;
- how to access support and recover accounts.

Consent is not a visual checkbox trick. Use the specific privacy and transaction references when the interface touches sensitive data, payments, identity or permissions.

## 9. Test the real task, not the pretty screen

Define representative tasks and observe:
- completion / failure;
- time and steps where useful;
- first wrong turn;
- hesitation and uncertainty;
- error and recovery;
- confidence and comprehension;
- keyboard and assistive technology use;
- outcome correctness.

A five-second test, preference test, first-click test, moderated usability study and A/B test answer different questions. Do not call them interchangeable. A design can look preferred and still fail a task.

## 10. Sources

- NN/g UX research methods: https://www.nngroup.com/articles/which-ux-research-methods/
- NN/g usability testing: https://www.nngroup.com/articles/usability-testing-101/
- NN/g card sorting: https://www.nngroup.com/articles/card-sorting-definition/
- NN/g tree testing: https://www.nngroup.com/articles/tree-testing/
- NN/g cognitive walkthrough: https://www.nngroup.com/articles/cognitive-walkthroughs/
- GOV.UK Service Manual: https://www.gov.uk/service-manual
- GOV.UK Design System patterns: https://design-system.service.gov.uk/patterns/
- Apple HIG: https://developer.apple.com/design/human-interface-guidelines/
- WAI-ARIA Authoring Practices: https://www.w3.org/WAI/ARIA/apg/
- Nielsen Norman Group heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/
