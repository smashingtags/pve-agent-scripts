# How pve-agent runs an app

```mermaid
sequenceDiagram
  participant You
  participant Agent as pve-agent
  participant Build as misc/agent-build.func
  participant Host as Proxmox host
  You->>Agent: create <app> (flags or PVE_* settings)
  Agent->>Agent: find the app in catalog.json, read ct/<app>.sh
  Agent->>Build: load the no-menu build functions
  Agent->>Agent: run the app's ct script without its upstream loader line
  Build->>Host: pct create with the app's (or your) CPU, memory, disk, network
  Build->>Host: start it, install curl and the base packages
  Build->>Host: run install/<app>-install.sh inside it with upstream's engine
  Agent->>You: result (JSON with --json)
```

- **Upstream's engine** (`community-scripts/core`) is loaded from a local checkout when `COMMUNITY_SCRIPTS_CORE_DIR`
  points at one (or a `core` folder beside this repo), otherwise from upstream.
- **No menus:** each upstream prompt is a `PVE_*` setting with the app's default ([settings](settings.md)).
- **The template** matches the host's architecture.
