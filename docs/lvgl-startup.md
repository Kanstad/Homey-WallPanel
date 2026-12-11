# LVGL startup watchdog investigation

## Environment

Waveshare ESP32-S3-Touch-LCD-7B, ESPHome 2026.11.2, ESP-IDF 5.5.6, a large LVGL UI and UART debug logging.

## Observed symptom

The firmware compiled and flashed, but the display remained black. The task watchdog reset CPU 1's loopTask after LVGL began setting the resolution to 1024 × 600. Decoding a matching firmware ELF identified the display resolution, default theme, style refresh and event dispatch paths in the backtrace.

Related upstream issue: [lvgl/lvgl#9982](https://github.com/lvgl/lvgl/issues/9982).

## Attempts and results

A local static reentrancy guard was added around the default theme initialization call in the resolution-change callback. A subsequent build still failed. Another approach considered was creating the ESPHome LVGL display directly at its physical resolution, avoiding the temporary 240 × 240 resolution and associated theme refresh.

A later build completed LVGL initialization in 50 ms and successfully booted with the expanded user interface. The exact final source diff has not yet been independently verified against the working binary. Neither a standalone workaround nor the precise root cause should be considered conclusively established. Code layout or timing sensitivity may also be relevant.

## Reproduction and next steps

Preserve the failing and working binaries, matching ELF files and exact source diffs. Repeat cold-boot tests and compare builds with one controlled change at a time. Local library edits can disappear on a clean build or dependency upgrade.

This is an investigation note, not a recommended universal LVGL patch.
