# Architecture

```mermaid
flowchart TB
  subgraph Upstream
    U["community-scripts/ProxmoxVE<br/>ct + install scripts"]
    K["community-scripts/core<br/>install engine"]
  end
  subgraph Repo["pve-agent-scripts (this repo)"]
    M["main<br/>upstream merged daily, pull request only"]
    C["tools/convert.py<br/>rebuilds catalog.json"]
    A["pve-agent<br/>list, search, info, create, update, catalog"]
    B["misc/agent-build.func<br/>container build, no menus"]
  end
  subgraph Host["A Proxmox host"]
    P["pct create / start"]
    X["LXC container<br/>app installed by upstream's own script"]
  end
  E["Eight.ly OS converter<br/>makes the Eight.ly LXC store"]
  U --> M --> C
  M --> A
  A --> B
  K --> B
  B --> P --> X
  M --> E
```

## What is in this repo

| Path | What it is |
|------|------------|
| `pve-agent` | the command (ours) |
| `misc/agent-build.func` | the no-menu container build (ours) |
| `catalog.json` | every app with its defaults, rebuilt by `tools/convert.py` (ours) |
| `ct/`, `install/`, `frontend/`, the rest | upstream's, unchanged |
