<!-- lastmod 2025-09-05 -->
<!-- image -->

Maxim &gt; Design Support &gt; Technical Documents &gt; Application Notes &gt; Optoelectronics &gt; APP 4638

Keywords: DS1874

APPLICATION NOTE 4638

## DS1874 Quick Reference Guide

By: Hrishikesh Shinde Mar 05, 2010

Abstract: This reference guide provides an alternate view of the register map for the DS1874 SFP+ controller with digital LDD interface. The register information is convenient when programming the device.

## Introduction

The DS1874 SFP+ controller with digital LDD interface allows programming of various options required to configure the alarms, warnings, lookup tables (LUTs), etc. This programmability necessitates a large register memory map. This application note provides an alternate view of the register map, which is convenient during programming.

## Memory Map of the DS1874

The DS1874 features nine separate memory tables that are internally organized into eight-byte rows.

The Lower memory is addressed from 00h to 7Fh and contains alarm and warning thresholds, flags, masks, several control registers, password entry area (PWE), and the Table Select byte.

Table 01h primarily contains user EEPROM (with PW1 level access) as well as alarm and warning-enable bytes.

Table 02h is a multifunction space that contains configuration registers, scaling and offset values, passwords, interrupt registers, and miscellaneous control bytes.

Table 04h contains a temperature-indexed LUT for controlling the modulation voltage. The modulation LUT can be programmed in 2°C increments over the -40°C to +102°C range.

Table 05h is empty by default. It can be configured to contain the alarm and warning-enable bytes from Table 01h, Registers F8h-FFh with the MASK bit enabled (Table 02h, Register 89h). In this case Table 01h will be empty.

Table 06h contains a temperature-indexed LUT that allows the APC set point to change as a function of temperature to compensate for Tracking Error (TE). The APC LUT has 36 entries that determine the APC setting in 4°C windows between -40°C and +100°C.

Table 07h contains a temperature-indexed LUT for control of DAC1. The LUT has 36 entries that determine the DAC setting in 4°C windows between -40°C and +100°C.

Table 08h contains a temperature-indexed LUT for control of DAC2. The LUT has 36 entries that determine the DAC setting in 4°C windows between -40°C and +100°C.

Auxiliary memory (device A0h) contains 256 bytes of EE memory accessible from address 00h to FFh. It is selected with the device address of A0h.

Refer to the tables below for a more complete detail of each byte's function, as well as for read/write permissions for each Byte.

## Shadowed EEPROM

Many nonvolatile memory locations (listed within the Register reference section below) are actually shadowed EEPROM and are controlled by the SEEB bit in Table 02h, Register 80h.

The DS1874 incorporates shadowed EEPROM memory locations for key memory addresses that can be written many times. By default the shadowed EEPROM bit, SEEB, is not set and these locations act as ordinary EEPROM. By setting SEEB, these locations function like SRAM cells. This allows an infinite number of write cycles without concern of wearing out the EEPROM, and it eliminates the requirement for the EEPROM write time. Because changes made with SEEB enabled do not affect the EEPROM, these changes are not retained through power cycles. The power-on value is the last value written with SEEB disabled. This function can be used to limit the number of EEPROM writes during calibration, or to change the monitor thresholds periodically during normal operation. This monitoring helps to reduce the number of times that EEPROM is written. The memory map description indicates which locations are shadowed EEPROM.

## DS1874 Memory Map

<!-- image -->

## Register Reference

The following tables provide an easy reference to the Lower memory and Tables 01h and 02h. For a description of the functionality of each bit, please refer to the corresponding register in the data sheet. Tables 04h through 08h are LUTs that do not require a separate reference and, hence, are not included here. Please refer to the data sheet for detailed information about these tables.

Note

: RSVD is used as an acronym for reserved.

## Lower Memory

| REGISTER NAME | REGISTER ADDR (h) | bit7 | bit6 | bit5 | bit4 | bit3 | bit2 | bit1 | bit0 |
| - | - | - | - | - | - | - | - | - | - |
| TEMP ALARM HI | 00h, 04h | S | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| TEMP WARN HI | 01h, 05h | 2 -1 | 2 -2 | 2 -3 | 2 -4 | 2 -5 | 2 -6 | 2 -7 | 2 -8 |
| TEMP ALARM LO | 02h, 06h | S | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| TEMP WARN LO | 03h, 07h | 2 -1 | 2 -2 | 2 -3 | 2 -4 | 2 -5 | 2 -6 | 2 -7 | 2 -8 |
| V CC ALARM HI V CC WARN HI MON1-4 | 08, 0C, 10, 14, 18, 1C, 20, 24, 28, 2Ch | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
| ALARM HI MON1-4 WARN HI | 09, 0D, 11, 15, 19, 1D, 21, 25, 29, 2Dh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| V CC ALARM LO V CC WARN LO | 0A, 0E, 12, 16, 1A, 1E, 22, 26, 2A, 2Eh | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
| MON1-4 ALARM LO MON1-4 WARN LO | 0B, 0F, 13, 17, 1B, 1F, 23, 27, 2B, 2Fh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| PW2 EE | 30h-5Fh | EE | EE | EE | EE | EE | EE | EE | EE |
|  | 60h | S | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| TEMP VALUE | 61h | 2 -1 | 2 -2 | 2 -3 | 2 -4 | 2 -5 | 2 -6 | 2 -7 | 2 -8 |
| V CC VALUE | 62, 64, 66, 68, 6Ah | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
| MON1-4 VALUE | 63, 65, 67, 69, 6Bh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| RESERVED | 6C, 6Dh | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| STATUS | 6Eh | TXDS | TXDC | IN1S | RSELS | RSELC | TXF | RXL | RDYB |
| UPDATE | 6Fh | TEMP RDY | V CC RDY | MON1 RDY | MON2 RDY | MON3 RDY | MON4 RDY | RESERVED | RSSIR |
| ALARM 3 | 70h | TEMP HI | TEMP LO | V CC HI | V CC LO | MON1 HI | MON1 LO | MON2 HI | MON2 LO |
| ALARM 2 | 71h | MON3 HI | MON3 LO | MON4 HI | MON4 LO | RSVD | RSVD | RSVD | TXFINT |
| ALARM 1 | 72h | RSVD | RSVD | RSVD | RSVD | HBAL | RSVD | TXP HI | TXP LO |
| ALARM 0 | 73h | LOS HI | LOS LO | RSVD | RSVD | BIAS MAX | RSVD | RSVD | RSVD |

| WARN 3 | 74h | TEMP HI | TEMP LO | V CC HI | V CC LO | MON1 HI | MON1 LO | MON2 HI | MON2 LO |
| - | - | - | - | - | - | - | - | - | - |
| WARN 2 | 75h | MON3 HI | MON3 LO | MON4 HI | MON4 LO | RSVD | RSVD | RSVD | RSVD |
| RESERVED | 76h-7Ah | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| PASSWORD ENTRY | 7Bh | 2 31 | 2 30 | 2 29 | 2 28 | 2 27 | 2 26 | 2 25 | 2 24 |
|  | 7Ch | 2 23 | 2 22 | 2 21 | 2 20 | 2 19 | 2 18 | 2 17 | 2 16 |
|  | 7Dh | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
|  | 7Eh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| TABLE SELECT | 7Fh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |

## Table 01h

| REGISTER NAME | ADDR (h) | bit7 | bit6 | bit5 | bit4 | bit3 | bit2 | bit1 | bit0 |
| - | - | - | - | - | - | - | - | - | - |
| PW1 EEPROM | 80h-BFh | EE | EE | EE | EE | EE | EE | EE | EE |
| PW2 EEPROM | C0h-F7h | EE | EE | EE | EE | EE | EE | EE | EE |
| ALARM 3 | F8h | TEMP HI | TEMP LO | V CC HI | V CC LO | MON1 HI | MON1 LO | MON2 HI | MON2 LO |
| ALARM 2 | F9h | MON3 HI | MON3 LO | MON4 HI | MON4 LO | RSVD | RSVD | RSVD | RSVD |
| ALARM 1 | FAH | RSVD | RSVD | RSVD | RSVD | HBAL | RSVD | TXP HI | TXP LO |
| ALARM 0 | FBH | LOS HI | LOS LO | RSVD | RSVD | BIAS MAX | RSVD | RSVD | RSVD |
| WARN 3 | FCh | TEMP HI | TEMP LO | V CC HI | V CC LO | MON1 HI | MON1 LO | MON2 HI | MON2 LO |
| WARN 2 | FDh | MON3 HI | MON3 LO | MON4 HI | MON4 LO | RSVD | RSVD | RSVD | RSVD |
| RESERVED | FEh-FFh | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |

## Table 02h

| REGISTER NAME | ADDR (h) | bit7 | bit6 | bit5 | bit4 | bit3 | bit2 | bit1 | bit0 |
| - | - | - | - | - | - | - | - | - | - |
| MODE | 80h | SEEB | RSVD | DAC1 EN | DAC2 EN | AEN | MOD EN | APC EN | BIAS EN |
| TINDEX | 81h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| MODULATION REGISTER | 82h | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 8 |
| MODULATION REGISTER | 83h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| DAC1 VALUE | 84h | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 8 |
| DAC1 VALUE | 85h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| DAC2 VALUE | 86h | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 8 |
| DAC2 VALUE | 87h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| SAMPLE RATE | 88h | SEE | SEE | SEE | SEE | SEE | APC_SR 2 | APC_SR 1 | APC_SR 0 |
| CNFGA | 89h | LOSC | RSVD | INV LOS | ASEL | MASK | INVRSOUT | RSVD | RSVD |
| CNFGB | 8Ah | IN1C | INVOUT1 | RSVD | RSVD | RSVD | ALATCH | QTLATCH | WLATCH |
| CNFGC | 8Bh | RSVD | RSVD | TXDM34 | TXDFG | TXDFLT | TXDIO | RSSI_FC | RSSI_FF |
| CNFGC |  | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |

| DEVICE ADDR | 8Ch | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| - | - | - | - | - | - | - | - | - | - |
| RESERVED | 8Dh | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| RIGHT SHIFT 1 | 8Eh | RSVD | MON1 2 | MON1 1 | MON1 0 | RSVD | MON2 2 | MON2 1 | MON2 0 |
| RIGHT SHIFT 0 | 8Fh | RSVD | MON3 2 | MON3 1 | MON3 0 | RSVD | MON4 2 | MON4 1 | MON4 0 |
| RESERVED | 90h-91h | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| V CC SCALE MON1-2 SCALE | 92, 94, 96, 98, 9A, 9Ch | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
| MON3 F SCALE MON4 SCALE MON3 C SCALE | 93, 95, 97, 99, 9B, 9Dh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| RESERVED | 9Eh-A1h | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| V CC OFFSET MON1-2 OFFSET MON3 F OFFSET | A2, A4, A6, A8, AA, ACh | S | S | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 |
| MON4 OFFSET MON3 C OFFSET | A3, A5, A7, A9, AB, ADh | 2 9 | 2 8 | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 |
| INTERNAL TEMP OFFSET | AEh | S | 2 8 | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 |
|  | AFh | 2 1 | 2 0 | 2 -1 | 2 -2 | 2 -3 | 2 -4 | 2 -5 | 2 -6 |
|  | B0h | 2 31 | 2 30 | 2 29 | 2 28 | 2 27 | 2 26 | 2 25 | 2 24 |
|  | B1h | 2 23 | 2 22 | 2 21 | 2 20 | 2 19 | 2 18 | 2 17 | 2 16 |
| PW1 | B2h | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
|  | B3h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
|  | B4h | 2 31 | 2 30 | 2 29 | 2 28 | 2 27 | 2 26 | 2 25 | 2 24 |
|  | B5h | 2 23 | 2 22 | 2 21 | 2 20 | 2 19 | 2 18 | 2 17 | 2 16 |
| PW2 | B6h | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
|  | B7h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| LOS RANGING | B8h | RSVD | HLOS 2 | HLOS 1 | HLOS 0 | RSVD | LLOS 2 | LLOS 1 | LLOS 0 |
| COMP RANGING | B9h | RSVD | BIAS 2 | BIAS 1 | BIAS 0 | RSVD | APC 2 | APC 1 | APC 0 |
| RESERVED | BAh | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| ISTEP | BBh | 2 8 | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 |
| HTXP | BCh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| LTXP | BDh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| HLOS | BEh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| LLOS | BFh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| PW_ENA | C0h | RWTBL78 | RWTBL1C | RWTBL2 | RWTBL1A | RWTBL1B | WLOWER | WAUXA | WAUXB |
| PW_ENB | C1h | RWTBL46 | RTBL1C | RTBL2 | RTBL1A | RTBL1B | WPW1 | WAUXAU | WAUXBU |
| MODTI | C2h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| DAC1TI | C3h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| DAC2TI | C4h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| RESERVED | C5h | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |

| LUTTC | C6h | MODTC | DAC1TC | DAC2TC | RSVD | RSVD | RSVD | RSVD | RSVD |
| - | - | - | - | - | - | - | - | - | - |
| TBLSELPON | C7h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
|  | C8h | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 8 |
| MAN BIAS | C9h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| MAN CNTL | CAh | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | MAN_CLK |
|  | CBh | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | 2 8 |
| BIAS REGISTER | CCh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| APC DAC | CDh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| DEVICE ID | CEh | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 0 |
| DEVICE VER | CFh | DEVICE VERSION | DEVICE VERSION | DEVICE VERSION | DEVICE VERSION | DEVICE VERSION | DEVICE VERSION | DEVICE VERSION | DEVICE VERSION |
| HBATH | D0h-D7h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| EMPTY | D8h-E7h | EMPTY | EMPTY | EMPTY | EMPTY | EMPTY | EMPTY | EMPTY | EMPTY |
| RXCNTRL1 | E8h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| RXCNTRL2 | E9h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| SETCML | EAh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| SETLOS | EBh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| TXCTRL | ECh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| IMODMAX | EDh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| IBIASMAX | EEh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| SETPWCTRL | EFh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| SETTXDE | F0h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| RESERVED | F1h-F7h | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 3WCTRL | F8h | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | 3WRW | 3WDIS |
| ADDRESS | F9h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| WRITE | FAh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| READ | FBh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| TXSTAT1 | FCh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| TXSTAT2 | FDh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| RESERVED | FEh-FFh | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |

| Related Parts | Related Parts |
| - | - |
| DS1874 | SFP+ Controller with Digital LDD Interface Free Samples |

For Technical Support: http://www.maximintegrated.com/support

For Samples: http://www.maximintegrated.com/samples Other Questions and Comments: http://www.maximintegrated.com/contact

Application Note 4638: http://www.maximintegrated.com/an4638 APPLICATION NOTE 4638, AN4638, AN 4638, APP4638, Appnote4638, Appnote 4638 Copyright © by Maxim Integrated Products Additional Legal Notices: http://www.maximintegrated.com/legal