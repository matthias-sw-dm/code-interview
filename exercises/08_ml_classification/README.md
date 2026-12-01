# 08 - ML classification: ticket routing

Route support tickets to the right team: text features, one-hot encoding plus a model of your choice (about 45 min, synthetic data).

- `candidate/task.py`: the task description and a loading stub
- `candidate/tickets.csv`: past tickets with the handling team
- `candidate/holdout_features.csv`: tickets to predict

```bash
uv sync --all-groups --all-packages                   # from the repo root
uv run python candidate/task.py                       # from this directory
```
