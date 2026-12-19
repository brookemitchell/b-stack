---
name: building-domain-glossaries
description: "Builds and critiques internal project glossaries. Use to define domain terms, uncover ordinary words with special meanings, or test which core concepts explain a project’s claimed advantage. Skip marketing copy, general terminology primers and API references."
---

# Building domain glossaries

Keep a term only if it explains how the project delivers its purpose or what would make its central claim true. What specific decision or prediction would someone get wrong using the everyday or textbook meaning? If you cannot name one, cut the term. A useful distinction can survive even when the business case fails.

## Find the distinctions

Start with the decision the project lets someone make differently. Trace one real case and its closest near miss through current rules, examples, tests and results. Look for ordinary verbs and nouns where changing one fact changes who may act, what counts, what the system predicts or how success is measured. Search failed experiments and rejected alternatives too.

Treat a remembered phrase as a clue. Search variants and follow the described behaviour. Check who observes whom, which way the effect runs and what stays fixed. Split a phrase that conflates mechanisms. Merge aliases for the same rule. If a consequential distinction has no agreed name, propose one and label it “(proposed term)” rather than passing it off as established.

## Try to disprove each entry

- Can the definition alone tell a newcomer which of the two cases qualifies and what changes? If both fit, narrow it or cut it. Drop names, slogans, infrastructure and familiar industry terms that carry no extra local rule. No minimum count.
- Locate the source that decides the boundary. Use the current implementation for behaviour, the adopted decision for policy and the measured comparison for performance. If sources disagree, scope the definition to what holds and flag the conflict separately.
- **What could still be false if every existing test passed?** For each central claim, look for a concrete case where the checks pass but the promised outcome fails. Identify exactly what the checks measure and what they miss. Label hypothetical cases as such.
- Ask what a simpler alternative would do on the same case. Distinguish a foundational idea from a demonstrated advantage. Look for where the advantage disappears or reverses. A missing comparison leaves the claim open; a failed comparison rules against it in that setting.

## Deliver two separate things

**Glossary:** definitions only, plus the hidden pins and retired-terms section described below. Use the project’s own term and one or two plain sentences giving the local rule and its consequence or nearest exclusion. Group by project when needed. Scope experimental terms to the experiment. For a design, define the agreed rules as design constraints without implying they work today. Keep one canonical glossary, in the project's repository when it has one; anywhere else, link to it or quote its entries word for word, because a paraphrased copy drifts.

Example from a lending library:

**Return.** The point when staff check an item back into circulation. Dropping it in the overnight box ends late fees but leaves the item unavailable to the next borrower.

**Critique:** outside the glossary, cite the decisive evidence for the distinctions. Lead with the most costly wrong inference, including one the project itself makes if warranted. Say what the evidence supports, what it contradicts or leaves untested, and the smallest comparison or decision that would settle the gap. If nothing qualified, explain why here. Honour requests for definitions alone.

## Pin entries so refreshes catch drift

Under each entry, add a one-line hidden pin naming the deciding source you located and the case pair you traced, such as `<!-- pin: src/loans.py · checkin @ abc1234; yes: staff scan the item; near miss: the overnight box -->`. Pin the commit you checked the sources at. Name every file whose edit could flip either case, including callers that pass the deciding value, joined with ` + `. The optional symbol is a literal string from that file.

On refresh, run this skill's checker as `python3 -I <skill-directory>/scripts/check_pins.py GLOSSARY.md [REPO_ROOT]`. It lists entries whose pinned files changed since the pin commit or whose file or symbol has gone. Rerun only those case pairs against the current source; a case that changes classification means the meaning drifted. Repair by splitting, merging aliases into the dominant term (naming the others in the entry), rescoping, or retiring. Retired terms move under a final `## Retired and unofficial terms` heading as one-line tombstones giving the date, reason and replacement, alongside remembered phrases that were never project terms. Re-pin each checked entry at the current commit. Then search the project for each repaired term and report prose that still uses the old meaning in the critique. Preserve unrelated reference material in the glossary.

Across projects, use `across-the-board` to establish scope. Compare the rules before sharing vocabulary: the same word can hide different decisions, and different words can hide the same assumption. Report coverage and gaps without copying private details into another project.
