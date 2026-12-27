<!-- lastmod 2025-05-21 -->
<!-- image -->

## EVAL-ADAU1797Z

## Evaluating the ADAU1797 High-Performance Audio Codec with Integrated HiFi 3z and FastDSP Cores

## GENERAL DESCRIPTION

The ADAU1797A is a low-power, high-performance audio codec that provides three analog input channels, ten DMIC (Digital  Microphone)  input  channels,  two  Pulse  Density  Modulation  (PDM)  output  channels,  and  one  high-efficiency Class-D amplifier output channel.

The ADAU1797A features a low-power HiFi 3z audio DSP core and a low-latency, FastDSP (FDSP) core. The audio DSP cores  paired  with  high-fidelity  audio  data  converters  are  ideal  for  applications  like  noise  cancellation,  transparency, personal sound amplification, and voice processing.

## EVALUATION BOARD

This  EVAL-ADAU1797Z  (evaluation  board)  provides  full  access  to  all  analog  and  digital  inputs  or  outputs  on  the ADAU1797. The evaluation board can be powered by a single 3.8V to 5V supply. Once the main power is supplied, onboard regulators provide the voltages needed for the ADAU1797 and other devices. The printed circuit board (PCB) is an 8-layer design, with a ground plane and power plane on the inner layers. The evaluation board contains connectors for  external  microphones and speakers. The master clock  can be provided externally or by the onboard 24.576MHz passive crystal or the onboard 24.576MHz oscillator.

Figure 1. EVAL-ADAU1797Z Evaluation Board Photograph

<!-- image -->

Analog Devices is in the process of updating documentation to provide culturally appropriate terminology and language. This is a process with a wide scope and will be phased in as quickly as possible. Thank you for your patience.

## EVALUATION BOARD BLOCK DIAGRAM

Figure 2. EVAL-ADAU1797Z Evaluation Board Block Diagram

<!-- image -->

## QUICK START

## Included Equipment

-  USBi
-  MiDAS Link JTAG adapter/Segger J-Link
-  Evaluation Board for ADAU1797A (EVAL-ADAU1797Z)

## Required Software

The  required  software  is  not  included  with  the  evaluation  board  and  must  be  obtained  by  contacting  your  ADI representative.

-  SigmaStudio ® + installer and How-to User Guide (contact ADI representative)
-  Xtensa Xplorer IDE, Xtensa License &amp; Xtensa OCD (contact ADI representative)
-  ADAU1797A SDK (contact ADI representative)
-  Microsoft's Visual C++ Redistributable Packages for Visual Studio 2013 [VC++ 12.0]

The  EVAL-ADAU1797Z  can  be  powered  and  programmed  over  the  USBi,  where  the  programming  is  done  using SigmaStudio+ software. SigmaStudio+ utilizes a graphical user interface for easy drag-and-drop schematic programming of the HiFi 3z and FastDSP cores. It is capable of programming the HiFi 3z core, the FastDSP core, and all registers from the memory map within a single project. Xtensa Xplorer is a required dependency of SigmaStudio+ for compiling code properly, but it is not required for programming the ADAU1797A. SigmaStudio+ does not need Xtensa Xplorer to be running to program the ADAU1797A. However, it requires Xtensa Xplorer to be installed on the machine to run properly. SigmaStudio+ generates code that can be imported into Xtensa Xplorer for further development.

Once a SigmaS tudio+ project's Link Compile process is completed, SigmaStudio+ generates the C code, header files, and Fast DSP header files. These files can be imported into Xtensa Xplorer directly from the SigmaStudio+ work folder.

This feature enables the user to quickly generate skeleton projects in SigmaStudio+ and then customize the projects further in C code directly in Xtensa Xplorer. Xtensa Xplorer is the IDE needed to program the Tensilica HiFi 3z core directly in C. In Xtensa Xplorer, programming of the flash memory on the ADAU1797A can be done with the MiDAS Link JTAG adapter. Xtensa Xplorer bundles many additional software utilities that have dependencies on the older Visual Studio 2013. Xplorer will not compile without these additional redistributable components installed.

The Software Development Kit (SDK) contains an array of built-in drivers and functions to configure the ADAU1797A, and a series of example projects for configuring different sections of the chip.  The SDK also comes with a dedicated firmware user guide detailing the operation of these functions and drivers.  SigmaStudio+ needs the SDK to properly generate and export the C code for its projects.

## HEADERS AND JUMPERS

EVAL-ADAU1797Z is fully assembled and tested. Use the following steps to make the required hardware connections and start the operation of the evaluation board.

1. To communicate with the part over I 2 C/SPI, the USBi port (J1) provided on the evaluation board can be used with a USBi.
2. The EEPROM Flash can be programmed by using the QSPI 34-pin header (J54) on the evaluation board. If using the Aardvark adapter to program with QSPI, a Level shifter board is required to convert 3.3V signals to 1.8V.
3. To communicate with the part through UART, the UART adapter port (J7) is provided on the evaluation board and can be used with a PMOD USB UART adapter.
4. The JTAG header (J6) on the evaluation board is available to connect to external JTAG adapters, such as the Segger J-Link adapter. This enables C programming of the part using Xtensa Xplorer.
5. Figure  3 shows  the  default  jumper  configurations  for  using  the  evaluation  board.  By  default,  the  DVDD  is generated internally by the ADAU1797. The part is in I 2 C mode in this configuration.

Figure 3. EVAL-ADAU1797Z Evaluation Board Default Jumper Connections

<!-- image -->

## SETUP AND OPERATION

In this section, a couple of signal flows will be demonstrated. The location of the connection points is shown on the circuit board (See Figure 4 for more details) to make these connections easy to achieve.

## Setup for Signal Path: DMIC → PDMOUT

Connect the PDM Output to DMIC\_01, and PDM Bit Clock\_OUT to DMIC\_CLK0 on the J13 connector.

Connect the SDATAO0 to the PDM Input on the APx and the SDATAI1 to the PDM Bit Clock\_IN on the APx.

Figure 4. Pin Connections for DMIC to PDMOut

<!-- image -->

Figure 5. DMIC to PDMOut Connections between the Evaluation Board and APx

<!-- image -->

## Setup for Signal Path: ADC → SPT1

Connect two female XLR -to -3.5mm cables to the AIN0 and AIN1 jacks. Connect the signal from AIN0 (J25) to AIN2 (J43) with a cable as shown in the Figure 6 if there are only two Analog balanced outputs on the APx.

Connect SPT1 signals to the Digital Serial Receiver of the APx. The three connections needed are BCLK1, SDATAO1, and FSYNC1 on the J4 header of the evaluation board.

Figure 6. Pin Connections for ADC to SPT1

<!-- image -->

Figure 7. Evaluation Board with ADC to SPT1 Cable Connections

<!-- image -->

Figure 8. APx Cable Connections to the Evaluation Board for ADC to SPT1

<!-- image -->

## Setup for Signal Path: SPT0 → HPOUT

Connect the digital serial transmitter of APx to the SPT0 signals on the evaluation board. The three connections needed are BCLK0, SDATAI0, and FSYNC0 on the J52 header of the evaluation board. See Figure 9 for more details.

Connect a 16Ω + 33µH load to pins 1 and 3 of J16. Also, connect the 16Ω load to the AUX -0025 switching amplifier filter. Then, connect the output of the switching amplifier filter to the analog balanced input of the audio precision.

Figure 9. Pin Connections for SPT0 to HPOUT

<!-- image -->

Figure 10. Evaluation Board SPT0 to HPOUT Connected to the 16 Ω Load, which is Connected to the AUX0025 Filter going to the APx's inputs

<!-- image -->

The Audio Precision can be used to create projects that provide the input and output signals. A USB-Streamer or AUDINT3 can also be used to provide I 2 S/TDM input and receive I 2 S/TDM output, so long as the voltage levels are shifted from 3.3V to 1.8V.

## DETAILED DESCRIPTION OF HARDWARE JUMPERS AND CONNECTORS

## Table 1. Connector and Jack Descriptions

| REFERENCE DESIGNATOR | TYPE | FUNCTIONAL NAME | DESCRIPTION |
| - | - | - | - |
| J1 | 2x5 Pin header 0.1'' pitch | AARDVARK I 2 C/SPI CONNECTOR | The 10-pin header is used to connect the Aardvark adapter. |
| J2 | DC jack | 5V DC INPUT | The barrel jack provides external power to the board. J2 accepts a 3.8V DC to 6V DC input. |
| J3 | 2- Pin header 0.1' pitch | EXT DVDD | 2-Pin header to connect external DVDD supply. |
| J4 | 2x5 Pin header 0.1' pitch | Serial Audio Port 1 | The 10-pin header is used to connect I 2 S signals to Serial Port 1. |
| J5 | 2x8 Pin header 0.1' pitch | I 3 C CONNECTOR | The 16-pin header is used to connect the I 3 C adapter. |
| J6 | 2x10 Pin header 0.1' pitch | JTAG ADAPTER | The 20-pin header is used to connect the JTAG adapter. |
| J7 | 6- Pin header 0.1' pitch | UART ADAPTER | The 6-pin header is used to connect the 3.3V UART adapter. |
| J8 | 2- Pin header 0.1' pitch | IOVDD | Jumper connects power to the IOVDD supply of the ADAU1797 from the power supply section. |
| J9 | 2- Pin header 0.1' pitch | HPVDD | Jumper connects power to the HPVDD supply of the ADAU1797 from the power supply section. |
| J10 | 2- Pin header 0.1' pitch | RESET | The header is used to generate the reset for ADAU1797. |
| J11, J14, J21 | 2- Pin header 0.1' pitch | ECM Micbias | Jumpers used to add a microphone bias to the analog microphone inputs AIN0, AIN1, and AIN2. |
| J12 | 2- Pin header 0.1' pitch | DVDD | Jumper connects power to the DVDD supply of the ADAU1797 from the power supply section. |
| J13 | 2x8 Pin header 0.1' pitch | DMIC CONNECTOR | Used to connect DMIC inputs to ADAU1797. |
| J15 | 2- Pin header 0.1' pitch | POWER DOWN | Jumper used to power down the ADAU1797 analog and digital circuits. |
| J16, J59 | 3- Pin header 0.1' pitch | OUTPUT | Jumper provides access to the left/right channel mono differential headphone output. |
| J17 | 2- Pin header 0.1' pitch | AVDD | Jumper connects power to the AVDD supply of the ADAU1797 from the power supply section. |
| J18, J20, J22 | Stereo mini jack | AIN0, AIN1, AIN2 | Analog Input channels. |
| J19 | 2x3 Pin header 0.1' pitch | GPIO | Male headers for connecting the ADAU1797 GPIO pins to switches. |
| J24 | 3- Pin header 0.1' pitch | INT DVDD REG_EN | Used to select between the external DVDD source or the on-board regulator for DVDD. |
| J26 | 6-Way SIP socket | GPIO | Female header used for LEDs. |

| REFERENCE DESIGNATOR | TYPE | FUNCTIONAL NAME | DESCRIPTION |
| - | - | - | - |
| J27 | 2x4 Pin header 0.1' pitch | MPx pin jumpers | Jumper used to connect push-buttons on the board to the MPx pins on ADAU1797. |
| J28 | 2x2 Pin header 0.1' pitch | VOLTAGE SEL_LED | Jumper to select between 3.3V or 4.5V for the LED. |
| J29 | 2- Pin header 0.1' pitch | EXTERNAL AVDD | Jumper used to connect the external AVDD supply to the board. |
| J30 | 3- Pin header 0.1' pitch | EXTERNAL/CRYSTAL SELECT | Jumper used to select between routing the onboard crystal to the device or using an external clock signal to route to MCLK. |
| J31 | Binding post | GND | Connect to GND or 0V of the power supply. |
| J32 | 2- Pin header 0.1' pitch | OSCILLATOR ENABLE | Jumper for enabling or disabling the on-board oscillator. Remove to enable the oscillator. |
| J33 | 3- Pin header 0.1' pitch | EXTERNAL/ OSCILLATOR SELECT | Used to select between using the on-board oscillator or the external master clock to route to the ADAU1797. |
| J34 | 3- Pin header 0.1' pitch | AARDVARK OR PROMIRA I 2 C SELECT | Jumper to select between Aardvark or Promira for I 2 C control. |
| J35 | 2- Pin header 0.1' pitch | EXTERNAL IOVDD | Jumper used to connect the external IOVDD supply to the board. |
| J36 | 2- Pin header 0.1' pitch | +5V/GND | External header to connect 5V and GND to the board. |
| J37 | 2x3 Pin header 0.1' pitch | IOVDD SELECT | Jumper used to select the IOVDD (1.8V, 1.2V, or EXT) for the ADAU1797. |
| J38 | Binding post | +5V | The Binding Post is used to connect the external +5V supply to the board. |
| J39 | 2x3 Pin header 0.1' pitch | AVDD SELECT | Jumper used to select the AVDD 1.8V (EXT/Switching regulator/Linear regulator) to ADAU1797. |
| J40 | 2x5 Pin header 0.1' pitch | Serial Audio Port 0 | 10-Pin header to connect I 2 S signal to Serial Port 0. |
| J41 | 2- Pin header 0.1' pitch | ADAU1797 XTAL OUT | ADAU1797 Crystal Oscillator Output |
| J44 | 3- Pin header 0.1' pitch | AARDVARK OR PROMIRA I 2 C SELECT | Jumper to select between Aardvark or Promira for I 2 C control. |
| J45 | 2- Pin header 0.1' pitch | 3.3V REG output | Jumper used to connect the 3.3V regulator output. |
| J46, J47, J48 | 2- Pin header 0.1' pitch | SE-MODE | Jumper to connect AIN1, AIN2, and AIN0 in Single-ended Mode to ADAU1797. |
| J50 | 2x4 Pin header 0.1' pitch | GPIO | Male headers for connecting the ADAU1797 GPIO pins to switches. |
| J51 | 2x4 Pin header 0.1' pitch | Serial Audio Port 1 | The 10-pin header connects I 2 S signals to Serial Port 1. |
| J52 | 2x4 Pin header 0.1' pitch | Serial Audio Port 0 | The 10-pin header connects I 2 S signals to Serial Port 0. |

| REFERENCE DESIGNATOR | TYPE | FUNCTIONAL NAME | DESCRIPTION |
| - | - | - | - |
| J53 | 2x4 Pin header 0.1' pitch | GPIO | Male header to connect the ADAU1797 GPIO for external use. |
| J54 | 2x17 Pin header 0.1' pitch | QSPI PORT- PROMIRA CONNECTOR | The 34-pin header is used to connect the Promira adapter. |
| J55, J57, J58 | 3- Pin header 0.1' pitch | DIFFERENTIAL MODE HEADERS | Headers when connected in position 1-2 provide AIN0, AIN1, and AIN2 in differential mode to ADAU1797, when connected in position 2-3 provide MICBias for MEMS Mic. |
| J56 | 6- Pin header 0.1' pitch | UART CONNECTOR | Used for 1.8V UART connection. |
| J60, J61, J62, J63 | 2- Pin headers 0.1' pitch | UART 3.3V I/O | Used to provide 3.3V level shifted signals to ADAU1797 UART Port. |
| J64, J65, J66 | 2- Pin header 0.1' pitch | SE/DIFF Input | Do not install for SE mode or install for DIFF mode. |
| J67 | 3- Pin header 0.1' pitch | SCL/SDA | Header used to monitor SCL, SDA signals to ADAU1797. |

## Table 2. Switch Descriptions

| REFERENCE DESIGNATOR | TYPE | FUNCTIONAL NAME | DESCRIPTION |
| - | - | - | - |
| S1 | SPST | SW REG ENABLE | Switch to enable the 1.8V switching regulator. |
| S2 | SPDT | SELFBOOT | Switch to turn Selfboot mode ON/OFF. |
| S3 | 4PDT | I 2 C/SPI SELECT | Switch to select I 2 C or SPI mode. |
| S4 | 2 Section SPST | I 2 C DEVICE ADDRESS | Switch to set the I 2 C device address. |
| S5 | SPST-NO | RESET | Switch to provide a reset signal to ADAU1797. |
| S6 | SPST | REG ENABLE | Switch to enable the 3.3V regulator. |
| S8, S12 | 2xSPST | GPIO | DIP switches for GPIO function. |
| S9, S10, S11, S13, S14, S15, S16 | SPST-MOM | GPIO | Push switches for the GPIO function. |
| S17 | SPST | MASTER_SLAVE_SEL | Switch to select between SPI master or SPI slave mode for ADAU1797. |
| S18 | SPST | DVDD REG ENABLE | Switch to enable 1.1V regulator. |
| S19 | SPST | LIN REG ENABLE | Switch to enable 1.8V Linear Regulator. |
| S20 | SPST | IOVDD REG ENABLE | Switch to enable 1.2V Linear Regulator. |

## DEFAULT SWITCH AND JUMPER SETTINGS

## CLOCKING SETUP

The EVAL-ADAU1797Z provides the following multiple options for clocking the ADAU1797:

-  Option # 1: Provide MCLK externally
- In this option, the external master clock is connected to the "EXT MCLKIN" pin of J4. The top pins of J4 are GND.
- J30 would be shunted toward "OSC." J33 would be shunted toward "EXT." J32 would not be important.
-  Option # 2: Use the on-board 24.576MHz external oscillator
- In this option, J30 would be shunted toward "OSC." J33 would be shunted toward the bottom. J32 would be left open.
-  Option # 3: Use the ADAU1797 XTAL Oscillator
- In this option, J30 would be shunted toward "XTAL." J33 and J32 would not be important.

The default jumper settings use Option #3 to use the ADAU1797 XTAL oscillator (see Figure 11 ).

Figure 11. Clocking Setup, XTAL Mode

<!-- image -->

## I 2 C SETUP

The  ADAU1797  has  two  address  pins,  ADDR0  and  ADDR1,  that  help  to  set  the  I 2 C  device  address.  To  set  the ADDR0/ADDR1 pins to either IOVDD or GND, use S4 as shown in Figure 12 . The boards, as currently configured, are set such that ADDR1 = ADDR0 = IOVDD, which results in a Device Address of 0x2B.

By default, jumpers J34 and J44 are set to connect the Aardvark I 2 C signals to the ADAU1797. This is also shown in Figure 12 .

Figure 12. I 2 C Configuration

<!-- image -->

## POWER SETUP

The EVAL-ADAU1797Z must be powered with a +5V DC power supply. This can be provided through banana jacks J38 and J31, or by the wall-wart connection J2. Likewise, +5V power from the Aardvark I 2 C/SPI or Promira I 2 C/SPI adapter can be used instead. The +5V power from the JTAG or UART adapters can also be used. Diodes exist on the board to prevent issues if more than one power source is on at the same time.

Besides the +5V main board power supply, the EVAL-ADAU1797Z has onboard regulators to generate +1.8V, +1.2V, +1.1V, and +3.3V. Not all regulators must be enabled, but some must be enabled to ensure the ADAU1797 and some additional devices receive power.

Note that the +1.8V, +1.2V, and + 1.1V regulators are likely to be used for the ADAU1797 power supplies AVDD/HPVDD, IOVDD, and DVDD, respectively. The EVAL-ADAU1797Z allows options for these supplies to be provided externally. Also, there are options to use the +1.8V linear regulator instead of the +1.8V switching regulator and to use the +1.8V regulator for IOVDD instead of the +1.2V regulator.

As the boards are currently configured, the +3.3V regulator (U16) is enabled. This means that S6 is switched to ON and that J45 is shunted. The +1.1V regulator (U3) is also enabled, meaning that S18 is switched to ON, and JP1 should connect DVDD (center pin) to INT. The +1.2V regulator (U8) is also enabled, meaning that S20 is switched to ON, and J37 is set to "+1.2V." Lastly, the +1.8V switching regulator (U17) is enabled. This means that S1 is switched to ON, and J39 is set to "1.8V SW." These connections are shown in Figure 13 .

Figure 13. Power and Regulators

<!-- image -->

## ADAU1797 POWER AND CURRENT MEASUREMENTS

The EVAL-ADAU1797Z has current measurement headers so that the AVDD, HPVDD, DVDD, or IOVDD current can be measured independently. In order to ensure the power supplies reach the ADAU1797, these jumpers should normally be shunted. J12 may be left open if REG\_EN = ON. These headers and their locations are shown in Figure 14 .

Figure 14. Current Measurement Headers

<!-- image -->

## ANALOG INPUTS

The ADAU1797 provides three analog inputs. The analog inputs can be configured as Differential, Pseudo-differential, or single-ended. The J18, J20, and J22 (3.5mm Stereo Jack) are provided to connect the external analog inputs to the board. For the Electret condenser (ECM) microphone, the 1.8V Micbias can be provided by installing jumpers for the headers J11/J14/J21. If using the Micro-electromechanical systems (MEMS) microphones, then install a jumper in position 2-3 for J55/J57/J58 to provide the 1.8V Micbias.

## Table 3. Analog Inputs

| HEADER | DIFFERENTIAL | PSEUDO-DIFFERENTIAL | SINGLE-ENDED |
| - | - | - | - |
| J64, J65, J66 | Install | Install | OPEN |
| J46, J47, J48 | OPEN | Install | Install |
| J55, J57, J58 | Install 1-2 positions | OPEN | OPEN |

## DIGITAL MICROPHONE INPUTS

The  ADAU1797  provides  ten  digital  microphone  inputs.  The  inputs  are  provided  in  pairs  e.g.,  DMIC\_01,  DMIC\_23, DMIC\_45,  DMIC\_67,  and  DIMC\_89.  The  two  Clock  outputs  are  provided  for  connecting  to  the  external  digital microphones. The header J13 can be used to connect the external digital microphones. The digital microphones must be 1.8V logic. The J13 also provides 1.8V output to power the external digital microphones.

## HPOUT HEADERS

The ADAU1797 has an integrated Class-D headphone output. There are two headers available to find the Class-D headphone  output:  J59  and  J16.  J59  is  placed  before  any  filtering  components.  J16  is  placed  after  the  filtering component's placeholders. Note that currently, R13 and R12 are 0 Ω resistors. C15, C4, and C32 are left open. But if desired, these placeholders can be replaced with EMI filtering components, for example.

On both J59 and J16, the middle pin is GND. The outer pins are HPOUT+ and HPOUT-. This is shown in Figure 15 .

Figure 15. Class-D Headphone Output

<!-- image -->

## SERIAL PORT HEADERS

The ADAU1797 has two serial ports,  which  are  both  accessible  on  the  EVAL-ADAU1797Z.  The  header  J4  has  the connections for Serial Port 1. The header J51 has a second, redundant set of connections for Serial Port 1. The header J52 has the connections for Serial Port 0. The header J40 has a second, redundant set of connections for Serial Port 0.

Figure 16. Serial Port Headers

<!-- image -->

## GPIO

The ADAU1797 provides a total of 31 multipurpose pins that can be configured for GPIO use. 15 MPx pins are brought out to the headers J27, J50, J19, and J53. Some of these can be connected to onboard switches as well as for LED indication purposes. These MPx pins are compatible with 1.8V logic.

## UART

The UART port connections for ADAU1797 are available at the header J56, which supports the 1.8V logic. In addition, the header J7 is provided to support the 3.3V logic signals. The UART provides RTS, CTS, TXD, and RXD signal pins. The UART port is tested with a PMOD adapter, as shown in Figure 17.

Figure 17. PMOD USB/UART Connection

<!-- image -->

TeraTerm software can be used to program the ADAU1797 using UART. The steps to set up TeraTerm are as follows:

Open TeraTerm and set up a serial connection through the USB serial port. Depending on the PC setup, the COM # could be different on the setup. Be sure to select the COM # that specifies the USB serial port, as seen in Figure 18 .

Figure 18. TeraTerm Setup

<!-- image -->

Click OK, and a blank TeraTerm window appears. From here, Click Setup → e  al p  t…

The Connection Speed can be changed from the default of 9600 if needed, according to the script, and click New setting .

Figure 19. Setting Rate from 9600 to 1200

<!-- image -->

A blank terminal is now idling, ready for interaction with the board.

## QSPI

The QSPI port connections are available for ADAU1797 at header J54. The Aardvark adapter can be used to program the device along with a Level Shifter, which converts the output voltage from the Aardvark adapter to 1.8V, which is desirable for ADAU1797 EVB. The Segger J-link may also be used to program the QSPI port.

To test the QSPI, connect the preferred adapter to the PC using the USB cable and connect the QSPI cable to J54 of the evaluation board (QSPI Promira Adapter) port. Turn the SELBOOT pin OFF by pushing S2 high (to the OFF silkscreen label).  After  successfully  flashing  the  board,  power  down  the  board  and  disconnect  the  QSPI  adapter.  Turn  the SELFBOOT switch (S2) back to ON. Power the board back on, and now the part self-boots with the loaded program. Inside the SDK, a utility is provided that allows for the flashing of the circuit board.

## I 3 C

The J5 header is available for connecting to an I 3 C adapter or external I 3 C devices. By connecting the I 3 C adapter to J5, communication with the ADAU1797 can be established.

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 20. EVAL-ADAU1797Z Schematic Block Diagram

<!-- image -->

Figure 21. EVAL-ADAU1797Z Schematic

<!-- image -->

Figure 22. EVAL-ADAU1797Z Schematic Power Supply

<!-- image -->

Figure 23. EVAL-ADAU1797Z Schematic Control Port

<!-- image -->

Figure 24. EVAL-ADAU1797Z Layout: Top Assembly

<!-- image -->

Figure 25. EVAL-ADAU1797Z Layout: Top Copper

<!-- image -->

Figure 26. EVAL-ADAU1797Z Layout: Layer2 Ground Plane

<!-- image -->

Figure 27. EVAL-ADAU1797Z Layout: Layer3 Power Plane

<!-- image -->

Figure 28. EVAL-ADAU1797Z Layout: Layer 4

<!-- image -->

Figure 29. EVAL-ADAU1797Z Layout: Layer 5

<!-- image -->

Figure 30. EVAL-ADAU1797Z Layout: Layer 6

<!-- image -->

Figure 31. EVAL-ADAU1797Z Layout: Layer 7

<!-- image -->

Figure 32. EVAL-ADAU1797Z Layout: Bottom Copper

<!-- image -->

Figure 33. EVAL-ADAU1797Z Layout: Fab Drawing

<!-- image -->

## ORDERING INFORMATION BILL OF MATERIALS

## Table 4. Bill of Materials

| QTY | REFERENCE DESIGNATOR | DESCRIPTION | VALUE | SUGGESTED MANUFACTURER | SUGGESTED PART NUMBER |
| - | - | - | - | - | - |
| 1 | C21 | Multilayer Ceramic 6.3V X5R (0402) | 2.2µF | Digi-Key | 587-JMK105BJ225K VHFCT-ND |
| 1 | C52 | Multilayer Ceramic 50V NP0 (0402) | 1.0nF | Digi-Key | 490-3244-1-ND |
| 10 | C1-C2, C17, C19, C26-27, C29, C31, C53 C66 | Multilayer Ceramic 10V X7R (0805) | 10µF | Digi-Key | 490-3905-1-ND |
| 8 | C16, C34, C37, C39-40, C51, C59, C75 | Multilayer Ceramic 6.3V X7R (0402) | 1µF | Digi-Key | 311-1702-1-ND |
| 3 | C18, C50, C58 | Multilayer Ceramic 16V X7R (0603) | 1.0µF | Digi-Key | 490-3900-1-ND |
| 6 | C23-24, C57, C61-63 | Multilayer Ceramic 16V X7R (0402) | 0.10µF | Digi-Key | 490-3261-1-ND |
| 2 | C3, C5 | Multilayer Ceramic 50V NPO (0201) | 16pF | Digi-Key | 490-17812-1-ND |
| 6 | C30, C28, C33 C38, C43, C46 | Do Not Stuff | OPEN | OPEN | OPEN |
| 5 | C35-36 C41-42 C65 | Multilayer Ceramic 6.3V X5R (0402) | 10µF | Digi-Key | 490-13211-1-ND |
| 3 | C4, C15, C32 | Do Not Stuff | OPEN | OPEN | OPEN |
| 2 | C49, C60 | Multilayer Ceramic 25V X7R (0402) | 10nF | Digi-Key | 490-6340-1-ND |
| 28 | C6-14, C20, C22 C25, C44-45, C47-48, C54-56, C64, C67-74 | Multilayer Ceramic 6.3V X5R (0201) | 100nF | Digi-Key | 490-3167-1-ND |
| 1 | D7 | Blue 25millicandela 470nm 1210 | Blue Clear | Digi-Key | 67-1871-1-ND |
| 1 | D10 | Yellow Diffused 4.0millicandela 585nm 1206 | Yellow Diffused | Digi-Key | L62307CT-ND |
| 6 | D1-6 | Schottky 30V 0.5A SOD123 Diode | MBR0530T1G | Digi-Key | MBR0530T1GO SCT-ND |
| 2 | D8, D11 | Red Diffused 6.0millicandela 635nm 1206 | Red Diffused | Digi-Key | 67-1003-1-ND |
| 3 | D9, D12-13 | Green Diffused 10millicandela 565nm 1206 | Green Diffused | Digi-Key | 67-1002-1-ND |
| 1 | J1 | 10-Way Shroud Polarized Header | 2x5 | Digi-Key | MHC10K-ND |
| 1 | J2 | Mini Power Jack 0.08" R/A TH | RAPC722X | Digi-Key | SC1313-ND |
| 1 | J4 | 10-Way (2X5) UnShroud 0.1" Header | 2x5 | Digi-Key | S2011EC-05-ND |

| QTY | REFERENCE DESIGNATOR | DESCRIPTION | VALUE | SUGGESTED MANUFACTURER | SUGGESTED PART NUMBER |
| - | - | - | - | - | - |
| 1 | J6 | 20-way Shroud Polarized | 2x10 | Digi-Key | MHC20K-ND |
| 1 | J28 | 4-Way Unshrouded Header | 2x2 | Digi-Key | S2011E-02-ND |
| 1 | J54 | Header 2x17Way, 2mm Pitch, Shrouded, Polarized | 2x17 Pin, 2mm Pitch | Digikey | WM6581-ND |
| 3 | J16, J59, J67 | 3-Pin Header Unshrouded 0.10" | 3 Pin Header | Digi-Key | S1011E-03-ND |
| 3 | J18, J20, J22 | Stereo Mini Jack, SMT | SJ-3523-SMT | Digi-Key | CP-3523SJCT-ND |
| 3 | J19, J37, J39 | 6-Way Unshrouded Header | 2x3 | Digi-Key | S2011E-03-ND |
| 7 | J23, J27, J40, J50-53 | 8-Way Unshrouded Header Dual Row | 2x4 | DigiKey | S2011E-04-ND; or cut S2011E-36-ND |
| 9 | J24, J30, J33-34, J44, J55, J57-58, JP1 | 3-Pos SIP Header | 3-Jumper | Digi-Key | S1011E-03-ND |
| 7 | J25, J42-43, J45-48 | 2-Pin Header Unshrouded Jumper 0.10" | 2-Jumper | Digi-Key | S1011E-02-ND |
| 6 | J3, J29, J35-36, J41, J49 | 2-Pin Header Unshrouded Jumper 0.10"; use Shunt Tyco 881545-2 | 2-Jumper | Digi-Key | S1011E-02-ND |
| 2 | J31, J38 | Binding Post Mini Uninsulated Base TH | Nickel Binding Post | Digikey | J587-ND |
| 2 | J5, J13 | 16-Way Unshrouded | 2x8 | Digi-Key | S2011E-08-ND |
| 3 | J7, J26, J56 | 6-Way Female Socket, 0.1" | 1x6 | Digi-Key | S7039-ND |
| 17 | J8-12, J14-15, J17, J21, J32 J60-66 | 2-Pin Header Unshrouded Jumper 0.10"; use Shunt Tyco 881545-2 | 2-Jumper | Digi-Key | S1011E-02-ND |
| 1 | L1 | 2.2µH Inductor | 2.2µH | Digi-Key | 490-5336-1-ND |
| 4 | MTH1-4 | HEX Standoff 4-40 Nylon 1/2" Standoff RND 4-40THR .500"L ALIM | 4-40 Mounting Hole for Standoff | Digikey | 1902CK-ND |
| 4 | MTH1-4 | Nylon Screw Pan Phillips 4-40 | 4-40 Panhead Screw | Digikey | H542-ND |
| 6 | Q1-6 | Pre-Biased Transistor NPN-DTC114YET1G | DTC114 YET1G | Digi-Key | DTC114YET1GO SCT-ND |
| 1 | R3 | Chip Resistor 1% 50mW Thick Film 0201 | 1k0 | Digi-Key | YAG3431CT-ND |
| 1 | R8 | Chip Resistor 1% 50mW Thick Film 0201 | 1K | Digi-Key | YAG3431CT-ND |
| 1 | R68 | Chip Resistor 1% 63mW Thick Film 0402 | 20k0 | Digi-Key | 311-20.0KLRCT-ND |

| QTY | REFERENCE DESIGNATOR | DESCRIPTION | VALUE | SUGGESTED MANUFACTURER | SUGGESTED PART NUMBER |
| - | - | - | - | - | - |
| 1 | R69 | Chip Resistor 1% 63mW Thick Film 0402 | 1M00 | Digi-Key | 311-1.00MLRCT-ND |
| 1 | R94 | Do Not Supply | OPEN | OPEN | OPEN |
| 1 | R1 | RES 3.74k Ω 1% 1/16W 0402 | 3k74 | Digi-Key | 311-3.74KLRCT-ND |
| 1 | R25 | Chip Resistor 1% 63mW Thick Film 0402 | 1k00 | Digi-Key | 311-1.00KLRCT-ND |
| 4 | R10, R14, R18, R23 | Chip Resistor 1% 50mW Thick Film 0201 | 10k0 | Digi-Key | 311-10KNCT-ND |
| 2 | R92-93 | Chip Resistor 1% 1/20W Thick Film 0201 | 2k67 | Digi-Key | 541- CRCW02012K67FNED CT-ND |
| 3 | R107, R115-116 | Chip Resistor 1% 100mW Thick Film 0402 | 100R | Digi-Key | P100LCT-ND |
| 2 | R12-13 | Chip Resistor 5% 125mW Thick Film 0603 | 0R00 | Digi-Key | P0.0GCT-ND |
| 4 | R16-17, R19, R22 | Do Not Stuff | OPEN | OPEN | OPEN |
| 12 | R2, R38, R70-73, R101-104, R130, R132 | Chip Resistor 1% 100mW Thick Film 0402 | 10k0 | Digi-Key | P10.0KLCT-ND |
| 2 | R24, R76 | Chip Resistor 1% 100mW Thick Film 0402 | 100k | Digi-Key | P100KLCT-ND |
| 2 | R32-33 | Chip Resistor 5% 100mW Thick Film 0402 | 0R00 | Digi-Key | P0.0JCT-ND |
| 9 | R36, R42, R48, R53-54, R75, R79, R111-112 | Chip Resistor 5% 63mW Thick Film 0402 | 0R00 | Digi-Key | P0.0JCT-ND |
| 33 | R4-7, R15, R26-31, R34-35, R43, R45-46, R49, R51, R56-57, R77, R80-89, R97-98 | RES 33R Ω 1/20W 5% 0201 SMD | 33R | DIGIKEY | 311-33NCT-ND |
| 6 | R41, R47, R52, R55, R74, R78 | Chip Resistor 1% 63mW Thick Film 0402 | 49k9 | Digi-Key | 541-49.9KLCT-ND |
| 3 | R44, R50, R59 | Chip Resistor 1% 63mW Thick Film 0402 | 2k00 | Digi-Key | P2.00KLCT-ND |
| 7 | R58 R63, R105-106, R108-110 | Chip Resistor 1% 125mW Thick Film 0805 | 150R | Digi-Key | P150CCT-ND |

| QTY | REFERENCE DESIGNATOR | DESCRIPTION | VALUE | SUGGESTED MANUFACTURER | SUGGESTED PART NUMBER |
| - | - | - | - | - | - |
| 14 | R9, R11, R20-21, R37, R39-40, R60-62, R64-67 | Chip Resistor 1% 50mW Thick Film 0201 | 10k0 | Digi-Key | 311-10KNCT-ND |
| 4 | R90-91, R99-100 | Chip Resistor 1% 1/20W Thick Film 0201 | 2k67 | Digi-Key | 541- CRCW02012K67FNED CT-ND |
| 2 | R95-96 | Chip Resistor 5% 50mW Thick Film 0201 | OPEN | Digi-Key | P0.0JCT-ND |
| 1 | S2 | SPDT Slide Switch PC Mount | SPDT | Digi-Key | EG1918-ND |
| 1 | S3 | 4PDT Slide Switch Vertical Break- Before-Make | 4PDT Slide | Digi-Key | 450-1633-ND |
| 1 | S5 | Tact Switch 6mm Gull Wing | SPST-NO | Digi-Key | 450-1133-ND |
| 6 | S1, S6, S17-20 | 1 Section SPST SMD | 1x SPST | Digi-Key | 563-1003-1-ND |
| 3 | S4, S8, S12 | 2 Section SPST SMD Switch Raised Act | 2x SPST | Digi-Key | CT2192LPST-ND |
| 7 | S9-11, S13-16 | Tact Switch Long Stroke (Normally open) | SPST-MOM | Digi-Key | SW426-ND |
| 1 | TP5 | Mini Test Point White .1" OD | 5002 | Digi-Key | 5002K-ND |
| 10 | TP1-2, TP13, TP15-17, TP19, TP33, TP35-36 | Mini Test Point White .1" OD | 5002 | Digi-Key | 5002K-ND |
| 1 | U1 | Low Latency Audio CODEC with DSP ADAU1797 | ADAU1797 | Analog Devices Inc. | ADAU1797BCBZ-RL |
| 1 | U2 | 32Mbit QSPI CSerial EEPROM- WLCSP-12 | MX25U3232F M2I02 | Digi-Key | 1092- MX25U3232FM2I02- ND |
| 1 | U3 | Adjustable Low-Dropout Voltage Regulator | ADP1715ARM Z-R7 | Digikey | ADP1715ARMZ- R7CT-ND |
| 1 | U5 | SNGL BUS BUFF NON-INV GATE OPEN DRAIN SC70-5 | SN74AUC1G0 7DCKR | DigiKey | 296-12464-1-ND |
| 1 | U6 | High-Accuracy, Ultralow IQ, 500mA, anyCAP Low Dropout Regulator | ADP3335ACP Z-1.8-RL | Digikey | ADP3335ACPZ-1.8- R7CT-ND |
| 1 | U8 | Fixed Low-Dropout Voltage Regulator 1.2V | ADP1713AUJ Z-1.2-R7 | Digikey | ADP1713AUJZ- 1.2-R7CT-ND |
| 1 | U11 | IC TXRX DUAL 3ST 6TSSOP | 74AVC1T45 | Digikey | 568-9222-1-ND |
| 1 | U12 | IC I2C BUS REPEATER 8-TSSOP PCA9617A | PCA9617ADM R2G | DigiKey | 2156- PCA9617ADMR2G- OS-ND |

| QTY | REFERENCE DESIGNATOR | DESCRIPTION | VALUE | SUGGESTED MANUFACTURER | SUGGESTED PART NUMBER |
| - | - | - | - | - | - |
| 1 | U13 | 32Mbit QSPI CSerial EEPROM- WLCSP-12 | MX25U3232F M2I02 | Digi-Key | 1092- MX25U3232FM2I02- ND |
| 1 | U16 | Linear Regulator 3.3V, 100mA TSOT-23-5 | LT1761-3.3 | Digikey | LT1761IS5- 3.3#TRMPBFCT-ND |
| 1 | U17 | Ultra Low Power Step-Down Regulator ADP5302-ACPZ-1 | ADP5302ACP Z-1 | DIGIKEY | ADP5302ACPZ-1- R7CT-ND |
| 1 | U18 | IC 4BIT DUAL BUS TXRX TSSOP16 | SN74AVC4T2 45PWR | DigiKey | 296-18056-1-ND |
| 4 | U4, U7, U9-10 | IC TRANSLATOR BIDIR SIP6 | FXLH1T45L6X | Digikey | FXLH1T45L6XFS CT-ND |
| 1 | Y1 | 24.576MHz Fixed SMD Oscillator 1.8 - 3.3VDC | 24.576MHz | Digi-Key | 535-11729-1-ND |
| 1 | Y2 | Crystal 24.576MHz SM1612 | 24.576MHz | Digi-key | IXA10-FBFF10-24.576 MHZ |

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 9/23 | Initial release | - |
| A | 9/24 | Updated General Description , Evaluation Board , Evaluation Board Block Diagram , Setup and Operation Section, UART Section, Evaluation board schematics, Artwork, and added the Quick Start Section. | 1 - 7, 18 - 26 |

## Notes

ALL  INFORMATION  CONTAINED  HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY  RESULT  FROM  ITS  USE.  SPECIFICATIONS  ARE  SUBJECT  TO  CHANGE  WITHOUT  NOTICE.  NO  LICENSE,  EITHER  EXPRESSED  OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS, IN WHICH ADI PRODUCTS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.