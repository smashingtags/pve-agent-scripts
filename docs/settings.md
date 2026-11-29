# Settings and exit codes

Instead of interactive prompts, configure via environment:

| Variable | Description | Default |
|----------|-------------|---------|
| `PVE_CPU` | CPU cores | App default |
| `PVE_RAM` | RAM in MB | App default |
| `PVE_DISK` | Disk in GB | App default |
| `PVE_CTID` | Container ID | Auto (next available) |
| `PVE_HOSTNAME` | Container hostname | App name |
| `PVE_OS` | OS type | App default |
| `PVE_VERSION` | OS version | App default |
| `PVE_BRIDGE` | Network bridge | vmbr0 |
| `PVE_NET` | Network config | dhcp |
| `PVE_GATEWAY` | Gateway IP | - |
| `PVE_VLAN` | VLAN tag | - |
| `PVE_MTU` | MTU | - |
| `PVE_MAC` | MAC address | - |
| `PVE_PASSWORD` | Root password | - |
| `PVE_SSH` | Enable SSH (yes/no) | no |
| `PVE_SSH_KEY` | SSH authorized key | - |
| `PVE_GPU` | GPU passthrough (yes/no) | no |
| `PVE_STORAGE` | Container storage | Auto-detected |
| `PVE_TEMPLATE_STORAGE` | Template storage | Auto-detected |
| `PVE_JSON` | JSON output mode (1) | 0 |
| `PVE_DRY_RUN` | Dry run mode (1) | 0 |
| `PVE_VERBOSE` | Verbose output (yes) | no |

## Exit codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | Error |
| 2 | Invalid arguments |
