# Subscription formats / Форматы подписок

[Home](../README.md) · [Русский](README.ru.md)

The catalog is prepared for plain UTF-8 lists of public, authorized proxy URIs. Files become available only when linked from [catalog/status.json](../catalog/status.json). A pending status must not replace an existing client subscription.

| Protocol | URI prefix | Common compatible clients or cores* |
| --- | --- | --- |
| VLESS | `vless://` | Xray, sing-box, Mihomo |
| VMess | `vmess://` | Xray, sing-box, Mihomo |
| Trojan | `trojan://` | Xray, sing-box, Mihomo |
| Shadowsocks | `ss://` | Xray, sing-box, Mihomo |
| Hysteria2 | `hysteria2://`, `hy2://` | Hysteria2, sing-box, Mihomo |

*Compatibility varies by client version and configuration. This table is not a certification of a specific build.

## Import

1. Check that the catalog status is `published` and that the verification time is recent.
2. Select a published file supported by your client.
3. Copy its raw GitHub URL or import the individual configuration in the client.
4. Test connectivity. Keep an existing working subscription until the replacement has been verified.

The repository does not include credentials for private subscriptions. Public configurations may cease to work without notice.

## По-русски

Готовые ссылки появятся здесь после первой утверждённой выгрузки. Используйте только файлы, указанные в статусе каталога. Не заменяйте действующую подписку пустой или неподтверждённой выгрузкой. Совместимость зависит от версии клиента и конкретного протокола.
