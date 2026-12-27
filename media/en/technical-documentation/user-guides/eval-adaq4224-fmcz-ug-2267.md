<!-- lastmod 2024-10-09 -->
<!-- image -->

## Evaluating the ADAQ4224 24-Bit, 2 MSPS, µModule Data-Acquisition Solution

## FEATURES

- Evaluation board for the ADAQ4224
- On-board voltage reference and complete power solution
- On-board clock source and level translators
- ACE software for configuration and data analysis (time and frequency domain)
- FMC-LPC system board connector Zedboard compatible

## EVALUATION BOARD KIT CONTENTS

- EVAL-ADAQ4224-FMCZ evaluation board
- Micro-SD memory card (with adapter) containing system board boot software and Linux OS

## EQUIPMENT NEEDED

- PC running Windows ®  10 or higher
- Digilent Zedboard with +12 V wall adapter power supply
- Precision signal source (APx555 or APx2722 or SR1)
- SMA Cable (input to evaluation board)
- Standard USB A to Micro-USB cable
- Band-pass filter suitable for 24-bit testing (value based on signal frequency)

## SOFTWARE NEEDED

- [Analysis | Control | Evaluation (ACE) Software](https://www.analog.com/en/design-center/evaluation-hardware-and-software/evaluation-development-platforms/ace-software.html)
- ADAQ4224 ACE plug-in

## GENERAL DESCRIPTION

The EVAL-ADAQ4224-FMCZ board enables quick and easy performance evaluation of the ADAQ4224, a 24-bit, 2 MSPS μModule ® data-acquisition system in package (SiP) solution. The ADAQ4224 combines critical passive components and signal processing blocks necessary for optimum precision performance:

- A 24-bit, 2 MSPS, successive approximation register (SAR) analog-to-digital converter (ADC)
- A low-noise, high-bandwidth programmable instrumentation amplifier
- A second-order anti-aliasing filter
- A low-noise, low-distortion, high-bandwidth ADC driver
- An electrically isolated, I 2 C compatible temperature sensor
- A 1.8 V low dropout (LDO) regulator

The EVAL-ADAQ4224-FMCZ board can be directly interfaced with Digilent Zedboard by a 160-pin FMC connector, as shown in Figure 1. The EVAL-ADAQ4224-FMCZ board has the necessary support

- circuitry for the operation and control of the ADAQ4224.

Full specifications on the ADAQ4224 are available in the ADAQ4224 data sheet available from Analog Devices, Inc., and must be consulted with this user guide when using the EVALADAQ4224-FMCZ board.

UG-2267

## TABLE OF CONTENTS

| Features................................................................ | 1 |
| - | - |
| Evaluation Board Kit Contents...............................1 |  |
| Equipment Needed................................................1 |  |
| Software Needed...................................................1 |  |
| General Description...............................................1 |  |
| EVAL-ADAQ4224-FMCZ Connection with Zedboard............................................................. | 3 |
| Evaluation Board Hardware...................................4 |  |
| Reference...........................................................4 |  |
| Power Supplies.................................................. | 5 |
| Analog Inputs..................................................... | 5 |
| Link Configuration for Different Gain Options.....6 |  |
| Zedboard Link Configurations............................6 |  |
| Evaluation Board Software....................................7 |  |
| ACE Installation Procedure................................7 |  |
| Evaluation Board Setup Procedure....................... | 8 |

## REVISION HISTORY

9/2024-Revision 0: Initial Version

| Evaluation Board Setup Procedure....................8 |  |
| - | - |
| ACE Software Operation....................................... | 9 |
| Launching the Software......................................9 |  |
| Description of Analysis Tab................................9 |  |
| Waveform Tab.................................................... | 9 |
| FFT Tab..............................................................9 |  |
| Histogram Tab..................................................10 |  |
| Description of INL Analysis Tab........................10 |  |
| Temperature Sensor Attributes.........................10 |  |
| ADAQ4224 Evaluation Board Software Troubleshooting..............................................11 |  |
| ADAQ4224 Hardware Troubleshooting............11 |  |
| Evaluation Board Schematics and Silkscreens... | 16 |
| Ordering Information............................................21 |  |
| Bill of Materials.................................................21 |  |

## EVAL-ADAQ4224-FMCZ CONNECTION WITH ZEDBOARD

Figure 1. EVAL-ADAQ4224-FMCZ Connection with Zedboard

<!-- image -->

## EVALUATION BOARD HARDWARE

Figure 2 shows the simplified EVAL-ADAQ4224-FMCZ block diagram. The EVAL-ADAQ4224-FMCZ board consists of one µModule (U1, ADAQ4224), a choice of a 4.096 V reference (LTC6655, U12 or ADR4540, U2), an on-board power supply to generate necessary supply rails using the LT3999 (U3), the LT3487 (U6), the ADP7142 (U7), the ADP7182 (U5), the ADP7112 (U4, U14, U21), the LTC1983 (U22), the ADP7183 (U5), and the clock distribution circuits.

Figure 18 to Figure 20 shows the EVAL-ADAQ4224-FMCZ board schematics.

## REFERENCE

The ADR4540 and LTC6655 are two options available on-board for the 4.096 V reference voltage. There is an option to cascade an external reference buffer ADA4807-1 to the internal reference buffer through the REFIN pin of the ADAQ4224.

Figure 2. Simplified Evaluation Board Block Diagram

<!-- image -->

## EVALUATION BOARD HARDWARE

## POWER SUPPLIES

The EVAL-ADAQ4224-FMCZ board is powered by a single 12 V rail coming from Zedboard FMC connector by default, which enables single supply operation. When the Zedboard is powered-up, DS1 LED indicates that the +12 V supply from the FMC connector is on. This 12 V input is converted to the other necessary power supply rails on the board. For the power components used to generate necessary supply rails for the ADAQ4224 and other support circuitry, see Table 1.

The LT3999 is a low noise, push-pull DC/DC driver that provides isolated power in a small solution footprint.

The LT3487, a dual-channel switching regulator, generates a positive and a negative output. The outputs are then connected to the ADP7142 and ADP7182, respectively, to generate the +18 V/-18 V rails. The ADP7112 is a low-noise linear regulator with fixed and adjustable outputs. The ADP7112 generates the +5 V, +3.3 V, and +1.8 V voltage rails.

The VSS\_FDA of the ADC driver is connected to ground (0 V) by default. There is an option to connect the VSS\_FDA to -1 V, which is the voltage from the combination of the LTC1983 charge pump-inverter and the ADP7183 linear regulator.

Table 1. Default Power Supplies Available on the EVAL-ADAQ4224-FMCZ

| Power Supply Rails | Power Components Used | Rails for ADAQ4224 and Support Circuitry |
| - | - | - |
| ±18 V | LT3999, LT3487, ADP7142, ADP7182 | ADAQ4224 |
| +5 V | LT3999, ADP7112 | ADAQ4224, ADR4540, LTC6655, ADA4807-1 |
| +3.3 V | LT3999, ADP7112 | ADAQ4224, Clock Circuitry |
| +1.8 V (VIO) | LT3999, ADP7112 | ADAQ4224 |
| -1.0 V | LT3999, ADP7112, LTC1983, ADP7183 | ADAQ4224 |

The EVAL-ADAQ4224-FMCZ board is powered up by the Zedboard by default. Do the following steps to power up the EVALADAQ4224-FMCZ board when not connected to +12 V on the Zedboard:

1. Connect the Pin 1 and Pin 2 of JP1 using a 0 Ω resistor (see Figure 18).
2. Connect the EVAL-ADAQ4224-FMCZ board to the Zedboard by the 160-pin FMC connector.
3. Connect the USB and the +12 V power adapter to the Zedboard.
4. Connect the +12 V bench power supply to the 12 V test point on the EVAL-ADAQ4224-FMCZ board (see Figure 3). Connect the bench supply ground to the GND test point, as shown in Figure 3.
5. Power up the bench top supply. The +12 V supply rail draws approximately 180 mA.

The EVAL-ADAQ4224-FMCZ board is now ready to use. Ensure that the recommended software and drivers are installed. For more details on using the ADAQ4224 ACE plug-in, see the Evaluation Board Software section.

Figure 3. EVAL-ADAQ4224-FMCZ External Supply Connection

<!-- image -->

## ANALOG INPUTS

The analog input signal is applied on the VIN+ and VIN-, sub-miniature version A (SMA) connectors of the EVAL-ADAQ4224-FMCZ board. The differential input signal flows through a low-pass RC filter and then to the ADAQ4224. The input voltage range and gain of the ADAQ4224 is set through the ACE software by changing the scale attribute, as shown in Figure 11. For the scale value setting and the corresponding gain and input ranges, see Table 3. When not using ACE, the gain can be manually set through jumpers P1 and P2, as shown in Table 3.

Note that by default, the EVAL-ADAQ4224-FMCZ board is setup to accept the (±12 V) differential input signals at VIN+ and VINby SMA connectors. If a single-ended bipolar input is desired, such as ±12 V, the EVAL-ADAQ4224-FMCZ board can be used by grounding one of the inputs and the other is used as single ended input.

A low-distortion audio precision signal source (such as APx555/2700 series or SR1) is recommended for testing the AC and DC performance of the ADAQ4224. A precision signal source may require additional filtering and specific connectors or cables.

Table 2. Jumper Details with Factory Default Setting

| Link | Default | Function | Comment |
| - | - | - | - |
| JP1 | Pin 2 and Pin 3 shorted | Board Main Power Supply Source | Board power supply comes from the Zedboard by default. Short Pin 1 and Pin 2 for an external bench power supply. |
| P1 | Pin 1 and Pin 2 shorted | A0 Gain Control | Gain is set through ACE. |
| P2 | Pin 1 and Pin 2 shorted | A1 Gain Control | Gain is set through ACE. |
| P4 | Pin 1 and Pin 2 shorted | EEPROM Write Protect Control | P4 position sets the write protection on the EEPROM. Write protect is disabled by default. |

## EVALUATION BOARD HARDWARE

## LINK CONFIGURATION FOR DIFFERENT GAIN OPTIONS

Multiple link options must be set correctly for appropriate gain configuration of the EVAL-ADAQ4224-FMCZ board. Table 3 and Figure 4 show the different P1 and P2 link configurations with the corresponding analog front-end gains. Remove R37 and R39 when the gain is manually controlled by P1 and P2 jumpers and not through the software.

Figure 4. P1 and P2 Settings

<!-- image -->

## ZEDBOARD LINK CONFIGURATIONS

Ensure that the Zedboard boot configuration jumpers are set to use the SD card, as shown in Figure 5. To avoid potential issues, ensure that the Zedboard VADJ SELECT = 2.5 V, as shown in Figure 6.

Figure 5. Zedboard Boot Link Configuration

<!-- image -->

900

Figure 6. Zedboard VADJ Link Setting

<!-- image -->

Table 3. Input Voltage Range, Gain vs. Scale Value

| Scale Attribute Value | Gain (V/V) | Input Voltage Range (REFIN = 4.096 V) | P1/P2 Manual Setting |
| - | - | - | - |
| 0.00146843 | 1/3 | ±12.28 V | P1 = short Pin 2 to Pin 3, P2 = short Pin 2 to Pin 3. |
| 0.000878906 | 5/9 | ±7.37 V | P1 = short Pin 1 to Pin 2, P2 = short Pin 2 to Pin 3. |
| 0.000219726 | 20/9 | ±1.84 V | P1 = short Pin 2 to Pin 3, P2 = short Pin 1 to Pin 2. |
| 0.000073242 | 20/3 | ±0.61 V | P1 = short Pin 1 to Pin 2, P2 = short Pin 1 to Pin 2. |

## EVALUATION BOARD SOFTWARE

## ACE INSTALLATION PROCEDURE

Download the ACE evaluation software from the EVAL-ADAQ4224FMCZ evaluation board kit page. Install the software on a PC before using the EVAL-ADAQ4224-FMCZ board. Download the ADAQ4224 ACE plug-in from the EVAL-ADAQ4224-FMCZ board product page or from the plug-in manager in ACE.

Do the following steps to complete the installation process:

1. Install the ACE evaluation software. The installation steps are described on the ACE Getting Started wiki page.
2. Verify that the latest version of the software is installed in the ACE sidebar. Click Check For Updates option, as shown in Figure 7.
3. Install the ADAQ4224 ACE plug-in. The ACE Quickstart - Using ACE and Installing Plug-ins wiki page shows the plug-in installation guide.

Figure 7. Updating ACE

<!-- image -->

## EVALUATION BOARD SETUP PROCEDURE

Figure 8. Evaluation Board Setup

<!-- image -->

## EVALUATION BOARD SETUP PROCEDURE

Figure 8 shows a diagram of the evaluation setup for the EVALADAQ4224-FMCZ board.

After installing the ACE software, do the following steps to setup the EVAL-ADAQ4224-FMCZ board and the Zedboard:

1. Ensure that all configuration links are in the appropriate positions for both the EVAL-ADAQ4224-FMCZ board and the Zedboard. For more details, see Figure 4 to Figure 6.
2. Insert the micro-SD card included in the EVAL-ADAQ4224FMCZ board kit into the Zedboard.
3. Connect the EVAL-ADAQ4224-FMCZ board securely to the 160-pin FMC connector on the Zedboard. The EVALADAQ4224-FMCZ board does not require an external bench top supply by default.
4. Connect the Zedboard to the PC using the USB cable included in the Zedboard kit.
5. Connect the +12 V wall adapter from the Zedboard kit to an outlet.

## ACE SOFTWARE OPERATION

## LAUNCHING THE SOFTWARE

After the EVAL-ADAQ4224-FMCZ board and the Zedboard are properly connected to the PC using a USB cable, do the following steps to launch the ACE evaluation software:

1. From the Start menu of the PC, click All Programs &gt; Analog Devices &gt; ACE &gt; ACE.exe to open the ACE software main window, as shown in Figure 9.
2. Connect the EVAL-ADAQ4224-FMCZ board and the Zedboard to the PC, as shown in Figure 8 and in the Evaluation Board Setup Procedure section.
3. Turn on SW8 on the Zedboard and wait for LD7 to start blinking. The ADAQ4224 Eval board icon appears in the Attached Hardware section on the ACE software main window, as shown in Figure 9.
4. Double-click ADAQ4224 Eval Board icon to open the Board view tab, as shown in Figure 10.
5. Double-click ADAQ4224 chip icon in the Board view tab to open the Chip view tab, as shown in Figure 11. The user can set the sampling frequency, calibration registers, and the gain on the Chip view tab. Click Restore Software Defaults button to change back to the default settings.
6. Figure 12.
7. Double-click TEMP SENSE chip icon in the Board view tab to open the Temperature Sensor Chip view tab, as shown in
6. Click Proceed to Analysis button to open Analysis tab. In the Analysis tab, the data capture displays as a waveform, an FFT, and in a histogram, as shown from Figure 13 to Figure 15.
7. For INL and DNL analysis, go back to the Chip view tab and click Proceed to INL Analysis button. On the CAPTURE and INL Analysis pane, set the sampling frequency, no. of samples, no. of iterations, truncation, and units. Before doing an INL analysis, modify the EVAL-ADAQ4224-FMCZ and install R67 and remove R59. This connects the VSS\_FDA pin of the ADAQ4224 to the -1 V supply. After the INL capture is done, the user can view the results in then INL and DNL views, as shown in Figure 16 and Figure 17.

## DESCRIPTION OF ANALYSIS TAB

The Analysis tab allows the user to showcase the performance of the ADAQ4224. Before performing any measurements, set the values in Capture Settings (see the CAPTURE pane) and Single Tone Analysis and Two Tone Analysis (see the ANALYSIS pane).

## Capture Pane

The CAPTURE pane contains the Capture Settings . These settings are reflected into the ADAQ4224 registers automatically before data capture.

The Effective Sample Frequency field allows the user to set the sampling rate of the ADAQ4224 µModule. The default maximum sampling frequency is 2 MSPS.

The No. of Samples drop-down menu allows the user to select the number of samples per capture.

The Coherency Calculator field calculates the frequency setting for the signal source to have a coherent capture with the ADAQ4224.

## Results Pane

The RESULTS pane shows the relevant performance calculations specific to the selected capture tab whether it is in waveform, FFT, or in histogram. For more details, see the RESULTS pane from Figure 13 to Figure 15.

## Analysis Pane

The ANALYSIS pane contains the General Settings section, which allows the user to set up the preferred configuration of the FFT analysis, that includes how many tones are analyzed. The fundamental strategy is set manually.

The Windowing section allows the user to select the Window type used in the FFT analysis, set the Number of Harmonics , and set the number of Fundamental Bins , Harmonic Bins , DC Bins , and Worst Other Bins that must be included.

The Single Tone Analysis section allows the user to select the Single Tone Fundamental frequency included in the FFT analysis.

The Two Tone Analysis section allows the user to select the First Fundamental and Second Fundamental frequency included in the FFT analysis.

## WAVEFORM TAB

The Waveform tab displays the discrete data vs. time with the results, as shown in Figure 13.

The waveform graph shows each successive sample of the µModule. The user can zoom in on and pan over the waveform graph using the embedded waveform tools above the graph.

Under the display units drop-down menu, select Codes above the waveform graph to select whether graph displays in units of Codes, Hex, or Volts. The axis controls are dynamic.

When either y-scale dynamic or x-scale dynamic is selected, the corresponding axis width automatically adjusts to show the entire range of µModule results after each batch of samples.

## FFT TAB

The FFT tab displays fast Fourier transform (FFT) information for the last batch of samples gathered, as shown in Figure 14.

When performing an FFT analysis, the RESULTS pane shows the Noise and Distortion performance of the ADAQ4224. SNR and other noise performance measurements, such as SINAD , Dynamic Range , noise density ( Noise / Hz ), and SFDR , are shown in the Noise section. The THD measurements, as well as the major

## ACE SOFTWARE OPERATION

harmonics contributing to the THD performance, are shown in the Distortion section.

## HISTOGRAM TAB

The Histogram tab contains the Histogram graph and the RESULTS pane, as shown in Figure 15. The RESULTS pane displays the information related to the DC performance. The Histogram graph displays the number of hits per code within the sampled data. This graph is useful for DC analysis and indicates the noise performance of the device.

## DESCRIPTION OF INL ANALYSIS TAB

The INL Analysis tab allows the user to showcase the linearity performance of the ADAQ4224. Before performing any measurements, set the Capture Settings and INL Settings in the CAPTURE and INL ANALYSIS pane, respectively, as shown in Figure 16 and Figure 17. To perform linearity test, apply a +0.5 dBFS amplitude sinusoidal signal from a precision signal source at the VIN+ and VIN- SMA inputs of the EVAL-ADAQ4224-FMCZ board. VSS\_FDA also needs to be connected to the on-board -1 V supply.

## TEMPERATURE SENSOR ATTRIBUTES

The temperature sensor is configured on the Temperature Sensor Chip view, as shown in Figure 12. The temperature values in the attributes are expressed in m°C.

## pec (R/W)

PEC is disabled by default. Write 1 to enable the PEC.

## update\_interval (R/W)

The update\_interval attribute sets the conversion rate of the temperature sensor, which is 1 sample/second by default. Available conversion period options are in millisecond values which are 125, 250, 1000, 16000, 32000, and 64000.

## enable (R/W)

The enable attribute sets the one shot bit on the Configuration/Status register (0x02) of the temperature sensor. The default value for the one shot bit is 1.

## input (R)

The input attribute is the temperature value in m°C. Click Read All and the temperature value updates.

## max (R/W)

The max attribute is the overtemperature threshold value. The default max value is 100000 m°C.

## min (R/W)

The min attribute is the undertemperature threshold value. The default min value is -40000 m°C.

## max\_hyst (R/W)

The max\_hyst attribute is the hysteresis high-threshold value. The default max\_hyst value is 90000 m°C.

## min\_hyst (R/W)

The min\_hyst attribute is the hysteresis low-threshold value. The default min\_hyst value is -30000 m°C.

## max\_alarm (R)

The max\_alarm attribute is the status of the overtemperature bit on Configuration/Status register (0x02) of the temperature sensor.

## min\_alarm (R)

The min\_alarm attribute is the status of the undertemperature bit on the Configuration/Status register (0x02) of the temperature sensor.

## resolution (R/W)

The resolution attribute sets the resolution of the temperature data. The default value is 62, which sets the resolution to 62.5 m°C. Other options are 250 m°C, 500 m°C, and 1000 m°C.

## ACE SOFTWARE OPERATION

## ADAQ4224 EVALUATION BOARD SOFTWARE TROUBLESHOOTING

To troubleshoot the ADAQ4224 evaluation board software, do the following steps:

1. Install the ACE software and ADAQ4224 plug-in before connecting the hardware to the PC (for more details, see the ACE Installation Procedure section).
2. Restart the ACE software after the plug-in is installed or updated from the Plug-in Manager.
3. When the user turns on the Zedboard, the LD0 LED blinks on the Zedboard, which indicates that the hardware is booted up correctly.
4. If the EVAL-ADAQ4224-FMCZ board does not function, then make sure that the EVAL-ADAQ4224-FMCZ board is connected securely to the Zedboard and that the Zedboard is recognized in the Device Manager .

## ADAQ4224 HARDWARE TROUBLESHOOTING

To troubleshoot the hardware, do the following steps:

1. Check that the +12 V power is applied through the FMC connector. DS1 LED lights up when the +12 V supply is connected.
2. Using a voltmeter, measure the voltage present at each of the test points: V DDH (+18 V), V SSH (-18 V), VDD\_FDA (+5 V), VSS\_FDA (-1 V), 3P3V (+3.3 V), V IO (+1.8 V), and V REF (+4.096 V).
3. Launch the ACE software and read the data. If nothing happens, exit the software.
4. Power down the EVAL-ADAQ4224-FMCZ board and relaunch the software.
5. When no data is readback, confirm that the EVAL-ADAQ4224FMCZ board is connected to the Zedboard and that the EVALADAQ4224-FMCZ board is recognized in the Device Manager .

Figure 9. ACE Software Main Window

<!-- image -->

## ACE SOFTWARE OPERATION

Figure 10. ADAQ4224 Board View Window

<!-- image -->

Figure 11. ADAQ4224 Chip View Window

<!-- image -->

<!-- image -->

## ACE SOFTWARE OPERATION

Figure 12. Temperature Sensor Chip View Window

<!-- image -->

Figure 13. Analysis Tab, Waveform Display (1 kHz, -0.5 dBFS Input Signal)

<!-- image -->

## ACE SOFTWARE OPERATION

Figure 14. Analysis Tab, FFT Display

<!-- image -->

Figure 15. Analysis Tab, Histogram Display (Grounded Inputs)

<!-- image -->

<!-- image -->

## ACE SOFTWARE OPERATION

Figure 16. INL Analysis Tab, INL View

<!-- image -->

Figure 17. INL Analysis Tab, DNL View

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND SILKSCREENS

Figure 18. EVAL-ADAQ4224-FMCZ Power Section

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND SILKSCREENS

Figure 19. EVAL-ADAQ4224-FMCZ Reference Circuitry and ADAQ4224

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND SILKSCREENS

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND SILKSCREENS

<!-- image -->

Figure 21. EVAL-ADAQ4224-FMCZ Silkscreen, Top Layer

Figure 22. EVAL-ADAQ4224-FMCZ Silkscreen, Bottom Layer

<!-- image -->

Figure 23. EVAL-ADAQ4224-FMCZ, Top Layer 1

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND SILKSCREENS

Figure 24. EVAL-ADAQ4224-FMCZ, Ground Layer 2

<!-- image -->

025

Figure 25. EVAL-ADAQ4224-FMCZ, Power Layer 3

<!-- image -->

Figure 26. EVAL-ADAQ4224-FMCZ, Bottom Layer 4

<!-- image -->

## ORDERING INFORMATION

BILL OF MATERIALS

Table 4. Bill of Materials for EVAL-ADAQ4224-FMCZ

| Quantity | Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - | - |
| 3 | 12 V, GND, VP1 | PCB connectors, solder terminal turrets for clip leads | Mill-Max | 2308-2-00-80-00-00-07-0 |
| 1 | A3 | IC-ADI, 180 MHz rail-to-rail I/O amplifier | Analog Devices, Inc. | ADA4807-1ARJZ-R7 |
| 15 | C1, C2, C4, C8, C15, C22, C30, C31, C37, C38, C39, C40, C41, C42, C44 | Ceramic capacitors, 0.1 μF, 50 V, 10%, X7R, 0603 | AVX | 06035C104KAT2A |
| 2 | C3, C10 | Ceramic capacitors, 10 μF, 25 V, 10%, X7R, 1210, AEC-Q200 | Murata | GCM32ER71E106KA57L |
| 10 | C11, C12, C19, C24, C36, C49, C72, C77, C78, C81 | Ceramic capacitors, 1 μF, 16 V, 10%, X7R, 0603 | AVX | 0603YC105KAT2A |
| 8 | C6, C14, C16, C17, C21, C25, C32, C74 | Ceramic capacitors, 2.2 μF, 50 V, 10%, X7R, 0805 | Taiyo Yuden | UMK212BB7225KG-T |
| 2 | C18, C33 | Ceramic capacitors, 10 μF, 35 V, 10%, X7R, 1206 | Taiyo Yuden | GMK316AB7106KL-TR |
| 1 | C20 | Ceramic capacitor, 27 pF, 50 V, 5%, C0G, 0603 | Phycomp (Yageo) | 2238 867 15279 |
| 1 | C35 | Ceramic capacitor, low ESR, 10 pF, 50 V, ±0.5 pF, C0G, 0603 | TDK | C1608C0G1H100D080A A |
| 6 | C43, C45, C46, C47, C48, C90 | Ceramic capacitors, 0.1 μF, 25 V, 10%, X7R, 0603 | Kemet | C0603C104K3RACTU |
| 4 | C5, C7, C76, C80 | Ceramic capacitors, 10 μF, 25 V, 20%, X5R, 0603 | Murata | GRM188R61E106MA73D |
| 2 | C50, C51 | Ceramic capacitors, low ESR, 0.01 μF, 50 V, 5%, C0G, 0603, AEC-Q200 | TDK | CGA3E2C0G1H103J080 AA |
| 2 | C75, C82 | Ceramic capacitors, low ESR, 4.7 μF, 10 V, 10%, X7S, 0603 | TDK | C1608X7S1A475K080AC |
| 1 | C79 | Ceramic capacitor, 0.01 μF, 10 V, 10%, X7R, 0603 | Wurth Elektronik | 8.85E+11 |
| 1 | C9 | Ceramic capacitor, low ESR, 47 μF, 25 V, 20%, X5R, 1206 | TDK | C3216X5R1E476M160A C |
| 2 | D1, D2 | Diodes, 2.0 A, low VF SCHOTTKY barrier rectifier | Diodes Inc. | DFLS240L-7 |
| 1 | D3 | Silicon Zener diode | Central Semiconductor | CMHZ5236B PBFREE |
| 2 | DS1, DS2 | LED green clear chips SMD | Lite-On Technology | LTST-C190GKT |
| 2 | E1, E2 | Ferrite beads, 33 Ω, 100 MHz, 6 A, 25%, 0.009 Ω, 1206 | Murata | BLM31PG330SN1L |
| 1 | E3 | Ferrite bead, DC resistance (DCR) (max) 0.150 Ω, 1 A | TDK | MPZ1608B471ATA00 |
| 5 | GND0, GND1, GND2, GND3, TMP_GND | PCB test-points, black | Vero Technologies | 20-2137 |
| 1 | J1 | PCB connector, SMA connector jack, female socket, 50 Ω, surface mount with through hole solder | Amphenol RF | 132134-15 |
| 1 | JP1 | Resistor, SMD, 0 Ω, jumper, 1/10 W, 0402, AEC- Q200 | Panasonic | ERJ-2GE0R00X |
| 3 | L1, L2, L3 | Power inductors, SMD, 15 μH, shielded, 20%, 0.94 A, 0.260 Ω | Coilcraft | LPS4018-153MRC |
| 3 | P1, P2, P4 | PCB connectors, micro low-profile terminal strips assembly | Samtec | FTS-103-01-F-S |
| 1 | P3 | PCB connector, 160-position connector array, male pins, surface mount, gold contact finish, for KITT RF application, use alternate symbol | Samtec | ASP-134604-01 |
| 22 | R2, R6, R7, R8, R10, R13, R14, R16, R19, R24, R25, R27, R28, R37, R39, R47, R57, R59, R65, R68, R69, R75 | Resistors, SMD, precision power, 0 Ω, jumper, 1/10 W, 0603, AEC-Q200 | Vishay | CRCW06030000Z0EA |
| 1 | R11 | Resistor, SMD, 19.6 kΩ, ±0.5%, 1/16 W, 0603, | Susumu Co., Ltd. | RR0816P-1962-D-29C |
| 1 | R12 | Resistor, SMD, 270 kΩ, ±1%, 1/10 W, 0603, AEC- Q200 | Vishay | CRCW0603270KFKEA |

## ORDERING INFORMATION

Table 4. Bill of Materials for EVAL-ADAQ4224-FMCZ (Continued)

| Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - |
| R15 | Resistor, SMD, 768 kΩ, ±1%, 1/10 W, 0603, AEC- Q200 | Panasonic | ERJ-3EKF7683V |
| R17 | Resistor, SMD, 20 kΩ, ±0.01%, 1/10 W, 0603, AEC- Q200 | Stackpole Electronics, Inc. | RNCF0603TKT20K0 |
| R18 | Resistor, SMD, 280 kΩ, ±1%, 1/10 W, 0603, AEC- Q200 | Panasonic | ERJ-3EKF2803V |
| R20 | Resistor, SMD, 715 kΩ, ±1%, 1/10 W, 0603, AEC- Q200 | Vishay | CRCW0603715KFKEA |
| R21 | Resistor, SMD, 0 Ω, 1/8 W, 0805, AEC-Q200 | Panasonic | ERJ-6GEY0R00V |
| R22 | Resistor, SMD, sulfur resistant, 7.5 kΩ, ±0.1%, 0.15 W, 0603, AEC-Q200 | Vishay | PAT0603E7501BST1 |
| R23 | Resistor, SMD, high precision, high stability, 15 kΩ, ±0.1%, 1/10 W, 0603 | Yageo | RT0603BRB0715KL |
| R29 | Resistor, SMD, 49.9 Ω, ±1%, 1/10 W, 0603, AEC- Q200 | Panasonic | ERJ-3EKF49R9V |
| R3 | Resistor, SMD, 36.5 kΩ, ±1%, 1/10 W, 0603, AEC- Q200 | Panasonic | ERJ-3EKF3652V |
| R30, R34, R35, R38 | Resistors, SMD, pulse proof, 33 Ω, ±1%, 1/3 W, 0603, AEC-Q200 | Vishay | CRCW060333R0FKEAH P |
| R31, R32, R49 | Resistors, SMD, 1 kΩ, ±1%, 1/10 W, 0603, AEC- Q200 | Panasonic | ERJ-3EKF1001V |
| R33, R36, R40, R41, R42, R50, R51 | Resistors, SMD, 10 kΩ, ±1%, 1/10 W, 0603, AEC- Q200 | Panasonic | ERJ-3EKF1002V |
| R4 | Resistor, SMD, high-power pulse proof, 49.9 kΩ, ±1%, 1/3 W, 0603, AEC-Q200 | Vishay | CRCW060349K9FKEAH P |
| R43, R45 | Resistors, SMD, 1 MΩ, ±1%, 1/8 W, 0805, AEC- Q200 | Panasonic | ERJ-6ENF1004V |
| R44, R46 | Resistors, SMD, sulfur resistant, high stability, 10 Ω, ±0.1%, 0.21 W, 0603, AEC-Q200 | Vishay | TNPW060310R0BEEA |
| R55 | Resistor, SMD, high reliability, 100 Ω, ±0.1%, 1/10 W, 0603, AEC-Q200 | Panasonic | ERA-3AEB101V |
| R66 | Resistor, SMD, 2.4 kΩ, ±1%, 1/10 W, 0603, AEC- Q200 | Panasonic | ERJ-3EKF2401V |
| R9 | Resistor, SMD, 0 Ω, 1/10 W, 0805 | Multicomp (SPC) | MC01W08050R |
| T1 | Isolation power transformer, turns ratio 2CT:1CT, 1.16 μH, 2500 V RMS | Pulse Electronics | PH9085.021NLT |
| U1 | IC-ADI, 24-bit, 2 MSPS, μModule data-acquisition solution | Analog Devices, Inc. | ADAQ4224BBCZ |
| U10 | IC, translator, bidirectional, 2-bit per element 3-state output, 10-lead MicroPak | Onsemi | FXL2T245L10X |
| U12 | IC-ADI, 0.25 ppm noise, low-drift precision references, 4.096 V OUT | Analog Devices, Inc. | LTC6655BHMS8-4.096#P BF |
| U14 | IC-ADI, low noise, CMOS LDO linear regulator, 1.2 | Analog Devices, Inc. | ADP7112ACBZ-1.2-R7 |
| U15, U17, U18 | OUT IC TinyLogic ® ultra-high speed (UHS) inverters | Onsemi | NC7SZ04P5X |
| U16 | IC-TTL flip flops, D-type, positive edge | Onsemi | NL17SZ74USG |
| U2 | IC-ADI, ultra-low noise, high-accuracy, 4.096 V voltage reference | Analog Devices, Inc. | ADR4540CRZ |
| U21 | IC-ADI, low noise, CMOS LDO linear regulator, 3.3 | Analog Devices, Inc. | ADP7112ACBZ-3.3-R7 |
| U22 | V OUT IC-ADI, 0.1 A, regulated charge-pump inverters in ThinSOT | Analog Devices, Inc. | LTC1983ES6-3#TRMPBF |

## ORDERING INFORMATION

Table 4. Bill of Materials for EVAL-ADAQ4224-FMCZ (Continued)

| Quantity | Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - | - |
| 1 | U23 | IC-ADI, ultra-low noise, high PSRR, low dropout linear regulator, 1.0 V OUT | Analog Devices, Inc. | ADP7183ACPZN1.0-R7 |
| 2 | U9, U25 | IC translators, bidirectional | Onsemi | FXLH42245MPX |
| 1 | U3 | IC-ADI, low noise, 1 A, 1 MHz push-pull DC/DC driver with duty cycle control | Analog Devices, Inc. | LT3999EDD#PBF |
| 1 | U4 | IC-ADI, low noise, CMOS LDO linear regulator, 5.0 V OUT | Analog Devices, Inc. | ADP7112ACBZ-5.0-R7 |
| 1 | U5 | IC-ADI, low noise, linear regulator, adjustable output voltage | Analog Devices, Inc. | ADP7182ACPZN-R7 |
| 1 | U6 | IC-ADI, boost and inverting switching regulator for CCD bias | Analog Devices, Inc. | LT3487EDD#TRPBF |
| 1 | U7 | IC-ADI, low noise, CMOS LDO linear regulator | Analog Devices, Inc. | ADP7142ACPZN-R7 |
| 1 | U8 | EEPROM memory IC, 2 kb (256 × 8), 2.5 V/3.3 V/5 V, I 2 C | ST Microelectronics | M24C02-DRDW8TP/K |
| 2 | VIN+, VIN- | PCB connectors, jack assembly end launch, SMA, 62 mils board thickness, for 10 mils and 30 mils board thickness, use alternate symbols | Cinch | 142-0701-851 |
| 1 | VSS_FDA | PCB connector, red PC test point | Keystone Electronics | 5000 |
| 1 | Y1 | IC, crystal clock oscillator | Connor Winfield | CWX813-100.0M |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but  not  limited  to  soldering  or  any  other  activity  that  affects  the  material  content  of  the  Evaluation  Board.  Modifications  to  the  Evaluation  Board  must  comply  with  applicable  law,  including  but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

<!-- image -->