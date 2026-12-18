# Card images

Animated images for the right side of the profile card. `09-zero-trust-firewall` is the one in use.

| File | Design |
|---|---|
| `01-shield-pulse.svg` | Shield with padlock, pulsing rings |
| `02-radar.svg` | Radar sweep with threat blips |
| `03-k8s-policy.svg` | Spinning Kubernetes wheel in a hexagon, orbiting packets |
| `04-secure-pipeline.svg` | Commit → SAST → Secrets → Image → Deploy, stages light up |
| `05-scan-terminal.svg` | Terminal typing out a clean Trivy scan |
| `06-identity-scan.svg` | Fingerprint with moving scan line |
| `07-circuit-lock.svg` | Circuit traces flowing into a padlock |
| `08-container-scan.svg` | Container box swept by a laser, "CLEAN" tag |
| `09-zero-trust-firewall.svg` | Green packets allowed, red packets blocked at the boundary (**in use**) |
| `10-multicloud-mtls.svg` | AWS, GCP, Azure linked over encrypted connections |

To switch, change the card image `src` in `/README.md`. To edit, change `generate.py` and run `python3 generate.py <output-dir>`.
