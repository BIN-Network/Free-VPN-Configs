<p align="center">
  <img src="assets/banner.svg" alt="BIN Network · Free VPN Configs" width="100%">
</p>

<p align="center">
  <a href="docs/README.ru.md">Русский</a> · <a href="docs/README.zh.md">中文</a> · <a href="docs/README.fa.md">فارسی</a> · <a href="#catalog">Catalog</a> · <a href="docs/testing.md">Beta testing</a> · <a href="docs/verification.md">Verification</a> · <a href="https://github.com/BIN-Network/Free-VPN-Configs/issues">Feedback</a>
</p>

# Free VPN Configs

Public VPN and proxy configuration catalog by **BIN Network**. The project is designed to publish redistributable configurations tested through **NAAVI**, with transparent verification dates and reproducible export checks.

Supported catalog formats: **VLESS, VMess, Trojan, Shadowsocks and Hysteria2**. Client compatibility depends on the protocol and the installed client version.

## Catalog

<!-- catalog-summary:start -->
**Catalog: 19 configurations** · [All protocols](https://raw.githubusercontent.com/BIN-Network/Free-VPN-Configs/main/catalog/all.txt) · [By protocol](catalog/README.md)

Oldest verification: `2026-11-30T05:57:52.081084Z` · Earliest expiry: `2026-11-30T07:57:52.111299Z`.
<!-- catalog-summary:end -->

> [Current subscriptions](catalog/README.md) · [Catalog status](catalog/status.json). The catalog is refreshed every 20 minutes. Verification timestamps reflect actual tests, not refresh times.

| Resource | Purpose | Status |
| --- | --- | --- |
| [Catalog status](catalog/status.json) | Snapshot availability, counts and checksums | Available |
| [Subscription formats](docs/subscriptions.md) | Import and format guide | Documented |
| [Verification policy](docs/verification.md) | Eligibility, testing and freshness | Documented |
| [BIN Free 03.02.36 beta](docs/testing.md) | Android download and test scenarios | Available |

## Quick start

[Download BIN Free beta](https://github.com/BIN-Network/Free-VPN-Configs/releases) · [Client setup](docs/clients.md) · [Join beta testing](docs/testing.md).

If the catalog is useful, consider starring the repository on GitHub.

## Verification

Configurations are matched to public source files with repository license notices and valid test evidence. See [source notices](docs/source-notices.md). A successful connectivity test is not a guarantee of anonymity, safety or future availability. Never use an untrusted public proxy for sensitive traffic.

## Support the project

Help maintain BIN Network, develop the client and fund server infrastructure. Contributions are voluntary and do not unlock paid features.

**[Support BIN Network via YooMoney](https://yoomoney.ru/fundraise/1LSDLOSL4UP.261130)**

## Work with us

BIN Network is open to collaboration on practical software projects: website and application development, API integrations, business process automation, and ongoing technical support. We discuss the scope and requirements before taking on a project.

**[Discuss a project](https://github.com/BIN-Network/Free-VPN-Configs/issues/new?template=collaboration.yml)** · [Master Business](https://master-business.ru/)

## Participate

- Report broken entries, compatibility problems or documentation errors using [Issues](https://github.com/BIN-Network/Free-VPN-Configs/issues/new/choose).
- Follow the [testing guide](docs/testing.md) if you want to participate in BIN testing.
- See [contribution rules](CONTRIBUTING.md) before proposing a source.

## Repository layout

| Path | Contents |
| --- | --- |
| `catalog/` | Current public subscriptions and snapshot metadata |
| `docs/` | Usage, testing and publication policy |
| `tools/` | Snapshot validation tools |
| `.github/` | Issue forms and repository checks |

BIN Network maintains this public project. NAAVI is the verification component; BIN is the client project. Internal service endpoints, administrative tools and non-public configuration data are not part of this repository.
