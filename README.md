# Homey WallPanel

**Built from curiosity. Refined through debugging.**

![Homey WallPanel mounted on the wall, showing the overview dashboard](wallpanel-overview.webp)

*The installed WallPanel with its custom magnetic flush-mount frame. Private information on the display has been redacted.*

A custom smart home wall panel built with ESPHome, LVGL and Homey Pro. The project explores how a compact ESP32-S3 touchscreen can replace a traditional wall-mounted KNX interface while integrating a wide range of smart home services.

## Hardware

- Waveshare ESP32-S3-Touch-LCD-7B, 1024 × 600 RGB LCD
- ESP32-S3 with 16 MB flash and 8 MB PSRAM
- GT911 capacitive touchscreen
- Homey Pro (2023)
- Custom 3D-printed magnetic mount for an existing Gira wall enclosure

**3D-printable mounting bracket:** [Waveshare ESP32-S3-Touch-LCD-7B magnetic flush wall mount on Printables](https://www.printables.com/model/1952517-waveshare-esp32-s3-touch-lcd-7b-magnetic-flush-wal).

## What the panel does

- Lighting and dimming controls
- Room temperature monitoring and climate integration
- Electricity prices, energy consumption and peak demand history
- EV and charging status
- Weather and calendar views
- Door, garage and sensor status
- Visual notifications
- Automatic night mode, screen dimming and wake-only first touch
- System diagnostics, including memory, Wi-Fi and chip temperature
- Seasonal decorations, animated Advent candles and hidden Easter eggs

Some features depend on the configured Homey apps and devices. This is an independent personal project, not an official Homey or ESPHome product.

## Architecture

```mermaid
flowchart TD
    P[ESP32-S3 touchscreen] -->|Local HTTP requests| H[Homey Pro]
    H --> P
    H --> K[KNX lighting and climate]
    H --> E[Energy and EV integrations]
    H --> C[Weather and calendar]
    H --> S[Locks and sensors]
```

The panel renders its interface locally using LVGL and obtains data through Homey's HTTP API. MQTT and a separate Home Assistant installation are not required for this implementation. Individual Homey integrations may themselves depend on external services.

## Try it on a spare board

The standalone demo lets you try the screen and touch input without connecting to Homey. It displays a clock and sample temperature, and the light button only changes a simulated state.

- [Build and flash the demo](docs/getting-started.md)

![Illustration of the WallPanel waking on the first touch, opening a page on the second, and showing Matrix rain at 13:37](assets/wallpanel-tour.gif)

*Illustrated tour of the full WallPanel, using fictional data. This is not a recording of the standalone demo.*

## Project notes

- [Architecture and design](docs/architecture.md)
- [Hardware and mounting](docs/hardware.md)
- [LVGL startup watchdog investigation](docs/lvgl-startup.md)
- [Privacy and publication policy](docs/privacy.md)
- [Development status](CHANGELOG.md)

## Status

Development preview: v1.5.4 Preview 2. A recent build has booted successfully after investigating an LVGL initialization failure. Repeat boot and long-duration stability testing remain important. A standalone hardware demo is available above. The full household firmware is not included.

## Contributing

Technical discussion, reproducible bug reports and suggestions are welcome. Please remove credentials, device IDs and household information from logs or screenshots before posting.

The original standalone ESPHome example in [`demo/`](demo/) is licensed under [MIT](demo/LICENSE). This license does not cover the full WallPanel firmware, other repository content, or the mounting model. For the mounting model, refer to its Printables listing. Third-party projects retain their own licenses.
