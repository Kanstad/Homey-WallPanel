# Architecture and design

The panel runs ESPHome on an ESP32-S3 and uses LVGL for its graphical interface. Homey Pro provides an integration layer between the panel and the devices and services already configured in the smart home.

## Local communication

The panel polls Homey's HTTP API and sends supported control requests. Device identifiers and authentication are deployment-specific. The design avoids requiring a separate MQTT broker. This does not mean that every upstream integration is cloud-independent.

## Interface design

The 1024 × 600 touchscreen provides a persistent navigation area, overview, dedicated control pages, a clock screensaver and diagnostics. Dimming and night mode reduce unnecessary illumination. The first touch after dimming is intended to wake the screen without issuing a device command. A cleaning mode is intended to prevent accidental interactions while wiping the display.

## Diagnostics

Useful measurements include free heap, minimum free heap, largest available heap block, PSRAM, request counts, request failures, latency, uptime, Wi-Fi RSSI and internal chip temperature. Chip temperature is not ambient room temperature.

## Reliability lessons

A successful build or flash does not prove successful runtime initialization. Capture serial logs and preserve the matching ELF file when investigating a crash. Test cold boots, OTA updates, touch input and long-running behavior separately.
