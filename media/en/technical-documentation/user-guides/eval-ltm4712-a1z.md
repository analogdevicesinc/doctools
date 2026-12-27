<!-- lastmod 2025-03-25 -->
<!-- image -->

## General Description

The  EVAL-LTM4712-A1Z  evaluation  board  is  a  power supply generating 12V, 24A (max) from a 5V to 36V input. The EVAL-LTM4712-A1Z is a dual-phase solution featuring the LTM4712 , a high-efficiency,  buck-boost µModule ®  (micromodule) regulator. The EVAL-LTM4712A1Z is capable of 24A in buck and buck-boost modes and 12A in boost mode. Derating is necessary for certain V IN , VOUT, frequency, and thermal conditions. See the Performance Summary section and the LTM4712 data sheet for more information.

The EVAL-LTM4712-A1Z evaluation board has an optional  constant-current  feature  to  deliver  a  precise, regulated current while the load may vary.

The  EVAL-LTM4712-A1Z  evaluation  board  is  optimized using  a  default  frequency  of  400kHz.  The  peak  current mode control architecture allows easy current sharing. The LTM4712 operates in continuous current mode by default but  can  be  placed  in  pulse-skipping  mode  to  optimize efficiency at light loads.

## EVAL-LTM4712-A1Z

## LTM4712 36V, High Efficiency Dual Phase Buck-Boost µModule Regulator 2 × LTM4712, 24A

by  standard  surface  mount  equipment.  The  µModule package  features  an  inductor  on  top  of  the  molded substrate for improved heatsinking capability.

The LTM4712 data sheet gives a complete description of the device, including operation and application information. The data sheet must be read in conjunction with this user guide prior to working on or modifying the EVAL-LTM4712-A1Z evaluation board.

## Features and Benefits

- Parallel for high-power applications
- Good current sharing
- Current monitoring pin for all channels
- Optional constant current mode

## EVAL-LTM4712-A1Z Board Files

| FILE | DESCRIPTION |
| - | - |
| EVAL-LTM4712-A1Z | Evaluation board design files. |

The LTM4712 is offered in a 16mm × 16mm × 8.34mm ball grid array (BGA) package suitable for automated assembly Ordering Information appears at end of this user guide.

## EVAL-LTM4712-A1Z Evaluation Board Photo

Figure 1. EVAL-LTM4712-A1Z Evaluation Board (Part Marking Is either Ink Mark or Laser Mark)

<!-- image -->

## Performance Summary

Specifications are at T A  = 25°C

| PARAMETER | SYMBOL | CONDITIONS | MIN | TYP | MAX | VALUE |
| - | - | - | - | - | - | - |
| Input voltage range | V IN |  | 5 |  | 36 | V |
| Output voltage | V OUT | R FB = 4.54kΩ (R12) |  | 12 |  | V |
| Maximum C OUT voltage |  | Default C OUT |  | 16 |  | V |
| Switching frequency | f SW | R FREQ = 140kΩ (R3, R19, R33, R47) |  | 400 |  | kHz |
| Maximum output current | I OUT | V IN = 10V to 36V, f SW = 400kHz |  |  | 24 | A |
| Maximum output current | I OUT | V IN = 5V to 10V, f SW = 400kHz |  |  | 12 | A |
| Efficiency | η | V IN = 12V, I OUT = 24A, f SW = 400kHz |  | 96.3 |  | % |
| Peak efficiency | η | V IN = 24V, I OUT = 15A, f SW = 400kHz |  | 97.1 |  | % |

## Quick Start

## Required Equipment

- One power supply
- One electronic load
- Two digital multimeters (DMMs)

## Quick Start Procedure

The EVAL-LTM4712-A1Z evaluation board is an easy way to evaluate the performance of the LTM4712 in a multiphase application. See Figure 2 for proper measurement equipment setup and use the following procedure.

1. Place jumpers in the following positions for a typical 12V OUT  operation.
2. With power off, connect the input power supply to VIN (TP1) and to GND (TP2).
3. Connect the output load to VOUT (TP19) and to GND (TP20).
4. Connect a DMM between test points VIN (TP3) and GND (TP4) to measure input voltage. Connect another DMM between test points VOUT (TP17) and GND (TP18) to measure DC output voltage.
5. Turn on the power at the input. Set the voltage of the DC power supply between 5V to 36V. Ensure that the input voltage does not exceed 36V. Check that the output voltage measures 12V ±0.5% (or 11.94V to 12.06V).
6. Once the proper output voltage is established, adjust the load within the operating range and measure the output voltage regulation, ripple voltage, efficiency, and other parameters.

| JP1 | RUN | ON |
| - | - | - |
| JP2 | MODE | Forced continuous mode (FCM) |

Figure 2. EVAL-LTM4712-A1Z Evaluation Board Test Setup

<!-- image -->

To measure the input/output voltage ripples properly, do not use the long ground lead on the oscilloscope probe. See Figure 3 for a proper probing technique of input/output voltage ripples. Short, stiff leads need to be soldered to the (+) and ( -) terminals of an input or output capacitor. The probe's ground ring needs to touch the () lead, and the probe tip needs to touch the (+) lead.

3

0

Figure 3. Scope Probe Placement for Measuring Input or Output Ripple Voltage

<!-- image -->

## EVAL-LTM4712-A1Z Evaluation Board Features Procedure

## Current Monitoring

The EVAL-LTM4712-A1Z evaluation board features output current monitoring (I MON ) for each channel. By measuring the voltage  between  ISP  and  ISN  with  a  sense  resistor,  a  voltage  directly  proportional  to  the  measured  current  can  be observed and used to accurately determine the amount of current supplied by each LTM4712 module (see Figure 4 ).

To accurately monitor the output current in each paralleled µModule, 2mΩ sense resistors are added to each channel output, connecting each channel to a shared V OUT . The respective current values are given by the following equation: 𝐼𝑂𝑈𝑇 = [(𝑉 𝐼𝑀𝑂𝑁 -0.2𝑉)/20]/2𝑚Ω .

Figure 4. RSENSE Voltage Threshold vs. VIMON

<!-- image -->

## Constant Current Mode (Optional)

The LTM4712 can produce a constant-current output after simple component selection. Each LTM4712 module maintains constant-output current according to (I SET ) voltage limit and R SENSE  value (𝐼𝑂𝑈𝑇 = 𝑉 𝑆𝐸𝑁𝑆𝐸\_𝑀𝐴𝑋/𝑅𝑆𝐸𝑁𝑆𝐸) . The V SENSE  is determined by I SET  voltage as shown in Figure 4 . All µModule ICs in parallel must have the same value of R ISET  and RSENSE. Refer to the LTM4712 data sheet for more detailed information.

## Note

The V OUT  needs to be set higher than 𝑛  × (𝐼𝑂𝑈𝑇 × 𝑅 𝐿𝑂𝐴𝐷 ) to maintain constant-current regulation, where n is the number of modules in parallel.

For example, using two LTM4712 modules, V OUT is set to 12V (4.54kΩ on R FB ), and the R SENSE  voltage limit on each part is set to 10mV (26.3kΩ on each I SET).

When a resistive load of 3Ω is placed on the shared output, I OUT follows ( 12𝑉𝑂𝑈𝑇 3Ω = 4𝐴 𝑡𝑜𝑡𝑎𝑙 𝑜𝑟 2𝐴 𝑝𝑒𝑟 𝑐ℎ𝑎𝑛𝑛𝑒𝑙) . As the value of R LOAD  decreases, I OUT  will increase according to this equation. When the I OUT  total reaches 10A, each module supplies 5A, and each R SENSE  voltage threshold is reached (10𝑚𝑉 = 5𝐴  × 2𝑚Ω). If R LOAD  decreases further, instead of allowing I OUT  to increase, COMP voltage is pulled lower, and V OUT  changes to support a constant-current value of 5A per channel (10A total). Therefore, if R LOAD decreases to 0.5Ω, V OUT decreases to 5V OUT  to maintain 10A or 5A load per channel (5𝑉/0.5Ω/2 𝑐ℎ𝑎𝑛𝑛𝑒𝑙𝑠 = 5𝐴 𝑝𝑒𝑟 𝑐ℎ𝑎𝑛𝑛𝑒𝑙) .

## Typical Performance Characteristics

Figure 5. Efficiency vs. Load Current (12V OUT , T A  = 25°C)

<!-- image -->

Figure 7. Output Voltage Ripple (Boost Mode)

<!-- image -->

006

Figure 6. Power Loss vs. Load Current (12V OUT , T A  = 25°C)

<!-- image -->

f

Figure 8. Output Voltage Ripple (Buck-Boost Mode)

<!-- image -->

<!-- image -->

V IN = 24V , V OUT  = 12V , I OUT  = 24A

f

SW

= 40kHz

V OUT  PEAK-TO-PEAK = 1 1mV, MEASURED ON C26

Figure 9. Output Voltage Ripple (Buck Mode)

Figure 11. Load Transient Response (Buck-Boost Mode)

<!-- image -->

f

Figure 10. Load Transient Response (Boost Mode)

<!-- image -->

f

Figure 12. Load Transient Response (Buck Mode)

<!-- image -->

C

Figure 13. Buck-Boost Mode Measured Thermal Capture with 0LFM Airflow, T A  = 25°C

<!-- image -->

<!-- image -->

'C

Figure 14. Boost Mode Measured Thermal Capture with 0LFM Airflow, T A  = 25°C

<!-- image -->

Figure 15. Buck Mode Measured Thermal Capture with 0LFM Airflow, T A  = 25°C

## EVAL-LTM4712-A1Z Evaluation Board Bill of Materials

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components |
| 1 | 4 | C1, C27, C50, C73 | CAP. ALUM POLY 150μF 50V 20% 10mm × 10.2mm AEC-Q200 670mA 2000h | PANASONIC, EEEFK1H151P |
| 2 | 4 | C95, C97, C101, C104 | CAP. CER 1μF 16V 10% X7R 0603 | TAIYO YUDEN, EMK107B7105KA-T |
| 3 | 4 | C12, C36, C59, C82 | CAP. CER 2.2μF 10V 10% X7R 0603 | MURATA, GRM188R71A225KE15D |
| 4 | 4 | C13, C37, C60, C83 | CAP. CER 1μF 50V 10% X7R 0603 | TAIYO YUDEN, MSASU168AB7105KTNA01 |
| 5 | 10 | C9, C15, C26, C35, C38, C49, C58, C61, C81, C84 | CAP. CER 0.1μF 10% 50V X7R 0805 | AVX CORPORATION, 08055C104KAT2A |
| 6 | 24 | C16-C21, C39-C44, C62-C67, C85-C90 | CAP. CER 22μF 16V 10% X7R 1210 | MURATA, GRM32ER71C226KEA8L |
| 7 | 9 | C24, C25, C47, C48, C70-C72, C93, C94 | CAP. TANT POLY 100μF 20% 16V 7343- 20, 0.05Ω ESR | PANASONIC, 16TQC100MYF |
| 8 | 16 | C4, C5, C7, C8, C30, C31, C33, C34, C53, C54, C56, C57, C76, C77, C79, C80 | CAP. CER 10μF 50V 10% X7R 1210 | MURATA, GRM32ER71H106KA12L |
| 9 | 4 | C6, C32, C55, C78 | CAP. CER 0.1μF 16V 10% X7R 0603 | AVX, 0603YC104KAT2A |
| 10 | 4 | R1, R16, R30, R44 | RES. SMD 100kΩ 1% 1/10W 0603 AEC-Q200 | VISHAY, CRCW0603100KFKEA |
| 11 | 22 | R2, R4, R10, R17, R18, R20, R23, R26, R31, R32, R34, R37, R40, R45, R46, R48, R51, R54, R58-R61 | RES. SMD 0Ω JUMPER 1/10W 0603 AEC-Q200 PRECISION POWER | VISHAY, CRCW06030000Z0EA |
| 12 | 4 | R11, R24, R38, R52 | RES. SMD 0Ω JUMPER 1/8W 0805 AEC-Q200 | VISHAY, CRCW08050000Z0EA |
| 13 | 1 | R12 | RES. SMD 2.26kΩ 1% 1/10W 0603 AEC-Q200 | VISHAY, CRCW06032K26FKEA |
| 14 | 8 | R13, R15, R27, R29, R41, R43, R55, R57 | RES. SMD 100Ω 1% 1/10W 0603 AEC-Q200 | PANASONIC, ERJ-3EKF1000V |
| 15 | 4 | R14, R28, R42, R56 | RES. SMD 0.002Ω 1% 1W 1508 LONG-SIDE TERMINAL | SUSUMU CO, LTD, RL3720WT-R002-F |
| 16 | 4 | R3, R19, R33, R47 | RES. SMD 158kΩ 1% 1/10W 0603 AEC-Q200 | VISHAY, CRCW0603158KFKEA |
| 17 | 1 | R8 | RES. SMD 1MΩ 1% 1/10W 0603 AEC-Q200 | VISHAY, CRCW06031M00FKEA |
| 18 | 1 | R9 | RES. SMD 365kΩ 1% 1/10W 0603 AEC-Q200 | VISHAY, CRCW0603365KFKEA |
| 19 | 4 | U1-U4 | IC, 36V IN 12A BUCK- BOOST μModule REGULATOR, BGA-144 | ANALOG DEVICES, LTM4712 |
| Additional Evaluation Board Circuit Components | Additional Evaluation Board Circuit Components | Additional Evaluation Board Circuit Components | Additional Evaluation Board Circuit Components | Additional Evaluation Board Circuit Components |
| 1 | 6 | C10, C11, C14, C99, C102, C105 | CAP., OPTION, 0603 |  |
| 2 | 16 | C3, C22, C23, C29, C45, C46, C52, C68, C69, C75, C91, C92, C96, C98, C100, C103 | CAP., OPTION, 1210 |  |

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| 3 | 12 | R5, R6, R7, R21, R22, R25, R35, R36, R39, R49, R50, R53 | RES., OPTION, 0603 |  |
| Hardware For Evaluation Board Only | Hardware For Evaluation Board Only | Hardware For Evaluation Board Only | Hardware For Evaluation Board Only | Hardware For Evaluation Board Only |
| 1 | 17 | TP3-TP8, TP10, TP11, TP17, TP18, TP21, TP22, TP29, TP30, TP37, TP38, TP41 | CONN-PCB SOLDER TERMINAL TEST POINT TURRET 0.094" MTG. HOLE PCB 0.062" THK | MILL-MAX, 2501-2-00-80-00-00-07-0 |
| 2 | 4 | TP1, TP2, TP19, TP20 | CONN-PCB BANANA JACK | KEYSTONE ELECTRONICS, 575-4 |
| 3 | 2 | P1, P2 | CONN-PCB 3-POS MALE HDR UNSHROUDED SINGLE ROWST, 2mm PITCH, 2.70mm SOLDER TAIL | WURTH ELEKTRONIK, 62000311121 |
| 4 | 4 | MOUNTING HOLE | STANDOFF, SELF-RETAINING SPACER, 12.7mm LENGTH | WURTH ELEKTRONIK, 702935000 |
| 5 | 2 | XJP1, XJP2 | SHUNT FEMALE 2-POS 2mm | WURTH ELEKTRONIK, 60800213421 |

## EVAL-LTM4712-A1Z Evaluation Board Schematics

<!-- image -->

## EVAL-LTM4712-A1Z Evaluation Board Schematics (continued)

<!-- image -->

## EVAL-LTM4712-A1Z Evaluation Board Schematics (continued)

<!-- image -->

## EVAL-LTM4712-A1Z Evaluation Board Schematics (continued)

<!-- image -->

## Ordering Information

| PART | TYPE |
| - | - |
| EVAL-LTM4712-A1Z | 36V, 24A max, high-efficiency dual phase buck- boost μModule regulator featuring two LTM4712 power modules. |

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 3/25 | Initial release. | - |

## Notes

ALL  INFORMATION  CONTAINED  HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY  RESULT  FROM  ITS  USE.  SPECIFICATIONS  ARE  SUBJECT  TO  CHANGE  WITHOUT  NOTICE.  NO  LICENSE,  EITHER  EXPRESSED  OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS, IN WHICH ADI PRODUCTS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.