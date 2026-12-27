<!-- lastmod 2020-06-08 -->
<!-- image -->

## [EVAL-AD57 8 1SDZ User Guide](https://www.analog.com/EVAL-AD5781?doc=EVAL-AD5781SDZ-ug-1555.pdf)

UG-1555

One Technology Way · P.O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluation Board for the AD5781 18-Bit, ±0.5 LSB INL, Voltage Output DAC with Single and Dual Supplies

## FEATURES

Full featured evaluation board for the AD5781 with the ADP5070 power solution

Power Solution generated from single 3.3 V supply. PC control in conjunction with Analog Devices, Inc.,

[EVAL-SDP-CB1Z SDP](https://www.analog.com/sdp-b?doc=EVAL-AD5781SDZ-UG-1555.pdf)

PC software for control

## EVALUATION KIT CONTENTS

EVAL-AD5781SDZ evaluation board EV-ADR445-REFZ reference board

## ADDITIONAL SOFTWARE NEEDED

Analysis | Control | Evaluation (ACE) software, available for download from the Analog Devices website

## GENERAL DESCRIPTION

This user guide supports the EVAL-AD5781SDZ evaluation board. UG-184 supports previous revisions of the evaluation board.

The EVAL-AD5781SDZ is a full-featured evaluation board, designed for the easy evaluation of all features of the AD5781 voltage output, 18-bit digital-to-analog converter (DAC). The AD5781 pins are accessible at on-board connectors for external connection. The evaluation board can be controlled by two means: via the on-board connector (J12) or via the system demonstration platform (SDP) connector (J14).

The evaluation board also integrates a power solution utilizing the ADP5070 switching regulator and linear regulators (ADP7118 and ADP7182) to generate a bipolar supply of up to -15 V and +15 V from a +3.3 V single supply. Alternatively, the DAC can be supplied with linear power supplies via the on-board connectors (J11 and J13).

A daughter board connected to the top right of the evaluation board includes a voltage reference to externally apply to the DAC.

The EVAL-SDP-CB1Z SDP board allows the EVALAD5781SDZ evaluation board to be controlled through the USB port of a Windows®-based PC with the ACE evaluation software for the AD5781.

The AD5781 is a high precision, 18-bit DAC, designed to meet the requirements of precision control applications. The output range of the AD5781 is configured by two reference voltage inputs. The device is specified to operate with a dual power supply of up to 33 V.

Complete specifications for the AD5781 are available in the AD5781 data sheet available from Analog Devices, which must be consulted in conjunction with this user guide when using the evaluation board.

## EVALUATION BOARD PHOTOGRAPH

Figure 1. EVAL-AD5781SDZ

<!-- image -->

## UG-1555

## TABLE OF CONTENTS

| Features.............................................................................................. |
| - |
| Evaluation Kit Contents .................................................................. |
| Additional Software Needed........................................................... |
| General Description......................................................................... |
| Evaluation Board Photograph ........................................................ |
| Revision History ............................................................................... |
| Evaluation Board Hardware ........................................................... |
| Power Supplies and Default Link Options ............................... |
| Power Solution (ADP5070)-Single-Supply Option.............. |
| Bench Power Supply-Dual Supply Option............................. |
| Voltage Reference Daughter Board........................................... |

On-Board Connectors ................................................................. 7

## REVISION HISTORY

4/2020-Revision 0: Initial Version

<!-- image -->

## [EVAL-AD57 8 1SDZ User Guide](https://www.analog.com/EVAL-AD5781?doc=EVAL-AD5781SDZ-ug-1555.pdf)

| Evaluation Board Software...............................................................8 |
| - |
| ACE Software Installation............................................................8 |
| Operating the ACE Software.......................................................8 |
| Linearity Test Operation..............................................................8 |
| Evaluation Board Schematics and Artwork................................ 12 |
| AD5781 Carrier Board .............................................................. 12 |
| ADR445 Reference Voltage Daughter Board......................... 18 |
| LTZ1000 Reference Voltage Daughter Board........................ 20 |
| LTC6655 Reference Voltage Daughter Board........................ 22 |
| Ordering Information.................................................................... 24 |
| Bill of Materials .......................................................................... 24 |

## EVALUATION BOARD HARDWARE POWER SUPPLIES AND DEFAULT LINK OPTIONS

The EVAL-AD5781SDZ evaluation board can be powered using the on-board ADP5070 from a single voltage of 3.3 V to +5 V. The voltage sources available are an external single supply via the J11 connector and a supply sourced from the SDP controller board (EVAL-SDP-CB1Z).

for the required operating setup first, before supplying the evaluation board.

Each supply is decoupled to the relevant ground plane with 10 µF and 0.1 µF capacitors. Each device supply pin is again decoupled with a 10 µF and 0.1 µF capacitor pair to the relevant ground plane.

Alternatively, the J13 connector can provide power to the board, instead of the ADP5070, and J13 is intended for use with well-regulated bench supplies (see Figure 2). With any of the possible options, set the link options on the evaluation board The analog and digital planes are connected at one location close to the DAC. To avoid ground loop problems, do not connect AGND and DGND elsewhere in the system.

Table 1. Quick Start Jumper Configuration for ADP5070 and Bench Supply

| LinkNo. | ADP5070withLDOs | ADP5070 | Bench Supply |
| - | - | - | - |
| LK2 | Inserted | Inserted | Removed |
| LK5 | Removed | Inserted | Inserted |
| LK6 | Removed | Inserted | Not applicable |
| LK7 | Removed | Inserted | Not applicable |
| LK8 | B | B | B |
| LK9 | B | B | A |
| LK10 | B | B | A |

Figure 2. Powering the EVAL-AD5781SDZ Evaluation Board

<!-- image -->

20451-002

## POWER SOLUTION (ADP5070)-SINGLE-SUPPLY OPTION

The EVAL-AD5781SDZ board is populated with an ADP5070 switching regulator. This regulator is preceded by voltage regulators (ADP7118 and ADP7182) that can be bypassed if required. The supplies generated from the ADP5070 alone or with the addition of the voltage regulators are -15 V and +15 V from a +3.3 V to +5V single supply. Link LK6 and Link LK7 must be inserted when the voltage regulators are bypassed.

The circuit was designed using the ADIsimPower toolset, which selects the components, generates the schematic and bill of materials, and displays the performance specifications. Visit the ADP5070 product page to download the design tools.

The ADP5070 requires a minimum voltage supply of 3.3 V for proper operation. Following the jumper configuration in Table 1 for the ADP5070 alone or the ADP5070 with low dropout regulators (LDOs) options, the evaluation board is supplied via the on-board J11 connector with an external 3.3 V single supply.

The J11 connector can be supplied with a range of 3.3 V to 5 V when Link LK5 is inserted, or with a range of 3.3 V to 18 V when Link LK5 is removed.

Link LK8 must be inserted to Position B if the board is supplied with a voltage larger than 3.3 V via the on-board J11 or J12 connectors.

Link LK1 must be inserted to Position A at all times. Refer to Table 3 for full link options.

## BENCH POWER SUPPLY-DUAL SUPPLY OPTION

The evaluation board can be powered using a bench supply to allow all output voltage ranges of the AD5781. A headroom and foot room of at least 2.5 V is required on the dual supply. It is important that the voltage across the negative analog supply (VSS) and positive analog supply (VDD) does not exceed the absolute maximum rating of 34 V. Otherwise, device reliability can be affected.

Following the jumper configuration in Table 1 for the bench supply configuration, supply the evaluation board with a dual supply of VSS = -15 V and VDD = 15 V via the J13 connector. The AD5781 also requires users to apply a single supply of 3.3 V to 5 V to the VCC pin and a single supply of 3.3 V to the IOVCC pin that can be sourced via the J11 connector or the on-board J12 connector. Select the position of Link LK8 depending on the preferred source to supply the VCC pin and the IOVCC pin. Link LK8 must be inserted to Position B if the board is supplied with a voltage larger than 3.3 V via the on-board J11 or J12 connectors. Select the position of Link LK1 to Position A at all times. Refer to Table 3 for full link options.

## VOLTAGE REFERENCE DAUGHTER BOARD

The daughter board inserted into Connector J1, Connector J4, and Connector J9 (available at the top right corner of the EVAL-AD5781SDZ evaluation board) includes a voltage reference. The voltage supplied by the voltage reference is gained up and inverted to provide the positive and negative reference voltages required by the AD5781, which are routed to the EVALAD5781SDZ board via the J4 connector.

## ADR445 Reference Board

The EVAL-AD5781SDZ evaluation kit provides the EV-ADR445REFZ reference board to complete the hardware required to evaluate the AD5781.

The ADR445 is a 5 V low noise reference with 3 ppm/°C maximum temperature drift and 2.25 µV p-p noise specifications across the operating temperature range. Figure 3 shows the typical integral nonlinearity (INL) performance.

Figure 3. AD5781 with ADR445 INL Performance

<!-- image -->

Link JP1 selects the source of the reference voltage between the ADR445 and an external 5 V reference voltage applied at the VR\_EXT connector. Refer to Table 2 for the link details.

| Table 2. JP1 Link Reference Voltage Selection | Table 2. JP1 Link Reference Voltage Selection |
| - | - |
| JP1 Link Position | Reference Voltage Selection |
| A | ADR445 |
| B | 5 V external reference voltage applied at VR_EXT connector |

## LTZ1000 and LTC6655 Reference Boards

The EV-LTZ1000-REFZ and EV-LTC6655-REFZ reference boards, including the LTZ1000 and LTC6655 voltage references respectively, are also available to evaluate the AD5781.

The LTZ1000 reference board components maintain the accuracy of the AD5781. The LTZ1000 is a 7.2 V ultraprecision reference specified with 0.05 ppm/°C temperature drift and ultralow 1.2 µV p-p noise. The voltage reference is used in conjunction with low drift amplifiers (ADA4077-2) and a low drift, thermally matched resistor for the scaling and gain circuits. Place a cover over the reference board to reduce thermal errors due to air currents flowing over the reference board. Figure 4 shows the typical INL performance using the LTZ1000 reference.

The LTC6655 reference board offers improved noise and temperature drift performance over the ADR445 solution. The LTC6655 is a low noise, low drift precision reference with 2 ppm/°C temperature drift and 1.25 µV p-p noise. Figure 5 shows the typical INL performance of the AD5781 using the LTC6655 reference.

A minimum external unipolar supply of 3.3 V is required to supply the EVAL-AD5781SDZ with the EV-LTZ1000-REFZ board or with the EV-LTC6655-REFZ board combination. Alternatively, external dual supplies can supply the motherboard and daughter board.

Figure 5. AD5781 with LTC6655 INL Performance

<!-- image -->

## Table 3. Link Options

<!-- image -->

| Link No. | Description |
| - | - |
| LK1 | This link selects the source of the digital power supply from Connector J11. Position A must be selected at all times. Position A selects the source from the SDP board. Position B selects the source from Connector J12. |
| LK2 | This link selects whether or not the power solution on the board is used to supply the AD5781. When this link is inserted, the ADP5070 dc-to-dc switch is used to supply the AD5781 in single supply. When this link is removed, the ADP5070 dc-to-dc switch is bypassed. |
| LK3 | This link selects the state of the LDAC pin. When this link is inserted, LDAC is at logic low. When this link is removed, LDAC is at logic high. |
| LK4 | This link selects the state of the RESET pin. When this link is inserted, RESET is at logic low. When this link is removed, RESET is at logic high. |
| LK5 | This link selects the voltage source for the digital supply V CC pin. When this link is inserted, the digital supply is sourced from an external 3.3 V single supply (Connector J11) with Link LK1 on position A. Note that the J11 connector can be supplied with a range of 3.3 V to 5.5 V when Link LK5 is inserted. Whenthislink is removed, the digital supply is sourced from the adjusted voltagegeneratedbytheADP5070 andregulated bythe ADP7118.Notethat the J11 connector can besupplied with a range of3.3Vto18VwhenLinkLK5isremoved. |
| LK6 | This link selects whether the ADP7118 regulator is included in the V DD source circuit. When this link is inserted, the ADP7118 regulator is bypassed. Whenthislinkisremoved,theADP7118 regulator adjusts the positive analogsupplygeneratedbytheADP5070 power solution. |
| LK7 | This link selects whether the ADP7182 regulator is included in the V SS source circuit. When this link is inserted, the ADP7182 regulator is bypassed. When this link is removed, the ADP7182 regulator adjusts the negative analog supply generated by the ADP5070 power solution. |
| LK8 | This link selects the voltage source for the IOV CC pin. Position A selects an externally applied voltage at Pin 10 of Connector J12. Position B selects the source from the SDP board. This position must be used when V CC is larger than 3.3V. Position C connects IOV CC to V CC . |
| LK9 | This link selects the voltage source for the negative analog supply V SS . Position A selects the source from the voltage externally applied at V SS of Connector J13. Position B selects the source from the negative voltage generated by the ADP5070 and adjusted by an ADP7182 regulator, depending on the position of Link LK7. |
| LK10 | This link selects the voltage source for the positive analog supply V DD . Position A selects the source from the voltage externally applied at V DD of Connector J13. Position B selects the source from the positive voltage generated by the ADP5070 and adjusted by an ADP7118 regulator, depending on the position of Link LK6. |
| LK11 | This link selects the state of the CLR pin. When this link is inserted, CLR is at logic low. When this link is removed, CLR is at logic high. |

<!-- image -->

## ON-BOARD CONNECTORS

Table 4 shows the connectors on the EVAL-AD5781SDZ.

## Table 4. On-Board Connectors

| Connector | Function |
| - | - |
| J1 to J9 | Voltage reference daughter board connectors |
| J11 | Digital power supply connector |
| J12 | Digital interface pin header connector |
| J13 | Analog power supply connector |
| J14 | SDP board connector |
| VO | DAC output connector |
| VO_BUF | Buffered DAC output connector |
| VR_EXT | 5 V voltage reference input connector |

## Connector J12 Pin Descriptions

Figure 6 and Table 5 show the Connector J12 pins.

20451-006

Figure 6. Connector J12 Pin Configuration

<!-- image -->

Table 5. Connector J12 Pin Descriptions

| Pin No. | Description |
| - | - |
| 1 | CLR |
| 2 | LDAC |
| 3 | RESET |
| 4 | SCLK |
| 5 | SDIN |
| 6 | SDO |
| 7 | SYNC |
| 8 | DGND |
| 9 | DGND |
| 10 | IOVCC |

## EVALUATION BOARD SOFTWARE

## ACE SOFTWARE INSTALLATION

The ACE software configures the AD5781 over a USB port. The ACE software and complete software instructions are available for download from the Analog Devices website. The ACE installer includes the drivers for the SDP-B board and plugins for various Analog Devices evaluation boards, including the EVAL-AD5781SDZ.

After the ACE software is installed, connect the evaluation board to the SDP-B controller board, and plug the USB cable from the PC to the SDP-B controller board. Allow a few seconds for the operating system to recognize the SDP-B board.

## OPERATING THE ACE SOFTWARE

To operate the ACE software, take the following steps:

1. From the Start menu, navigate to All Programs &gt; Analog Devices &gt; ACE . The software opens, displaying the Start tab, and recognizes the EV AL-AD5781SDZ (see Figure 7).
2. Double-click the EVAL-AD5781SDZ icon in the Attached Hardware pane to open the AD5781 chip tab (see Figure 7, Figure 8, and Figure 9).
3. Double-click the EVAL-AD5781SDZ icon under Attached Hardware , as shown in Figure 7, to open the AD5781 tab (see Figure 9). This tab displays the block diagram and allows the configuration of the DAC input registers and control registers. The hardware registers and the fields in the Configuration pane shown in Figure 9 are not altered until the user clicks Apply Changes . The GPIO values are not altered until the user clicks Apply GPIOs .
4. Click Proceed to Memory Map (Label 9 in Figure 11) to open the AD5781 Memory Map tab and allow access to all registers (see Figure 10). The hardware registers in the AD5781 are not altered until the user clicks Apply Changes .

<!-- image -->

For a details on the GUI options, see Table 6, Figure 11, and Figure 12.

## LINEARITY TEST OPERATION

To operate the linearity test for the AD5781, see the AD5791 ACE Remote Control page on the Analog Devices website, and follow the instructions to operate the hardware and software, set up the Python environment, and begin communication between the ACE software and the Python script.

Figure 7. Start Tab for the EVAL-AD5781SDZ ACE Software

<!-- image -->

Figure 8. AD5781 Tab for the EVAL-AD5781SDZ ACE Software

<!-- image -->

<!-- image -->

Figure 9. AD5781 Chip Tab the for EVAL-AD5781SDZ ACE Software

<!-- image -->

## [EVAL-AD57 8 1SDZ User Guide](https://www.analog.com/EVAL-AD5781?doc=EVAL-AD5781SDZ-ug-1555.pdf)

Figure 10. AD5781 Memory Map Tab for the EVAL-AD5781SDZ ACE Software

<!-- image -->

Figure 11. Main Window for the EVAL-AD5781SDZ ACE Software

<!-- image -->

<!-- image -->

Note that the first write to the device configures the control register and initializes the AD5781.

20451-112

<!-- image -->

Figure 12. Configuration Pane in the ACE Software

| Label | GUI Element | Description |
| - | - | - |
| 1 | Apply Changes | Click to submit any changes on the GUI to the hardware of the evaluation boards. |
| 2 | Reset Chip | Issues a hardware reset and reverts the software and hardware registers to their default settings. |
| 3 | Configuration | Configure the DAC by writing to the internal Control Register. Click Apply Changes to submit any changes in the settings. |
| 4 | Apply GPIOs | Submits any changes on the GPIOs. |
| 5 | Input Register | The user can input data to write to the input register. |
| 6 | DAC Register | Graphical representation of theDAC register. |
| 7 | Internal Amplifier Status | Graphical representation of the configuration of the internal amplifier. |
| 8 | Output Ground Configuration | Graphical representation of the output ground configuration. To modify the open/close status, click the switch, and then click Apply Changes to submit the change. |
| 9 | Proceed to Memory Map | Click to open the AD5781MemoryMap tab (see Figure 10). |

## Table 6. GUI Options 1

1 See Figure 11.

## EVALUATION BOARD SCHEMATICS AND ARTWORK

## AD5781 CARRIER BOARD

Figure 13. Schematic of the Main AD5781 Circuitry

<!-- image -->

Figure 14. Schematic of the ADP5070 DC-to-DC Switch Circuitry

<!-- image -->

Figure 15. LDO Schematics (ADP7118 and ADP7182) from the Power Solution Circuitry

20451-014

<!-- image -->

<!-- image -->

20451-016

Figure 17. Schematic of the SDP Board Connector

<!-- image -->

Figure 18. Component Placement Schematic

<!-- image -->

Figure 19. Top Printed Circuit Board (PCB) Layer Schematic

<!-- image -->

Figure 20. Bottom PCB Layer Schematic

<!-- image -->

## ADR445 REFERENCE VOLTAGE DAUGHTER BOARD

Figure 21. Schematic of the EV-ADR445-REFZ

<!-- image -->

Rev. 0 | Page 18 of 26

Figure 23. EV-ADR445-REFZ Top PCB Layer Schematic

Figure 24. EV-ADR445-REFZ Bottom PCB Layer Schematic

20451-021

Figure 22. EV-ADR445-REFZ Component Placement Schematic

<!-- image -->

20451-022

20451-023

## LTZ1000 REFERENCE VOLTAGE DAUGHTER BOARD

Figure 25. Schematic of the EV-LTZ1000-REFZ

<!-- image -->

Figure 28. EV-LTZ1000-REFZ Bottom PCB Layer Schematic

<!-- image -->

## LTC6655 REFERENCE VOLTAGE DAUGHTER BOARD

Figure 29. Schematic of the EV-LTC6655-REFZ

<!-- image -->

Figure 30. EV-LTC6655-REFZ Component Placement Schematic

<!-- image -->

Figure 31. EV-LTC6655-REFZ Top PCB Layer Schematic

<!-- image -->

20451-031

Figure 32. EV-LTC6655-REFZ Bottom PCB Layer Schematic

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 7. AD5781 Carrier Board

| Reference Designator | Part Description | PartNumber |
| - | - | - |
| C1, C3, C5, C14, C16, C18, C21, C24, C26, C30, C32 | Capacitors, 3528, 10 μF | TAJB106K016RNJ |
| C2, C41, C42 | Capacitors, 1206, 50 V, 2.2 μF, ±10% | UMK316BJ225KL-T |
| C4, C6, C13, C15, C17, C22, C25, C27 to C29, C31, C33 | Capacitors, 0603, 25 V, 0.1 μF, ±10% | C1608X8R1E104K |
| C34, C40 | Capacitors, 0603, 6.3 V, 1 μF, ±20% | JMK107B7105MA |
| C35 | Capacitor, 0805, 10 V, 10 μF, ±20% | TACH106M010XTA |
| C36, C37 | Capacitors, 1206, 50 V, 4.7 μF, ±20% | C3216X7R1H475M160AC |
| C38 | Capacitor, 0603, 16 V, 0.022 μF, ±10% | 0603YC223KAT2A |
| C39 | Capacitor, 0603, 16 V, 0.082 μF, ±10% | CL10B823KO8NNNC |
| C43, C44 | Capacitors, 0603, 10 V, 2.2 μF, ±10% | GRM188R71A225KE15D |
| C45, C47 | Capacitors, 0603, 16 V, 1 μF, ±10% | CGA3E1X7R1C105K080AC |
| C46, C48 | Capacitors, 0805, 25 V, 2.2 μF, ±10% | GCM21BR71E225KA73L |
| C8 | Capacitor, 0603, 50 V, 27 pF, ±5% | 2238 867 15279 |
| C9 | Capacitor, 0603, 50 V, 22 pF, ±5% | CC0603JRNP09BN220 |
| D2 | Schottky diode | DFLS130-7 |
| D3 | Schottky diode | BAT54LPS |
| J1 to J9 | 3-position female headers, single-row connectors, 2.54 mmpitch | 310-13-103-41-001000 |
| J11 | 2-position terminal block (3.81 mmpitch) | 1727010 |
| J12 | 10-position male header connector (3.81 mmpitch) | M20-9980546 |
| J13 | 3-pin terminal block (3.81 mmpitch) | 1727023 |
| J14 | 120-way connector, 0.6 mmpitch | FX8-120S-SV(21) |
| J4 | 3-position, male header single row connector, 2.54 mmpitch | 350-10-103-00-006000 |
| L1, L2, L3 | Surface mount power inductors | 7427920415 |
| L6 | Surface mount power inductor | LPS6235-153MRB |
| L7 | Surface mount power inductor | XFL4020-152MEB |
| L8 | Surface mount power inductor | LPS4018-222MRB |
| L9 | Surface mount power inductor | LPS6235-682MRB |
| LK1, LK9, LK10 | 3-pin single inline (SIL) header | M20-9990345 |
| LK2 to LK7, LK11 | 2-contact headers, two rows, through hole | 69157-102 |
| LK8 | 6-pin header | 61300621121 |
| R0, R13 to R19, R37, R39 | Resistors, 0 Ω, 0.0625 W, 1%, 0603 | MC0603WG00000T5E-TC |
| R9 to R12 | Resistors, 10 kΩ, 0.0625 W, 1%, 0603 | MC0063W0603110K |
| R20, R26 | Resistors, 30.1 kΩ, 0.1 W, 1%, 0603 | ERJ-3EKF3012V |
| R21 | Resistor, 18.7 kΩ, 0.1 W, 1%, 0603 | ERJ-3EKF1872V |
| R22 | Resistor, 4.7 Ω, 0.1 W, 1%, 0603 | ERJ-3RQF4R7V |
| R23 | Resistor, 63.4 kΩ, 0.0625 W, 1%, 0402 | ERJ-2RKF6342X |
| R24 | Resistor, 3.57 kΩ, 0.1 W, 1%, 0402 | ERJ-2RKF3571X |
| R25 | Resistor, 22 kΩ, 0.1 W, 1%, 0603 | CRCW060322K0FKEA |
| R27 | Resistor, 2.8 kΩ, 0.1 W, 1%, 0402 | ERJ-2RKF2801X |
| R28 | Resistor, 54.9 kΩ, 0.1 W, 1%, 0402 | ERJ-2RKF5492X |
| R29, R31, R34 | Resistors, 10 Ω, 0.1 W, 1%, 0603 | ERJ-3EKF10R0V |
| R30 | Resistor, 1 Ω, 0.0625 W, 5%, 0402 | CRCW04021R00JNED |
| R32, R35 | Resistors, 105 kΩ, 0.1 W, 1%, 0603 | ERJ-3EKF1053V |
| R33, R36 | Resistors, 10 kΩ, 0.1 W, 1%, 0603 | ERJ-3EKF1002V |
| R42 | Resistor, 49.9 kΩ, 0.1 W, 1%, 0603 | ERJ-3EKF4992V |
| TP1 to TP7, TP9, TP10 | Red test points | TP-104-01-02 |
| U1 | 18-bit, ±0.5 LSB INL, voltage output DAC | AD5781BRUZ |
| U2 | Ultraprecision, 36 V, 2.8 nV/√Hz, dual, rail-to-rail output op amp | AD8676BRMZ |

<!-- image -->

| Reference Designator | Part Description | PartNumber |
| - | - | - |
| U3 | 36 V precision, 2.8 nV/√Hz rail-to-rail output op amp | AD8675ARZ |
| U4 | 64 kbI 2 Cserial electrically erasable programmableread onlymemory (EEPROM) | 24LC64-I/SN |
| U5 | 1 A/0.6 A dc to dc switching regulator with independent positive and negative outputs | ADP5070ACPZ-R7 |
| U6 | 20V,200mA,lownoise,CMOS LDO linear regulator, 3.3 V fixed output voltage | ADP7118ARDZ-3.3 |
| U7 | 20 V, 200 mA, low noise, CMOS LDO linear regulator | ADP7118ARDZ |
| U8 | -200 mA, low noise linear regulator | ADP7182ACPZN |
| VO, VO_BUF | Straight PCB mount Subminiature Version B (SMB) jacks,50Ω | 1-1337482-0 |
| Not Applicable | Shorting links on LK1, LK9, and LK10, 2.54mm pitch, contact center | QPC02SXGN-RC |

Table 8. ADR445 Daughter Board

| Reference Designator | Part Description | PartNumber |
| - | - | - |
| C1, C3, C5, C6 | Capacitors, 0603, X8R, 25 V, 0.1 μF, ±10% | C1608X8R1E104K |
| C2, C4 | Capacitors, 3528, 16 V, 10 μF, ±10% | TAJB106K016RNJ |
| J1 to J9 | 3-position male header, single-row connectors, 2.54 mmpitch | 350-10-103-00-006000 |
| J4 | 3-position female header, single-row connector, 2.54 mmpitch | 310-13-103-41-001000 |
| JP1 | 3-position header connector | M20-9990345 + M7567-05 |
| R1 to R8 | Resistors, 10 kΩ, 0.125 W, 0.01%, 0805 | ERA-6AEB103V |
| U1 | Ultralow noise, 5 V voltage reference | ADR445BRZ |
| U2 | High precision dual amplifier | ADA4077-2BRZ |
| VR_EXT | Straight PCB mount SMB jack,50Ω | 1-1337482-0 |

Table 9. LTZ1000 Daughter Board

| Reference Designator | Part Description | PartNumber |
| - | - | - |
| C1, C3, C5, C7, C13, C22, C23, C24 C2, C4, C6, C8, C12 | Capacitors, 0603, 25 V, 0 μF, ±10% | C1608X8R1E104K |
|  | Capacitors, 3528, 16 V, 1 μF, ±10% | TAJB106K016RNJ |
| D1, D2 | Radio frequency (RF)/pin diodes | 1N270 |
| J1 to J9 | 3-position male header single row connectors, 2.54 mmpitch | 350-10-103-00-006000 |
| J4 | 3-position female header single row connector, 2.54 mmpitch | 310-13-103-41-001000 |
| Q1 | Single ,bipolar junction transistor | 2N3904TF |
| R20 | Resistor, 120 Ω, 0.6 W, 0.01%, through hole | Y1453120R000T9 |
| R39, R40 | Resistors, 68 kΩ, 0.1 W, 0.1%, 0805 | PCF0805-13-68K-B-T1 |
| R41 | Resistor, 15 kΩ, 0.6 W, 0.01%, through hole | Y145315K0000T9 |
| R42 | Resistor, 1 kΩ, 0.6 W, 0.01%, through hole | Y14531K00000T9 |
| R43 | Resistor, 10 kΩ, 0.6 W, 1%, through hole | MRS25000C1002FRP00 |
| R44 | Resistor, 1 MΩ, 0.6 W, 1%, through hole | MRS25000C1004FCT00 |
| R45 | Resistor, 10 kΩ, 0.6 W, 0.005%, through hole | Y145310K0000V9L |
| R46 | Resistor, 25 kΩ, 0.6 W, 0.01%, through hole | Y145325K0000T9 |
| R48 | Resistor, 10 kΩ/10 kΩ, 0.1W, 0.01%, 1505 | Y1685V0001TT9 |
| R49 | Resistor, 1 kΩ, 0.6 W, 1%, through hole | MRS25000C1001FRP00 |
| R8 | Resistor, 1.5 kΩ, 0.25 W, 1%, through hole | CMF-551501FT-1 |
| U1, U2 | High precision dual amplifiers | ADA4077-2BRZ |
| U5 | Ultraprecision reference | LTZ1000ACH#PBF |

## Table 10. LTC6655 Daughter Board

| Reference Designator | Part Description | PartNumber |
| - | - | - |
| C1, C3, C11 | Capacitors, 0603, 25 V, 0.1 μF, ±10% | C1608X8R1E104K080AA |
| C2,C4 | Capacitors, 3528, 16 V, 10 μF, ±10% | TAJB106K016RNJ |
| C5 | Capacitor, 0603, 16 V, 1 μF, ±10% | GRM188R61C105KA93D |
| C6 | Capacitor, 0805, 10 V, 1 μF, ±10% | CL21B106KPQNNNE |
| C9 | Capacitor, 0603, 25 V, 1 nF, ±10% | C1608X7R1E103K |
| C10 | Capacitor, 0805, 25 V, 2.2 μF, ±10% | GRM21BR71E225KA73L |
| C12, C13 | Capacitors, 0603, 10 V, 1 μF, ±10% | GRM188R71A105KA61D |
| J1 to J9 | 3-position male headers, single-row connectors, 2.54 mmpitch | 350-10-103-00-006000 |
| J4 | 3-position female header, single-row connector, 2.54 mmpitch | 310-13-103-41-001000 |
| R1, R2, R3, R4, R5, R6, R7, R8 | Resistors, 0805, 10 kΩ, 0.125 W, 0.1% | ERA-6AEB103V |
| R10, R11 | Resistors, 0603, 10 kΩ, 0.1 W,1% | ERJ-3EKF1002V |
| R9 | Resistor, 0603, 100 kΩ, 0.1 W,1% | ERJ-3EKF1003V |
| U1 | Low dropout regulator | ADP7118ARDZ |
| U2 | High precision dual amplifiers | ADA4077-2BRZ |
| U3 | Low noise, low drift precision reference | LTC6655BHMS8-5#PBF |

I 2 C refers to a communications protocol originally developed by Philips Semiconductors (now NXP Semiconductors).

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED  TO  THE  EVALUATION  BOARD  INCLUDING,  BUT  NOT  LIMITED  TO,  THE  IMPLIED  WARRANTY  OF  MERCHANTABILITY,  TITLE,  FITNESS  FOR  A  PARTICULAR  PURPOSE  OR  NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2020 Analog Devices, Inc. All rights reserved. Trademarks and registered  trademarks  are  the  property  of  their  respective  owners. UG20451-4/20(0)

<!-- image -->