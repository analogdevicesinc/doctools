<!-- lastmod 2020-01-14 -->
<!-- image -->

## EVAL-ADGM1304SDZ User Guide UG-1441

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADGM1304 0 Hz/DC to 14 GHz, Single-Pole, Four-Throw MEMS Switch with Integrated Driver

## FEATURES

Single, 3.3 V dc supply voltage Wide frequency range SMA connectors for RF signals SMB connectors for switch control signals

On-board calibration transmission line for analyzer calibration

## EVALUATION KIT CONTENTS

EVAL-ADGM1304SDZ evaluation board

## DOCUMENTS NEEDED

[ADGM1304 data sheet](https://www.analog.com/ADGM1304?doc=EVAL-ADGM1304SDZ-UG-1441.pdf)

## EQUIPMENT NEEDED

3.3 V dc power supply

PC with Windows® operating system (any version) EVAL-SDP-CB1Z controller board USB cable, provided with EVAL-SDP-CB1Z board kit

Vector network analyzer

## GENERAL DESCRIPTION

This user guide describes the EV AL-ADGM1304SDZ evaluation board for the ADGM1304, a wideband, single-pole, four-throw (SP4T), microelectromechanical systems (MEMS) switch, and a control chip that are copackaged in a compact, 24-lead, 5 mm × 4 mm × 0.95 mm, lead frame chip scale package (LFCSP). The SP4T switch uses Analog Devices, Inc., MEMS switch technology and provides optimal bandwidth performance, power handling capability, and linearity for radio frequency (RF) applications. The control chip generates the high voltage signals required by the MEMS switch and allows the user to control operation through a flexible, complementary metal-oxide semiconductor (CMOS)compliant or low voltage transistor to transistor logic (LVTTL)-compliant parallel interface, as well as via a serial peripheral interface (SPI). Multiple ADGM1304 devices can be daisy-chained together to enable the configuration of multiple devices with a minimal amount of digital lines.

For the SPI interface, the evaluation board connects to the universal serial bus (USB) port of a PC via the system demonstration platform (SDP) board. The EVAL-SDP-CB1Z board (SDP-B controller board) is available for order on the Analog Devices website at www.analog.com/SDP-B.

The EVAL-ADGM1304SDZ comes fitted with connectors for RF and control signals, and links to allow the user to control the operation of the switch and evaluate the performance of the ADGM1304.

Consult the ADGM1304 data sheet in conjunction with this user guide when using this evaluation board.

## UG-1441

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Evaluation Kit Contents..................................................................... 1 |
| Documents Needed ........................................................................... 1 |
| Equipment Needed............................................................................ 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Evaluation Board Connection Diagram........................................ 3 |
| Evaluation Board Hardware............................................................ 4 |
| Power Supply................................................................................. 4 |
| RF Connectors.............................................................................. 4 |
| Switch Control Connectors......................................................... 4 |
| Evaluation Board Software for SPI Interface ................................ |

## REVISION HISTORY

1/2020-Revision 0: Initial Version

<!-- image -->

| Installing the Software..................................................................6 |
| - |
| Initial Setup....................................................................................6 |
| Block Diagram and Description......................................................8 |
| Memory Map.................................................................................9 |
| Measurement................................................................................... 10 |
| Network Analyzer Calibration Procedure .................................. 12 |
| Handling Guidelines ...................................................................... 13 |
| Evaluation Board Schematic and Artwork.................................. 14 |
| Ordering Information.................................................................... 19 |
| Bill of Materials........................................................................... 19 |

## EVALUATION BOARD CONNECTION DIAGRAM

Figure 1. EVAL-ADGM1304SDZ Connection Diagram

<!-- image -->

## EVALUATION BOARD HARDWARE

The ADGM1304 evaluation kit contains a fully fitted, printed circuit board (PCB).

The EVAL-ADGM1304SDZ evaluation board allows the user to connect RF signals to the MEMS switch. The user controls the switch operation using the on-board links or by applying the proper control signals to the appropriate connectors.

The EVAL-ADGM1304SDZ provides an additional transmission line to facilitate the calibration of the network analyzer to minimize the effects of the PCB tracks that connect the RF signals to the MEMS switch. This calibration process is described in the Network Analyzer Calibration Procedure section.

## POWER SUPPLY

To operate the EVAL-ADGM1304SDZ, the user must provide an external power supply connected to the power block, P5. The supply voltage is 3.3 V and must be positive with respect to the ground of the PCB. The ground of the PCB is marked as GND on the silkscreen (see Figure 17).

## RF CONNECTORS

The SubMiniature Version A (SMA) edge connectors on the EVAL-ADGM1304SDZ (RF1 to RF4 and RFC) connect to each switch in the ADGM1304 for performance evaluation. The RF5 and RF6 connectors connect to a transmission line to estimate the loss associated with the PCB (see the Evaluation Board Software for SPI Interface section). Table 1 describes the RF connectors to the ADGM1304.

Table 1. RF Connectors on the ADGM1304

| Connector | Description |
| - | - |
| RF1 | Port RF1 of the ADGM1304 |
| RF2 | Port RF2 of the ADGM1304 |
| RF3 | Port RF3 of the ADGM1304 |
| RF4 | Port RF4 of the ADGM1304 |
| RF5, RF6 | CALIBRATIONTHRU transmission lines used for calibration |
| RFC | CommonRF port of the ADGM1304 |

## SWITCH CONTROL CONNECTORS

The internal control IC, copackaged with the MEMS switch, generates the voltage required to drive the switch. The control IC generates a reference clock signal at 10 MHz. In normal operation, set the EXTD\_EN link to the INT position to allow the built in, 10 MHz oscillator to enable the internal driver IC voltage boost circuitry. Setting the EXTD\_EN link to the EXT position disables the internal 10 MHz oscillator and driver boost circuitry.

Disabling the internal oscillator eliminates the associated 10 MHz noise feedthrough from the switch. With the internal oscillator disabled, the VCP pin must be driven with 80 V dc from an external voltage supply. An external 80 V dc must be applied at the EXT\_VCP SubMiniature Version V (SMB) connector, located on the EVAL-ADGM1304SDZ. With the oscillator disabled, the switch can be controlled by parallel logic interface (as shown in Table 4) or via the SPI. With the internal oscillator disabled, the ADGM1304 only consumes a maximum supply current of 50 µA.

R10 to R16 are the place holder locations for the 10 MΩ shunt resistors, which can be placed on all RFx pins (RF1 to RF4, and RFC) to avoid floating nodes. For more details, see the ADGM1304 data sheet.

The ADGM1304 comes with a standard LVTTL parallel interface, consisting of four input pins (IN1 to IN4) controlled by the IN1 to IN4 links. See Table 4 for more details on the logic control when using the parallel interface.

The ADGM1304 also has an SPI interface that can be controlled by the P1 to P4 links. The SPI interface is enabled when the MODE link is at the SPI position. When the MODE link is at the PIN position, the parallel interface is enabled, as detailed in Table 2.

Table 2. Mode Link Position

| Position | Description |
| - | - |
| PIN (Default) SPI | Parallel interface is enabled. SPI interface is enabled, parallel interface is disabled. |

Table 3. EXTD\_EN Link Position

| Position | Reference Clock Setting |
| - | - |
| INT (Default) | Built in 10 MHzoscillator enable. |
| EXT | Disables the internal oscillator. |

## RFx to RFC Switch Control

The IN1 to IN4 input pins control the switch state and operation mode of the ADGM1304 in parallel interface mode. The EVALADGM1304SDZ allows the user to control these pins by using the IN1 to IN4 links and P1 to P4 links (see Table 4) or by applying external signals to the SMB connectors (IN1 to IN4, respectively) in parallel interface mode. To apply external digital signals via SMA connectors to the IN1 to IN4 links, headers must be removed so that IN1 to IN4 links are left floating.

<!-- image -->

## Table 4. P1 to P4 and IN1 to IN4 Link Settings for Parallel Interface

| Controlled RF Switch | RF Switch Status | LinkName | Link Position |
| - | - | - | - |
| RF1 to RFC | On Off | P1 IN1 P1 IN1 | D_IN1 On D_IN1 (default) Off (default) |
| RF2 to RFC | On Off | P2 IN2 P2 IN2 | D_IN2 On D_IN2 (default) Off (default) |
| RF3 to RFC | On Off | P3 IN3 P3 IN3 | D_IN3 On D_IN3 (default) Off (default) |
| RF4 to RFC | On Off | P4 IN4 P4 IN4 | D_IN4 On D_IN4 (default) Off (default) |

## EVALUATION BOARD SOFTWARE FOR SPI INTERFACE

## INSTALLING THE SOFTWARE

The EVAL-ADGM1304SDZ evaluation board uses the Analog Devices Analysis | Control | Evaluation (ACE) software. The ACE software is a desktop software application that allows the evaluation and control of multiple evaluation systems.

The ACE installer installs the necessary SDP drivers and .NET Framework 4 by default. Install the ACE software before connecting the SDP-B board. The ACE software, as well as installation and operation instructions, can be found on the Analog Devices website at www.analog.com/ace.

After the installation is finished, the EVAL-ADGM1304SDZ evaluation board plug-ins appear when opening the ACE software.

## INITIAL SETUP

To set up the evaluation board, take the following steps:

1. Change the position of P1, P2, P3, and P4 links to SDI, CS, SCLK, and SDO, respectively.
2. Change the position of IN1 to IN4 links to the OFF position.
3. Change the MODE link position from PIN to SPI and keep EXTD\_EN link position set at INT.
4. Connect the evaluation board to the SDP-B board and connect the SDP-B board to the computer via a USB cable.
5. Power the evaluation board as described in the Power Supply section.
6. Run the ACE software. The EVAL-ADGM1304SDZ board plug-ins appear in the attached hardware section of the Start tab (see Figure 2)
7. Double-click the evaluation board plug-in to open the evaluation board view, as shown in Figure 3.
8. The chip block diagram can be accessed by double-clicking the ADGM1304 chip (see Figure 3). This view provides a basic representation of functionality of the board. The main functions are labeled in Figure 4.

Table 5. SPI Interface Links Description

| Links | Position | Description |
| - | - | - |
| P1 | SDI | Serial data input pin |
| P2 | CS | Chip select pin |
| P3 | SCLK | Clock input pin |
| P4 | SDO | Serial data output pin |

<!-- image -->

Figure 2 EVAL-ADGM1304SDZ Plug-In Startup Window

<!-- image -->

17218-102

Figure 3. Evaluation Board View of the EVAL-ADGM1304SDZ

<!-- image -->

## [EVAL-ADGM1304SDZ User Guide](https://www.analog.com/EVAL-ADGM1304?doc=EVAL-ADGM1304SDZ-UG-1441.pdf)

Figure 4. Chip Block Diagram View for the ADGM1304

<!-- image -->

## BLOCK DIAGRAM AND DESCRIPTION

The EVAL-ADGM1304SDZ software is organized to appear similar to the functional block diagram shown in the ADGM1304 data sheet for simplified correlation of the functions on the EVALADGM1304SDZ board with the descriptions in the ADGM1304 data sheet. A full description of each block, register, and their respective settings is given in the ADGM1304 data sheet.

Some of the blocks and their functions are described in Table 6 as they pertain to the evaluation board. The full screen block diagram, shown in Figure 5, describes the functionality of each block.

All changes to the blocks correspond to the block diagram in the software. For example, if the internal register bit is enabled, it displays as enabled on the block diagram. Any bits or registers that are bold are modified values that have not been transferred to the evaluation board. After clicking Apply Changes , the data is transferred to the evaluation board.

<!-- image -->

## Table 6. Block Diagram Functions

Figure 5. EVAL-ADGM1304SDZ Block Diagram with Labels

| Label | Function |
| - | - |
| A | Click the switch symbol to open and close the RF1 to RFC switch. |
| B | Click the switch symbol to open and close the RF2 to RFC switch. |
| C | Click the switch symbol to open and close the RF3 to RFC switch. |
| D | Click the switch symbol to open and close the RF4 to RFC switch. |
| E | Click Apply Changes to apply all modified values to the EVAL-ADGM1304SDZ. |

<!-- image -->

## MEMORY MAP

17218-205

## MEMORY MAP

All registers are fully accessible from the ADGM1304 Memory Map tab, and can be edited at a bit level (see Figure 6). The bits in dark gray are read-only bits and cannot be accessed from the ACE software. All other bits are toggled. The Apply Changes button transfers data to the device. All changes made in this tab correspond to the block diagram.

Figure 6. ADGM1304 Memory Map

<!-- image -->

17218-206

## MEASUREMENT

Figure 1 shows the EVAL-ADGM1304SDZ evaluation board of the ADGM1304. Apply a VDD supply (VDD) to the EVALADGM1304SDZ to measure the performance of the switch. The links are set according to the switch under test (see Table 4). After selecting the desired channel and its state, a network analyzer can collect the switch performance data. Terminate the RF edge connectors of unused switch channels into 50 Ω loads to achieve the full performance of the channel under test.

To de-embed the PCB transmission line insertion loss from the entire switch insertion loss board measurement (RF1 to RFC path), the measurement S(2, 1) data must be divided by the |S(2, 1)| of the CALIBRATION THRU. Perform this de-embedding with the network analyzer at the time of the measurement, or after the measurement using individual measurement data files. Refer to the Network Analyzer Calibration Procedure section for more information.

The EVAL-ADGM1304SDZ comes with a calibration transmission line (CALIBRATION THRU) on the PCB to remove the insertion loss and phase offset of the PCB transmission lines that connect to the switch from the measurement. Figure 8 shows the calibration line and its insertion loss and return loss up to 16 GHz. The calibration line is exactly the same length as the distance from any one RFx connector to the switch pin, plus the distance from the RFC connector to the switch pin. Figure 7 illustrates the definition of the calibration line length. All RF traces connecting to the ADGM1304 are of equal length.

Use the network analyzer port extension function to de-embed the phase offset introduced by the PCB transmission lines. The port extension method uses time delay offset values to correct the phase. Enter the time delays into the port extension menu on the network analyzer that correspond to the phase offset introduced from an RF edge connector to the switch pin. Figure 7 shows an example of these phase offsets on a typical switch measurement, labeled as A and B. Both A and B are identical in length and can be calculated by measuring the time delay of the calibration line and dividing it by two.

Figure 7. Calibration Transmission Line Length (Equal to A + B)

<!-- image -->

Figure 8. EVAL-ADGM1304SDZ Evaluation Board Calibration Transmission Line Used for PCB Insertion Loss and Phase Offset Correction

<!-- image -->

## [EVAL-ADGM1304SDZ User Guide](https://www.analog.com/EVAL-ADGM1304?doc=EVAL-ADGM1304SDZ-UG-1441.pdf)

Figure 9 shows the ADGM1304 switch insertion loss (network analyzer two port S(2,1) measurement) measurement results that were de-embedded with respect to the PCB transmission line losses. The blue trace is the RF2 to RFC switch channel and the red trace is the RF1 to RFC switch channel. The dashed traces are the respective return loss traces. The performance of the RF2 switch is identical to the RF3 switch, and the performance of the RF1 switch is identical to the RF4 switch.

17218-004

Figure 9. ADGM1304 Insertion Loss Performance, PCB De-Embedded

<!-- image -->

Figure 10 shows the ADGM1304 switch off isolation performance measurement results for two channels. The blue trace is the RF2 to RFC switch channel, and the red trace is the RF1 to RFC switch channel. The performance of the RF2 switch is identical to the RF3 switch, and the performance of the RF1 switch is identical to the RF4 switch.

17218-005

Figure 10. ADGM1304 Off-Isolation Performance

<!-- image -->

## NETWORK ANALYZER CALIBRATION PROCEDURE

Use the following procedure in conjunction with the EV ALADGM1304SDZ evaluation board for two port measurements. Two port measurements require the user to have a set of manual calibration standards or an electric calibration type unit to perform a short, load, open, through (SLOT) calibration of the network analyzer. The maximum value of the network analyzer frequency sweep for the EV AL-ADGM1304SDZ PCB can be up to 16 GHz.

1. Perform a full, two-port standard SLOT calibration of the network analyzer.
2. Connect the CALIBRATION THRU calibration line (Connector RF5 and Connector RF6) to the analyzer and measure its insertion loss S(2, 1).
3. Save the measured data to the network analyzer memory for later use.
4. Configure the EVAL-ADGM1304SDZ links and power up the EVAL-ADGM1304SDZ with a 3.3 V dc power supply.
5. Connect the network analyzer to the desired MEMS switch RF connectors and apply the external control signals, if needed.
6. Measure the complete insertion loss of the EVALADGM1304SDZ. Include the insertion loss of the MEMS switch and test fixture (PCB transmission lines and RF connectors).
7. De-embed the PCB losses from the complete evaluation board measurement using the data saved at Step 3 and the measured data at Step 6. The extraction method is dependent on the network analyzer, so the user must consult the documentation of the network analyzer in use before performing the extraction. Typically, the divide function is used to divide the complete S(2, 1) measurement data by the CALIBRATION THRU line S(2, 1) data stored in memory.
8. Use the network analyzer port extension function to de-embed the phase offset introduced by the PCB transmission lines. The port extension method uses time delay offset values to correct for phase. Enter the time delay values into the port extension menu on the network analyzer for each RF edged connector to switch the pin path equal to the electrical length of the calibration line divided by two.

## HANDLING GUIDELINES

Adhere to the following handling guidelines when using the EVAL-ADGM1304SDZ:

- Always treat the ADGM1304 as a static sensitive device and observe normal handling precautions, including working only on static dissipative surfaces, wearing wrist straps, and using other electrostatic discharge (ESD) control devices.
- Take care when connecting signals. Hold the EVALADGM1304SDZ from the edges to avoid any damage to the device under test (DUT).
- Avoid connecting live signal sources to the EVALADGM1304SDZ. Ensure that outputs are switched off (preferably grounded) before connecting to the DUT. Ensure that all instrumentation shares a common chassis ground.

UG-1441

- Avoid running measurement instruments such as digital multimeters (DMMs) in autorange modes. Some instruments generate large transient compliance voltages when switching ranges.
- Use the highest practical range (lowest resolution) setting for resistance measurements to minimize compliance voltages.
- Physically handle the EV AL-ADGM1304SDZ with care.

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 11. Schematic of the EVAL-ADGM1304SDZ

<!-- image -->

17218-010

Figure 12. Schematic of the EVAL-ADGM1304SDZ Showing SDP Connector

<!-- image -->

17218-013

17218-014

Figure 14. EVAL-ADGM1304SDZ Component Side Ground Plane PCB Drawing (Layer 2)

<!-- image -->

17218-015

Figure 15. EVAL-ADGM1304SDZ Component Side Ground Plane PCB Drawing (Layer 3)

<!-- image -->

17218-016

Figure 16. EVAL-ADGM1304SDZ Component Side, Bottom Side PCB Drawing (Layer 4)

<!-- image -->

Figure 17. EVAL-ADGM1304SDZ Component Side Silkscreen PCB Drawing (Top)

<!-- image -->

~37.2 thou FR4

| Metal 1 | Finished Copper Plating: 1.5 oz (2.1 thou/53 µm) |
| - | - |
|  | Rogers RO4003C: 8 thou laminate, Er 3.38 starting copper weight 0.5 oz/0.5 oz |
| Metal 2 | Copper Weight: 1 oz (1.4 thou/35 µm) |

11963-012

Figure 18. EVAL-ADGM1304SDZ PCB Stack Up with Coplanar Waveguide with Ground (CPWG) Dimensions

| Metal 3 | Copper Weight: 1 oz (1.4 thou/35 µm) | Copper Weight: 1 oz (1.4 thou/35 µm) |
| - | - | - |
|  | Rogers RO4003C: 8 thou laminate, Er 3.38 starting copper weight 0.5 oz/0.5 oz | Rogers RO4003C: 8 thou laminate, Er 3.38 starting copper weight 0.5 oz/0.5 oz |
| CPWGRFtracewidth: | CPWGRFtracewidth: | 15thou |
| CPWGRFtracetogroundgap: | CPWGRFtracetogroundgap: | 12.2 thou |
| Final overall PCBthickness: | Final overall PCBthickness: | 62thou |
| Final copper plating thickness ontopandbottomlayers: | Final copper plating thickness ontopandbottomlayers: | 1.5 oz |

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 7.

| Quantity | Reference Designator | Description | Part Number | Manufacturer |
| - | - | - | - | - |
| 1 | C1 | 0.1 µF, 0603 package, 16 V, X7R, surface mount device (SMD) ceramic capacitor | MCB0603R104KCT | Multicomp Pro |
| 1 | C2 | 47 pF, 0603 package, 100 V, C0G/NP0 capacitor | 06031A470JAT2A | AVX Corporation |
| 7 | IN1 to IN4, EXT_EN, EXT_VCP, SPI/PIN | 50 ΩSMBconnector through holes | SMB1251B1-3GT30G-50 | Amphenol |
| 6 | (IN1) to (IN4), (EXTD_EN), MODE, P1 to P4 | 3-pin silicone headers and shorting links | M20-9990345 and M7566-05 | Harwin |
| 1 | P5 | 2-pin terminal block (5 mmpitch) | KRM 02 | Lumberg |
| 1 | J4 | FX8-120S-SV(21), 120-way connector, 0.6 mmpitch | FX8-120S-SV(21) | Hirose(HRS) |
| 6 | R1 to R6 | 10 kΩ (0603 package) SMDresistors | MC0063W0603110K | Multicomp |
| 2 | R7 to R8 | 100 kΩ (0603 package) SMDresistors | MC0063W06031100K | Multicomp Pro |
| 1 | R9 | Not populated | Not applicable | Not applicable |
| 7 | R10 to R16 | 10 MΩ(0201 package) SMDresistors, not populated | Not applicable | Not applicable |
| 9 | RF1 to RF6, RFC | 50 Ωside launch SMA connectors | 32K243-40ML5 | Rosenberger |
| 1 | U1 | 0 Hz/dc to 14 GHz, single-pole, four-throwMEMS switch with integrated driver | ADGM1304 | Analog Devices |
| 1 | U2 | 24LC32A-I/MS, 32 kΩ, I 2 C serial electronically erasable programmable read-only memory (EEPROM) | 24LC32A-I/MS | Microchip |
| 3 | Not applicable 1 | Wideband 50 Ωtermination SMA loads | PE6081 | Pasternack |

I 2 C refers to a communications protocol originally developed by Philips Semiconductors (now NXP Semiconductors).

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer  agrees  to  return  to  ADI  the  Evaluation  Board  at  that  time.  LIMITATION  OF  LIABILITY . THE  EVALUATION  BOARD  PROVIDED  HEREUNDER  IS  PROVIDED 'AS  IS'  AND  ADI  MAKES  NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2020  Analog Devices, Inc. All rights reserved. Trademarks and registered  trademarks are the property  of their respective owners. UG17218-0-1/20(0)

<!-- image -->