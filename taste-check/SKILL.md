---
name: taste-check
description: "Reviews rendered UI for visual polish and generic patterns. Use for taste checks, slop checks and aesthetic critiques. Audit only unless fixes are requested."
license: MIT
metadata:
  upstream: https://github.com/Leonxlnx/taste-skill
  upstream-path: skills/redesign-skill/SKILL.md
  upstream-revision: 717446e07a78d4e6d7918b1fde1a263378eebac9
---

# Taste check

**Audit first.** Judge the screen against the brief, product purpose, accessibility and existing design system. A familiar pattern isn’t a defect or proof of AI authorship. A dense dashboard and a campaign page need different rhythms.

1. Inspect the stack and styling conventions. Load the browser skill before browser work. Capture and inspect desktop and mobile renders plus relevant hover, pressed, focus, loading, empty and error states. If blocked, separate source observations from unverified impressions.
2. Find where hierarchy breaks: competing accents, weak type scale, misaligned comparisons, repetitive cards, misleading placeholders or missing feedback. For a deeper pass or targeted fixes, read [reference/diagnostics.md](reference/diagnostics.md).
3. Give a verdict and what to keep. Rank only consequential findings: **location → observed evidence → impact → smallest fix**. Separate functional and accessibility defects from taste. If nothing warrants change, say so.

Only edit when asked. Preserve brand, routes, behavior and facts. Label synthetic demos; never invent names, dates, prices, metrics or endorsements to seem credible. Use the existing stack, check dependencies and Tailwind version before changes, and use vanilla CSS without a framework. Test each change, re-inspect the same views and share final screenshots.

Adapted from Leonxlnx’s Redesign Skill with audit-first, rendered evidence and truthful content safeguards. See LICENSE.
