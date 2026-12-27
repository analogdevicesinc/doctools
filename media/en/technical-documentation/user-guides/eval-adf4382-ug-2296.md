<!-- lastmod 2026-07-20 -->
<!-- image -->

## Evaluating the ADF4382 Microwave Wideband Synthesizer with Integrated VCO

## FEATURES

- Self-contained evaluation board, including the ADF4382 frequency synthesizer with integrated VCO, loop filter, USB interface, propagation delay calibration paths, and voltage regulators
- Windows ® -based software allows control of synthesizer functions from a PC
- Externally powered by 6 V

## EVALUATION KIT CONTENTS

- EV-ADF4382SD1Z evaluation board

## EQUIPMENT NEEDED

- A Windows-based PC with USB port for the evaluation software
- A system demonstration platform, serial only EVAL-SDP-CS1Z controller board (SDP-S) or EVAL-SDP-CK1Z (SDP-K1)
- Power supply (6 V)
- Spectrum analyzer or phase noise analyzer
- 50 Ω termination
- Low noise input reference (REF IN ) source (125MHz output frequency)

## DOCUMENTS NEEDED

- ADF4382 data sheet
- EV-ADF4382SD1Z user guide

## REQUIRED SOFTWARE

- Analysis | Control | Evaluation (ACE) Software, Version 1.30 or newer
- ADF4382 plug-in, 1.2024.17500 or newer

## GENERAL DESCRIPTION

The EV-ADF4382SD1Z evaluates the performance of the ADF4382 frequency synthesizer with an integrated voltage-controlled oscillator (VCO) for phase-locked loops (PLLs). A photograph of the evaluation board is shown in Figure 1. The EV-ADF4382SD1Z contains the ADF4382 frequency synthesizer with an integrated VCO, a USB interface, power supply connectors, propagation delay calibration paths, and Subminiature Version A (SMA) connectors. The outputs of the EV-ADF4382SD1Z are AC-coupled with 50 Ω transmission lines, making these outputs suitable to drive 50 Ω impedance instruments. The reference source is provided externally via SMA connectors (REFP/REFN).

The EV-ADF4382SD1Z requires an SDP-S controller board, which is not supplied with the evaluation board kit). The SDP-S allows software programming of the EV-ADF4382SD1Z with Analog Devices, Inc., ACE software.

Full specifications for the ADF4382 frequency synthesizer are available in the ADF4382 data sheet, which must be consulted in conjunction with this user guide when working with the EVADF4382SD1Z.

## EV-ADF4382SD1Z EVALUATION BOARD PHOTOGRAPH

Figure 1. EV-ADF4382SD1Z Evaluation Board Photograph

<!-- image -->

## TABLE OF CONTENTS

| Features................................................................ | 1 | Calibration Path..................................................6 |
| - | - | - |
| Evaluation Kit Contents......................................... | 1 | Loop Filter.......................................................... 6 |
| Equipment Needed................................................1 |  | Serial Peripheral Interface (SPI).........................6 |
| Documents Needed...............................................1 |  | Default Configuration..........................................7 |
| Required Software.................................................1 | Evaluation | Board Software....................................8 |
| General Description...............................................1 |  | Main Controls...................................................10 |
| EV-ADF4382SD1Z Evaluation Board Photograph | 1 | Phase Adjustment............................................ 11 |
| Getting Started...................................................... | 3 | Frequency Sweep.............................................11 |
| Software Installation Procedure......................... | 3 | Manual VCO Control........................................ 11 |
| Evaluation Board Setup Procedures..................3 |  | Evaluation and Test............................................. 12 |
| Evaluation Board Hardware...................................4 |  | Evaluation Board Schematic and Artwork........... 13 |
| Power Supplies.................................................. | 4 | Ordering Information............................................20 |
| Reference Input..................................................5 |  | Ordering Guide.................................................20 |
| RF Outputs.........................................................6 |  | Bill of Materials.................................................20 |
| REVISION HISTORY | REVISION HISTORY | REVISION HISTORY |
| 7/2026-Rev. 0 to Rev. A | 7/2026-Rev. 0 to Rev. A | 7/2026-Rev. 0 to Rev. A |
| Change to Features Section............................................................................................................................1 | Change to Features Section............................................................................................................................1 | Change to Features Section............................................................................................................................1 |

12/2024-Revision 0: Initial Version

## GETTING STARTED

## SOFTWARE INSTALLATION PROCEDURE

To install the ADF4382 plug-in, take the following steps:

1. Install the latest version of the ACE software platform from the Analysis | Control | Evaluation (ACE) Software web page.
2. Scroll to the ACE Evaluation Board Plug-ins selection of the ACE web page
3. In the search bar within the ACE Evaluation Board Plug-ins section of the ACE web page, search for the ADF4382 and install the chip and board plug-ins that appear.
4. Ensure that the ADF4382 plug-ins appear when the EVADF4382SD1Z board is attached through the SDP-S connector to the PC.

## EVALUATION BOARD SETUP PROCEDURES

The EV-ADF4382SD1Z uses a single 6 V power supply with J14 and J15 banana plugs or J18 SMA connector by default. On-board low noise, low dropout (LDO) regulators are used to generate nominal 3.3 V and 5 V supplies.

Details of the power supply circuitry are given in the Power Supplies section.

To power-up the EV-ADF4382SD1Z, perform the following steps:

1. Set the voltage of the power supply to 6 V and the current limit to 1 A.
2. Connect the power cables to J14 and J15 (two banana cables) or to J18 (single SMA cable).
3. Turn on the power.

To run the ACE Software , take the following steps:

1. Select Start / All Programs / Analog Devices / ACE .
2. Under the Select Device and Connection tab, select the ADF4382 and the ADF4382 Board then appears within the Attached Hardware section.
3. When connecting the EV-ADF4382SD1Z, allow 5 seconds to 10 seconds for the label on the Status bar to change.
4. Within the ADF4382 Board plug-in, use the dropdown menu to select the ADF4382 before opening the chip plug-in.

## EVALUATION BOARD HARDWARE

The EV-ADF4382SD1Z requires the SDP-S platform that uses the EVAL-SDP-CS1Z, which is not supplied with the evaluation kit.

## POWER SUPPLIES

The EV-ADF4382SD1Z is powered by a 6 V power supply connected to the J18 SMA connector or the J14 banana plug and GND to the J15 banana plug.

The power supply circuitry has three LT3045 high performance, low noise, and low dropout (LDO) regulators and one LT3042 high performance, low noise, and LDO regulator.

Table 1. 6 V Component Placement for Power Supplies (DNI Stands for Do Not Install)

|  | V 3.3V_1 | V 3.3V_1 | V 3.3V_2 | V 3.3V_2 | V 5V_VCO | V 5V_VCO |
| - | - | - | - | - | - | - |
| 6 V Supply | R34 | R38 | R36 | R39 | R37 | R40 |
| Component | 0 Ω | DNI | 0 Ω | DNI | 0 Ω | DNI |
| Connector | J14 and J15 banana jack or J18 SMA connector | J14 and J15 banana jack or J18 SMA connector | J14 and J15 banana jack or J18 SMA connector | J14 and J15 banana jack or J18 SMA connector | J14 and J15 banana jack or J18 SMA connector | J14 and J15 banana jack or J18 SMA connector |

Table 2. External Supply Component Placement for Power Supplies (DNI Stands for Do Not Install)

|  | V 3.3V_1 | V 3.3V_1 | V 3.3V_2 | V 3.3V_2 | V 5V_VCO | V 5V_VCO |
| - | - | - | - | - | - | - |
| External Supply | R34 | R38 | R36 | R39 | R37 | R40 |
| Component | DNI | 0 Ω | DNI | 0 Ω | DNI | 0 Ω |
| Connector | J19 | J19 | J17 | J17 | J16 | J16 |

One LT3045 is used to generate 5 V to drive the VCO supply pins (V 5V\_VCO ), and the other two LT3045 regulators provide 3.3 V supplies for the 3.3 V Supply Group 1 (V 3.3V\_1 ) and 3.3 V Supply Group 2 (V 3.3V\_2 ).

The EV-ADF4382SD1Z provides the flexibility to use external 3.3 V and 5 V supplies with the component placement changes detailed in Table 2.

## EVALUATION BOARD HARDWARE

## REFERENCE INPUT

An external oscillator or signal generator signal must be applied to the REFP SMA connector (and REFN for differential configurations) in order to drive the ADF4382 reference input.

Table 3. Component Placement for Different Reference Sources

|  |  | Differential External Reference | Differential External Reference |
| - | - | - | - |
| Component | Default Single-Ended External Reference | CML/LVPECL | LVDS |
| C13 | 1 μF | 1 μF | 1 μF |
| C110 | Remove | 1 μF | 1 μF |
| R9 | 0 Ω | Remove | Remove |
| R10 | 49.9 Ω | Remove | Remove |
| R13 | Do not install | 100 Ω | 100 Ω |

Table 3 provides the required board modifications for different reference clock configuration options.

See the ADF4382 data sheet for detailed reference buffer amplitude and frequency considerations.

## EVALUATION BOARD HARDWARE

## RF OUTPUTS

The EV-ADF4382SD1Z has two pairs of SMA connectors for differential clock outputs: RFOUT1P and RFOUT1N, and RFOUT2P and RFOUT2N.

The output power of the clock output channels can be adjusted via the ACE Software individually using the RFOUT1 POWER and RFOUT POWER numeric selectors (see Figure 5).

The clock output channels can be powered down separately via the ACE Software or by hardware using the PD RFOUT 1 and PD RFOUT 2 check boxes (see Figure 5).

If only one port of a differential pair is used, terminate the complementary port with an equal load terminator (in general, a 50 Ω terminator). Refer to the ADF4382 data sheet for more information on output termination examples.

## CALIBRATION PATH

The EV-ADF4382SD1Z has two pairs of SMA connectors for the calibration path input and output: REFN\_CAL and REFP\_CAL, and RFOUTCAL\_N and RFOUTCAL\_P. The calibration path is used to measure and calibrate out the EV-ADF4382SD1Z effect on the reference to the output delay.

## LOOP FILTER

The loop filter schematic is shown in Figure 8. The fifth-order loop filter on the EV-ADF4382SD1Z is optimized for the ADF4382 low noise amplifier (LNA) reference, a 6 dBm sine-wave reference frequency of 125 MHz, a phase frequency detector (PFD) frequency of 250 MHz, and a charge pump current of 11.1 mA. A fourth-order loop filter can be used with faster slew-rate reference signals that allow the use of the delayed match amplifier (DMA) reference of the ADF4382. Refer to the ADF4382 data sheet for more information on loop filter design.

## SERIAL PERIPHERAL INTERFACE (SPI)

Connector P5 interfaces with the SDP-S or SDP-K1 to evaluate the ADF4382 using the ACE Software graphical user interface (GUI). A second connector (P2) is provided to enable use with other interface boards. This P2 connector allows a common, open source hardware (OSH)-compatible board, such as PMOD, Raspberry Pi, and Arduino, to interface directly with the EV-ADF4382SD1Z.

## EVALUATION BOARD HARDWARE

## DEFAULT CONFIGURATION

The EV-ADF4382SD1Z interfaces with the SDP-S or SDP-K1 interface boards. An external reference frequency must be applied from a suitable low noise reference source of 125 MHz frequency to the REFP connector. When the EV-ADF4382SD1Z is powered up and connected to the ACE Software, click INITIALIZE DEVICE to provide a 20 GHz output clock on the RFOUT1 channel.

Figure 2. Evaluation Board Setup Diagram

<!-- image -->

## EVALUATION BOARD SOFTWARE

The ACE Software is the main platform that is used to control the EV-ADF4382SD1Z. The ADF4382 plug-in includes user interfaces that relate to the ADF4382 and allow evaluation of the device. Use the following steps to open the main control window of the ADF4382:

1. Launch the ACE Software . With the SDP-S controller board connected to the EV-ADF4382SD1Z, the Attached Hardware section appears in the GUI, as shown in Figure 3.
2. Double-click the ADF4382 Board icon and the tab shown in Figure 4 then appears.
3. Double-click the ADF4382 icon that appears on the board GUI to open the main control window shown in Figure 5.

Figure 3. ACE Main Window, Attached Hardware (ADF4382 Evaluation Board)

<!-- image -->

<!-- image -->

## EVALUATION BOARD SOFTWARE

Figure 4. ACE ADF4382 Board Page, Device Selection

<!-- image -->

## EVALUATION BOARD SOFTWARE

## MAIN CONTROLS

The main controls are available in the high level register map shown in Figure 5. To modify registers, perform the following steps:

1. Any configuration changes must be done before initializing. The ACE Software plug-in opens with the default register settings for a 125 MHz reference frequency, 250 MHz PFD, and 20 GHz output clock frequency.
2. Click INITIALIZE DEVICE to write to all of the registers and to initialize the device (see Figure 5).
3. Modify the front panel settings as required.
4. Click APPLY CHANGES to load the modified settings to the device. Clicking this button performs the following write sequence:
- a. Programs the changes from the user.
- b. Turns on the clocks necessary for autocalibration.
- c. Triggers an autocalibration by performing a register write to Register 0x010.

If the RFOUT frequency selected is outside of the operational range, an error message appears within the WARNINGS/ERRORS section (see Figure 5).

Specific blocks can be powered down by setting the corresponding power-down check box within the POWER-DOWN section shown in Figure 5.

Figure 5. Front Panel

<!-- image -->

## EVALUATION BOARD SOFTWARE

## PHASE ADJUSTMENT

The RFOUT phase can be controlled within the PHASE ADJUST section in the ACE Software (see Figure 5). To adjust the phase, perform the following steps:

1. Click ENABLE PHASE ADJUST , to enable the phase adjust feature.
2. Type in the desired phase adjustment in picoseconds in the PHASE TIME box.
3. Select POSITIVE or NEGATIVE polarity for the written phase time using the POLARITY dropdown menu.
4. Select DISABLED in the AUTO ALIGN dropdown menu.
5. Click SEND REQUEST .

The actual phase adjustment value is then recorded in the PHASE ADJUSTMENT numeric box. Note that the PHASE TIME value in picoseconds cannot exceed the period of the RFOUT used. For calculations, see the Bleed Current Phase Adjustment section in the ADF4382 data sheet.

## FREQUENCY SWEEP

To use the ADF4382 to perform a frequency sweep set the START FREQUENCY , STOP FREQUENCY , FREQUENCY SPACING , and ADDITIONAL DELAY (ms) . If the ENABLE VCO READ BACK check box is selected, the corresponding VCOCore , VCOBand , and VCOBias of the configured frequencies is written to the VCO CALIBRATION TABLE (see Figure 6).

To perform a frequency sweep, take the following steps:

1. Set the START FREQUENCY , STOP FREQUENCY , and FREQUENCY SPACING .
2. Check off the ENABLE VCO READ BACK check box.
3. Click START/STOP SWEEP .

Alternatively, click RUN SINGLE SWEP instead to perform one frequency step on each button click.

Figure 6. ACE Frequency Sweep

<!-- image -->

## MANUAL VCO CONTROL

The ADF4382 can bypass autocalibration by manually writing predetermined VCO core, band, and bias information. The MANUAL VCO CALIBRATION section shown in Figure 6 of the ADF4382 plug-in can be used to perform an autocalibration bypass.

Take the following steps, to perform the autocalibration bypass:

1. Disable the ENABLE AUTOCALIBRATION check box by deselecting the check box.
2. Select the VCO CORE SELECTION by using the dropdown menu and check off the OVERWRITE VCO CORE check box.
3. Set the VCO BAND SELECTION value and check off the OVERWRITE VCO BAND check box.
4. Set the VCO BIAS SELECTION value and check off OVERWRITE VCO BIAS check box.
5. Click SET FREQUENCY .

Configure the VCO within the VCO CALIBRATION TABLE :

1. Click READ CURRENT VCO PARAMETERS to read the VCO parameters at the current frequency.
2. Click WRITE VCO PARAMETERS WITH INDEX to apply the VCO parameters. Use the LINE INDEX box to select the line to apply from the VCO CALIBRATION TABLE .
3. Click START/STOP WRITE ALL PARAMETERS to apply all the VCO parameters from the VCO CALIBRATION TABLE .

## EVALUATION AND TEST

To evaluate and test the performance of the ADF4382, prepare the hardware and software setup as outlined in the Evaluation Board Hardware section and the Evaluation Board Software section.

Run the software and follow the steps given in Evaluation Board Software section to open the main controls shown in Figure 5.

Click INITIALIZE DEVICE to provide a 20 GHz clock at the RFOUT1P and RFOUT1N output. Then, measure the output spectrum and single sideband phase noise on a signal analyzer.

Figure 7 shows a phase noise plot of the SMA RFOUT1P output equal to 20 GHz with a 125 MHz external reference oscillator (250 MHz PFD frequency, buffer selection: DMA buffer, and doubler: disabled).

Figure 7. Single Sideband Phase Noise of 20 GHz Output

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 8. EV-ADF4382SD1Z Schematic, ADF4382 Connections and Loop Filter

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 9. EV-ADF4382SD1Z Schematic, ADF4382 On-Board Ultra-Low Noise Oscillator (Unpopulated by default) and Calibration Path

<!-- image -->

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 10. EV-ADF4382SD1Z Schematic, ADF4382 LDO Regulators

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 11. EV-ADF4382SD1Z Schematic, ADF4382 SDP Interface

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 12. EV-ADF4382SD1Z Layer 1, Primary

<!-- image -->

Figure 13. EV-ADF4382SD1Z Layer 2, Ground

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 14. EV-ADF4382SD1Z Layer 3, Power

<!-- image -->

Figure 15. EV-ADF4382SD1Z Layer 4, Secondary

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 17. EV-ADF4382SD1Z Silkscreen, Bottom Side

<!-- image -->

## ORDERING INFORMATION

## ORDERING GUIDE

Table 4. Evaluation Boards

| Model 1 | Description |
| - | - |
| EV-ADF4382SD1Z | Evaluation Board |

1 Z = RoHS-Compliant Part.

## BILL OF MATERIALS

Table 5. Bill of Materials

| Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - |
| C1 | Ceramic capacitor, 20 pF, 250 V, 2%, C0G 0603, ultra low equivalent series resistance (ESR) | Johanson Technology | 251R14S200GV4T |
| C1 | Ceramic capacitor, 10 pF, 25 V, 5%, C0G, 0201 | Murata | GRM0335C1E100JA01D |
| C12 | Ceramic capacitor, 4.7 μF, 4 V, 20%, X6S, 0402, low ESR | TDK | C1005X6S0G475M050BC |
| C2, C3, C7, C8, C13, C18, C19 | Ceramic capacitor, 1 μF, 6.3 V, 10%, X7R, 0402 | Murata | GRM155R70J105KA12D |
| C9, C14, C15, C21 | Ceramic capacitor, 0.1 μF, 16 V, 10%, X7R, 0402 | Kemet | C0402C104K4RACTU |
| C27, C46, C48, C49 | Ceramic capacitor, 10 μF, 35 V, 10%, X7R, 1206 | Taiyo Yuden | GMK316AB7106KL-TR |
| C32, C33, C34, C35 | Ceramic capacitor, 0.1 μF, 16 V, 10%, X5R, 0201 | American Technical Ceramics | 531Z104KTR16T |
| C36, C37, C38, C43, C44, C45, C55, C68 | Ceramic capacitor, 4.7 μF, 25 V, 10%, X7R, 1206 | Kemet | C1206C475K3RACTU |
| C47 | Aluminum electrolytic capacitor, 22 μF, 63 V, 20%, 6.3mm × 7.7mm, AEC-Q200 | Sun Electronic Industries Corporation | 63CE22BS |
| C6 | Ceramic capacitor, 10 pF, 50 V, 0.5 pF, C0G, 0603, low ESR | TDK | C1608C0G1H100D080AA |
| C71 | Ceramic capacitor, 1 μF, 16 V, 10%, 0402, low ESR | TDK | C1005X6S1C105K050BC |
| CI1 | Ceramic capacitor, 10 nF, 16 V, 10%, X5R, 0603 | AVX Corporation | 0603YD103KAT2A |
| CP | Ceramic capacitor, 33 pF, 50 V, 5%, C0G, 0603 | Yageo | CC0603JRNPO9BN330 |
| DS1 | Chip light emitting diode (LED) lamp, red, 640 nm | Kingbright Electronic | APT1608LSECK/J3-PRV |
| DS2, DS3, DS4, DS5 | LED, green, 565 nm green, diffused, 1206, surface-mount device (SMD) | Lumex | SML-LX1206GW-TR |
| E1, E2 | Inductors, bead chip for power lines | Taiyo Yuden | FBMH1608HL601-T |
| J1, J16, J17, J18, J19 | Connectors, printed circuit board (PCB), SMA, straight jack, 50 Ω contact center, surface mount with thru hole legs | Amphenol RF | 132134-15 |
| J2, J3, J7, J8, J9, J10 | Connectors, PCB, 2.92 mm edge mount jack, DC, 40 GHz | Gigalane | G02SFB009 |
| J4, J5, J6, J11, J12, J13, J20, J21 | Connectors, PCB, end launch, SMA edge mount square | Emerson Network Power | 142-0761-811 |
| J14, J15 | Connectors, PCB, banana jack, female, non-insulated, THT, swage, 0.218 inches length | Keystone Electronics | 575-4 |

## ORDERING INFORMATION

Table 5. Bill of Materials (Continued)

| Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - |
| L1, L2, L3, L4, L5, L6 | Inductors, RF chip, unshielded, 1.4 nH, 0.2 nH, 100 MHz, 1.1 A, 0.019 Ω DC resistance (DCR), AEC-Q200 | Murata | LQW15AN1N4C1ZD |
| P1, P8 | Connectors, PCB, 3 position, male, unshrouded, single row straight, 2.54 mm pitch, 5.84 mm post height, 5.08 mm solder tail | Samtec Inc. | TSW-103-08-T-S |
| P2 | Connector, PCB, 10 position, female, HDR, elevated socket dual row straight, 0.64 mm 2 post, 9.65 mm solder tail, 2.5 4mm pitch | Samtec Inc. | ESQ-105-24-L-D |
| P5 | Connector, PCB, vertical type receptacle for SDP breakout board, for EMC test use, alt_symbols | HRS | FX8-120S-SV(21) |
| R1 | Resistor, SMD, 931 Ω, 1%, 1/10 W, 0603, AEC-Q200 | Panasonic | ERJ-3EKF9310V |
| R10, R60 | Resistors, SMD, 49.9 Ω, 1%, 1/10 W, 0402, AEC-Q200 | Panasonic | ERJ-2RKF49R9X |
| R23, R24, R25, R116 | Resistors, SMD, 619 Ω, 1%, 1/10 W, 0402, AEC-Q200 | Panasonic | ERJ-2RKF6190X |
| R4, R7, R14 | Resistors, SMD, 0.1 Ω, 1%, 1/3 W, 0603, AEC-Q200 | Panasonic | ERJ-3BWFR100V |
| R140, R144, R149, R150, R151, R152 | Resistors, SMD, 1.5 kΩ, 1%, 1/16 W, 0402, AEC-Q200 | Stackpole Electronics, Inc. | RMCF0402FT1K50 |
| R5, R15, R35 | Resistors, SMD, 0 Ω, jumper, 1/10 W, 0603, AEC-Q200 | Panasonic | ERJ-3GEY0R00V |
| R16, R28 | Resistors, SMD, 100 Ω, 1%, 1/10 W, 0402, AEC-Q200 | Panasonic | ERJ-2RKF1000X |
| R18, R46 | Resistors, SMD, 33.2 kΩ, 1%, 1/10 W, 0603, AEC-Q200 | Panasonic | ERJ-3EKF3322V |
| R2 | Resistor, SMD, 51.1 kΩ, 1%, 1/10 W, 0603, AEC-Q200 | Panasonic | ERJ-3EKF5112V |
| R20, R31, R32, R50, R51, R53, R57 | Resistors, SMD, 200 kΩ, 1%, 1/10 W, 0402, AEC-Q200 | Panasonic | ERJ-2RKF2003X |
| R9, R21, R22, R30, R33, R58 | Resistors, SMD, 0 Ω jumper, 1/10 W, 0402, AEC-Q200 | Panasonic | ERJ-2GE0R00X |
| R3, R56 | Resistors, SMD, 100 kΩ, 1%, 1/10 W, 0402 AEC-Q200 | Panasonic | ERJ-2RKF1003X |
| R34, R36, R37 | Resistors, SMD, 0 Ω, 5%, 1/4 W, 1206, AEC-Q200 | Vishay | CRCW12060000Z0EA |
| R41, R61 | Resistors, SMD, 49.9 kΩ, 1%, 1/10 W, 0603, AEC-Q200 | Panasonic | ERJ-3EKF4992V |
| R42 | Resistor, SMD, 30 Ω, 0.5%, 1/16 W, 0603 | Susumu Co., Ltd. | RR0816Q-300-D |
| R59 | Resistor, SMD, 499 Ω, 1%, 1/10 W, 0603, AEC-Q200 | Panasonic | ERJ-3EKF4990V |
| R6 | Resistor, SMD, 1 Ω, 5%, 1/10 W, 0603, AEC-Q200 | Panasonic | ERJ-3GEYJ1R0V |
| RZ | Resistor, SMD, 330 Ω, 5%, 1/10 W, 0603, AEC-Q200 | Panasonic | ERJ-3GEYJ331V |
| TP1, TP2, TP3, TP4, TP9, TP10, TP11 | Connectors, PCB, test point, yellow | Components Corporation | TP-104-01-04 |
| TP7, TP8 | Connectors, PCB, solder terminal turrets for clip leads | Mill-Max | 2308-2-00-80-00-00-07-0 |
| U1 | IC, microwave wideband synthesizer with integrated VCO, prelim | Analog Devices | ADF4382BCCZ |

## ORDERING INFORMATION

## Table 5. Bill of Materials (Continued)

| Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - |
| U2, U5, U7 | IC, 20 V, 500 mA, ultra-low noise, ultra- high power supply rejection ratio (PSRR) linear regulator | Linear Technology | LT3045EDD#PBF |
| U3 | IC, 32 kb serial EEPROM | Microchip Technology | 24LC32A-I/MS |
| U4 | IC, 20 V, 200 mA, ultra-low noise, ultra- high PSRR RF linear regulator | Analog Devices | LT3042EDD#PBF |

<!-- image -->

ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Analog Way, Wilmington, MA 01887-2356, U.S.A. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates  and  in-house  consultants.  The  Evaluation  Board  is  NOT  sold  to  Customer;  all  rights  not  expressly  granted  herein,  including  ownership  of  the  Evaluation  Board,  are  reserved  by  ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed. All Analog Devices products contained herein are subject to release and availability.

<!-- image -->