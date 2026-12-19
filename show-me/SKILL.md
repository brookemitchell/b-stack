---
name: show-me
description: "Explains a topic visually when asked to show how it works, draw the flow or visualize a change. Not for proving that it works."
license: MIT; see LICENSE.txt for the HumanLayer source notice.
---

# Show me

“Show me how it works” needs a picture. “Show me it actually works” needs execution and evidence: use `irrefutable-proof` or `proving-changes`.

Infer the topic from context; ask only if missing. Check source material for real names, ownership, order, boundaries and failure paths. Mark unknowns, proposals and illustrative data. Pick one view:

- Logic → pseudocode. Runtime → call tree marking async boundaries. Ownership → shallow component or file tree with state and paths.
- Change → focused before/after. For actual diffs, copy decisive lines, use Amp’s `file` attribute and link source. Give complete small blocks for copyable targets.
- Relationships → load `creating-artifacts` for an interactive diagram with labelled arrows. Mermaid only on request.

Skip the preamble. Put the takeaway or trade-off beside the visual in one or two sentences. Group related comparisons in one labelled gallery.

## When layout or interaction matters

Use `creating-artifacts` for one self-contained visual with inline styles, scripts and data. Reuse an existing artifact for the same subject.

Check semantics, contrast, keyboard focus and reduced motion. Render at narrow and wide widths, inspect clipping and test controls. Disclose if not rendered. Embed the returned artifact URL. Preserve access restrictions and distinguish mockups from product evidence.

Adapted for Amp from [HumanLayer’s show-me](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md), copyright 2026 HumanLayer, MIT.
