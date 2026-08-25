# Auto-Review PR Demo

This repo demonstrates event-driven auto-review of pull requests.

## How it works

1. A PR is opened or updated
2. GitHub Actions triggers the `auto-review.yml` workflow
3. The workflow runs tests and analyzes code changes
4. It posts a review comment with findings
5. The review either approves or requests changes

## The Planted Bug

`app.py` contains an off-by-one error in `factorial()`:
```python
for i in range(1, n):  # BUG: should be range(1, n+1)
```

This causes `factorial(5)` to return 24 (4!) instead of 120 (5!).

## Testing

The auto-review should:
1. Detect the failing test (`test_factorial_five`)
2. Flag the off-by-one error in the diff
3. Post a review requesting changes

## Heartbeat

This demonstrates the **event-driven heartbeat**:
- Event: PR opened/updated
- Action: Run tests + analyze diff
- Output: Review comment with verdict