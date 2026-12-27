<!-- lastmod 2026-07-13 -->
<!-- image -->

## General Description

The ADM6100 evaluation kit (EV kit) is a fully assembled and tested board that demonstrates the capabilities of the ADM6100 half-duplex power-over-data (PoD) transceiver. It enables the PoD communication up to 2.5Mbps and typically operates with a 24V DC power supply. In addition, the ADM6100 EV kit supports the standard RS485 communication, as featured by the ADM6100 transceiver.

Ordering Information appears at the end of the data sheet .

Pmod® is the trademark of Digilent Inc.

## ADM6100 Evaluation Board

<!-- image -->

## ADM6100 Evaluation Kit

Evaluates: ADM6100

## Features and Benefits

- Integrated PoD Encoding
- Resistor-Controlled Encoding Frequency up to 2.5Mbps
- Multiple TSYMBOL Options
- DC Balance Maintained at Physical Layer
- Supports 24V DC/1A PoD
- On-Board Inductors to Support up to 1A Current Delivery
- Receiver Gain Control
- RS-485 Backwards Compatibility Mode
- Up to 20Mbps Data Rate
- Polarity Agnostic Operation
- ±25V Protection on Pin A and Pin B
- Pmod Connectors for External MCU or FPGA Connection

<!-- image -->

| TABLE OF CONTENTS |
| - |
| General Description ............................................................................................................................................................1 |
| Features and Benefits.........................................................................................................................................................1 |
| ADM6100 Evaluation Board................................................................................................................................................1 |
| Setup and Operation...........................................................................................................................................................3 |
| Required Equipment........................................................................................................................................................3 |
| Optional Equipment.........................................................................................................................................................3 |
| Procedure........................................................................................................................................................................3 |
| Detailed Description of Hardware .......................................................................................................................................6 |
| PoD Communication Network Evaluation .......................................................................................................................6 |
| RS-485 Network Evaluation ............................................................................................................................................7 |
| Ordering Information ...........................................................................................................................................................8 |
| ADM6100 EV Kit Bill of Materials........................................................................................................................................9 |
| ADM6100 EV Kit Bill of Materials (continued)...................................................................................................................10 |
| ADM6100 EV Kit Bill of Materials (continued)...................................................................................................................11 |
| ADM6100 EV Kit Schematic .............................................................................................................................................12 |
| ADM6100 EV Kit PCB Layout...........................................................................................................................................13 |
| ADM6100 EV Kit PCB Layout (continued)........................................................................................................................14 |
| Revision History ................................................................................................................................................................15 |

## Setup and Operation

## Required Equipment

- ADM6100 EV kit board
- +24V DC power supply
- Oscilloscope, digital multimeter (DMM), pattern generator

## Optional Equipment

- +5V and +3.3V DC power supplies
- Bit error rate tester
- Microcontroller unit (MCU) board(s) for sending and receiving data

## Procedure

The EV kit is fully assembled and tested. To verify the board operation, do the following steps:

1.  Verify that all jumpers are in their default positions, as shown in Table 1 .
2.  Select the required mode of operation, PoD or RS-485, according to Table 2 .

## Table 1. ADM6100 EV Kit Jumper Connection Guide

| HEADER | SHUNT POSITION | DESCRIPTION |
| - | - | - |
| J2 | 1-2 * | 3.3V V DD provided from U3 LDO. |
| J2 | 2-3 | 5V V DD provided from V CC . |
| J2 | Open | Apply any voltage from 3V to 5.5V to TP10 from an external supply. |
| J3 | 1-2 * | RE set low, receiver operation enabled (transmitter loopback mode or receiver mode). |
|  | 2-3 | RE set high, receiver operation disabled. |
|  | Open | Receiver operation controlled by Pmod connector Pin J9.3. |
|  | 4-5 | DE set low, transmitter operation disabled. |
|  | 5-6 * | DE set high, transmitter operation enabled. |
|  | Open | Transmitter operation controlled by Pmod connector Pin J9.1. |
|  | 7-8 * | MODE0 set low. |
|  | 8-9 | MODE0 set high. |
|  | Open | MODE0 set by Pmod connector Pin J9.4. |
|  | 10-11 * | MODE1 set low. |
|  | 11-12 | MODE1 set high. |
|  | Open | MODE1 set by Pmod connector Pin J9.2. |
|  | 13-14 | AUTO_DIS set low, automatic polarity detection and correction enabled. |
|  | 14-15 * | AUTO_DIS set high, automatic polarity detection and correction disabled. |
|  | Open | Automatic polarity detection and correction feature set by Pmod connector Pin J9.8. |
|  | 16-17 * | RXFILTER set low, receiver filter disabled. |
|  | 17-18 | RXFILTER set low, receiver filter enabled. |
|  | Open | RXFILTER set by Pmod connector Pin J9.6. |
|  | 19-20 * | GAIN1 set low. |
|  | 20-21 | GAIN1 set high. |
|  | Open | GAIN1 set by Pmod connector Pin J8.7. |
|  | 22-23 * | GAIN0 set low. |

| HEADER | SHUNT POSITION | DESCRIPTION |
| - | - | - |
|  | 23-24 | GAIN0 set high. |
|  | Open | GAIN0 set by Pmod connector Pin J8.5. |
|  | 25-26 * | POL set low. |
|  | 26-27 | POL set high. |
|  | Open | POL set by Pmod connector Pin J8.3. |
|  | 28-29 * | PTM set low. |
|  | 29-30 | PTM set high. |
|  | Open | PTM set by Pmod connector Pin J8.1. |
| J4 | 1-2 * | V CC = 5V from on-board DC-DC controller U2. |
| J4 | 2-3 | V CC = 5V from an external power supply by J6 connector Pin 1. |
| J4 | Open | V CC level is set by an external power supply connected to TP11. |
| JMP1 | 1-2 * | TSYMBOL pin connected to 33kΩ. The maximum data rate is up to 2.5Mbps with PTM = 0. |
| JMP1 | 1-3 | TSYMBOL pin connected to 82.5kΩ. The maximum data rate is up to 1Mbps with PTM = 0. |
| JMP1 | 1-4 | TSYMBOL pin connected to 412kΩ. The maximum data rate is up to 200kbps with PTM = 0. |
| SW1 | OFF | Termination resistor disconnected. |
| SW1 | 1-2 * | 120Ω termination resistor connected between the A and B lines. |

## Table 2. ADM6100 EV Kit Mode Selection

| MODE[1:0] | J3 SHUNT POSITIONS | ENCODING MODE | OUTPUT |
| - | - | - | - |
| 0b00 | MODE0 = 7-8 MODE1 = 10-11 | PoD MODE0 with two symmetrical reverse polarity pulses and return to common mode. | RO output is updated after correctly detecting the first pulse, the second pulse, and returning to common mode on Pin A and Pin B. |
| 0b01 | MODE0 = 8-9 MODE1 = 10-11 | PoD MODE1 with two symmetrical reverse polarity pulses and return to common mode. | RO output is updated after correctly detecting the leading edge of the first pulse only. |
| 0b10 | MODE0 = 7-8 MODE1 = 11-12 | PoD MODE2 with a single differential pulse and return to common mode. | RO output is updated after correctly detecting the leading edge of the pulse. |
| 0b11 | MODE0 = 8-9 MODE1 = 11-12 | RS-485 MODE3. | RO output is updated according to A-B inputs. |

3.  Power up the ADM6100 EV kit for selected use:
- a. As a Power Supply Node in PoD mode , apply +24V from an external power supply through the J5 terminal block. Note that the J5 terminals accept any polarity, which means no preferences regarding polarity connections. The on-board  DC-DC  converter  and  LDO  provide  a  +5V  for  V CC   and  +3.3V  for  V DD   to  power  the  board. Alternatively, an external +5V power supply can power the board when connected to the TP11 (V CC ) and TP7 (GND), or J6.1 (5V\_EXT) and J6.4 (GND). In this case, the +24V supply must also power other nodes, and the J4 shunt must be in the 2-3 position. In both cases, the green DS1 and DS3 LEDs illuminate, which indicates the presence of the +3.3V V DD  and +5V V CC  voltages.
- b. As a Power Sink Node in PoD mode , the board receives power and data from the power supply node through a communication cable. In this case, the terminal block J5 remains unconnected, and the J4 shunt must be in the 12 position.

- c.  When the ADM6100 EV kit is set for the RS-485 operation, apply +5V DC through the J6.1 (5V\_EXT) and J6.4 (GND), and keep the J4 shunt at the 2-3 position. In this case, the system does not need a +24V DC supply because the cable transmits only data.
4.  If the board is configured as a Transmitter in loopback operation (default), it sets the RE pin low and the DE pin high. Set the AUTO\_DIS pin high to disable the automatic polarity detection and correction for the transmitter. Apply the data input pattern through the DI test point or Pmod connector Pin J9.7.
5.  Verify that the RO pattern matches the DI pattern visually using an oscilloscope. The scope shot in Figure 1 shows the signals measured on the ADM6100 EV kit configured as a transmitter in loopback MODE0 when RE = low and DE = high, where C1 is the DI input, C2 is the differential A-B signal between the TP1 and TP2 test points, and C3 is the RO output on the transmitter node. For more details, see Table 2 . The 120Ω termination resistor is connected between Pin A and Pin B.

Figure 1. ADM6100 Transmitter Operation in Loopback MODE0

<!-- image -->

## Detailed Description of Hardware

This ADM6100 EV kit must be used with the following documents:

- ADM6100 data sheet
- ADM6100 user guide

These documents are included on the ADM6100 EV kit package. For the latest versions of the documents, refer to the ADM6100EVKIT .

The  ADM6100  EV  kit  evaluation  board  contains  the  half-duplex  transceiver  (U1)  with  configurable  PoD  or  RS-485 encoding, the DC-DC converter (U2), which provides 5V V CC  power, the LDO (U3), which provides 3.3V V DD  power, the AC-coupling serial capacitors (C20 and C21), and the L2 and L3 AC-blocking inductors that isolate the high-frequency A and B signals from the 24V DC network.

The J3 connector or an MCU or FPGA through the J8 and J9 Pmod connectors controls the ADM6100 DI input and configuration pins. Built the point-to-point or multinode network through the J1 and J7 PoD terminal blocks or the J6 RS485 terminal block. For more details, see the ADM6100 EV Kit Schematic section.

## PoD Communication Network Evaluation

The ADM6100 EV kit enables a user to evaluate the functionality and performance of a PoD multidrop network in PoD mode. Configured one board as a power supply node and transmitter, and the other board as a power sink node and a receiver for a simple point-to-point network, as shown in Figure 2 . A user can switch the transmitter and receiver roles during communication by toggling the DE and RE pins on both nodes. The communication at 1Mbps in a point-to-point configuration with a 150m twisted-pair cable is shown in Figure 3 , where C1 is the input data to the DI test point of the transmitter board, C2 is the A-B differential output at the TP1 and TP2 on the transmitter board, C4 is the A-B differential input at the TP1 and TP2 on the receiver board, and C3 is the receiver's R O output.

Figure 2. Two ADM6100 EV Kit Connected in a Point-to-Point Communication

<!-- image -->

Figure 3. PoD Communication in Point-to-Point Network

<!-- image -->

A user can connect multiple ADM6100 EV kits in a multidrop network. In this case, use only one transmitter and multiple receiver nodes. The number of nodes depends on the cable length and the attenuation of the signals. Terminate only the two furthest nodes. Keep all middle nodes unterminated.

## RS-485 Network Evaluation

Configure the ADM6100 EV kit for RS-485 communication by selecting MODE3 and setting the MODE0 and MODE1 pins high. For more details, see Table 1 . Connect the RS-485 transmitter and receiver through the J6 connector for the pointto-point  network.  Use  the  DI  and  RO  test  points  for  input  and  output  data  on  the  transmitter  and  receiver  board, respectively.

Figure 4. ADM6100 Point-to-Point Network Communication in RS-485 Mode

<!-- image -->

## Ordering Information

| PART | TYPE |
| - | - |
| ADM6100EVKIT# | EV Kit |

#Denotes RoHS-compliant.

## ADM6100 EV Kit Bill of Materials

| ITEM | REF_DES | DNI/DNP | QTY | MFG PART # | MANUFACTURER | DESCRIPTION |
| - | - | - | - | - | - | - |
| 1 | AUTO_DIS, DE, GAIN0, GAIN1, MODE0, MODE1, POL, PTM, REB, RXFILTER, TP1 to TP4 | - | 14 | 5009 | Keystone | Test points, pin dia = 0.125in, total length = 0.35in, board hole = 0.063in, yellow, phosphor bronze wire silver plate finish, recommended for board thickness = 0.062in, not for cold test |
| 2 | C1, C2, C4, C19 | - | 4 | C1608X5R1E225K, TMK107ABJ225KA, TMK107BJ225KA, GRM188R61E225KA12 | TDK, Taiyo Yuden, Taiyo Yuden, Murata | Ceramic capacitors, 2.2µF, 10%, 25V, X5R, SMT (0603) |
| 3 | C3 | - | 1 | GRM1555C1H102JA01, C1005C0G1H102J050 | Murata, TDK | Ceramic capacitor, 1000pF, 5%, 50V, C0G |
| 4 | C5, C6 | - | 2 | CGA5L1X7R1V106K160AC, CGA5L1X7R1V106K160AC1 60AC, GMJ316BB7106KLH | TDK, TDK, Taiyo Yuden | Ceramic capacitors, 10µF, 10%, 35V, X7R, SMT (1206) |
| 5 | C7, C10, C11, C15, C16 | - | 5 | CGA3E2X7R1H104K080AE, UMK107B7104KAH | TDK | Ceramic capacitors, 0.1µF, 10%, 50V, X7R, SMT (0603) |
| 6 | C8 | - | 1 | C0402X7R500822KNP | Venkel Ltd. | Ceramic capacitor, 8200pF, 10%, 50V, X7R, SMT (0402) |
| 7 | C9 | - | 1 | CGA3E3X7S1A225K080AE | TDK | Ceramic capacitor, 2.2µF, 10%, 10V, X7S, SMT (0603) |
| 8 | C12 to C14, C18 | - | 4 | C1005X7R1C104K050BC, ATC530L104KT16, 0402YC104KAT2A, C0402X7R160-104KNE, CL05B104KO5NNNC, GRM155R71C104KA88, C1005X7R1C104K, CC0402KRX7R7BB104, EMK105B7104KV, CL05B104KO5, C0402C104K4RAC7867 | TDK, American Technical Ceramics, AVK, Venkel Ltd., Samsung Electronics, Murata, TDK, Yageo Phicomp, Taiyo Yuden, Samsung Electronics, Kemet | Ceramic capacitors, 0.1µF, 10%, 16V, X7R, SMT (0402) |
| 9 | C17 | - | 1 | GRM32ER71C226KEA8 | Murata | Ceramic capacitor, 22µF, 10%, 16V, X7R, SMT (1210) |
| 10 | C20, C21 | - | 2 | C1206C334K1RAC | Kemet | Ceramic capacitors, 0.33µF, 10%, 100V, X7R, SMT (1206) |
| 11 | DI, RO | - | 2 | 5014 | Keystone | Test points, pin dia = 0.125in, total length = 0.445in, board hole = 0.063in, yellow, phosphor bronze wire silver plate finish, recommended for board thickness = 0.062in, not for cold test |
| 12 | DS1, DS3 | - | 2 | QBLP595-AG1 | QT Brightek | Diodes, LED, green, SMT (0402), V F = 2.25V, I F = 0.002A |

## ADM6100 EV Kit Bill of Materials (continued)

| ITEM | REF_DES | DNI/DNP | QTY | MFG PART # | MANUFACTURER | DESCRIPTION |
| - | - | - | - | - | - | - |
| 13 | DS2 | - | 1 | SML-P11UTT86R | Rohm Semiconductor | Diode, LED, PicoLED ™ , red, clear lens transparency, SMT (0402), V F = 1.8V, I F = 0.001A |
| 14 | J1, J7 | - | 2 | 1715721 | Phoenix Contact | PCB connectors, female, terminal blocks, screw connection with tension sleeves, 2-pins |
| 15 | J2, J4 | - | 2 | PBC03SAAN | Sullins | Connectors, male, through hole, breakaway, straight, 3-pins, - 65°C to +125°C |
| 16 | J3 | - | 1 | TSW-110-26-T-T | Samtec | Connector, male, through hole, TSW series, straight, 30-pins |
| 17 | J5 | - | 1 | 1716020000 | Weidmuller | Connector, female, through hole, PCB terminal block, right angle, 2- pins |
| 18 | J6 | - | 1 | 1715747 | Phoenix Contact | Connector, female, through hole, 5.08mm PCB terminal block, right angle, 4-pins |
| 19 | J8, J9 | - | 2 | 68021-212HLF | FCI Connect | Connectors, male, through hole, BERGSTIK® II, breakaway header, right angle, 12-pins |
| 20 | JMP1 | - | 1 | PEC04SAAN | Sullins | Connector, male, through hole, breakaway, straight, 4-pins |
| 21 | L1 | - | 1 | XGL4040-153ME | Coilcraft | Inductor, composite, 15µH, 20%, 3.6A, SMT |
| 22 | L2, L3 | - | 2 | 7447709681 | Wurth Elektronik | Inductors, shielded, 680µH, 20%, 1.10A, SMT |
| 23 | R1, R2 | - | 2 | CRCW04021K50FK | Vishay Dale | Resistors, 1.5k Ω , 1%, ±100ppm/°C, 0.0630W, SMT (0402) |
| 24 | R3 | - | 1 | ERA-3ARB333 | Panasonic | Resistor, 33k Ω , 0.10%, ±10ppm/°C, 0.1000W, SMT (0603) |
| 25 | R4 | - | 1 | ERA-3AEB8252V | Panasonic | Resistor, 82.5k Ω , 0.10%, ±25ppm/°C, 0.1000W, SMT (0603) |
| 26 | R5 | - | 1 | RT0603BRD07412KL | Yageo | Resistor, 412k Ω , 0.10%, ±25ppm/°C, 0.1000W, SMT (0603) |
| 27 | R6, R11, R16 | - | 3 | AT0402FRE0710KL | Yageo | Resistors, 10k Ω , 1%, ±50ppm/°C, 0.0630W, SMT (0402) |
| 28 | R7 | - | 1 | ERJ-2RKF4022 | Panasonic | Resistor, 40.2k Ω , 1%, ±100ppm/°C, 0.1000W, SMT (0402) |
| 29 | R8 | - | 1 | ERA-2AED103, ERA-2AED103X | Panasonic, Panasonic | Resistor, 10k Ω , 0.5%, ±25ppm/°C, 0.0630W, SMT (0402) |
| 30 | R9 | - | 1 | CRCW04024R70FK | Vishay Dale | Resistor, 4.7 Ω , 1%, ±100ppm/°C, 0.0630W, SMT (0402) |
| 31 | R10 | - | 1 | CRCW1206120RFK, MCR18EZPF1200, ERJ-8ENF1200 | Vishay Dale, Rohm Semiconductor, Panasonic | Resistor, 120 Ω , 1%, ±100ppm/°C, 0.2500W, SMT (1206) |
| 32 | R12, R17 | - | 2 | ERJ-6GEY0R00V, RCA08050000ZSEA | Panasonic, Vishay Dale | Resistors, jumpers, 0 Ω , 0.125W, thick film, form factor, 0805 |
| 33 | R13 | - | 1 | CRCW040297K6FK | Vishay Dale | Resistor, 97.6k Ω , 1%, ±100ppm/°C, 0.0630W, SMT (0402) |
| 34 | R14 | - | 1 | ERJ-2RKF2152 | Panasonic | Resistor, 21.5k Ω , 1%, ±100ppm/°C, 0.1000W, SMT (0402) |
| 35 | R15 | - | 1 | CRCW04023K30FK | Vishay Dale | Resistor, 3.3k Ω , 1%, ±100ppm/°C, 0.0630W, SMT (0402) |

## ADM6100 EV Kit Bill of Materials (continued)

| ITEM | REF_DES | DNI/DNP | QTY | MFG PART # | MANUFACTURER | DESCRIPTION |
| - | - | - | - | - | - | - |
| 36 | SPACER1 to SPACER4 | - | 4 | 9032 | Keystone | Machine fabricated, round- thru hole spacers, no thread, M3.5, 5/8in, nylon |
| 37 | SU1 to SU13 | - | 13 | S1100-B, SX1100-B, STC02SYAN | Kycon, Kycon, Sullins | Test points, jumpers, straight, total length = 0.24in, black, insulation = PBT, phosphor bronze contact = gold plated |
| 38 | SW1 | - | 1 | KAE01LAG | E-Switch | Switch, SPST, 24V, 25mA, DIP switch |
| 39 | TP5 to TP9, TP13, TP24, TP25 | - | 8 | 5011 | Keystone | Test points, pin dia = 0.125in, total length = 0.445in, board hole = 0.063in, black, phosphor bronze wire silver plate finish, recommended for board thickness = 0.062in, not for cold test |
| 40 | TP10 to TP12 | - | 3 | 5005 | Keystone | Test points, pin dia = 0.125in, total length = 0.35in, board hole = 0.063in, red, phosphor bronze wire silver plate finish, recommended for board thickness = 0.062in |
| 41 | U1 | - | 1 | ADM6100ATI+ | Analog Devices, Inc. | EV kit part - IC, half-duplex power-over-data (PoD) transceiver with RS-485 backwards compatibility, package outline drawing: 21- 0139 , package code: T2844- 1, package land pattern: 90- 0035 , TQFN28-EP |
| 42 | U2 | - | 1 | MAX17571ATC+ | Analog Devices, Inc. | IC, 4V to 60V, 1.5A, high- efficiency, synchronous, step- down DC-DC converter |
| 43 | U3 | - | 1 | ADPL44002ACPZN3.3 | Analog Devices, Inc. | IC, 40V, 200mA, low noise, CMOS LDO linear regulator |
| 44 | U4 | - | 1 | ABS10M | Diodes Inc. | Diode, bridge rectifier, SMT, P IV = 1000V, I F = 1.0A |
| - | C22 | DNP | 1 | C0402C101K5GAC, C1005C0G1H101K050BA | Kemet, TDK | Ceramic capacitor, 100pF, 10%, 50V, C0G, SMT (0402) |
| - | C23 | DNP | 1 | EEE-FK1H221P | Panasonic | Aluminum-electrolytic capacitor, 220µF, 20%, 50V, SMT (CASE_G) |
| - | L5 | DNP | 1 | 744224 | Wurth Elektronik | Inductor, 250µH, 1.8k Ω at 8MHz, 1.2A, tolerance = ±50%, SMT, WE-SL2 series, SMD, common-mode line filter |

DNI means do not install.

DNP means do not procure.

## ADM6100 EV Kit Schematic

<!-- image -->

## ADM6100 EV Kit PCB Layout

<!-- image -->

ADM6100 EV Kit Component Placement Guide -Top Silkscreen

<!-- image -->

ADM6100 EV Kit PCB Layout -Top

ADM6100 EV Kit PCB Layout -Layer 2

<!-- image -->

ADM6100 EV Kit PCB Layout -Layer 3

<!-- image -->

## ADM6100 EV Kit PCB Layout (continued)

ADM6100 EV Kit PCB Layout -Bottom Layer

<!-- image -->

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 10/26 | Initial release | - |

## Notes

ALL  INFORMATION  CONTAINED  HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT  REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY  RESULT  FROM  ITS  USE.  SPECIFICATIONS  ARE  SUBJECT  TO  CHANGE  WITHOUT  NOTICE.  NO  LICENSE,  EITHER  EXPRESSED  OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS, IN WHICH ADI PRODUCTS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.