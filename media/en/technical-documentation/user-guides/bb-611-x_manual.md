<!-- lastmod 2025-09-05 -->
## BB-611-1/-2 Baseboard for 1 and for 2 TMCM-611 boards

<!-- image -->

<!-- image -->

## Manual

Version: 1.00 February 15 th , 2008

<!-- image -->

Trinamic Motion Control GmbH &amp; Co KG Sternstraße 67 D - 20 357 Hamburg, Germany Phone +49-40-51 48 06 - 0 FAX: +49-40-51 48 06 - 60 http://www.trinamic.com

## Table of Contents

| 1 | Life support policy .............................................................................................................................3 | Life support policy .............................................................................................................................3 |
| - | - | - |
| 2 | Overview ...........................................................................................................................................4 | Overview ...........................................................................................................................................4 |
| 3 | Mechanical and Electrical Interfacing ................................................................................................5 | Mechanical and Electrical Interfacing ................................................................................................5 |
| 3.1 | BB-611-1 .....................................................................................................................................5 | BB-611-1 .....................................................................................................................................5 |
| 3.1.1 | 3.1.1 | Size of board .........................................................................................................................5 |
| 3.1.2 | 3.1.2 | Connectors ............................................................................................................................5 |
| 3.2 | BB-611-2 .....................................................................................................................................7 | BB-611-2 .....................................................................................................................................7 |
| 3.2.1 Size of board | 3.2.1 Size of board | .........................................................................................................................7 |
| 3.2.2 | 3.2.2 | Connectors ............................................................................................................................8 |
| 4 | Operational Ratings .........................................................................................................................10 | Operational Ratings .........................................................................................................................10 |
| 5 | Revision History ...............................................................................................................................11 | Revision History ...............................................................................................................................11 |
| 5.1 | 5.1 | Document Revision ..................................................................................................................11 |
| 5.2 | 5.2 | Hardware Revision ...................................................................................................................11 |
| 6 | References .......................................................................................................................................11 | References .......................................................................................................................................11 |

## 1  Life support policy

TRINAMIC Motion Control GmbH  &amp;  Co. KG does not authorize  or  warrant  any  of  its  products  for  use  in  life support  systems,  without  the  specific  written  consent  of TRINAMIC Motion Control GmbH &amp; Co. KG.

Life support systems are equipment intended to support or sustain  life,  and  whose  failure  to  perform,  when  properly used  in accordance  with  instructions provided,  can  be reasonably expected to result in personal injury or death.

## © TRINAMIC Motion Control GmbH &amp; Co. KG 2005

Information  given  in  this  data  sheet  is  believed  to  be accurate and reliable. However no responsibility is assumed for the consequences of its use nor for any infringement of patents  or  other  rights  of  third  parties,  which  may  result form its use.

Specifications subject to change without notice.

## 2  Overview

The BB-611-1 and the BB-611-2 are baseboards for one and two TMCM-611 6-axis stepper motor controller / driver boards with support of encoder feedback.

Main characteristics of the baseboards:

## BB-611-1:

- Supply voltage: +24V DC (nominal)
- Filter capacitors
- Reverse voltage / short circuit protection for power supply (polyfuse + diode)
- Supports 1x TMCM-611 (one VG64 connector)
- Interface: CAN (9-pin D-SUB)
- On-board +5V / 1.5A max. switching regulator
- one rotary address selector for 'crate' and one for 'slot' address
- reverse voltage / short circuit protection

## BB-611-2:

- Supply voltage: +24V DC (nominal)
- Filter capacitors
- Reverse voltage / short circuit protection for power supply (polyfuse + diode)
- Supports up-to 2x TMCM-611 (two VG64 connector)
- On-board +5V / 1.5A max. switching regulator
- Mounting holes 19' rack
- Interface: CAN (9-pin D-SUB)
- one rotary address selector for 'crate' address (common for both boards) and one for each board for 'slot' address

## 3  Mechanical and Electrical Interfacing

## 3.1 BB-611-1

The baseboard BB-611-1 supports a single TMCM-611.

## 3.1.1 Size of board

The baseboard BB-611-1 has a size of 64mm x 100mm.

Figure 3.1 BB-611-1 size and position of mounting holes

<!-- image -->

## 3.1.2 Connectors

The BB-611-1 has one connector for power (+24V DC nom.), one for communication over CAN (RS485) and one for a single TMCM-611 board.

## 3.1.2.1 Power

The baseboard requires a single supply voltage of +24V DC nom, only. A separate +5V DC supply voltage required for the TMCM-611 is generated on-board. A two-pin detachable screw connector (e.g. RIA type 320) is used for power supply.

## 3.1.2.2 CAN (RS485) connector

The BB-611-1 has an on-board 9-pin D-SUB connector for CAN (or RS485) communication. The CAN (RS485) bus signals are connected directly to the corresponding signals of the TMCM-611 connector.

Table 3.1: CAN (RS485) connector

<!-- image -->

| Pin | Label | Description |
| - | - | - |
| 1 |  |  |
| 2 | CAN- (RS485-) | CAN (RS485) bus |
| 3 | GND |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 | CAN+ (RS485+) | CAN (RS485) bus |
| 8 |  |  |
| 9 |  |  |

For correct bus termination there exists a jumper next to the bus connector. When shorted, a 120 Ohm resistor is connected between both bus signals (CAN- and CAN+ or RS485- and RS485+).

## 3.1.2.3 TMCM-611 connector

The VG64 connector for a single TMCM-611 board directly fits to the corresponding connector of the TMCM611.

| Pin | Label | Pin | Label |
| - | - | - | - |
| 1a | CAN+ or RS485+ | 1c | CAN+ or RS485+ |
| 2a | CAN- or RS485- | 2c | CAN- or RS485- |
| 3a | LED red | 3c | LED red |
| 4a | LED green | 4c | LED green |
| 5a | Crate_Addr 0 | 5c | Crate_Addr 0 |
| 6a | Crate_Addr 1 | 6c | Crate_Addr 1 |
| 7a | Crate_Addr 2 | 7c | Crate_Addr 2 |
| 8a | Crate_Addr 3 | 8c | Crate_Addr 3 |
| 9a | Slot_Addr 0 | 9c | Slot_Addr 0 |
| 10a | Slot_Addr 1 | 10c | Slot_Addr 1 |
| 11a | Slot_Addr 2 | 11c | Slot_Addr 2 |
| 12a | Slot_Addr 3 | 12c | Slot_Addr 3 |
| 13a | GND | 13c | GND |
| 14a | GND | 14c | GND |
| 15a | +5V power supply | 15c | +5V power supply |
| 16a | +5V power supply | 16c | +5V power supply |
| 17a | GND | 17c | GND |
| 18a | GND | 18c | GND |
| 19a | GND | 19c | GND |
| 20a | GND | 20c | GND |
| 21a | GND | 21c | GND |
| 22a | GND | 22c | GND |
| 23a | GND | 23c | GND |
| 24a | GND | 24c | GND |
| 25a | Power supply | 25c | Power supply |
| 26a | Power supply | 26c | Power supply |
| 27a | Power supply | 27c | Power supply |

Table 3.2: TMCM-611 connector

| 28a | Power supply | 28c | Power supply |
| - | - | - | - |
| 29a | Power supply | 29c | Power supply |
| 30a | Power supply | 30c | Power supply |
| 31a | Power supply | 31c | Power supply |
| 32a | Power supply | 32c | Power supply |

## 3.2 BB-611-2

The baseboard BB-611-2 supports up-to two TMCM-611.

## 3.2.1 Size of board

The baseboard BB-611-2 has a size of 128,524mm x 95mm.

Figure 3.2 BB-611-2 size and position of mounting holes

<!-- image -->

## 3.2.2 Connectors

The BB-611-2 has one connector for power (+24V DC nom.), one for communication over CAN (RS485) and two for up-to two TMCM-611 boards.

## 3.2.2.1 Power

The baseboard requires a single supply voltage of +24V DC nom, only. A separate +5V DC supply voltage required for the TMCM-611 is generated on-board. A two-pin detachable screw connector (e.g. RIA type 320) is used for power supply.

## 3.2.2.2 CAN (RS485) connector

The BB-611-2 has an on-board 9-pin D-SUB connector for CAN (or RS485) communication. The CAN (RS485) bus signals are connected directly to the corresponding signals of both TMCM-611 connectors.

Table 3.3: CAN (RS485) connector

<!-- image -->

| Pin | Label | Description |
| - | - | - |
| 1 |  |  |
| 2 | CAN- (RS485-) | CAN (RS485) bus |
| 3 | GND |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 | CAN+ (RS485+) | CAN (RS485) bus |
| 8 |  |  |
| 9 |  |  |

For correct bus termination there exists a jumper next to the bus connector. When shorted, a 120 Ohm resistor is connected between both bus signals (CAN- and CAN+ or RS485- and RS485+).

## 3.2.2.3 TMCM-611 connector

The two on-board VG64 connectors directly fit to the corresponding connector of the TMCM-611.

| Pin | Label | Pin | Label |
| - | - | - | - |
| 1a | CAN+ or RS485+ | 1c | CAN+ or RS485+ |
| 2a | CAN- or RS485- | 2c | CAN- or RS485- |
| 3a | LED red | 3c | LED red |
| 4a | LED green | 4c | LED green |
| 5a | Crate_Addr 0 | 5c | Crate_Addr 0 |
| 6a | Crate_Addr 1 | 6c | Crate_Addr 1 |
| 7a | Crate_Addr 2 | 7c | Crate_Addr 2 |
| 8a | Crate_Addr 3 | 8c | Crate_Addr 3 |
| 9a | Slot_Addr 0 | 9c | Slot_Addr 0 |
| 10a | Slot_Addr 1 | 10c | Slot_Addr 1 |
| 11a | Slot_Addr 2 | 11c | Slot_Addr 2 |
| 12a | Slot_Addr 3 | 12c | Slot_Addr 3 |
| 13a | GND | 13c | GND |
| 14a | GND | 14c | GND |
| 15a | +5V power supply | 15c | +5V power supply |
| 16a | +5V power supply | 16c | +5V power supply |

Table 3.4: TMCM-611 connector

<!-- image -->

| 17a | GND | 17c | GND |
| - | - | - | - |
| 18a | GND | 18c | GND |
| 19a | GND | 19c | GND |
| 20a | GND | 20c | GND |
| 21a | GND | 21c | GND |
| 22a | GND | 22c | GND |
| 23a | GND | 23c | GND |
| 24a | GND | 24c | GND |
| 25a | Power supply | 25c | Power supply |
| 26a | Power supply | 26c | Power supply |
| 27a | Power supply | 27c | Power supply |
| 28a | Power supply | 28c | Power supply |
| 29a | Power supply | 29c | Power supply |
| 30a | Power supply | 30c | Power supply |
| 31a | Power supply | 31c | Power supply |
| 32a | Power supply | 32c | Power supply |

## 4  Operational Ratings

The operational ratings shown below should be used as design values. In no case should the maximum values been exceeded during operation.

Table 4.1: Operational Ratings

| Symbol | Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| +24V DC | Supply voltage |  | +24 |  | V |
| +5V DC | On-board switching regulator output (nom.) |  | +5 |  | V |
| I 5Vmax | Max. current supplied by on-board switching regulator |  | 1.5 |  | A |
| T ENV | Operating temperature | -40 |  | +70 | °C |

## 5  Revision History

## 5.1 Document Revision

Table 8.1: Document Revision

| Version | Comment | Author | Description |
| - | - | - | - |
| 0.90 | 06-Feb-08 | GE | Initial Version |
| 1.00 | 15-Feb-08 | GE | Pictures added |

## 5.2 Hardware Revision

Table 8.2: Hardware Revision

| Version | Comment | Description |
| - | - | - |
| 1.00 | First prototype |  |
| 1.10 | Series version | Minor corrections, more powerful +5V DC switching regulator |

TMCM-611 6-Axis Controller / Driver for 19' rack 1.5A / 34V with encoder feedback

## 6  References

[TMCM-611]