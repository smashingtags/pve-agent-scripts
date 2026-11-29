# Keeping up with upstream

```mermaid
flowchart LR
  A[upstream main] -->|daily job in the Eight.ly OS repo merges it| B[this repo, main]
  B --> C[tools/convert.py rebuilds catalog.json]
```

- Upstream is merged every day by the LXC catalogue sync in the Eight.ly OS repo. Files upstream owns take
  upstream's version; this repo's own files (`pve-agent`, `misc/agent-build.func`, `catalog.json`, `tools/`,
  `README.md`, `docs/`) are kept.
- `python3 tools/convert.py` rebuilds `catalog.json` and nothing else. Edit `pve-agent`, `misc/agent-build.func`
  and this documentation directly.
- `main` changes only through a pull request; the daily sync's own key is the one exception.
- GitHub Actions are off here: upstream's workflows are not ours to run.
