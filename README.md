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
 
