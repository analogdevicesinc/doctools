<!-- lastmod 2025-03-10 -->
<!-- image -->

## TMC9660-3PH-EVKIT

TMC9660 with Highly Integrated Monolithic Motor Controller and Gate Driver IC for Three-Phase BLDC Motors, and DC Motors

## General Description

The  TMC9660-3PH-EVKIT  is  part  of  the  TRINAMIC evaluation  board  system.  It  is  a  70V/10A  permanent magnet synchronous motors (PMSM)/brushless DC (BLDC) evaluation kit (EV kit) that allows evaluation of the TMC9660, which is a highly integrated monolithic motor controller and gate driver IC for three-phase BLDC motors, two-phase bipolar stepper motors, and DC motors.

The TMC9660-3PH-EVAL, included in this kit, focuses on the usage of three-phase BLDC motors with the possibility to  use  ABN  encoders  or  digital  hall  sensors  as  position feedback mechanism. Additionally, the board allows simultaneous control of a brake chopper and an electromechanical  brake  through  the  otherwise  unused fourth half-bridge.

The  boards  included  in  this  kit,  in  combination  with  the TMCL-IDE, allow for an uncomplicated first evaluation of the  TMC9660,  while  also  providing  full  control  of  all  its features.

## Features

- Three-Phase PMSM/BLDC Motors and DC Motors up to 10A RMS Coil Current (20A Peak)
- 8V to 70V DC Single-Supply Voltage Range
- Field-Oriented Controller (FOC) in Hardware
- Position, Velocity, and Torque Controller in Hardware
- Brake Chopper and Electromechanical Brake Outputs
- SPI and UART Interfaces for Communication with a Main Controller

Analog Devices is in the process of updating documentation to provide culturally appropriate terminology and language. This is a process with a wide scope and will be phased in as quickly as possible. Thank you for your patience.

## TMC9660-3PH-EVKIT Contents

| ITEM | DESCRIPTION |
| - | - |
| TMC9660-3PH-EVAL | TMC9660 Evaluation Board |
| Landungsbruecke | PC Interface Board |
| Eselsbruecke | Bridge Connection Board |

## Documents Needed

- TMC9660 Data sheet
- TMC9660-3PH-EVAL design files
- AN-2601 for Bootloader configuration with UblCli

## Software Needed

- TMCL-IDE Evaluation Software
- UBLTools Software (optional)

Ordering Information appears at end of data sheet.

Figure 1. Assembled TMC9660-3PH-EVKIT

<!-- image -->

## Getting Started

## Required Items

- TMC9660-3PH-EVAL (included)
- Landungsbruecke board (included)
- Eselsbruecke board (included)
- A compatible motor, for example, a Qmot BLDC motor
- Power supply
- Cables to interface the motor, encoders, and the power supply
- Latest TMCL-IDE
- Latest firmware for TMC-EvalSystem

## IO Supply Selection

The TMC9660-3PH-EVAL comes with the possibility to select the input/output (IO) supply voltage to one of 3.3V or 5V, which is accomplished by mounting a 0 Ω resistor on either one of R304 and R303. By default, the TMC9660-3PH-EVAL comes with R304 to supply 3.3V.

The selection of an adequate IO supply voltage is especially important when using external peripherals with the UART, SPI, or the GPIO headers. On the contrary, the hall sensor or ABN encoder headers are not affected by the IO supply selection, as they are always referenced to 5V, and their digital signals translated into the selected IO supply level.

Note  that  using  an  IO  supply  voltage  of  3.3V  is  mandatory  when  the  Landungsbruecke  board  is  used  as  the  main controller. However, if an IO supply voltage of 5V is needed, simply unmount R304 and mount it back at R303. For reference, see the schematics detail in Figure 7 .

## Connecting the Peripherals

1. Interface the TMC9660-3PH-EVAL with the Landungsbruecke through the Eselsbruecke bridge board, as shown in Figure 1 . While connecting the boards together, both the Landungsbruecke and the TMC9660-3PH-EVAL must be unpowered. Make sure that every pin in the connector is connected to its corresponding header. The working area is nonconductive to prevent shorting of pins on the backside of the boards.
2. Plug the selected motor to the Connector J203, labeled as MOTOR on the board's silkscreen (see Figure 5). Observe the correct order of the U, V, and W motor phases.
3. Plug the selected position feedback mechanism to the pin header J501, J502, or J503, labeled as HALL SENSOR , ENCODER 1 ,  and ENCODER 2*, respectively, on the board's silkscreen (see Figure 5 ).  At least one position feedback mechanism is required, however, the three of them can be plugged and used simultaneously. However, note that of the ABN Encoders only ABN Encoder 1 can be used for motor commutation, while either of ABN Encoder 1 or Encoder 2 can be used for velocity or position feedback.
4. Connect the Landungsbruecke board to the computer through a USB cable.
5. Plug the power supply cable to the Connector J202, labeled as SUPPLY on the board's silkscreen (see Figure 5 ). Make sure the power supply is off before connecting it to the board and that the polarity is correct.
6. Voltages above 50V are stated as dangerous in some countries. Keep the work area clean and do not touch the board while powered on. Keep in mind that the power stage section of the board can get hot during operation.
7. The board is now ready for the next steps, continue with the following section, but do not turn on the power supply yet.

*Only available in Parameter Mode. Refer to the TMC9660 data sheet for available features.

## Precautions

- Do  not  exceed  the  board's  maximum  rated  supply voltage.
- Do not connect or disconnect the motor while the board is powered.
- Make sure that the used board, cables, and motor are in a good state before using them.
- Mind the used power supply voltage. Voltages greater than 50V are stated as dangerous in some countries.
- Do  not  touch  the  power  stage  section  of  the  board during operation as it might get hot.

## TMCL-IDE Quick Start

Make sure the latest version of the TMCL-IDE is installed on the computer. The latest version can be downloaded from TMCL-IDE . Open the IDE, the board should be automatically detected, and it should appear in the Device tree , as shown in Figure 2 . If the board is not automatically detected, manually select it by following the steps shown in Figure 3 .

Figure 2. TMCL-IDE Device Tree

<!-- image -->

Figure 3. TMCL-IDE, Manual Selection of a Board

<!-- image -->

Turn on the power supply now.

The TMC9660 includes a bootloader that handles system bootstrapping and helps set low-level configuration of the chip. Such configuration is referred to in this manual as bootloader configuration, and may include GPIO matrix settings, clockrelated settings, enabled communication interfaces, etc. The bootloader configuration should be set according to the used hardware and the intended application; for this reason, every TMC9660 must have its bootloader configuration correctly set before launching the full application included in its ROM. A detailed explanation of the bootloader and its configuration is given in the corresponding section of the TMC9660 data sheet.

Unless stored in the so-called one-time programmable (OTP) memory, the bootloader configuration in the TMC9660 is set to its default values on every power cycle or power-on reset. The TMCL-IDE includes a dedicated tool to facilitate the task of setting the bootloader configuration after power-on. Simply, click on the UblCli bootloader configuration tool located in the IDE's Device tree and follow the steps presented there.

After configuring the bootloader settings, the TMC9660 should be ready for operation. Click the Wizard Pool button, as shown in Figure 4 , which is located on the right side of the Button bar at the top of the window. Alternatively, if the Button bar is not visible, click the Tools menu on the menu bar, and select Wizard Pool .

Figure 4. TMCL-IDE Wizard Pool Selection

<!-- image -->

Once the wizard launches, simply follow the steps presented in it. The wizard provides an uncomplicated guide to set up the TMC9660 with the connected motor and additional peripherals, as well as the needed tuning of the PI controllers.

For further instructions and clarifications on how to use the IDE, see the TMCL-IDE User Manual , which can be accessed by clicking the Help menu on the menu bar.

## Hardware Description

Download the TMC9660-3PH-EVAL design files linked above and use them as a reference alongside this section of the user guide. These files include a BOM, component placement drawings, schematics, and fabrication files.

## Component Placement Drawing

Figure 5. TMC9660-3PH-EVAL Component Placement and Silkscreen

<!-- image -->

## Onboard Connectors and Pin Headers

The TMC9660-3PH-EVAL has one power, one motor, and two brake connectors and six pin headers. These can be found in the component placement drawing in Figure 5 and are described in detail in the following table.

Table 1. TMC9660-3PH-EVAL Available Connectors

| REFERENCE DESIGNATOR | CONNECTOR TYPE | DESCRIPTION |
| - | - | - |
| J202 | Terminal block 2 pos. (Molex 395221002) | Connector for the main power supply input. This connector is rated for up to 10A, and if more current is needed, fitting wires should be soldered to the two plated through-holes located in front of the connector. |
| J203 | Terminal block 3 pos. (Molex 395221003) | Connector for the U, V, and Wphases of the motor. This connector is rated for up to 10A, and if more current is needed, fitting wires should be soldered to the three plated through-holes located in front of the connector. |
| J206 | Terminal block 2 pos. (Molex 395221002) | Connector for the brake chopper output. Even though the connector itself is rated for up to 10A, the current rating of 1A of the fly-back diode D401 attached to this connector must be considered when choosing a load resistor. |
| J207 | Terminal block 2 pos. (Molex 395221002) | Connector for the electromechanical brake output. This connector is rated for up to 10A. |
| J201 | 2.54mm female pin header 22x2 (W+P 46-3492-44-3-00-10-PPTR) | Main IO connector to interface with the Landungsbruecke through the Eselsbruecke bridge board. A detailed view of this connector is given in Figure 6 . |
| J501 | 2.54mm pin header 5x1 | Connector for the digital hall sensor. This connector is always referenced to 5V and includes 4.7k Ω pull-up resistors on all its inputs. The input signals get translated into the appropriate IO level internally. |
| J502 | 2.54mm pin header 5x1 | Connector for the ABN encoder. This connector is always referenced to 5V and includes 4.7kΩ pull -up resistors on all its inputs. The input signals get translated into the appropriate IO level internally. |
| J503 | 2.54mm pin header 4x1 | Connector for the second ABN encoder. Note that only A and B inputs are available. This connector is always referenced to 5V and includes 4.7kΩ pull - up resistors on all its inputs. The input signals get translated into the appropriate IO level internally. |
| J204 | 2.54mm pin header 3x1 | Connector for the UART communication with the board. This connector is referenced to the selected IO supply level. |
| J205 | 2.54mm pin header 6x1 | Connector for the SPI communication with the board. This connector is referenced to the selected IO supply level. |
| J208 | 2.54mm pin header 5x1 | Connector for the basic control signals around the TMC9660. This connector is referenced to the selected IO supply level. |

## Additional Connectors

In addition to the connectors shown in Table 1 , some unpopulated THM test points are available in the TMC9660-3PHEVAL. See the component placement drawing in Figure 5 .The additional connectors are described in the following table.

Table 2. TMC9660-3PH-EVAL Additional Connectors and Test Points

| REFERENCE DESIGNATOR | CONNECTOR TYPE | DESCRIPTION |
| - | - | - |
| PTH205 and PTH206 | Unpopulated THM test point. These are placed 2.54mm apart from each other, so a standard pin header could also be mounted. | Test points for the main supply voltage and ground. They are labeled as +VM on the board's silkscreen. |
| PTH207 and PTH208 | Unpopulated THM test point. These are placed 2.54mm apart from each other, so a standard pin header could also be mounted. | Test points for the 5V line and ground. They are labeled as +5V on the board's silkscreen. |
| PTH209 and PTH210 | Unpopulated THM test point. These are placed 2.54mm apart from each other, so a standard pin header could also be mounted. | Test points for the selected IO supply voltage and ground. They are labeled as +VCC_IO on the board's silkscreen. |
| TP501, TP502 TP503, TP401, TP504, TP505, TP506, TP507, TP508, TP215, TP216 | Unpopulated THM test point | Test point for GPIO2 through GPIO5, GPIO8 and GPIO13 through GPIO18. These are all referenced to the selected IO supply level. Each one of them is labeled accordingly on the board's silkscreen. |

Pay close attention when using any of the 5V or 3.3V lines to supply external loads. These two voltage lines are directly pulled from the TMC9660 integrated configurable LDOs. For this reason, the load current of each of the LDOs must not exceed 150mA, including the components already present in the TMC9660-3PH-EVAL.

Note  that  most  of  the  GPIO  pins  available  in  the  TMC9660  are  used  in  the  TMC9660-3PH-EVAL  with  one  of  their alternative functionalities, for example, encoder inputs, UART, SPI. If any of the alternative functionalities is not needed in the application, the GPIOs can be freely used. To make use of them, it is necessary to remove the 0 Ω resistor that is right in front of the selected GPIO's test point. See the board's schematics and placement drawing for more details.

## User Input and Feedback

The TMC9660-3PH-EVAL includes a push button (SW201) labeled as RESET on the board's silkscreen, as seen in the component placement drawing in Figure 5 . This button is tied to the RESETN pin of the TMC9660 and includes a 12kΩ pull-up resistor referenced to the 5.8V line, that is, the output of the TMC9660 internal buck regulator.

A red LED (D201) is also included for user feedback, and this is labeled as FAULT on the board's silkscreen. The LED is connected to the 5.8V line in such a way that it lights up when the FAULTN pin is active. Note that the behavior of the FAULTN pin is dependent on the bootloader configuration of the TMC9660, and it does not necessarily imply a fault condition in all cases. This behavior is described in detail in the Bootloader section of the TMC9660 data sheet.

## Landungsbruecke Connector

The Landungsbruecke connector section of the TMC9660-3PH-EVAL schematics is shown in Figure 6 .  Level  shifted control signals are interfaced through the  Landungsbruecke, for example, the TMC9660 WAKE, DRV\_ENABLE, and RESETN input pins, as well as the FAULTN output pin. The UART and SPI communication signals are also interfaced through this connector.

Figure 6. TMC9660-3PH-EVAL Schematics Detail of the Landungsbruecke Connector

<!-- image -->

An  extra  supply  line  (+5V\_USB)  coming  from  the  Landungsbruecke,  provides  a  temporary  power  source  for  the TMC9660 's V CC\_IO pin, that is, its IO supply input. This external supply is required on a TMC9660-3PH-EVAL before the IC's integrated LDOs (from which VCCIO is normally pulled) are configured. This can be better understood by looking at the board's schematics details in Figure 7 , where pins VEXT1 and VEXT2 of IC301 correspond to the output of the TMC9660 's integrated configurable LDOs.

Figure 7. TMC9660-3PH-EVAL Schematics Detail of the IO Supply Circuit

<!-- image -->

## Reset, Wake, and Fault Pins

The TMC9660-3PH-EVAL routes basic level-shifted control signals of the TMC9660 to a separate control header shown in Figure 8 . These signals are available on the Landungsbruecke connector too, as shown in Figure 6.

Figure 8. TMC9660-3PH-EVAL CTRL Header

<!-- image -->

By  default,  the  TMC9660  is  held  in  reset  (nRST  pulled  low)  and  its  state  is  intended  to  be  controlled  by  the Landungsbruecke evaluation system referenced to VCC\_IO.

The momentary push button SW201 can always bring the TMC9660 into reset.

Figure 9. Reset Circuit TMC9660-3PH-EVAL Schematic Detail

<!-- image -->

The wake pin of the TMC9660 is normally pulled high in the TMC9660-3PH-EVAL, and it can be pulled low through a control signal. This can be seen in the schematics section shown in Figure 10 .

Figure 10. Wake Circuit TMC9660-3PH-EVAL Schematic Detail

<!-- image -->

The fault output of the TMC9660 is referenced with the external LED to the internal 5.8V buck regulator. This output gets level shifted and referenced to VCC\_IO as shown in Figure 11 .

Figure 11. Fault Circuit TMC9660-3PH-EVAL Schematic Detail

<!-- image -->

## Standalone Operation

Standalone operation refers to the option of using the TMC9660-3PH-EVAL outside of the TRINAMIC evaluation board system, that is, without the Landungsbruecke board as a controller. To achieve this, two separate categories should be considered: the hardware connections and the bootloader configuration.

## Hardware Requirements

As mentioned, the 5V and 3.3V supply voltage lines in the TMC9660-3PH-EVAL are directly pulled from the integrated LDOs of the TMC9660. Such LDOs are not enabled by default in an unconfigured IC; for this reason, an external IO supply source is needed for bootstrapping of the standalone setup.

Make sure to populate PTH209 and PTH210 with, for example, a standard 2.54mm 2 x 1 pin header. These connectors are tied to the TMC9660 's IO supply line, as described in Table 2 . Connect a power supply to the chosen connectors, paying attention to the correct polarity. For a standard configuration, it is recommended to use a 3.3V supply voltage and, ideally, passing through diode with a low forward voltage. This is to prevent having a reverse current flow into the internal LDOs once they are configured and enabled. See diode D301 in Figure 7 and in the board schematics as a reference.

Next, an appropriate communication channel to a main controller is required; this can be either UART or SPI. For a standard configuration, it is recommended to use UART as communication channel with a main controller. This allows the SPI Flash memory included in the TMC9660-3PH-EVAL to be used by the TMC9660. Regardless of the chosen option, make sure the chosen interface device uses the same reference voltage as the chosen IO supply on the board.

For UART operation, plug the selected interface to the Connector J204, whose pins are readily labeled as RX , TX, and GND in the board's silkscreen. The selected UART interface could be for example, an FTDI USB to UART cable .

Plug the selected motor to the Connector J203, the chosen position feedback mechanism to the corresponding pin header, and the power supply cable to the Connector J202 as described in the Connecting the Peripherals section.

The CTRL header J208 carries the control signals RST (RESET\_CTRL), nWK (nWAKE\_CTRL), EN (DRV\_ENABLE), and the output signal nFLT (nFAULT\_STATUS). All pins except the RST have a pull-up resistor in the TMC9660-3PHEVAL so, unless special control over these inputs is required, no special consideration is needed for standalone operation.

To pull TMC9660 out of reset, connect a standard 2.54mm 2 x 1 pin header between RST and GND on header J208.

The board is ready for the next steps. Power-on the external IO power supply and the main power supply, and continue with the following section.

## Bootloader Configuration

As mentioned in the user guide, every TMC9660 must have its bootloader configuration correctly set before launching the full application included in its ROM. Therefore, the next step, once the hardware requirements are fulfilled, is to set the right bootloader configuration. For the standalone operation case, this task is accomplished through the so-called UblCli-executable out of the UBLTools, which can be downloaded from the TMC9660 Product Page . A detailed description about the functionality can be found in the Application Note AN-2601 .

In brief, the UblCli is a command line tool meant for interaction and configuration of the  TMC9660 's  bootloader. The command line tool can be used on a Windows PC through a terminal application such as Git for Windows or the Windows Terminal . This tool is described in detail in its own manual, which can be downloaded from the links provided above .

Before using the UblCli, note the port number of the chosen interface device. This can be found under the Ports section of the Device Manager on a Windows PC, as shown in Figure 12 , in which case the port number is COM12.

Figure 12. Interface Device Port Number

It is a good idea to first run the command './ublcli.exe --port COM12 inspect chip' to confirm that the connection to the TMC9660 is established. The output should look similar as shown in Figure 13 for a successful connection.

Figure 13. Output of UblCli Inspect Chip Command

<!-- image -->

Then,  run  the  command  './ublcli.exe --port  COM12  write  config  ioconfig\_tmc9660-3ph-eval .toml'.  In  this  case,  the configuration is selected through the toml file called ' ioconfig\_tmc9660-3ph-eval ', which is in the same directory as the executable. The output should look similar as shown in Figure 14 for a successful programming of the configuration.

Figure 14. Output of UblCli Write Config Command for the 3PH Variant

<!-- image -->

Finally, the full application can be launched through the command './ublcli.exe --port COM12 start ROM'. If this step is successful,  the  TMC9660  should  not  respond  to  any  further  UblCli  commands,  as  the  IC  is  not  in  bootloader  mode anymore, but rather inside of the full application. The standalone setup may now be configured and used through the TMCL-IDE or through the PyTinamic Python package.

As mentioned in this user guide, the UblCli tool uses a toml file to write the bootloader configuration of a TMC9660. Table 3 contains a representation of such configuration file with all the needed settings for a TMC9660-3PH-EVAL. In the table, the rows highlighted in gray represent the toml file tables, whereas the values beneath them represent the key/value pairs for each table.

## Table 3. TMC9660-3PH-EVAL Bootloader Configuration toml File Contents

| CONFIGURATION KEY | CONFIGURATION VALUE |
| - | - |
| app_settings |  |
| app_type | 'param' |
| uart |  |
| enabled | true |
| pin_ic_tx | 6 |
| pin_ic_rx | 7 |
| baud_rate | 'auto16' |
| chip_address | 1 |
| host_address | 255 |
| hall |  |
| enabled | true |
| pin_u | 2 |
| pin_v | 3 |
| pin_w | 4 |
| spi_slave |  |
| enabled | false |
| abn1 |  |
| enabled | true |
| pin_a | 8 |
| pin_b | 13 |
| pin_n | 14 |
| abn2 |  |

| enabled | true |
| - | - |
| pin_a | 15 |
| pin_b | 16 |
| spi_flash |  |
| enabled | true |
| spi_block | 'SPI0' |
| pin_cs | 12 |
| frequency | 10000000 |
| pin_spi0_sck | 11 |
| ext_mem |  |
| tmcl_script | 'spi_flash' |
| parameter_storage | 'spi_flash' |
| ldo |  |
| vext1_voltage | 5.0 |
| vext1_slope_speed | 3.0 |
| vext2_voltage | 3.3 |
| vext2_slope_speed | 3.0 |
| fault_on_short | false |
| pll |  |
| enabled | true |
| source | 'ExtOsc' |
| sys_frequency | 40000000 |
| ext_frequency | 16000000 |
| xtal_boost | false |
| watchdog |  |
| enabled | true |
| timeout | 2000 |
| breakchopper |  |
| enabled | true |
| pin_brakechopper | 'Y2' |
| mechanical_brake |  |
| enabled | true |
| pin_mech_brake | 'Y2' |
| gpio5 |  |
| type | 'analog' |
| gpio17 |  |
| type | 'input' |
| pull_resistor | 'pulldown' |
| gpio18 |  |
| type | 'input' |
| pull_resistor | 'pulldown' |

## Errata

This section describes known issues, their restrictions, and their workarounds.

## Erratum 1: SPI subordinate MISO operation

The TMC9660 SPI subordinate does not return the MISO line to high-Z after the SPI chip select signal to the TMC9660 is  de-asserted.  This  is  not  an  issue  if  the  SPI  connection  is  used  exclusively  for  the  TMC9660  with  no  other  SPI subordinate present.

This EV kit implements the workaround proposed within the TMC9660 data sheet. For more details, refer to the TMC9660 data sheet as well.

Figure 15. SPI subordinate MISO Workaround with ADG719

<!-- image -->

## Erratum 2: Onboard Temperature sensor

The Parameter Mode of the TMC9660 supports a dedicated fault behavior based on the level of an external temperature sensor. Two thresholds for the ADC value change in positive direction are implemented in this mode. This EV kit uses the NTC resistor on the wrong branch of the voltage divider (see Figure 16 ). The voltage at ADC\_T is reducing while the temperature at R408 is rising, which renders the thresholds useless. R405 and R408 would need to be swapped, and the layout needs adaption accordingly. Another workaround would be to not use the external temperature thresholds and to check the raw ADC value manually.

The Register mode has no settable thresholds and is, therefore, not affected. The value needs to be processed externally anyhow.

Figure 16. Original Temperature Sensor Schematic

<!-- image -->

## Ordering Information

| PART | TYPE |
| - | - |
| TMC9660-3PH-EVKIT | Evaluation Kit |

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 10/24 | Initial release | - |
| 1 | 03/25 | Added URLs for AN-2601 in the Documents Needed section; Added UBTools Software in the Software Needed section; Updated all figures to newer Hardware (HW) v1.1 and TMCL-IDE; Updated Table available connectors to match HWv1.1; Added details for Landungsbruecke Connector; Added Reset, Wake, and Fault Pins section for HWv1.1; Updated Standalone Operation section to matchHW v1.1; Added details to Bootloader Configuration section; Added Errata | 1-15 |

## Notes

ALL INFORMATION  CONTAINED  HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT  REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY  RESULT  FROM  ITS  USE.  SPECIFICATIONS  ARE  SUBJECT  TO  CHANGE  WITHOUT  NOTICE.  NO  LICENSE,  EITHER  EXPRESSED  OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS, IN WHICH ADI PRODUCTS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.