---
name: leaving-pr-comments
description: "Attributes and verifies GitHub issue comments, PR comments and review replies posted on the user's behalf. Excludes PR descriptions and commits."
license: MIT
metadata:
  upstream: https://github.com/t3dotgg/tstack
  upstream-path: skills/leaving-pr-comments/SKILL.md
  upstream-revision: b4260d887cf22bd26617cdf86847138577d46414
---

# Leaving PR comments

For authorized comments, including bot replies, use this Markdown unless the user requested verbatim text without attribution:

```md
> [!NOTE]
> 🤖 **<model> responding on behalf of <user>**

Fixed in <commit>. The expired-session case now redirects once.
```

Use the verified model display name or `Amp` if unknown. Verify the user's name or login (`gh api user --jq .login`). Keep the conclusion and supporting code or reproduction outside the note. No second signature.

Preview the Markdown, quotes and attachments for privacy and formatting. Pass a body file to `gh` (`--body-file` for comments or `-F body=@<file>` for `gh api`). Verify the posted URL before resolving a thread. If posting is uncertain, check for the reply before retrying.
