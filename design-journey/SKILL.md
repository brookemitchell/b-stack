---
name: design-journey
description: "Audits task friction or designs and improves multi-step user flows from entry through recovery and completion. Use for journey critiques, specs, prototypes and implementation, not visual polish alone."
---

# Design a journey

Name the user, starting state, goal, observable completion and constraints. **Audit** an existing flow and stop at the handoff. **Improve** an existing flow by auditing first, then designing from the handoff. **Start fresh** from requirements and labelled hypotheses, not invented findings or ratings. Implement only when requested.

## Audit

Exercise the critical path and likely failure branches. Record actions, step, state, viewport and input. Check orientation, decisions, target acquisition, feedback and recovery across transitions. Seek contradictory evidence in alternate states, research or analytics. Psychology suggests hypotheses, not proof or universal thresholds. Check accessibility against actual semantics and applicable standards.

Rank by harm first, then confidence. Explain both:

- Severity: critical for blockage, unsafe or irreversible harm or exclusion; high for likely serious failure; medium for recoverable friction; low for local clarity.
- Confidence: high for repeated, corroborated observations; medium for reproduced behavior with inferred impact; low for weak support needing validation.

Return only reproduced problems in the handoff. If none, say so. Note untested paths separately.

```yaml
journey_handoff:
  - finding: "problem and impact"
    journey_step: "step and reproduction conditions"
    evidence: {observed: [], inferred: [], contradictory: []}
    severity: high
    confidence: medium
    desired_outcome: "what changes for the user"
    constraints: []
    acceptance_criteria: []
```

## Design and verify

Map the shortest successful path as **action → truthful response → next choice**. Group by intent, favor recognition over recall, preserve expert paths. Use familiar controls, one clear primary action and distinct destructive actions. Show status, costs, consent and consequences before commitment. No coercion, fake urgency or progress, artificial delays, compulsive loops or obstructed cancellation.

Specify applicable empty, disabled, loading, success, error, interrupted, cancel, retry, undo, resume and return states. Preserve context. Use plain headings only where useful, no decorative slogans or eyebrows, no all caps except proper names and acronyms.

For implementation, reuse the stack and design system. Replay acceptance criteria on desktop and mobile. Check keyboard and focus order, touch and pointer targets, semantics, contrast, reduced motion, persistence and recovery. Run relevant automated checks. Separate verified outcomes from hypotheses and trade-offs.

Informed by [Jon Yablonski](https://jonyablonski.com/)’s [Laws of UX](https://lawsofux.com/) ([CC BY-NC-ND 4.0](https://lawsofux.com/info/)). Use source definitions and preserve attribution when citing them.
