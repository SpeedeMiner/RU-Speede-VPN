# RU-Speede-VPN · журнал проекта

## Current state / resume from

2027-01-02 UTC · F-001 · R1 · base и исходный HEAD `22c576cbc3410ec41ea844ac8e750516129e4e21`.
Для этого SHA нет запуска push Validate. Последний проверенный здесь [push после #3](https://github.com/SpeedeMiner/RU-Speede-VPN/actions/runs/52322194465) прошёл на `4f9ec88`.

## Реестр F-ID

| F-ID | Изменение | Проверка и продолжение |
| --- | --- | --- |
| F-001 · R1 | [Импорт правил](../README.md#клиенты) для v2rayNG 2.3.15 и v2rayN 7.25.6, Throne Raw, скрипт Mihomo, группы Karing | Локально 32 теста, оба генератора с --check. Точный HEAD и результаты CI — в PR ветки codex/client-routing. Следующая проверка — импорт на устройствах и сверка маршрутов. |

Политика Happ, адресные диапазоны IPv4/IPv6, существующие файлы ядер и workflow не изменены. Фактическое покрытие на устройствах не измерялось. В импортах Xray исключён служебный inbound полного конфига. DNS управляет клиент. Ссылки main для новых файлов доступны после слияния.

## История · 2026-12-28 UTC

F-000 · R0 · восстановлено по GitHub API. Все три PR вошли в main, изменений IPv4/IPv6 нет. Дополнительных действий по этим PR не требуется.

| PR | Base | Проверенный HEAD | Validate | Merge |
| --- | --- | --- | --- | --- |
| [#1](https://github.com/SpeedeMiner/RU-Speede-VPN/pull/1) · шапка README | 273142e5184dd22989955e51dca43053914c26ae | ac8b53c2bcf5d159b9fe82b869e803f981a41e77 | [PASS](https://github.com/SpeedeMiner/RU-Speede-VPN/actions/runs/52273847668) | 7f8cd57f58474cc22ab2715704eec721be0d1aa5 |
| [#2](https://github.com/SpeedeMiner/RU-Speede-VPN/pull/2) · таблицы 3x-ui и клиентов | 7f8cd57f58474cc22ab2715704eec721be0d1aa5 | abc67b95bebf046b8d2f1da21af8325c7a5f5770 | [PASS](https://github.com/SpeedeMiner/RU-Speede-VPN/actions/runs/52283202545) | 083803fbb48e18856efd3fa687a832141e0d1f80 |
| [#3](https://github.com/SpeedeMiner/RU-Speede-VPN/pull/3) · лицензия MIT | d63480ac122218b95642455ce8d47cd254679248 | 0c9c3c3b5e5cab5a1705400d47dc536c88ac5d26 | [PASS](https://github.com/SpeedeMiner/RU-Speede-VPN/actions/runs/52322041838) | 4f9ec88302cecaba376f33c6ac38571b132b5a50 |
