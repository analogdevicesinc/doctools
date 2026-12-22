<!-- lastmod 2025-09-05 -->
<!-- image -->

```
Maxim > Design Support > Technical Documents > Application Notes > Digital Potentiometers > APP 4110 Maxim > Design Support > Technical Documents > Application Notes > Optoelectronics > APP 4110
```

Keywords: DS1865,burst-mode, PON, PON controller, passive optical network, APC, automatic power control

APPLICATION NOTE 4110

## DS1865 Quick Reference Guide

By: Hrishikesh Shinde

Sep 27, 2007

Abstract: The DS1865 burst-mode PON controller with integrated monitoring provides programming options required to configure the alarms, warnings, lookup tables, and other functions detailed in Application Note 4052, Quick Reference Guide to the DS1863 Memory Map. This programmability necessitates a large register memory map. This application note provides an alternate outline of the register map, which is convenient when programming the device.

## Introduction

The DS1865 is a burst-mode PON controller with integrated monitoring capabilities. It features seven separate memory tables that are internally organized into eight byte rows. In addition this controller has auxiliary memory, which is EEPROM accessible at the A0h slave address.

## Memory Map of the DS1865

The Lower Memory is addressed from 00h to 7Fh. This memory contains alarm and warning thresholds, flags, masks, several control registers, password entry area (PWE), and the Table Select byte. See Figure 1 .

Table 01h primarily contains EEPROM (with PW1-level access) and some alarm and warning status bytes.

Table 02h is a multifunction space that contains configuration registers, scaling and offset values, passwords, interrupt registers, and other miscellaneous control bytes.

Table 03h is strictly EEPROM that is protected by a PW2-level password.

Table 04h contains a temperature-indexed lookup table (LUT) for controlling the modulation voltage. The modulation LUT can be programmed in 2°C increments over the -40°C to +102°C range. Access to this LUT is protected by a PW2-level password.

Table 05h contains another LUT which allows the APC set point to change as a function of temperature to compensate for Tracking Error (TE). The TE LUT has 36 entries that determine the APC setting in 4°C windows between -40°C to +100°C. Access to this LUT is protected by a PW2-level password.

Table 06h contains a MON4-indexed LUT for controlling the M4DAC voltage. The M4DAC LUT has 32 entries that are configurable to act as one 32-entry LUT or two 16-entry LUTs. When configured as one 32-entry LUT, each entry corresponds to an increment of 1/32 of the full scale. When configured as two 16-entry LUTs, the first 16 entries and the last 16 entries each correspond to 1/16 of full scale. Either of the two 16-entry sections is selected with a separate configuration bit. Access to this LUT is protected by a PW2-level password.

Figure 1. DS1865 memory map.

<!-- image -->

## Register Reference

The following tables provide an easy reference to the Lower Memory, and Tables 01h and 02h. For a description of the functionality for each bit, please refer to the corresponding register in the DS1865 data sheet. Tables 03h, 04h, 05h, and 08h are LUTs that do not require a separate reference, and thus are not included here. (Please refer to the data sheet for detailed information about these tables.)

Note : RSVD is used as an acronym for Reserved.

Lower Memory Table

| TEMP ALARM HI | 00h, 04h | S | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| - | - | - | - | - | - | - | - | - | - |
| TEMP WARN HI | 01h, 05h | 2 -1 | 2 -2 | 2 -3 | 2 -4 | 2 -5 | 2 -6 | 2 -7 | 2 -8 |
| TEMP ALARM LO | 02h, 06h | S | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| TEMP WARN LO | 03h, 07h | 2 -1 | 2 -2 | 2 -3 | 2 -4 | 2 -5 | 2 -6 | 2 -7 | 2 -8 |
| V CC ALARM HI V CC WARN HI | 08, 0C, 10, 14, 18, 1C, 20, 24, 25, 2Ch | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
| MON1-4 ALARM HI MON1-4 WARN HI | 09, 0D, 11, 15, 19, 1D, 21, 25, 29, 2Dh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| V CC ALARM LO V CC WARN LO | 0A, 0E, 12, 16, 1A, 1E, 22, 26, 2A, 2Eh | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
| MON1-4 ALARM LO MON1-4 WARN LO | 0B, 0F, 13, 17, 1B, 1F, 23, 27, 2B, 2Fh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| PW2 EE | 30h-5Fh | EE | EE | EE | EE | EE | EE | EE | EE |
| TEMP | 60h | S | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| VALUE | 61h | 2 -1 | 2 -2 | 2 -3 | 2 -4 | 2 -5 | 2 -6 | 2 -7 | 2 -8 |
| V CC VALUE, MON1-4 | 62, 64, 66, 68, 6Ah | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
| VALUE | 63, 65, 67, 69. 6Bh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| RESERVED | 6C, 6Dh | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| STATUS | 6Eh | FETG STATUS | SOFT FETG | RSVD | TX-F RESET | SOFT TX-D | TX-F STATUS | LOS STATUS | RDYB |
| UPDATE | 6Fh | TEMP RDY | V CC RDY | MON1 RDY | MON2 RDY | MON3 RDY | MON4 RDY | RSVD | RSVD |
| ALARM 3 | 70h | TEMP HI | TEMP LO | V CC HI | V CC LO | MON1 HI | MON1 LO | MON2 HI | MON2 LO |
| ALARM 2 | 71h | MON3 HI | MON3 LO | MON4 HI | MON4 LO | RSVD | RSVD | RSVD | RSVD |
| ALARM 1 | 72h | RSVD | RSVD | RSVD | RSVD | BIAS HI | RSVD | TX-P HI | TX-P LO |
| ALARM 0 | 73h | RSVD | RSVD | RSVD | RSVD | BIAS MAX | RSVD | RSVD | RSVD |
| WARN 3 | 74h | TEMP HI | TEMP LO | V CC HI | V CC LO | MON1 HI | MON1 LO | MON2 HI | MON2 LO |

| WARN 2 | 75h |  |  | MON3 HI | MON3 LO | MON4 HI | MON4 LO | RSVD |  | RSVD | RSVD | RSVD |
| - | - | - | - | - | - | - | - | - | - | - | - | - |
| RESERVED | 76, 77h |  |  | 0 | 0 | 0 | 0 | 0 | 0 |  | 0 | 0 |
| DOUT | 78h |  |  | RSVD | RSVD | RSVD | RSVD | D3 OUT | D2 | OUT | D1 OUT | D0 OUT |
| DIN | 79h |  |  | RSVD | RSVD | INV LOSI | MUX LOSI | D3 IN |  | D2 IN | D1 IN | D0 IN |
| RESERVED | 7Ah |  |  | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 |
| RESERVED | 7Bh |  |  | 2 31 | 2 30 | 2 29 | 2 | 28 | 2 27 | 2 26 | 2 25 | 2 24 |
| PASSWORD ENTRY | 7Ch |  |  | 2 23 | 2 22 | 2 21 | 2 20 | 2 | 19 | 2 18 | 2 17 | 2 16 |
| PASSWORD ENTRY | 7Dh |  |  | 2 15 | 2 14 | 2 13 | 2 12 |  | 2 11 | 2 10 | 2 9 | 2 8 |
| PASSWORD ENTRY | 7Eh |  |  | 2 7 | 2 6 | 2 5 | 2 4 |  | 2 3 | 2 2 | 2 1 | 2 0 |
| TABLE SELECT | 7Fh |  |  | 2 7 | 2 6 | 2 5 | 2 4 |  | 2 3 | 2 2 | 2 1 | 2 0 |
| TABLE 01h |  |  |  |  |  |  |  |  |  |  |  |  |
| PW1 EEPROM | 80h- F7h | EE | EE |  | EE | EE | EE |  | EE |  | EE | EE |
| ALARM 3 | F8h | TEMP HI | TEMP LO |  | V CC HI | V CC LO | MON1 | HI | MON1 LO |  | MON2 HI | MON2 LO |
| ALARM 2 | F9h | MON3 HI | MON3 LO |  | MON4 HI | MON4 LO | RSVD |  | RSVD |  | RSVD | RSVD |
| ALARM 1 | FAh | RSVD | RSVD |  | RSVD | RSVD | BIAS | HI | RSVD |  | TX-P HI | TX-P LO |
| ALARM 0 | FBh | RSVD | RSVD |  | RSVD | RSVD | BIAS MAX |  | RSVD |  | RSVD | RSVD |
| WARN 3 | FCh | TEMP HI | TEMP LO |  | V CC HI | V CC LO | MON1 | HI | MON1 LO |  | MON2 HI | MON2 LO |
| WARN 2 | FDh | MON3 HI | MON3 LO |  | MON4 HI | MON4 LO | RSVD |  | RSVD |  | RSVD | RSVD |
| RESERVED | FE-FFh | 0 | 0 |  | 0 | 0 | 0 |  | 0 |  | 0 | 0 |
| TABLE 02h |  |  |  |  |  |  |  |  |  |  |  |  |
| MODE | 80h |  | SEEB | RSVD | RSVD | M4DAC- EN |  | AEN |  | MOD- EN | APC- EN | BIAS-EN |
| T INDEX | 81h |  | 2 7 | 2 6 |  | 2 5 | 2 4 | 2 3 | 2 2 |  | 2 1 | 2 0 |
| MOD DAC | 82h |  | 2 7 | 6 | 2 | 2 5 | 2 4 | 2 3 | 2 2 |  | 2 1 | 2 0 |
| APC DAC | 83h |  | 2 7 | 6 | 2 | 2 5 | 2 4 | 2 3 | 2 2 |  | 2 1 | 2 0 |
| V INDEX | 84h |  | 2 7 | 6 | 2 | 2 5 | 2 4 | 2 3 | 2 2 |  | 2 1 | 2 0 |
| M4DAC | 85h |  | 2 7 | 6 | 2 | 2 5 | 2 4 | 2 3 | 2 2 |  | 2 1 | 2 0 |
| DEVICE ID | 86h |  | 0 | 1 | 1 |  | 0 | 0 | 1 |  | 0 | 1 |
| DEVICE VER | 87h |  |  |  |  | DEVICE VERSION | DEVICE VERSION | DEVICE VERSION | DEVICE VERSION | DEVICE VERSION | DEVICE VERSION | DEVICE VERSION |
| UPDATE RATE | 88h |  | 0 | 0 | 0 | 0 |  | SR 3 | SR | 2 | SR 1 | SR 0 |

<!-- image -->

| CONFIG | 89h | FETG DIR | TX-F EN | RSVD | ASEL | RSVD | RSVD | RSVD | RSVD |
| - | - | - | - | - | - | - | - | - | - |
| START-UP STEP | 8Ah | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 | 2 7 | 2 6 | 2 5 |
| MOD RANGING | 8Bh | RSVD | RSVD | RSVD | RSVD | RSVD | MOD 2 | MOD 1 | MOD 0 |
| DEVICE ADDRESS | 8Ch | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| COMP RANGING | 8Dh | RSVD | BIAS 2 | BIAS 1 | BIAS 0 | RSVD | APC 2 | APC 1 | APC 0 |
| RIGHT SHIFT 1 | 8Eh | RSVD | MON1 2 | MON1 1 | MON1 0 | RSVD | MON2 2 | MON2 1 | MON2 0 |
| RIGHT SHIFT 0 | 8Fh | RSVD | MON3 2 | MON3 1 | MON3 0 | RSVD | MON4 2 | MON4 1 | MON4 0 |
| RESERVED | 90-91h | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| V CC SCALE MON1-4 SCALE | 92, 94, 96, 98, 9Ah | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
| V CC SCALE MON1-4 SCALE | 93, 95, 97, 99, 9Bh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| RESERVED | 9C-A1h | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| V CC OFFSET MON1-4 OFFSET | A2, A4, A6, A8, AAh | S | S | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 |
| V CC OFFSET MON1-4 OFFSET | A3, A5, A7, A9, ABh | 2 9 | 2 8 | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 |
| RESERVED | AC-ADh | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TEMP OFFSET | AEh | S | 2 8 | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 |
| TEMP OFFSET | AFh | 2 1 | 2 0 | 2 -1 | 2 -2 | 2 -3 | 2 -4 | 2 -5 | 2 -6 |
| PW1 | B0h | 2 31 | 2 30 | 2 29 | 2 28 | 2 27 | 2 26 | 2 25 | 2 24 |
| PW1 | B1h | 2 23 | 2 22 | 2 21 | 2 20 | 2 19 | 2 18 | 2 17 | 2 16 |
| PW1 | B2h | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
| PW1 | B3h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| PW2 | B4h | 2 31 | 2 30 | 2 29 | 2 28 | 2 27 | 2 26 | 2 25 | 2 24 |
|  | B5h | 2 23 | 2 22 | 2 21 | 2 20 | 2 19 | 2 18 | 2 17 | 2 16 |
|  | B6h | 2 15 | 2 14 | 2 13 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 |
|  | B7h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| FETG ENABLE 1 | B8h | TEMP EN | V CC EN | MON1 EN | MON2 EN | MON3 EN | MON4 EN | RSVD | RSVD |
| FETG ENABLE 0 | B9h | HTXP EN | LTXP EN | BIAS HI EN | BIAS MAX EN | RSVD | RSVD | RSVD | RSVD |
| TX-F ENABLE 1 | BAh | TEMP EN | V CC EN | MON1 EN | MON2 EN | MON3 EN | MON4 EN | RSVD | RSVD |
| TX-F |  | HTXP | LTXP | BIAS HI | BIAS |  |  |  |  |

| ENABLE 0 | BBh | EN | EN | EN | MAX EN | RSVD | RSVD | RSVD | FETG EN |
| - | - | - | - | - | - | - | - | - | - |
| HTXP | BCh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| LTXP | BDh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| HBIAS | BEh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| MAX IBIAS | BFh | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 | 2 7 | 2 6 | 2 5 |
| DPU | C0h | RSVD | RSVD | INV LOSI | MUX LOSI | D3 CNTL | D2 CNTL | D1 CNTL | D0 CNTL |
| RESERVED | C1-C3h | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DAC1 | C4h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| RESERVED | C5-C6h | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| M4 LUT | C7h | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | DBL_SB | UP_LOWB |
| MAN IBIAS | F8h | RSVD | RSVD | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 | 2 7 |
|  | F9h | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| MAN_CNTL | FAh | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | MAN_CLK |
|  | FBh | 0 | 0 | 2 12 | 2 11 | 2 10 | 2 9 | 2 8 | 2 7 |
| BIAS DAC | FCh | 2 7 | 2 6 | 2 5 | 2 4 | 2 3 | 2 2 | 2 1 | 2 0 |
| RESERVED | FD-FEh | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Related Parts

DS1865

PON Triplexer Control and Monitoring Circuit

Free Samples

## More Information

For Technical Support: http://www.maximintegrated.com/support

For Samples: http://www.maximintegrated.com/samples

Other Questions and Comments: http://www.maximintegrated.com/contact

Application Note 4110: http://www.maximintegrated.com/an4110

APPLICATION NOTE 4110, AN4110, AN 4110, APP4110, Appnote4110, Appnote 4110

Copyright © by Maxim Integrated Products

Additional Legal Notices: http://www.maximintegrated.com/legal