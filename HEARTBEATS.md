# Event-Driven Auto-Review: Heartbeat #4

This project demonstrates the **event-driven heartbeat** - the fourth and final heartbeat type.

## The Four Heartbeats

1. **In-session** (Project 1): Manual polling loop within a session
2. **Conditional** (Project 2): Watch for conditions to trigger actions
3. **Scheduled** (Project 3): Time-based triggers (cron, intervals)
4. **Event-driven** (Project 5): React to external events (PR, push, webhook)

## How This Works

### Event Flow
1. PR is opened or updated (the event)
2. GitHub Actions triggers `auto-review.yml`
3. Workflow runs tests and analyzes diff
4. Posts review comment with findings
5. Review either approves or requests changes

### The Planted Bug
`app.py` contains an off-by-one error in `factorial()`:
```python
for i in range(1, n):  # BUG: should be range(1, n+1)
```

### Auto-Review Detection
The workflow detected:
- ❌ Tests failing (test_factorial_five: 24 != 120)
- ⚠️ Off-by-one error in diff analysis
- Requested changes with specific feedback

## Event Heartbeat in Action

The `synchronize` event (push to PR branch) re-triggered the workflow automatically. This is the event heartbeat working:
- **Heartbeat**: Every push to PR → triggers review
- **Stateless**: Each run is independent
- **Self-healing**: Push a fix → new review → can approve

## To Reproduce

1. Clone the repo
2. Create a branch with a bug
3. Open a PR
4. Watch the auto-review comment appear
5. Push a fix → new review triggers automatically