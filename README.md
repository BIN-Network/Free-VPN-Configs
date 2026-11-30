<p align="center">
  <img src="assets/banner.svg" alt="BIN Network · Free VPN Configs" width="100%">
</p>

<p align="center">
  <a href="docs/README.ru.md">Русский</a> · <a href="#catalog">Catalog</a> · <a href="docs/testing.md">Beta testing</a> · <a href="docs/verification.md">Verification</a> · <a href="https://github.com/BIN-Network/Free-VPN-Configs/issues">Feedback</a>
</p>

# Free VPN Configs

Public VPN and proxy configuration catalog by **BIN Network**. The project is designed to publish redistributable configurations tested through **NAAVI**, with transparent verification dates and reproducible export checks.

Supported catalog formats: **VLESS, VMess, Trojan, Shadowsocks and Hysteria2**. Client compatibility depends on the protocol and the installed client version.

## Catalog

> **Status: preparing the first public snapshot.** No subscription feed or beta APK has been released in this repository yet. The [machine-readable status](catalog/status.json) is the authoritative publication record.

| Resource | Purpose | Status |
| --- | --- | --- |
| [Catalog status](catalog/status.json) | Snapshot availability, counts and checksums | Available |
| [Subscription formats](docs/subscriptions.md) | Import and format guide | Documented |
| [Verification policy](docs/verification.md) | Eligibility, testing and freshness | Documented |
| [BIN beta program](docs/testing.md) | Test scenarios and feedback | Preparing |

## How it works

```mermaid
flowchart LR
    A["Authorized sources"] --> B["NAAVI verification"]
    B --> C["Redistribution review"]
    C --> D["Public snapshot"]
    D --> E["Compatible clients / BIN"]
```

Configurations are published only after permission to redistribute and test evidence have been established. A successful connectivity test is not a guarantee of anonymity, safety or future availability. Never use an untrusted public proxy for sensitive traffic.

## Participate

- Report broken entries, compatibility problems or documentation errors using [Issues](https://github.com/BIN-Network/Free-VPN-Configs/issues/new/choose).
- Follow the [testing guide](docs/testing.md) if you want to participate in BIN testing.
- See [contribution rules](CONTRIBUTING.md) before proposing a source.

## Repository layout

| Path | Contents |
| --- | --- |
| `catalog/` | Public snapshot metadata and future verified subscription files |
| `docs/` | Usage, testing and publication policy |
| `tools/` | Snapshot validation tools |
| `.github/` | Issue forms and repository checks |

BIN Network maintains this public project. NAAVI is the verification component; BIN is the client project. Internal service endpoints, administrative tools and non-public configuration data are not part of this repository.
