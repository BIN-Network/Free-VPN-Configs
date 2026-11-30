# Verification and publication / Проверка и публикация

## Eligibility

Only entries for which redistribution is authorized may be published. Public visibility at the source alone is not permission to redistribute. The publication operator retains source and permission records privately.

## Verification

NAAVI is intended to test eligible candidates through original supported network cores. Before a snapshot is approved, the operator records the verification time, core and version, protocol, test outcome, and test region where known. No entry may be counted as verified merely because its URI parses.

A public snapshot must contain only entries passing the adopted verification criteria. The published status records the snapshot verification time and file hashes. Test results are point-in-time observations, not availability guarantees across regions or operators.

## Publication gates

1. Confirm redistribution rights and exclude private, paid-only or restricted credentials.
2. Confirm successful verification and remove duplicates.
3. Prepare the public files in an isolated staging directory.
4. Check the manifest, counts, checksums and file formats with `python3 tools/validate_catalog.py`.
5. Review and approve the public diff before publishing. Retain the previous snapshot on failure.

The validator checks export structure and integrity only. It cannot verify permission, network behavior, or anonymity. No direct import from an unreviewed internal database is supported.

## Policy in Russian

В публикацию попадают только конфигурации с подтверждённым правом распространения и результатом проверки. Отдельно проверяются отсутствие внутренних данных, дубликаты, формат и контрольные суммы. При сбое предыдущая рабочая выгрузка сохраняется. Проверка структуры не заменяет проверку сети и прав на распространение.
