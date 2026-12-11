<p align="center">
  <img src="assets/banner.svg" alt="BIN Network · Free VPN Configs" width="100%">
</p>

<p align="center">
  <a href="docs/README.ru.md">Русский</a> · <a href="docs/README.zh.md">中文</a> · <a href="docs/README.fa.md">فارسی</a> · <a href="#catalog">Catalog</a> · <a href="docs/testing.md">Android app</a> · <a href="docs/verification.md">Verification</a> · <a href="https://github.com/BIN-Network/Free-VPN-Configs/issues">Feedback</a>
</p>

# Free VPN Configs

Public VPN and proxy configuration catalog by **BIN Network**. The project is designed to publish redistributable configurations tested through **NAAVI**, with transparent verification dates and reproducible export checks.

Supported catalog formats: **VLESS, VMess, Trojan, Shadowsocks and Hysteria2**. Client compatibility depends on the protocol and the installed client version.

## Catalog

<!-- catalog-summary:start -->
**Catalog: 32 configurations** · [All protocols](https://raw.githubusercontent.com/BIN-Network/Free-VPN-Configs/main/catalog/all.txt) · [By protocol](catalog/README.md)

Oldest verification: `2026-12-11T12:39:20.169065Z` · Earliest expiry: `2026-12-11T14:39:20.178641Z`.
<!-- catalog-summary:end -->

> [Current subscriptions](catalog/README.md) · [Catalog status](catalog/status.json). The catalog is refreshed every 20 minutes. Verification timestamps reflect actual tests, not refresh times.

| Resource | Purpose | Status |
| --- | --- | --- |
| [Catalog status](catalog/status.json) | Snapshot availability, counts and checksums | Available |
| [Subscription formats](docs/subscriptions.md) | Import and format guide | Documented |
| [Verification policy](docs/verification.md) | Eligibility, testing and freshness | Documented |
| [BIN Free 03.02.86](docs/testing.md) | Android app: download and feedback | Available |

## Quick start

[Download BIN Free for Android](https://github.com/BIN-Network/Free-VPN-Configs/releases/tag/bin-free-03.02.86) · [Client setup](docs/clients.md) · [Feedback and testing](docs/testing.md).

If the catalog is useful, consider starring the repository on GitHub.

## Verification

Configurations are published only after NAAVI verification: three separate live tests through the real core, no exits in Russia, and expiry within 24 hours. A successful connectivity test is not a guarantee of anonymity, safety or future availability. Never use an untrusted public proxy for sensitive traffic.

## Support the project

Help maintain BIN Network, develop the client and fund server infrastructure. Contributions are voluntary and do not unlock paid features.

**[Support BIN Network via YooMoney](https://yoomoney.ru/fundraise/1LSDLOSL4UP.261130)**

## Participate

- Report broken entries, compatibility problems or documentation errors using [Issues](https://github.com/BIN-Network/Free-VPN-Configs/issues/new/choose).
- Follow the [testing guide](docs/testing.md) if you want to participate in BIN testing.
- See [contribution rules](CONTRIBUTING.md) before proposing a source.

## License

Every route in the catalog carries the **BIN ✓ verified** mark with its test time. Code: [MIT](LICENSE). Catalog data: [CC BY 4.0](DATA-LICENSE.md) — reuse is welcome with a credit to BIN Network.

## Repository layout

| Path | Contents |
| --- | --- |
| `catalog/` | Current public subscriptions and snapshot metadata |
| `docs/` | Usage, testing and publication policy |
| `tools/` | Snapshot validation tools |
| `.github/` | Issue forms and repository checks |

BIN Network maintains this public project. NAAVI is the verification component; BIN is the client project. Internal service endpoints, administrative tools and non-public configuration data are not part of this repository.
