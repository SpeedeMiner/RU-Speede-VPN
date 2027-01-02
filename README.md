<p align="center">
  <a href="https://github.com/SpeedeMiner/Geoip-ru-server">🌎 GeoIP</a> ·
  <a href="https://github.com/SpeedeMiner/Geosite-ru-light">🌐 GeoSite</a> ·
  <strong>⚡ RU-Speede-VPN</strong>
</p>

<p align="center">
  <a href="https://github.com/SpeedeMiner/RU-Speede-VPN/actions/workflows/validate.yml"><img alt="Validate client profiles" src="https://github.com/SpeedeMiner/RU-Speede-VPN/actions/workflows/validate.yml/badge.svg?branch=main"></a>
  <a href="https://www.jsdelivr.com/package/gh/SpeedeMiner/RU-Speede-VPN"><img alt="jsDelivr hits" src="https://img.shields.io/jsdelivr/gh/hm/SpeedeMiner/RU-Speede-VPN"></a>
  <a href="https://github.com/SpeedeMiner/RU-Speede-VPN"><img alt="GitHub stars" src="https://img.shields.io/github/stars/SpeedeMiner/RU-Speede-VPN"></a>
  <img alt="Happ & Incy" src="https://img.shields.io/badge/Happ%20%2F%20Incy-Deeplink-2563EB">
  <img alt="Mihomo" src="https://img.shields.io/badge/Mihomo-MRS-0EA5E9">
  <img alt="sing-box" src="https://img.shields.io/badge/sing--box-SRS-475569">
  <img alt="Xray / V2Ray" src="https://img.shields.io/badge/Xray%20%2F%20V2Ray-DAT-DB2777">
</p>

![RU-Speede-VPN — Ultra-Light VPN Routing Profiles](assets/ru-speede-vpn-banner.jpeg)

<p align="center">
  Готовые ультралёгкие профили маршрутизации: российские сервисы и локальные сети идут <strong>напрямую</strong>, приоритетные исключения и остальной интернет — <strong>через прокси</strong>, трекеры и телеметрия — в <strong>блок</strong>.<br>
  <em>Перед импортом добавьте в клиент свой сервер или подписку.</em>
</p>

<p align="center">
  <a href="#клиенты">Клиенты</a> ·
  <a href="#быстрый-импорт-в-happ--incy">Happ / Incy</a> ·
  <a href="#3x-ui">3x-ui</a> ·
  <a href="#преимущества">Преимущества</a> ·
  <a href="#что-роутится">Что роутится</a> ·
  <a href="#dns">DNS</a> ·
  <a href="#геоданные">Геоданные</a> ·
  <a href="#шаблоны-ядер">Шаблоны ядер</a>
</p>

## Клиенты

| Клиент | Платформы | Файлы | Настройка |
| --- | --- | --- | --- |
| <img src="assets/icons/happ.svg" width="24" height="24" align="absmiddle" alt="Happ"> **Happ** | iOS, Android, Desktop | [TXT][happ-link] · [JSON][happ-json] | [Импорт в 1 клик](#быстрый-импорт-в-happ--incy) |
| <img src="assets/icons/incy.svg" width="24" height="24" align="absmiddle" alt="Incy"> **Incy** | iOS, macOS, Windows, Linux | [TXT][incy-link] | [Импорт в 1 клик](#быстрый-импорт-в-happ--incy) |
| <img src="assets/icons/v2rayng.svg" width="24" height="24" align="absmiddle" alt="v2rayNG"> **v2rayNG** | Android | [Raw](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/v2rayng/rules.json) · [CDN](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/v2rayng/rules.json) | [Инструкция](#инструкции-по-клиентам) |
| <img src="assets/icons/v2rayn.svg" width="24" height="24" align="absmiddle" alt="v2rayN"> **v2rayN** | Windows, Linux, macOS | [Raw](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/v2rayn/rules.json) · [CDN](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/v2rayn/rules.json) | [Инструкция](#инструкции-по-клиентам) |
| <img src="assets/icons/throne.svg" width="24" height="24" align="absmiddle" alt="Throne"> **Throne** | Windows, Linux, macOS | [Raw](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/throne/route.json) · [CDN](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/throne/route.json) | [Инструкция](#инструкции-по-клиентам) |
| <img src="assets/icons/clash-verge.svg" width="24" height="24" align="absmiddle" alt="Clash Verge Rev"> **Clash Verge Rev / Party / Sparkle** | Windows, Linux, macOS | [Raw](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/mihomo/override.js) · [CDN](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/mihomo/override.js) | [Инструкция](#инструкции-по-клиентам) |
| <img src="assets/icons/flclash.svg" width="24" height="24" align="absmiddle" alt="FlClash"> **FlClash / Clash Meta** | Android, Desktop | [YAML][mihomo-rules] | [Инструкция](#инструкции-по-клиентам) |
| <img src="assets/icons/sing-box.svg" width="24" height="24" align="absmiddle" alt="sing-box"> **sing-box** (`SFA` / `SFI` / `SFM`) | Android, iOS, macOS | [JSON][sing-box-json] | [Инструкция](#инструкции-по-клиентам) |
| <img src="assets/icons/karing.svg" width="24" height="24" align="absmiddle" alt="Karing"> **Karing** | iOS, Android, Desktop | [Группы](karing/groups.md) | [Инструкция](#инструкции-по-клиентам) |
| <img src="assets/icons/streisand.svg" width="24" height="24" align="absmiddle" alt="Streisand"> **Streisand** | iOS, macOS | [Xray JSON][xray-json] | [Инструкция](#инструкции-по-клиентам) |

> [!TIP]
> Для самой свежей версии файла используйте **GitHub Raw** — зеркало **jsDelivr CDN** может отдавать кэш с небольшой задержкой. Для запуска ядра напрямую см. [Шаблоны ядер](#шаблоны-ядер).

## Быстрый импорт в Happ / Incy

<!-- BEGIN_HAPP_LINK -->
[Импортировать в Happ](happ://routing/add/eyJOYW1lIjoiUlUtU3BlZWRlLVZQTiIsIkdsb2JhbFByb3h5IjoidHJ1ZSIsIlJvdXRlT3JkZXIiOiJibG9jay1wcm94eS1kaXJlY3QiLCJSZW1vdGVETlNUeXBlIjoiRG9IIiwiUmVtb3RlRE5TRG9tYWluIjoiaHR0cHM6Ly84LjguOC44L2Rucy1xdWVyeSIsIlJlbW90ZUROU0lQIjoiOC44LjguOCIsIkRvbWVzdGljRE5TVHlwZSI6IkRvSCIsIkRvbWVzdGljRE5TRG9tYWluIjoiaHR0cHM6Ly83Ny44OC44LjgvZG5zLXF1ZXJ5IiwiRG9tZXN0aWNETlNJUCI6Ijc3Ljg4LjguOCIsIkdlb2lwdXJsIjoiaHR0cHM6Ly9jZG4uanNkZWxpdnIubmV0L2doL1NwZWVkZU1pbmVyL0dlb2lwLXJ1LXNlcnZlckBjZG4vZ2VvaXBfUlUuZGF0P3Y9MTc5ODg5MDA4NiIsIkdlb3NpdGV1cmwiOiJodHRwczovL2Nkbi5qc2RlbGl2ci5uZXQvZ2gvU3BlZWRlTWluZXIvR2Vvc2l0ZS1ydS1saWdodEByZWxlYXNlL2dlb3NpdGVfUlUuZGF0P3Y9MTc5ODg5MDA4NiIsIkxhc3RVcGRhdGVkIjoiMTc5ODg5MDA4NiIsImxhc3RVcGRhdGVkRGF0ZSI6IjE3OTg4OTAwODYiLCJEbnNIb3N0cyI6eyJsa2ZsMi5uYWxvZy5ydSI6IjIxMy4yNC42NC4xNzUiLCJsa25wZC5uYWxvZy5ydSI6IjIxMy4yNC42NC4xODEifSwiRGlyZWN0U2l0ZXMiOlsiZ2Vvc2l0ZTpydSIsImdlb3NpdGU6bWljcm9zb2Z0IiwiZ2Vvc2l0ZTphcHBsZSIsImdlb3NpdGU6ZXBpY2dhbWVzIiwiZ2Vvc2l0ZTpyaW90IiwiZ2Vvc2l0ZTplc2NhcGVmcm9tdGFya292IiwiZ2Vvc2l0ZTpzdGVhbSIsImdlb3NpdGU6dHdpdGNoIiwiZ2Vvc2l0ZTpwaW50ZXJlc3QiLCJnZW9zaXRlOmZhY2VpdCJdLCJEaXJlY3RJcCI6WyJnZW9pcDpwcml2YXRlIiwiZ2VvaXA6cnUiXSwiUHJveHlTaXRlcyI6WyJnZW9zaXRlOmdvb2dsZS1wbGF5IiwiZ2Vvc2l0ZTpnaXRodWIiLCJnZW9zaXRlOnR3aXRjaC1hZHMiLCJnZW9zaXRlOnlvdXR1YmUiLCJnZW9zaXRlOnRlbGVncmFtIiwiZGlzY29yZC1hdHRhY2htZW50cy11cGxvYWRzLXByZC5zdG9yYWdlLmdvb2dsZWFwaXMuY29tIiwiNHBkYS50byJdLCJQcm94eUlwIjpbIjE2Mi4yNTQuMTkyLjAvMjEiLCIxNTUuMTMzLjIyNC4wLzE5IiwiMTAzLjI4LjU0LjAvMjQiLCIxMDMuMTAuMTI0LjAvMjMiLCIyMDUuMTk2LjYuMTQ5LzMyIiwiNDUuMTIxLjE4NC42LzMyIiwiMTQ2LjY2LjE1Mi4zNi8zMiIsIjEwNC4xOC4yOS4xMjMvMzIiLCIxNTAuMTcxLjEwOS41MS8zMiIsIjE0My4yNDQuNDUuMTc3LzMyIiwiMzEuMTMxLjI1My4yNTAvMzIiXSwiQmxvY2tTaXRlcyI6WyJnZW9zaXRlOmJsb2NrIiwiZ2Vvc2l0ZTp3aW4tc3B5Il0sIkJsb2NrSXAiOlsiNS4xMDEuNDAuNDEiLCIzNC4xNjAuMTExLjE0NSIsIjQ2LjE2NS4xOTkuNyIsIjUyLjIxMS4zNi44MiIsIjkwLjE1Ni4yMzIuMjYiLCIxODUuMTYuMTQ4LjkzIiwiMjE2LjIzOS4zMi4yMjMiXSwiRG9tYWluU3RyYXRlZ3kiOiJJUElmTm9uTWF0Y2giLCJGYWtlRE5TIjoiZmFsc2UiLCJVc2VDaHVua0ZpbGVzIjoiZmFsc2UifQ==) · [Импортировать в Incy](incy://routing/add/eyJOYW1lIjoiUlUtU3BlZWRlLVZQTiIsIkdsb2JhbFByb3h5IjoidHJ1ZSIsIlJvdXRlT3JkZXIiOiJibG9jay1wcm94eS1kaXJlY3QiLCJSZW1vdGVETlNUeXBlIjoiRG9IIiwiUmVtb3RlRE5TRG9tYWluIjoiaHR0cHM6Ly84LjguOC44L2Rucy1xdWVyeSIsIlJlbW90ZUROU0lQIjoiOC44LjguOCIsIkRvbWVzdGljRE5TVHlwZSI6IkRvSCIsIkRvbWVzdGljRE5TRG9tYWluIjoiaHR0cHM6Ly83Ny44OC44LjgvZG5zLXF1ZXJ5IiwiRG9tZXN0aWNETlNJUCI6Ijc3Ljg4LjguOCIsIkdlb2lwdXJsIjoiaHR0cHM6Ly9jZG4uanNkZWxpdnIubmV0L2doL1NwZWVkZU1pbmVyL0dlb2lwLXJ1LXNlcnZlckBjZG4vZ2VvaXBfUlUuZGF0P3Y9MTc5ODg5MDA4NiIsIkdlb3NpdGV1cmwiOiJodHRwczovL2Nkbi5qc2RlbGl2ci5uZXQvZ2gvU3BlZWRlTWluZXIvR2Vvc2l0ZS1ydS1saWdodEByZWxlYXNlL2dlb3NpdGVfUlUuZGF0P3Y9MTc5ODg5MDA4NiIsIkxhc3RVcGRhdGVkIjoiMTc5ODg5MDA4NiIsImxhc3RVcGRhdGVkRGF0ZSI6IjE3OTg4OTAwODYiLCJEbnNIb3N0cyI6eyJsa2ZsMi5uYWxvZy5ydSI6IjIxMy4yNC42NC4xNzUiLCJsa25wZC5uYWxvZy5ydSI6IjIxMy4yNC42NC4xODEifSwiRGlyZWN0U2l0ZXMiOlsiZ2Vvc2l0ZTpydSIsImdlb3NpdGU6bWljcm9zb2Z0IiwiZ2Vvc2l0ZTphcHBsZSIsImdlb3NpdGU6ZXBpY2dhbWVzIiwiZ2Vvc2l0ZTpyaW90IiwiZ2Vvc2l0ZTplc2NhcGVmcm9tdGFya292IiwiZ2Vvc2l0ZTpzdGVhbSIsImdlb3NpdGU6dHdpdGNoIiwiZ2Vvc2l0ZTpwaW50ZXJlc3QiLCJnZW9zaXRlOmZhY2VpdCJdLCJEaXJlY3RJcCI6WyJnZW9pcDpwcml2YXRlIiwiZ2VvaXA6cnUiXSwiUHJveHlTaXRlcyI6WyJnZW9zaXRlOmdvb2dsZS1wbGF5IiwiZ2Vvc2l0ZTpnaXRodWIiLCJnZW9zaXRlOnR3aXRjaC1hZHMiLCJnZW9zaXRlOnlvdXR1YmUiLCJnZW9zaXRlOnRlbGVncmFtIiwiZGlzY29yZC1hdHRhY2htZW50cy11cGxvYWRzLXByZC5zdG9yYWdlLmdvb2dsZWFwaXMuY29tIiwiNHBkYS50byJdLCJQcm94eUlwIjpbIjE2Mi4yNTQuMTkyLjAvMjEiLCIxNTUuMTMzLjIyNC4wLzE5IiwiMTAzLjI4LjU0LjAvMjQiLCIxMDMuMTAuMTI0LjAvMjMiLCIyMDUuMTk2LjYuMTQ5LzMyIiwiNDUuMTIxLjE4NC42LzMyIiwiMTQ2LjY2LjE1Mi4zNi8zMiIsIjEwNC4xOC4yOS4xMjMvMzIiLCIxNTAuMTcxLjEwOS41MS8zMiIsIjE0My4yNDQuNDUuMTc3LzMyIiwiMzEuMTMxLjI1My4yNTAvMzIiXSwiQmxvY2tTaXRlcyI6WyJnZW9zaXRlOmJsb2NrIiwiZ2Vvc2l0ZTp3aW4tc3B5Il0sIkJsb2NrSXAiOlsiNS4xMDEuNDAuNDEiLCIzNC4xNjAuMTExLjE0NSIsIjQ2LjE2NS4xOTkuNyIsIjUyLjIxMS4zNi44MiIsIjkwLjE1Ni4yMzIuMjYiLCIxODUuMTYuMTQ4LjkzIiwiMjE2LjIzOS4zMi4yMjMiXSwiRG9tYWluU3RyYXRlZ3kiOiJJUElmTm9uTWF0Y2giLCJGYWtlRE5TIjoiZmFsc2UiLCJVc2VDaHVua0ZpbGVzIjoiZmFsc2UifQ==) · Обновлено 2027-01-02 11:41:26 UTC · Unix `1798890086`

Если GitHub не открывает ссылку, скопируйте её из [happ-routing-link.txt](happ/happ-routing-link.txt) или [incy-routing-link.txt](incy/incy-routing-link.txt) и импортируйте её в соответствующее приложение.
<!-- END_HAPP_LINK -->

Прямые файлы: [happ-routing-link.txt (CDN)](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/happ/happ-routing-link.txt) · [incy-routing-link.txt (CDN)](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/incy/incy-routing-link.txt) · JSON ([Raw](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/happ/ru-speede-vpn.json) / [CDN](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/happ/ru-speede-vpn.json)).

## 3x-ui

| Поле панели | GitHub Raw | jsDelivr CDN (рекомендуется) |
| --- | --- | --- |
| <img src="assets/icons/3x-ui.svg" width="22" height="22" align="absmiddle" alt="3x-ui"> **Remote Clash Routing** | [YAML](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/mihomo/ru-speede-vpn-3xui-routing.yaml) | [YAML (CDN)](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/mihomo/ru-speede-vpn-3xui-routing.yaml) |
| <img src="assets/icons/happ.svg" width="22" height="22" align="absmiddle" alt="Happ"> **Happ Routing** | [TXT](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/happ/happ-routing-link.txt) | [TXT (CDN)](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/happ/happ-routing-link.txt) |
| <img src="assets/icons/incy.svg" width="22" height="22" align="absmiddle" alt="Incy"> **Incy Routing** | [TXT](https://raw.githubusercontent.com/SpeedeMiner/RU-Speede-VPN/main/incy/incy-routing-link.txt) | [TXT (CDN)](https://cdn.jsdelivr.net/gh/SpeedeMiner/RU-Speede-VPN@main/incy/incy-routing-link.txt) |

Скопируйте URL из столбца **jsDelivr CDN** и вставьте в нужное поле панели. Для применения секций `dns` и `sniffer` в **Remote Clash Routing** включите `Remote DNS` (полный Mihomo YAML в это поле не вставляйте).

## Инструкции по клиентам

<details>
<summary><img src="assets/icons/v2rayng.svg" width="20" height="20" align="absmiddle" alt="v2rayNG"> <strong>v2rayNG (Android)</strong></summary>

1. В **Файлах ресурсов** добавьте по URL [geosite_RU.dat][geosite-dat] и [geoip_RU.dat][geoip-dat], сохранив регистр имён, и обновите их.
2. Откройте [rules.json](v2rayng/rules.json), скопируйте весь JSON от `[` до `]` и в **Настройках маршрутизации** нажмите **Импорт правил из буфера обмена**.
3. Выберите стратегию `IPIfNonMatch` и подключитесь к своему серверу Xray.

</details>

<details>
<summary><img src="assets/icons/v2rayn.svg" width="20" height="20" align="absmiddle" alt="v2rayN"> <strong>v2rayN (Windows, Linux, macOS)</strong></summary>

1. Сохраните [geosite_RU.dat][geosite-dat] и [geoip_RU.dat][geoip-dat] в папку `bin` v2rayN рядом со стандартными DAT.
2. В **Настройках маршрутизации** создайте профиль `RU-Speede-VPN`, импортируйте [rules.json](v2rayn/rules.json) (из файла или по Raw URL) и выберите `IPIfNonMatch`.
3. Активируйте профиль на ядре **Xray** с выходом `proxy` по умолчанию (правила `ext:` требуют Xray).

</details>

<details>
<summary><img src="assets/icons/throne.svg" width="20" height="20" align="absmiddle" alt="Throne"> <strong>Throne (Desktop)</strong></summary>

Создайте профиль маршрутизации в режиме **Raw**, вставьте целиком [route.json](throne/route.json) и активируйте его. Автоматическую обработку DNS и sniffing оставьте включённой (`-1` — прокси, `-2` — напрямую). Для первичной загрузки SRS нужен рабочий прокси.

</details>

<details>
<summary><img src="assets/icons/clash-verge.svg" width="20" height="20" align="absmiddle" alt="Clash Verge Rev"> <strong>Clash Verge Rev / Clash Party / Sparkle</strong></summary>

Добавьте [override.js](mihomo/override.js) как JavaScript-расширение подписки и укажите в `const group = "PROXY"` точное имя вашей прокси-группы. Скрипт заменит правила, включит режим `Rule` и сохранит узлы.

</details>

<details>
<summary><img src="assets/icons/flclash.svg" width="20" height="20" align="absmiddle" alt="FlClash"> <strong>FlClash / Clash Meta for Android</strong></summary>

В локальной копии YAML замените `rules` и добавьте `rule-providers` из [rules-only.yaml](mihomo/rules-only.yaml) (нужны группа `PROXY`, режим `Rule` и стандартный `GeoIP.dat` MetaCubeX с `PRIVATE`).

</details>

<details>
<summary><img src="assets/icons/sing-box.svg" width="20" height="20" align="absmiddle" alt="sing-box"> <strong>sing-box (Android SFA / Apple SFI, SFM)</strong></summary>

Скачайте [ru-speede-vpn.json](sing-box/ru-speede-vpn.json), заполните параметры своего сервера VLESS Reality в секции `GER` (`server`, `uuid`, `server_name`, `public_key`, `short_id`) и импортируйте локальный профиль.

</details>

<details>
<summary><img src="assets/icons/karing.svg" width="20" height="20" align="absmiddle" alt="Karing"> <strong>Karing</strong></summary>

В **Маршрутизация → Правила → Пользовательские группы** создайте `BLOCK`, `PROXY`, `DIRECT` и перенесите значения из [karing/groups.md](karing/groups.md) (по одному на строку; поле `Rule Set` принимает ссылки на `.srs`).

</details>

<details>
<summary><img src="assets/icons/streisand.svg" width="20" height="20" align="absmiddle" alt="Streisand"> <strong>Streisand (iOS / macOS)</strong></summary>

Добавьте `geosite_RU.dat` и `geoip_RU.dat` в **Assets**, затем перенесите 6 правил после `speede-dns` из [xray/ru-speede-vpn.json](xray/ru-speede-vpn.json).

</details>

## Преимущества

### 🌎 Кастомный GeoIP — [GitHub](https://github.com/SpeedeMiner/Geoip-ru-server)

Сверхкомпактные базы с полной поддержкой **IPv4 и IPv6** (`geoip_RU.dat` ~184 КБ, `geoip_RU.srs` ~65 КБ, `geoip_RU.mrs` ~77 КБ, `.txt` и SHA-256) — внутри только `RU` и `PRIVATE` (~14 970 RU CIDR):

- ➕ **Authoritative Core**: RIR-диапазоны РФ/РБ/КЗ, отобранные региональные ASN, наблюдения `ipverse`, статические overrides и проверенные операторские префиксы
- ➕ **Корпоративный реестр из 294 ASN** (169 `CORE_CORPORATE` + 125 `SHARED_INFRA`, включая 14 `LOCAL_CLOUD`) со 100% покрытием защищённых классов (`0/0` потерь по IPv4/IPv6)
- ➕ **Verified Service Overlay** (6 сервисных ASN): Qrator Labs, Kinescope, StormWall и DDoS-Guard (с точечным исключением 6 сторонних зарубежных `/24`)
- ➖ **Защита от ложных срабатываний**: приоритет `PRIVATE` над `RU`, `Global Infrastructure Guard` (запрет глобальных CDN/инфраструктурных ASN, включая `AS714`), отдельная защита Telegram и режим `classification-only` для `SHARED_INFRA`
- 🛡️ **Контроль качества**: Pure-Go (`geoip-ctl`), 42 эталонные фикстуры маршрутизации, 8 детекторов устаревания с частичным split CIDR и round-trip сверка `DAT`/`SRS`/`MRS`

### 🌐 Кастомный Geosite — [GitHub](https://github.com/SpeedeMiner/Geosite-ru-light)

Компактная база доменных правил (**18 категорий**) в форматах `geosite_RU.dat`, `.srs` и `.mrs` с контрольными суммами SHA-256 на GitHub Releases и jsDelivr CDN:

- ➕ **Точечное покрытие РФ/РБ/КЗ**: российские банки, госсервисы, ЭДО, корпоративные API и CDN без затягивания глобальных зон целиком
- ➕ **6-уровневый pipeline поиска доменов**: corporate ASN из `Geoip-ru-server`, официальные API, CT/TLS SAN, HTML/CSP, RuStore, CrUX/Tranco и отобранные внешние списки с автодедупликацией
- ➖ **Без мусора**: Habr и 4PDA вынесены из `RU`, а запаркованные, истёкшие и закрытые домены автоматически вычищаются (7-цикловый аудит + 4 предохранителя)
- 🛡️ **Воспроизводимая сборка**: Pure Go, `go test -race`, строгий семантический gate и проверка всех 80 артефактов

### 🗺 Что роутится

Порядок приоритетов во всех профилях: **`BLOCK`** → **`PROXY` (приоритетные исключения)** → **`DIRECT`** → **`PROXY` (весь остальной трафик)**.

#### 🔴 BLOCK (блокировка)

| Что | Зачем |
| --- | --- |
| 🚫 `win-spy` | Отключаем телеметрию и слежку Windows |
| 🚫 `block` | Блокируем рекламу, трекеры и IP-чекеры |
| 🚫 Явные IP-исключения (7 IP) | Точечная блокировка проблемных IP-адресов |

#### 🟢 DIRECT (напрямую)

| Что | Зачем |
| --- | --- |
| ✅ `ru` + `GeoIP RU` и `PRIVATE` | Банки, госсервисы, корпоративные API/CDN (РФ/РБ/КЗ) и локальные сети без нагрузки на VPN |
| ✅ `apple`, `microsoft` | Корректная работа устройств, пуш-уведомлений и обновлений + экономия трафика сервера |
| ✅ `steam`, `epicgames`, `riot`, `escapefromtarkov` | Игровые платформы напрямую — минимальный пинг, экономия трафика и стабильные античиты |
| ✅ `faceit` | Стабильный коннект и корректный подбор серверов для игроков из РФ |
| ✅ `twitch` | Прямая передача основного видеопотока для экономии трафика сервера |
| ✅ `pinterest` | Быстрая и стабильная работа сервиса напрямую |

#### 🔵 PROXY (через VPN)

| Что | Зачем |
| --- | --- |
| 🌐 `google-play` | Стабильная работа Google Play и сервисов Android |
| 🌐 `youtube` | Обход замедления и ограничений ТСПУ |
| 🌐 `telegram` | Стабильное соединение и обход блокировок |
| 🌐 `github` | Бесперебойный доступ к репозиториям, релизам и raw-файлам |
| 🌐 `twitch-ads` | Вывод рекламного/плеерного трафика Twitch через прокси отдельно от основного потока |
| 🌐 `4pda.to` и вложения Discord | Корректная работа форума 4PDA и загрузка медиавложений Discord (`storage.googleapis.com`) |
| 🌐 Явные IP-исключения (11 CIDR/IP) | Приоритетный вывод проблемных подсетей и серверов через прокси поверх `DIRECT` |
| 🌐 Весь остальной интернет | Всё, что не попало в `BLOCK` и `DIRECT`, автоматически идёт через `PROXY` |

### 🇷🇺 DNS

| Назначение | Сервер | Зачем |
| --- | --- | --- |
| 🏠 **Domestic (direct)** | Яндекс DoH (`common.dot.dns.yandex.net`, `skipFallback: true`) | Быстрый резолвинг для `ru`, Apple, Microsoft, игр, Twitch, Pinterest и Faceit в РФ без утечки на фолбэк |
| 🌍 **Remote (proxy)** | Google DoH (`dns.google`) | Защищённый резолвинг через прокси для `google-play`, `github`, `youtube`, `telegram`, `twitch-ads`, `4pda.to`, Discord и остального интернета |
| 📌 **Статические `hosts`** | `lkfl2.nalog.ru`, `lknpd.nalog.ru` | Зафиксированные IP для стабильного входа в личные кабинеты ФНС России |

## Геоданные

| Файл | GitHub Release | jsDelivr CDN |
| --- | --- | --- |
| `geosite_RU.dat` | [Скачать](https://github.com/SpeedeMiner/Geosite-ru-light/releases/latest/download/geosite_RU.dat) | [CDN][geosite-dat] |
| `geoip_RU.dat` | [Скачать](https://github.com/SpeedeMiner/Geoip-ru-server/releases/latest/download/geoip_RU.dat) | [CDN][geoip-dat] |
| `geosite_RU.srs` | [Скачать](https://github.com/SpeedeMiner/Geosite-ru-light/releases/latest/download/geosite_RU.srs) | [CDN][geosite-ru-srs] |
| `geosite_BLOCK.srs` | [Скачать](https://github.com/SpeedeMiner/Geosite-ru-light/releases/latest/download/geosite_BLOCK.srs) | [CDN][geosite-block-srs] |
| `geoip_RU.srs` | [Скачать](https://github.com/SpeedeMiner/Geoip-ru-server/releases/latest/download/geoip_RU.srs) | [CDN][geoip-ru-srs] |
| `geoip_PRIVATE.srs` | [Скачать](https://github.com/SpeedeMiner/Geoip-ru-server/releases/latest/download/geoip_PRIVATE.srs) | [CDN][geoip-private-srs] |
| `geoip.dat` *(MetaCubeX для Mihomo `PRIVATE`)* | [Скачать](https://github.com/MetaCubeX/meta-rules-dat/releases/download/latest/geoip.dat) | — |

## Шаблоны ядер

| Ядро | Профиль | Что настроить |
| --- | --- | --- |
| <img src="assets/icons/mihomo.svg" width="24" height="24" align="absmiddle" alt="Mihomo"> **Mihomo** | [Полный YAML](mihomo/ru-speede-vpn.yaml) · [только правила](mihomo/rules-only.yaml) | Заполните `GER` (VLESS Reality) в полном YAML или перенесите `rule-providers` и `rules` из `rules-only.yaml` (нужна группа `PROXY` и стандартный `GeoIP.dat` MetaCubeX). |
| <img src="assets/icons/sing-box.svg" width="24" height="24" align="absmiddle" alt="sing-box"> **sing-box** (`1.12` / `1.13`) | [Профиль JSON](sing-box/ru-speede-vpn.json) | Заполните `GER` (VLESS Reality). Включён TUN и mixed `127.0.0.1:7890`; все 19 `.srs` скачиваются через `PROXY` раз в сутки. |
| <img src="assets/icons/xray.svg" width="24" height="24" align="absmiddle" alt="Xray / V2Ray"> **Xray / V2Ray** | [Профиль JSON](xray/ru-speede-vpn.json) | Замените первый outbound `proxy` (по умолчанию SOCKS5 `127.0.0.1:1081`) на свой, сохраните `direct` и `block`. Скачайте `geosite_RU.dat` и `geoip_RU.dat`. |

<details>
<summary>⚙️ Подготовка GeoIP для <strong>V2Ray 5.53+</strong></summary>

V2Ray 5.53.0 не принимает `::ffff:0.0.0.0/96` внутри `PRIVATE`. Соберите совместимую копию в отдельный каталог (категория `RU` и исходный файл не меняются):

```bash
mkdir -p v2ray-assets
cp geosite_RU.dat v2ray-assets/
python3 scripts/prepare_v2ray_geoip.py geoip_RU.dat v2ray-assets/geoip_RU.dat
V2RAY_LOCATION_ASSET="$PWD/v2ray-assets" v2ray run -c xray/ru-speede-vpn.json
```

</details>

## 🔗 Связанные проекты

- [**Geoip-ru-server**](https://github.com/SpeedeMiner/Geoip-ru-server) — кастомные IPv4/IPv6-диапазоны (`geoip_RU.dat`, `.srs`, `.mrs`, `.txt`)
- [**Geosite-ru-light**](https://github.com/SpeedeMiner/Geosite-ru-light) — облегчённые и проверенные доменные списки (`geosite_RU.dat`, `.srs`, `.mrs`)
- [**RU-Speede-VPN**](https://github.com/SpeedeMiner/RU-Speede-VPN) — готовые конфиги роутинга, диплинки и профили для всех популярных клиентов

<p align="center">
  Ставь ⭐, чтобы не пропустить обновления баз и конфигов!<br>
  Сделано с ❤️ к быстрому и стабильному интернету!
</p>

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
