# Try the standalone WallPanel demo

This example is for the **Waveshare ESP32-S3-Touch-LCD-7B** (1024 × 600, GT911). It exercises the board without Homey, Wi-Fi credentials or a real light. The temperatures are sample values and the light control changes demo state only.

If you already have a working WallPanel, keep its exact source, assets and a known-good firmware image before flashing. USB flashing replaces the software on the board. A spare board is the easiest way to try the demo; you do not need to remove or change the installed panel.

## Build and flash over USB

1. Install Python 3.12 or newer (below 3.16) using the [ESPHome installation guide](https://esphome.io/install/). Open a terminal in the repository root. Run `python -m venv .venv` and activate it with `.venv\Scripts\activate.bat` in Windows Command Prompt, or `source .venv/bin/activate` on macOS/Linux.
2. Install the patched ESPHome release in that environment, then validate and compile the example. See the [ESPHome Device Builder security advisory](https://esphome.io/blog/2026/12/11/critical-security-update-in-esphome-2026-11-3/). The issue does not affect already-running firmware. The first build needs internet access to fetch the ESP32 toolchain and libraries. The demo itself runs offline.

   ```text
   python -m pip install esphome==2026.11.3
   esphome config demo/wallpanel-demo.yaml
   esphome compile demo/wallpanel-demo.yaml
   ```

3. Connect a USB data cable to the board's USB-to-UART programming connector. Set the UART routing switch to UART1. Use the [7B board documentation](https://docs.waveshare.com/ESP32-S3-Touch-LCD-7B) to identify it; this is not the separate native USB connector. Find the serial port (for example, `COM5` on Windows or `/dev/ttyUSB0` on Linux). Close any serial monitor using it.
4. Run the following command, substituting your serial port:

   ```text
   esphome run demo/wallpanel-demo.yaml --device COM5
   ```

   If flashing cannot connect, follow the [Waveshare 7B bootloader steps](https://docs.waveshare.com/ESP32-S3-Touch-LCD-7B/FAQ). Exit download mode and reset after flashing if necessary.

## What to check on the panel

- A clock starts at 13:36 and advances using simulated time. It is not synchronized to the real time.
- The temperature reads 21.5 °C. This is a fixed sample, not a sensor reading.
- Tap the demo light button twice. Its indicator should change from OFF to ON and back to OFF without operating any real device. The 115200-baud serial log should report the same simulated state.

Power-cycle the board and repeat the touch test before calling the hardware test complete. If the display stays black, first check that it is the **7B** variant, not the similarly named 7. Open the serial log with `esphome logs demo/wallpanel-demo.yaml --device COM5` and record whether initialization completes. If the picture appears but touch does not respond, note whether the problem also happens after a full power cycle. Share only sanitized logs.

**Build verification:** Configuration validation and a full ESP32-S3 firmware build passed with ESPHome 2026.11.3 and ESP-IDF 5.5.6. Boot, display output and touch on a physical board have not been verified.
