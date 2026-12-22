<!-- lastmod 2025-09-05 -->
<!-- image -->

Maxim &gt; Design Support &gt; Technical Documents &gt; Application Notes &gt; Optoelectronics &gt; APP 4888

Keywords: DS1876 programmers reference, SFP, LDD

APPLICATION NOTE 4888

## DS1876 Quick Reference Guide for the DS1876 SFP Controller

By: Hrishikesh Shinde Jan 12, 2011

Abstract: The DS1876 SFP controller with dual LDD interface allows various programming options required to configure the alarms, warnings, look-up tables (LUTs), and other functions. This customization necessitates a large register memory map. The application note provides an alternate view of the register map, which is convenient when programming the device.

## Memory Map of the DS1876

The Main Device located at A2h is used for overall device configuration and transmitter 1 control, calibration, alarms, warnings, and monitoring.

- Lower Memory, A2h is addressed from 00h to 7Fh and contains alarm and warning thresholds, flags, masks, several control registers, password entry area (PWE), and the Table Select byte.
- Table 01h, A2h primarily contains user EEPROM (with PW1 level access) as well as alarm and warning enable bytes.
- Table 02h, A2h/B2h is a multifunction space that contains configuration registers, scaling and offset values, passwords, interrupt registers as well as other miscellaneous control bytes. All functions and status can be written and read from either A2h or B2h addresses.
- Table 04h, A2h contains a temperature-indexed look-up table (LUT) for control of the MOD1 voltage. The MOD1 LUT can be programmed in 2°C increments over the -40°C to +102°C range. This table also contains a temperatureindexed LUT for the MOD1 offsets.
- Table 05h, A2h is empty by default. It can be configured to contain the alarm and warning enable bytes from Table 01h, Registers F8h-FFh with the MASK bit enabled (Table 02h, Register 89h). In this case Table 01h will be empty.
- Table 06h, A2h contains a temperature-indexed LUT for control of the APC1 voltage. The APC1 LUT can be programmed in 2°C increments over the -40°C to +102°C range. This also contains a temperature-indexed LUT for the APC1 offsets.

The Main Device located at B2h is used for transmitter 2 control, calibration, alarms, warnings, and monitoring.

- Lower Memory, B2h is addressed from 00h to 7Fh and contains alarm and warning thresholds, flags, masks, several control registers, password entry area (PWE), and the Table Select byte.
- Table 01h, B2h contains alarm and warning enable bytes.
- Table 04h, B2h contains a temperature-indexed LUT for control of the MOD2 voltage. The MOD2 LUT can be programmed in 2°C increments over the -40°C to +102°C range. This table also contains a temperature-indexed LUT for the MOD2 offsets.
- Table 05h, B2h is empty by default. It can be configured to contain the alarm and warning enable bytes from Table 01h, Registers F8h-FFh with the MASK bit enabled (Table 02h, Register 89h). In this case Table 01h will be empty.
- Table 06h, B2h contains a temperature-indexed LUT for control of the APC2 voltage. The APC2 LUT can be programmed in 2°C increments over the -40°C to +102°C range. This also contains a temperature-indexed LUT for the APC2 offsets.
- Auxiliary memory (Device A0h) contains 256 bytes of EE memory accessible from address 00h-FFh. It is selected with the device address of A0h.

Refer to the tables below for a more complete detail of each byte's function, as well as for Read/Write permissions for each Byte.

## Shadowed EEPROM

Many nonvolatile (NV) memory locations (listed in the Register references section below) are actually Shadowed EEPROM and are controlled by the SEEB bit in Table 02h, Register 80h.

The DS1876 incorporates Shadowed EEPROM memory locations for key memory addresses that can be written many times. By default, the Shadowed EEPROM bit, SEEB, is not set and these locations act as ordinary EEPROM. By setting SEEB, these locations function like SRAM cells which allow an infinite number of write cycles without concern for wearing out the EEPROM. This functionality also eliminates the requirement for the EEPROM write time, tWR. Because changes made with SEEB enabled do not affect the EEPROM, these changes are not retained through power cycles. The power-on value is the last value written with SEEB disabled. This function can be used to limit the number of EEPROM writes during calibration or to change the monitor thresholds periodically during normal operation, thus helping to reduce the number of times that EEPROM is written. The memory map description indicates which locations are Shadowed EEPROM.

## DS1876 Memory Map

<!-- image -->

## Register Reference

The following tables provide an easy reference to the Lower Memory and Tables 00h, 01h and 02h. For a description of the functionality for each bit, please refer to the corresponding register in the data sheet. Tables 04h through 08h are LUTs that do not require a separate reference and, thus, not included here. Please refer to the data sheet for detailed information about these tables. Rows with values that are common to the A2h and B2h device address are marked in green. Those rows with values that are different for A2h and B2h device address are marked in red. Rows that are mixed A2h and B2h accessible are marked in yellow.

Note : RSVD is used as an acronym for reserved.

Lower Memory

| Register Name | Register Addr (h) | Bit7 | Bit6 | Bit5 | Bit4 | Bit3 | Bit2 | Bit1 | Bit0 |
| - | - | - | - | - | - | - | - | - | - |
| TEMP ALARM | 00, 04 | S | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| HI TEMP WARN HI | 01, 05 | 2 -1 | 2 -2 | 2 -3 | 2 -4 | 2 -5 | 2 -6 | 2 -7 | 2 -8 |
| TEMP ALARM | 02, 06 | S | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| LO TEMP WARN LO | 03, 07 | 2 -1 | 2 -2 | 2 -3 | 2 -4 | 2 -5 | 2 -6 | 2 -7 | 2 -8 |
| V CC ALARM HI | 08, 0C | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
| V CC WARN HI | 09, 0D | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| BMON ALARM HI PMON ALARM HI BMON WARN HI PMON WARN HI | 10, 14, 18, 1C 11, 15, 19, 1D | 2 15 2 7 | 2 14 2 6 | 2 13 2 5 | 2 12 2 4 | 2 11 2 3 | 2 10 2 2 | 2 9 2 1 | 2 8 2 0 |
| V CC ALARM LO V CC WARN LO | 0A, 0E | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
|  | 0B, 0F | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| BMON ALARM LO PMON ALARM LO BMON WARN LO PMON WARN LO | 12, 16, 1A, 1E | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
| PW2 EE | 20-47 | EE | EE | EE | EE | EE | EE | EE | EE |
| PW2 EE | 48-57 | EE | EE | EE | EE | EE | EE | EE | EE |
| PW2 EE | 58-5F | EE | EE | EE | EE | EE | EE | EE | EE |
| TEMP VALUE | 60 | S | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
|  | 61 | 2 -1 | 2 -2 | 2 -3 | 2 -4 | 2 -5 | 2 -6 | 2 -7 | 2 -8 |
| V CC VALUE | 62 | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
|  | 63 | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| BMON VALUE PMON VALUE | 64, 66 65, 67 | 2 15 2 7 | 2 14 2 6 | 2 13 2 5 | 2 12 2 4 | 2 11 2 3 | 2 10 2 2 | 2 9 2 1 | 2 8 2 0 |
| RESERVED | 68-6D | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| STATUS | 6E | <D> TXDS | <D> TXDC | <C> IN1S | <C> RSELS | <C> RSELC | <D> TXFS | <D> RAM | <C> RDYB |
| UPDATE ALARM 3 | 6F 70 | TEMP RDY TEMP HI | V CC RDY TEMP LO | BMON RDY V CC HI | PMON RDY V CC LO | RSVD BMON HI | RSVD BMON LO | RSVD PMON HI | RSVD PMON LO |
| ALARM 2 | 71 |  |  |  | RSVD |  | TXFOUTS | FETG | TXFINT |
| ALARM 1 RESERVED | 72 | RSVD RSVD | RSVD RSVD | RSVD RSVD | RSVD | RSVD HBAL | RSVD | TXP HI RSVD | TXP LO RSVD |
| WARN 3 | 73 74 | RSVD TEMP HI | RSVD TEMP | RSVD V CC HI | RSVD V CC LO | RSVD BMON HI | RSVD BMON LO | PMON | PMON |

| RESERVED | 75 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| - | - | - | - | - | - | - | - | - | - |
| RESERVED | 76-7A | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| PASSWORD ENTRY | 7B | 2 31 | 2 30 | 2 29 | 2 28 | 2 27 | 2 26 | 2 25 | 2 24 |
| PASSWORD ENTRY | 7C | 2 23 | 2 22 | 2 21 | 2 20 | 2 19 | 2 18 | 2 17 | 2 16 |
| PASSWORD ENTRY | 7D | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
| PASSWORD ENTRY | 7E | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |

<!-- image -->

| Table 01h Register Name | Address | Bit7 | Bit6 | Bit5 | Bit4 | Bit3 | Bit2 | Bit1 | Bit0 |
| - | - | - | - | - | - | - | - | - | - |
| EEPROM | 80-F7 | EE | EE | EE | EE | EE | EE | EE | EE |
| ALARM EN 3 | F8 | <C> TEMP HI | <C> TEMP LO | <C> V CC HI | <C> V CC LO | <D> BMON HI | <D> BMON LO | <D> PMON HI | <D> PMON LO |
| RESERVED | F9 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| ALARM EN 1 | FA | RSVD | RSVD | RSVD | RSVD | HBAL | RSVD | TXP HI | TXP LO |
| RESERVED | FB | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| WARN EN 3 | FC | <C> TEMP HI | <C> TEMP LO | <C> V CC HI | <C> V CC LO | <D> BMON HI | <D> BMON LO | <D> PMON HI | <D> PMON LO |
| RESERVED | FD-FF | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |

## Table 02h

| Register Name | Address | Bit7 | Bit6 | Bit5 | Bit4 | Bit3 | Bit2 | Bit1 | Bit0 |
| - | - | - | - | - | - | - | - | - | - |
| MODE | 80H | SEEB | MOD2 EN | QT2 EN | APC2 EN | AEN | MOD1 EN | QT1 EN | APC1 EN |
| T INDEX | 81h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| RESERVED | 82-85 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| DEVICE ID | 86 | 0 | 1 | 1 | 1 | 0 | 0 | 1 | 1 |
| DEVICE VER | 87 | DEVICE VERSION | DEVICE VERSION | DEVICE VERSION | DEVICE VERSION | DEVICE VERSION | DEVICE VERSION | DEVICE VERSION | DEVICE VERSION |
| CNFGA | 88 | QTHEXT2 | QTHEXT1 | RSVD | ASEL | MASK | INVRSOUT | INVTXFOUT2 | INVTXFOUT1 |
| CNFGB | 89 | IN1C | INVOUT1 | ALATCH2 | QTLATCH2 | WLATCH2 | ALATCH1 | QTLATCH1 | WLATCH1 |
| CNFGC | 8A | TXDFG2 | TXDFLT2 | TXDIO2 | TXDFG1 | TXDFLT1 | TXDIO1 | RSVD | RSVD |
| DEVICE ADDR | 8B | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| RANGING 2 | 8C | RSVD | HBIAS2 2 | HBIAS2 1 | HBIAS2 0 | RSVD | TXP2 2 | TXP2 1 | TXP2 0 |
| RANGING 1 | 8D | RSVD | HBIAS1 2 | HBIAS1 1 | HBIAS1 0 | RSVD | TXP1 2 | TXP1 1 | TXP1 0 |
| RIGHT SHIFT 2 | 8E | RSVD | BMON2 2 | BMON2 1 | BMON2 0 | RSVD | PMON2 2 | PMON2 1 | PMON2 0 |
| RIGHT SHIFT 2 | 8F | RSVD | BMON1 2 | BMON1 1 | BMON1 0 | RSVD | PMON1 2 | PMON1 1 | PMON1 0 |
| RESERVED | 90-91 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| V CC SCALE BMON2 SCALE | 92, 98, 9A, 9C, 9E | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
| PMON2 SCALE BMON1 SCALE | 93, 99, 9B, 9D, | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |

| PMON1 SCALE | 9F |  |  |  |  |  |  |  |  |
| - | - | - | - | - | - | - | - | - | - |
| RESERVED | 94-97 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| INTERNAL | A0 | S | 2 8 | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 |
| TEMP OFFSET | A1 | 2 1 | 2 0 | 2 -1 | 2 -2 | 2 -3 | 2 -4 | 2 -5 | 2 -6 |
| V CC OFFSET BMON2 OFFSET | A2, A8, AA, AC, AE | S | S | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 |
| PMON2 OFFSET BMON1 OFFSET PMON1 OFFSET | A3, A9, AB, AD, AF | 2 9 | 2 8 | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 |
| RESERVED | A4-A7 B0 | RSVD 2 31 | RSVD 2 30 | RSVD 2 29 | RSVD 2 28 | RSVD 2 27 | RSVD 2 26 | RSVD 2 25 | RSVD 2 24 |
|  | B1 | 2 23 | 2 22 | 2 21 | 2 20 | 2 19 | 2 18 | 2 17 | 2 16 |
| PW1 | B2 | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
|  | B3 | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
|  | B4 B5 | 2 31 | 2 30 | 2 29 | 2 28 | 2 27 | 2 26 | 2 25 | 2 24 |
| PW2 | B6 | 2 23 2 15 | 2 22 2 14 | 2 21 2 13 | 2 20 2 12 | 2 19 2 11 | 2 18 2 10 | 2 17 2 9 | 2 16 2 8 |
|  | B7 | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| RESERVED HBIAS2 | B8 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| DAC HTXP2 DAC | B9 BA | 2 7 2 7 | 2 6 6 | 2 5 5 | 2 4 4 | 2 3 2 3 | 2 2 | 2 1 2 1 | 2 0 2 0 |
| LTXP2 DAC | BB | 2 7 | 2 2 6 | 2 2 5 | 2 2 4 | 2 3 | 2 2 2 2 | 2 1 | 2 0 |
| RESERVED | BC | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| HBIAS1 DAC | BD | 2 7 |  | 2 5 |  | 3 | 2 2 |  | 2 0 |
|  |  |  | 2 6 | 5 | 2 4 | 2 |  | 2 1 | 2 0 |
| HTXP1 DAC | BE | 2 7 | 2 6 | 2 | 2 4 | 2 3 | 2 2 | 2 1 |  |
| LTXP1 DAC | BF C0 | 2 7 RSVD | 2 6 | 2 5 RWTBL2 | 2 4 RWTBL1A | 2 3 RWTBL1B | 2 2 WLOWER | 2 1 WAUXA | 2 0 WAUXB |
| PW_ENA | C1 |  | RTBL1C | RWTBL1C |  | RSVD | RSVD |  | WAUXBU |
| PW_ENB |  | RWTBL46 |  | RTBL2 | RTBL1A | RTBL1B | WPW1 | WAUXAU |  |
| RESERVED | C2-C5 | RSVD | RSVD | RSVD | RSVD |  |  | RSVD | RSVD |
| POLARITY | C6 | RSVD | RSVD | RSVD | RSVD | MOD2P | APC2P | MOD1P | APC1P |
| TBLSELPON | C7 | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| MOD2 DAC | C8 | 0 | 0 | 0 | 0 | 0 | 0 | 2 9 | 2 8 |
| APC2 DAC | C9 CA | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 8 |
|  |  | 0 | 0 | 0 | 0 | 0 | 0 | 2 9 | 2 |
|  | CB | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| MOD1 DAC | CC | 0 | 0 | 0 | 0 | 0 | 0 | 2 9 | 2 8 |
|  | CD | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
|  | CE |  |  |  |  |  | 0 | 2 9 | 2 8 |
| APC1 DAC |  | 0 | 0 | 0 | 0 | 0 |  |  |  |

## Related Parts

## [DS1876](http://www.maximintegrated.com/datasheet/index.mvp/id/6569)

## More Information

For Technical Support: http://www.maximintegrated.com/support

For Samples: http://www.maximintegrated.com/samples

Other Questions and Comments: http://www.maximintegrated.com/contact

Application Note 4888: http://www.maximintegrated.com/an4888

APPLICATION NOTE 4888, AN4888, AN 4888, APP4888, Appnote4888, Appnote 4888

Copyright © by Maxim Integrated Products

Additional Legal Notices: http://www.maximintegrated.com/legal

SFP Controller with Dual LDD Interface

Free Samples