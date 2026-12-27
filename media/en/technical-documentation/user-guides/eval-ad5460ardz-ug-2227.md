<!-- lastmod 2025-06-05 -->
<!-- image -->

UG-2227

## Evaluating the AD5460 Quad-Channel, Software Configurable Output with Compatibility to HART Modem

## FEATURES

- Fully-featured evaluation board for the AD5460
- Custom power solution utilizing the MAX17691B and a multiwinding transformer
- System isolation provided by the MAX14483
- On-board 2.5V ADR4525 reference
- SPI-compatible Arduino and PMOD connector
- PC-based Analysis | Control | Evaluation (ACE ) Software for control
- No-OS MBED drivers providing example code in C

## EVALUATION KIT CONTENTS

- EVAL-AD5460ARDZ evaluation board

## EQUIPMENT NEEDED

- [EVAL-SDP-CK1Z (SDP-K1)](https://www.analog.com/en/design-center/evaluation-hardware-and-software/evaluation-boards-kits/sdp-k1.html)
- Bench top power supply and connector cables
- PC running Windows ®  7 SP1 (32/64-bit), Windows 8.1 (32/64-bit), Windows 10 (32/64-bit)

## DOCUMENTS NEEDED

- AD5460 data sheet
- MAX17691B data sheet
- MAX14483 data sheet
- ADR4525 data sheet

## SOFTWARE NEEDED

- ACE software
- AD5460 ACE plug-in to be installed from ACE software's Plug-in Manager

## GENERAL DESCRIPTION

The EVAL-AD5460ARDZ is a fully-featured evaluation board that a user can use to evaluate the features of the AD5460 as a full system solution. Power is provided by the MAX17691B isolated flyback solution. Digital channels isolation utilizes the MAX14483 isolator.

The AD5460 is a quad-channel, software-configurable analog output device. The device has functionality for analog output and thermocouple with a compatible serial-peripheral interface (SPI).

A user can control the EVAL-AD5460ARDZ by a system demonstration platform (SDP) board. The EVAL-SDP-CK1Z (SDP-K1) board allows the EVAL-AD5460ARDZ to be controlled by the USB port of a PC using the AD5460 ACE software. The EVALAD5460ARDZ requires an operating supply of 24V. The PC provides power to the EVAL-SDP-CK1Z (SDP-K1) board.

Full specifications on the AD5460, MAX17691B, and MAX14483 are available in the corresponding data sheets available from Analog Devices, Inc., and must be consulted with this user guide when using the EVAL-AD5460ARDZ board.

## TABLE OF CONTENTS

| Features................................................................ 1 Evaluation Kit Contents......................................... 1 Equipment Needed................................................1 Documents Needed...............................................1 Software Needed...................................................1 General Description...............................................1 Evaluation Board Photograph ...............................3 EVAL-AD5460ARDZ Mounted on SDP-K1 and Powered on.................................................. 4 Evaluation Board Hardware...................................5 Board Layout......................................................5 Header Configuration Options............................6 Power Supplies.................................................. 7 SPI Communication............................................8 Reference Options............................................. 8 | Generic ID........................................................ 11 Software Quick Start Procedures........................ 12 Accessing ACE Software for AD5460 Evaluation ......................................................12 Configuring the EVAL-AD5460ARDZ...............12 Using the Software for Evaluation....................12 MBED Examples Using No-OS Driver Quick Start Installing MBED Cloning the AD5460 Project Examples GitHub Compiling the Example Projects...................... Programming the EVAL-SDP-CK1Z (SDP- K1) |
| - | - |
| Output Test REVISION HISTORY 6/2025-Rev. 0 to Rev. A |  |
|  | Procedures................................................20 CLI.........................................20 Repository..........................................20 20 .................................................................20 Ordering Information............................................21 Bill of Materials.................................................21 |
| Channels................................................ 8 |  |
| Points........................................................10 |  |
| Changes to Figure 1........................................................................................................................................ | 3 |
| Changes to Figure 2........................................................................................................................................ | 4 |

4/2025-Revision 0: Initial Version

## EVALUATION BOARD PHOTOGRAPH

Figure 1. EVAL-AD5460ARDZ Evaluation Board Photograph

<!-- image -->

## EVAL-AD5460ARDZ MOUNTED ON SDP-K1 AND POWERED ON

Figure 2. EVAL-AD5460ARDZ Mounted on SDP-K1

<!-- image -->

## EVALUATION BOARD HARDWARE

## BOARD LAYOUT

The EVAL-AD5460ARDZ is laid out with the following three isolated zones:

- PGND: The input power supply is applied to the power side of the EVAL-AD5460ARDZ.
- MGND: Communications to the EVAL-AD5460ARDZ are received on the micro side by the SDP Arduino header connection.
- GND: The AD5460 and all related circuitry are on the AD5460 (or field) side of the EVAL-AD5460ARDZ.

Each zone is separated by a 2.2mm isolation barrier. Figure 3 shows the two isolation zones as these zones are laid out on the EVAL-AD5460ARDZ.

Figure 3. Isolation Zones on the EVAL-AD5460ARDZ

<!-- image -->

## EVALUATION BOARD HARDWARE

## HEADER CONFIGURATION OPTIONS

Configuration headers must be set by the jumpers properly for operation of the EVAL-AD5460ARDZ. The functions and default states of these options are listed in Table 1. Before applying power

Table 1. Header Configurations and Jumper Functionality

| Header Group | Header (Jumper) | Function | Description | Default Position |
| - | - | - | - | - |
| POWER SUPPLIES | P41 | AD5460 main Supply | Dual or single supply configuration. | Dual supply Pin 1 to Pin 2 |
|  | P46 | AVSS power rail | Configure the AVSS power rail input from flyback or external connector. | Flyback Pin 2 to Pin 3 |
|  | P43 | AVCC power rail | Configure the AVCC power rail input from flyback or external connector. | Flyback Pin 2 to Pin 3 |
|  | P45 | DVCC power rail | Configure the DVCC power rail input from flyback or external connector. | Flyback Pin 2 to Pin 3 |
|  | P36 | AVDD_HI power rail | Configure the AVDD_HI power rail input from flyback or external connector. | Flyback Pin 2 to Pin 3 |
|  | P40 | AVDD_LO power rail | Configure the AVDD_LO power rail input from flyback or external connector. | Flyback Pin 2 to Pin 3 |
| EXTERNAL REFERENCE | P9 | External reference | Connect 2.5V external reference output to AD5460 REFIO pin. | External reference |
| SPI | JP1 | SPI address | Configuration of SPI address of AD5460. | Address 00 (no jumper is placed) (default) |
| SPI/DIGITAL | P7 | Isolators power | Power for isolators at Arduino side of the board. | (Default) Pin 1 to Pin 2 |
| DIGITAL | P8 | RESET or LDAC signal | Activates RESET or LDAC signal generated at Arduino side. | RESET connected |
| CHANNEL OUTPUT TERMINALS | P24 | 2-wire feedback sensing configuration for Channel A | Bypass 10kΩ resistor between +VSENSEP_A and VIOUT_A for 2-wire feedback sensing. | Bypassed (default) |
|  | P32 | 2-wire feedback sensing configuration for Channel B | Bypass 10kΩ resistor between +VSENSEP_B and VIOUT_B for 2-wire feedback sensing. | Bypassed (default) |
|  | P25 | 2-wire feedback sensing configuration for Channel C | Bypass 10kΩ resistor between +VSENSEP_C and VIOUT_C for 2-wire feedback sensing. | Bypassed (default) |
|  | P33 | 2-wire feedback sensing configuration for Channel D | Bypass 10kΩ resistor between +VSENSEP_D and VIOUT_D for 2-wire feedback sensing. | Bypassed (default) |
|  | P22 | Snubber network on Channel A | Connects snubber network on Channel A. | Snubber network is connected disconnected (default) |
|  | P23 | Snubber network on Channel B | Connects snubber network on Channel B. | Snubber network is disconnected (default) |
|  | P26 | Snubber network on Channel C | Connects snubber network on Channel C. | Snubber network is disconnected (default) |
|  | P29 | Snubber network on Channel D | Connects snubber network on Channel D. | Snubber network is disconnected (default) |
|  | P20 | CCOMP configuration | Connects CCOMP_A and VIOUT_A. | CCOMP is connected (default) |
|  | P30 | CCOMP configuration | Connects CCOMP_B and VIOUT_B. | CCOMP is connected (default) |
|  | P21 | CCOMP configuration | Connects CCOMP_C and VIOUT_C. | CCOMP is connected (default) |

and signals to the EVAL-AD5460ARDZ, ensure that all links are set to the default positions, as defined in Table 1.

## EVALUATION BOARD HARDWARE

Table 1. Header Configurations and Jumper Functionality (Continued)

| Header Group | Header (Jumper) | Function | Description | Default Position |
| - | - | - | - | - |
|  | P31 | CCOMP configuration | Connects CCOMP_D and VIOUT_D. | CCOMP is connected (default) |
|  | P12, P16 | RSET configuration | Selects between internal/external RSET configuration of Channel A. | Internal RSET (default) |
|  | P13, P17 | RSET configuration | Selects between internal/external RSET configuration of Channel B. | Internal RSET (default) |
|  | P14, P18 | RSET configuration | Selects between internal/external RSET configuration of Channel C. | Internal RSET (default) |
|  | P15, P19 | RSET configuration | Selects between internal/external RSET configuration of Channel D. | Internal RSET (default) |

## POWER SUPPLIES

The EVAL-AD5460ARDZ comes with a power supply connector VIN (P37) that provides power directly to the flyback. Set this supply to 24V (range between 19.2V and 28.8V).

The flyback solution utilizing the MAX17691B generates the following isolated supply voltages to the AD5460:

- +AVDD\_HI provides the AD5460 AVDD\_HI voltage supply, VAVDD\_HI , of 21V.
- +AVCC\_DVCC provides the AD5460 AVCC and DVCC voltage supplies, V AVCC and V DVCC , of 5V.
- +AVDD\_LO provides the AD5460 AVDD\_LO voltage supply, VAVDD\_LO , of 13V.
- -AVSS provides the AD5460 AVSS voltage supply, V AVSS , of -16V.

The MAX17691B flyback also provides power to a 2.5V external reference (ADR4525). Use the ADR4525 as an alternative to the AD5460 on-chip reference. On-board isolator MAX14483 is powered by IODVCC domain of the AD5460.

Figure 4. Power Supplies Connectors and Headers

<!-- image -->

Optionally, supply each power supply rail externally by a connector, AVDD\_HI by P38, AVDD\_LO by P39, IODVCC by P44, AVCC by P42, and AVSS by P47. This gives user a flexibility of the AD5460 evaluation under various power supply conditions.

To use an external connector, change configuration of the corresponding header (P36 for AVDD\_HI, P40 for AVDD\_LO, P43 for AVCC, P45 for IODVCC, and P47 for AVSS). Headers are placed below the power connectors, and the setting for using an external connector is labeled as EXT. By default, the board is configured to use the flyback solution labeled at jumpers as FLYBACK.

Figure 4 shows the placement of power connector and power configuration headers on the EVAL-AD5460ARDZ board.

## EVALUATION BOARD HARDWARE

## SPI COMMUNICATION

The EVAL-SDP-CK1Z (SDP-K1) board handles the communication to the EVAL-AD5460ARDZ by the PC. The EVAL-SDP-CK1Z (SDPK1) is connected to the EVAL-AD5460ARDZ using the Arduino header connections.

The EVAL-SDP-CK1Z (SDP-K1) board controls the SPI communication using MAX14483 isolator.

The address pins header JP1 is available to configure the SPI address of the AD5460. For default configuration of SPI address header, place one jumper between Pin 1 and Pin 2 and place another jumper between Pin 3 and Pin 4. The default address is 00 and must be configured during evaluation of the AD5460 when using ACE software. The SPI address header (JP1) configuration is shown in Table 2.

Table 2. JP1 - SPI Address Header Configuration

| Binary Address | Pin 1 to Pin 2 | Pin 3 to Pin 4 |
| - | - | - |
| 00 | Open | Open |
| 01 | Open | Closed |
| 10 | Closed | Open |
| 11 | Closed | Closed |

SYNC (also called chip select) signal is configured by P8 jumper setting. P8 jumper allows to use alternative pins to drive this signal. For evaluation using ACE software, jumper must be placed between Pin 1 and Pin 3 of P8 header. SYNC signal configuration by header P8 is shown in Table 1.

The isolators on the Arduino connector side are powered by the EVAL-SDP-CK1Z (SDP-K1) board. Place the jumper at header P7 between Pin 1 and Pin 2 as per default configuration to ensure sufficient power for the isolator during operation.

A reset button (S1) is also available on the EVAL-AD5460ARDZ to manually reset the AD5460.

## REFERENCE OPTIONS

By default, the EVAL-AD5460ARDZ is configured to use an external reference, the ADR4525. The external reference is connected to a REFIN signal by placing the jumper at header P9 between Pin 1 and Pin 2. Alternatively, use the AD5460 on-chip reference by placing the jumper at header P9 between Pin 2 and Pin 3 and enabling an internal reference. The internal reference of the AD5460 is enabled by SPI write to relevant register. For more details, refer to the AD5460 data sheet. Figure 5 shows a schematic snippet. For more details, refer to the schematics available on the product web page.

Figure 5. External Reference Connection

<!-- image -->

## OUTPUT CHANNELS

The AD5460 channels are configured, as shown in the AD5460 data sheet. The EVAL-AD5460ARDZ features the following four channels: Channel A, Channel B, Channel C, and Channel D. There is one output (VIOUT\_x), two sensing (+VSENSEP\_x, -VSENSEN\_x) screw terminal blocks, and one HART input connection for each channel.

Use the VIOUT\_x and GNDx screw terminals to connect the required load to the AD5460 channel.

In HART channel mode, HART input connection (CHx) in P11 header is connected for interfacing it with HART modem.

Each channel has the configuration headers (P24, P32, P25, P33). By default, the jumper is placed to this configuration header for generating voltage output with 2-wire feedback sensing. Disconnect the jumper if a 3-wire voltage output channel function is required.

Each channel has the configuration headers (P22, P23, P26, P29) for connecting VIOUT\_x to snubber network for driving inductive loads of high Q. For more details on snubber network, refer to the AD5460 data sheet.

Each channel has the configuration headers (P12, P16, P13, P17, P14, P18, P15, P19) for connecting CHART\_x to either internal RSET or external RSET mode. For more details on RSET configuration, refer to the AD5460 data sheet.

Figure 6 shows the output channels, connectors, configuration headers, and test points placement.

## EVALUATION BOARD HARDWARE

Figure 6. Output Channels

<!-- image -->

## EVALUATION BOARD HARDWARE

## TEST POINTS

Multiple test points are available on the EVAL-AD5460ARDZ for all critical pins and on the connector screw terminals. Each board section has relevant ground test points, such as DGND, GND, MGND TP1, and PGND. The test points locations are shown in Figure 7. Along with dedicated test points, use each header to probe a corresponding signal.

Figure 7. EVAL-AD5460ARDZ Test Points

<!-- image -->

## EVALUATION BOARD HARDWARE

## GENERIC ID

Evaluation board with AD5460 generic carries EVAL-AD5460ARDZ label.

The GENERIC\_ID register contains generic identifier in the 3 bits GENERIC\_ID bit field. Table 3 shows the identifiers for each part.

Table 3. GENERIC\_ID Identification

| Part | GENERIC_ID |
| - | - |
| AD5460 | 0 (000 binary) |

## SOFTWARE QUICK START PROCEDURES

## ACCESSING ACE SOFTWARE FOR AD5460 EVALUATION

To evaluate the AD5460, do the following steps:

1. Download and install the ACE software.
2. Open the ACE applications (see Figure 8).
3. Go to Plug-in Manager .
4. Click Available Packages and search for the AD5460.
5. Click AD5460 ACE plug-in Board.AD5460 and click Install Selected . This installs the AD5460 board plug-in and a user can find this in Home tab.

Figure 8. ACE Application Plug-In Manager Window

<!-- image -->

## CONFIGURING THE EVAL-AD5460ARDZ

To set up the EVAL-AD5460ARDZ, do the following steps:

1. Set VIO\_ADJUST to 3.3V using the P14 header (close to USB C) on the EVAL-SDP-CK1Z (SDP-K1) board.
2. Connect a USB cable to the PC, and then to the EVAL-SDPCK1Z (SDP-K1) board.
3. Connect the EVAL-SDP-CK1Z (SDP-K1) board to the EVALAD5460ARDZ.
4. Power up the EVAL-AD5460ARDZ with the relevant power supplies.
5. Open the ACE software.
6. The EVAL-SDP-CK1Z (SDP-K1) program automatically updates the ACE drivers. The DS1 diode (next to USB C connector) at EVAL-SDP-CK1Z (SDP-K1) flashes. Do this step when EVALSDP-CK1Z (SDP-K1) is connected with the running ACE GUI.
7. The board appears as Attached Hardware (see Figure 9). To continue, double-click the AD5460 Board window.

Figure 9. ACE Evaluation Software - Attached Hardware

<!-- image -->

## USING THE SOFTWARE FOR EVALUATION

## Main AD5460 Tab

The main AD5460 tab view is shown in Figure 10, which shows the interactive blocks of the AD5460. To configure the AD5460, click the interactive blocks. The interactive blocks have darker blue color compared to static figures.

The main AD5460 tab view allows configuration of functions and ranges of output channels, DAC, Diagnostic MUX, SPI Temperature Sensor, Watchdog Timer, and GPIOs.

When switching channel functions, always configure the corresponding channel back to high impedance prior to making the channel function change. For more details, refer to the AD5460 data sheet.

To access the ALERTS and STATUS tab of the AD5460, click Alerts and Status .

To access the register map, click the Proceed to Memory Map button at the bottom right corner of the window.

Each AD5460 ACE sub-windows have evaluation control panel, see Figure 11. Control panel is placed at top of the sub-window. Control panel buttons have the following function:

- Apply Changes : Writes configured values and bit fields of the ACE GUI into the AD5460 register map by SPI.
- Read All : Reads all registers of the AD5460.
- Reset Chip : Initiates software reset of the AD5460 by SPI.
- Diff : Highlights the register value differences at Memory Map view, and allow to write register values configured at ACE. To do this change, click Apply Changes .
- Software Defaults : Configure the registers to its default values. To do this change, click Apply Changes .
- Memory Map Side-By-Side : Allows to turn on register map of the AD5460.

600

## SOFTWARE QUICK START PROCEDURES

Figure 10. Main AD5460 Tab View

<!-- image -->

Figure 11. Evaluation Control Panel

<!-- image -->

010

## SOFTWARE QUICK START PROCEDURES

## SPI Configuration

To configure the SPI communication, in the GUI device view, click Configure SPI button, then select the required parameters.

<!-- image -->

nGNn AVSS

Figure 12. SPI Configuration Pop-Up Window

## SOFTWARE QUICK START PROCEDURES

## GPIO Configuration

To configure the GPIOs, click the corresponding GPIO pin and, then select required settings.

<!-- image -->

nGNN

AVSS

Figure 13. GPIO Configuration Pop-Up Window

## SOFTWARE QUICK START PROCEDURES

## Channel Configuration

To configure an output channel, click Configure CHx button and set the parameters.

Figure 14. Output Channel Configuration Pop-Up Window

<!-- image -->

## SOFTWARE QUICK START PROCEDURES

## ALERTS and STATUS Tab

The ALERTS and STATUS tab shows the LIVE STATUS register bits on the right, which reflects the currently ongoing alerts (cause of those alerts is not removed yet), and the STATUS column reflects Analog\_ALERT\_STATUS and DIGITAL\_ALERT\_STATUS register bits. MASK column allows user to mask alerts.

Click Clear Status Flags to clear all active alerts. Clear all alerts after reset of the part. For a snapshot of the ALERTS and STATUS tab, see Figure 15.

Figure 15. ALERTS and STATUS Tab View

<!-- image -->

The RESET\_OCURRED bit is active once reset is complete. It is indicated by LED in ALERTS and STATUS window and also on RESET pin in device view. This alert informs the user that a reset of the AD5460 has occurred.

## SOFTWARE QUICK START PROCEDURES

## Diagnostic Measurement Configuration

The AD5460 features a diagnostic measurement output ANA\_MUX\_OUT, which is configured by DIAG\_CONFIG register. For more details on diagnostics, refer to the AD5460 data sheet.

To configure the diagnostic measurement, in GUI device view, click ANA\_MUX\_OUT pin, then select the feature to be diagnosed.

Figure 16. ANA\_MUX\_OUT Configuration Pop-Up Window

<!-- image -->

## SOFTWARE QUICK START PROCEDURES

## Register Map

Use the register map to interface directly to the AD5460. To write each register change by SPI to AD5460, click Apply Changes .

To open more details in another window, click an individual register. Configure the individual bit fields in the register in the detailed register window.

Figure 17. Register Map Windows

<!-- image -->

Figure 17 shows the register map and detailed register window.

## MBED EXAMPLES USING NO-OS DRIVER QUICK START PROCEDURES

The embedded examples provided with the EVAL-AD5460ARDZ board are developed to be run on the EVAL-SDP-CK1Z (SDP-K1) board under the MBED OS platform.

To compile the examples and drivers, the following platforms are required:

- Linux OS (Raspberry OS or Ubuntu).
- MBED CLI1.
- Configure the path to the GCC Arm ®  Compiler.

## INSTALLING MBED CLI

To install the MBED CLI, do the following steps:

```
sudo apt install python3 python3-pip git mercu► rial sudo python3 -m pip install mbed -cli pyelf► tools sudo apt install gcc-arm-none-eabi
```

## CLONING THE AD5460 PROJECT EXAMPLES GITHUB REPOSITORY

The AD5460 drivers and example codes are available in the following locations in GitHub.

- [Drivers.](https://github.com/analogdevicesinc/no-OS/tree/main/drivers/dac/ad5460)
- [AD5460 project examples.](https://github.com/analogdevicesinc/no-OS/tree/main/projects/ad5460)

To clone the GitHub repository to user's local drive, open a terminal and go to the required local folder. Once the folder opens, type the following command:

```
git clone --recursive https://token@Gi► thub.com/analogdevicesinc/no-OS
```

Change directory to libraries/mbed/mbed\_os inside the cloned repository by the following command:

```
sudo pip install -r requirements.txt
```

## COMPILING THE EXAMPLE PROJECTS

The examples are located in the folder projects/ad5460 inside the cloned repository.

To select the example to be compiled, open the Makefile file. Inside this file, there is a list of examples, as shown below:

```
#Select the example you want to enable by choosing y for enabling and n for disabling BASIC_EXAMPLE=y CHANNEL_OUTPUT_EXAMPLE =n VOLTAGE_OUTPUT_EXAMPLE=n CURRENT_OUTPUT_EXAMPLE =n #Select the device you want to enable by choosing y for enabling and n for disabling include../../tools/scripts/generic_variables.mk include src.mk include ../../tools/scripts/generic.mk
```

To select the example, change the n to y . A user can select only one example at a time.

If a user changes the selection, then execute the following command before compiling:

```
make reset
```

To compile the selected example type:

```
make PLATFORM=mbed
```

## PROGRAMMING THE EVAL-SDP-CK1Z (SDPK1)

After the compilation finishes, a binary file named ad5460.bin is generated in the build directory. To program the EVAL-SDP-CK1Z (SDP-K1), connect the EVAL-SDP-CK1Z (SDP-K1) to the PC with a USB cable. After mounting the EVAL-SDP-CK1Z (SDP-K1) in Linux, the EVAL-SDP-CK1Z (SDP-K1) must appear in the file explorer as a removable device. Drag and drop the ad5460.bin file from the build directory to the EVAL-SDP-CK1Z (SDP-K1) directory. After the copying process finishes, the EVAL-SDP-CK1Z (SDP-K1) automatically starts the programming cycle and the LEDs start blinking. The LEDs stop blinking once the programming cycle ends. At this point, reset the EVAL-SDP-CK1Z (SDP-K1) to execute the new firmware. A user can see output on mbed Serial Com Port configured with 11500 baud rate.

## ORDERING INFORMATION

To order the EVAL-AD5460ARDZ board, contact Analog Devices, Inc.

## BILL OF MATERIALS

Table 4. Bill of Materials for EVAL-AD5460ARDZ

| Quantity | Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - | - |
| 1 | PCB | PCB | Analog Devices, Inc. Supplied | 08_080866c |
| 8 | +VSENSEP_A, +VSENSEP_B, +VSENSEP_C, +VSENSEP_D, -VSENSEN_A, -VSENSEN_B, -VSENSEN_C, -VSENSEN_D | Connectors, PCB test points, yellow | Vero Technologies | 20-313140 |
| 13 | AVCC5V, AVDDHI, AVDDLO, AVSS, IODVCC, LDO1V8, REFIN, REFOUT, VIN, VIOUT_A, VIOUT_B, VIOUT_C, VIOUT_D | Connectors, PCB test points, red | Vero Technologies | 20-313137 |
| 13 | C1, C2, C8, C9, C11, C49, C50, C51, C52, C72, C73, C75, C76 | Ceramic capacitors, 10μF, 100V, 10%, X7S, 1210 | Murata | GRM32EC72A106KE05L |
| 2 | C10, C74 | Ceramic capacitors, low ESR, 22μF, 16V, 20%, X7R, 1210 | TDK | C3225X7R1C226M250AC |
| 7 | C13, C15, C16, C21, C24, C25, C33 | Ceramic capacitors, 0.1μF, 16V, 10%, X7R, 0402 | Wurth Elektronik | 885012205037 |
| 3 | C14, C17, C82 | Ceramic capacitors, 10μF, 25V, 20%, X5R, 0603 | Wurth Elektronik | 885012106031 |
| 5 | C18, C22, C27, C80, C81 | Ceramic capacitors, 0.1μF, 50V, 10%, X7R, 0603 | AVX | 06035C104KAT2A |
| 5 | C19, C38, C39, C40, C41 | Ceramic capacitors, 1μF, 25V, 10%, X7R, 0603 | Wurth Elektronik | 885012206076 |
| 2 | C20, C23 | Ceramic capacitors, 2.2μF, 50V, 10%, X7R, 0805 | Taiyo Yuden | UMK212BB7225KG-T |
| 1 | C26 | Ceramic capacitor, 4.7μF, 16V, 10%, X6S, 0603 | Murata | GRM188C81C475KE11D |
| 1 | C28 | Ceramic capacitor, 4.7μF, 25V, 10%, X6S, 0603 | Murata | GRM188C81E475KE11D |
| 2 | C29, C32 | Ceramic capacitors, 2.2μF, 6.3V, 10%, X5R, 0402 | Murata | GRM155R60J225KE95D |
| 1 | C3 | Ceramic capacitor, low ESR, 2.2μF, 16V, 10%, X7S, 0603, AEC-Q200 | TDK | CGA3E1X7S1C225K080AC |
| 4 | C34, C35, C36, C37 | Ceramic capacitors, 0.022μF, 10V, 10%, X7R, 0402 | Kemet | C0402C223K8RACTU |
| 1 | C4 | Ceramic capacitor, low ESR, 1000pF, 50V, 10%, X7R, 0402, AEC-Q200 | TDK | CGA2B2X7R1H102K050BA |
| 8 | C42, C43, C44, C45, C46, C47, C48, C53 | Ceramic capacitors, 0.082μF, 16V, 10%, X7R, 0603 | Phycomp (Yageo) | 2238 786 15648 |
| 4 | C54, C55, C64, C65 | Ceramic capacitors, 220pF, 50V, 5%, C0G, 0805 | Wurth Elektronik | 885012007059 |
| 4 | C56, C61, C62, C63 | Ceramic capacitors, 2200pF, 50V, 10%, X7R, 0402 | Yageo | CC0402KRX7R9BB222 |
| 4 | C57, C59, C66, C68 | Ceramic capacitors, 4.7NF, 100V, 10%, X7R, 0805 | Wurth Elektronik | 885012207120 |
| 1 | C6 | Ceramic capacitor, 0.012μF, 16V, 10%, X7R, 0402 | AVX | 0402YC123KAT2A |
| 1 | C60 | Ceramic capacitor, 4700pF, 16V, 10%, X7R, 0603 | Kemet | C0603C472K4RACTU |
| 1 | C7 | Ceramic capacitor, 100pF, 16V, 10%, X7R, 0402 | AVX | 0402YC101KAT2A |
| 4 | C71, C77, C78, C79 | Ceramic capacitors, 3300pF, 3000V, 10%, X7R, 1812 | Vishay | HV1812Y332KXHATHV |
| 1 | D1 | Single Zener diode, 36V, 5%, DO214-AC, AEC- Q101 | Onsemi | SZ1SMA5938BT3G |
| 1 | D10 | Zener diode, 17V, 2%, 19Ω, 1/2W, SOD-123 | Vishay | MMSZ5247C-E3-08 |
| 4 | D11, D13, D15, D17 | TVS diodes, bidirectional | Fairchild Semiconductor | SMBJ36CA |
| 1 | D19 | Small signal Schottky diode, 100V, 0.2A, SOD-523 | ST Microelectronics | BAT41KFILM |
| 1 | D2 | Diode switching, 100V, 1A, DO-214AC | Diodes Inc. | S1B-13-F |
| 4 | D3, D4, D6, D20 | Schottky diodes (TMBS), rectifiers, 100V, 3A, D0-220AA, AEC-Q101 | Vishay | V3PM10-M3/H |
| 1 | D5 | Schottky diode barrier rectifier, 50V, 3A, DO-214AB | Vishay | SS35-E3/57T |
| 1 | D7 | Zener diode, 22V, 2%, 29Ω, 1/2W, SOD-123 | Vishay | MMSZ5251C-E3-08 |
| 1 | D8 | Zener diode, 14V, 2%, 15Ω, 1/2W, SOD-123 | Vishay | MMSZ5244C-E3-08 |
| 1 | D9 | Zener diode, 5.3V, 0.25W, 4%, SOT-23-3, AEC- Q101 | Nexperia | PLVA653A,215 |

## ORDERING INFORMATION

Table 4. Bill of Materials for EVAL-AD5460ARDZ (Continued)

| Quantity | Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - | - |
| 7 | GND, GND0, GND1, GND2, GND3, PGND, TP1 | Connectors, PCB test points, black | Vero Technologies | 20-2137 |
| 1 | DS1 | Hyper red LED, SMD | Kingbright | APHHS1005SURCK |
| 5 | DS2, DS3, DS4, DS5, DS6 | Green LEDs, SMD | Kingbright | APHHS1005ZGC |
| 1 | JP1 | PCB connector, header, male pin, 2X M000385 | Wurth Elektronik | 61300421121 |
| 1 | P1 | PCB connector, receptacle, 25mil, square post, 2.54mm pitch | Samtec | SSQ-106-03-G-S |
| 1 | P10 | PCB connector, header, 12 positions, male pin, solder termination | Samtec | TSW-106-07-G-D |
| 1 | P11 | PCB connector, header, 12 positions, male pin, solder termination, unshrouded, 0.635mm square post tripple row, 5.84mm mating post, 2.54mm solder tail, 2.54mm pitch-mating | Samtec | TSW-104-07-G-T |
| 25 | P7, P8, P9, P12, P13, P14, P15, P16, P17, P18, P19, P24, P25, P32, P33, P36, P40, P41, P43, P45, P46, P48, P49, P50, P51 | PCB connectors, unshrouded, header, 2.54mm pitch, 6mm post height | Wurth Elektronik | 61300311121 |
| 2 | P2, P5 | PCB connectors, receptacles, 25mil, square post, 2.54mm pitch | SAMTEC | SSQ-108-03-G-S |
| 8 | P20, P21, P22, P23, P26, P29, P30, P31 | PCB connectors, 2 positions, unshrouded, header, 2.54mm pitch, vertical | Wurth Elektronik | 61300211121 |
| 10 | P27, P28, P34, P35, P37, P38, P39, P42, P44, P47 | PCB connectors, 4 positions, terminal blocks single row, 3.5mm pitch, 3.5mm solder tail | Phoenix Contact | 1751264 |
| 1 | P3 | PCB connector, receptacle, 25mil, square post, dual row, 2.54mm pitch | Samtec | SSQ-103-03-G-D |
| 1 | P4 | PCB connector, unshrouded, header, right angle, 2.54mm pitch | Samtec | TSW-106-08-L-D-RA |
| 1 | P6 | PCB connector, receptacle, 25mil, square post, 2.54mm pitch | Samtec | SSQ-110-03-G-S |
| 1 | R1 | Resistor, SMD, 3.3MΩ, 1%, 1/16W, 0402 | Yageo | RC0402FR-073M3L |
| 2 | R10, R12 | Resistors, SMD, 22.1Ω, 1%, 1/8W, 0603, AEC-Q200 | KOA Speer Electronics, Inc. | RK73H1JTTD22R1F |
| 1 | R11 | Resistor, SMD, 10Ω, 1%, 1/10W, 0603, AEC-Q200 | Vishay | CRCW060310R0FKEA |
| 1 | R14 | Resistor, SMD, 1Ω, 1%, 1/8W, 0603, AEC-Q200 | KOA Speer Electronics, Inc. | RK73H1JTTD1R00F |
| 8 | R16, R19, R22, R35, R58, R59, R70, R71 | Resistors, SMD, 100kΩ, 1%, 1/16W, 0603 | Multicomp (SPC) | MC0063W06031100K |
| 1 | R2 | Resistor, SMD, 249kΩ, 1%, 1/16W, 0402 | Yageo | RC0402FR-07249KL |
| 17 | R23, R25, R27, R29, R30, R31, R32, R33, R34, R56, R57, R68, R69, R80, R81, R82, R83 | Resistors, SMD, 10kΩ, 1%, 1/10W, 0603, AEC- Q200 | Panasonic | ERJ-3EKF1002V |
| 1 | R26 | Resistor, SMD, 1kΩ, 1%, 1/10W, 0402, AEC-Q200 | Panasonic | ERJ-2RKF1001X |
| 1 | R28 | Resistor, SMD, 0Ω, jumper, 1/10W, 0603, AEC- Q200 | Panasonic | ERJ-3GEY0R00V |
| 1 | R3 | Resistor, SMD, 100kΩ, 1%, 1/10W, 0402, AEC- Q200 | Panasonic | ERJ-2RKF1003X |
| 4 | R36, R37, R38, R39 | Resistors, SMD, 649Ω, 1%, 1/10W, 0402, AEC- Q200 | Panasonic | ERJ-2RKF6490X |
| 4 | R40, R42, R44, R46 | Resistors, SMD, 7.87kΩ, 1%, 1/16W, 0402, AEC- Q200 | TE Connectivity | RQ73C1E7K87BTD |
| 4 | R41, R43, R45, R47 | Resistors, SMD, 130Ω, 1%, 1/10W, 0402, AEC- Q200 | Panasonic | ERJ-2RKF1300X |
| 4 | R48, R55, R60, R61 | Resistors, SMD, 3.9kΩ, 1%, 1/10W, 0603 | Yageo | RC0603FR-073K9L |
| 8 | R49, R51, R52, R54, R62, R64, R65, R67 | Resistors, SMD, 2kΩ, 1%, 1/10W, 0603, AEC-Q200 | Panasonic | ERJ-3EKF2001V |
| 1 | R5 | Resistor, SMD, 200kΩ, 1%, 1/10W, 0402, AEC- Q200 | Panasonic | ERJ-2RKF2003X |

## ORDERING INFORMATION

Table 4. Bill of Materials for EVAL-AD5460ARDZ (Continued)

| Quantity | Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - | - |
| 12 | R50, R53, R63, R66, R76, R79, R87, R88, R89, R90, R91, R92 | Resistors, SMD, 0Ω, 1/10W, 0805 | Multicomp (SPC) | MC01W08050R |
| 1 | R6 | Resistor, SMD, 10kΩ, 1%, 1/10W, 0402, AEC-Q200 | Panasonic | ERJ-2RKF1002X |
| 1 | R7 | Resistor, SMD, 226kΩ, 1%, 1/10W, 0603, AEC- Q200 | Panasonic | ERJ-3EKF2263V |
| 1 | R72 | Resistor, SMD, 56kΩ, 1%, 1/10W, 0402, AEC-Q200 | Panasonic | ERJ-2RKF5602X |
| 1 | R76 | Resistor, SMD, 0Ω, jumper, 1/4W, 1206, AEC-Q200 | Panasonic | ERJ-8GEY0R00V |
| 2 | R77, R78 | Resistors, SMD, high voltage, 4.7MΩ, 5%, 1/2W, 2010 | Bourns Inc. | CHV2010-JW-475ELF |
| 1 | R8 | Resistor, SMD, 23.7kΩ, 1%, 1/10W, 0402, AEC- Q200 | Panasonic | ERJ-2RKF2372X |
| 1 | R84 | Resistor, SMD, 10Ω, 1%, 1/8W, 0805, AEC-Q200 | Panasonic | ERJ-6ENF10R0V |
| 1 | R85 | Resistor, SMD, 0Ω, 1/8W, 0805, AEC-Q200 | Panasonic | ERJ-6GEY0R00V |
| 1 | R86 | Resistor, SMD, 0Ω, jumper, precision power, 1/10W, 0603, AEC-Q200 | Vishay | CRCW06030000Z0EA |
| 1 | R9 | Resistor, SMD, 33.2Ω, 1%, 1/8W, 0603, AEC-Q200 | KOA Speer Electronics, Inc. | RK73H1JTTDD33R2F |
| 1 | S1 | Tactile switch, SPST-NO, 0.05A, 12V | C&K | RS-282G05A3-SM RT |
| 1 | U1 | IC, ultra-low noise, high-accuracy 2.5V voltage reference | Analog Devices, Inc. | ADR4525BRZ |
| 1 | U2 | IC, 32Kbit, serial EEPROM | Microchip Technology | 24AA32A-I/SN |
| 1 | U3 | IC, 6-channel, low-power, 3.75kV RMS SPI digital isolator | Analog Devices, Inc. | MAX14483AAP+ |
| 1 | U4 | IC-TTL, obsolete, 2 inputs, AND gate with open drain output | Onsemi | MC74VHC1G09DTT1G |
| 1 | U5 | IC, quad-channel, software configurable analog output, prelim | Analog Devices, Inc. | AD5460 |
| 1 | U6 | IC, 4.2V to 60V no-opto isolated flyback converter with integrated FET | Analog Devices, Inc. | MAX17691BATC+ |
| 1 | X1 | Custom transformer, 75μH, 20%, 10kHz, prelim | Wurth Elektronik | 750320519 |

## ORDERING INFORMATION

## NOTES

<!-- image -->

ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Analog Way, Wilmington, MA 01887-2356, U.S.A. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates  and  in-house  consultants.  The  Evaluation  Board  is  NOT  sold  to  Customer;  all  rights  not  expressly  granted  herein,  including  ownership  of  the  Evaluation  Board,  are  reserved  by  ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed. All Analog Devices products contained herein are subject to release and availability.

<!-- image -->