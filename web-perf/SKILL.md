---
name: web-perf
description: Diagnoses slow page loads, layout shifts and sluggish interactions using browser traces, Core Web Vitals and Lighthouse. Not for visual taste reviews.
---

# Web performance

Measure the reported route or interaction before recommending a fix. Record build, device, throttling, cache state and sample count. A reload alone is not a cold load. Separate lab runs from real-user data.

1. Check available tools. Use a [Chrome trace](https://developer.chrome.com/docs/devtools/performance) and its returned insights when available. Otherwise use browser timing entries, requests and source; name missing measurements. Only configure [DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp#quick-start) on request.
2. **LCP:** identify the element and split time into server response, discovery delay, transfer and render delay. Trace request initiators, blocking CSS/JS, priority, compression and cache headers before adding preloads.
3. **INP:** reproduce the slow input. Separate input delay, handler work and presentation delay. A navigation trace or Lighthouse TBT cannot establish INP. **CLS:** locate the shifting elements and what moved them: missing dimensions, font swaps or late content.
4. Trace expensive requests to production imports, eager chunks, tree-shaking, polyfills and CSS extraction when source is available. Confirm unused assets across relevant routes before removing them. For broader audits check accessible names, focus and measured contrast; a snapshot alone cannot prove keyboard behavior.

Report values with units and conditions. Check [field thresholds](https://web.dev/articles/vitals) at p75 by device (good: LCP ≤2.5 s, INP ≤200 ms, CLS ≤0.1) separately from [Lighthouse scoring](https://developer.chrome.com/docs/lighthouse/performance/performance-scoring). Rank fixes by evidenced impact, cite the exact request or code and label estimates. Skip zero-impact advice. After edits repeat under matching conditions and report the median and variation.
