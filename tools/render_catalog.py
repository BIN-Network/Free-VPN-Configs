"""Render public catalog links and summaries from the validated snapshot."""
import hashlib
import json
from pathlib import Path
import re

LABELS = {"vless":"VLESS", "vmess":"VMess", "trojan":"Trojan", "shadowsocks":"Shadowsocks", "hysteria2":"Hysteria2"}
RAW = "https://raw.githubusercontent.com/BIN-Network/Free-VPN-Configs/main/catalog/"
START = "<!-- catalog-summary:start -->"
END = "<!-- catalog-summary:end -->"

def render(root):
    root = Path(root)
    folder = root / "catalog"
    p = folder / "status.json"
    manifest = json.loads(p.read_text())
    files = manifest["files"]
    total = manifest["total_configs"]
    combined = folder / "all.txt"
    combined.unlink(missing_ok=True)
    manifest.pop("combined", None)
    if files:
        lines = sorted({line for f in files for line in (folder / f["path"]).read_text().splitlines()})
        data = ("\n".join(lines) + "\n").encode()
        combined.write_bytes(data)
        manifest["combined"] = dict(path="all.txt", count=len(lines), sha256=hashlib.sha256(data).hexdigest())
    p.write_text(json.dumps(manifest, indent=2) + "\n")
    for lang, name, prefix in (("en","README.md",""),("ru","docs/README.ru.md","../")):
        path = root / name
        s = path.read_text()
        if total:
            body = (f"**Catalog: {total} configurations** · [All protocols]({RAW}all.txt) · [By protocol]({prefix}catalog/README.md)\n\n"
                    f"Oldest verification: `{manifest['snapshot_at']}` · Earliest expiry: `{manifest.get('valid_until','not recorded')}`." if lang=="en" else
                    f"**В каталоге: {total} конфигураций** · [Все протоколы]({RAW}all.txt) · [По протоколам]({prefix}catalog/README.md)\n\n"
                    f"Самая ранняя проверка: `{manifest['snapshot_at']}` · Ближайшее истечение: `{manifest.get('valid_until','не указано')}`.")
        else:
            body = ("**Catalog temporarily empty.** New eligible configurations will appear after the next refresh." if lang=="en" else "**Каталог временно пуст.** Подходящие конфигурации появятся после очередного обновления.")
        block = START+"\n"+body+"\n"+END
        if START in s:
            s = re.sub(re.escape(START)+r".*?"+re.escape(END), lambda _:block,s,flags=re.S)
        else:
            anchor = "## Catalog\n" if lang=="en" else "## Как устроен проект\n"
            assert anchor in s
            s = s.replace(anchor, (anchor+"\n"+block+"\n") if lang=="en" else block+"\n\n"+anchor, 1)
        path.write_text(s)
    lines = ["# Public subscriptions / Публичные подписки","","Refresh: every 20 minutes. Verification and expiry are recorded in [status.json](status.json).","Обновление каждые 20 минут. Время проверки и срок действия указаны в [status.json](status.json).",""]
    if files:
        lines += [f"**[All protocols / Все протоколы]({RAW}all.txt)** · {total}","","| Protocol / Протокол | Entries | Raw URL |","| --- | ---: | --- |"]
        for f in files:
            lines.append(f"| `{LABELS[f['protocol']]}` | {f['count']} | [RAW]({RAW}{f['path']}) |")
    else:
        lines += ["No eligible configurations at present. / Сейчас нет подходящих конфигураций."]
    lines += ["","[Client guide / Инструкция](../docs/clients.md)"]
    (folder/"README.md").write_text("\n".join(lines)+"\n")
    return total
