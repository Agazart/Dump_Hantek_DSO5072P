# Dump_Hantek_DSO5072P
Dump Files for Hantek DSO5072P
 
## Tested hardware
 
| Item | Value |
|---|---|
| Scope | Hantek DSO5072P, motherboard Ver.1.01, 2015/5/26 |
| SoC | Samsung S3C2416 (JTAG ID `0x07926f0f`), 64 MB SDRAM |
| NAND | ISSI IS34ML01G084-TLI, 128 MiB, 2048 + 64 byte pages, 128 KiB blocks |
| U-Boot | 2009.11 for TQ2416, built Feb 20 2020 |
| JTAG | J-Link V9 clone, OpenOCD 0.12.0+dev |
 
## JTAG Pinout & Schematic (J901 — DSO5000B)

> Note: The source note says "9-Pin J901" on board DSO5000B, though it lists 10 pins (1–10). Confirm pad count and continuity with a multimeter before powering up.

| Pin | Signal | Notes |
|---:|---|---|
| 1 | `3.3V` (or NC / key — verify) | Listed as `1 - 2 - 3.3v` in source note |
| 2 | `3.3V` | Target VCC sense / supply (check before connecting J-Link `VTref`) |
| 3 | `nTRST` | JTAG Test Reset (active low) |
| 4 | `nRESET` (optional) | "may be nRESET but it connects without it" |
| 5 | `TDI` | Test Data In |
| 6 | `TDO` | Test Data Out |
| 7 | `TMS` | Test Mode Select |
| 8 | `GND` | Ground |
| 9 | `TCK` | Test Clock |
| 10 | `GND` | Ground |

## UART Pinout & Schematic (J801)

> Caution: Use a **3.3V logic** USB-to-UART adapter (never 5V TTL). Leave `VCC` disconnected unless you specifically need to power/reference an isolated adapter; cross `TX` and `RX` (`J801 TX -> USB RX`, `J801 RX -> USB TX`).

| Pin | Signal | Notes |
|---:|---|---|
| 1 | `VCC` | Target supply rail (verify voltage with multimeter; usually leave NC) |
| 2 | `GND` | Ground |
| 3 | `TX` | Board transmit -> connect to USB-UART `RX` |
| 4 | `RX` | Board receive -> connect to USB-UART `TX` |

## NAND layout
 
| mtd | Name | Offset | Size (approx.) | U-Boot menu |
|---|---|---|---|---|
| 0 | u-boot | `0x0000000` | 1 MiB | `1` |
| 1 | params | `0x0100000` | 512 KiB | |
| 2 | logo | `0x0180000` | 2 MiB | `2` |
| 3 | misc | `0x0380000` | 512 KiB | `3` erases it |
| 4 | kernel | `0x0400000` | 4 MiB | `4` |
| 5 | rootfs | `0x0800000` | 70 MiB | `5` |
| 6 | kernel_bk | `0x4E00000` | 4 MiB | `6` |
| 7 | recover | `0x5200000` | check `/proc/mtd` | `7` |
 

The logo is a raw 800x480 RGB565 image at the start of its partition.
 
