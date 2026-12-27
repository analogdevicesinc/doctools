<!-- lastmod 2021-04-07 -->
<!-- image -->

## DESCRIPTION

Demonstration circuit 2262 is a PoE Powered Device (PD) with  a  synchronous  forward  isolated  power  supply  featuring the L T ® 4276 and an ideal diode bridge controller (L T4321).

The  LT4276  provides  IEEE802.3af  (PoE,  Type  1), IEEE802.3at (PoE + , Type 2), and L TPoE ++  PD interfacing and power supply control. When the PD is connected to a PSE, the LT4276 turns on an external, low-resistance, high-power N-channel Hot Swap™ FET . The LT4276 controls a high-power , small-sized power supply that utilizes a highly efficient, synchronously rectified, active clamp

## PERFORMANCE SUMMARY

<!-- image -->

## LT4276, LT4321 PoE with Synchronous Forward and Ideal Diode Bridge

forward topology. The LT4321 provides further efficiency improvement by minimizing bridge losses.

The DC2262A-B supplies a 12V output at up to 7A. It also demonstrates the use of an optional auxiliary power supply input of 48V. When present, the auxiliary supply takes priority over the PoE power path.

Design  files  for  this  circuit  board  are  available  at http://www.linear .com/demo/DC2262A-B

L , L T , L TC, L TM, Linear Technology and the Linear logo are registered trademarks of Analog Devices, Inc. All other trademarks are the property of their respective owners.

## Specifications are at T A  = 25°C

| PARAMETER | CONDITIONS | MIN TYP | MAX | UNITS |
| - | - | - | - | - |
| Port Voltage (V PORT ) | At Ethernet Port | 37 | 57 | V |
| Auxiliary Voltage | From AUX + to AUX - Terminals | 37 | 57 | V |
| Output Voltage |  | 12 |  | V |
| Output Current |  |  | 7 | A |
| Output Voltage Ripple | V PORT = 57V, I OUT = 13A | 54 |  | mVpp |
| Output Regulation |  | ±0.05 |  | % |
| Efficiency | V PORT = 41V, Ethernet Port to Output | 93 |  | % |
| Switching Frequency |  | 250 |  | kHz |

## BOARD PHOTO

Top Side

<!-- image -->

Bottom Side

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Top Side Bottom Side DC2262AB F02

<!-- image -->

Figure 1. Thermal Pictures - V PORT =57V, 12V/7A

<!-- image -->

Figure 2. Efficiency (Ethernet Port to Output)

Figure 3. Output Voltage Regulation

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

Figure 4. Stresses (V PORT  = 57V, 12V/7A)

<!-- image -->

Figure 5. Output Voltage Ripple (V PORT  = 57V, 12V/7A)

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

Figure 6. Load T ransient Response (V PORT  = 57V, 3.5A to 7A to 3.5A)

<!-- image -->

Figure 7. Gain and Phase Margin (V PORT  = 57V, 12V/7A)

<!-- image -->

## QUICK START PROCEDURE

Demonstration circuit 2262A-B is easy to set up to evaluate the performance of the LT4276 in a PoE application. Refer to Figure 8 for proper equipment setup and follow the procedure below:

NOTE: When measuring the input or output voltage ripple, care must be taken to avoid a long ground lead on the oscilloscope probe. Measure the output voltage ripple by touching the probe tip and probe ground directly across the +VOUT and -VOUT terminals. See Figure 9 for proper scope probe technique.

1.  Place  test  equipment  (voltmeters,  ammeters,  power supplies, and electronic load) as shown in Figure 8.
2. Input supplies:
- a.   Connect a L TPoE +  capable PSE with a CAT-5 cable to the RJ45 connector, J1 such as the DC1814A-D.
- b. Or,  connect  a  37V  to  57V  capable  power  supply  ('Power Supply' in Figure 8) across VPORTP and VPORTN.
- c.  If evaluating the auxiliary power supply ('Auxiliary Supply' in Figure 8), connect a 37V to 57V capable power supply across AUX +  to AUX -.
3. Check for the proper output voltage of 12V.
4. Once the proper output voltage is confirmed, adjust the load within the operating range and observe the output  voltage  regulation,  ripple  voltage,  efficiency, and other parameters.

Figure 8. Proper Measurement Equipment Setup

<!-- image -->

Figure 9. Measuring Input or Output Ripple

<!-- image -->

DC2262AB F08

## PARTS LIST

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| DC2262A Required Circuit Components | DC2262A Required Circuit Components | DC2262A Required Circuit Components | DC2262A Required Circuit Components | DC2262A Required Circuit Components |
| 1 | 2 | CG1, CG2 | CAP , CER, X7R 1000pF 2kV 10% 1808 | MURATA GR442QR73D102KW01L |
| 2 | 4 | CT1, CT2, CT3, CT4 | CAP , CER, X7R 0.01µF 100V 20% 0805 | MURATA GRM21BR72A103MA01L |
| 3 | 1 | C9 | CAP , ELEC, 22µF 100V 20% 8 X 10.2 | SUNCON 100CE22KX |
| 4 | 2 | C10, C11 | CAP , CER, X7R 2.2µF 100V 10% 1210 | MURATA GRM32ER72A225KA35 |
| 5 | 0 | C20 | CAP , CER, OPT 1206 | OPT |
| 6 | 1 | C17 | CAP, CER, X7R 10µF 16V 10% 0805 | MURATA GRM31CR71A106KA01 |
| 7 | 4 | C5, C18, C29, C31 | CAP, CER, X7R 0.1µF 50V 20% 0603 | MURATA GRM188R71H104MA93 |
| 8 | 4 | C19, C24, C38, C40 | CAP, CER, X7R 2.2nF 2kV 10% 1812 | MURATA GR443QR73D222KW01L |
| 9 | 1 | C21 | CAP, CER, X7R 10nF 100V 10% 0603 | MURATA GRM188R72A103KA01D |
| 10 | 1 | C22 | CAP, CER, X7R 1nF 100V 10% 0603 | MURATA GRM188R72A102KA01 |
| 11 | 2 | C23, C39 | CAP, CER, X7R 0.047µF 100V 10% 0603 | KEMET C0603C473K1RACTU |
| 12 | 0 | C26 | CAP, CER, OPT 0402 | OPT |
| 13 | 1 | C33 | CAP, CER, COG 100pF 50V 10% 0603 | TDK C1608C0G1H101K080AA |
| 14 | 1 | C37 | CAP, CER, X7R 100pF 50V 10% 0603 | AVX 06035C101KAT2A |
| 15 | 3 | D2, D24, D25 | DIODE, TVS, PTVS58VS1UR 58V SOD123 | NXP PTVS58VS1UR |
| 16 | 1 | D3 | DIODE, ZENER, MMSZ5252BS 24V SOD323 | DIODES INC MMSZ5252BS |
| 17 | 1 | D12 | DIODE, SCHOTTKY, PDS5100H 100V PowerDI5 | DIODES INC PDS5100H |
| 18 | 1 | D21 | DIODE, LED, 1208, GREEN | ROHM SML-010FTT86L |
| 19 | 1 | D22 | DIODE, SILICON, BAV19WS 120V SOD-323 | DIODES INC. BAV19WS |
| 20 | 1 | D23 | DIODE, SCHOTTKY, CMMSH1-40L 40V SOD-123F | CENTRAL SEMI. CMMSH1-40L |
| 21 | 1 | D27 | IC, REFERENCE, ZR431F01TA SOT23 | DIODES INC ZR431F01TA |
| 22 | 1 | D29 | DIODE, SCHOTTKY, BAT54WS 30V SOD323 | DIODE INC BAT54WS |
| 23 | 9 | E1, E2, E3, E4, E5, E6, E7, E8, E9 | TP, TURRET, PAD150-094 0.094" | MILL-MAX 2501-2-00-80-00-00-07-0 |
| 24 | 2 | J1, J2 | CONN, RJ-45, SS-6488-NF-K1 | STEWART CONNECTOR SS-6488-NF-K1 ALTERNATE SS-6488S-A-NF |
| 25 | 2 | J3, J4 | CONN, BANANA, 575-4 0.175" | KEYSTONE 575-4 |
| 26 | 1 | L3 | IND, 100µH DO1608 | COILCRAFT DO1608C-104 |
| 27 | 1 | L4 | IND, CMC, 2.2mH WE-LF | WÜRTH 7446632002 |
| 28 | 1 | Q11 | MOSFET, N-CH, PSMN040-100MSE 100V LFPAK33 | NXP PSMN040-100MSE |
| 29 | 1 | Q13 | TRANSISTOR, PNP, FMMT723 100V SOT23 | DIODES INC. FMMT723 |
| 30 | 1 | Q15 | MOSFET, N-CH, FDMC2523P 150V POWER33 | FAIRCHILD FDMC2523P |
| 31 | 8 | Q17, Q18, Q19, Q20, Q21, Q22, Q23, Q24 | MOSFET, N-CH, PSMN075-100MSE 100 LFPAK33 | NXP PSMN075-100MSE |
| 32 | 8 | RT1, RT2, RT3, RT4, RT5, RT6, RT7, RT8 | RES, CHIP, 75Ω 5% 0603 | NIC NRC06J750TRF |
| 33 | 1 | R28 | RES, CHIP, 47k 5% 0603 | NIC NRC06J473TRF |
| 34 | 3 | R29, R38, R57 | RES, CHIP, 10k 5% 0603 | NIC NRC06J103TRF |
| 35 | 0 | R30, R35, R37 | RES, CHIP, OPT 1206 | OPT |
| 36 | 1 | R36 | RES, CHIP, 3.3k 5% 0603 | NIC NRC06J332TRF |
| 37 | 3 | R40, R42, R65 | RES, CHIP, 0Ω 5% 0603 | NIC NRC06ZOTRF |

## PARTS LIST

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| 38 | 1 | R41 | RES, CHIP, 8.2Ω 5% 0805 | NIC NRC10J8R2TRF |
| 39 | 3 | R43, R50, R60 | RES, CHIP, 0Ω 5% 0402 | NIC NRC04ZOTRF |
| 40 | 1 | R51 | RES, CHIP, 100k 5% 0603 | NIC NRC06J104TRF |
| 41 | 1 | R53 | RES, CHIP, 107k 1% 0603 | NIC NRC06F1073TRF |
| 42 | 1 | R56 | RES, CHIP, 750Ω 5% 0603 | VISHAY CRCW0603750RJNEA |
| 43 | 1 | R61 | RES, CHIP, 0Ω 5% 0603 | NIC NRC06ZOTRF |
| 44 | 1 | R62 | RES, CHIP, 52.3k 1% 0603 | NIC NRC06F5232TRF |
| 45 | 1 | R63 | RES, CHIP, 174k 1% 0603 | NIC NRC06F1743TRF |
| 46 | 1 | R66 | RES, CHIP, 20Ω 5% 0805 | NIC NRC06F20R0TRF |
| 47 | 1 | T1 | TRANSFORMER, ETHERNET, 749022016 | WÜRTH 749022016 |
| 48 | 2 | U3, U5 | OPTO, MOC207M SOIC-8 | FAIRCHILD MOC207M |
| 49 | 1 | U7 | IC, PoE IDEAL BRIDGE CONTROLLER, LT4321IUF QFN16 | LINEAR TECHNOLOGY LT4321IUF |
| 50 | 4 | MH1, MH2, MH3, MH4 | STANDOFF, SNAP ON, 0.625" | KEYSTONE 8834 |
| DC2262A-B Required Circuit Components | DC2262A-B Required Circuit Components | DC2262A-B Required Circuit Components | DC2262A-B Required Circuit Components | DC2262A-B Required Circuit Components |
| 1 | 2 | C1, C2 | CAP , CER, NP0/C0G 100pF 100V 1206 | AVX 12061A101KAT2A |
| 2 | 0 | C16 | CAP , CER, OPT 1206 | OPT |
| 3 | 1 | C6 | CAP , CER, NP0/C0G 820pF 100V 1206 | MURATA GRM3195C2A821JA01D |
| 4 | 2 | C7, C13 | CAP , CER, X5R 22µF 16V 20% 1210 | MURATA GRM32ER61C226ME20 |
| 5 | 0 | C8 | CAP , ELEC, OPT 6.3 X 6.0 | SUNCON OPT |
| 6 | 0 | C12, C28 | CAP , CER, OPT 1206 | OPT |
| 7 | 1 | C14 | CAP, CER, X7R 0.22µF 250V 10% 1210 | MURATA GRM32DR72E224KW01 |
| 8 | 1 | C15 | CAP, CER, X5R 33nF 250V 1206 | MURATA GRM31CR72E333KW03 |
| 9 | 1 | C27 | CAP, ELEC, 100µF 16V 20% 8 X 10.5 | SUNCON 16HVA100M |
| 10 | 1 | C30 | CAP, CER, X7R 330pF 50V 10% 0603 | MURATA GRM188R71H331KA01D |
| 11 | 1 | C32 | CAP, CER, X7R 1µF 10V 10% 0805 | MURATA GRM21BR71A105KA01L |
| 12 | 1 | C34 | CAP, CER, X7R 100pF 50V 10% 0603 | TDK C1608C0G1H101K080AA |
| 13 | 1 | C35 | CAP, CER, X7R 6.8nF 50V 10% 0603 | MURATA GRM188R71H472KA01D |
| 14 | 1 | D26 | DIODE, ZENER, MMSZ4700T1G 13V SOD-123 | ON-SEMI MMSZ4700T1G |
| 15 | 2 | D17, D18 | DIODE, SCHOTTKY, CMMSH1-100 100V SOD-123F | CENTRAL SEMI. CMMSH1-100 |
| 16 | 2 | D19, D20 | DIODE, ZENER, CMHZ5236B 7.5V SOD-123 | CENTRAL SEMI. CMHZ5236B |
| 17 | 1 | D30 | DIODE, SCHOTTKY, CMMSH1-60 60V SOD-123F | CENTRAL SEMI. CMMSH1-60 |
| 18 | 1 | L1 | IND, 8.2µH XAL1010-822ME | COILCRAFT XAL1010-822ME |
| 19 | 1 | L2 | IND, 4.9µH 744314490 | WÜRTH 744 314 490 |
| 20 | 0 | L5 | IND, OPT HC1 | OPT |
| 21 | 2 | Q9, Q10 | TRANSISTOR, NPN, FMMT624 50V SOT23 | DIODES INC. FMMT624 |
| 22 | 2 | Q12, Q14 | MOSFET, N-CH, BSC123N08NS3 80V PG-TDSON-8 | INFINEON BSC123N08NS3 |
| 23 | 1 | Q16 | MOSFET, N-CH, BSC190N12NS3 120V PG-TDSON-8 | INFINEON BSC190N12NS3 |
| 24 | 1 | Q25 | TRANSISTOR, NPN, MMBT3904 40V SOT23 | DIODES INC. MMBT3904 |
| 25 | 2 | R26, R27 | Res, Chip, 5.1k 5% 1206 | NIC NRC12J512TRF |
| 26 | 1 | R52 | RES, CHIP, 20k 5% 0603 | VISHAY CRCW060320K0JNEA |

## PARTS LIST

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| 27 | 1 | R31 | RES, CHIP, 2k 5% 1206 | NIC NRC12J202TRF |
| 28 | 0 | R37 | RES, CHIP, OPT 1206 | OPT |
| 29 | 1 | R33 | RES, CHIP, 7.5Ω 5% 1206 | VISHAY CRCW06037R50JNEA |
| 30 | 1 | R34 | RES, CHIP, 100Ω 5% 1206 | NIC NRC12J101TRF |
| 31 | 0 | R35 | RES, CHIP, OPT 1206 | OPT |
| 32 | 1 | R39 | RES, CHIP, 29.4k 1% 0603 | VISHAY CRCW060329K4FKEA |
| 33 | 1 | R44 | RES, CHIP, 15m 1% 2010 | VISHAY WSL2010R0150FEA |
| 34 | 1 | R45 | RES, CHIP, 13k 5% 0603 | VISHAY CRCW060313K0JNEA |
| 35 | 1 | R46 | RES, CHIP, 10Ω 5% 0805 | NIC NRC06J100TRF |
| 36 | 0 | R64 | RES, CHIP, OPT 0603 | OPT |
| 37 | 1 | R47 | RES, CHIP, 38.3k 1% 0603 | NIC NRC06F3832TRF |
| 38 | 1 | R48 | RES, CHIP, 118Ω 1% 0603 | NIC NRC06F1180TRF |
| 39 | 1 | R49 | RES, CHIP, 52.3Ω 1% 0805 | NIC NRC10F52R3TRF |
| 40 | 0 | R54, R55 | RES, CHIP, OPT 0805 | OPT |
| 41 | 1 | R58 | RES, CHIP, 10.0k 1% 0603 | NIC NRC06F1002TRF |
| 42 | 1 | R59 | RES, CHIP, 820Ω 5% 0603 | VISHAY CRCW0603820RJNEA |
| 43 | 1 | T2 | TRANSFORMER, FORWARD, EPC3577G-LF EFD20 | PCA EPC3577G-LF |
| 44 | 0 | T3 | TRANSFORMER, FORWARD, OPT PLANAR | OPT |
| 45 | 1 | U1 | IC, PD & SWITCHER CONTROLLER, LT4276 QFN28 | LINEAR TECHNOLOGY LT4276AHUFD |

## SCHEMATIC DIAGRAM

Figure 10. DC2262A-B Demo Circuit Schematic (Sheet 1)

<!-- image -->

dc26abfa

## SCHEMATIC DIAGRAM

Figure 11. DC2262A-B Demo Circuit Schematic (Sheet 2)

<!-- image -->

C6

20pF

206

R33

7.5

1206

R26

5.1K

1206

D19

7.5V

## SCHEMATIC DIAGRAM VGS\_FWD CMHZ5236B 2

D18

CMMSH1-100

VGS\_FREE

VGS\_FREE

R27

5.1K

1206

D20

7.5V

CMHZ5236B

2

<!-- image -->

## CUSTOMER NOTICE CUSTOMER NOTICE CUSTOMER NOTICE

LINEAR TECHNOLOGY HAS MADE A BEST EFFORT TO DESIGN A CIRCUIT THAT MEETS CUSTOMER-SUPPLIED SPECIFICATIONS; HOWEVER, IT REMAINS THE CUSTOMER'S RESPONSIBILITY TO VERIFY PROPER AND RELIABLE OPERATION IN THE ACTUAL APPLICATION.  COMPONENT SUBSTITUTION AND PRINTED CIRCUIT BOARD LAYOUT MAY SIGNIFICANTLY AFFECT CIRCUIT PERFORMANCE OR RELIABILITY.  CONTACT LINEAR TECHNOLOGY APPLICATIONS ENGINEERING FOR ASSISTANCE. LINEAR TECHNOLOGY HAS MADE A BEST EFFORT TO DESIGN A CIRCUIT THAT MEETS CUSTOMER-SUPPLIED SPECIFICATIONS; HOWEVER, IT REMAINS THE CUSTOMER'S RESPONSIBILITY TO VERIFY PROPER AND RELIABLE OPERATION IN THE ACTUAL APPLICATION.  COMPONENT SUBSTITUTION AND PRINTED CIRCUIT BOARD LAYOUT MAY SIGNIFICANTLY AFFECT CIRCUIT PERFORMANCE OR RELIABILITY.  CONTACT LINEAR TECHNOLOGY APPLICATIONS ENGINEERING FOR ASSISTANCE. LINEAR TECHNOLOGY HAS MADE A BEST EFFORT TO DESIGN A CIRCUIT THAT MEETS CUSTOMER-SUPPLIED SPECIFICATIONS; HOWEVER, IT REMAINS THE CUSTOMER'S RESPONSIBILITY TO VERIFY PROPER AND RELIABLE OPERATION IN THE ACTUAL APPLICATION.  COMPONENT SUBSTITUTION AND PRINTED CIRCUIT BOARD LAYOUT MAY SIGNIFICANTLY AFFECT CIRCUIT PERFORMANCE OR RELIABILITY.  CONTACT LINEAR TECHNOLOGY APPLICATIONS ENGINEERING FOR ASSISTANCE.

THIS CIRCUIT IS PROPRIETARY TO LINEAR TECHNOLOGY AND SUPPLIED FOR USE WITH LINEAR TECHNOLOGY PARTS. THIS CIRCUIT IS PROPRIETARY TO LINEAR TECHNOLOGY AND SUPPLIED FOR USE WITH LINEAR TECHNOLOGY PARTS. THIS CIRCUIT IS PROPRIETARY TO LINEAR TECHNOLOGY AND SUPPLIED FOR USE WITH LINEAR TECHNOLOGY PARTS.

4

3

CUSTOMER NOTICE

CUSTOMER NOTICE

CUSTOMER NOTICE

Figure 12. DC2262A-B Demo Circuit Schematic (Sheet 3) LINEAR TECHNOLOGY HAS MADE A BEST EFFORT TO DESIGN A CIRCUIT THAT MEETS CUSTOMER-SUPPLIED SPECIFICATIONS; HOWEVER, IT REMAINS THE CUSTOMER'S RESPONSIBILITY TO LINEAR TECHNOLOGY HAS MADE A BEST EFFORT TO DESIGN A CIRCUIT THAT MEETS CUSTOMER-SUPPLIED SPECIFICATIONS; HOWEVER, IT REMAINS THE CUSTOMER'S RESPONSIBILITY TO LINEAR TECHNOLOGY HAS MADE A BEST EFFORT TO DESIGN A CIRCUIT THAT MEETS CUSTOMER-SUPPLIED SPECIFICATIONS; HOWEVER, IT REMAINS THE CUSTOMER'S RESPONSIBILITY TO

VERIFY PROPER AND RELIABLE OPERATION IN THE ACTUAL

VERIFY PROPER AND RELIABLE OPERATION IN THE ACTUAL

VERIFY PROPER AND RELIABLE OPERATION IN THE ACTUAL

APPLICATION.  COMPONENT SUBSTITUTION AND PRINTED

APPLICATION.  COMPONENT SUBSTITUTION AND PRINTED

APPLICATION.  COMPONENT SUBSTITUTION AND PRINTED

CIRCUIT BOARD LAYOUT MAY SIGNIFICANTLY AFFECT CIRCUIT

CIRCUIT BOARD LAYOUT MAY SIGNIFICANTLY AFFECT CIRCUIT

CIRCUIT BOARD LAYOUT MAY SIGNIFICANTLY AFFECT CIRCUIT

PERFORMANCE OR RELIABILITY.  CONTACT LINEAR

PERFORMANCE OR RELIABILITY.  CONTACT LINEAR

PERFORMANCE OR RELIABILITY.  CONTACT LINEAR

TECHNOLOGY APPLICATIONS ENGINEERING FOR ASSISTANCE.

TECHNOLOGY APPLICATIONS ENGINEERING FOR ASSISTANCE.

TECHNOLOGY APPLICATIONS ENGINEERING FOR ASSISTANCE.

THIS CIRCUIT IS PROPRIETARY TO LINEAR TECHNOLOGY AND

THIS CIRCUIT IS PROPRIETARY TO LINEAR TECHNOLOGY AND

THIS CIRCUIT IS PROPRIETARY TO LINEAR TECHNOLOGY AND

SUPPLIED FOR USE WITH LINEAR TECHNOLOGY PARTS.

SUPPLIED FOR USE WITH LINEAR TECHNOLOGY PARTS.

SUPPLIED FOR USE WITH LINEAR TECHNOLOGY PARTS.

4

3

Fax: (408)434-0507 Fax: (408)434-0507 Fax: (408)434-0507

Milpitas, CA 95035 Milpitas, CA 95035 Milpitas, CA 95035

Phone: (408)432-1900 www.linear.com Phone: (408)432-1900 www.linear.com Phone: (408)432-1900 www.linear.com

1630 McCarthy Blvd. 1630 McCarthy Blvd. 1630 McCarthy Blvd.

LTC Confidential-For Customer Use Only LTC Confidential-For Customer Use Only LTC Confidential-For Customer Use Only

A

<!-- image -->

2

APPROVALS

APPROVALS

APPROVALS

PCB DES.

PCB DES.

PCB DES.

R. HUFF

R. HUFF

R. HUFF

APP ENG.

APP ENG.

APP ENG.

R. HUFF

R. HUFF

R. HUFF

SCALE = NONE

SCALE = NONE

SCALE = NONE

1

1630 McCarthy Blvd.

1630 McCarthy Blvd.

1630 McCarthy Blvd.

Milpitas, CA 95035

Milpitas, CA 95035

Milpitas, CA 95035

Phone: (408)432-1900

Phone: (408)432-1900

Phone: (408)432-1900

www.linear.c

www.linear.c

www.linear.c

Fax: (408)434-0507

Fax: (408)434-0507

Fax: (408)434-0507

LTC Confidential-For Customer Use O

LTC Confidential-For Customer Use O

LTC Confidential-For Customer Use O

TECHNOLOGY

TECHNOLOGY

TECHNOLOGY

SCHEMATIC

HIGH EFFICIENCY LTPOE++ PD INTERFACE

HIGH EFFICIENCY LTPOE++ PD INTERFACE

SCHEMATIC

SCHEMATIC

HIGH EFFICIENCY LTPOE++ PD INTERFACE

WITH INTEGRATED SWITCHING REGULATOR

IC NO.

IC NO.

IC NO.

DEMO CIRCUIT 2262A-B

DEMO CIRCUIT 2262A-B

LT4276AHUFD, LT4321IUF

LT4276AHUFD, LT4321IUF

LT4276AHUFD, LT4321IUF

DEMO CIRCUIT 2262A-B

Tuesday, September 26, 2017

Tuesday, September 26, 2017

Tuesday, September 26, 2017

2

SHEET

SHEET

SHEET

1

3

3

3

5

1

5

C1

100p

1206

R54

OPT

0805

+VOUT

Q9

FMMT624

1

2

4

D17

CMMSH1-100

VGS\_FWD

VDS\_FWD

C16

OPT

1206

R37

OPT

1206

1

3

C2

100p

1206

+VOUT

Q10

FMMT624

OPT

0805

1

TITLE:

TITLE:

TITLE:

SIZE

SIZE

SIZE

N/A

N/A

N/A

DATE:

DATE:

DATE:

2

C

B

1

OF

OF

OF

R

R

R

## DEMO MANUAL DC2262A-B

## DEMONSTRATION BOARD IMPORTANT NOTICE

Linear Technology Corporation (LTC) provides the enclosed product(s) under the following AS IS conditions:

This demonstration board (DEMO BOARD) kit being sold or provided by Linear Technology is intended for use for ENGINEERING DEVELOPMENT OR EVALUATION PURPOSES ONLY and is not provided by LTC for commercial use. As such, the DEMO BOARD herein may not be complete in terms of required design-, marketing-, and/or manufacturing-related protective considerations, including but not limited to product safety measures typically found in finished commercial goods. As a prototype, this product does not fall within the scope of the European Union directive on electromagnetic compatibility and therefore may or may not meet the technical requirements of the directive, or other regulations.

If this evaluation kit does not meet the specifications recited in the DEMO BOARD manual the kit may be returned within 30 days from the date of delivery for a full refund. THE FOREGOING WARRANTY IS THE EXCLUSIVE WARRANTY MADE BY THE SELLER TO BUYER AND IS IN LIEU OF ALL OTHER WARRANTIES, EXPRESSED, IMPLIED, OR STATUTORY, INCLUDING ANY WARRANTY OF MERCHANTABILITY OR FITNESS FOR ANY PARTICULAR PURPOSE. EXCEPT TO THE EXTENT OF THIS INDEMNITY, NEITHER PARTY SHALL BE LIABLE TO THE OTHER FOR ANY INDIRECT , SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES.

The user assumes all responsibility and liability for proper and safe handling of the goods. Further , the user releases LTC from all claims arising from the handling or use of the goods. Due to the open construction of the product, it is the user's responsibility to take any and all appropriate precautions with regard to electrostatic discharge. Also be aware that the products herein may not be regulatory compliant or agency certified (FCC, UL, CE, etc.).

No License is granted under any patent right or other intellectual property whatsoever. LTC assumes no liability for applications assistance, customer product design, software performance, or infringement of patents or any other intellectual property rights of any kind.

LTC currently services a variety of customers for products around the world, and therefore this transaction is not exclusive .

Please read the DEMO BOARD manual prior to handling the product . Persons handling this product must have electronics training and observe good laboratory practice standards. Common sense is encouraged .

This notice contains important safety information about temperatures and voltages. For further safety concerns, please contact a L TC application engineer .

Mailing Address:

Linear Technology 1630 McCarthy Blvd. Milpitas, CA 95035

Copyright © 2004, Linear Technology Corporation

<!-- image -->

<!-- image -->