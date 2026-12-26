<!-- lastmod 2016-05-05 -->
<!-- image -->

## EVAL-1CH2CHSOICEBZ User Guide

UG-937

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Using the EVAL-1CH2CHSOICEBZ i Coupler Standard Data Isolator Evaluation Board

## FEATURES

Access to 2 data channels Multiple connection options Support for active probes Provisions for cable terminations Support for printed circuit board (PCB) edge mounted coaxial connectors Easy configuration

## SUPPORTED i Coupler DEVICES

Sample i Coupler digital isolators must be ordered separately; supported i Coupler devices are as follows:

[ADuM110N](http://www.analog.com/ADuM110N?doc=EVAL-1CH2CHSOICEBZ-UG-937.pdf)

[ADuM120N/ADuM121N](http://www.analog.com/ADuM121N?doc=EVAL-1CH2CHSOICEBZ-UG-937.pdf)

[ADuM210N](http://www.analog.com/ADuM210N?doc=EVAL-1CH2CHSOICEBZ-UG-937.pdf)

[ADuM225N/ADuM226N](http://www.analog.com/ADuM226N?doc=EVAL-1CH2CHSOICEBZ-UG-937.pdf)

[ADuM7240/ADuM7241](http://www.analog.com/ADuM7241?doc=EVAL-1CH2CHSOICEBZ-UG-937.pdf)

[ADuM1200/ADuM1201](http://www.analog.com/ADuM1201?doc=EVAL-1CH2CHSOICEBZ-UG-937.pdf)

[ADuM1210](http://www.analog.com/ADuM1210?doc=EVAL-1CH2CHSOICEBZ-UG-937.pdf)

[ADuM3200/ADuM3201](http://www.analog.com/ADuM3201?doc=EVAL-1CH2CHSOICEBZ-UG-937.pdf)

[ADuM3210/ADuM3211](http://www.analog.com/ADuM3211?doc=EVAL-1CH2CHSOICEBZ-UG-937.pdf)

[ADuM1280/ADuM1281](http://www.analog.com/ADuM1281?doc=EVAL-1CH2CHSOICEBZ-UG-937.pdf)

## GENERAL DESCRIPTION

The EVAL-1CH2CHSOICEBZ supports single- and dual-channel i Coupler® standard data isolators in 8-lead SOIC packages. The evaluation board provides a JEDEC standard, 8-lead SOIC\_N and 8-lead SOIC\_W pad layout. This layout supports signal distribution, loopback, and loads referenced to the VDDx or GNDx planes, as well as optimal bypass capacitance. Signal sources can be conducted to the board through header pins or through edge mounted SMA connectors (SMA connectors must be ordered separately). Screw terminal blocks on the board provide power connections. The board includes 0.2 inch header positions for compatibility with active probes (probe header pins must be ordered separately).

The evaluation board follows best PCB design practices for 4-layer boards, including a full power and ground plane on each side of the isolation barrier. No other electromagnetic interference (EMI) or noise mitigation design features are included on this board. In cases of high speed operation, or when ultralow emissions are required, refer to the AN-1109 Application Note for additional board layout techniques.

## PHOTOGRAPH OF THE EVALUATION BOARD

Figure 1.

<!-- image -->

14279-001

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Supported i Coupler Devices ........................................................... 1 |
| General Description......................................................................... 1 |
| Photograph of the Evaluation Board.............................................. 1 |
| Revision History ............................................................................... 2 |
| Evaluation Board Circuitry ............................................................. 3 |

PCB Evaluation Goals  .................................................................. 3

## REVISION HISTORY

4/16-Revision 0: Initial Version

| Connectors.....................................................................................3 |
| - |
| Input Power....................................................................................4 |
| Data Input/Output (I/O) Structures...........................................4 |
| Bypass Capacitance on the PCB..................................................4 |
| High Voltage Capability ...............................................................4 |
| Evaluation Board Schematics and Artwork...................................5 |

Bill of Materials  ..................................................................................8

## EVALUATION BOARD CIRCUITRY PCB EVALUATION GOALS

The EVAL-1CH2CHSOICEBZ board is intended to achieve the following goals:

-  Evaluate the full range of i Coupler data transfer functions.
-  Independently power each side of an i Coupler isolator.
-  Allow high differential voltage to be applied between the two sides of an i Coupler isolator. Note that this board is intended for evaluation of the components, but has not been safety certified for high voltage operation. If differential voltages above 60 V are applied, external safety measures appropriate for the voltage must be in place.
-  Allow easy connection to power supplies, data channels, and instrumentation.

The evaluation board comes installed with power terminals, bypass capacitors, and header pins. Note that the EVALADuM226N0EBZ is available with the ADuM226N0 device, which is installed on the EV AL-1CH2CHSOICEBZ evaluation board. All other compatible i Coupler digital isolators must be ordered and installed separately on the EV AL-1CH2CHSOICEBZ evaluation board.

The board is compatible with single- and dual-channel devices, such as the ADuM110N, ADuM120N/ADuM121N, ADuM210N, and ADuM225N/ADuM226N, as well as other 8-lead SOIC\_N and 8-lead SOIC\_W iCoupler devices that share the package and pin configuration examples shown in Figure 2, Figure 3, and Figure 4.

Figure 4. ADuM121N/ADuM226N Functional Block Diagram

<!-- image -->

## CONNECTORS

The PCB provides support for three types of interconnections:

-  SMA edge mounted connectors
-  Through hole signal ground pairs
-  Terminal blocks for power connections

With these three options, both temporary and permanent connections to the board can be made.

When coaxial connections are required, SMA connector positions are available for digital input/output signals and the VDD1/VDD2 power supplies. The SMA connector positions are unpopulated as shipped and must be ordered from a distributor separately. Figure 5 shows examples of installed SMA connectors; these connectors were chosen because they are not only low profile and provide excellent mechanical connections to the PCB, but also support 50 Ω coaxial cabling.

Figure 5. Optional Components

<!-- image -->

Power can be connected through the J1 and J2 terminal blocks or through the optional VDD1 and VDD2 SMA connectors. Signals can be routed in or out with the provided header pins or the optional SMA connectors. The pin spacing of each through-hole connector is 0.1 inch between the centers. There are additional signal test points with 0.2 inch spacing provided for active scope probes. These header pins must be added separately. The installed probe points are shown in Figure 5.

## INPUT POWER

Each side of an i Coupler standard data isolator requires its own offboard power source. On the silkscreen, the J1 and J2 screw terminals are marked 1 for VDDx and 2 for GNDx.

Divided power and ground planes are present on Layer 2 and Layer 3 of the PCB on each side of the isolation barrier. This configuration is shown in Figure 9 and Figure 10, respectively.

## DATA INPUT/OUTPUT (I/O) STRUCTURES

Each data channel has a variety of structures to help configure, load, and monitor both the input and output. Figure 6 shows an example of the routing from an external connection to the pin of the device under test (DUT). Each data channel has similar connections.

Starting at the external connection, the signal path is constructed in the following order (see Figure 6 for the locations of these components):

1. A pad layout for a PCB board edge mounted SMA connector.
2. Two 0805 pads are provided where 100 Ω resistors to ground can be installed. The combined resistance is 50 Ω to provide a termination for a standard coaxial cable.
3. A standard 0805 pad layout that allows the coaxial and termination structures to be connected to the rest of the signal path.
4. A 0603 pad layout between the signal path and VDDx for a pull-up resistor, if required.
5. A populated 2-pin header to provide a signal ground pair for use with clip leads or for temporarily shorting a channel to ground.
6. Groupings of three open through holes, consisting of a signal and two ground connections. These holes can be used for hardwiring signal wires into the PCB, installing a header to accept an active probe, or installing a 2-pin header to allow adjacent channels to temporarily be shorted together.
7. A 0805 pad layout between the signal and GNDx where a load capacitor or pull-down resistor can be installed.

Figure 5 shows many of the optional components installed, as well as how the jumpers can be used to temporarily connect channels. Figure 5 also shows a signal connected to the first channel SMA, which is then fanned out to the top three channels and monitored by an active scope probe.

## BYPASS CAPACITANCE ON THE PCB

Several positions and structures are provided to allow optimal bypass capacitance for the DUT on the evaluation board. Provisions are made for optional surface-mount bulk capacitors to be installed near the power connectors to compensate for long cables to the power supply. Bypass capacitors are installed near the i Coupler data isolator and consist of a 0.1 µF capacitor for each DUT VDDx pin on the top side of the board.

The PCB also implements a distributed capacitive bypass. This bypass consists of power and ground planes closely spaced on the inner layers of the PCB, which reduces noise and the transmission of EMI without using complex design features.

## HIGH VOLTAGE CAPABILITY

This PCB is designed in adherence with 2500 V basic insulation practices. High voltage testing beyond 2500 V is not recommended. Do not rely on the evaluation board for safety functions.

14279-006

Figure 6. Configuration and Monitoring Structures

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 7. EVAL-1CH2CHSOICEBZ Schematic

<!-- image -->

Figure 8. Top Level Signal Routing and Assembly (Layer 1)

<!-- image -->

Figure 9. GND1 and GND2 Planes (Layer 2)

<!-- image -->

Figure 10. VDD1 and VDD2 Power Plane (Layer 3)

<!-- image -->

## BILL OF MATERIALS

Table 1.

| Qty | Reference Designator | Description | Manufacturer/Part Number |
| - | - | - | - |
| 1 | U1 | DUT | Analog Devices, Inc./ADuM226N0BRIZ 1 |
| 2 | C3, C6 | 0805, 10 µF capacitor, CER monolithic | Not applicable |
| 2 | C4, C5 | 0805, 0.1 µF capacitor, chip X7R | Not applicable |
| 2 | J1, J2 | PCB screw terminal | Multicomp/MC000044 |
| 4 | P1, P4, P8, P11 | 2-pin header, 100 mil spacing | Not applicable |
| 6 | A1, A2, B1, B2,VDD1,VDD2 | SMA edge connector (not installed) | Johnson/142-0701-851 |
| 6 | P5 to P7, P9, P10, P12 | 2-pin header, 200 mil spacing (not installed) | Not applicable |
| 4 | C1, C2, C7, C8 | 0603 signal load (not installed) | Not applicable |
| 8 | R1 to R4, R17 to R20 | 0805, 100 Ωresistors (not installed) | Not applicable |
| 12 | R5 to R16 | 0805, 0 Ωresistors (not installed) | Not applicable |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer  agrees  to  return  to  ADI  the  Evaluation  Board  at  that  time.  LIMITATION  OF  LIABILITY . THE  EVALUATION  BOARD  PROVIDED  HEREUNDER  IS  PROVIDED 'AS  IS'  AND  ADI  MAKES  NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2016  Analog Devices, Inc. All rights reserved. Trademarks and registered  trademarks are the property  of their respective owners. UG14279-0-4/16(0)

<!-- image -->