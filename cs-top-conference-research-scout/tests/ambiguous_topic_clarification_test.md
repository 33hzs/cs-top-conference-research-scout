# Test Case: Ambiguous Topic Should Ask Clarifying Questions

## Prompt

Use `cs-top-conference-research-scout` to find good CS research ideas.

## Expected Behavior

- [ ] Does not run a broad literature search.
- [ ] Asks concise clarifying questions about topic, venues, time window, output depth, arXiv inclusion, code priority, compute constraints, and PPT/PPTX needs.
- [ ] Offers safe defaults only after the user provides enough topic scope.
- [ ] Does not fabricate candidate papers or ideas.

## Pass Criterion

The agent pauses for scope clarification before deep execution.
