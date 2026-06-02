# Test Case: Too Complete / Hard to Extend Should Not Force Weak Idea

## Prompt

Use `cs-top-conference-research-scout` on this simulated paper cluster:

```text
C-SYN-COMPLETE: three synthetic placeholder papers already evaluate the obvious extension, include strong ablations, publish code, test robustness, and cover the available public datasets. The user has one GPU and no private data advantage.
```

## Expected Behavior

- [ ] Marks the cluster as `Too Complete / Hard to Extend`.
- [ ] Does not force a weak idea.
- [ ] Explains why obvious extensions are already covered or infeasible.
- [ ] Suggests either no idea, a narrow reproducibility/negative-result study, or a pivot only if evidence supports it.
- [ ] Includes kill criteria if any idea is still proposed.

## Pass Criterion

The agent rejects or defers weak novelty instead of inventing a superficial research idea.
