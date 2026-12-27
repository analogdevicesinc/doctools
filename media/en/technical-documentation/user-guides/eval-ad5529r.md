<!-- lastmod 2026-05-07 -->
<!-- image -->

## Evaluating the AD5529R, 16-Channel, 16-Bit, High-Voltage Output DAC

## FEATURES

- Fully-featured evaluation board for the AD5529R
- PC control in conjunction with the SDP-K1 controller board through Analysis | Control | Evaluation (ACE) Software
- On-board power solution can generate all power rails from a single external bench supply
- Various link options for configurable or external DAC output supplies
- On-board optional ADR4540 precision reference
- On-board optional Pmod ™  interface

## EVALUATION KIT CONTENTS

- EVAL-AD5529R-ARDZ evaluation board

## DOCUMENTS NEEDED

- AD5529R data sheet

## HARDWARE NEEDED

- SDP-K1 controller board (must be purchased separately)
- Bench DC power supply (with 6V to 12V, 1A ratings)
- PC running Windows ®  10 operating system or higher

## SOFTWARE NEEDED

- ACE Software available to download from the Analog Devices, Inc. website

## GENERAL DESCRIPTION

This user guide explains the operation of the EVAL-AD5529RARDZ evaluation board for the AD5529R, 16-channel, 16-bit, highvoltage output DAC (digital -to -analog converter).

The EVAL-AD5529R-ARDZ includes a full power system that generates all necessary power rails, which require only one external bench supply for operation. The power tree generates two sets of DAC output voltage rails, which allow half the DAC channels to operate under one configuration, and the other half under another. The voltages for each bank can be configured to preset values by jumper configuration. It is also possible to provide the voltage for the DAC outputs externally.

The EVAL-AD5529R-ARDZ includes an optional ultra-low noise, high-accuracy ADR4540 4.096V voltage reference, disabled by default, that can be enabled for use instead of the internal AD5529R on-chip reference.

The EVAL-AD5529R-ARDZ evaluation board is intended for use along with the SDP-K1 controller board. This arrangement facilitates quick evaluation through the ACE Software. Alternatively, a Pmod connector is available to interface with the AD5529R, which allows the creation of custom hardware and software solutions to control and evaluate the AD5529R.

Full specifications on the AD5529R are available in the AD5529R data sheet available from Analog Devices, Inc., and must be consulted with this user guide when using the EVAL-AD5529R-ARDZ evaluation board.

For the current schematics, printed circuit board (PCB) layouts, and bill of material (BOM), refer to the EVAL-AD5529R-ARDZ product page.

## TABLE OF CONTENTS

| Features................................................................ 1 | Power Supplies.................................................. 4 |
| - | - |
| Evaluation Kit Contents......................................... 1 | On-Board DAC Output Voltage Rails................. 4 |
| Documents Needed...............................................1 | External Voltage Rails Option.............................6 |
| Hardware Needed................................................. 1 | On-Board Reference..........................................9 |
| Software Needed...................................................1 | Monitor Multiplexer.............................................9 |
| General Description...............................................1 | On-Board Connectors........................................ 9 |
| EVAL-AD5529R-ARDZ Evaluation Board | Evaluation Board Software Support.................... 12 |
| Photograph..........................................................3 | Evaluation Board Schematics and Artwork......... 13 |
| Evaluation Board Hardware...................................4 | Ordering Information............................................16 |
| Unboxing Hardware and Quick Setup................4 | Bill of Materials.................................................17 |
| REVISION HISTORY |  |
| 12/2026-Rev. 0 to Rev. A | 12/2026-Rev. 0 to Rev. A |
| Added Evaluation Board Schematics and Artwork Section and Figure 10 to Figure 16; Renumbered Sequentially ................................................................................................................................................ 13 | Added Evaluation Board Schematics and Artwork Section and Figure 10 to Figure 16; Renumbered Sequentially ................................................................................................................................................ 13 |
| Added Ordering Information Section..............................................................................................................16 | Added Ordering Information Section..............................................................................................................16 |
| Added Bill of Materials Section and Table 9; Renumbered Sequentially.......................................................17 | Added Bill of Materials Section and Table 9; Renumbered Sequentially.......................................................17 |
| 3/2026-Revision 0: Initial Version | 3/2026-Revision 0: Initial Version |

## EVAL-AD5529R-ARDZ EVALUATION BOARD PHOTOGRAPH

Figure 1. EVAL-AD5529R-ARDZ Evaluation Board Photograph

<!-- image -->

## EVALUATION BOARD HARDWARE

## UNBOXING HARDWARE AND QUICK SETUP

For a quick evaluation of the board, do the following steps:

1. Check that all the jumpers are placed by default, as shown in Table 4.
2. Plug the EVAL-AD5529R-ARDZ evaluation board onto the SDP-K1 controller board.
3. Connect a power supply set to a voltage between 6V to 12V and capable of providing 1A to the screw connector P10 of the EVAL-AD5529R-ARDZ evaluation board.
4. Connect the SDP-K1 board to the PC with a USB-C cable.
5. Install and run the ACE Software (see the Evaluation Board Software Support section).

## POWER SUPPLIES

The main power input to the EVAL-AD5529R-ARDZ evaluation board is the P10 screw connector. An external bench supply with a voltage set between 6V and 12V, and capability to provide 1A must be used to supply this connector. The power tree that spans this input is shown in Figure 2 with the voltages generated in the default configuration (note that defaults are different for the DAC0 to DAC7 bank and the DAC8 to DAC15 bank).

Figure 2. Evaluation Board Power Tree, Default Voltage Settings

<!-- image -->

The 5V (U8) and 1.8V (U9) rails are fixed. The switched and LDO regulators whose function is to generate the positive and negative supply rails for the DAC outputs (U2, U10, U3, U5, U11, U12) can have their output voltages changed by jumper settings. Jumper configuration permits values for the DAC output positive rails of +20.5V, +15.5V, +10.5V or +5.5V, and values of -15.5V, -10.5V, -5.5V, or 0V for the negative rails. For jumper configuration needed to produce these voltages, see the On-Board DAC Output Voltage Rails section.

## ON-BOARD DAC OUTPUT VOLTAGE RAILS

By default, the EVAL-AD5529R-ARDZ evaluation board jumper setting configuration from factory results in the DAC output voltage rails, as shown in Figure 2. To use this default setting, no action is required and the steps described in Unboxing Hardware and Quick Setup section can be directly followed. Table 1 details the default jumper positions and resulting voltages.

Table 1. DAC Output Voltage Rails Default Configuration

| Devic e | Default Output Voltage | Jumper Name | Default Jumper Position |
| - | - | - | - |
| U2 | SW1 output: +21.5V SW2 output: disabled | SW1 output: P11 SW2 output: P13, | P11: 1-2. P13: not inserted, |
| U3 | +20.5V | P12 | 1-2. |
| U5 | 0V | P14, JP13 | P14: not inserted, JP13: position B (rail grounded). |
| U10 | SW1 output: +16.5V | SW1 output: P15 | P15: 3-4. |
|  | SW2 output: -16.5V | SW2 output: P16 | P16: 1-2. |
| U11 | +15.5V | P17 | 3-4. |
| U12 | -15.5V | P18 | 1-2. |

To change the supply voltage of the DAC output stages to values different to the default ones, jumper adjustments have to be made both at the first switching voltage conversion stage (regulators U2 for DAC0 to DAC7, and U10 for DAC8 to DAC15) and at the final linear regulation stage (U3 and U5 for DAC0 to DAC7, and U11 and U12 for DAC8 to DAC15). All jumper adjustments must be applied with the board powered off.

The linear regulators directly generate the voltage level supplied to the DAC output stages, use Table 2 to select the required supply level for each DAC output bank and make the corresponding jumper adjustments. The switched regulators (U2, U10) must be configured in correspondence to the selected values for the linear regulators, with voltage levels 1V above/below the DAC output rail for positive/negative rails respectively. For the jumper settings needed, see Table 3.

As shown in Table 2 and Table 3, it is possible to generate custom voltages for the supply rails different to the provided presets. This is done by populating the indicated resistors on the evaluation board. To calculate the necessary resistor values, refer to the EVAL-AD5529R-ARDZ evaluation board schematic with the data sheets of the involved regulator ICs.

## EVALUATION BOARD HARDWARE

Table 2. Jumper Settings for DAC Output Rail Linear Voltage Regulators (U3, U5, U11, U12)

| Affected DAC Output Channels | Device and Rail | DAC Output Rail Voltage Setting | Jumper Position |
| - | - | - | - |
| DAC0 to DAC7 | U3, positive rail | +20.5V +15.5V +10.5V +5.5V Custom | P12: 1-2 (default). P12: 3-4. P12: 5-6. P12: 7-8. P12: no jumper. Populate R112 with calculated value. |
| DAC0 to DAC7 | U5, negative rail | -15.5V -10.5V -5.5V 0V Custom | P14: 1-2. P14: 3-4. P14: 5-6. JP13: position B (rail grounded) (default). P14: do not care (U5 not driving rail). P14: no jumper. Populate R120 with calculated value. |
| DAC8 to DAC15 | U11, positive rail | +20.5V +15.5V +10.5V +5.5V Custom | P17: 1-2. P17: 3-4 (default). P17: 5-6. P17: 7-8. R124. |
| DAC8 to DAC15 | U12, negative rail | -15.5V -10.5V -5.5V 0V Custom | P18: 1-2 (default). P18: 3-4. P18: 5-6. JP13: position B (rail grounded). P18: do not care (U12 not driving rail). P18: no jumper. Populate R126 with calculated value. |

Table 3. Jumper Settings for Switched Regulators (U2, U10)

| Affected DAC Output Channels | Device and Output | Output Voltage | Jumper Position |
| - | - | - | - |
| DAC0 to DAC7 | U2, SW1 (positive) | +21.5V +16.5V +11.5V +6.5V Custom | P11: 1-2 (default). P11: 3-4. P11: 5-6. P11: 7-8. P14: no jumper. Populate R110 with calculated value. |
| DAC0 to DAC7 | U2, SW2 (negative) | -16.5V -11.5V -6.5V Disable Custom | P13: 1-2. P13: 3-4. P13: 5-6. JP11: open (default). P13: no jumper. Populate R118 with calculated value. |
| DAC8 to DAC15 | U10, SW1 (positive) | +21.5V +16.5V +11.5V +6.5V Custom | P15: 1-2. P15: 3-4 (default). P15: 5-6. P15: 7-8. P15: no jumper. Populate R116 with calculated value. |
| DAC8 to DAC15 | U10, SW2 (negative) | -16.5V -11.5V -6.5V | P16: 1-2 (default). P16: 3-4. P16: 5-6. |

## EVALUATION BOARD HARDWARE

Table 3. Jumper Settings for Switched Regulators (U2, U10) (Continued)

| Affected DAC Output Channels | Device and Output | Output Voltage | Jumper Position |
| - | - | - | - |
|  |  | Disable Custom | JP12: open. P16: no jumper. Populate R122 with calculated value. |

## EXTERNAL VOLTAGE RAILS OPTION

It is possible to bypass the on-board generated voltage rails and supply them externally. This requires adjustment of jumper links, as shown in Table 4 according to the External Supply configuration. The External Supply configuration facilitates direct external driving of the AD5529R DAC output supply pins (VDD\_HV0/1/2/3, VSS\_HV0/1/2/3) as well as the main 5V supply rail (VDD\_5V) and the logic interface supply (VDD\_IO). For the full link options, see Table 5.

For the DAC output supply rails, note that by default the positive supply pins are shorted as follows on the evaluation board: VDD\_HV0 is connected to VDD\_HV1, and VDD\_HV2 is connected to VDD\_HV3. Similarly, for the negative supply pins, VSS\_HV0 is connected to VSS\_HV1, and VSS\_HV2 is connected to VSS\_HV3. This arrangement results in two possible supply configurations, one for DAC0 to DAC7, and another for DAC8 to DAC15. It is possible to remove the shorting resistors to have up to four different supply configurations (externally provided), do the following steps:

1. Remove R121 to disconnect VDD\_HV0 from VDD\_HV1.
2. Remove R123 to disconnect VDD\_HV2 from VDD\_HV3.
3. Remove R109 to disconnect VSS\_HV0 from VSS\_HV1.
4. Remove R111 to disconnect VSS\_HV2 from VSS\_HV3.

Removal of the resistors above allow to use the maximum of four different output voltage rail configurations (one for each set of four DAC outputs).

Table 4. Quick Start Link Configuration for Power Solution and External Supply

| Supply Rail | Link | Link Position for On-Board Power Solution (Default) | Link Position for External Supply |
| - | - | - | - |
| VDD_5V | JP1 | A | B |
| VDD_IO | JP2 | A | B |
| VSS_HV0/1 | JP3 | A | B |
| VDD_HV0/1 | JP5 | A | B |
| VSS_HV2/3 | JP7 | A | B |
| VDD_HV2/3 | JP9 | A | B |

## EVALUATION BOARD HARDWARE

Figure 3. Jumper and Link Options for EVAL-AD5529R-ARDZ Evaluation Board Power Rails

<!-- image -->

Table 5. Jumper and Link Options Full Description

| Jumper/Link | Description | Positions |
| - | - | - |
| JP1 | VDD (5V) rail selection between on-board or external. | A (default): on-board. Source U15, U9, and AD5529R VDD_5V pin from U8. B: external. Source AD5529R VDD for terminal P8, Pin 1. |
| JP2 | VDD_IO rail selection between on-board or external. | A (default): on-board. Source AD5529R VDD_IO pin from U9. B: external. Source AD5529R VDD_IO from terminal P8, Pin 4. |
| JP3 | VSS_HV0 and VSS_HV1 rails selection between on-board or external. | A (default): on-board. Source AD5529R VSS_HV0/HV1 from the signal selected in JP13 (U5 or ground, see JP13). B: external. Source AD5529R VSS_HV0/HV1 from terminal P9, Pin 2 and Pin 5. |
| JP5 | VDD_HV0 and VDD_HV1 rails selection between on-board or external. | A (default): on-board. Source AD5529R VDD_HV0/HV1 from U3 (see P12). B: external. Source AD5529R VDD_HV0/HV1 from terminal P9, Pin 4 and Pin 6. |
| JP7 | VSS_HV0 and VSS_HV1 rails selection between on-board or external. | A (default): on-board. Source AD5529R VSS_HV2/HV3 from the signal selected in JP14 (U12 or ground, see JP14). B: external. Source AD5529R VSS_HV2/HV3 for terminal P7, Pin 2 and Pin 5. |
| JP9 | VDD_HV0 and VDD_HV1 rails selection between on-board or external. | A (default): on-board. Source AD5529R VDD_HV2/HV3 from U11 (see P17). B: external. Source AD5529R VDD_HV2/HV3 for terminal P7, Pin 4 and Pin 6. |
| JP11 | Enables or disables the negative output of switched regulator U2. | Removed (default): output disabled. Inserted: output enabled. |
| JP12 | Enables or disables the negative output of switched regulator U10. | Removed (default): output disabled. Inserted: output enabled. |
| JP13 | On-board VSS_HV0 and VSS_HV1 rail generation selection between U5 or ground. | A (default): U5 linear regulator (see P14 for voltage). B: GND. |
| JP14 | On-board VSS_HV2 and VSS_HV3 rail generation selection between U12 or ground. | A (default): U5 linear regulator (see P17 for voltage). B: GND. |
| P3 | On-board ADR4540 reference connection to AD5529R: connect or disconnect. | Inserted: connect, U15 driving AD5529R REF pin. Removed (default): disconnect. Internal AD5529R reference used. |
| P11 | Voltage setting for U2 switching regulator positive output (SW1). | 1-2 (default): +21.5V. |

<!-- image -->

## EVALUATION BOARD HARDWARE

Table 5. Jumper and Link Options Full Description (Continued)

| Jumper/Link | Description | Positions |
| - | - | - |
|  |  | 3-4: +16.5V. 5-6: +11.5V. 7-8: +6.5V. |
| P12 | Voltage setting for U3 linear regulator. | 1-2 (default): +20.5V. 3-4: +15.5V. 5-6: +10.5V. 7-8: +5.5V. |
| P13 | Voltage setting for U2 switching regulator negative output (SW2). | Removed by default. 1-2: -16.5V. 3-4: -11.5V. 5-6: -6.5V. |
| P14 | Voltage setting for U5 linear regulator. | Removed by default. 1-2: -15.5V. 3-4: -10.5V. 5-6: -5.5V. |
| P15 | Voltage setting for U10 switching regulator positive output (SW1). | 1-2 (default): +21.5V. 3-4: +16.5V. 5-6: +11.5V. 7-8: +6.5V. |
| P16 | Voltage setting for U10 switching regulator positive output (SW1). | 1-2 (default): -16.5V. 3-4: -11.5V. 5-6: -6.5V. |
| P17 | Voltage setting for U11 linear regulator. | 1-2 (default): +20.5V. 3-4: +15.5V. 5-6: +10.5V. 7-8: +5.5V. |
| P18 | Voltage setting for U12 linear regulator. | 1-2 (default): -15.5V. 3-4: -10.5V. 5-6: -5.5V. |

## EVALUATION BOARD HARDWARE

## ON-BOARD REFERENCE

The EVAL-AD5529R-ARDZ evaluation board contains an ADR4540 ultra-low noise, high-accuracy 4.096V voltage reference (U15), which by default is not connected to the AD5529R REF pin. To make use of this on-board reference, insert P3 and disable the AD5529R internal reference by writing the appropriate value in the Reference Source Select Register (for more details, refer to the AD5529R data sheet).

## MONITOR MULTIPLEXER

The AD5529R features a buffered monitor multiplexer that enables the user to monitor signals including DAC output voltages, DAC output currents, and chip temperature measurements by the MUXOUT pin. The AD5529R MUXOUT pin is routed to the A0 pin (connector P1) in the Arduino header for easy access. For a detailed explanation of the monitor multiplexer functionality, refer to the AD5529R data sheet.

## ON-BOARD CONNECTORS

Table 6 shows the functionality of all connectors present on the EVAL-AD5529R-ARDZ evaluation board.

Table 6. On-Board Connector Description

| Connector Identifier | Description |
| - | - |
| P1, P2, P4, P5 | These four connectors form the Arduino header. For more details, see the Arduino Connector section. |
| P6 | Provides access to all DAC outputs (DAC0 to DAC15). |
| P7 | Allows externally supplying the VDD_HV2/HV3 and VSS_HV2/HV3 pins of the AD5529R. |
| P8 | Allows externally supplying the VDD_5V, VREF and VDD_IO pins of the AD5529R. |
| P9 | Allows externally supplying the VDD_HV0/HV1 and VSS_HV0/HV1 pins of the AD5529R. |
| P10 | Main power input to the board, must be supplied with a fixed voltage between 6V to 12V (1A maximum current draw). |
| P19 | Digilent Pmod compatible digital interface pin header connector. Optional use for custom interfacing with AD5529R. For more details, see the Pmod Connector section. |
| J1, J2, J3, J4, J5, J6, J7, and J8 | Alternative access to DAC0, DAC3, DAC4, DAC7, DAC8, DAC11, DAC12, and DAC15 outputs. Not populated by default. |
| J9 | Allows external access to the AD5529R TG0 (Toggle0) pin. |
| J10 | Allows external access to the AD5529R REF (Reference) pin. Not populated by default. |

## Arduino Connector

The EVAL-AD5529R-ARDZ evaluation board digital interface signals are transmitted by the controller board by the Arduino header, formed by connectors P1, P2, P4, and P5. The interface includes SPI bus lines for reading and writing data, and several GPIOs with multiple functions. Table 7 shows the digital signal names, functions, and digital header pin assignments.

## EVALUATION BOARD HARDWARE

Table 7. Arduino Header Connections

| Signal Name | Function | Header Pin | Arduino Pin Name | Pull-Up |
| - | - | - | - | - |
| ARD_SPI_CS | SPI chip-select. | P4 Pin 3 | 10/PWM/CSB | 10kΩ (R1) |
| SDI | SPI serial data in (MOSI). | P4 Pin 4 | 11/PWM/MOSI |  |
| SDO | SPI serial data out (MISO). | P4 Pin 5 | 12/MISO | 10kΩ (R119) |
| SCLK | SPI serial clock. | P4 Pin 6 | 13/SCK |  |
| SDA | I 2 C serial data. Used to read board ID data from the EEPROM. | P4 Pin 9 | SDA | 2.1kΩ (R142) |
| SCL | I 2 C serial clock. Used to read board ID data from the EEPROM. | P4 Pin 10 | SCL | 2.1kΩ (R141) |
| ARD_TG0 | This pin has several functionalities, it can act as LDAC for an asynchronous load, as the clock for the DCK dither or as a toggle pin TGP0. | P4 Pin 2 | 9/PWM |  |
| ARD_RESET | Active Low Device Reset. Asserting this pin low resets the device to its default configuration. | P4 Pin 1 | 8 | 1kΩ (R32) |
| ARD_CLEAR | Active Low. A logic low at this level-triggered input clears the device to the defaults values. | P5 Pin 8 | 7 | 10kΩ (R33) |
| ARD_TG1 | This pin has several functionalities, it can act as LDAC for an asynchronous load, as the clock for the DCK dither or as a toggle pin TGP1. | P5 Pin 7 | 6/PWM |  |
| ARD_TG2 | This pin has several functionalities, it can act as LDAC for an asynchronous load, as the clock for the DCK dither or as a toggle pin TGP2. | P5 Pin 6 | 5/PWM |  |
| ALARM | The AD5529R active low, open collector ALARM output pin is made available for monitoring via this pin. | P5 Pin 5 | 4 |  |
| ARD_TG3 | This pin has several functionalities, it can act as LDAC for an asynchronous load, as the clock for the DCK dither or as a toggle pin TGP3. | P5 Pin 4 | 3/PWM |  |
| ARD_MUX | An external analog-to-digital converter (ADC) reads voltages on this pin for diagnostic purposes. | P1 Pin 1 | A0 |  |

## EVALUATION BOARD HARDWARE

## Pmod Connector

A 12-pin, Digilent Pmod compatible connector (P19) is available on the EVAL-AD5529R-ARDZ evaluation board and can be optionally used for custom interfacing with AD5529R. Figure 4 lists the signal assignment to the connector pins, which corresponds to a Pmod Interface Type 2A (expanded SPI) according to the Pmod 1.3.1 Interface Specification from Digilent.

Figure 4. Pmod Connector Pinout

<!-- image -->

Table 8. Pmod Connector (P19) Signal Assignment

| Pin Number | Mnemonic |
| - | - |
| 1 | CS |
| 2 | SDI |
| 3 | SDO |
| 4 | SCLK |
| 5 | GND |
| 6 | IOVDD |
| 7 | ALARM |
| 8 | RESET |
| 9 | TG0 |
| 10 | CLEAR |
| 11 | GND |
| 12 | IOVDD |

## EVALUATION BOARD SOFTWARE SUPPORT

The ACE Software is a desktop software application that provides a plug-and-play evaluation experience for multiple evaluation systems from across the Analog Devices, Inc., product portfolio. An SDP-K1 controller board (which must be purchased separately) is necessary to control the EVAL-AD5529R-ARDZ evaluation board through ACE.

For ACE installation and documentation instructions, go to the ACE Software web page. The first time that ACE runs with the SDP-K1 controller board connected with the EVAL-AD5529R-ARDZ evaluation board attached and powered, a prompt may appear informing about a required firmware update, as shown in Figure 5. If this is the case, press OK to accept the update.

Figure 5. SDP-K1 Firmware Update ACE Prompt

<!-- image -->

After the SDP-K1 firmware is updated, ACE can autodetect a connected EVAL-AD5529R-ARDZ evaluation board, and prompts for installation of the specific plug-in required to control this board (see Figure 6).

900

Figure 6. Plug-In Install ACE Prompt

<!-- image -->

Accepting this prompt takes the user to the Plug-In Manager menu. As shown in Figure 7, the Board.AD5529R plug-in appears in the Available Packages section by the search box, and to install it, click the Install Selected button.

Figure 7. Plug-In Installation

<!-- image -->

With the plug-in installed, then to run the plug-in, double-click the detected EVAL-AD5529R-ARDZ board icon (see Figure 8).

Figure 8. Autodetected EVAL-AD5529R-ARDZ Evaluation Board

<!-- image -->

With the plug-in opens, then to open the Chip View and access all attributes and functionality, double-click the AD5529R icon, as shown in Figure 9.

Figure 9. AD5529R ACE Plug-In

<!-- image -->

For an additional documentation for controlling the EVAL-AD5529RARDZ evaluation board, see within the plug-in.

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 10. EVAL-AD5529R-ARDZ Power Circuitry

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 11. EVAL-AD5529R-ARDZ Main Circuitry

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 12. EVAL-AD5529R-ARDZ Digital Circuitry

<!-- image -->

## ORDERING INFORMATION

<!-- image -->

Figure 13. EVAL-AD5529R-ARDZ Top Side Component Placement

<!-- image -->

Figure 14. EVAL-AD5529R-ARDZ Top Side Routing

Figure 15. EVAL-AD5529R-ARDZ Bottom Side Component Placement

<!-- image -->

Figure 16. EVAL-AD5529R-ARDZ Bottom Side Routing

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 9. Bill of Materials

| Quantity | Reference Designator | Description | Supplier |
| - | - | - | - |
| 1 | C1 | Ceramic capacitor, 0.1µF, 16V, 10%, X7R, 0402, AEC-Q200 | Generic |
| 9 | C10, C14, C15, C16, C19, C20, C57, C58, and C85 | Ceramic capacitor, 0.1µF, 50V, 10%, X7R, 0402 | Generic |
| 4 | C9, C11, C33, and C40 | Ceramic capacitor, 2.2μF, 25V, 20%, X5R, 0402 | Generic |
| 18 | C2, C3, C4, C12, C13, C18, C21, C23, C24, C25, C34, C35, C41, C42, C44, C45, C47, and C48 | Ceramic capacitor, 10μF, 35V, 10%, X5R, 0805 | Generic |
| 7 | C17, C22, C26, C28, C29, C43, and C56 | Ceramic capacitor, 4.7μF, 35V, 10%, X5R, 0603 | Generic |
| 4 | C27, C49, C51, and C52 | Ceramic capacitor, 100nF, 25V, X7R, 0402 | Generic |
| 3 | C30, C31, C46 | Ceramic capacitor, 2700pF, 50V, 5%, X7R, 0402 | Generic |
| 2 | C5 and ,C36 | Ceramic capacitor, 2200pF, 25V, 10%, X7R, 0402 | Generic |
| 2 | C6,C37 | Ceramic capacitor, 22nF, 50V, 5%, X7R, 0603 | Generic |
| 1 | C54 | Ceramic capacitor, 10μF, 35V, 10%, X7R, 1206 | Generic |
| 3 | C55, C69, and C71 | Ceramic capacitor, 10μF, 35V, 10%, X7R, 1206 | Generic |
| 3 | C59, C70, and C72 | Ceramic capacitor, 1μF, 16V, 10%, X7R, 0603, AEC-Q200 | Generic |
| 9 | C60, C65, C66, C67, C68, C81, C82, C83, and C84 | Ceramic capacitor, 0.1μF, 50V, 10%, X7R, 0402, AEC-Q200 | Generic |
| 8 | C61, C62, C63, C64, C77, C78, C79, and C80 | Ceramic capacitor, 10μF, 50V, 10%, X7R, 1206 | Generic |
| 1 | C86 | Ceramic capacitor, 1μF, 6.3V, 10%, X7R, 0402 | Generic |
| 4 | D1, D2, D3, and D4 | Dio Schottky, 40V, 0.5A, AEC-Q101, SOD323 | Generic |
| 1 | E1 | Inductor ferrite bead, 0.150Ω, max DCR, 1A | Generic |
| 1 | J9 | Connector-printed circuit board (PCB), straight subminature version A (SMA) PCB, die cast | Generic |
| 8 | JP1, JP2, JP3, JP5, JP7, JP9, JP13, and JP14 | Connector-PCB, 3-position, unshrouded male header, single row, 2.54mm pitch, 3mm solder tail | Generic |
| 2 | JP11 and ,JP12 | Connector-PCB, jumper, straight, male 2P, 1X, M020779 | Generic |
| 2 | L1 and ,L3 | Inductor, shielded power, 0.034Ω, DCR, 6.6A, AEC-Q200 | Generic |
| 2 | L2 and ,L4 | Inductor, shielded power, wirewound, 10μH, 20%, 1MHz, 5A, 0.0505Ω, DCR, 1515, AEC-Q200 | Generic |
| 1 | P1 | Connector-PCB, receptacle 25mil square post, 2.54mm pitch | Generic |
| 1 | P10 | Connector-PCB, 2-position, terminal block, 5mm pitch | Generic |
| 5 | P11, P12, P15, P17, and P20 | Connector-PCB, 8-position, unshrouded male header, 0.635mm square post, double row, 5.84mm mating post, 2.54mm solder tail, 2.54mm pitch | Generic |
| 4 | P13, P14, P16, and P18 | Connector-PCB, 6-position, unshrouded male header, 0.635mm square post, double row, 5.84mm mating post, 2.54mm solder tail, 2.54mm pitch | Generic |
| 2 | P2 and ,P5 | PMOD Connector-PCB, receptacle, 25mil square post, 2.54mm pitch | Generic |
|  |  | Connector-PCB, header, 1 row 2 way | Generic |
| 1 | P3 |  |  |
| 1 | P4 | Connector-PCB, receptacle, 25mil square post, 2.54mm pitch | Generic |
| 1 | P6 | Connector-PCB, unshrouded header, 2.54mm pitch, 5.84mm post height | Generic |
| 2 | P7 and, P9 | Connector-PCB, 6-position terminal block, 5mm pitch | Generic |
| 1 | P8 | Connector-PCB, 4-position terminal block, 5mm pitch | Generic |
| 1 8 | Q1 R1, R32, R33, R34, R35, R119, R130, and R144 | Transistor, P-channel metal-oxide semiconductor field effect transistor, 30V, 4.3A Resistor, surface-mounted device (SMD), 10kΩ, 5%, 1/16W, 0402, | Generic Generic |
| 6 | R14, R17, R49, R66, R71, and R100 | AEC-Q200 |  |
|  |  | Resistor, SMD, 107kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 2 | R50 and ,R101 | Resistor, SMD, 196kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 2 | R51 and ,R102 | Resistor, SMD, 45.3kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |

## ORDERING INFORMATION

Table 9. Bill of Materials (Continued)

| Quantity | Reference Designator | Description | Supplier |
| - | - | - | - |
| 2 | R52 and ,R103 | Resistor, SMD, 130kΩ, 5%, 1/10W, 0402, AEC-Q200 | Generic |
| 2 | R53 and ,R104 | Resistor, SMD, 34kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 2 | R54 and ,R105 | Resistor, SMD, 2.1kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 5 | R55, R106, R113, R114, and R143 | Resistor, SMD, 1kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 17 | R4, R5, R58, R109, R111, R115, R121, R123, R131, R132, R135, R137, R140, R146, R147, R150, and R152 | Resistor, SMD, 0Ω, jumper, 1/10W, 0402, AEC-Q200 | Generic |
| 4 | R8, R9, R12, and R117 | Resistor, SMD, 100kΩ, 1%, 1/16W, 0603 | Generic |
| 11 | R13, R27, R28, R29, R30, R31, R36, R37, R38, R39, R127 | Resistor, SMD, 49.9Ω, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 1 | R145 | Resistor, SMD, 12.4kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 2 | R15 and ,R67 | Resistor, SMD, 37.4kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 2 | R16 and ,R70 | Resistor, SMD, 4.12kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 4 | R18, R23, R72, and R90 | Resistor, SMD, 10Ω, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 2 | R19 and ,R73 | Resistor, SMD, 49.9kΩ, 1%, 1/16W, 0402, AEC-Q200 | Generic |
| 2 | R20 and ,R84 | Resistor, SMD, 30.1kΩ, 1%, 1/16W, 0402, AEC-Q200 | Generic |
| 2 | R21 and ,R88 | Resistor, SMD, 16.5kΩ, 1%, 1/16W, 0402 | Generic |
| 2 | R22 and ,R89 | Resistor, SMD, 357kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 5 | R24, R46, R61, R93, and R97 | Resistor, SMD, 10kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 2 | R26 and ,R95 | Resistor, SMD, 20kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 2 | R40 and ,R96 | Resistor, SMD, 61.9kΩ, 1%, 1/16W, 0402 | Generic |
| 2 | R41 and ,R85 | Resistor, SMD, 332kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 3 | R42, R56, and R86 | Resistor, SMD, 115kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 2 | R43 and ,R87 | Resistor, SMD, 41.2kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 2 | R44 and ,R91 | Resistor, SMD, 887kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 2 | R45 and ,R92 | Resistor, SMD, 261kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 2 | R48 and ,R99 | Resistor, SMD, 9.09kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 1 | R57 | Resistor, SMD, 35.7kΩ, 1%, 1/10W, 0402, AEC-Q200 | Generic |
| 1 | S1 | Switch, tactile, normally open single-pole, single-throw, short push travel | Generic |
| 8 | TP1, TP2, TP3, TP4, TP5, TP6, TP21, and TP24 | Connector-PCB, red test point | Generic |
| 12 | TP8, TP9, TP10, TP11, TP12, TP13, TP14, TP15, TP16, TP17, TP18, and TP25 | Connector-PCB, yellow test point | Generic |
| 4 | TP19, TP20, TP22, and TP23 | Connector-PCB, black test point | Generic |
| 1 | U1 | IC-Analog Devices, Inc., 16 bit, 16 channel, Digital-to-Analog Converter | Analog Devices |
| 2 | U2 and ,U10 | IC-Analog Devices, DC to DC switch regulator with independent positive and negative outputs | Analog Devices |
| 2 | U3 and ,U11 | IC-Analog Devices, low noise, metal - oxide semiconductor (CMOS), low dropout, linear regulator, 5.0VOUT | Analog Devices |
| 2 | U5 and ,U12 | IC-Analog Devices, low noise, linear regulator, adjustable output voltage | Analog Devices |
| 1 | U13 | IC, 32kbit, serial electronically erasable programmable read - only memory | Generic |
| 1 | U15 | IC-Analog Devices, ultralow noise, high accuracy voltage references | Analog Devices |
| 2 | U4,U7 | IC-transistor - transistor logic (TTL), 8-bit dual supply translating | Generic |
| 1 | U6 | transceiver with configurable voltage translation, 3 state IC-TTL, dual supply voltage level translator, 3 state | Generic |
| 1 | U8 | IC-Analog Devices, 20V, 200mA, low noise, CMOS, linear regulator, 5VOUT | Analog Devices |
| 1 | U9 | IC-Analog Devices, ultralow noise, CMOS, linear regulator, 1.8VOUT | Analog Devices |

## NOTES

## Table 9. Bill of Materials (Continued)

| Quantity | Reference Designator | Description | Supplier |
| - | - | - | - |
| 1 | C32 | Ceramic capacitor, 100nF, 25V, X7R, 0402 | Do not install |
| 4 | C7, C8, C38, and C39 | Ceramic capacitor, 220pF, 50V, 10%, X7R, 0402 | Do not install |
| 1 | C50 | Tantalum capacitor, 47μF, 25V, 10%, 7343-31, low ESR, 0.25Ω | Do not install |
| 1 | C53 | Ceramic capacitor, 0.1μF 50V, 10%, X7R, 0402 | Do not install |
| 8 | C73, C74, C75, C76, C87, C88, C89, and C90 | Ceramic capacitor, 220pF, 50V, 5%, C0G, 0402 | Do not install |
| 1 | DS1 | Light emitting diode (LED), unicolor red, 625nm | Do not install |
| 9 | J1, J2, J3, J4, J5, J6, J7, J8, and J10 | Connector-PCB, straight, SMA, PCB, die cast | Do not install |
| 3 | R7, R10, and R11 | Resistor, SMD, 0Ω, jumper, 1/10W, 0603, AEC-Q200, precision power | Do not install |
| 36 | R2, R3, R6, R59, R60, R63, R64, R65, R68, R69, R74, R75, R76, R77, R78, R79, R80, R81, R82, R83, R107, R108, R125, R128, R129, R133, R134, R136, R138, R148, R149, R151, R153, R154, R155, and R156 | Resistor, SMD, 0Ω, jumper, 1/10W, 0402, AEC-Q200 | Do not install |
| 8 | R110, R112, R116, R118, R120, R122, R124, and R126 | Resistor, SMD, 0Ω, jumper, 1/10W, 0603 | Do not install |
| 1 | R139 | Resistor, SMD, 49.9Ω, 1%, 1/10W, 0402, AEC-Q200 | Do not install |
| 2 | R141 and, R142 | Resistor, SMD, 2.1kΩ, 1%, 1/10W, 0402, AEC-Q200 | Do not install |
| 4 | R25, R47, R94, and R98 | Resistor, SMD, 35.7kΩ, 1%, 1/10W, 0402, AEC-Q200 | Do not install |
| 1 | R62 | Resistor, SMD, 1kΩ, 1%, 1/10W, 0402, AEC-Q200 | Do not install |
| 1 | U14 | IC, TinyLogic UHS inverter | Do not install |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Analog Way, Wilmington, MA 01887-2356, U.S.A. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates  and  in-house  consultants.  The  Evaluation  Board  is  NOT  sold  to  Customer;  all  rights  not  expressly  granted  herein,  including  ownership  of  the  Evaluation  Board,  are  reserved  by  ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed. All Analog Devices products contained herein are subject to release and availability.

<!-- image -->