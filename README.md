<div align="center">

<img src="assets/bio-leak-three-states.webp" alt="BIO LEAK SENSOR: DRY, WET and OFFLINE" width="100%">

# BIO LEAK SENSOR

**A sculpted, living water-leak sensor for Home Assistant.**

`v1.0.0` · `Home Assistant` · `Lovelace custom card` · `by Antarikfox`

[🌐 antarikfox.ru](https://www.antarikfox.ru)

</div>

---

[![Quality Control](https://github.com/Antarikfox/bio-leak-sensor/actions/workflows/quality.yml/badge.svg)](https://github.com/Antarikfox/bio-leak-sensor/actions/workflows/quality.yml)

## Three states. One instrument.

A water-leak indicator inspired by physical instrumentation: a sculpted ceramic enclosure, dark convex glass, state-dependent illumination and three recessed phosphor indicators. The card displays real Home Assistant entity state rather than pretending that a demonstration is live data.

| DRY | WET | OFFLINE |
|:---:|:---:|:---:|
| <img src="assets/bio-leak-dry.webp" width="260" alt="DRY body"> | <img src="assets/bio-leak-wet.webp" width="260" alt="WET body"> | <img src="assets/bio-leak-offline.webp" width="260" alt="OFFLINE body"> |
| Normal / dry | Leak detected | Sensor unavailable |

> The images above are the original **visual body assets**, not screenshots of a running Home Assistant installation. The card renders the live sensor state and telemetry on top of this artwork.

## Highlights

- Three original optical body states: **DRY / WET / OFFLINE**.
- Real `binary_sensor` integration with Home Assistant.
- Optional battery and signal/link telemetry.
- Built-in visual card configuration editor and localization options.
- Carefully recessed FOX DS-1-style phosphor indicators.
- Responsive layout for dashboards and Android tablets.
- Small author signature on the instrument and an author link in settings.
- No separate demo buttons in the dashboard card.

## Install via HACS (custom repository)

[![Open in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Antarikfox&repository=bio-leak-sensor&category=plugin)

Requires an existing HACS installation. Open the link above, or open HACS → menu → Custom repositories, add `https://github.com/Antarikfox/bio-leak-sensor` and select **Dashboard** (Plugin). Download BIO LEAK SENSOR, reload the frontend, then add the manual YAML card below. Check Dashboard Resources for the HACS-managed module if it is not registered automatically. Do not register both the manual and HACS copies.

Until a GitHub Release is published, HACS uses the default branch. This is a custom repository, not an official HACS catalog listing. Live HACS installation has not yet been verified.

**Установка через HACS:** добавь репозиторий как Dashboard, скачай карточку, обнови интерфейс и используй YAML ниже. Не подключай одновременно ручную и HACS-версию.

## Install manually

1. Download `bio-leak-sensor-card.js` from this repository.
2. Copy it to `/config/www/bio-leak-sensor-card.js` in Home Assistant.
3. Go to **Settings → Dashboards → Resources** and add:
   - URL: `/local/bio-leak-sensor-card.js`
   - Resource type: **JavaScript module**
4. Reload the Home Assistant frontend. If replacing an older version, clear the browser cache or add a cache-busting resource query such as `?v=1.0.0`.
5. Add a **Manual** card with the YAML below. Replace example entity IDs with your actual entities.

```yaml
type: custom:bio-leak-sensor-card
entity: binary_sensor.bathroom_water_leak
name: Ванная
battery_entity: sensor.bathroom_leak_battery
signal_entity: sensor.bathroom_leak_linkquality
brightness: 85
animation: true
leds: true
```

Only `type` and `entity` are essential for a basic card. Optional telemetry sensors must exist in your Home Assistant installation. For a `binary_sensor` using the `moisture` device class, `on` means moisture detected and `off` means dry; `unavailable` / `unknown` is shown as OFFLINE.

## Установка на русском

1. Скопируй `bio-leak-sensor-card.js` в `/config/www/`.
2. Добавь ресурс `/local/bio-leak-sensor-card.js` как **JavaScript module** в настройках панели Home Assistant.
3. Обнови интерфейс и добавь карточку через ручной YAML.
4. Подставь свои идентификаторы сущностей. Датчик протечки обязателен, батарея и качество связи необязательны.

**Важно:** для скачивания через некоторые браузеры и чаты доступна копия с именем `bio-leak-sensor-card-1.0.0.js.txt`. Перед установкой удали суффикс `.txt`, чтобы файл назывался `.js`.

## Troubleshooting

**Custom element doesn't exist**: check that the resource path is `/local/bio-leak-sensor-card.js`, its type is JavaScript module, and the file is actually in `/config/www/`. Refresh cached resources.

**Blank card / configuration error**: open browser developer tools to inspect the console, verify the uploaded file version, and check that your `entity` exists.

**No battery / signal values**: configure optional `battery_entity` and `signal_entity` with real sensor IDs.

## Release notes

### 1.0.0 · First public release

Based on the user-confirmed working **2.4.2 HA HOTFIX** build. Public version label reset to 1.0.0. Three original body states, Home Assistant integration, editor, telemetry, and sensor-only presentation retained.

## Credits & rights

**Design, artwork and software: by Antarikfox**  
[www.antarikfox.ru](https://www.antarikfox.ru)

© 2026 Antarikfox. All rights reserved. No open-source license is granted by this repository at this time. If you intend to distribute or modify the code beyond applicable law, contact the author for permission.
