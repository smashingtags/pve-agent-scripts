# PVE Agent Scripts — Agent Edition

The [community-scripts](https://github.com/community-scripts/ProxmoxVE) Proxmox LXC apps, runnable with no menus:
every choice is a flag or an environment variable, and `pve-agent` answers in JSON, so scripts, CI and AI agents
can create containers on a Proxmox host unattended. It also feeds the Eight.ly LXC app store.

## How it fits together

```mermaid
flowchart LR
  U[community-scripts/ProxmoxVE<br/>upstream scripts] -->|merged daily| F[pve-agent-scripts<br/>this repo]
  C[community-scripts/core<br/>upstream install engine] --> P
  F --> P[pve-agent<br/>runs an app with no menus]
  P --> X[Proxmox host:<br/>new LXC container]
  F -->|converter in the Eight.ly OS repo| E[Eight.ly LXC store]
```

## Quick start (on a Proxmox host)

```bash
./pve-agent list                         # every app
./pve-agent search docker                # find one
./pve-agent info plex                    # its defaults
./pve-agent create adguard               # create it with its defaults
./pve-agent create plex --cpu 4 --ram 4096 --disk 16 --hostname plex-server
./pve-agent --json create adguard --dry-run
```

## What this repo adds to upstream

| File | What it does |
|------|--------------|
| `pve-agent` | the command: list, search, info, create, update, catalog |
| `misc/agent-build.func` | upstream's container build with every menu replaced by settings |
| `catalog.json` | every app with its defaults; rebuilt by `tools/convert.py` |

Everything else is upstream's, unchanged. Upstream changes are merged daily.

## More

- [Architecture](docs/architecture.md): every part, from upstream to a running container.
- [Settings and exit codes](docs/settings.md)
- [How pve-agent runs an app](docs/how-it-works.md)
- [Keeping up with upstream](docs/updating.md)

## Credits and license

[tteck](https://github.com/tteck) (RIP) created the Proxmox VE Helper Scripts; the
[community-scripts](https://github.com/community-scripts/ProxmoxVE) maintainers keep them. Agent Edition by
Imogen Labs. MIT, same as upstream: [LICENSE](LICENSE).
