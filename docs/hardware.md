# Hardware and mounting

The panel uses a Waveshare ESP32-S3-Touch-LCD-7B with a 1024 × 600 RGB display and GT911 touchscreen. It is mounted horizontally using a custom magnetic 3D-printed bracket designed to fit an existing Gira 0639 00 wall enclosure.

The mount is intended to keep the front visually flush while allowing the panel to be removed for service and physical reset. Verify mechanical clearance, electrical safety and thermal behavior for your own installation. 

## Download the 3D-printable mount

[Waveshare ESP32-S3-Touch-LCD-7B magnetic flush wall mount — Printables](https://www.printables.com/model/1952517-waveshare-esp32-s3-touch-lcd-7b-magnetic-flush-wal)

The model is hosted on Printables. Refer to the listing for the available files, printing instructions and applicable model license.

## Serial diagnostics

For this board, the UART1-labelled USB-to-serial interface provides a convenient debugging connection to the ESP32's UART0. The development firmware uses the following ESPHome logger configuration:

```yaml
logger:
  hardware_uart: UART0
  baud_rate: 115200
  level: DEBUG
```

The native USB interface may not enumerate in the board's default CAN configuration. Consult the board documentation before changing hardware routing or power connections.

## Display power sequencing

Development testing has explored gating the backlight and LCD power during OTA and restarting the display during boot. This addressed some blank/white-display behavior in testing, but touch recovery after OTA has not been universally reliable. The removable mounting bracket permits physical reset when necessary.
