<p align="center">
  <a href="https://github.com/SpeedeMiner/Geoip-ru-server">🌐 GeoIP</a> ·
  <a href="https://github.com/SpeedeMiner/Geosite-ru-light">🌐 GeoSite</a> ·
  <strong>Готовая маршрутизация</strong>
</p>

<p align="center">
  <a href="https://github.com/SpeedeMiner/RU-Speede-VPN/actions/workflows/validate.yml"><img alt="Validate client profiles" src="https://github.com/SpeedeMiner/RU-Speede-VPN/actions/workflows/validate.yml/badge.svg?branch=main"></a>
  <a href="https://www.jsdelivr.com/package/gh/SpeedeMiner/RU-Speede-VPN"><img alt="jsDelivr hits" src="https://img.shields.io/jsdelivr/gh/hm/SpeedeMiner/RU-Speede-VPN"></a>
  <a href="https://github.com/SpeedeMiner/RU-Speede-VPN"><img alt="GitHub stars" src="https://img.shields.io/github/stars/SpeedeMiner/RU-Speede-VPN"></a>
  <img alt="Happ" src="https://img.shields.io/badge/client-Happ-blue">
  <img alt="Incy" src="https://img.shields.io/badge/client-Incy-blue">
  <img alt="Mihomo" src="https://img.shields.io/badge/client-Mihomo-blue">
  <img alt="sing--box" src="https://img.shields.io/badge/client-sing--box-blue">
  <img alt="Xray / V2Ray" src="https://img.shields.io/badge/client-Xray%20%2F%20V2Ray-blue">
</p>

# RU-Speede-VPN

## 3x-ui

| Поле панели | GitHub Raw | **jsDelivr CDN** |
| --- | --- | --- |
| 3x-ui · Remote Clash Routing | [YAML](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/mihomo/ru-speede-vpn-3xui-routing.yaml) | [Загрузить](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/mihomo/ru-speede-vpn-3xui-routing.yaml) |
| Happ Routing | [TXT](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/happ/happ-routing-link.txt) | [TXT](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/happ/happ-routing-link.txt) |
| Incy Routing | [TXT](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/incy/incy-routing-link.txt) | [TXT](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/incy/incy-routing-link.txt) |

**В панели 3x-ui** скопируйте адрес ссылки из столбца jsDelivr CDN и вставьте его в соответствующее поле.

- **Remote Clash Routing** — используйте YAML из первой строки.
- **Happ Routing** и **Incy Routing** — выберите TXT для своего клиента. Оба поля принимают постоянную HTTPS-ссылку на файл с диплинком или JSON. Панель обновляет правила в фоне и хранит последнее рабочее значение, поэтому при запросе подписки не приходится ждать ответа источника.

## Клиенты

| Клиент | GitHub Raw | **jsDelivr CDN** |
| --- | --- | --- |
| Happ · ссылка для импорта | [TXT](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/happ/happ-routing-link.txt) | [TXT](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/happ/happ-routing-link.txt) |
| Incy · ссылка для импорта | [TXT](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/incy/incy-routing-link.txt) | [TXT](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/incy/incy-routing-link.txt) |
| Happ · профиль | [JSON](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/happ/ru-speede-vpn.json) | [JSON](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/happ/ru-speede-vpn.json) |
| Mihomo | [YAML](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/mihomo/ru-speede-vpn.yaml) | [Загрузить](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/mihomo/ru-speede-vpn.yaml) |
| Mihomo · только правила | [YAML](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/mihomo/rules-only.yaml) | [Загрузить](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/mihomo/rules-only.yaml) |
| sing-box | [JSON](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/sing-box/ru-speede-vpn.json) | [Загрузить](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/sing-box/ru-speede-vpn.json) |
| Xray / V2Ray | [JSON](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/xray/ru-speede-vpn.json) | [Загрузить](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/xray/ru-speede-vpn.json) |

Для импорта прямо в приложение откройте [быстрый импорт в Happ / Incy](#быстрый-импорт-в-happ--incy). На CDN обновления могут появляться с задержкой.

**Геоданные**

- geosite_RU.dat — [GitHub Release](https://github.com/SpeedeMiner/Geosite-ru-light/releases/latest/download/geosite_RU.dat) · [jsDelivr CDN][geosite-dat]
- geoip_RU.dat — [GitHub Release](https://github.com/SpeedeMiner/Geoip-ru-server/releases/latest/download/geoip_RU.dat) · [jsDelivr CDN][geoip-dat]
- geosite_RU.srs — [GitHub Release](https://github.com/SpeedeMiner/Geosite-ru-light/releases/latest/download/geosite_RU.srs) · [jsDelivr CDN][geosite-ru-srs]
- geosite_BLOCK.srs — [GitHub Release](https://github.com/SpeedeMiner/Geosite-ru-light/releases/latest/download/geosite_BLOCK.srs) · [jsDelivr CDN][geosite-block-srs]
- geoip_RU.srs — [GitHub Release](https://github.com/SpeedeMiner/Geoip-ru-server/releases/latest/download/geoip_RU.srs) · [jsDelivr CDN][geoip-ru-srs]
- geoip_PRIVATE.srs — [GitHub Release](https://github.com/SpeedeMiner/Geoip-ru-server/releases/latest/download/geoip_PRIVATE.srs) · [jsDelivr CDN][geoip-private-srs]
- Mihomo · стандартный GeoIP — [geoip.dat](https://github.com/MetaCubeX/meta-rules-dat/releases/download/latest/geoip.dat)

Единый каталог готовых профилей маршрутизации для **Happ**, **Incy**, **Mihomo**, **sing-box** и **Xray/V2Ray**. Профили используют общую политику и геоданные из [Geosite-ru-light](https://github.com/SpeedeMiner/Geosite-ru-light/tree/release) и [Geoip-ru-server](https://github.com/SpeedeMiner/Geoip-ru-server/tree/cdn). Репозиторий не содержит VPN-серверов, ключей или подписок.

[Быстрый импорт](#быстрый-импорт-в-happ--incy) · [Другие клиенты](#остальные-клиенты) · [Обновление и проверка](#обновление-и-проверка)

## Быстрый импорт в Happ / Incy

<!-- BEGIN_HAPP_LINK -->
[Импортировать в Happ](happ://routing/add/eyJOYW1lIjoiUlUtU3BlZWRlLVZQTiIsIkdsb2JhbFByb3h5IjoidHJ1ZSIsIlJvdXRlT3JkZXIiOiJibG9jay1wcm94eS1kaXJlY3QiLCJSZW1vdGVETlNUeXBlIjoiRG9IIiwiUmVtb3RlRE5TRG9tYWluIjoiaHR0cHM6Ly84LjguOC44L2Rucy1xdWVyeSIsIlJlbW90ZUROU0lQIjoiOC44LjguOCIsIkRvbWVzdGljRE5TVHlwZSI6IkRvSCIsIkRvbWVzdGljRE5TRG9tYWluIjoiaHR0cHM6Ly83Ny44OC44LjgvZG5zLXF1ZXJ5IiwiRG9tZXN0aWNETlNJUCI6Ijc3Ljg4LjguOCIsIkdlb2lwdXJsIjoiaHR0cHM6Ly9jZG4uanNkZWxpdnIubmV0L2doL1NwZWVkZU1pbmVyL0dlb2lwLXJ1LXNlcnZlckBjZG4vZ2VvaXBfUlUuZGF0P3Y9MTc5ODYzMjU1NSIsIkdlb3NpdGV1cmwiOiJodHRwczovL2Nkbi5qc2RlbGl2ci5uZXQvZ2gvU3BlZWRlTWluZXIvR2Vvc2l0ZS1ydS1saWdodEByZWxlYXNlL2dlb3NpdGVfUlUuZGF0P3Y9MTc5ODYzMjU1NSIsIkxhc3RVcGRhdGVkIjoiMTc5ODYzMjU1NSIsImxhc3RVcGRhdGVkRGF0ZSI6IjE3OTg2MzI1NTUiLCJEbnNIb3N0cyI6eyJsa2ZsMi5uYWxvZy5ydSI6IjIxMy4yNC42NC4xNzUiLCJsa25wZC5uYWxvZy5ydSI6IjIxMy4yNC42NC4xODEifSwiRGlyZWN0U2l0ZXMiOlsiZ2Vvc2l0ZTpydSIsImdlb3NpdGU6bWljcm9zb2Z0IiwiZ2Vvc2l0ZTphcHBsZSIsImdlb3NpdGU6ZXBpY2dhbWVzIiwiZ2Vvc2l0ZTpyaW90IiwiZ2Vvc2l0ZTplc2NhcGVmcm9tdGFya292IiwiZ2Vvc2l0ZTpzdGVhbSIsImdlb3NpdGU6dHdpdGNoIiwiZ2Vvc2l0ZTpwaW50ZXJlc3QiLCJnZW9zaXRlOmZhY2VpdCJdLCJEaXJlY3RJcCI6WyJnZW9pcDpwcml2YXRlIiwiZ2VvaXA6cnUiXSwiUHJveHlTaXRlcyI6WyJnZW9zaXRlOmdvb2dsZS1wbGF5IiwiZ2Vvc2l0ZTpnaXRodWIiLCJnZW9zaXRlOnR3aXRjaC1hZHMiLCJnZW9zaXRlOnlvdXR1YmUiLCJnZW9zaXRlOnRlbGVncmFtIiwiZGlzY29yZC1hdHRhY2htZW50cy11cGxvYWRzLXByZC5zdG9yYWdlLmdvb2dsZWFwaXMuY29tIiwiNHBkYS50byJdLCJQcm94eUlwIjpbIjE2Mi4yNTQuMTkyLjAvMjEiLCIxNTUuMTMzLjIyNC4wLzE5IiwiMTAzLjI4LjU0LjAvMjQiLCIxMDMuMTAuMTI0LjAvMjMiLCIyMDUuMTk2LjYuMTQ5LzMyIiwiNDUuMTIxLjE4NC42LzMyIiwiMTQ2LjY2LjE1Mi4zNi8zMiIsIjEwNC4xOC4yOS4xMjMvMzIiLCIxNTAuMTcxLjEwOS41MS8zMiIsIjE0My4yNDQuNDUuMTc3LzMyIiwiMzEuMTMxLjI1My4yNTAvMzIiXSwiQmxvY2tTaXRlcyI6WyJnZW9zaXRlOmJsb2NrIiwiZ2Vvc2l0ZTp3aW4tc3B5Il0sIkJsb2NrSXAiOlsiNS4xMDEuNDAuNDEiLCIzNC4xNjAuMTExLjE0NSIsIjQ2LjE2NS4xOTkuNyIsIjUyLjIxMS4zNi44MiIsIjkwLjE1Ni4yMzIuMjYiLCIxODUuMTYuMTQ4LjkzIiwiMjE2LjIzOS4zMi4yMjMiXSwiRG9tYWluU3RyYXRlZ3kiOiJJUElmTm9uTWF0Y2giLCJGYWtlRE5TIjoiZmFsc2UiLCJVc2VDaHVua0ZpbGVzIjoidHJ1ZSJ9) · [Импортировать в Incy](incy://routing/add/eyJOYW1lIjoiUlUtU3BlZWRlLVZQTiIsIkdsb2JhbFByb3h5IjoidHJ1ZSIsIlJvdXRlT3JkZXIiOiJibG9jay1wcm94eS1kaXJlY3QiLCJSZW1vdGVETlNUeXBlIjoiRG9IIiwiUmVtb3RlRE5TRG9tYWluIjoiaHR0cHM6Ly84LjguOC44L2Rucy1xdWVyeSIsIlJlbW90ZUROU0lQIjoiOC44LjguOCIsIkRvbWVzdGljRE5TVHlwZSI6IkRvSCIsIkRvbWVzdGljRE5TRG9tYWluIjoiaHR0cHM6Ly83Ny44OC44LjgvZG5zLXF1ZXJ5IiwiRG9tZXN0aWNETlNJUCI6Ijc3Ljg4LjguOCIsIkdlb2lwdXJsIjoiaHR0cHM6Ly9jZG4uanNkZWxpdnIubmV0L2doL1NwZWVkZU1pbmVyL0dlb2lwLXJ1LXNlcnZlckBjZG4vZ2VvaXBfUlUuZGF0P3Y9MTc5ODYzMjU1NSIsIkdlb3NpdGV1cmwiOiJodHRwczovL2Nkbi5qc2RlbGl2ci5uZXQvZ2gvU3BlZWRlTWluZXIvR2Vvc2l0ZS1ydS1saWdodEByZWxlYXNlL2dlb3NpdGVfUlUuZGF0P3Y9MTc5ODYzMjU1NSIsIkxhc3RVcGRhdGVkIjoiMTc5ODYzMjU1NSIsImxhc3RVcGRhdGVkRGF0ZSI6IjE3OTg2MzI1NTUiLCJEbnNIb3N0cyI6eyJsa2ZsMi5uYWxvZy5ydSI6IjIxMy4yNC42NC4xNzUiLCJsa25wZC5uYWxvZy5ydSI6IjIxMy4yNC42NC4xODEifSwiRGlyZWN0U2l0ZXMiOlsiZ2Vvc2l0ZTpydSIsImdlb3NpdGU6bWljcm9zb2Z0IiwiZ2Vvc2l0ZTphcHBsZSIsImdlb3NpdGU6ZXBpY2dhbWVzIiwiZ2Vvc2l0ZTpyaW90IiwiZ2Vvc2l0ZTplc2NhcGVmcm9tdGFya292IiwiZ2Vvc2l0ZTpzdGVhbSIsImdlb3NpdGU6dHdpdGNoIiwiZ2Vvc2l0ZTpwaW50ZXJlc3QiLCJnZW9zaXRlOmZhY2VpdCJdLCJEaXJlY3RJcCI6WyJnZW9pcDpwcml2YXRlIiwiZ2VvaXA6cnUiXSwiUHJveHlTaXRlcyI6WyJnZW9zaXRlOmdvb2dsZS1wbGF5IiwiZ2Vvc2l0ZTpnaXRodWIiLCJnZW9zaXRlOnR3aXRjaC1hZHMiLCJnZW9zaXRlOnlvdXR1YmUiLCJnZW9zaXRlOnRlbGVncmFtIiwiZGlzY29yZC1hdHRhY2htZW50cy11cGxvYWRzLXByZC5zdG9yYWdlLmdvb2dsZWFwaXMuY29tIiwiNHBkYS50byJdLCJQcm94eUlwIjpbIjE2Mi4yNTQuMTkyLjAvMjEiLCIxNTUuMTMzLjIyNC4wLzE5IiwiMTAzLjI4LjU0LjAvMjQiLCIxMDMuMTAuMTI0LjAvMjMiLCIyMDUuMTk2LjYuMTQ5LzMyIiwiNDUuMTIxLjE4NC42LzMyIiwiMTQ2LjY2LjE1Mi4zNi8zMiIsIjEwNC4xOC4yOS4xMjMvMzIiLCIxNTAuMTcxLjEwOS41MS8zMiIsIjE0My4yNDQuNDUuMTc3LzMyIiwiMzEuMTMxLjI1My4yNTAvMzIiXSwiQmxvY2tTaXRlcyI6WyJnZW9zaXRlOmJsb2NrIiwiZ2Vvc2l0ZTp3aW4tc3B5Il0sIkJsb2NrSXAiOlsiNS4xMDEuNDAuNDEiLCIzNC4xNjAuMTExLjE0NSIsIjQ2LjE2NS4xOTkuNyIsIjUyLjIxMS4zNi44MiIsIjkwLjE1Ni4yMzIuMjYiLCIxODUuMTYuMTQ4LjkzIiwiMjE2LjIzOS4zMi4yMjMiXSwiRG9tYWluU3RyYXRlZ3kiOiJJUElmTm9uTWF0Y2giLCJGYWtlRE5TIjoiZmFsc2UiLCJVc2VDaHVua0ZpbGVzIjoidHJ1ZSJ9) · Обновлено 2026-12-30 12:09:15 UTC · Unix `1798632555`

Если GitHub не открывает ссылку, скопируйте её из [happ-routing-link.txt](happ/happ-routing-link.txt) или [incy-routing-link.txt](incy/incy-routing-link.txt) и импортируйте её в соответствующее приложение.
<!-- END_HAPP_LINK -->

Скачать файл по прямой ссылке: [happ-routing-link.txt (jsDelivr)](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/happ/happ-routing-link.txt) · [incy-routing-link.txt (jsDelivr)](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/incy/incy-routing-link.txt).

Профиль JSON — [GitHub Raw](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/happ/ru-speede-vpn.json) · [jsDelivr](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/happ/ru-speede-vpn.json). Для самой свежей версии используйте GitHub Raw: jsDelivr может отдавать кэш. После импорта выберите своё уже добавленное подключение в Happ.

## Остальные клиенты

| Клиент | Профиль | Что настроить |
| --- | --- | --- |
| Mihomo | [Полный YAML](mihomo/ru-speede-vpn.yaml) · [только правила](mihomo/rules-only.yaml) | Заполните шаблон VLESS Reality `GER` в полном YAML. Для существующей конфигурации перенесите `rule-providers` и `rules` из второго файла и проверьте наличие группы `PROXY`. MRS скачиваются через `PROXY`, а фрагмент `rules-only.yaml` не требует `DNS-OUT`. |
| sing-box 1.12 / 1.13 | [Профиль JSON](sing-box/ru-speede-vpn.json) | Заполните шаблон VLESS Reality `GER`. Все 19 SRS скачиваются через `PROXY` и обновляются раз в сутки. |
| Xray / V2Ray | [Профиль JSON](xray/ru-speede-vpn.json) | Замените первый outbound с тегом `proxy` на свой, сохраните `direct` и `block`. Скачайте DAT и для V2Ray подготовьте совместимую копию GeoIP. |

**Mihomo.** Замените `server`, `uuid`, `servername`, `public-key` и при необходимости `short-id` в `GER` на данные своего сервера. TUN со стеком `mips` включён и при обычном запуске меняет системную маршрутизацию. Для запуска нужны права на создание TUN и свободный DNS-порт 53. Смешанный порт `7890` доступен из разрешённых LAN-подсетей. DNS слушает на `0.0.0.0:53` отдельно от этого списка, поэтому на узле с публичным интерфейсом ограничьте доступ к DNS через файрвол.

**3x-ui Remote Clash Routing.** Используйте отдельный [фрагмент YAML](mihomo/ru-speede-vpn-3xui-routing.yaml) — [GitHub Raw](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/mihomo/ru-speede-vpn-3xui-routing.yaml) в поле удалённой маршрутизации Clash. Панель формирует узлы и группу `PROXY` самостоятельно; фрагмент не содержит `proxies`, `proxy-groups` и правила `DNS-OUT`. Все MRS и порядок правил совпадают с `rules-only.yaml`. Для применения секций `dns` и `sniffer` включите Remote DNS в 3x-ui; иначе используются настройки панели/клиента. Перехват DNS, `hosts`, TUN и GeoIP DAT настраиваются отдельно в клиенте; для `GEOIP,PRIVATE` при необходимости используйте GeoIP DAT MetaCubeX. Не используйте полный Mihomo YAML в поле Remote Clash Routing.

**sing-box.** Заполните `server`, `uuid`, `tls.server_name`, `tls.reality.public_key` и при необходимости `short_id` в `GER`. Рабочий `GER` нужен уже при первой загрузке SRS. Профиль включает TUN с автоматической маршрутизацией и смешанный вход `127.0.0.1:7890`. При совместном запуске с Mihomo измените один из портов `7890`. Домены из прямых категорий и с суффиксами `ru`, `kz`, `su`, `by`, `xn--p1ai` используют `dns-direct`, если не сработало более приоритетное DNS-правило. CIDR-правила проверяют известный ядру IP назначения без принудительной подстановки IP для каждого домена.

Для Xray/V2Ray демонстрационный outbound указывает на SOCKS5 `127.0.0.1:1081`. Поднимите там своё подключение или замените outbound перед запуском. Вход слушает только `127.0.0.1:1080`. Прямого резервного выхода для `PROXY` в этих профилях нет.

В Mihomo, sing-box и Xray/V2Ray для DoH используются имена `dns.google` и `common.dot.dns.yandex.net`, чтобы TLS проверял сертификаты по имени. Happ сохраняет IP-URL из эталона. Если ваша версия Happ сообщает об ошибке сертификата DoH, проверьте профиль с именами серверов вместо IP в URL, не отключая проверку TLS. [Google Public DNS](https://developers.google.com/speed/public-dns/docs/doh) · [Яндекс DNS](https://dns.yandex.ru/).

**DAT для Xray/V2Ray** — [geosite_RU.dat](https://raw.githubusercontent.com/SpeedeMiner/Geosite-ru-light/release/geosite_RU.dat) и [geoip_RU.dat](https://raw.githubusercontent.com/SpeedeMiner/Geoip-ru-server/cdn/geoip_RU.dat). Сохраните эти имена и перезапускайте ядро после обновления файлов. При необходимости задайте каталог ресурсов через `XRAY_LOCATION_ASSET` или `V2RAY_LOCATION_ASSET`.

Xray читает оригинальные DAT. Для V2Ray используйте отдельный каталог ресурсов, поскольку V2Ray 5.53.0 не принимает `::ffff:0.0.0.0/96` внутри `PRIVATE`. Команды создают совместимый `geoip_RU.dat`, не меняя категорию RU или исходный файл. Повторяйте подготовку после обновления GeoIP.

```bash
mkdir -p v2ray-assets
cp geosite_RU.dat v2ray-assets/
python3 scripts/prepare_v2ray_geoip.py geoip_RU.dat v2ray-assets/geoip_RU.dat
V2RAY_LOCATION_ASSET="$PWD/v2ray-assets" v2ray run -c xray/ru-speede-vpn.json
```

## Подключение в популярных клиентах (iOS / Android / Desktop)

| Клиент | Платформы | Ядро | Какой профиль / базы использовать |
| --- | --- | --- | --- |
| Happ / Incy | iOS, Android, macOS, Windows | Xray | [Диплинк Happ][happ-link] · [Диплинк Incy][incy-link] · [JSON маршрутизации][happ-json]. |
| Karing | iOS, Android, macOS, Windows | sing-box | [JSON sing-box][sing-box-json] для импорта узла или удалённые `.srs` для правил. |
| Streisand | iOS, macOS (Apple Silicon) | Xray | [GeoSite DAT][geosite-dat], [GeoIP DAT][geoip-dat] и правила из [Xray JSON][xray-json]. `.srs` предназначены для режима sing-box, если он есть в вашей сборке. |
| v2rayNG / v2rayN | v2rayNG — Android. v2rayN — Windows, Linux, macOS | Xray для этого профиля | [GeoSite DAT][geosite-dat], [GeoIP DAT][geoip-dat] и `routing.rules` из [Xray JSON][xray-json]. |
| FlClash / Clash Verge Rev | Android (FlClash), Windows, macOS, Linux | Mihomo | [Полный YAML][mihomo-yaml] или [rules-only.yaml][mihomo-rules] для существующего профиля. |

**Геобазы** — домены публикует [Geosite-ru-light (`release`)][geosite-release], IP-сети — [Geoip-ru-server (`cdn`)][geoip-cdn]. Профили задают маршрутизацию и не содержат вашего подключения к VPN.

<details>
<summary>Happ / Incy</summary>

1. Добавьте своё VPN-подключение. В Happ скопируйте ссылку из [happ-routing-link.txt][happ-link] и импортируйте её в профили маршрутизации. Исходные настройки доступны в [JSON][happ-json].
2. Для Incy скопируйте готовую ссылку из [incy-routing-link.txt][incy-link] или [jsDelivr](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/incy/incy-routing-link.txt). Импортируйте её в Incy и выберите профиль маршрутизации. Обе ссылки генерируются из одного JSON. [Формат ссылок Incy](https://github.com/INCY-DEV/incy-docs/blob/main/ru/dev-docs/routing.md).

</details>

<details>
<summary>Karing (iOS / Android / Desktop)</summary>

1. Скачайте [sing-box/ru-speede-vpn.json][sing-box-json], заполните параметры своего VLESS Reality в `GER` и добавьте локальный файл через **Добавить профиль → Импорт файла профиля**. Выберите импортированный узел. Импорт формата sing-box не гарантирует перенос DNS, TUN и правил ядра в Karing, поэтому проверьте маршрутизацию отдельно. [Документация импорта Karing](https://karing.app/en/app-manual/add-profiles).
2. Для собственных правил откройте **Настройки → Маршрутизация (Diversion) → Правила → Изменить → Пользовательские группы**. Создайте группы и добавьте в них элементы **Rule Set** с прямыми URL. Назначьте `BLOCK` для [geosite_BLOCK.srs][geosite-block-srs] и `DIRECT` для [geosite_RU.srs][geosite-ru-srs], [geoip_RU.srs][geoip-ru-srs] и [geoip_PRIVATE.srs][geoip-private-srs]. Сохраните и переподключитесь. [Редактор правил Karing](https://karing.app/en/tutorial/custom-diversion).
3. Это базовый набор. Для полного набора категорий и явных исключений используйте `route.rule_set` и `route.rules` из [JSON sing-box][sing-box-json] как эталон при настройке групп.

</details>

<details>
<summary>Streisand (iOS / macOS)</summary>

1. **Xray.** Откройте **Настройки → Маршрутизация → Настройки → Геофайлы (Assets)**. Добавьте URL для [geosite_RU.dat][geosite-dat] и [geoip_RU.dat][geoip-dat], затем обновите ресурсы. Перенесите правила из массива `routing.rules` файла [Xray JSON][xray-json], сопоставив `block`, `proxy` и `direct` с действиями клиента. Если клиент не использует входящий тег `speede-dns`, правило для этого тега переносить не нужно. Включите маршрутизацию. [Пример добавления геофайлов](https://bolotov.dev/blog/2026/02/04/vpn-route).
2. **sing-box.** Отдельный режим sing-box и импорт `.srs` не подтверждены для [официальной сборки Streisand](https://streisand.pages.dev/). Если ваша сборка явно предлагает этот режим, возьмите URL и теги из `route.rule_set` [JSON sing-box][sing-box-json] и добавьте удалённые `.srs` из [Geosite-ru-light][geosite-release] и [Geoip-ru-server][geoip-cdn]. Для обычной сборки используйте вариант Xray с DAT.

</details>

<details>
<summary>v2rayNG (Android) / v2rayN (Windows / Linux / macOS)</summary>

1. Выберите ядро Xray. В разделе **Файлы ресурсов (Asset files / Custom Geo files)** добавьте URL [geosite_RU.dat][geosite-dat] и [geoip_RU.dat][geoip-dat] как отдельные ресурсы и обновите их. Если версия клиента принимает только локальные файлы, скачайте и добавьте DAT вручную. Сохраните исходные имена файлов — на них ссылаются правила `ext:`. [Геоданные в v2rayNG](https://github.com/2dust/v2rayNG#geoip-and-geosite).
2. В **Настройках маршрутизации** импортируйте массив `routing.rules` из [Xray JSON][xray-json] или перенесите правила вручную в том же порядке. Не импортируйте весь профиль в редактор правил. Если редактор не создаёт тег `speede-dns`, пропустите правило для него. Установите стратегию доменов `IPIfNonMatch`, сохраните и активируйте набор. [Формат массива правил v2rayN](https://github.com/2dust/v2rayN/wiki/Description-of-custom-routing-rules).

</details>

<details>
<summary>FlClash / Clash Verge Rev (Android / Desktop)</summary>

1. В **Профилях** добавьте [полный Mihomo YAML][mihomo-yaml] по URL либо скачайте файл и импортируйте его как локальный профиль. Заполните данные VLESS Reality в `GER` перед активацией. Для личных параметров удобнее локальная копия, чтобы обновление URL их не затёрло. [FlClash](https://github.com/chen08209/FlClash#usage) · [Clash Verge Rev](https://clashvergerev.com/en/guide).
2. Для существующей подписки перенесите `rule-providers` и `rules` из [rules-only.yaml][mihomo-rules] в расширение **Merge** в Clash Verge Rev или в редактор профиля FlClash. Если используете **Script / Override** в FlClash, перенесите поля в скрипт как данные конфигурации. Сам YAML не является JavaScript. Проверьте, что есть группа `PROXY`, а `MATCH,PROXY` из фрагмента остаётся единственным завершающим правилом `MATCH`.

</details>

[happ-link]: https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/happ/happ-routing-link.txt
[incy-link]: https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/incy/incy-routing-link.txt
[happ-json]: https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/happ/ru-speede-vpn.json
[sing-box-json]: https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/sing-box/ru-speede-vpn.json
[xray-json]: https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/xray/ru-speede-vpn.json
[mihomo-yaml]: https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/mihomo/ru-speede-vpn.yaml
[mihomo-rules]: https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/mihomo/rules-only.yaml
[geosite-release]: https://github.com/SpeedeMiner/Geosite-ru-light/tree/release
[geoip-cdn]: https://github.com/SpeedeMiner/Geoip-ru-server/tree/cdn
[geosite-dat]: https://cdn.jsdelivr.net/gh/SpeedeMiner/Geosite-ru-light@release/geosite_RU.dat
[geoip-dat]: https://cdn.jsdelivr.net/gh/SpeedeMiner/Geoip-ru-server@cdn/geoip_RU.dat
[geosite-ru-srs]: https://cdn.jsdelivr.net/gh/SpeedeMiner/Geosite-ru-light@release/geosite_RU.srs
[geosite-block-srs]: https://cdn.jsdelivr.net/gh/SpeedeMiner/Geosite-ru-light@release/geosite_BLOCK.srs
[geoip-ru-srs]: https://cdn.jsdelivr.net/gh/SpeedeMiner/Geoip-ru-server@cdn/geoip_RU.srs
[geoip-private-srs]: https://cdn.jsdelivr.net/gh/SpeedeMiner/Geoip-ru-server@cdn/geoip_PRIVATE.srs

## Как выбирается маршрут

| Приоритет | Действие | Источник решения |
| --- | --- | --- |
| 1 | BLOCK | `BLOCK`, `WIN-SPY` и явные IP-исключения |
| 2 | PROXY | Google Play, GitHub, Twitch Ads, YouTube, Telegram, `4pda.to`, домен вложений Discord и явные IP-исключения |
| 3 | DIRECT | RU и остальные прямые категории из эталона, локальные адреса, GeoIP RU |
| 4 | PROXY | Всё, для чего не нашлось правила |

Правила сравниваются с теми данными о назначении, которые есть у ядра. Happ и Xray/V2Ray используют `IPIfNonMatch`: при совпадении домена второй проход по разрешённому IP не выполняется. В Xray/V2Ray нельзя добавлять завершающий catch-all в `routing.rules`: он предотвратит второй проход. Маршрут по умолчанию задаёт первый outbound. В Mihomo и sing-box разрешение имени и наборы локальных адресов реализованы средствами соответствующего ядра, поэтому результаты могут отличаться там, где домен и его IP подпадают под разные правила. В профиле Happ оба домена записаны без префиксов. В остальных профилях для вложений Discord сохраняется точное совпадение с указанным именем, а для `4pda.to` — совпадение с доменом и его поддоменами.

Mihomo использует MRS (`domain` и `ipcidr`) и `GEOIP,PRIVATE,DIRECT,no-resolve`. Для этого правила полному профилю нужен [стандартный GeoIP DAT MetaCubeX](https://github.com/MetaCubeX/meta-rules-dat/releases/download/latest/geoip.dat), поскольку Mihomo проверяет наличие категории CN при загрузке DAT. Если автоматическая загрузка недоступна, сохраните этот файл как `GeoIP.dat` в рабочем каталоге ядра. Маршрут RU берётся из `geoip_RU.mrs`, а не из стандартного DAT. sing-box использует бинарные SRS и `ip_is_private`. Xray/V2Ray читают DAT через `ext:`. Значения DNS hosts для двух доменов ФНС взяты из эталона. Маршрутизация HTTP/SOCKS-клиента не меняет системный DNS сторонних приложений.

## Обновление и проверка

Эталон политики — [шаблон Happ](happ/ru-speede-vpn.template.json). При изменении правил перегенерируйте все клиенты. Расписание обновления ссылок Happ и Incy — ежедневно в 04:30 UTC, также есть ручной запуск в GitHub Actions. Один Unix Timestamp используется в обоих URL геобаз, `LastUpdated` и `lastUpdatedDate`. Он показывает момент генерации профиля, а не время публикации обеих баз.

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/update_happ_profile.py
python3 scripts/render_profiles.py
python3 -m pytest -q
python3 scripts/update_happ_profile.py --check
python3 scripts/render_profiles.py --check
python3 scripts/validate_clients.py
```

Последняя команда проверяет конфигурации на Linux x86-64 официальными бинарниками с зафиксированными SHA-256. Ей нужен сетевой доступ к GitHub для скачивания бинарников и геоданных.
