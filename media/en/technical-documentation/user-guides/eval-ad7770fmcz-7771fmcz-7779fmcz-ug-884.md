<!-- lastmod 2017-07-20 -->
<!-- image -->

## EVAL-AD7770FMCZ/EVAL-AD7771FMCZ/EVAL-AD7779FMCZ User Guide UG-884

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the AD7770, AD7771, and AD7779 8-Channel, 24-Bit, Simultaneous Sampling, Sigma-Delta ADCs with Power Scaling

## FEATURES

Full featured evaluation board for the AD7770, AD7771, and AD7779

PC control in conjunction with the Analog Devices, Inc., SDP, EVAL-SDP-CH1Z

PC software control and data analysis Time and frequency domain Standalone hardware capability

## ONLINE RESOURCES

Evaluation Kit Contents

EVAL-AD7770FMCZ/EVAL-AD7771FMCZ/ EVAL-AD7779FMCZ evaluation board

[AD777x evaluation software](ftp://ftp.analog.com/pub/evalcd/ad777x/)

Documents Needed

AD7770, AD7771, and AD7779 data sheet

[EVAL-AD7770FMCZ/EVAL-AD7771FMCZ/](http://www.analog.com/EVAL-AD7771FMCZ?doc=EVAL-AD7770FMCZ-7771FMCZ-7779FMCZ-UG-884.pdf)

[EVAL-AD7779FMCZ user guide](http://www.analog.com/EVAL-AD7779FMCZ?doc=EVAL-AD7770FMCZ-7771FMCZ-7779FMCZ-UG-884.pdf)

Required Software

[AD777x evaluation software](ftp://ftp.analog.com/pub/evalcd/ad777x/)

## EQUIPMENT NEEDED

EVAL-AD7770FMCZ/EVAL-AD7771FMCZ/ EVAL-AD7779FMCZ evaluation board

System demonstration platform (SDP)-high speed (SDP-H1) controller board (EVAL-SDP-CH1Z) DC/AC signal source (Audio Precision or similar)

USB cable

PC running Windows 7 with USB 2.0 port An Internet connection may be required on a PC running Windows 8.1 or Windows 10 External 9 V supply (for standalone use)

## GENERAL DESCRIPTION

The EVAL-AD7770FMCZ/EVAL-AD7771FMCZ/ EVAL-AD7779FMCZ evaluation kit features the AD7770, AD7771, and AD7779 24-bit, analog-to-digital converters (ADCs). The board interfaces with the system demonstration platform SDP-H1 controller board (EVAL-SDP-CH1Z). The SDP-H1 controller board supplies power to the EVALAD7770FMCZ/EVAL-AD7771FMCZ/EVAL-AD7779FMCZ evaluation board and also connects to a PC running a Windows® operating system via a USB cable. The AD777x evaluation software fully configures the AD7770, AD7771, and AD7779 device register functionality and provides dc and ac time domain analysis in the form of waveform graphs, histograms, and associated noise analysis for ADC performance evaluation.

The EVAL-AD7770FMCZ/EVAL-AD7771FMCZ/EVALAD7779FMCZ evaluation board allows the user to evaluate the features of the ADC. The user PC software executable controls the AD7770, AD7771, and AD7779 over the USB cable through the SDP-H1 controller board.

Full specifications for the AD7770, AD7771, or AD7779 are available in the AD7770, AD7771, or AD7779 data sheets and should be consulted in conjunction with this user guide when working with the evaluation board.

## UG-884

| TABLE OF CONTENTS |
| - |
| Features .............................................................................................. 1 |
| Online Resources.............................................................................. 1 |
| Equipment Needed........................................................................... 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Evaluation Board Photograph......................................................... 3 |
| Evaluation Board Quick Start Guide ............................................. 4 |
| Analog Inputs and Front-End Circuit ........................................... 5 |
| Evaluation Board Hardware............................................................ 6 |
| Device Description....................................................................... 6 |
| Hardware Link Options............................................................... 6 |
| Serial Configuration Interface .................................................... 9 |
| Evaluation Board Software............................................................10 |
| Software Installation ..................................................................10 |
| REVISION HISTORY |
| 7/2017-Rev. Ato Rev. B Added AD7771...................................................................Universal Added EVAL-AD7771FMCZ............................................Universal |
| 9/2016-Rev. 0 to Rev.A |
| Added EVAL-AD7770FMCZ............................................Universal Changes to Figure 2.......................................................................... 4 |
| Changes to Device Description Section ........................................ 6 |
| Changes to Software Installation Section.................................... 10 |
| Added Figure 5; Renumbered Sequentially ................................ 10 |
| Input Configuration Pop-Up Buttons Section............................ 12 Changes to SAR Configuration Section ...................................... 17 |

2/2016-Revision 0: Initial Version

| Launching the Software............................................................. 11 |
| - |
| Software Operation ........................................................................ 12 |
| Overview of the Main Window................................................ 12 |
| Configuration Tab...................................................................... 12 |
| Waveform Tab............................................................................. 14 |
| Analysis Tab ................................................................................ 15 |
| SAR Tab ....................................................................................... 17 |
| Register Map Tab........................................................................ 19 |
| Exiting the Software................................................................... 19 |
| Evaluation Board Schematics and Layout................................... 20 |
| Ordering Information.................................................................... 30 |
| Bill of Materials........................................................................... 30 |

## EVALUATION BOARD PHOTOGRAPH

Figure 1. EVAL-AD7770FMCZ Evaluation Board with SDP-H1 Controller Board

<!-- image -->

13550-001

UG-884

## EVALUATION BOARD QUICK START GUIDE

To begin using the evaluation board, take the following steps:

1. Ensure that the evaluation board is disconnected from the USB port of the PC. Install the AD777x evaluation software from the CD included in the evaluation board kit. Restart the PC after the software installation is complete. (For complete software installation instructions, see the Software Installation section.)
2. Connect the SDP-H1 board to the evaluation board: CON J4 of the SDP-H1 board adapts to the receiving socket on the EVAL-AD7770FMCZ/EVAL-AD7771FMCZ/ EVAL-AD7779FMCZ printed circuit board (PCB).

9V WALL WART, LDO BYPASS OPTIONS

3. Ensure that the boards are connected firmly together.
4. By default, the power for the evaluation board is supplied from the SDP-H1 controller board. A number of power options available; see Table 3 for more information.
5. Connect the SDP-H1 board to the PC using the supplied USB cable.
6. Launch the AD777x evaluation software from the Analog Devices subfolder in the Programs menu.

The pin control mode is not directly supported in the Rev. H version of the software.

Figure 2. Hardware Configuration-Setting Up the EVAL-AD7770FMCZ

<!-- image -->

13550-002

## ANALOG INPUTS AND FRONT-END CIRCUIT

As shown in Figure 2, the AIN0± to AIN7± analog Σ-Δ inputs are available on SMB or terminal block inputs. The AUXIN± inputs to the auxiliary successive approximation register (SAR) converter are available through the SMB inputs.

Figure 2 shows these connectors to the ADC input terminals. Each analog input differential pair has a second-order RC filter option and common-mode option to center the input signal at (AVDD1 + AVSSx)/2. An option is available to place an additional VCM buffer in U8 to add drive strength and also gain, attenuation, or filtering to this VCM signal. Channel 7 has the option to evaluate an external drive amplifier using an amplifier surfboard, to be plugged on J7/J10. The SL3, SL4, SL19, and SL20 solder link options select between applying the AIN±7 analog inputs directly to the RC filter and ADC, or to the surfboard inputs.

The evaluation board includes a buffer (AD8659) connected to AIN±0 and AIN±2, and a multiplexer that can be connected to the AIN0± to AIN7± Σ-Δ inputs when the SAR is used for redundancy. If this function is required, solder a 0 Ω, 0402 size resistor to the unpopulated resistor footprints (see Figure 17 for more details), and move SL22 and SL23 to Position A.

The default configuration of the board is as follows:

- Connect the input signal from the input terminals through the second-order RC filter (do not populate) to the ADC channels.
- The board accepts ac signals from -1.25 V to +1.25 V.
- The ADR441 2.5 V, low noise reference is used by default, allowing a differential input range of 0 V to 2.5 V on each input.
- No external buffers are populated.

## EVALUATION BOARD HARDWARE DEVICE DESCRIPTION

The AD7770, AD7771, and AD7779 is an 8-channel, simultaneously sampled, 24-bit, Σ-Δ ADC with an additional diagnostics 12-bit SAR. The AD7770, AD7771, and AD7779 offers one ADC per channel with synchronized sampling.

To cater to application specific ADC power scaling requirements, the user can select either the high resolution mode or low power mode. In high resolution mode, the AD7770 operates at 32 kSPS maximum, the AD7771 operates at 128 kSPS maximum, and the AD7779 operates at 16 kSPS maximum. In low power mode, the AD7770 operates at 8 kSPS maximum, the AD7771 operates at 32 kSPS, and the AD7779 operates at 8 kSPS maximum.

The AD7770, AD7771, and AD7779 also provides a low latency, sinc3 filter for digital filtering. The notches of the digital filter are automatically set to remove harmonics at the sampling frequency and the programmable gain amplifier (PGA) chopping frequency.

The sample rate converter allows the user to fine tune the decimation rate to maintain a number of samples per line cycle for varying input frequencies. Choosing a low output data rate increases the dynamic range, reducing the noise. Decimation rates can be programmed via the AD777x evaluation software.

Table 1. Default Link and Solder Link Options for Power Supply

Embedded analog functionality on each ADC channel eases system design. The AD7770, AD7771, and AD7779 has a fully buffered PGA on each channel to reduce analog input current. The AD7770, AD7771, and AD7779 also has a reference buffer on each channel, with different operation modes to minimize both the input current from the reference and the reference noise.

Full specifications for the AD7770, AD7771, or AD7779 are available in the AD7770, AD7771, or AD7779 data sheets and should be consulted in conjunction with this user guide when working with the evaluation board. Full details on the EVALSDP-CH1Z are available on the Analog Devices, Inc., website at http://www.analog.com/eval-SDP-H1.

## HARDWARE LINK OPTIONS

The default power link options are listed in Table 1, Table 2, and Table 3. The evaluation board can be powered by different sources, as described in Table 1. By default, the supply required for the evaluation board comes from the SDP-H1 controller board. The supply is regulated by the on-board ADP5070 switched mode power supply (SMPS), which generates the dual supply, and the ADP7118 and the ADP7182 low dropout (LDO) regulators reduce noise and generate the low noise, regulated, positive and negative rails.

| Link No. | DefaultOption | Description |
| - | - | - |
| MAIN_SUPPLY | A | Unregulated input voltage source selection. Position A: the unregulated supply to the on-board LDOs is taken from the SDP-H1 12V supply. Position B: the unregulated external supply to the on-board LDOs is taken from the J5 9V wall wart input or from the J6 connector. |
| SL1 | A | IOVDD supply selection. Position A: IOVDD is supplied from the SDP-H1 board. Set to 3.3V by default. Position B: IOVDD is supplied from ADP7118 3.3 V, precision LDO. Position C: EXT_IOVDD. IOVDD can be supplied from Pin 3 of the J17 terminal block (1.8V to 3.3 V). The SDP-H1 only supports 3.3V logic. If IOVDD is operated below 3.3 V, populate the U6 buffer to avoid electrical problems. |
| SLP1 | A | AVDD1 supply selection. Position A: AVDD1is taken from U14, the ADP7118 LDO. See SLP6 for more options. Position B: AVDD1 is taken from Pin 1 of J3, AVDD1 external supply. |
| SLP2 | A | AVDD2 supply selection. Position A: AVDD2is taken from U14, the ADP7118 LDO. See SLP6 for more options. Position B: AVDD2 is taken from Pin 1 of the J17 external source. |
| SLP3 | A | AVDD4 supply selection. Position A: AVDD4is taken from U14, the ADP7118 LDO. See SLP6 for more options. Position B: AVDD4 is taken from Pin 2 of the J17 external source. |
| SLP6 | A | On-board regulated positive rail selection. Position A: 1.65 V. Use this option for dual-supply operation. Position B: 3.3 V. Use this option for single-supply operation. |
| SL24 | A | Regulated negative rail selection. Position A: AVSSx is taken from U15, the ADP7182 1.65V LDO. Use this option for dual-supply operation. Position B: AGND. Use this option for single-supply operation. Position C: AVSSx is supplied by Pin 2 of J3, the AVSSx external supply. |

## EVAL-AD7770FMCZ/EVAL-AD7771FMCZ/EVAL-AD7779FMCZ User Guide

## Table 2. AFE Options

| Link No. | DefaultOption | Description |
| - | - | - |
| SL22 | B | SAR AUX+ input selection. Position A: AUXIN+is connected to the on-board multiplexer, which is controlledbytheAD7770, AD7771, and AD7779 GPIO pins. If the multiplexer needs to be used, solder the unpopulated resistor that connects the multiplexer inputs to the Σ-∆ ADCinputs.The evaluation boardincludes an opampconnectedtoChannel0and Channel 2of the Σ-∆ ADC. Position B: direct connection from source to AUXIN+ SMB connector. |
| SL23 | B | SAR AUX- input selection. Position A: AUXIN- is connected to the on-board multiplexer which is controlled by the AD7770/AD7771/AD7779 GPIO pins. If the multiplexer needs to be used, solder the unpopulated resistor that connects the multiplexer inputs to the Σ-∆ ADCinputs.The evaluationboardincludesanopampconnectedto Channel0andChannel 2ofthe Σ-∆ ADC. Position B: direct connection from source to AUXIN- SMB connector. |
| SL3, SL19 | A | AIN7+ input driver selection. Position A: direct connection from source to AIN7+. Position B: the J7 and J10 surfboard connection drives the analog inputs. |
| SL4, SL20 | A | AIN7- input driver selection. Position A: direct connection from source to AIN7-. Position B: the J7 and J10 surfboard connection drives the analog inputs. |
| SLP5 | A | ADR441 external voltage reference supply selection. Position A: the reference is powered by the ADP5070. Use this option if the board is powered by the on-board regulators. Position B: the reference is powered by the AVDD1supply. Use this option if the board is powered by J3 and J17. |
| SL2 | A | Voltage reference selection. Position A: the ADR441 is used as a voltage reference. Position B: the internal reference of the AD7770, AD7771, and AD7779 is used. Position C: the ADR441 is buffered and used as a reference. Open: an external voltage reference can be connected to the AD7779_REF SMB connector. |
| SL25 | A | Common-mode voltage output (V CM ) selection. Position A:V CM signal to analog front-end signal is AGND. Use this option for dual-supply operation. Position B: theVCMpin is buffered through the U8 output. Position C: theV CM signal to the analog front end is taken directly from the AD7770, AD7771, and AD7779 VCMpin. Open: an externalV CM signal can be connected to the AD7779_VCM SMB connector. |

## Table 3. Digital Connections

| Link No. | DefaultOption | Description |
| - | - | - |
| K0 to K15 | Inserted | Digital input/output solder links. These links are inserted by default for unbuffered digital input/output connection between the controller board and the evaluation board. Remove and insert U6 for buffered digital inputs/outputs. |
| SL5, SL6 | A | Data interface format selection.The evaluation software only supports SPI control mode. The default condition is SPI configuration. See the AD7770, AD7771, and AD7779 data sheets for more information. |
| SL7 | Inserted | SL7 provides a path between the SYNC_OUT and SYNC_IN pins. The user can provide an asynchronous start signal to the device. On the next MCLK falling edge, the AD7770, AD7771, and AD7779 outputs a SYNC_OUT signal, which is synchronous to the MCLK. This signal synchronizes multiple AD7770, AD7771, and AD7779 devices or resets the SD modulators when phase compensation is used. |
| SL8 | A | Clock selection. Position A: the CLK_SEL pin is pulled low and selects the CMOSclock. Position B: the CLK_SEL pin is pulled high and selects the crystal oscillator placed in Y1. To select this crystal oscillator, remove the SL9 connections and insert R69 and R70. |
| SL9 | A | CMOS clock input selection: Position A: the on-boardCMOS clock is selected (Y2). Position B: J2 can be used to provide an external CMOSclock through the SMB input terminal. Position C: MCLK is supplied from the J1 connector. |

## UG-884 EVAL-AD7770FMCZ/EVAL-AD7771FMCZ/EVAL-AD7779FMCZ User Guide

| Link No. | DefaultOption | Description |
| - | - | - |
| SL10, SL11, SL13 | A | GPIO/mode pins. In SPI control mode, Pin 13 to Pin 16 act as GPIOs. See the AD7770, AD7771, and AD7779 data sheets for more information about additional functionality of these pins for hardware sample rate update source. Position A: Pin 13 to Pin 16 are connected to the GPIOx net that controls the on-board multiplexer, or can be used to update the SRC (R153 needs to be populated with a 0 Ωresistor). In pin control mode, Pin 13 to Pin 16 (along with SL12) are used to set up the configuration of the device. For more information on GPIO configuration or pin control mode, see the AD7770, AD7771, and AD7779 data sheets. Position B: Pin 13 to Pin 16 are connected to IOVDD. Position C: Pin 13 to Pin 16 are connected to DGND. |
| SL12 | A | Alert/mode pin. In SPI control mode, this pin operates as an alert flag. Position A: error flag. This pin is connected to the J1 and J4 connectors. See SL21 for more details. In pin control mode, this pin becomes the Mode 3 input pin. Used in conjunction with the GPIO/mode pins to set up the device configuration. See the AD7770, AD7771, and AD7779 data sheets for more details. Position B: the pin is connected to IOVDD. Position C: the pin is connected to DGND. |
| SL14 | A | CONVST_SAR selection. In SPI control mode, this link selects the conversion signal source. Position A: the SAR ADC is controlled through the J1 connector. In pin control mode, CONVST_SAR (Pin 17), along with SL5 and SL6, set up the serial interface used to read back the conversions from the Σ-∆ ADC. Position A: CONVST_SAR (Pin 17) is connected to IOVDD. Position B: CONVST_SAR (Pin 17) is connected to DGND. |
| SL15, SL16, SL17 | A | SPI data interface lines. In SPImode configuration, SCLK, SDI, and SDO are used as digital interface pins. Position A: the SPI data interface lines are connected to the FMC-LPC connector. In pin control mode, these pins define the DCLK frequency used to read back the Σ-∆ data through the DOUT interface. See the AD7770, AD7771, and AD7779 data sheets for more details. Position B: IOVDD. Position C: DGND. |
| SL18 | A | SPI data interface line. In SPImode configuration, CS (Pin 18) is used as a digital interface pin. Position A: CS (Pin 18) is connected to the FMC-LPC connector. In pin control mode, CS (Pin 18) acts as an alert pin. Position B: error flag, CS (Pin 18) is connected to the J1 and J4 connectors. See SL21 for more details. |
| SL21 | A | Alert connection. Position A: SPI control mode. Position B: pin control mode. |

## On-Board Connectors

Table 4 provides information about the external connectors on the EVAL-AD7770FMCZ/EVAL-AD7771FMCZ/ EVAL-AD7779FMCZ.

Table 4. On-Board Connectors

| Connector | Function |
| - | - |
| J1 | General connector for debugging purpose or to connect an external controller |
| J2 | MCLK connector, supplies the external square wave clock |
| J3 | External power supply connector |
| J4 | FMC connector |
| J5 | External power supply connector |
| J6 | External 9V wall wart connection |
| J7 | Channel 7 surfboard evaluation header |
| J8, J9 | 8-pin connector for input to Channel 0 through Channel 3 |
| J10 | Channel 7 surfboard evaluation header |
| J13, J14 | 8-pin connector for input to Channel 4 through Channel 7 |
| J15 | External power supply, supplies all rails independent of LDO supplies |

UG-884

## SERIAL CONFIGURATION INTERFACE

The AD7770, AD7771, and AD7779 can be configured by the field programmable gate array (FPGA) via a 4-wire SPI interface. Format 0 and Format 1 must be shorted to Position A for this mode to be active.

To operate the EVAL-AD7770FMCZ/EVAL-AD7771FMCZ/ EVAL-AD7779FMCZ evaluation board in standalone mode,

1. Connect a power supply (see Table 1 for options).
2. Connect the digital signal processor (DSP), microcontroller, or FPGA to the J1 interface connector.

## EVALUATION BOARD SOFTWARE SOFTWARE INSTALLATION

The EVAL-AD7770FMCZ/EVAL-AD7771FMCZ/

EVAL-AD7779FMCZ evaluation kit includes software on a CD. Click the setup.exe file from the CD to run the installer. The default installation location for the software is

C:\Program Files\Analog Devices\EVAL-AD777xFMCZ .

Install the evaluation software before connecting the evaluation board and SDP-H1 board to the USB port of the PC to ensure that the evaluation system is correctly recognized when it is connected to the PC.

There are two sections to the installation:

- [AD777x evaluation software installation](ftp://ftp.analog.com/pub/evalcd/ad777x/)
- SDP-H1 board drivers installation

Place the software and drivers in the appropriate locations by proceeding through all of the installation steps. Connect the SDP-H1 board to the PC only after the software and drivers are installed. The installer may prompt for permission to make changes to the computer. Click Yes to proceed (see Figure 3).

13550-003

Figure 3. User Account Control Permission Dialog Box

<!-- image -->

A security warning may appear as part of the SDP-H1 controller board driver installation. Click Install to proceed with the installation of the driver (see Figure 4). Without this confirmation, the software cannot operate correctly.

<!-- image -->

13550-004

Figure 4. EVAL-SDP-CB1Z Drivers Installation Confirmation Dialog Box

On a PC running Windows 8.1 or Windows 10, the following window may appear with a prompt to install .NET Framework 3.5. If so, an Internet connection may be required to complete the installation. Click Download and install this feature to complete the installation.

13550-104

Figure 5. .NET Framework 3.5 Installation Prompt

<!-- image -->

After installation is complete, connect the evaluation board to the SDP-H1 controller board. Connect the SDP-H1 controller board via the USB cable to the computer. Follow these steps to verify that the SDP-H1 controller board driver is installed and working correctly:

1. Allow the Found New Hardware Wizard to run.
2. After the drivers are installed, check that the board has connected correctly by looking at the Device Manager of the PC. The Device Manager can be found by right clicking My Computer , selecting Manage , then Device Manager from the list of System Tools (see Figure 6).
3. The SDP-H1 board appears under ADI Development Tools as Analog Devices SDP-H1 or similar. The installation is complete.

<!-- image -->

## LAUNCHING THE SOFTWARE

The AD777x evaluation software can be launched when the evaluation board and the SDP-H1 controller board are correctly connected to the PC.

To launch the software, take the following steps:

1. From the Start menu, click Programs , Analog Devices , and then AD777x . The main window of the software then displays (see Figure 7).
2. If the AD7770, AD7771, and AD7779 evaluation system is not connected to the USB port via the SDP-H1 board when the software is launched, the Select Interface… dialog box appears. Connect the evaluation board to the USB port of the PC, wait a few seconds, and then click the green arrows to rescan the USB ports. When the connection is established, click Work Online to proceed.

<!-- image -->

13550-006

Figure 7. Select Interface Dialog Box

## SOFTWARE OPERATION

Figure 8. Configuration Tab of the AD7779 Evaluation Software

<!-- image -->

## OVERVIEW OF THE MAIN WINDOW

The main window of the software displays the significant control buttons and analysis indicators of the evaluation board software (see Figure 8). Depending on which evaluation board is connected to the PC, the software title at the top of the window displays the corresponding device (AD7770, AD7771, or AD7779). The main window is divided into five tabs.

## CONFIGURATION TAB

## General Configuration

The general configuration controls (Label 2 in Figure 8) define the voltage reference, external clock, the output data rate, number of samples, and if the sigma delta (ΣΔ) is read continuously or one time only.

When changing the ODR (SPS) value, click away from the field to process the update. The software programs the sample rate converter (SRC) registers accordingly.

Click SD Sample to acquire samples from the AD7770, AD7771, and AD7779.

## Σ∆ ADC Diagnostic Pop-Up Button

The ΣΔ ADC diagnostic pop-up button (Label 3) selects the internal diagnostic inputs from the multiplexer. This input is common for all eight ADCs.

## SD Input Configuration Pop-Up Buttons

The SD input configuration pop-up buttons (Label 4) select the ADC gain, enable the diagnostic mux to be the input for the channel (Rx), disable the SD channel, or configure the channel to monitor the voltage reference. Clicking this button selects the SD reference as AVDD3/AVSSx for all channels and the input diagnostic mux as the input for this channel.

## Reference Voltage Pop-Up Buttons

The reference voltage pop-up buttons (Label 5) set the reference voltage used for calculating the results in the Waveform and Histogram tabs. The evaluation board has an external 2.5 V ADR441 reference; however, this reference can be bypassed using this pop-up button, and the user can change the external reference voltage value to ensure correct calculation of results in the Waveform and Histogram tabs. Internal reference and reference buffers can be selected using these pop-up buttons. If AVDD3/AVSSx is selected as the reference, the REF (V) value must be updated accordingly.

## Regulators Pop-Up Button

The regulators pop-up button (Label 6) allows the user to overdrive the internal LDOs externally, and also provides information about the error detected on the regulators.

13550-007

## SD Errors Pop-up Buttons

The SD errors pop-up buttons (Label 7) show the errors detected on the SD channel.

## Gain, Offset, and Phase Pop-up Buttons

The gain, offset, and phase pop-up buttons (Label 8) allow the user to calibrate the offset and gain of each specific SD channel. After the phase compensation updates, click START to apply the change.

## START Button

Clicking START (Label 9) generates a pulse on the START pin to reset the internal sinc filter, which ensures that any update on the phase compensation register is correctly applied.

## Control Configuration Pop-Up Button

The control configuration pop-up button (Label 10) allows the user to configure features such as the power mode (must be set to high power mode, unless a different clock is provided), the common-mode voltage (VCM), the internal oscillator, and the mode to update the ODR (SRC registers).

It is recommended not to change the SRC load source (Bit 7 in the SRC\_UPDATE register, Address 0x064), because SRC\_LOAD\_ SOURCE can only be enabled via the GUI. Setting Bit 7 of Address 0x064 enables updating SRC via the hardware, which is not supported on the current evaluation board.

The SRC register can be updated manually; however, the update is not reflected in the ODR (SPS) field.

Errors related to the memory map appear in this pop-up.

## Error Test Pop-Up Button

The error test pop-up button (Label 11) enables and disables the different error checkers implemented in the AD7770, AD7771, and AD7779.

## Data Output Interface Pop-Up Button

The data output interface pop-up button (Label 12) adjusts the DOUT header and driver strength.

## SPI Interface Pop-Up Button

The SPI interface pop-up button (Label 13) adjusts the various parameters for the SPI and shows any SPI errors.

## SAR Input Pop-Up Button

The SAR input pop-up button (Label 14) allows the user to select the input signal for the SAR ADC.

## SAR Power Pop-Up Button

The SAR power pop-up button (Label 15) enables and disables the SAR ADC. If the SAR is disabled, the SAR input mux is disabled as well.

## Status Bar

The status bar (Label 16) displays the status of the board and indicates if the board is busy and cannot perform any other action.

## WAVEFORM TAB

## Waveform Graph and Controls

The data waveform (Label 18) shows each successive sample of the ADC output. The control tools (Label 20) in the graph allow the user to zoom in on the data. Change the scales on the graph by typing values into the x-axis and y-axis.

## Analysis Channel

The noise/waveform analysis section (Label 24) and histogram graph show the analysis of the channel selected via the Analysis Ch drop-down box (Label 19).

## Channel Selection

The channel selection control (Label 21) allows the user to choose which channels display on the data waveform. It also shows the analog inputs for that channel labeled next to the on and off controls. These controls only affect the display of the channels and do not have any effect on the channel settings in the ADC register map.

## EVAL-AD7770FMCZ/EVAL-AD7771FMCZ/EVAL-AD7779FMCZ User Guide

Figure 9. Waveform Tab of the AD7779 Evaluation Software

<!-- image -->

## Display Units and Axis Controls

Use the Display Units drop-down box (Label 22) to select whether the data graph displays in units of voltages or codes. This affects both the waveform graph and the histogram graph. The axis controls can be switched between dynamic and fixed. When dynamic is selected, the axis automatically adjusts to show the entire range of the ADC results after each batch of samples. When fixed is selected, the user can program the axis ranges manually, and the ranges do not adjust automatically after each sample batch.

If the value is selected as hex, the x-axis of the graph shows the original data (twos complement). Due to the limitations of the software, the number shows as signed 32 bits rather than signed 24 bits.

## Save Data

Click Save (Label 23) to save the samples to an external file.

## Waveform Analysis

The Waveform Analysis section (Label 24) displays the results of the noise analysis for the selected analysis channel. The rms noise is only applicable with a constant dc value.

13550-008

13550-009

Figure 10. Analysis Tab of the AD7779 Evaluation Software

<!-- image -->

## Channel Selection

The Analysis Ch control (Label 30) allows the user to choose which channels display on the data waveform. It also shows the analog inputs for that channel labeled next to the on and off controls. These controls only affect the display of the channels and do not have any effect on the channel settings in the ADC register map.

## FFT Window Selection

The FFT window control allows the user to choose which external windowing method to apply to calculate the discrete Fourier transform.

## ANALYSIS TAB

## FFT Graph and Histogram Selection

Use the FFT/histogram selection box (Label 26) to select between histogram and frequency analysis of the data.

## FFT Graph and Controls

The FFT graph (Label 27) shows the fast Fourier transform of the sampled signal. Note that the windows applied is the 7-term Blackman Harris. The frequency is displayed on the x-axis and the amplitude is graphed on the y-axis. Use the control tools (Label 28) to zoom in on the data. Harmonic content can be selected by clicking Show Harmonic Content .

## Analysis Channel

The noise/waveform analysis section (Label 29) and the FFT graph show the analysis of the channel selected via the Analysis Ch control (Label 30).

## EVAL-AD7770FMCZ/EVAL-AD7771FMCZ/EVAL-AD7779FMCZ User Guide

Figure 11. Histogram Tab of the AD7779 Evaluation Board Software

<!-- image -->

## Histogram Analysis

The Histogram Analysis section (Label 32) shows the analysis of the channel selected via the Analysis Ch control.

13550-010

## Histogram and Controls

The data histogram (Label 31) shows the number of times each sample of the ADC output occurs. The control tools in the graph allow the user to zoom in on the data. Change the scales on the graph by typing values into the x-axis and y-axis.

Figure 12. SAR Waveform Tab of the AD7779 Evaluation Software

<!-- image -->

## Analysis Channel

The noise/waveform analysis section (Label 39) and histogram graph show the analysis of the channel selected via the Analysis Ch control.

## SAR Configuration

The SAR configuration controls (Label 37) allow the user to define the number of samples and the through output rate.

## SAR Sample

Click SAR Sample (Label 38) to gather samples from the SAR. By clicking SAR Sample , the GUI configures the SPI interface to read back the data from the SAR. When the data is read back, the SPI is configured to read back data from the register map. Before clicking SAR Sample , enable the SAR using the SAR input pop-up button.

## SAR TAB

When the SAR ADC is enabled through the SAR power pop-up button (Label 15 in Figure 8), the SAR tab allows the user to sample and analyze data from the SAR ADC.

## FFT Graph and Waveform Selection

Use the FFT/waveform selection box (Label 34) to select between waveform and frequency analysis of the data.

## Waveform Graph and Controls

The data waveform (Label 35) shows each successive sample of the ADC output. The control tools (Label 36) in the graph allow the user to zoom in on the data. Change the scales on the graph by typing values into the x-axis and y-axis.

13550-011

## EVAL-AD7770FMCZ/EVAL-AD7771FMCZ/EVAL-AD7779FMCZ User Guide

Figure 13. SAR FFT Tab of the AD7779 Evaluation Software

<!-- image -->

## Analysis Channel

The noise/waveform analysis section (Label 42) and FFT graph show the analysis of the channel selected via the Analysis Ch control.

13550-012

## FFT Graph and Controls

The FFT graph (Label 40) shows the fast Fourier transform of the sampled signal. The frequency is displayed on the x-axis and the amplitude is graphed on the y-axis. Use the control tools (Label 41) to zoom in on the data. Harmonic content can be selected by clicking Show Harmonic Content .

Figure 14. Register Map and Configuration

<!-- image -->

## Documentation

The Documentation section (Label 47) contains the documentation for the register and bitfield selected in the register tree (Label 44).

## Save and Load

The Save and Load buttons (Label 48 and Label 49) allow the user to save the current register map setting to a file and load the setting from the same file.

## EXITING THE SOFTWARE

To exit the software, click the close button at the top, right corner of the main window.

## REGISTER MAP TAB

## Register Tree

The register tree (Label 44) shows the full register map in a tree control. Each register is shown. Click the expand button next to each register to show all the bitfields contained within that register.

## Register Control

The Register control (Label 45) allows the user to change the individual bits of the register selected in the register tree (Label 44). Click on each bit to toggle the value, or program the register value directly into the number control field on the right.

## Bitfields List

The Bitfields list (Label 46) shows all the bitfields of the register selected in the register tree (Label 44). The values can be changed using the drop-down box or by entering a value directly into the number control on the right.

13550-013

## EVALUATION BOARD SCHEMATICS AND LAYOUT

Figure 15. Evaluation Board Schematic-Page 1

<!-- image -->

Rev. B | Page 20 of 32

## EVAL-AD7770FMCZ/EVAL-AD7771FMCZ/EVAL-AD7779FMCZ User Guide UG-884

Figure 16. Evaluation Board Schematic-Page 2

<!-- image -->

Figure 17. Evaluation Board Schematic-Page 3

<!-- image -->

13550-016

Figure 18. Evaluation Board Schematic-Page 4

<!-- image -->

Rev. B | Page 23 of 32

Figure 19. Evaluation Board Schematic-Page 5

<!-- image -->

13550-019

Figure 20. Evaluation Board Schematic-Page 6

<!-- image -->

Figure 21. Evaluation Board Schematic-Page 7

<!-- image -->

13550-020

Figure 22. Evaluation Board Layout, Component Side (Top)

<!-- image -->

Figure 23. Evaluation Board Layout, Component Side (Bottom)

<!-- image -->

<!-- image -->

Figure 24. Evaluation Board Layout, Layer 1, Component Side

<!-- image -->

13550-024

Figure 25. Evaluation Board Layout, Layer 2, GND Planes

Figure 26. Evaluation Board Layout, Layer 3, Power Traces and GND Planes

<!-- image -->

Figure 27. Evaluation Board Layout, Layer 4, Solder Side

<!-- image -->

## ORDERING INFORMATION BILL OF MATERIALS

Table 5.

| Reference Designator | Value | Description | Part Number |
| - | - | - | - |
| +3V3, -3V3, AIN0+, AIN0-, AIN1+, AIN1-, AIN2+, AIN2-, AIN3+, AIN3-, AUX+, AUX-, AVDD1, AVDD2, AVDD4, AVSSX, CONV_SAR, DCLK0/SDO, DCLK1/SDI, EXT_REF, MODE0to MODE3 | Not applicable | Red test points | 20-313137 |
| A2 | Not applicable | Coupled inductors, 6.8 µH, 1.2 A, 20% | LPD5030-682MRB |
| AD7779_REF, AD7779_VCM, AI0+, AI0-, AI1+, AI1-, AI2+, AI2-, AI3+, | Not applicable | Straight PCB mount SMB jacks | 1-1337482-0 |
| AI3-, AI4+, AI4-, AI5+, AI5-, AI6+, AI6-, AI7+, AI7-, AUXIN+, AUXIN-, J2 ALERT/CS, DCLK2/SCLK, DREGCAP, GND, GND7, GND8, GND9, PGND, XT1, XT2, SYNCIN, SYNC_OUT | Not applicable | Black test points | 20-3131 |
| C1 to C4, C6 to C33, C86, C88, C89 C5, C36 to C38, C41, C43, C45, C47, C48, C50, C52, C53, C56, C60 to C62, C64, C65, C69, C77, C79, C84, C85, C93, C98, C107, C123 | Do not insert 0.1 µF | Ceramic capacitors, not inserted, 0603 Capacitors ceramic, 16V, X7R, 0402 | Not applicable MC0402B104K160CT |
| C34, C35, C39, C44, C49, C51, C54, C55 | 1 µF | Capacitors, 0402, 1 µF, 6.3 V, X5R | 04026D105KAT2A |
| C40, C42, C46 | Do not insert | 0402 capacitor location | Not applicable |
| C57 to C59, C71 to C74 | Do not insert | Ceramic capacitors, not inserted, 0402 | Not applicable |
| C63, C70, C87, C91, C92, C94, C99, C108 | 10 µF | Capacitors, ceramic, 50V, X5R, 1210 | GRM32ER61H106K |
| C66 | 33 nF | SMDcapacitor | MC0603B333K500CT |
| C120 C75, C76, C82 | 1 nF | 50V, X7R, multilayer ceramic capacitors | MC0402B102K500CT |
| C78 | 22 µF | 22 µF, SMD, tantalum, 0805, capacitor | TACR226M010XTA |
| C83, C90, C97 | Do not insert | Ceramic capacitors, 0603 | Do not insert |
| C100 | 56 pF | SMDcapacitor | MC0603N560J500CT |
| C101 C102 | 47 µF 4.7 µF | SMDcapacitor SMDcapacitor | GRM31CR60J476ME19L C1608X5R0J475K/0.80 |
| C109, C114 | 1 µF | SMDcapacitors | C1005X5R1C105K050BC |
| C110 | 1 µF | SMDcapacitor | GRM188R61C105KA93D |
| C111 | 1 µF | SMDcapacitor | C1005X5R0J105M050BB |
| C112 | 39 pF | SMDcapacitor | MC0603N390J500CT |
| C113 | 27 nF | SMDcapacitor | C0402C273K3RACTU |
| C115 | 10 µF | SMDcapacitor | C3216X5R1C106M160AA |
| C116 | 22 µF | SMDcapacitor | GRM21BR60J226ME49L |
| D1 |  |  | Not applicable |
| D2 |  | Diode, Zener, 0.5 W, 4.7 V, SOD-123 | MMSZ5230B-7-F |
|  | Do not insert | Do not insert |  |
| D4, D5 | Red | LED, SMD, red | HSMC-C191 |
| D6 | Green | LED, SMD, green | LGQ971 |
| IOVDD, S1, S3, S5, S5'2, S6'2, S7, S7'2, S8'2,VCM_OUT,VNEG,VPOS | Do not insert | Test points, not inserted, keep hole clear of | Not applicable |
|  | Not applicable | 20-pin | M20-9981046 |
| J1 | Not applicable | (2 × 10), 0.1" pitch, header | MC1.5/3-G-3.81 |
| J3 |  | Power socket block, 3-way, 3.81mm | ASP-134604-01 |
| J4 | Not applicable | 160-pin, 10mm, male, VITA 57, connector |  |
| J6 | Do not insert | terminal block, pitch 3.81mm | MC1.5/3-G-3.81 |
|  |  | Socket |  |

| Reference Designator | Value | Description | Part Number |
| - | - | - | - |
| J7 | Not applicable | 7-way, SSW, 2.54mm, vertical socket (make sure that socket lines up with connector on surfboard) | SSW-107-01-T-S |
| J8, J13 | Do not insert | 8-pin screw terminal, pitch 3.81mm, vertical | 1727078 |
| J9, J14 | Not applicable | 8-pin terminal header, pitch 3.81 mm,vertical | MC1,5/ 8-G-3,81 |
| J10 | Not applicable | 7-way, SIP , 2.54mm,TH header (make sure that header lines up with connector on surfboard) | TLW-107-05-G-S |
| J15 | 1 × 4-pin | Header, vertical, not inserted | Not applicable |
| J17 | Not applicable | Power socket block, 4-way, pitch 3.81mm | MC1.5/4-G-3.81 |
| K0 to K15 | Not applicable | Resistors, 0402, 1%,0Ω | 0Ω |
| L1 | 12 µH | Inductor | ME3220-123KLB |
| L2, L3 | 1 µH | Inductors | ME3220-102MLB |
| MAIN_SUPPLY | Not applicable | 2-way solder link (use 0 Ω0603 resistor) | Insert in Link Position A |
| Q1 | Not applicable | MOSFET, N-channel, 30V, 3.6 A, diode, SOT-23 | SI2304DDS-T1-GE3 |
| Q2 | Not applicable | Transistor, NPN, SOT-23 | MMBT3904LT1G |
| R1 to R4, R8 to R13, R16 to R21, R24 to R29, R32 to R37, R40 to R45, R48 to | 0Ω | Resistors, 0603, 1%,0Ω | MC0063W06030R |
| R53, R56 to R61, R64, R65, R111, R112, R121, R129 R5, R6, R14, R15, R22, R23, R30, R31, | 1 kΩ | Resistors, 1 kΩ, 0.063 W, 1%, 0603 | MC0063W060311K |
| R7, R71 to R78, R95 to R103, R105 to R109, R115, R118, R122, R123, R132, R150 | 0Ω | Resistors, 0402, 1%,0Ω | MC00625W040210R |
| R66 to R70, R89, R110, R116, R117, R125 to R128, R146 to R148, R153, R156 to R160, R175 to R179 | Do not insert | Resistors, not inserted, 0402 | Not applicable |
| R79 | 1 kΩ | Resistor, thick film, 1 kΩ, 0402, 63 mW, 1% | CRCW04021K00FKED |
| R80, R92 | 39 kΩ | Resistors, 0402, 1%, 39 kΩ | MC0.0625W 0402 1%39K |
| R81 | 86.6 kΩ | Resistor, 0402, 1%, 86.6 kΩ | MC0.0625W 0402 1%86K6 |
| R82 to R84, R91, R152 | 10 kΩ | Resistors, 10 kΩ, 0.063 W, 1%, 0402 | MC00625W0402110K |
| R85 to R88, R90 | 10.2 kΩ | SMDresistors | MC0.0625W 0402 1%10K2 |
| R93 | 4.53 kΩ | Resistor, thick film, 4.53 kΩ, 63 mW, 1% | CRCW04024K53FKED |
| R94 | 61.9Ω | Resistor, 0402, 1%, 61.9Ω | MC0.0625W 0402 1%61R9 |
| R104 R113, R114, R119, R120, R124 | 15Ω Do not insert | Resistor, 15 Ω, 0.063 W, 1%, 0603 Resistors, not inserted, 0603 | MC0063W0603115R Not applicable |
| R141 | 5.1 kΩ | Resistor, 5.1 kΩ, 0.063 W, 1%, 0402 | MC00625W040215K1 |
| R142 | 2 kΩ | Resistor, MCseries, 2 kΩ, 62.5 mW, ±1%, 50V, | MC00625W040212K |
| R143 | 8.66 kΩ | Resistor, 8.66 kΩ, 0.063 W, 1%, 0603 | MC0063W060318K66 |
| R144 | 6.19 kΩ | Resistor, thick film, 6.19 kΩ, 0.2 W, | ERJP03F6191V |
|  |  | 1% | 1%P517K8 |
| R145, R167 | 17.8 kΩ | Resistors, thick film, 17.8 kΩ, 1%, 0603 | MCT0603-50 |
| R149, R155 | Do not insert | SMD, resistors, 0402 | Not applicable |
| R154 | 0Ω | Resistor, 0402, 1%,0Ω | MC00625W040210R |
| R162 R163 | 107 kΩ 16.2 kΩ | Resistor, 0603, 107 kΩ, 1% Resistor, 0603, 16.2 kΩ 1%, 0.1W | CRCW0603107KFKEA |
|  | 64.9 kΩ |  | ERJ3EKF1622V |
| R164 |  | Resistor, 0603, 64.9 kΩ, 1% | CRCW060364K9FKEA |
| R165 | 14Ω | Resistor, 14 Ω, 0.063 W, 1%, 0603 | MC0063W0603114R |
| R166 | 16.9Ω | Resistor, 16.9 Ω, 0.063 W, 1%, 0603 | MC0063W0603116R9 |
| R168 | 10 kΩ | Resistor, thick film, 10 kΩ, 0.1W,1% | RC0603FR-0710KL |
| R169 | 17.4 kΩ | Resistor, 0603, 17.4 kΩ, 1% | CRCW060317K4FKEA |
| R170 | 3.74 kΩ | Thick film resistor, 3. 3.74 kΩ, 100 mW, 1% | CRCW06033K74FKEA |
| R171 | 10 kΩ | Resistor, thick film, 10 kΩ, 0.1W,1% | RC0603FR-0710KL |
| R172 | 3.57 kΩ | Resistor, 0603, 3.57 kΩ, 1% | CRCW06033K57FKEA |
| R173 R174 | 10 kΩ 17.4 kΩ | Resistor, thick film, 10 kΩ, 0.1W,1% Resistor, 0603, 17.4 kΩ, 1% | RC0603FR-0710KL CRCW060317K4FKEA |

UG-884

## EVAL-AD7770FMCZ/EVAL-AD7771FMCZ/EVAL-AD7779FMCZ User Guide

| Reference | Value |  | Part |
| - | - | - | - |
| Designator R180 to R184, SL7 SL1, SL2, SL9 to SL17, SL24, SL25 SL3 to SL6, SL19, SL20, SL22, SL23 SL8, SL18, SL21 SLP1 to SLP6 U1 U2 U3 U5 U6 U7 U8 U9 U10 | 0Ω Not applicable Not applicable Not applicable Not applicable Not applicable Not applicable Not applicable Not applicable Do not insert Not applicable Not applicable Not applicable Not applicable | Description Resistors, 04021%,0Ω 3-way link option, insert 0 Ωin Position A 2-way resistor link option (insert in Position A) 2-way resistor link option, default Position A 2-way solder link (use 0 Ω, 0603 resistor) 8-channel, 24-bit, simultaneous sampling ADC 2.5V reference Linear regulator, 3.3 V, ultralow noise,CMOS -28V, -200 mA, low noise, linear regulator 16-channel level shifter Quad voltage monitor and sequencer IC, SM, dual low noise op amp, ADA4896, MSOP-8 IC, EEPROM, 2 kb, 400 kHz, TSSOP-8 1 A/0.6 A dc-to-dc switching regulator with positive and negative outputs | Number MC00625W040210R MC0.063W 0603 0R MC0.063W 0603 0R MC0.063W 0603 0R Insert in Link Position A AD7 770ACPZ/AD7779ACPZ ADR441BRZ ADP7118ACPZN-3.3 ADP7182ACPZ SN74LVCH16T245 ADM1185ARMZ-1 ADA4896-2ARMZ M24C02-WDW6TP ADP5070ACPZ |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. (' ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONL Y. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer agrees to  return to  ADI the Evaluation  Board  at  that time.  LIMITATION OF  LIABILITY . THE  EVALUATION  BOARD PROVIDED  HEREUNDER  IS PROVIDED 'AS IS' AND  ADI  MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2016-2017  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks  are  the  property of  their respective  owners. UG13550-0-7/17(B)

<!-- image -->