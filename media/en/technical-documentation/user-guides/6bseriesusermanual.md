<!-- lastmod 2025-09-05 -->
<!-- image -->

| ANALOG DEVICES 6B SERIES USER'S MANUAL |
| - |

6BSeriesUser'sManual 98-9185307 AC1383

Copyright @1989, 1990, 1992, 1995, 1996, 1997 Analog Devices, Inc. ALLRIGHTSRESERVED.

Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use nor for any infringements of patents or other rights of third parties which may result from its use. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices.

All brand or product names mentioned are trademarks or registered trademarks of their respective holders.

## Contents

| Preface | Page .xi |
| - | - |
| 1 Description |  |
| 6BSeriesModules.. | .1-1 |
| AnalogInputModules. | .1-2 |
| Modules Available. | .1-3 |
| Programming Modules ... | .1-3 |
| 6B21 Analog Output Module | 1-4 |
| 6B50Digitall/OBoard. | 1-4 |
| BoardsAvailable | 1-6 |
| ConfigurationJumper... | 1-7 |
| Power Supply | .1-8 |
| Networking ..... | .1-8 |
| Programming Boards | .1-8 |
| 6BSeriesBackplanes.... | .1-9 |
| Features | .1-15 |
| Networking .... | .1-17 |
| MountingBackplanes | 1-17 |
| 2 Setup and Installation |  |
| Hardware and Software Requirements | .2-2 |
| Unpacking .... | .2-2 |
| InstallingModules... | .2-3 |
| Configuring Modules and Boards | .2-4 |
| FactoryConfiguration... | 2-4 |
| Configuring Baud Rate or Checksum | 2-6 |
| Mounting a Backplane orBoard | 2-7 |
| Rack Mount (AC1380).... | .2-8 |
| Rail Mount .... | .2-9 |
| Flush Mount.. | 2-10 |

| Connecting Multiple Backplanes and Boards | 2-11 |
| - | - |
| Limits .... | .2-12 |
| Types of Configurations... | 2-13 |
| Daisy-Chain Configuration. | .2-13 |
| MultidropConfiguration | 2-15 |
| Maintenance Configuration... | 2-16 |
| Recommended Wiring.... | .2-17 |
| Providing Power to Backplanes and Boards .. | 2-18 |
| Current Requirements... | 2-18 |
| Selecting a Power Supply | 2-18 |
| Connecting the Power Supply | 2-19 |
| Replacing the Fuse... | 2-20 |
| Mounting... | .2-21 |
| Attaching the Host Computer... | .2-21 |
| Communicating with the Host. | .2-25 |
| Communication Status .. | 2-25 |
| Using RS-485 Communication. | 2-26 |
| Using a Modem .... | 2-26 |
| Application Wiring ... | 2-29 |
| AnalogI/OApplications | 2-29 |
| Millivolt, Voltage, and Thermocouple Inputs .... | .2-29 |
| Process Current Inputs ... | .2-30 |
| RTD inputs ..... | .2-31 |
| Current Outputs .... | .2-32 |
| Digital I/O Applications.... | .2-32 |
| STB-50A ScrewTerminationBoard | .2-33 |
| DB-16 Digital I/O Backplane .... | .2-36 |
| DB-24 Digital VO Backplane .... | .2-39 |
| Attaching Digital /O Applications | .2-43 |
| 3 Using the 6B Series Command Set |  |
| Analog Input Commands | 3-1 |
| Configuring an Analog Input Module | 3-1 |
| Address .. | .3-2 |
| Input Range | 3-2 |
| Baud Rate... | 3-3 |
| Data Format... | 3-3 |
| Integration Time | 3-8 |
| Checksum. | 3-8 |

## Contents

| Reading Data from an Analog Input Module | .3-9 |
| - | - |
| Calibrating an AnalogInput Module | 3-10 |
| ReturningStatus..... | 3-10 |
| Analog Output Commands.. | 3-10 |
| Configuring·an Analog Output Module | 3-10 |
| Address ..... | .3-11 |
| Output Range | 3-11 |
| Baud Rate.... | 3-11 |
| Data Format. | .3-12 |
| Slew Rate .. | .3-13 |
| Checksum... | .3-14 |
| Specifying an Analog Output Value | .3-14 |
| Calibrating an Analog Output Module | .3-15 |
| Returning Status... | .3-16 |
| Digital I/O Commands | .3-16 |
| Configuring a Digital I/O Board. | 3-16 |
| Address ... | .3-16 |
| Baud Rate .. | .3-16 |
| Checksum.... | 3-16 |
| Reading Data from a Digital lI/O Board | .3-17 |
| Writing Data to a Digital I/O Board .. | .3-17 |
| Returning Status... | .3-18 |
| 4 Command Reference Guide |  |
| Analog Data In .. | 4-3 |
| Analog Data Out.. | .4-5 |
| CJC Status ... | .4-7 |
| Configuration - Analog Input | .4-9 |
| Configuration - Analog Output.. | .4-15 |
| Configuration- Digital I/O. | .4-19 |
| ConfigurationStatus | 4-22 |
| CurrentReadback | 4-27 |
| Digital Data In... | .4-29 |
| Digital Data Out. | .4-32 |
| 4 mA Calibration .. | .4-34 |
| LastValueReadback | .4-36 |
| OffsetCalibration | 4-38 |

| Read Synchronized Data - Analog Input. | .4-40 |
| - | - |
| Read Synchronized Data- Digital I/O | .4-43 |
| Reset Status .. | .4-46 |
| Span Calibration.... | .4-48 |
| Start-up Output Current Configuration | .4-50 |
| Synchronized Sampling ... | .4-52 |
| Trim Calibration .... | .4-54 |
| 20 mACalibration. | .4-56 |
| 5TechnicalReference |  |
| 6BSeriesModules | 5-1 |
| Analog Input Modules.. | .5-3 |
| Analog Output Modules | .5-7 |
| 6B50 Digital I/O Board... | .5-8 |
| Communication and Networking | ..5-9 |
| Synchronized Sampling .... | .5-14 |
| Specifications.... | .5-15 |
| Appendix A Utility/Demo Software | A-1 |
| InstallationInstructions. | A-1 |
| Appendix B Input/Output Ranges and Data Formats.... B--1 |  |
| Appendix C Calibration Procedure |  |
| Analog Input Module Calibration. | C-1 |
| Analog Output Module Calibration | C-6 |
| Appendix D Troubleshooting |  |
| General Troubleshooting..... | D-1 |
| Troubleshooting Communications. | D-4 |
| Appendix E Summary of Commands | E-1 |
| Appendix F Sample Programs |  |
| Reading Input Data | F-1 |
| Using a Modem. | F-3 |

| Appendix G Source for Common Parts | Appendix G Source for Common Parts | Appendix G Source for Common Parts |
| - | - | - |
| and Accessories. | and Accessories. | G-1 |
| Appendix H Technical Diagrams | Appendix H Technical Diagrams | H-1 |
| Appendix1 Channel Scanning Rates CHECKSUMDisabled | Appendix1 Channel Scanning Rates CHECKSUMDisabled | .1-2 |
| CHECKSUMEnabled | CHECKSUMEnabled | .1-3 |
| Appendix J RS-232C/RS-485 Primer RS-232C Interface .... | Appendix J RS-232C/RS-485 Primer RS-232C Interface .... | J-1 |
| 6BImplementationof RS-232C |  | J-1 J-1 |
| RS-485 Interface | RS-485 Interface |  |
| 6B Implementation of RS-485 | 6B Implementation of RS-485 | J-2 |
| 6BRepeater... | 6BRepeater... | J-2 |
| AppendixK Using 6BSeriesModulesto meet | AppendixK Using 6BSeriesModulesto meet | K-1 |
| European Union Requirements | European Union Requirements |  |
| Index | Index | X-1 |
| List of Figures | List of Figures |  |
| 1-1.6B Series Module 1-2. 6B50-1 Board . | 1-1.6B Series Module 1-2. 6B50-1 Board . | .1-6 |
| 1-3.6 | 6B50-2Board.. 1-4. 6BP01-1 Backplane... | .1-7 .1-9 |
|  | 1-6. 6BP04-1 Backplane. | 1-10 |
| 1-5.6 | 6BP01-2Backplane.. |  |
|  |  | 1-11 |
|  | 1-7.6BP04-2Backplane. | 1-12 |
|  | 1-8. 6BP16-1 Backplane... | .1-13 |
|  | 1-9. 6BP16-2 Backplane.... | .1-14 |
|  | 2-1. Installing a Backplane or Board into a Rack Mount. 2-8 |  |
|  | 2-2.Rail Mounting a Single Backplane... | .2-9 |
|  | 2-3.Rail Mounting Multiple Backplanes.. | .2-10 |

| 2-4. Sample Configuration ... | .2-12 |
| - | - |
| 2-5. Daisy-Chain Configuration... | .2-14 |
| 2-6. Multidrop Configuration .. | 2-15 |
| 2-7. Maintenance Configuration.... | 2-16 |
| 2-8.RS-485 Connection... | 2-17 |
| 2-9.  Connecting the Power Supply | 2-20 |
| 2-10a.AC1382Cable | 2-21 |
| 2-10b.AC1385Cable | 2-22 |
| 2-11a. AC1382 Cable Connection | .2-23 |
| 2-11b. AC1385 Cable Connection. | 2-24 |
| 2-12. Modem Cable Connections .. | .2-27 |
| 2-13. Millivolt, Voltage, and Thermocouple Inputs.... | .2-29 |
| 2-14. Process Current Inputs.... | .2-30 |
| 2-15. RTD Inputs ... | .2-31 |
| 2-16.( Current Outputs | .2-32 |
| 2-17. 50-Pin Connector (J2) . | .2-32 |
| 2-18. STB-50A Screw Termination Board .. | .2-33 |
| 2-19. Attaching the STB-50A Screw Termination Board ..2-34 |  |
| 2-20.Typical Low-Level Digital I/OWiring ..... | .2-35 |
| 2-21. DB-16 Digital I/O Backplane.... | .2-36 |
| 2-22. Attaching the DB-16 Digital I/O Backplane .... | .2-37 |
| 2-23. Typical High-Level Digital I/O Wiring Using the DB-16 Backplane ... | .2-38 |
| 2-24. DB-24 Digital I/O Backplane. | .2-39 |
| 2-25.Attaching the DB-24 Digital VO Backplane .. | .2-40 |
| 2-26. DB-24 Backplane Common Connections .. | .2-41 |
| 2-27. Typical High-Level Digital /O Wiring Using the DB-24Backplane... | 2-42 |
| 4-1. Data Format/Checksum/lntegration TimeParameter . | 4-12 |
| 4-2.Data Format/Slew Rate/Checksum Parameter .... 4-17 |  |
| 4-3.( ChecksumParameter... | 4-20 |
| 5-1. Socket Layout and Pin Designations... | .5-2 |
| 5-2. 6B11 and 6B12 Module Block Diagram .. | .5-4 |
| 5-3.6 6B13 Module Block Diagram ... | 5-5 |
| 5-4. RTD Input Structure..... | .5-6 |
| 5-5. 6B21 Module Block Diagram .... | .5-8 |
| 5-6.6B50BlockDiagram.... | .5-9 |

## Contents

| 5-7. Serial Communication Circuitry .. | .5-10 |
| - | - |
| 5-8. Timing Diagram for Host Communication | .5-13 |
| 5-9. Timing Diagram for Synchronized Sampling ... | .5-15 |
| C-1. Applying Calibration Voltage .... | C-2 |
| C-2. Applying Calibration Resistance ... | C-4 |
| C-3. Attaching Meter to Analog Output Module. | C-7 |
| H-1. Mechanical Dimensions of the 6B Series Module ...H-1 |  |
| H-2. Mechanical Dimensions of the 6B Series Module Socket ... | H-2. |
| H-3.Mechanical Dimensions of the Current Conversion Resistor ... | H-3 |
| H-4.Mechanical Dimensions of the CJC Sensor | H-4 |
| H-5.Mechanical DimensionsofModels955and 977 Power Supplies. | .H-5 |
| H-6.Mechanical Dimensions of Model PWR-01 Power Supply .... | H-6 |
| H-7. 6BP01-1 Backpiane Layout | H-7 |
| H-8. 6BP01-2 Backplane Layout . | H-8 |
| H-9. 6BP04-1 and 6BP04-2 Backplane Layout | H-9 |
| H-10. 6B50-1 and 6B50-2 Backplane Layout . | .H-9 |
| H-11. 6BP16-1 and 6BP16-2 Backplane Layout | H-10 |
| H-12. Rack Mount Dimensions ... | .H-11 |
| 2-1.Factory Configuration of 6B Series Modules and Boards.. | .2-5 |
| 2-2.Backplanes and Boards Containing Repeaters.... 2-11 |  |
| 2-3. Modem Switch Settings .... | .2-28 |
| 2-4. Accessing Digital I/O Channels | .2-44 |
| 3-1. Input Ranges .... | .3-2 |
| 4-1. 6B Series Commands... | .4-2 |
| 4-2. Type Codes for Analog Input Modules | 4-10 |
| 4-3. Baud Rate Codes ... | 4-11 |
| 4-4. Type Codes for the 6B21 Module . | 4-15 |
| 4-5.Baud Rate Codes... | 4-16 |
| 4-6.Baud Rate Codes... | 4-19 |
| 4-7. Type Codes for 6B Series Modules and Boards ...4-23 |  |
| 4-8.Baud Rate Codes... | 4-25 |

## Contents

| 5-1. 6B Series Analog Input Module Specifications..... 5-16 |  |
| - | - |
| 5-2. 6B21 Analog Output Module Specifications .... | .5-19 |
| 5-3. 6B50 Digital I/O Board Specifications.. | .5-21 |
| 5-4. Range Accuracy for 6B11 Modules . | .5-22 |
| 5-5. Range Accuracy for 6B12 Modules | .5-23 |
| 5-6. Range Accuracy for 6B13 Modules | .5-24 |
| 5-7. Power Supply Specifications ... | .5-25 |
| 5-8.6BP01Backplane Specifications | .5-26 |
| 5-9.6BP04,6B04HV BackplaneSpecifications | .5-27 |
| 5-10.6BP16 Backplane Specifications... | .5-28 |
| C-1. Calibration Voltage ... | C-2 |
| C-2. Calibration Resistance... | C-5 |
| D-1. Troubleshooting a 6B Series System | D-1 |
| E-1. Summary of Commands (by Syntax).. | E-1 |
| E-2. Summary of Commands (by Module/Board) .... | .E-3 |
| G-1. Common Parts and Accessories for the 6B Series System... | G-1 |
| [-1. Time for One Command/Response, with CHECKSUM Disabled... | .1-2 |
| I-2. Channel Scanning Rates, with CHECKSUMDisabled... | .1-2 |
| I-3. Time for One Command/Response, with CHECKSUMEnabled | .1-3 |
| I-2. Channel Scanning Rates, with CHECKSUMEnabled. | .1-3 |
| K-1. List of Tests... | K-5 |
| K-2. Summary of Tests. | K-6 |

## Preface

The 6B Series UIser's Manual provides all the information required to install, configure, calibrate, read data from, and write data to 6B Series modules and the 6B50 digital 1/O board. It is intended for system designers responsible for building data acquisitionsystems.

The 6B Series UIser's Manual is organized as follows:

- Chapter 1 provides an overview of the features of 6B Series modules, 6B Series backplanes, and 6B50 digital 1/O boards.
- Chapter 2 provides guidelines to follow when setting up and installing a 6B Series system.
- Chapter 3 provides the background information needed to use the6BSeries CommandSet.It isintended for userswho are writing their own application programs to configure, calibrate,readdatafrom,orwritedatato6BSeriesmodules and 6B50 digital 1/O boards.
- Chapter 4 presents the 6B Series commands in alphabetical order, describing the syntax and usage for each.
- Chapter 5 provides technical information about the hardware structure of the 6B Series system. It is intended for those users who are interested in more technical detail than provided in Chapter 1.
- Appendix A provides a brief description of the 6B Series Utility/Demo software package. It is intended for those users who want to configure, calibrate, read data from, or write data to 6B Series modules and 6B50 digital 1/O boards without writing their own application programs.

- Appendix B contains examples of each of the data formats for each input and output range.
- Appendix C contains instructions for calibrating analog I/O modules.
- Appendix D contains the information needed to troubleshoot a 6B Series system.
- Appendix E contains a summary of 6B Series commands arranged by syntax and by the particular module/board supported.
- Appendix F contains sample programs for reference when writing individual application programs.
- Appendix G contains information on where to obtain common parts and accessory items associated with a 6B Series system.
- Appendix H contains diagrams of the layouts and mechanical dimensions of 6B Series modules, boards, backplanes, and accessories.
- Appendix I contains tables illustrating the overall 6B Series Communication rates as a function of the configuration settings.
- Appendix J contains a discussion on RS-232C and RS-485 communication, as they are implemented in a 6B series system.
- Appendix K contains important information for using of the 6B Series Signal Conditioning Subsystem to comply with the European Union EMC Directive.
- Appendix L contains information about Dynamic Data Exchange (DDE) and a software driver that allows any Microsoft Windows application that supports DDE to exchange data with the 6B Series.

## 1

6B Series Modules

## Description

The 6B Series product family consists of modules, boards, and backplanes, which provide a direct interface between your host computer and a variety of analog input, analog output, and digital 1/O applications. This chapter describes the features of the 6B Series analog input and analog output modules, the 6B Series backplanes, and the 6B50 digital 1/O board. If you require more technical information, refer to Chapter 5.

The 6B Series product family includes analog input and analog output modules that provide an interface between your host computer and real-world signals.

All 6B Series modules are identical in size and pin configuration. You install modules into one of a variety of 6B Series backplanes; these backplanes are described later in this chapter. A 6B Series module is shown in Figure 1-1.

## Analog Input Modules

Figure 1-1.6BSeriesModule

<!-- image -->

The6BSeriesmodules aredescribedinmoredetailin the followingsections.

The 6B Series analog input modules are low-cost, digitizing. signal conditioning modules that offer transformer-based isolation, ranging, analog-to-digital (A/D) conversion, and digital communication. Input modules accept input from thermocouples, resistance temperature detectors (RTDs), millivolt and voltage signals, and process current signals. The modules convert these signals and then transmit the data serially through an RS-485 connector. The backplane closest to the host computer converts the RS-485 signals to RS-232C signals to send to the host. Each input module provides input-to-output accuracy of ±0.05% or better for all millivolt and voltage input ranges.

## ModulesAvailable

## Programming Modules

The following input modules are available:

- 6B11 Module - The 6B11 module accepts input from J, K, T, E, R, S, and B thermocouples, millivolt inputs from ±15 mV to ±500 mV, voltage inputs from ±1 V to ±5 V, and process current inputs. It returns data in engineering units, such as oC, V, or mA, as percent of full-scale range (FSR), or in twos complement hexadecimal format.
- 6B12 Module - The 6B12 module accepts millivolt inputs from ±150 mV. to ±500 mV, voltage inputs from ±1 V to ±50 V, and process current inputs. It returns data in engineering units, such as mV, V, or mA, as percent of FSR, or in twos complementhexadecimalformat.
- 6B13 Module - The 6B13 module accepts input from platinum, nickel, and copper RTDs and returns linearized data in engineering units, such as °C or Q, as percent of FSR, or in twos complement hexadecimal format.
- 6B11HV, 6B12HV, 6B13HV Modules - These modules are identical to the 6B11, 6B12 and 6B13 modules, except for a higher Input-to-Output Isolation rating of 2500 V rms (vs. the "non-HV" rating of 1500 V rms). All 6B11, 6B12 and 6B13 information in this manual is applicable to the 6B11HV, 6B12HV and 6B13HV respectively, unless specifically stated otherwise.

Software is used to configure analog input modules for address, input range,baud rate, data format, checksum status, and/or integration time. All programmable parameters are stored in nonvolatile memory on. the module.

All analog input modules can be calibrated to correct for gain errors and the 6B13 module can be calibrated to correct for offseterrors.

## 6B21 Analog Output Module

For applications that require the synchronized sampling of more than one input signal, all 6B11 analog input modules, all 6B12 analog input modules, and all 6B50 digital 1/O boards can be programmed to simultaneously sample their input values. The synchronized data can be read back later.

Refer to Chapters 3 and 4 for more information on programming analog input modules.

The 6B21 analog output module provides digitally controlled, isolated current loop output to a resolution of 12 bits. Select an output range of either 0 to 20 mA or 4 to 20 mA.

Software is used to configure 6B21 modules for address, output range, baud rate, data format, checksum status, slew rate, and start-up output value. All programmable parameters are stored in nonvolatile memory on the module.

Express the output value either in engineering units, as percent of span, or in hexadecimal format. The slew rate is the rate at which the output signal rises or falls as it reaches the desired output value. The start-up output value is used whenever the module is powered up.

6B21 analog output modules can be calculated to 4 mA and 20 mA.

The host can check a 6B21 analog output module by reading back either the last programmed output value or the measured value of the current actually flowing through the current loop.

Refer to Chapters 3 and 4 for more information on programming analog output modules.

## 6B50 Digital I/O Board

The 6B50 digital 1/O board allows data to be read from and written to 24 digital 1/O channels on three 8-bit ports (A, B, and digital I/O panels, such as the STB-50A Screw Termination Board, the DB-16 Digital 1/O Backplane, and the DB-24 Digital 1/O Backplane. Connect the digital 1/O panel through the 50-pin connector (J2) on the 6B50 board. Refer to Application Wiring in Chapter 2 for more information.

Each channel on a 6B50 board is bidirectional. Use each channel as either an input channel or an' output channel. The logic level associated with each channel is provided either.by an external device, such as a switch whose contact closure state is being monitored, or by the on-board output signal, which is used when writing a value to a channel. The output transistor is active-low. A logic 1 indicates that the output signal is ON and the voltage is low. A logic 0 indicates that the output signal is OFF and the voltage is high. When powering up or resetting a 6B50 digital 1/O board, all on-board output signals are turned OFF. When writing a value to a channel, the output signal is automatically turned ON. The host can read either the state of an external device connected to a channel or the last value written to a channel.

The input signals are individually buffered and software debouncing is provided. The 6B50 board samples the inputs every 1 ms; however, the software does not register a change of state unless the input remains in the same state for five consecutive readings (a minimum of 4 ms). The output signals are latched and remain in the same state unless the state is changed by executing a write (Digital Data Out) command.

Figure 1-2. 6B50-1 Board

<!-- image -->

Two types of 6B50 digital 1/O boards are available. The 6B50-1 board, shown in Figure 1-2, has two RS-485 connectors, one for connecting to the previous 6B50 board or 6B Series backplane in a network and one for connecting to the next board or backplane in the network.

The 6B50-2 board, shown in Figure 1-3, has an RS-485 output connector for connecting to the next6B50board or 6B Series backplane in a network and an RS-232C connector for connecting to a host computer. It also has an RS-232C-to-RS-485 converter that allows the board to communicate with the host.

Note: The 6B50-1 INPUT connectors and OUTPUT connectors (shown in Figure 1-2) may be interchanged when wiring a 6B Series system... both INPUT and OUTPUT connectors are tied in parallel on the 6B50-1 board.

## Boards Available

Figure 1-3. 6B50-2 Board

<!-- image -->

The mechanical dimensions of the 6B50-1 and 6B50-2 boards are shown in Appendix H.

Each 6B50 digital 1/O board contains a configuration jumper (W1), which allows you to verify the configuration of a 6B50 board by forcing the board into a known state. The configuration jumper contains three posts (A, B, and C). If the configuration jumper is installed in position AB on power-up, the board is forced into a known address (0oH), baud rate (9600), and checksum status (disabled). You can then address theboardtoverifyitsconfiguration.

You must use the configuration jumper to establish or alter the address, baud rate, and checksum status. All other programmable parameters - such as input range, data format, and integration time - may be changed without the use of the configuration jumper.

## Configuration Jumper

## Description

|  | The configuration jumper is intended strictly for verification and configuration; install the jumper in position BC during normal operation. For more information on the configuration jumper, refer to Appendix A. |
| - | - |
| Power Supply | Each 6B50 digital 1/O board requires an external +5 V power supply, which you connect to the +5 V and GND screw terminals on the board. A shunt diode provides polarity reversal protection to the board. A fuse (F1) protects the board from damage caused by short circuits. Refer to Providing Power to Backplanes and Boards in Chapter 2 for more information. |
| Networking | You can connect multiple 6B50 digital 1/O boards and 6B Series backplanes in an RS-485 network. Two LEDs (labeled CR1 and CR2) indicate the status of the communication lines. Refer to Connecting Multiple Backplanes and Boards in Chapter 2 for moreinformation. |
| Programming Boards | You use software to configure 6B50 digital 1/O boards for address, baud rate, and checksum status. All programmable parameters are stored in nonvolatile memory on the board. For applications that require the synchronized sampling of more than one input signal, you can program all 6B11 analog input modules, all 6B12 analog input modules, and all 6B50 digital 1/O boards to sample their input values simultaneously. You can read the synchronized data back later. |

## 6B Series Backplanes

The following 6B Series backplanes are available for use with 6BSeriesmodules:

- 6BP01-1 Backplane - The 6BP01-1 backplane, shown in Figure 1-4, is a single-channel backplane. It has one RS-485 input connector for connecting to the previous 6B Series backplane or 6B50 digital 1/O board in a network. (Note that since the 6BP01-1 backplane does not contain an RS-485 output connector, you cannot connect the 6BP01-1 to any backplanes or boards farther in the network.)

Figure 1-4.6BP01-1 Backplane

<!-- image -->

- 6BP01-2 Backplane - The 6BP01-2 backplane, shown in Figure 1-5, is a single-channel backplane. It has an RS-485 output connector for connecting to the next 6B Series backplane or 6B50 board in a network and an RS-232C connector for connecting to a host computer. It also has an RS-232C-to-RS-485 converter that allows the 6B modules to communicate with the host.

Figure1-5.6BP01-2Backplane

<!-- image -->

- 6BP04-1 Backplane - The 6BP04-1 backplane, shown in Figure 1-6, is a 4-channel backplane. It has two RS-485 connectors, one for connecting to the previous 6B Series backplane or 6B50 digital 1/O board in a network and one for connecting to the next backplane or board in the network. It also has an RS-485 repeater that allows you to connect the backplane to another backplane or board at a distance of up to 4000 feet.

Note: The 6BP04-1 INPUT and OUTPUT connections (shown in Figure 1-6), may NOT be interchanged when wiring a 6B Series system... in the event they are interchanged, the 6BPO4-1 and subsequent 6B backplane boards will not respond - however, no damage will occur to the boards.

Figure 1-6.6BP04-1Backplane

<!-- image -->

- 6BP04-2 Backplane - The 6BP04-2 backplane, shown in Figure 1-7, is a 4-channel backplane. It has an RS-485 output connector for connecting to the next 6B Series backplane or 6B50 digital 1/O board in a network and an RS-232C connector for connecting to a host computer. It also has an RS-232C-to-RS-485 converter that allows the 6B modules to communicate with the host, and an RS-485 repeater that allows the backplane to to be connected to another backplane or board at a distance of up to 4000 feet.
- 6BP04HV-1, 6BP04HV-2 Backplanes - The 6BP04HV-1 and 6BP04HV-2 backplanes are the same as the 6BP04-1 and 6BP04-2 backplanes respectively, with the following additional characteristics: the input-to-output and channel-to-channel isolation voltage is rated at 2500 V rms (vs. 1500 V rms for the 6BP04-1 and 6BP04-2); the 6BP04HV-1 and 6BP04HV-2 provide power supply Overvoltage Protection for voltages greater than 6.5 V dc (the 6BP04-l and 6BP04-2 do not have this feature); The I/O connections accept 18-22 AWG wire (vs. 14-22 AWG for 6BP04-1 and 6BP04-2).

Figure 1-7.6BP04-2 Backplane

<!-- image -->

- 6BP16-1 Backplane - The 6BP16-1 backplane, showm in Figure 1-8, is a 16-channel backplane. It has two RS-485 connectors, one for connecting to the previous 6B Series backplane or 6B50 digital 1/O board in a network and one for connecting to the next backplane or board in the network. It also has an RS-485 repeater that allows you to connect the backplane to another backplane or board at a distance of up to 4000 feet.

Note:The6BP16-1INPUTandOUTPUTconnections(shownin Figure 1-8), may NOT be interchanged when wiring a 6B Series system... in the event they are interchanged, the 6BP16-1 and subsequent 6B backplane boards will not respond -- however, no damage will occur to the boards.

Figure 1-8.6BP16-1 Backplane

<!-- image -->

- 6BP16-2 Backplane - The 6BP16-2 backplane, shown in Figure 1-9, is a 16-channel backplane. It has an RS-485 output connector for connecting to the next 6B Series backplane or 6B50 digital 1/O board in a network and an RS-232C connector for connecting to a host computer. It also has an RS-232C-to-RS-485 converter that allows the 6B module to communicate with the host and an RS-485 repeater that allows you to connect the backplane to another backplane or board at a distance of up to 4000 feet.

Figure1-9.6BP16-2Backplane

<!-- image -->

The mechanical dimensions of the 6B Series backplanes are shown in Appendix H.

| Features | Besides the RS-485 connector(s), RS-232C connector, RS-232C-to-RS-485 converter, and RS-485 repeater, each 6B Series backplane contains the following: |
| - | - |
|  | ·Screw Termination Block - Each channel on a 6B Series backplane has a screw termination block with four screw terminals for connecting applications. These screw terminals they provide excitation when necessary. CJC Sensors - A CJC (cold junction compensation) sensor is permanently installed for each channel on a 6B Series backplane to accommodate the 6B11 module. When thermocouple wires are connected to the screw terminals, the CJC sensor measures the temperature of the screw terminals and applies a correction term to the thermocouple reading. |
|  | a n e   s    from +5°C to +45°C. The mechanical dimensions of the CJC sensor are shown in Appendix H. |
|  | Notes: You can leave the CJC sensor in place, even if an input other than a thermocouple is attached to the channel. In addition, the calibration of the CJC sensor is independent of the particular thermocouple input used. If you are building your own backplane, you can order CJC |
|  | sensors (AC1361) for thermocouple inputs. Refer to Appendix G for more information. |

## AC1381

- Configuration Jumper - The configuration jumper (W1) allows verification of the configuration of a module by forcing the module into a known state. The configuration jumper is connected to the leftmost module position on a 6B Series backplane. If a module is installed in this leftmost position and if the configuration jumper is installed, on power-up the module is forced into a known address (O0H), baud rate (9600), and checksum status (disabled). The module can be addressed to verify and change its configuration.

The configuration jumper must be used to establish or alter the address, baud rate and checksum status for a 6B Series module.

The configuration jumper is intended strictly for verification and configuration; do not use this jumper during normal operation. For more information on the configuration jumper, refer to Appendix A.

- Power Supply Screw Terminals - All 6B Series backplanes require an external +5 V power supply, which is connected to the +5 V and GND screw terminals on the backplane. Refer to Providing Power to Backplanes and Boards in Chapter 2 for moreinformation.
- ·50 Q Current Conversion Resistor Socket-To use a 6B11 or 6B12 analog input module to measure process current inputs, a 50 Ω current conversion resistor (AC1381) is needed to read the voltage. For each channel that reads a current input, the resistor must be inserted into the appropriate 50 Q current conversion resistor socket on the 6B Series backplane. The AC1381 is a fully encapsulated 50 Q, 0.1% (max), 1/8 watt, 10 ppm/ °C (max) resistor. The resistor tolerance will directly affect the accuracy of the data acquisition system and should be included in the worst case analysis of the system. The mechanical dimensions of the resistor are shown in Appendix H.

## Networking

## Mounting Backplanes

European Union Requirements Caution: If the power lines across the high and low signal screw terminals are accidentally connected while a current conversion resistor is connected, the resistor will open circuit internally.

- Shunt Diode -A shunt diode on each 6B Series backplane provides polarity reversal protection to the backplane.
- Fuse - A fuse (F1) on each 6B Series backplane protects the backplane from damage caused by short circuits or by the failure of one of the modules on the backplane. Refer to Replacing the Fuse in Chapter 2 for information on replacing the fuse.
- Status Indicators - Two LEDs (labeled CR3 and CR2) indicate thestatusofthecommunicationlines.Refer toCommunication Status in Chapter 2 for more information.

Multiple backplanes and 6B50 digital 1/O boards can be connected in an RS-485 network. Refer to Connecting Multiple Backplanes and Boards in Chapter 2 for more information.

6BP04,6B04HVand6BP16backplanescanbemountedin a 19" rack or flush to a panel; a 6BP01-2 backplane can be mounted on DIN rails or flush to a panel; a 6BP01-1 backplane can be mounted on DIN rails. Refer to Mounting a Backplane or Board in Chapter 2 for more information.

For companies designing equipment to sell to the nations of the European Union (EU - 15 Countries), Analog Devices 6B modules have been tested and approved to meet requirements for electromagnetic compatibility - EMC Directive 89/336/EEC, which became effective January 1, 1996. To indicate approval, all 6B Series modules have the CE (Communité Europeenne) mark on their label. Satisfying these requirements indicates that each 6B module will neither create noise which will cause interference with other products in its environment, nor be susceptible to noise created by equipment in that environment.

Please refer to Appendix K for additional details on the EMC tests as well as the setup information when applying the 6B Series Modules to comply to the EMC Directive in heavy industrial applications.

2

## Setup and Installation

A 6B Series system consists of backplanes, modules, boards, a host computer, and I/O applications in an arrangement appropriate for your installation. This chapter provides guidelines to follow when setting up and installing a 6B Series system. As you set up your system, keep the following considerationsinmind:

- Carefully plan the layout and configuration of your system before you begin.
- renred Aue un wansas anok dn jas on aaeu ou op noy · sequence. For example, you may want to configure your modules and boards in a laboratory setting and then bring them to your installation later, or you may want to install one backplane and several modules immediately and then install additional backplanes, modules, and boards later.

Warning: High voltages may be present at the backplane's screw terminals and pin sockets even if the backplane power is turned off. If you cannot disconnect the applications connected to the backplanes, use extreme caution to avoid potential shock.

## Setup and Installation

## Hardware and Software Requirements

The following equipment is required to set up a 6B Series system:

- Host computer, such as an IBM? PC", IBM PC/XT", or IBM PC AT"-compatible, with an accessible RS-232C serial communication port.
- ·RS-232C male-to-female DB-25 cable (AC1382), RS-232C male-to-female DB-9 cable (AC1385), or other compatible cable (up to 50 feet).
- +5 V power supply for each 6B Series backplane or 6B50 digital 1/O board; refer to Providing Power to 6B Series Backplanes and Boards in this chapter for more information.
- 6B Series modules, as needed.
- One 6B Series backplane or 6B50 digital 1/O board with an RS-232C connector.
- 6B Series backplanes and 6B50 digital 1/O boards with RS-485 connectors, as needed.
- 6BSeries Utility/Demo disk.

Caution: To adhere to strict electrostatic discharge (ESD) procedures, it is recommended that you use wrist strap grounds when handling any electronic devices or products. Failure to eliminate electrostatic discharge may damage components in your 6B Series system.

6B Series modules, backplanes, and boards are packaged in antistatic bags to avoid damage to sensitive components. Before removing a module, backplane, or board from its shipping bag. hold the bag and touch it to local ground to discharge any built-up static electricity. This is particularly important in dry or low-humidity climates.

## Unpacking

## Installing Modules

After grounding has been established, remove the module, backplane, or board and inspect it for signs of damage and loose components. If the module, backplane, or board appears damaged in any way, contact your local Analog Devices sales office. Do not attempt to use a damaged module, backplane, or board.

Store unused modules, backplanes, and boards in the antistatic bags in which they were shipped.

To install a 6B Series module into its permanent socket on the 6B Series backplane, perform the following steps:

1. Make sure that no power is being applied to the backplane.

Note: It is recommended that you turn power OFF before removing or installing modules.

2. Align the module's retaining screw and connector pins with the holes in the backplane.
3. Gently insert the module into position.
4. Tighten the retaining screw. Refer to Figure 1-1.

## Setup and Installation

## Configuring Modules and Boards

The following parameters of 6B Series modules and boards are user-configurable:

- Address (all modules and boards)
- Baud rate (all modules and boards)
- Checksum status (all modules and boards)
- Input range (6B11, 6B12, 6B13 only)
- Output range (6B21 only)
- Data format (6B11, 6B12, 6B13, 6B21 only)
- ·Integration time (6B11, 6B12, 6B13 only)
- Slew rate (6B21 only)

Notes: Changing the Address, Baud Rate, and Checksum status requires the use of the W1 jumper on the backplane. These parameters are typicaly only changed during initial setup of a 6B series system.

Input Range, output range, data format, integration time and slew rate do not require the use of the W1 jumper. They may be p r 'ds ss   '  e operation.

Analog Devices ships 6B Series modules and boards with the factory configuration shown in Table 2-1.

Note: Address 0oH should be reserved only for modules and boards configured at the factory. The user should reconfigure all modules and boards to an address other than 00H, during initial setup.

## Factory Configuration

## Table 2-1FactoryConfigurationof 6BSeriesModulesandBoards

| Module | Parameter | Factory Configuration |
| - | - | - |
| 6B11 and 6B11HV | Address BaudrateDa Checksumstatus Inputrange Dataformat Integration time Slewrate | H0O 零： Disabled Engineering units 50 ms (60 Hz) Not applicable |
| 6B12 and 6B12HV | Baud rate Input range Dataformat Integrationtime Slewrate | 9600 ±5V 50 ms (60 Hz) Not applicable |
| 6B13 and 6B13HV | Address Checksumstatus Inputrange Data format Integrationtime Slewrate | HOO Disabled PlatinumRTD, ±100°C,α=0.00385 Engineering units 50ms.(60 Hz) Not applicable |
| 6B21 | Baudrate Checksum status Output range Integration time Slewrate | 9600 Disable 0 to 20 mA Engineeringunits 3$ Not applicable |
| 6B50 | Address Checksumstatus ueindno/ndu Dataformat Integration time Slewrate | H00 Disabled Not applicable. Not applicable Not applicable  Not applicable |

## Configuring Baud Rate or Checksum

You must reconfigure all factory-default parameters that are not appropriate to your application using either the 6B Series Utility/Demo software or a user-written application program. For information on the 6B Series Utility/Demo software, refer to Appendix A or the READ.ME file on the 6B Series Utility/ Demo disk. For information on the 6B Series command set, to Chapters 3 and 4.

Note: Since all 6B Series modules and boards are shipped with address 0oH and no two modules or boards can have the same address, you must change the factory-default address for every module and board in the system.

When you finish configuring a module, write the range and the address of the module on the label in the space provided. This allows you to easily identify the module later.

When you configure or reconfigure a 6B Series module or 6B50 digital 1/O board for address, baud rate or checksum status, you must perform the following steps:

1. Make sure that the system (or host) baud rate is set to 9600 baud.
2. Turn the power off to the backplane whose module you are configuring or to the 6B50 board that you are configuring.
3. If you are configuring a module, insert the module into the leftmost socket on the 6B Series backplane. If you are configuring a 6B50 board, omit this step.
4. If you are configuring a module, make sure that the configuration jumper (W1) is installed. If you are configuring a 6B50 board, make sure that the configuration jumper (W1) is installed in position AB.
5. Apply power to the backplane or board.

Mounting a Backplane or Board

6. If you are using the 6B Series Utility/Demo software, search for the module or 6B50 board using the Search option.
7. Change the baud rate or checksum status for the module or 6B50 board.
8. Turn the power off to the backplane or board.
9. If you are configuring a module, install the module in the destination socket on the 6B Series backplane and remove the configuration jumper. If you are configuring a 6B50 board, install the configuration jumper in position BC.
10. Apply power to the backplane or board.

Note: Whenever you configure or reconfigure a 6B Series module or 6B50 digital 1/O board for baud rate or checksum status, you must recycle the power to the backplane or board before the configuration change takes effect.

11. Make sure that the system (or host) board rate is set to the appropriate baud rate for normal operation.
12. If you are using the 6B Series Utility/Demo software, update the system map using the Search option.

The following sections describe the methods you can use to mount a 6B Series backplane or 6B50 digital 1/O board.

## RackMount: AC1380

Two 6BP04 backplanes (6B04-1, 6B04-2, 6B04HV-1 or 6B04HV-2), one 6BP16-1 or 6BP16-2 backplane, 0r two 6B50-1 or 6B50-2 digital 1/O boards can also be mounted in a 19" rack using a rack-mount kit (AC1380). An Analog Devices 955, 977 or PWR01 power supply can also be mounted in the rack mount. The rack mount weighs 1.7 pounds (775 grams). Dimensions are shown in Appendix H.

Install the backplane or board in the rack mount, as shown in Figure 2-1.

Figure 2-1. Installing a Backplane or Board into the AC1380 Rack Mount

<!-- image -->

Mounting Screw Kit To install the backplane or board or power supply in the AC1380 rackmount, use the mounting screws that are provided with the AC1380. Two sets of screws are provided: (1) Set of 4, # 4-40 x3/16 inch screws; (2) Set of 7, fillister head Phillips Drive M3 × 30 metric screws.

Mounting Power Supplies

Mounting Backplanes

Rail Mount Models 955 and 977 modular power supplies are provided with four threaded inserts, #4-40 x 0.15 inch deep. To mount these supplies in the AC1380, use the 4, # 4-40 x 3/16 inch screws inserted through the 0.147 inch diameter holes located in the left corner of the AC1380. Refer to Figure 2-1.

The 6B backplanes have pre-mounted standoffs. The AC1380 has a total of nine metric inserts, type M-3. To mount any of the backplanes or boards in the AC1380, use the 7 fillister head Phillips Drive M3 x 30 metric screws. Refer to Figure 2-1.

The 6BP01-1 and 6BP01-2 backplanes can be mounted on DIN rails using Phoenix Universal Mounting (UM) assemblies. These assemblies include base elements with and without snap feet, side elements and connection pins.

One base element with snap foot and two side elements are required to mount a single 6BP01 backplane. Refer to Figure 2-2.

Figure 2-2.Rail Mounting aSingleBackplane

<!-- image -->

To mount two or more 6BP01 backplanes requires two base elements with snap feet to support the outer two backplanes, two side elements, enough base elements without snap feet to support any additional backplanes, and connection pins to connect the base elements.Refer to Figure 2-3.

Figure 2-3. Rail Mounting Multiple Backplanes

<!-- image -->

The base elements with snap feet fit DIN EN 50022, DIN EN 50035,and DINEN50045rails.

For information on ordering UM assemblies, refer to Appendix G.

You can mount all backplanes and boards except the 6BP01-1 flush to a panel. Drill holes in the panel corresponding to the backplane or board standoffs. Refer to Appendix H for the dimensions of the backplane or board and the locations of the standoffs.

Flush Mount

## Connecting Multiple Backplane and Boards

Link multiple 6B Series backplanes and 6B50 digital 1/O boards together by using the RS-485 connector and dual, twisted/ shielded wire pairs, see Figure 2-8. In the RS-485 network, each 6B Series module counts as one load and each 6B50 digital 1/O board counts.as one load. Individual backplanes, without 6B modules, do not act as a load to the RS-485 network.

The maximum length of the network, and the maximum number of loads supported in a 6B series system, depends on the number of RS-485 repeaters in the network. Table 2-2 indicates which backplanes and boards contain repeaters. Also shown in Table 2-2 are the total loads each fully populated 6B backplane or board presents to the RS-485 network.

Table 2-2.Backplanes and Boards Containing Repeaters

| Backplane/ Board | Repeater | Number' of Loads |
| - | - | - |
| 6BP01-1 | No | 1 |
| 6BP01-2 | 6BP01-2 | 6BP01-2 |
| 6BP04-1 | Yes | 4 |
| 6BP04HV- | 6BP04HV- | 6BP04HV- |
| 6BP04-2 | Yes | 4 |
| 6BP04HV-2.1 | 6BP04HV-2.1 | 6BP04HV-2.1 |
| 6BP16-1 | Yes | 16 |
| 6BP16-21 | 6BP16-21 | 6BP16-21 |
| 6B50-1 | No | 1 |
| 6B50-2 |  |  |

iWhen backplane/board is fully populated (i.e.,16 modules for 6BP16-1)

## Limits

The maximum length of the interconnecting wire between two repeaters is 4000 feet, and the maximum number of loads between one repeater and another repeater is 32. (Note that the loads on the backplane containing the first repeater come "before" the first repeater and do not count as part of the maximum of 32 loads for the second repeater.) The maximum number of loads in an entire network is 256. Figure 2-4 illustrates a sample configuration.

Figure 2-4.Sample Configuration

<!-- image -->

Types of Configurations

Daisy-Chain Configuration

## Setup and Installation

Each network can include only one backplane or one board that contains both an RS-232C connector and an RS-485 connector. This RS-232C/RS-485 backplane 0r board (6BP01-2, 6BP04-2, 6BP04HV-2, 6BP16-2, or 6B50-2) must be connected to an "RS-485 only" backplane or board (6BP01-1, 6BP04-1, 6BP04HV-1, 6BP16-1, 0r 6B50-1).

Multiple 6B Series backplanes and boards can be linked in a variety of configurations. These configurations are described in the following sections.

In a daisy-chain configuration, connect the RS-485 output connector of one backplane or board to the RS-485 input connector of another backplane or board. An example of a daisy-chain configuration is shown in Figure 2-5.

## Setup and Installation

Figure 2-5. Daisy-Chain Configuration

<!-- image -->

## Multidrop Configuration

In a multidrop configuration, you can connect multiple backplanes and boards (up to 32 loads) to the RS-485 output connector of a single backplane or board. An example of a multidrop configuration is shown in Figure 2-6.

NOTE: Power supplies for 6B backplanes are not shown.

<!-- image -->

Figure 2-6. Multidrop Configuration

## Setup and Installation

## Maintenance Configuration

If your physical arrangement requires that your 6B Series system is far from the host computer, you can attach a 6BP01-2 backplane close to the host. Instead of installing a module in the 6BP01-2, you can use the 6BP01-2 socket as a maintenance socket to configure modules during initial installation and start-up and to test or reconfigure modules once the 6B Series system is up and running. An example of a maintenance configuration is shown in Figure 2-7.

Figure2-7.MaintenanceConfiguration

<!-- image -->

## Recommended Wiring

It is recommended that the Belden 9842 cable (or equivalent) be used to connect two backplanes/boards using the RS-485 connector. This cable contains two twisted pairs of foil-shielded wire bundled together. Connect the two pairs and the individual shields to the terminal block as shown in Figure 2-8. Note: Zc = 120 Q for Belden 9842.

Figure2-8.RS-485Connection

<!-- image -->

## Setup and Installation

Providing Power You must connect a +5 V power supply to each 6B Series to Backplanes backplane or 6B50 digital 1/O board. Power is bussed to all and Boards modules on a backplane.

## Current Requirements

## Selecting a Power Supply

To calculate the total current requirement for each backplane or board, keep the following current requirements in mind:

- 100 mA for each analog input module.
- 250 mA for each analog output module.
- 200 mA for a 6B Series backplane.
- 225 mA for a 6B50 digital 1/O board.

Caution: Power supply voltages greater than +6.5 V can cause permanentdamageto6BSeriesmodules andboards.Makesurethatthe power supply voltage does not exceed +6.5 V.

Analog Devices provides the following power supplies for use with 6B Series products:

- 1 A power supply (Model 955), suitable for a 6B50 digital 1/O board or a 6B Series backplane and up to six modules.
- 5 A power supplies (Models 977 and PWR-01), suitable for a 6B50 digital I/O board or two 6B Series backplanes, and up to 32 input modules or 18 output modules.

Refer to Appendix H for the dimensions of the Analog Devices power supplies.

Connecting the Power Supply

## Setup and Installation

Use any +5 V ±5% dc power supply that can supply 100 mA for each analog input module, 250 mA for each analog output module, 200 mA for each 6B Series backplane, and 225 mA for each 6B50 board. However, if an Analog Devices power supply is not used, keep the following in mind:

- ·The power supply used must have a rise time and fall time (10% to 90% of rated voltage) of less than 150 ms. If not, modules and boards may be incorrectly initialized, resulting in erratic operation.
- In applications where power supply voltage is not well regulated, or where power line transients can occur, use voltage clamp protection networks between the +5 V power supply and the 6B Series system.

Connect the +5 V and ground on the power supply to the screw terminals on the backplane or board marked +5 V and GND. Connect an ac line cord (AC1340-D) to the ac screw terminals on the Analog Devices power supplies. Refer to Figure 2-9. (Note that screw terminals labeled NC on Analog Devices power

## Replacing the Fuse

Figure 2-9. Connecting the Power Supply

<!-- image -->

The backplanes and boards incorporate polarity reversal protection in the form of a shunt diode and fuse (F1). If the +5 V and GND wires from the power supply are reversed, the fuse will blow and the green LED will go off. Should this happen, replace the fuse with one of the following:

- Littelfuse@ 251.500, 1/2 A fuse (for single-module 6B Series backplanes).

## Mounting

## Attaching the Host Computer

## Setup and Installation

- Littelfuse 251.005, 5 A fuse (for multiple-module 6B Series backplanes).
- Littelfuse 251.01.5, 11/2 A fuse (for the 6B50 digital 1/O board).

You can mount a power supply using one of the following:

- ·Rack Mount - Install the power supply under the rack mount, using the screws provided.
- Flush Mount - Install the power supply on a separate platform next to the backplane or board.

You connect a 6BP01-2, 6BP04-2, 0r 6BP16-2 backplane or a 6B50-2 digital 1/O board to a host computer using a RS-232C cables, such as the AC1382 or AC1385 available from Analog Devices. The AC1382 cable, shown in Figure 2-10a, is a 10-foot, DB-25 male-to-female cable. The AC1385 cable, shown in Figure 2-10b, is a 10-foot, DB-25 male to DB-9 female cable.

Figure2-10a.AC1382Cable

<!-- image -->

Figure2-10b.AC1385Cable

<!-- image -->

Notes: Use any RS-232C cable up to 50 feet in length. Since 6B Series backplanes and boards are not DTE (Data Terminal Equipment) devices, do not use a null-modem cable. If your IBM computer is equipped with a 9-pin D connector for the serial port, use AC1385 cable; however, some serial ports do not use the same connector pin assignments as IBM. Refer to the technical documentation for your specific computer for the appropriate pin assignments.

The 6BP01-2, 6BP04-2,6BP04HV-2,6BP16-2, 0r 6B50-2 must be the backplane/board closest to the host computer. Attach the female end of the RS-232C cable to the COM1 or COM2 port (asynchronous serial communication adapter) on the host computer. Attach the male end of the RS-232C cable to the RS-232C connector on the backplane or board. Only pins 1, 2, 3 and 7 of the AC1382 cable are to be connected, as shown in Figure 2-11. Communication is not affected if using a cable with additional pins. Only pins 2, 3 and 7 are connected with the AC1385 cable. See Figure 2-11b.

## Setup and Installation

Figure 2-11a. AC1382 Cable Connections

<!-- image -->

Figure 2-11b.AC1385CableConnections

<!-- image -->

Notes: On the AC1382 cable, pin 8 (Data Carrier Detect) and pin 20 (Data Terminal Ready) are connected. Since 6B Series modules and boards do not support handshaking, the connection of pins 8 and 20 simulates handshaking for software that requires handshaking but cannot disable handshaking. For all other software, the connection of pins 8 and 20 is insignificant.

Pin 6 is wired on the 6B Series backplanes and boards to provide for future enhancements. Since pin 6 is not used at this time, the AC1382 cable provides no connection for pin 6.

## Communicating with theHost

## Communication Status

All characters received by a 6B Series module or 6B50 digital 1/O board from the host or transmitted by a 6B Series module or 6B50 digital 1/O board to the host are asynchronous ASCHI codes consisting of one start bit, eight data bits, and one stop bit. Since only the printable ASCII subset is used, the most significant bit (MSB) of each transmitted character is always 0 (and ignored), and the MSB of each received character is ignored.

To ensure compatibility with 6B Series modules and 6B50 boards, you must configure the host to transmit data in the following format:

- Eight data bits
- One stop bit
- No parity

The 6B Series modules and 6B50 boards do not support software handshaking. Therefore, the modules and boards do notsendXOFF andXONcharacters to control the transmission of data.

Each backplane/board has the following LEDs, which indicate the status of the communication lines:

- Data LED - The green LED (CR2 on 6B Series backplanes, CR1 on the 6B50 digital 1/O board) indicates the state of the data lines to and from the host computer. When the data lines are in the idling state, the green LED is on. When the data lines are in the space state during data communication to or from the host, the green LED is off. (Note that at high data rates, the green LED may appear to get dim rather than to go off completely.)

## Setup and Installation

- Enable LED - The yellow LED (CR3 on 6B Series backplanes, CR2 on the 6B50 digital I/O board) indicates whether the repeaters are enabled and whether any modules or boards are sending data to the host. When any module on this 6B Series backplane (or on any backplane farther in the network) or when this 6B50 board (or any 6B50 board farther in the network) is responding to an addressed command from the host, the yellow LED is on. When the communication lines are in the idling state, the yellow LED is off.

Use half-duplex RS-485 communication to connect the host directly to a 6BP01-1, 6BP04-1, 6BP04HV-1, or 6BP16-1 backplane or 6B50-1 board in the following situations:

- If a longer distance is required between the host computer and the first 6B Series backplane or board than the 50 feet provided by your RS-232C cable.
- If isolation is required when operating in an electrically noisy environment.

To use half-duplex RS-485 communication, the host must contain an RS-485 communication card. It is recommended that the following be used: National Instruments' AT-485 Serial Interface Card,NationalInstruments'PCMCLA-485SerialInterfaceCard, or Control and Data Technologies' PLCP0054 Opto Isolated Serial Card. Refer to Appendix G for more information.

Note: The following steps must be taken when using National Instruments' AT-485 and PCMCLA-485 Serial Interface cards.

1. Tie the RXD+ line to the TDX+ line (AT-485 pins 4 and 8, respectively)
2. Tie the RXD- line to the TDX- line (AT-485 pins 5 and 9, respectively)
3. Connect the RXD+ and TDX+ to pin 4 of the 6B backplane (XCV+)

## Using RS-485 Communication

## Using a Modem

4. Connect the RXD- and TDX- to pin 3 of the 6B backplane (XCV-)
5. Be sure to configure the AT-485 board to operate in two-wire mode: TXRDY auto control.

A modem is used to communicate with a 6B Series system at a remote location. The format of the characters sent and received through a modem is the same as the format of the characters sent and received through a host computer. Refer to Communicating with the Host in this section for more information.

Figure 2-12 illustrates the cable connections that are required when using a modem. Note that when attaching the modem to the 6B Series backplane or 6B50 board, only pins 1, 2, 3, and 7 must be connected; communication is not affected if you use a cable with additional pins.

Figure2-12.ModemCableConnections

<!-- image -->

Examples of recommended modems are the Microcom AX/9624cM MNP? Class 6 modem attached to the host computer and the Microcom SX2400"" modem attached to the RS-232C connector of a 6BP01-2, 6BP04-2, 6BP04HV-2, or 6BP16-2 backplane Or 6B50-2 board. Table 2-3 lists the appropriate switch settings when using these modems.

## Setup and Installation

Table 2-3.Modem SwitchSettings

| Modem | Switch | Position | Meaning |
| - | - | - | - |
| Microcom AX/9624c Front Switch Settings | 1 2 3 4 5 6 7 8 9 | Up Down Down Down Up. Up Down Up. Up | Respond to DTR Commandset Showresultcodes Command echo on Auto-answer on Carrierfollowsremotesystem Longformresult codes Smartmode Rackmountmodemsupportonly Asynchronous operation |
| Microcom AX/9624c Rear Switch Settings | 1 2 5 6 | Up Up. Down Up n Down | No flow control Auto-reliablemode DonotuseMNPextendedresultcodes Restore configuration stored on reset or power-up Readswitchesonresetorpower-up |
| Microcom SX/2400 Front Switch Settings | 1 3 4 5 6 7 8 | Down Up dn Down Up. Up Up Down | DTR always considered on Asynchronous operation Not used Local test mode disablec Nopreselectedvalueforinactivitytimer No automaticbaudrate adjust DSR and CTSare always on Reinitialize on power-up or reset |
| Microcom SX/2400 Rear Switch Settings | 1 2 3 5 7 | Down Up Down UP Up Down Up Down | IPreset both serial port and modem port fornoflowcontrol Presetauto-answer toon andmodem to normal mode Notused Preset baud rate to 2400 baud |

## Application Wiring

Analog V/O Applications

Millivolt, Voltage and Thermocouple Inputs p sn uum An on d as e re H xipuddg 6B Series system with a modem.

The following sections contain information on attaching various types of analog I/O and digital I/O applications to 6B Series backplanes and 6B50 digital 1/O boards.

Attach analog I/O applications to a 6B Series backplane through the four screw terminals on the screw termination block associated with each 6B module. It is recommended that 14-22 AWG wire (18-22 AWG on the 6BP04HV-1 and 6BP04HV-2) be used to connect applications and that applications are placed as close to the screw terminals as possible. The following sections contain special considerations for attaching each analog input and analog output type.

As shown in Figure 2-13, screw terminal 2 is the negative input and terminal 3 is the positive input for all thermocouple, millivolt, and voltage inputs.

Figure 2-13. Millivolt, Voltage and Thermocouple Inputs

<!-- image -->

Process Current Inputs Each set of four screw terminals has a CJC sensor installed next to it for accurate measurement of the screw termination block temperature. To minimize thermal gradients, make sure that there is proper ventilation around the backplane.

Figure 2-14 shows the wiring for process current inputs.

<!-- image -->

±20mA

Figure 2-14.Process Current Inputs

You need a precision 50 Ω current conversion resistor (AC1381) to convert the 20 mA current signal to a 1 V signal that the 6B11 or 6B12 can read. Plug the resistor into the socket on the appropriate backplane channel. Keep in mind that since the module's inputs are bipolar, a negative value results if you reverse the high and low inputs on the screw terminal.

## RTD Inputs

Figure 2-15 shows 2-wire, 3-wire, and 4-wire connections for RTDs.

Figure 2-15.RTD Inputs

<!-- image -->

For 2-wire connections, you must jumper screw terminals 3 and 4 to provide excitation current to the application. For 3-wire connections, use screw terminals 2, 3, and 4; screw terminal 3 is the sense input, screw terminal 4 provides the current output, and screw terminal 2 provides the return paths. For 4-wire connections, connect the fourth wire to screw terminal 1, which is not internally connected to the module.

## Current Outputs

Digital I/O Applications Note: The 6B13 uses a 3-wire technique for sensing and compensating for lead resistance. This technique assumes that the lengths and resistances of all leads attached to the screw terminals are equal. Differences between the leads are not properly compensated for.

Figure 2-16 shows the wiring for current outputs.

<!-- image -->

Figure2-16.CurrentOutputs

6B50 digital 1/Oboard using anSTB-50A Screw Termination Board, DB-16 Digital 1/O Backplane, or DB-24 Digital 1/O Backplane. You access the digital 1/O panel through the on-board, 50-pin connector (J2), shown in Figure 2-17. The location of the connector on the 6B50 board is shown in Figures 1-2 and 1-3. The pin assignments of the connector are listed in chapter.

Figure 2-17.50-Pin Connector(J2)

<!-- image -->

STB-50AScrew Termination Board Use theSTB-50A Screw Termination Board, shown in Figure 2-18, to measure and control low-level, TTLcompatible digital 1/O signals.

Figure 2-18.STB-50A Screw Termination Board

<!-- image -->

To attach a 6B50 board to an STB-50A board, use the 3-foot, 50-pin CAB-02 ribbon cable shipped with the panel. Attach one end of the cable to the 50-pin connector (J2) on the 6B50, and attach the other end of the cable to the digital 1/O connector on the STB-50A board. Make sure that pin 1 on the cable corresponds to pin 1 on the connector. Refer to Figure 2-19.

Figure 2-19.Attaching the STB-50A Screw TerminationBoard

<!-- image -->

The STB-50A board does not require a power source. You connect applications to the STB-50A through the screw terminal barrier strip, which contains standard slot-head screw terminals. The STB-50A provides 50 screw terminals, numbered from 1 to 50. The 6B50 channels accessed through the STB-50A board are listed in Table 2-4 in Attaching Digital 1/O Applications later in this chapter.

Figure 2-20 illustrates low-level, digital input and output wiring using the STB-50A Screw Termination Board.

## Setup and Installation

<!-- image -->

a. TTL Input Example

b. Contact Closure Input Example

<!-- image -->

Figure 2-20. Typical Low-Level Digital I/O Wiring

<!-- image -->

## DB-16 Digital I/O Backplane

Use the DB-16 Digital 1/O Backplane, shown in Figure 2-21, and its associated ac and dc I/O modules to measure and/or control high-level ac and dc signals or if isolation of the digital I/O is required.

Figure 2-21. DB-16Digital 1/O Backplane

<!-- image -->

The DB-16 backplane supports the installation of up to 16 single-channel, solid-state relay modules, which provide 2500 V of isolation. You should install the modules in their appropriate positions in the backplane and secure them with one screw each.

To attach a 6B50 board to a DB-16 backplane, use the 5-foot, 50-pin CAB-03 ribbon cable. Attach one end of the cable to the 50-pin connector (J2) on the 6B50, and attach the other end of the cable to the digital 1/O connector on the DB-16 backplane. Make sure that pin 1 on the cable corresponds to pin 1 on the connector. Refer to Figure 2-22.

Figure 2-22.Attaching the DB-16 Digital /OBackplane

<!-- image -->

The DB-16 backplane is powered through an external +5 V power supply. You connect applications to the DB-16 backplane through the screw terminal barrier strip, which contains 32 standard slot-head screw terminals (screw terminals 1 and 2 are associated with channel 0 on the backplane, screw terminals 3 and 4 are associated with channel 1 on the backplane, and so on). Use the odd-numbered screw terminal for the high input; use the even-numbered screw terminal for the low input.

Figure 2-23 ilustrates high-level ac and dc digital wiring using input and output modules on the DB-16 backplane. Example a illustrates turning a lamp on and off, example b illustrates monitoring whether the lamp is on or off, example c illustrates turning a relay coil on and off, and example d illustrates monitoring whether or not the relay coil is being energized.

<!-- image -->

<!-- image -->

## Notes

- 2User supplied diode necessary for inductive spike damping.
- 1Shouldnotexceed3A.
- 3Relay coil amperage should not exceed output module rating.

<!-- image -->

4Modules are color coded: ac Input - Yellow

ac Output - Black

dc Input -- White

dc Output - Red

Figure 2-23. Typical High-Level Digital I/O Wiring Examples Using theDB-16Backplane

## DB-24 Digital I/oBackplane

Use the DB-24 Digital 1/O Backplane, shown in Figure 2-24, anditsassociatedacanddcI/Omodulestomeasureand/or control high-level ac and dc signals or if isolation of the digital I/O is required.

Figure2-24.DB-24Digital I/OBackplane

<!-- image -->

The DB-24 backplane supports the installation of up to six 4-channel, high-density modules, which provide 4000 V of isolation. You should install the modules in their appropriate positions in the backplane and secure them with two screws each.

To attach a 6B50 board to a DB-24 backplane, use the 5-foot, 50-pin CAB-03 ribbon cable. Attach one end of the cable to the 50-pin connector (J2) on the 6B50, and attach the other end of the cable to the digital 1/O connector on the DB-24 backplane. Make sure that pin 1 on the cable corresponds to pin 1 on the connector.RefertoFigure2-25.

Figure 2-25.Attaching theDB-24Digital I/OBackplane

<!-- image -->

The DB-24 backplane is powered through an external +5 V power supply. You connect applications to the DB-24 backplane through the screw terminal barrier strip, which contains standard slot-head screw terminals. The DB-24 provides six screws for each 4-channel module, with two channels sharing thesamecommon.

The two common connections for each module on a DB-24 are connected to one another. Therefore, each of the four individual channelsonthemodulecanuseeitherofitstwocommon connections. Since the commons are connected, you must make sure that all the applications attached to the 4-channel module share the same common voltage reference. If two applications use different common voltage references, you must attach the applications to two different modules. Figure 2-26 illustrates how the channels and their commons are connected.

Figure 2-26.DB-24Backplane CommonConnections

<!-- image -->

Figure 2-27 illustrates high-level ac and dc digital wiring using input and output modules on the DB-24 backplane. Example a illustrates turning a lamp on and off, example b illustrates monitoring whether the lamp is on or off, example c illustrates turning a relay coil on and off, and example d illustrates monitoring whether or not the relay coil is being energized.

<!-- image -->

## Notes

iShould notexceed 3A.

3Relay coil amperage should not exceed output module rating.

2User supplied diode necessary for inductive spike damping.

4Modules are color coded: ac Input - Yellow

ac Output - Black

dc Input- White

dc Output -Red

Figure 2-27. Typical High-Level Digital 1/O Wiring Examples UsingtheDB-24Backplane

## Attaching Digital I/O Applications

To attach applications t0 a digital 1/O panel, use 22-14 AWG 1 /4 inch (6.3 mm).

The 6B50 channels accessed through the STB-50A, DB-16, and DB-24 panels, as well as the associated pin on the 50-pin (J2) connector, are listed in Table 2-4.

Table 2-4.Accessing Digital 1/O Channels

| 6B50 Channel | STB-50A Screw Terminal | DB-16 Screw Terminals | DB-24 Screw Terminals | J2 Connector pin2 |
| - | - | - | - | - |
| Port A, Bit 0 | 47 | 1,2 | 1, C | 47 |
| Port A,Bit1 3 45 | Port A,Bit1 3 45 | Port A,Bit1 3 45 | Port A,Bit1 3 45 | Port A,Bit1 3 45 |
| Port A, Bit 2 | 43 | 5,6 | 3,C | 43 |
| Port A,Bit3 |  | 7.8 | 4C |  |
| Port A, Bit 4 | 39 | 9,10 | 5,C | 39 |
| PortA,Bit5 |  | 11,12 | 6,C | 37 |
| Port A, Bit 6 | 35 | 13, 14 | 7,C | 35 |
| Port A,Bit7 | 33 | *15,16 | 80 | 75333 |
| Port B, Bit 0 | 31 | 17,18 | 9,C | 31 |
| PortB,Bit 1 | 29 |  | 1001 | 容 29 |
| Port B,Bit 2 | 27 | 21, 22 | 11, C | 27 |
| PortB,Bit3 |  |  |  | 25 |
| Port B,Bit 4 | 23 | 25,26 | 13,C | 23 |
| Port B,Bit5 |  | 27,28 | 14.C |  |
| Port B, Bit 6 | 19 | 29,30 | 15,C | 19 |
| PortB,Bit7 |  | 31,32 |  |  |
| Port C, Bit 0 | 15 | N/A | 17,C | 15 |
| Port C,Bit 1 13 N/A 18.cm c1113 | Port C,Bit 1 13 N/A 18.cm c1113 | Port C,Bit 1 13 N/A 18.cm c1113 | Port C,Bit 1 13 N/A 18.cm c1113 | Port C,Bit 1 13 N/A 18.cm c1113 |
| Port C, Bit 2 | 11 | N/A | 19,C | 11 |
| PortC,Bit3 | . 9 | N/A |  |  |
| Port C, Bit 4 | 7 | N/A | 21, C | 7 |
| PortC,Bit5 | 115 |  |  |  |
| PortC,Bit6 | 3 | N/A | 23, C | 3 |
| Port CBit 7 |  | N/A | 24C |  |

## Notes

All even-numbered screw terminals are connected to digital ground. 2All even-numbered pins are connected to digital ground.Pin 49 is connectedto+5Vpower.

3

## Analog Input Commands

Configuring an Analog Input Module

## Using the 6B Series Command Set

This chapter is intended for those who are using the 6B Series command set to write application programs that configure, calibrate, read data from, or write data to 6B Series modules and 6B50 digital 1/O boards. It provides background information needed to use analog input commands, analog output commands,anddigital1/O commands.Formore detailed information, including the command syntax and examples, refer to Chapter 4.

The 6B Series command set provides analog input commands that allow you to configure analog input modules, read data from analog input modules, calibrate analog input modules, and return the status of analog input modules.

The Configuration command allows you to set the address, input range, baud rate, data format, checksum status, and/or integration time for an analog input module. Normally, the Configuration command is used only when a module is installed.

The Configuration command parameters are described in more detail in the following subsections.

## Using the 6B Series Command Set

## Address

## Input Range

The address for each analog input module is a unique hexadecimal number between 00 and FF. All modules are shipped with address 00H. Since no two 6B Series modules or 6B50 digital 1/O boards can have the same address, you must reconfigure the address of each analog input module when setting up your 6B Series system. It is recommended that you reserve address 0OH for configuration and diagnostic purposes.

Table 3-1 lists the input ranges that you can configure for an analog input module.

Table 3-1. Input Ranges

<!-- image -->

| Module | Input Ranges |
| - | - |
| 6B11 and 6B11HV | ±15 mV ±50m ±100 mV ±1V ±20mA 0°Cto760% Type K thermocouple, 0°C to 1000C Type E thermocouple, 0°C to 1000°C TypeS thermocouple,500°C to 1750°C |
| 6B12 and 6B12HV | ±50V 10V ±5V ±500 mV ±150.mV ±20 mA1 |

## Baud Rate

## DataFormat

## Using the 6B Series Command Set

Table 3-1. Input Ranges

| Module | Input Ranges |
| - | - |
| 6B13 and 6B13HV | Platinum RTD, -100°C to 100°C, α = 0.00385 PlatinumRTD,0°C to 100°C,α=0.00385 Platinum RTD,0°C to 200°C,α =0.00385 Platinum RTD, 0°C to 600°C, α =0.00385 Platinum RTD,-100°C to 100°C, α = 0.003916 PlatinumRD,0°C to100°Cα=0.003916- Platinum RTD,0°C to 200°C,α = 0.003916 Plainum RTD,0°C to 600°C,α =0.003916. Nickel RTD, -80°C to 100°C " Nickel RTD,0°C to 100°C.   Copper RTD (10 Ω @ 25°C), 0°C to 120°℃ CopperRTD(10Q@0°C),0°Cto120°C : : |

## Note

iThis input range requires the use of a 50 Q current conversion resistor (AC1381).

You can configure the baud rate of analog input modules as 300. 600, 1200, 2400, 4800, 9600 or 19,200 baud.

Note that not all serial ports support a baud rate of 19,200. Make sure that the system is capable of this speed before config uring an analog input module with this baud rate. All 6B Series modules and 6B50 boards in a system must operate at the same baud rate.

An analog input module can be configured to transmit data to the host in one of the following data formats:

- Engineering Units - The engineering units format presents data in natural units, such as volts, millivolts, milliamps and degrees. Since the total data string length, including sign, digits and decimal point, is fixed at seven characters, most computer languages can easily parse this format.

The engineering units format consists of a "+" or "" sign, followed by five decimal digits and a decimal point; the resolution (position of the decimal point) depends on the configured input range, as follows:

- -±15 mV,±50 mV input range -Resolution is 1 μV (three decimal places).
- -±100 mV,±150 mV,±500 mV input range - Resolution is 10 μV (two decimal places).
- ±1 V,±5 V input range - Resolution is 100 μV (four decimal places).
- ±10 V,±50 V input range - Resolution is 1 mV (three decimal places).
- ±20 mA input range - Resolution is 1 μA (three decimal places).
- Type T thermocouple input range - Resolution is 0.01°C (two decimal places).
- Type J, K, E, R, S, and B thermocouple input range Resolution is 0.1°C (one decimal place).
- RTD input range - Resolution is 0.01°C (two decimal places)

For example, if an analog input module is configured for a ±5 V range and the input value is -3.45 V, the value returned is -3.4500. As another example, if an analog input module is configured for a type T thermocouple (--100°C to 400°C) and the input value is 243.5°C, the value returned is +243.50.

The analog input modules provide an overrange capability when configured for the engineering units data format. For example, if an analog input module is configured for a ±5 V range and the input value is +5.763 V, the value returned is +5.7630.

However, keep in mind that only readings within the input range are fully accurate and linear. Readings between ±l00% and ±115% of FSR are not guaranteed to be accurate, but are typically linear. Readings beyond these limits are neither linear nor accurate.

- Percent of FSR - The percent of FSR format presents data as the value of the input signal relative to the calibrated fullscale range of the input (percent of full-scale range).

The percent of FSR format consists of a "+" or "-" sign, followed by five decimal digits and a decimal point. The decimal point is fixed, and the maximum resolution is ±0.01%.

For example, if an analog input module is configured for a ±5 V range and the input value is +2.0 V, the value returned is +040.00, indicating that the input was at +40% of full-scale range. As another example, if an analog input module is configured for a type J thermocouple (0°C to 760°C) and the input value is 645.3°C, the value returned is +084.90, indicating that 645.3°C is 84.9% of 760°C.

Since all voltage input ranges are bipolar, the full calibrated voltage range spans from -100% to +100%. For example, when using a ±5 V input range on a 6B11 module, +5 V corresponds to +100% and -5 V corresponds to --100%.

For thermocouple input ranges, it is assumed that the input range is bipolar and symmetric about zero, even if the specified range of operation does not extend over the entire implied range. For example, when using a type J thermocouple (0°C to 760°C), 760°℃ corresponds to +100% and 0°℃ corresponds to 0%. If a thermocouple is not specified to zero, it is assumed that it is capable of reading to zero. For example, when using a type B thermocouple, which is specified for operation from +500°C to +1800°C, +1800°C corresponds to +100% and 500°C corresponds to +27.77%.

For RTD input ranges (whether they are specified to zero or below zero), the percentage is based on the actual span of the specified range. For example, when using a nickel RTD specified for --80°C to +100°C, +100°℃ corresponds to +100% and -80°C corresponds to 0%.

The 6B Series analog input modules provide an overrange capability when configured for the percent of FSR data format. For example, if an analog input module is configured for a ±5 V range and the input value is +5.5 V, the value returned is +110.00.

However, keep in mind that only readings within the input range are fully accurate and linear. Readings between ±100% and ±115% of FSR are not guaranteed to be accurate, but are typically linear. Readings beyond these limits are neither linear nor accurate.

- Twos complement hexadecimal - The twos complement hexadecimal format is the ASClI hexadecimal representation of the data. It is compact and provides fast communication, excellent resolution, and easy conversion to computercompatible integerformat.

The twos complement hexadecimal format consists of a 4-character hexadecimal string, representing a 16-bit twos complement binary value. Resolution is one least significant bit (LSB) of 16 bits. Positive full scale is represented as 7FFF (+32,767) and negative full scale is represented as 8000 (-32,768).

For example, if an analog input module is configured for a ±5 V range and the input value is -1.234 V, the value returned is E069, corresponding to the signed integer -8087.

For voltage and milliamp input ranges, the full calibrated voltage range spans from 8000 to 7FFF. For example, when using a ±5 V input range on a 6B11 module, +5 V corresponds to 7FFFH and -5 V corresponds to 8000H.

For thermocouple input ranges (whether the thermocouple is specified to zero, below zero, or above zero), it is assumed that the input range is bipolar and symmetric about zero. For example, when using a type J thermocouple (0°℃ to 760°C), 760°C corresponds to 7FFFH and 0°C corresponds to 0000H (-760°C, if valid, would correspond to 8000). When using a type T thermocouple (-100°C to 400°C), +400°℃ corresponds to 7FFF, 0°C corresponds to 0000H, and -100°C corresponds to CCCCH (--400°C, if valid, would correspond to 8000). When using a type R thermocouple (500°C to 1750°C), +1750°C corresponds to 7FFFH and +500°C corresponds to 2492H (0°C, if valid, would correspond to 0000H and -1750°C, if valid, would correspond to 8000H).

below zero), the twos complement hexadecimal value is based on the actual span of the specified range. For example, when using a nickel RTD specified for -80°C to +100°C, +100°C corresponds to 7FFFH and -80°C corresponds to 8000H.

No overrange capability is provided when a module is configured for the twos complement hexadecimal data format.

- Ohms - The ohms format is only valid for 6B13 analog input modules. It allows you to read the value of the RTD resistance in ohms. It consists of a "+" or "-" sign, followed by five decimal digits and a decimal point; the resolution (position of the decimal point) depends on the RTD, as follows:
- -Platinum, Nickel RTDs - Resolution is 10 mQ (two decimal places).
- -Copper RTDs - Resolution is 1 mΩ (three decimal places).

For example, for a 100 Ω platinum RTD specified for -100°C to +100°C, +100°C corresponds to +138.50 Ω and -100°C corresponds to +060.60 Ω.

## Using the 6B Series Command Set

| Integration Time | You can configure an analog input module for one of the following integration times: · 50 ms (60 Hz operation) - Used in the United States, Or in any location with 60 Hz power. This integration time results in an input conversion rate of approximately 9 conversions per second and a normal mode rejection of 60 Hz interference. · 60 ms (50 Hz operation) - Used in Europe, or in any location with 50 Hz power. This integration time results in an input conversion rate of approximately 8.33 conversions per second and a normal mode rejection of 50 Hz interference. There is no distinction in performance (other than throughput rate) between the 50 ms and 60 ms integration times. If power line interference is not a problem, you can select either integration time without penalty. If power line interference is a problem, you should select the appropriate integration time to obtain the specified normal mode rejection ratio. Note: After changing the integration time from 50 ms to 60 ms (or 60 ms to 50 ms), the Analog Input Data will not be valid for |
| - | - |
| Checksum | checksum generation and checking into all commands. A checksum helps you detect errors in commands to the module from the host and responses from the module to the host. It does, however, reduce throughput by adding two characters to thecommand and twocharactersto theresponse. |

ReadingData from an Analog Input Module

## Using the 6B Series Command Set

When the checksum feature is enabled, all commands to the module and all responses from the module contain a checksum. The checksum is expressed in a 2-character ASCII hexadecimal format and is transmitted just before the carriage return. The checksum is the modulo-256 sum of all the ASClI values of all the characters in the command preceding the checksum.

If the checksum is missing or incorrect in a command in which the checksum feature is enabled, the module does not respond.

Note: When configuring a 6B series system, all 6B modules and boards must be set to an identical checksum setting (i.e., enabledordisabled).

The 6B Series command set provides the following commands for reading data from an analog input module:

- Analog Data In Command - Returns the input value from a specified analog input module in the currently configured data format.
- Synchronized Sampling Command - Instructs all 6B11 analog input modules, 6B12 analog input modules, and 6B50 digital 1/O boards to sample their input values immediately and simultaneously and then store these values in a special register.
- ·Read Synchronized Data Command -Returns the value stored by a specified module during the Synchronized Sampling command.

## Using the 6B Series Command Set

## Calibrating an Analog lnput Module

## Returning Status

## Analog Output Commands

## Configuring an Analog Output Module

The 6B Series command set provides the following commands for calibrating an analog input module:

- Span Calibration Command - Allows you to calibrate an analog input module to correct for gain errors.
- ·Offset Calibration Command - Allows you to calibrate a 6B13 analog input module to correct for offset errors.

The Span Calibration and Offset Calibration commands are generally used only when a module is installed.

The 6B Series command set provides the following commands for returning the status of an analog input module:

- Configuration Status Command - Allows you to read the configuration of a specified analog input module.
- CJC Status Command - Allows you to read the value of the CJC sensor for a specified 6B11 analog input module.

The 6B Series command set provides analog output commands that allow you to configure analog output modules, specify output values for analog output modules, calibrate analog output modules, and return the status of analog output modules.

The Start-up Output Current Configuration command allows you to store the output value of a specified analog output module; this value is used as the start-up current whenever the module is powered up.

## Address

## Output Range

## BaudRate

## Using the 6B Series Command Set

The Configuration command allows you to set the address, output range, baud rate, data format, slew rate, and/or checksum status for an analog output module; normally, the Configuration command is used only when a module is installed.

The Configuration command parameters are described in more detail in the following subsections.

The address for each analog output module is a unique hexadecimal number between 00 and FF. All modules are shipped with address 00. Since no two 6B Series modules or 6B50 boards can have the same address, you must reconfigure the address of each 6B21 analog output module when setting address 00 for configuration and diagnostic purposes.

You can configure the output range of a 6B21 analog output module as either 0 to 20 mA or 4 to 20 mA.

You can configure the baud rate of analog output modules as 300, 600, 1200, 2400, 4800, 9600, 0r 19,200 baud.

Note that not all serial ports support a baud rate of 19,200. Make sure that your system is capable of this speed before configuring a 6B21 analog output module with this baud rate. All 6B Series modules and 6B50 boards in a system must operate at the same baud rate.

## Using the 6B Series Command Set

## Data Format

You can configure a 6B21 analog output module to use data in one of thefollowing data formats:

- ·Engineering Units - The engineering units format presents data in natural units, such as milliamps. Since the total data string length, including digits and decimal point, is fixed at six characters, most computer languages can easily parse this format.

The engineering units format consists of two decimal digits, a decimal point, and three decimal digits; the resolution is 1.5 μA.

For example, if an analog output module is configured for a 0 to 20 mA range and the desired output value is +4.762 mA, the value specified is 04.762.

The analog output modules provide an overrange capability when configured for the engineering units data format. However, keep in mind that only values within the output 22 mA are not guaranteed to be accurate, but are typically linear.

- Percent of Span - The percent of span format presents data as the value of the output signal relative to the span of the output (percent of span).

The percent of span format consists of a "+' or "-" sign, three decimal digits, a decimal point, and two decimal digits. The decimal point is fixed, and the maximum resolution is 0.01% of span (2 μA for the 0 to 20 mA output range and 1.6 μA for the 4 to 20 mA output range).

For example, if an analog output module is configured for a 0 to 20 mA output range and the desired output value is 10 mA, the value specified is +050.00, indicating that the output is at 50% of span.

## Slew Rate

## Using the 6B Series Command Set

when configured for the percent of span data format. However, keep in mind that only values within the output range are fully accurate and linear. Values between 100% and 110% (for the 0 to 20 mA output range) and between 100% and 112.5% (for the 4 to 20 mA output range) are not guaranteed to be accurate, but are typically linear.

- ·Hexadecimal - The hexadecimal format is the ASCII hexadecimal representation of the data. It is compact and provides fast communication, excellent resolution, and easy

Thehexadecimalformatconsistsofa3-characterhexadecimal string, representing a 12-bit binary value. For the 0 to 20 mA output range, the resolution is 0.025% of span or 5 μA; 000 corresponds to 0 mA and FFF corresponds to 20 mA. For the 4 to 20 mA output range, the resolution is 0.025% of span or 4 μA; 000 corresponds to 4 mA and FFF corresponds to 20 mA.

No overrange capability is provided when a module is configured for the hexadecimal data format.

You can configure a 6B21 analog output module with a slew rate. The slew rate is the number of milliamps per second that the output current should rise or fall from the present output current to the desired output current. You can configure the output value to change immediately or at one of the following slew rates:

- ·0.125mA/second
- ·0.250mA/second
- ·0.500mA/second
- 1.0 mA/second
- 2.0 mA/second

## Using the 6B Series Command Set

- ·4.0 mA/second
- 8.0 mA/second
- 16.0 mA/second
- 32.0 mA/second
- 64.0 mA/second
- ·128.0 mA/second

You can configure a 6B21 analog output module to incorporate checksum generation and checking into all commands. A checksum helps you detect errors in commands to the module from the host and responses from the module to the host. It does, however, reduce throughput by adding two characters to thecommandandtwocharacterstotheresponse.

When the checksum feature is enabled, all commands to the module and all responses from the module contain a checksum. The checksum is expressed in a 2-character ASCII hexadecimal format and is transmitted just before the carriage return. The checksum is the modulo-256 sum of all the ASClI values of all the characters in the command preceding the checksum.

If the checksum is missing or incorrect in a command in which the checksum feature is enabled, the module does not respond.

Use the Analog Data Out command to specify an output value to be used by a specified 6B21 analog output module.

## Checksum

Specifying an Analog Output Value

## Calibrating an Analog Output Module

## Returning Status

## Using the 6B Series Command Set

The 6B Series command set provides the following commands for calibrating a 6B21 analog output module:

- Trim Calibration Command
- 4 mA Calibration Command
- ·20mACalibrationCommand

The three calibration commands are used together to calibrate an analog output module; they are generally used only when a module is installed.

The 6B Series command set provides the following commands for returning the status of an analog output module:

- Configuration Status Command - Allows you to read the configuration of a specified analog output module.
- Last Value Readback Command - Returns either the last value sent to a specified analog output module by the Analog Data Out command or the start-up output current.
- ·Current Readback Command - Returns the measured value of the current flowing through the current loop.
- Reset Status Command - Indicates whether a specified analog output module was reset since the last time you executedthiscommand.

## Using the 6B Series Command Set

| Digital I/O Commands | The 6B Series command set provides digital 1/O commands that allow you to configure 6B50 digital 1/O boards, read data from 6B50 digital 1/O boards, write data to 6B50 digital 1/O boards, and return the status of 6B50 digital 1/O boards. |
| - | - |
| Configuring a Digital VOBoard | The Configuration command allows you to set the address, baud rate, and/or checksum status for a 6B50 digital 1/O board. Normally, the Configuration command is used only when a board is installed. The Configuration command parameters are described in more detail in the following subsections. |
| Address | The address for each 6B50 digital 1/O board is a unique hexadecimal number between 00 and FF. All boards are shipped with address O0H. Since no two 6B Series modules or 6B50 boards can have the same address, you must reconfigure the address of each 6B50 digital 1/O board when setting up your 6B Series system. It is recommended that you reserve address OOH for configuration and diagnostic purposes. |
| Baud Rate | You can configure the baud rate of 6B50 digital 1/O boards as 300, 600, 1200, 2400, 4800, 9600, 0r 19,200 baud. Note that not all serial ports support a baud rate of 19,200. Make sure that your system is capable of this speed before configuring a 6B50 board with this baud rate. All 6B modules and boards in a system must operate at the same baud rate. |
| Checksum | You can configure a 6B50 digital 1/O board to incorporate checksum generation and checking into all commands. A checksum helps you detect errors in commands to the board from the host and responses from the board to the host. It does, however, reduce throughput by adding two characters to the command and two characters to the response. |

Reading Data from a Digital 1/0 Board

Writing Data to aDigital /O Board Whenthechecksumfeatureisenabled,all commandsto the board and all responses from the board contain a checksum. The checksum is expressed in a 2-character ASCII hexadecimal format and is transmitted just before the carriage return. The checksum is the modulo-256 sum of all the ASCII values of all the characters in the command preceding the checksum.

If the checksum is missing or incorrect in a command in which the checksum feature is enabled, the board does not respond.

The 6B Series command set provides the following commands for reading data from a 6B50 digital 1/O board:

- Digital Data In Command - Returns the input value from ports A, B, and C on a specified 6B50 digital 1/O board.
- Synchronized Sampling Command - Instructs all 6B11 analog input modules, 6B12 analog input modules, and 6B50 digital 1/O boards to sample their input values immediately and simultaneously and then store these values in a special register.
- ·Read Synchronized Data Command - Returns the value stored by a specified module during the Synchronized Sampling command.

Use the Digital Data Out command to write a specified output value to a port, or a channel within a port, on a specified 6B50 digital 1/O board.

## Using the 6B Series Command Set

## Returning Status

The6B Series command set provides the following commands for returning the status of a 6B50 digital 1/O board:

- Configuration Status Command - Allows you to read the configuration of a specified 6B50 digital 1/O board.
- Reset Status Command - Indicates whether a specified 6B50 digital I/O board was. reset since the last time you executed thiscommand.

4

## Command Reference Guide

This chapter describes the commands included in the 6B Series command set. The commands are listed in alphabetical order and are labeled according to the operation they perform: analog input, analog output, and digital I/O. It is recommended that you refer to Chapter 3 for background information before reading this chapter.

The 6B Series commands are listed in Table 4-1 according to the operation they perform.

NOTE: 6B11HV, 6B12HV, 6B13HV Modules - These modules are identical to the 6B11, 6B12 and 6B13 modules, except for a higher Input-to-Output Isolation rating of 2500 V rms (vs. the "non-HV" rating 0f 1500 V rms). All 6B11, 6B12 and 6B13 information in this manual is applicable to the 6B11HV, 6B12HV and 6B13HV respectively, unless specifically stated otherwise.

Table 4-1.6BSeriesCommands

| Operation | Commands |
| - | - |
| Analog Input | Configuration -- Analog Input Analog Data In Offset Calibration Span Calibration Synchronized Sampling ReadSynchronizedData-Analog ConfigurationStatus Status |
| Analog Output | Configuration - Analog Output Analog Data Out Start-upOutput Current Configuration Trim Calibration 4 mA Calibration 20mA Calibration Configuration Status Current Readback Reset Status |
| Digital 1/O | Configuration - Digital 1/O Digital Data In Digital Data Out Symchronized Sampling Read Synchronized Data -Digital I/O Configuration Status Reset Status |

Notes: In some cases, more than one command use the same command syntax. Make sure that the address you use in a command is correct. If you use the wrong address, the results will be unpredictable.

You must always use uppercase letters in 6B Series commands.

## Analog Data In

6B11,6B12,6B13 Analog Input

PURPOSE

The Analog Data In command returns the input value from the specified analog input module in the currently configured data format.

COMMANDSYNTAX

#AA(Cr)

COMMAND ARGUMENTS

#isthedelimitercharacter.

AA represents the 2-character hexadecimal address of the analog input module whose value you want to return. Values for AA range from 00 to FF.

(cr) represents the 1-character terminating character (carriage return, ODH).

RESPONSESYNTAX

&gt;(data)(cr)

RESPONSE ARGUMENTS

&gt;is the delimiter character.

(data) represents the input value in the configured data format. The configured data format is either engineering units, percent of FSR, twos complement hexadecimal, or ohms. Refer to Analog Input Commands in Chapter 3 for more information.

(cr) represents the 1-character terminating character (carriage return, ODH).

REMARKS

The module does not respond if it detects a syntax error or communication error or if the specified address does not exist.

## Analog Data In

6B11,6B12,6B13 Analog Input

## EXAMPLES

Command:#23(cr)

Response: &gt;+4.7653(cr)

The input value at the module at address 23H is +4.7653 V. (The data format is engineering units.)

Command: #E5(cr)

Response: &gt;FF5D(cr)

The input value at the module at address E5H is FF5D twos complement hexadecimal. (The data format is twos complement.)

Command: #1A(cr)

Response: &gt;+066.66(cr)

The input value at the module at address 1AH is 66.66% of FSR. (The data format is percent of FSR.)

Command: #0588 (cr)

Response: &gt;+3.56719D (cr)

The checksum feature is enabled. The input value at the module at address 05H is +3.5671 V. (The data format is engineering units.) The command checksum (88H) is the sum of the ASCII values of the following characters: #, 0, and 5. The response checksum (9DH) is the sum of the ASCII values of the following characters: &gt;, +, 3, .,5, 6, 7, and 1.

Analog Output

## PURPOSE

The Analog Data Out command specifies the output value used by the specified analog output module.

COMMANDSYNTAX

#AA(data)(cr)

## COMMAND ARGUMENTS

#is the delimiter character.

AA represents the 2-character hexadecimal address of the analog output module whose output value you want to specify. Values for AA range from O0 to FF.

(data) represents the desired output value.The range of values depends on the configured data format (either engineering units, percent of span, or hexadecimal). Refer to Analog Output Commands in Chapter 3 for more information.

(cr) represents the 1-character terminating character (carriage returm, ODH).

## RESPONSE SYNTAX &gt;(Cr)

ifthecommandisvalid.

?AA (cr) if you entered an out-of-range value. (Note that although themodulereturns anerror,it does attempt touseavalue as close to the specified value as possible.)

## RESPONSE ARGUMENTS

&gt; is the delimiter character indicating a valid command.

? is the delimiter character indicating an error.

AA represents the 2-character hexadecimal address of the module.

(cr) represents the 1-character terminating character (carriage return, ODH).

## Analog Data Out

6B21

Analog Output

## REMARKS

## EXAMPLES

The module does not respond if it detects a syntax error or communication error or if the specified address does not exist.

Command: #2120.000(cr)

Response: &gt;(cr)

The output value for the module at address 21H is 20 mA. (The data format is engineering units.)

Command: #09+050.00(cr)

Response: &gt;(cr)

The module at address 09H is configured for a 4 to 20 mA output range and a percent of span data format. (The span of the output range is 16 mA.) The output value is 12 mA or 50% of span (4 mA + (0.50 x 16 mA) = 12 mA).

Command:#347FF(cr)

Response: &gt;(cr)

The module at address 34H is configured for a 0 to 20 mA output range and a hexadecimal data format. (The span of the output range is 20 mA.) The output value is 10 mA (7FFH / FFFH) x 20 mA = 10 mA).

## PURPOSE

The CJC Status command allows you to read the value of the CJC sensor for the specified 6B11 analog input module. The value is returned in degrees C.

COMMANDSYNTAX

$AA3(cr)

## COMMAND ARGUMENTS

$ is the delimiter character.

AA represents the 2-character hexadecimal address of the analog input module whose CJC sensor you want to read. Values for AA range from 00 to FF.

3 indicates the CJC Status command.

(cr) represents the 1-character terminating character (carriage return, ODH).

RESPONSESYNTAX

&gt;(data)(c)

if thecommandis valid.

?AA(cr)

if you entered an invalid parameter or invalid operation.

## RESPONSE ARGUMENTS

&gt; is a delimiter character indicating a valid command.

? is the delimiter character indicating an error.

(data) represents the value of the CJC sensor in °C. The format consists of a "+" or "-" sign, followed by five decimal digits and a decimal point. The decimal point is fixed; the resolution is 0.1°C.

AA represents the 2-character hexadecimal address of the module.

(cr) represents the 1-character terminating character (carriage return, ODH).

REMARKS

The module does not respond if it detects a syntax error or communication error or if the specified address does not exist.

EXAMPLE

Command: $233(cr)

Response: &gt;+0024.9(cr)

The value of the CJC sensor for the module at address 23H is 24.9°C.

## PURPOSE

## Configuration - Analog Input

6B11,6B12,6B13 Analog Input

The Configuration - Analog Input command allows you to set the address, input range, baud rate, data format, checksum status, and/or integration time for an analog input module. The configuration information is stored in nonvolatile memory.

COMMANDSYNTAX

8AANNTTCCFF(Cr)

COMMAND ARGUMENTS

% is the delimiter character.

AA represents the 2-character hexadecimal address of the analog input module you want to configure. Values for AA range from 00 to FF.

NN represents the new hexadecimal address of the module. Values for NN range from 00 to FF.

TT represents the hexadecimal type code. The type code indicates the input range. Table 4-2 lists the type codes for analog input modules.

Table 4-2. Type Codes for Analog Input Modules

| Module | Type Code (TT) | Input Ranges |
| - | - | - |
| 6B11 and 6B11HV | 00 02 04 05 06 OE OF 11 12 251 13 14 | ±15mV ±50mV ±100 mV ±1 V ±20 mA1 TypeJt Type K thermocouple, 0°C to 1000℃ Iype TypeE thermocouple,0°C to 1000°C TypeS thermocouple,500°Cto1750°℃ TypeB thermocouple,500°Cto1800°C |
| 6B12 and 6B12HV | 20 80 09 0A 3 OB OD | ±50 V ±5 V ±1V ±500 mV ±150mV ±20 mA1 |
| 6B13 and 6B13HV | 20 21 22 23 25 2119元 27 25214 29 2A 区： 2B | Platinum, 0°C to 100°C,α = 0.00385 Platinum, 0°C to 600°C,α=0.00385 Platinum, -100°Cto100Ca 0.003916 Platinum,0°Cto100°C,α=0.003916 Platinum,0°Cto200°C,a=0.003916 Platinum, 0°C to 600°C, α =0.003916 Nickel, 0°C to 100°C Copper (10Q @25°C),0°C to 120°℃ Copper(10 Ω@0°C),0°Cto 120°℃ |

iThis input range requires the use of a 50 Q current conversion resistor(AC1381).

## Note

## Configuration - Analog Input

6B11,6B12,6B13 Analog Input

CC represents the hexadecimal baud rate code. Table 4-3 lists the baud rate codes.

Table4-3.BaudRateCodes

| Baud Rate Code (CC) | Baud Rate |
| - | - |
| 01 | 300 baud |
| 02 | 600baud |
| 03 | 1200 baud |
| 04 | 2400baud |
| 05 | 4800 baud |
| 06 | 9600 baud |
| 07 | 19200 baud |

FF is the hexadecimal equivalent of the 8-bit parameter that represents the data format, checksum status, and integration time. The structure of the data format/checksum status/ integration time parameter is shown in Figure 4-1. Note that bits 2 through 5 are not used and must be set to 0.

## Configuration - Analog Input

6B11,6B12, 6B13

## RESPONSESYNTAX

## RESPONSE ARGUMENTS

Figure 4-1. Data Format/Checksum/lntegration Time Parameter

<!-- image -->

Refer to Analog Input Commands in Chapter 3 for more information about configuring data formats, checksums, and integration times for analog input modules.

(cr) represents the 1-character terminating character (carriage return, ODH).

!AA(cr) if the command is valid.

?AA(cr） if you entered an invalid parameter or invalid operation, or if you did not install the configuration jumper before changing the baud rate or checksum.

I is the delimiter character indicating a valid command.

? is the delimiter character indicating an error.

## REMARKS

## Configuration - Analog Input

6B11,6B12, 6B13 Analog Input

AA represents the 2-character hexadecimal address of the module.

(cr) represents the 1-character terminating character (carriage return, ODH).

If you are configuring a module for the first time, AA = 00 and NN equals the new address. If you are reconfiguring a module and changing the address, input range, data format, Or integration time, AA equals the currently configured address and NN equals the current or new address. If you are reconfiguring a module and changing the baud rate or checksum status, you must install the configuration jumper, forcing the module to address 0oH; while the configuration jumper is installed, AA = 00 and NN equals the current or new address.

The module does not respond if it detects a syntax error or communication error or if the specified address does not exist.

EXAMPLES

Command:%2324050600(cr)

Response: !24 (cr)

The 6B Series analog input module at address 23H is configured to a new address of 24H, an input range of ±5 V, a baud rate of 9600, an integration time of 50 ms (60 Hz), engineering units data format, and no checksum checking or generation. The response indicates that the command was accepted and the module was reconfigured.

## Configuration - Analog Input

6B11,6B12,6B13 Analog Input

Command:%2424050500(cr)

Response:?24(cr)

An attempt was made to reconfigure the 6B Series analog input module at address 23H to address 24H with a new baud rate of 4800. The command was not accepted because the configuration jumper was not installed.

Command:%FDFD000502(cr)

Response: ?FD (cr)

An attempt was made to configure the 6B13 analog input module at address FDH to an input range of ±15 mV, a baud rate of 4800, an integration time of 50 ms (60 Hz), twos complement hexadecimal data format, and no checksum checking or generation. The response indicates that the command was not accepted because invalid data was entered (±15 mV is not a valid input range for a 6B13 analog input module).

## PURPOSE

## Configuration - Analog Output

6B21 Analog Output

The Configuration - Analog Output command allows you to set the address, output range, baud rate, data format, slew rate, and/or checksum status for an analog output module. The configuration information is stored in nonvolatile memory.

COMMANDSYNTAX

&amp;AANNTTCCFF(Cr)

COMMAND ARGUMENTS

%is thedelimitercharacter.

AA represents the 2-character hexadecimal address of the analog output module you want to configure. Values for AA range from 00 to FF.

NN represents the new hexadecimal address of the module. Values for NN range from 0o to FF.

TT represents the hexadecimal type code. The type code indicates the output range. Table 4-4 lists the type codes for the 6B21 module.

Table 4-4.TypeCodes for the6B21Module

| Type Code (EE) | Output Range |
| - | - |
| 30 | 0 to 20 mA |
| 31 | 4to20mA |

## Configuration - Analog Output

## Analog Output

CC represents the hexadecimal baud rate code. Table 4-5 lists thebaudratecodes.

Table4-5.BaudRateCodes

| Baud Rate Code (CC) | Baud Rate |
| - | - |
| 01 | 300baud |
| 02 | 600baud |
| 03 | 1200 baud |
| 04 | 2400baud |
| 05 | 4800 baud |
| 06 | 9600baud |
| 20 | 19200baud |

FF is the hexadecimal equivalent of the 8-bit parameter that represents the data format, slew rate, and checksum status. The structure of the data format/slew rate/checksum parameter is shown in Figure 4-2. Note that bit 7 is not used and must be set to 0.

## Configuration - Analog Output

6B21 Analog Output

Figure4-2.DataFormat/SlewRate/ChecksumParameter

<!-- image -->

Refer to Analog Output Commands in Chapter 3 for more information about configuring data formats, slew rates, and checksums for analog output modules.

RESPONSESYNTAX

!AA(cr）ifthecommandisvalid.

?AA(cr）ifyou entered an invalid parameter or invalid operation,or ifyoudidnotinstall theconfigurationjumperbefore changingthebaudrateorchecksum.

## Configuration - Analog Output

6B21

Analog Output

## RESPONSE ARGUMENTS

## REMARKS

## EXAMPLE

! is the delimiter character indicating a valid command.

? is the delimiter character indicating an error.

AA represents the 2-character hexadecimal address of the module.

(cr) represents the 1-character terminating character (carriage return, ODH).

If you are configuring a moduie for the first time, AA = 00 and NN equals the new address. If you are reconfiguring a module and changing the address, output range, data format, or slew rate, AA equals the currently configured address and NN equals the current or new address. If you are reconfiguring a module'and changing the baud rate or checksum status, you must install the configuration jumper, forcing the module to address 0oH; while the configuration jumper is installed, AA = 00 and NN equals the current or new address.

The module does not respond if it detects a syntax error or communication error or if the specified address does not exist.

Command:%0015310610(cr)

Response:

:!15(cr)

The 6B21 analog output module at address 00H is configured to a new address of 15H, an output range of 4 to 20 mA, a baud rate of 9600, engineering units data format, a slew rate of 1 mA per second, and no checksum checking or generation.

## PURPOSE

## Configuration - Digital I/O

6B50 Digital 1/0

The Configuration - Digital 1/O command allows you to set the address, baud rate, and/or checksum status for a 6B50 digital 1/O board. The configuration information is stored in nonvolatile memory.

COMMANDSYNTAX

8AANNTTCCFF(Cr)

## COMMAND ARGUMENTS

%is the delimiter character.

AA represents the 2-character hexadecimal address of the 6B50 board you want to configure. Values for AA range from 00 to FF.

NN represents the new hexadecimal address of the board. Values for NN range from 00 to FF.

TT represents the hexadecimal type code. For a 6B50 digital 1/O board, TT must equal 40H.

CC represents the hexadecimal baud rate code. Table 4-6 lists the baud rate codes.

Table 4-6. Baud Rate Codes

| Baud Rate Code (CC) | Baud Rate |
| - | - |
| 01 | 300 baud |
| 02 | 600baud |
| 03 | 1200 baud |
| 04 | 2400baud |
| 05 | 4800 baud |
| 06 | 9600 baud |
| 07 | 19200 baud |

FF is the hexadecimal equivalent of the 8-bit parameter that represents the checksum status. The structure of the checksum parameter is shown in Figure 4-3. Note that bits 0 through 5 and bit 7 are not used and must be set to 0.

Figure4-3.ChecksumParameter

<!-- image -->

(cr) represents the 1-character terminating character (carriage return, ODH).

RESPONSESYNTAX !AA(cr）if the command is valid.

?AA(cr）if you entered an invalid parameter or invalid operation,or if you did not install the configuration jumper in position ABbeforechangingthebaudrateorchecksum.

## RESPONSE ARGUMENTS

## REMARKS

! is the delimiter character indicating a valid command.

? is the delimiter character indicating an error.

AA represents the 2-character hexadecimal address of the board.

(cr) represents the 1-character terminating character (carriage return, ODH).

If you are configuring a board for the first time, AA = 00 and NN equals the new address. If you are reconfiguring a board and changing the address, AA equals the currently configured address and NN equals the current or new address. If you are reconfiguring a board and changing the baud rate or checksum status, you must install the configuration jumper in position AB, forcing the module to address 0oH; while the configuration jumper is installed in position AB, AA = 00 and NN equals the current or new address.

The 6B50 board does not respond if it detects a syntax error or communication error or if the specified address does not exist.

## EXAMPLE

Command:%0003400540(cr)

Response: !03(cr)

The 6B50 digital 1/O board configured for address 03H is reconfigured to a baud rate of 4800 with checksum checking and generation enabled. Although you already configured the board for address 03H, when you install the configuration jumper in position AB to change the baud rate and/or checksum status, the address of the board automatically becomes 00H.

## Configuration Status

6B11,6B12,6B13,6B21,6B50 Analog Input, Analog Output, Digital I/O

PURPOSE

The Configuration Status command allows you to read the configuration of the specified analog input module, analog output module, or 6B50 digital 1/O board.

COMMAND SYNTAX

$AA2(cr)

COMMAND ARGUMENTS

$is the delimiter character.

AA represents the 2-character hexadecimal address of the module or board whose configuration you want to read. Values for AA range from 00 to FF.

2 indicates the Configuration Status command.

(cr) represents the 1-character terminating character (carriage return, ODH).

RESPONSESYNTAX

!AATTCCFF(cr)

RESPONSE ARGUMENTS

! is a delimiter character.

AA represents the 2-character hexadecimal address of the module.

TT represents the type code. Table 4-7 lists the meanings of the type codes for 6B Series modules and boards.

## Configuration Status

6B11,6B12,6B13,6B21,6B50 Analog Input, Analog Output, Digital I/O

## Table 4-7.Type Codes for 6B Series Modules and Boards

| Module/ Board | Type Code (LL) | Input/Output Range |
| - | - | - |
| 6B11 and 6B11HV | 00 | ±15 mV |
| 6B11 and 6B11HV | 01 |  |
| 6B11 and 6B11HV | 02 | ±100 mV |
| 6B11 and 6B11HV |  | ±500mV |
| 6B11 and 6B11HV | 04 | ±1V |
| 6B11 and 6B11HV | 05 ￥ | ±5V |
| 6B11 and 6B11HV | 06 | ±20mA |
| 6B11 and 6B11HV | 1OE | TypeJ thermocouple,0°Cto760°C |
| 6B11 and 6B11HV | OF | Type K thermocouple, 0°C to 1000°℃ |
| 6B11 and 6B11HV | 1042 | TypeTthermocouple,-100°Cto400°C |
| 6B11 and 6B11HV | 11 | Type E thermocouple,0°C to 1000°C |
| 6B11 and 6B11HV | 6"" 12 | Type R thermocouple,500Cto 1750°C |
| 6B11 and 6B11HV | 13 | Type S thermocouple, 500°C to 1750°℃ |
| 6B11 and 6B11HV |  | TypeBthermocouple,500Cto1800C |
| 6B12 and 6B12HV | 20 | ±50V |
| 6B12 and 6B12HV | 08 |  |
| 6B12 and 6B12HV | 09 | ±5V |
| 6B12 and 6B12HV |  | ±1V |
| 6B12 and 6B12HV | OB | ±500 mV |
| 6B12 and 6B12HV | OC | ±150 mV |
| 6B12 and 6B12HV | OD | ±20 mA |

## Configuration Status

6B11,6B12,6B13,6B21,6B50 Analog Input, Analog Output, Digital I/O

Table 4-7. Type Codes for 6B Series Modules and Boards (Cont.)

| Module/ Board | Type Code (LE) | InputOutputRange |
| - | - | - |
| 6B13 and | 20 | Platinum, -100°C to 100°C,α =0.00385 |
|  | 100 21 Platinum,0°Cto100°C,α=0.00385 | 100 21 Platinum,0°Cto100°C,α=0.00385 |
| 6B13HV | 22 | Platinum, 0°C to 200°C, α = 0.00385 |
|  | 23 Platinum,0°Cto.600°C,a=0.00385 | 23 Platinum,0°Cto.600°C,a=0.00385 |
|  | 24 | Platinum,-100°C to 100°C,α = 0.003916 |
|  | 25 Platinum,0°Cto100°C,α=0.003916 | 25 Platinum,0°Cto100°C,α=0.003916 |
|  | 26 | Platinum,0°C to 200°C, α =0.003916 |
|  | Platinum0°Cto600°C,α=0.003916 | Platinum0°Cto600°C,α=0.003916 |
|  | 28 | Nickel,-80°C to100°C |
|  | 29 Nickel0Cto10001? | 29 Nickel0Cto10001? |
|  | 2A | Copper (10 Ω2 @ 25°C), 0°℃ to 120°℃ |
|  | 2B Copper (10 Q @0C), 0°C to 120°℃ | 2B Copper (10 Q @0C), 0°C to 120°℃ |
| 6B21 | 30 | 0to20mA |
|  | 32 4to20mA1 | 32 4to20mA1 |
| 6B50 | 40 | N/A |

REMARKS

## Configuration Status

6B11,6B12,6B13,6B21,6B50 Analog Input, Analog Output, Digital I/O

CC represents the baud rate code. Table 4-8 lists the meanings of the baud rate codes for 6B Series modules and boards.

Table 4-8.BaudRateCodes

| Baud Rate Code (CC) | Baud Rate |
| - | - |
| 01 | 300baud |
| 02 | 600baud |
| 03 | 1200 baud |
| 04 | 2400 baud |
| 05 | 4800 baud |
| 06 | 9600 baud |
| 20 | 19200baud |

FF is the hexadecimal equivalent of the 8-bit parameter that represents additional attributes of the module or board, such as data format, integration time, slew rate, and checksum status. Refer to the appropriate Configuration command for more information on the meaning of this parameter.

(cr) represents the 1-character terminating character (carriage return, ODH).

The module does not respond if it detects a syntax error or communication error or if the specified address does not exist.

## Configuration Status

6B11,6B12,6B13,6B21,6B50 Analog Input, Analog Output, Digital I/O

EXAMPLES

Command: $232(cr)

Response: !23050600 (cr)

The 6B Series analog input module at address 23H is configured for an input range of ±5 V, a baud rate of 9600, an integration time of 50 ms (60 HZ), engineering units data format, and no checksum checking or generation.

Command: $012(cr)

Response: !01300614(cr)

The 6B21 analog output module at address 01H is configured with a 0 to 20 mA output range, a 9600 baud rate, engineering units data format, a slew rate of 2 mA per second, and no checksum checking or generation.

Command: $022(cr)

Response: !02400600(cr)

The 6B50 digital 1/O board at address 02H is configured with a 9600 baud rate and no checksum checking or generation.

## Current Readback

6B21 Analog Output

## PURPOSE

The Current Readback command directs a specified 6B Series analog output module to measure the current flowing through its current loop and to return the output value. Note that the value returned is a rough measurement and may not be the precise value.

COMMANDSYNTAX

$AA8(cr)

## COMMAND ARGUMENTS

$is adelimitercharacter.

AA represents the 2-character hexadecimal address of the analog output module whose current you want to measure. Values for AA range from O0 to FF.

8indicatestheCurrentReadbackcommand.

(cr) represents the 1-character terminating character (carriage return, 0DH).

RESPONSESYNTAX

!AA(data)(cr)

if the command is valid.

?AA(cr)

if you entered an invalid parameter or invalid operation.

## RESPONSE ARGUMENTS

!is a delimiter character.

? is the delimiter character indicating an error.

AA represents the 2-character hexadecimal address of the module.

## Current Readback 6B21 Analog Output

(data) represents the actual value of the current flowing through the current loop in the configured data format. The configured data format is either engineering units, percent of span, or hexadecimal. Refer to Analog Output Commands in Chapter 3 for more information.

(cr) represents the 1-character terminating character (carriage return, ODH).

The module does not respond if it detects a syntax error or communication error or if the specified address does not exist.

REMARKS

EXAMPLE

Command: $058(cr)

Response: !0519.387(cr)

The value of the current flowing through the current loop of the analog output module at address 05H is approximately 19.387 mA.

PURPOSE

The Digital Data In command returns the input value from ports A, B, and C on a specified 6B50 board.

COMMANDSYNTAX

$AA6(cr)

## COMMAND ARGUMENTS

$is the delimiter character.

AA represents the 2-character hexadecimal address of the 6B50 board whose values you want to return. Values for AA range from 00 to FF.

6 indicates the Digital Data In command.

(cr) represents the 1-character terminating character (carriage return, ODH).

RESPONSESYNTAX

!(dataA)(dataB)(dataC)(cr）ifthe command is valid.

?AA(cr)

if youenteredan invalid parameter orinvalidoperation.

## RESPONSE ARGUMENTS

! is the delimiter character indicating a valid command.

? is the delimiter character indicating an error.

AA represents the 2-character hexadecimal address of the board.

(dataA) represents the 2-character hexadecimal input value read from port A.

(dataB) represents the 2-character hexadecimal input value read from port B.

## Digital Data In 6B50 Digital I/O

|  | (dataC)represents the 2-character hexadecimal input value read from port C. (cr) represents the 1-character terminating character (carriage return,ODH). |
| - | - |
| REMARKS | Eachbitinthe2-characterhexadecimalvaluereturned represents the value of a channel in the port, where bit 0 corresponds to channel 0, bit 1 corresponds to channel 1, and so on. A value of 1 indicates that the voltage at the channel is low; a value of O indicates that the voltage at the channel is high. For example, if (dataA) = 24 (00100100), the voltage at channels 2 and 5 is low and the voltage at channels 0, 1, 3, 4, 6, and 7 is high. |
|  | If an external device is attached to a channel, make sure that the on-board output signal is OFF before you attempt to execute a Digital Data In command. If you don't, the results will be unpredictable. To turn the on-board output signal OFF, if necessary, execute a Digital Data Out command with an output value of 0. |
|  | If an external device is attached to a channel, the value returned represents the state of the external device. If no external device is attached to a channel, the value returned represents the last output value you wrote to the channel. |
|  | The board does not respond if it detects a syntax error or communication error or if the specified address does not exist. |

## EXAMPLE

Command:$336(cr)

Response:!05F000 (cr)

The input value of Port A on the 6B50 digital 1/O board at address 33H is 05H (00000101), meaning that the voltage at channels 0 and 2 is low and the voltage at channels 1,3, 4, 5, 6, and 7 is high. The input value of Port B is F0H (11110000), meaning that the voltage at channels 4, 5, 6, and 7 is low and the voltage at channels 0, 1, 2, and 3 is high. The input value at Port C is 00H, meaning that the voltage at all channels is high.

Digital Data Out 6B50 Digital I/O

PURPOSE

The Digital Data Out command writes a specified output value to a port, or a channel within a port, on a specified 6B50 board.

COMMANDSYNTAX

#AABB(data)(cr)

COMMAND ARGUMENTS

#is the delimiter character.

AA represents the 2-character hexadecimal address of the 6B50 board whose port you want to write to. Values for AA range from 00 to FF.

BB represents the port, or the channel within the port, to write to. To write an entire byte to an output port, the first character of BB is O, and the second character of BB is the appropriate port (A, B, or C). To write one bit to a single output channel, the first character of BB is the appropriate port, and the second character of BB is the appropriate channel within the port.

(data) represents the data to write in 2-character hexadecimal format. Each bit represents the value to write to a specific channel in the port, where bit 0 corresponds to channel0, bit 1 corresponds to channel 1, and so on. A value of 1 indicates that the output is low; a value of 0 indicates that the output is high. If you are writing an entire byte to an output port, values for (data) range from 00 to FF. If you are writing one bit to a single output channel, values for (data) are either 00 or 01.

(cr) represents the 1-character terminating character (carriage return, ODH).

RESPONSESYNTAX

(&gt;(cr) ifthecommandisvalid.

?AA(cr) if you entered an invalid parameter.

## RESPONSE ARGUMENTS

## REMARKS

EXAMPLES

&gt; is the delimiter character indicating a valid command.

? is the delimiter character indicating an error.

AA represents the 2-character hexadecimal address of the module.

(cr) represents the 1-character terminating character (carriage return, ODH).

You can execute the Digital Data Out command for only one port at a time. To write the same value to all three ports, you must execute the command three times.

The board does not respond if it detects a syntax error or communication error or if the specified address does not exist.

Command: #140B05(cr)

Response: &gt;(cr)

An output value of 05H (00000101) is sent to Port B on the 6B50 digital 1/O board at address 14H. The voltage at channels 0 and 2 is forced low and the voltage at channels 1, 3, 4, 5, 6, and 7 is forced high.

Command: #15A701(cr)

Response: &gt;(cr)

An output value of 1 is sent to Port A, channel 7, on the 6B50 digital 1/O board at address 15H. The voltage at that channel is forced low.

## 4 mA Calibration

## 6B21 Analog Output

## PURPOSE

When calibrating a 6B21 analog output module, the 4 mA Calibration command indicates that the output current is exactly 4 mA. The 4 mA Calibration command is one of three commands you use to calibrate a 6B21 analog output module; you must also execute the Trim Calibration command and the 20 mA Calibration command.

COMMANDSYNTAX

$AAO (cr)

## COMMAND ARGUMENTS

$ is a delimiter character.

AA represents the 2-character hexadecimal address of the analog output module you want to calibrate. Values for AA range from 00 to FF.

0 indicates the 4 mA Calibration command.

(cr) represents the 1-character terminating character (carriage return, ODH).

## RESPONSESYNTAX

!AA(cr）ifthecommandisvalid.

?AA(cr）if you entered an invalid parameter or invalid operation.

## RESPONSE ARGUMENTS

! is the delimiter character indicating a valid command.

? is the delimiter character indicating an error.

AA represents the 2-character hexadecimal address of the module.

(cr) represents the 1-character terminating character (carriage return, 0DH).

## REMARKS

Itis assumedthateither amilliammeter oraresistor and voltmeter is connected to the module's outputs both before and during the execution of this command. Refer to Appendix C for more information on the procedures to follow when performing an analog output module calibration.

The module does not respond if it detects a syntax error or communication error or if the specified address does not exist.

## Last Value Readback

6B21 Analog Output

## PURPOSE

The Last Value Readback command returns the last output value sent to the specified module by the Analog Data Out command; refer to the Analog Data Out Command for more information. If the 6B21 module was just powered up or reset, the Last Value Readback command returns the start-up output value; refer to the Start-up Output Current Configuration commandformoreinformation.

COMMANDSYNTAX

$AA6(cr)

## COMMAND ARGUMENTS

$is adelimiter character.

AA represents the 2-character hexadecimal address of the analog output module whose value you want to return. Values forAArangefrom 00 toFF.

6 indicates the Last Value Readback command.

(cr) represents the 1-character terminating character (carriage return, ODH).

RESPONSESYNTAX

!AA(data)(cr)

## RESPONSE ARGUMENTS

! is a delimiter character.

AA represents the 2-character hexadecimal address of the module.

(data) represents the output value in the configured data format. The configured data format is either engineering units, percent of span, or hexadecimal. Refer to Analog Output Commands in Chapter 3 for more information.

## Last Value Readback

6B21 Analog Output

(cr) represents the 1-character terminating character (carriage return, ODH).

REMARKS

The module does not respond if it detects a syntax error or communication error or if the specified address does not exist.

EXAMPLE

Command: $056(cr)

Response:!0520.000(cr)

The last output value sent to the analog output module at address 05H was 20 mA. (The data format is engineering units.)

## Offset Calibration

## 6B13 Analog Input

## PURPOSE

The Offset Calibration command allows you to calibrate a 6B13 analog input module to correct for offset errors.

COMMANDSYNTAX

$AA1(cr)

## COMMAND ARGUMENTS

$ is the delimiter character.

AA represents the 2-character hexadecimal address of the analog input module you want to calibrate. Values for AA range from 00 to FF.

1 indicates the Offset Calibration command.

(cr) represents the 1-character terminating character (carriage return, ODH).

RESPONSESYNTAX

!AA(cr）ifthecommand is valid.

?AA(cr）if you entered an invalid parameter or invalid operation.

## RESPONSE ARGUMENTS

! is the delimiter character indicating a valid command.

? is the delimiter character indicating an error.

AArepresents the 2-character hexadecimal address of the module.

(cr) represents the 1-character terminating character (carriage return, ODH).

## REMARKS

## Offset Calibration

6B13 Analog Input

Use the Span Calibration command to correct for gain errors. Refer to Appendix C for more information on the procedures to follow when performing an analog input module calibration.

The module does not respond if it detects a syntax error or communication error or if the specified address does not exist.

## Read Synchronized Data -- Analog Input

6B11,6B12 Analog Input

PURPOSE

The Read Synchronized Data - Analog Input command returns the value stored by the specified 6B11 or 6B12 analog input module during the last Synchronized Sampling command.

COMMANDSYNTAX

$AA4(cr)

## COMMAND ARGUMENTS

$is the delimiter character.

AA represents the 2-character hexadecimal address of the analog input module whose value you want to return. Values for AA range from 00 to FF.

4 indicates the Read Synchronized Data - Analog Input command.

(cr) represents the 1-character terminating character (carriage return, ODH).

RESPONSESYNTAX

!AA(status) (data)(cr) if the command is valid.

?AA(cr)

if you entered an invalid parameter or invalidoperation,if themodulehasnot receivedaSynchronizedSampling command since the last power-up,if the conversions arenotyet complete,or if the specified module does not support the Synchronized Sampling command.

## RESPONSE ARGUMENTS

! is the delimiter character indicating a valid command.

? is the delimiter character indicating an error.

AA represents the 2-characterhexadecimal address of the module.

## REMARKS

## Read Synchronized Data - Analog Input

6B11,6B12 Analog Input

(status) represents the 1-character value indicating whether the data sampled by the module during the last Synchronized Sampling command was returned previously. If (status) = 1, the data from the last Synchronized Sampling command is being returnedforthefirsttime.If(status)=O,themodulereturned data from the last Synchronized Sampling command at least once before.

(data) represents the value stored by the specified module during the last Synchronized Sampling command. The module returns the value in the configured data format. The configured data format is either engineering units, percent of FSR, twos complement hexadecimal, or ohms. Refer to Analog Input Commands in Chapter 3 for more information on data formats.

(cr) represents the 1-character terminating character (carriage return, ODH).

Because of the time required to perform the conversions and normalize the data, it is recommended that you wait a minimum of 70 ms between executing the Synchronized Sampling command and executing the Read Synchronized Data - Analog Input command. If you execute the Read Synchronized Data - Analog Input command before the conversions are complete, the software returns an error.

The module does not respond if it detects a communication error, if the command is invalid, or if the specified address does not exist.

## Read Synchronized Data - Analog Input

6B11,6B12 Analog Input

## EXAMPLES

Command: $054(cr)

Response: !051+48.347(cr)

You waited at least 70 ms after executing a Synchronized Sampling command to all appropriate modules and boards in the 6B Series system. The input value stored by the analog input module at address05H duringthelast Synchronized Sampling command was +48.347 V. (The data format is engineering units.) This is the first time the data has been returned.

Command: $054(cr)

Response: !050+48.347(cr)

You waited at least 70 ms after executing a Synchronized Sampling command to all appropriate modules and boards in the 6B Series system. The input value stored by the analog input module at address 05H during thelast Synchronized Sampling command was +48.347 V. (The data format is engineering units.) The module returned this data at least once before; this may indicate that a subsequent Synchronized Sampling command was not received by the module.

## Read Synchronized Data - Digital I/O

6B50 Digital 1/O

## PURPOSE

The Read Synchronized Data - Digital I/O command returns the value stored by the specified 6B50 digital 1/O board during the last Synchronized Sampling command.

COMMANDSYNTAX

$AA4(cr)

## COMMAND ARGUMENTS

$ is the delimiter character.

AA represents the 2-character hexadecimal address of the 6B50 board whose values you want to read. Values for AA range from 00 to FF.

4 indicates the Read Synchronized Data - Digital I/O command.

(cr) represents the 1-character terminating character (carriage return, ODH).

RESPONSESYNTAX

！(status)(dataA)(dataB)(dataC)(cr) ifthe commandis valid.

?AA(cr）ifyouenteredaninvalidparameterorinvalidoperation,if the board did not receive a Synchronized Sampling command since the last power-up, if the conversions are not complete,orif thespecifiedboarddoesnotsupportthe Synchronized Sampling command.

## RESPONSE ARGUMENTS

! is the delimiter character indicating a valid command.

? is the delimiter character indicating an error.

AA represents the 2-character hexadecimal address of the board.

## Read Synchronized Data - Digital I/O 6B50 Digital I/O

(status)represents the1-character value indicating whether the data stored by the 6B50 digital 1/O board during the last Synchronized Sampling command was returned previously. If (status) = 1, the data from the last Synchronized Sampling command is being returned for the first time . If (status) = 0, the board returned data from the last Synchronized Sampling command at least once before.

(dataA) represents the 2-character hexadecimal input value read from port A.

(dataB) represents the 2-character hexadecimal input value read from port B.

(dataC) represents the 2-character hexadecimal input value read from port C.

(cr) represents the 1-character terminating character (carriage return, ODH).

Because of the time required to perform the conversions and normalize the data, it is recommended that you wait a minimum of 1 ms between executing the Synchronized Sampling command and executing the Read Synchronized Data - Digital 1/O command. If you execute the Read Synchronized Data - Digital 1/O command before the conversions are complete, the software returns an error.

Each bit in the 2-character hexadecimal value returned represents the value of a channel in the port, where bit 0 corresponds to channel 0, bit 1 corresponds to channel 1, and so on. A value of 1 indicates that the voltage at the channel is low; a value of O indicates that the voltage at the channel is high. For example, if (dataA) = 24 (00100100), the voltage at channels 2 and 5 is low and the voltage at channels 0, 1, 3, 4, 6, and 7 is high.

## REMARKS

## Read Synchronized Data - Digital I/O

6B50

If an external device is attached to a channel, the value returned represents the state of the external device. If no external device is attached to a channel, the value returned represents the last output value that you wrote to the channel.

The module does not respond if it detects a communication error, if the command is invalid, or if the specified address does not exist.

EXAMPLES

Command: $054(cr)

Response: !105F000 (cr)

You waited at least 1 ms after executing a Synchronized Sampling command to all appropriate modules and boards in the 6B Series system. The input value stored by the 6B50 digital 1/O board at address 05H during the last Synchronized Sampling command was 05H (00000101) for Port A, F0H (11110000)for Port B,and 00H forPort C.This is the first time the data hasbeen returned.

Command: $054(cr)

Response: !005F000 (cr)

You waited at least 1 ms after executing a Synchronized Sampling command to all appropriate modules and boards in the 6B Series system. The input value stored by the 6B50 digital 1/O board at address 05H during the last Synchronized Sampling command was 05H (00000101) for Port A, F0H (11110000) for Port B, and 00H for Port C. The module returmed this data at least once before; this may indicate that a subsequent Synchronized Sampling command was not received by the module.

## Reset Status

6B21,6B50

Analog Output, Digital I/O

## PURPOSE

The Reset Status command returns a bit indicating whether the specified analog output module or 6B50 digital 1/O board was reset after you last executed this command.

COMMAND SYNTAX

$AA5(cr)

## COMMAND ARGUMENTS

$is a delimiter character.

AA represents the 2-character hexadecimal addressof the module or board you are checking. Values for AA range from 00 to FF.

5 indicates the Reset Status command.

(cr) represents the 1-character terminating character (carriage return, ODH).

RESPONSESYNTAX

!AAS(cr) if the command is valid.

?AA(cr)

if you entered aninvalidparameter orinvalidoperation.

## RESPONSE ARGUMENTS

!is a delimiter character.

? is the delimiter character indicating an error.

AA represents the 2-character hexadecimal address of the module or board.

S represents the reset status of the module or board. If S = 1, the module or board was reset after you last executed this command; if S = 0, the module or board was not reset after you lastexecuted thiscommand.

REMARKS

EXAMPLES

(cr) represents the 1-character terminating character (carriage return, ODH).

The module or board does not respond if it detects a syntax error or communication error or if the specified address does not exist.

Command: $155(cr)

Response: !151(cr)

The 6B50 digital 1/O board at address 15H was reset or powered up after you last executed a Reset Status command. If you execute the command again without resetting the board, the response will be as follows:

!150(cr)

## Span Calibration

6B11, 6B12, 6B13 Analog Input

## PURPOSE

The Span Calibration command allows you to calibrate the specified analog input module to correct for gain errors.

COMMANDSYNTAX

$AAO (cr)

## COMMAND ARGUMENTS

$is the delimiter character.

AA represents the 2-character hexadecimal address of the analog input module you want to calibrate. Values for AA range from 00 to FF.

0 indicates the Span Calibration command.

(cr) represents the 1-character terminating character (carriage return, ODH).

RESPONSESYNTAX

!AA(cr)ifthecommandisvalid.

?AA(cr）if you entered an invalid parameter or invalid operation.

## RESPONSE ARGUMENTS

! is the delimiter character indicating a valid command.

? is the delimiter character indicating an error.

AA represents the 2-character hexadecimal address of the module.

(cr) represents the 1-character terminating character (carriage return, ODH).

## REMARKS

## Span Calibration

6B11,6B12, 6B13 Analog Input

The Span Calibration command performs an electronic nonvolatile calibration of the input range of a specified module. The module is calibrated to the input range for which it is configured; therefore, it is assumed that the proper calibration signal is connected to the module's inputs both before and during the execution of the Span Calibration command. Refer to Appendix C for more information on the procedures to follow when performing an analog input module calibration.

For the 6B13 analog input module, use the Offset Calibration commandtocorrectforoffseterrors.

The module does not respond if it detects a syntax error or communication error or if the specified address does not exist.

## Start-up Output Current Configuration

6B21

Analog Output

## PURPOSE

TheStart-up Output Current Configuration command allows you to store the present value of the output current of the specified analog output module in the module's nonvolatile memory. The moduie uses this value as the default start-up brownout condition occurs.

COMMANDSYNTAX

$AA4(cr)

## COMMAND ARGUMENTS

$ is the delimiter character.

AA represents the 2-character hexadecimal address of the analog output module whose output current you want to store. Values for AA range from 0o to FF.

4 indicates the Start-up Output Current Configuration command.

(cr) represents the 1-character terminating character (carriage return, ODH).

RESPONSESYNTAX

!AA(cr)if the command is valid.

## RESPONSE ARGUMENTS

! is the delimiter character indicating a valid command.

AA represents the 2-character hexadecimal address of the module.

(cr) represents the 1-character terminating character (carriage returm, ODH).

## Start-up Output Current Configuration

6B21 Analog Output

REMARKS

The module does not respond if it detects a symtax error or communication error or if the specified address does not exist.

EXAMPLE

Command: $034(cr)

Response: !03(cr)

The present output value of the 6B21 analog output module at address 03H is 6.5 mA. This command stores this 6.5 mA value in memory. Whenever the module is reset or powered up, the output value is set to 6.5 mA.

## Synchronized Sampling

6B11,6B12,6B50 Analog Input, Digital I/O

## PURPOSE

The Synchronized Sampling command instructs all 6B11 analog input modules, 6B12 analog input modules, and 6B50 digital 1/O boards in the 6B Series system to sample their input values immediately and simultaneously.Each6B11 and6B12module and each 6B50 board stores the data in a separate register in the module's or board's memory and then resumes normal operation. You can return the data later by executing the Read Synchronized Data - Analog Input command or the Read Synchronized Data - Digital 1/O command.

## COMMAND SYNTAX #**

## COMMAND ARGUMENTS

#is thedelimiter character.

** indicates the Synchronized Sampling command.

A carriage return is not required.

Do not use checksum characters, even if the checksum feature is enabled.

The 6B11 and 6B12 modules and the 6B50 digital 1/O board do not respond to the Synchronized Sampling command. You must execute the Read Synchronized Data - Analog Input command or the Read Synchronized Data - Digital 1/O command after you execute the Synchronized Sampling command to retrieve the data. Refer to the appropriate Read Synchronized Data command for more information.

The 6B11 and 6B12 analog input modules require a maximum of 70 ms to perform conversions and normalize the data. Therefore, you should not execute any additional commands on a 6B11 or 6B12 module until at least 70 ms have elapsed. If you execute another command too soon, the software returns an error.

REMARKS

## Synchronized Sampling

6B11,6B12,6B50 Analog Input, Digital I/O

The 6B50 digital 1/O board requires a maximum of 1 ms to perform conversions and normalize the data. Therefore, you should not execute any additional commands on a 6B50 board until at least 1 ms has elapsed. If you execute another command too soon, the software returns an error.

## Trim Calibration

## 6B21

Analog Output

## PURPOSE

When calibrating a 6B21 analog output module, the Trim Calibration command adjusts the output current. The Trim Calibration command.is one of three commands you use to calibrate a 6B21 analog output module; you must also execute the 4 mA Calibration command and the 20 mA Calibration command.

## COMMANDSYNTAX

$AA3(number of counts)(cr)

## COMMAND ARGUMENTS

$is a delimiter character.

AA represents the 2-character hexadecimal address of the analog output module you want to calibrate. Values for AA range from 00 to FF.

3 indicates the Trim Calibration command.

(number of counts) is the 2-character twos complement hexadecimal value representing the number of counts to increase or decrease the output current. Each count is equal to approximately 1.5 μA. Values range from 00 to FF, where 00 represents 0 counts, 7F represents +127 counts, 80 represents -128 counts, and FF represents -1 counts. A negative number decreases the output current by the specified number of counts; a positive number increases the output current by the specified number of counts.

(cr) represents the 1-character terminating character (carriage retum, ODH).

## RESPONSE SYNTAX!AA(Cr)

## RESPONSE ARGUMENTS

! is the delimiter character indicating a valid command.

AA represents the 2-character hexadecimal address of the module.

(cr) represents the 1-character terminating character (carriage return, ODH).

## REMARKS

It is assumed that either a milliammeter or a resistor and voltmeter is connected to the module's outputs both before and during the execution of this command. Refer to Appendix C for more information on the procedures to follow when performing an analog output module calibration.

The module does not respond if it detects a syntax error or communication error or if the specified address does not exist.

## EXAMPLE

Command: $03332(cr)

Response: !03(cr)

This command increases the present output value of the analog output module at address 03H by 50 counts (about 75 μA).

## 20 mA Calibration 6B21 Analog Output

## PURPOSE

When calibrating a 6B21 analog output module, the 20 mA Calibration command indicates that the output current is exactly 20 mA. The 20 mA Calibration command is one of three commands you use to calibrate a 6B21 analog output module; you must also execute the 4 mA Calibration command and the Trim Calibration command.

COMMANDSYNTAX

$AAl(cr)

## COMMAND ARGUMENTS

$ is a delimiter character.

AA represents the 2-character hexadecimal address of the analog output module you want to calibrate. Values for AA range from 00 to FF.

1 indicates the 20 mA Calibration command.

(cr) represents the 1-character terminating character (carriage return, ODH).

## RESPONSESYNTAX

!AA(cr)ifthecommandisvalid.

?AA (cr） if you entered an invalid parameter or invalid operation.

## RESPONSE ARGUMENTS

! is the delimiter character indicating a valid command.

? is the delimiter character indicating an error.

AA represents the 2-character hexadecimal address of the module.

(cr) represents the 1-character terminating character (carriage return, ODH).

## REMARKS

## 20 mA Calibration

6B21 Analog Output

Itisassumedthateitheramilliammeteroraresistorand voltmeter is connected to the module's outputs both before and during the execution of this command. Refer to Appendix C for more information on the procedures to follow when performing an analog output module calibration.

The module does not respond if it detects a syntax error or communication error or if the specified address does not exist.

## 5

## Technical Reference

This chapter provides a technical description of the 6B Series modules, the 6B50 digital 1/O board, the communication and networking capabilities of a 6B Series system, and the synchronized sampling of data from all 6B11 analog input modules, 6B12 analog input modules, and 6B50 digital 1/O boards in the system. It also includes the specifications of 6B Series modules and the 6B50 digital 1/O board.

The 6B Series modules offer signal conditioning, galvanic transformer-based isolation, scaling, analog-to-digital (A/D) or digital-to-analog (D /A) conversion, and digital communication. The embedded microcontroller provides ranging, autocalibration, linearization and compensation for internal sources of error, including ambient temperature changes. 1500 V rms (2500 V rms for "HV" models) isolation for both signal and power eliminates ground loops, guards against transients, prevents common mode voltage (CMV) problems and ensures channel-to-channel input isolation.

6B Series modules are designed to meet the IEEE standard for CMV transient voltage protection (ANSI/IEEE C37.90.1-1989). All field-wired terminations, including sensor inputs, excitation circuitry and current outputs, are protected against accidental application of 240 V rms line voltage.

NOTE: 6B11HV,6B12HV,6B13HV Modules -These modules are identical to the 6B11, 6B12 and 6B13 modules, except for a higher Input-to-Output Isolation rating of 2500 V rms (vs. the "non-HV" rating of 1500 V rms). All 6B11, 6B12 and 6B13 information in this manual is applicable to the 6B11HV, 6B12HV and 6B13HV respectively, unless specifically stated otherwise.

All 6B Series modules are identical in size and can be mixed and matched on a 6B Series backplane. The modules are hard-potted and have sturdy 40 mil gold-plated pins. The socket layout and pin designations for each of the modules are shown in Figure 5-1.

Figure 5-1. Socket Layout and Pin Designations

<!-- image -->

## Analog Input Modules

The module cases are made from a thermoplastic resin, which has a fire-retardant rating of 94V-O and is designed to withstand storage temperatures of -40°C to +85°C. Secure the modules in the backplane with a tapered captive screw. The modules contain labels on which to indicate the input/output range and address.The mechanical dimensions of a 6B Series module and socket are shown in Appendix H.

The 6B Series analog input and output modules are shipped from the factory fully calibrated, and the calibration coefficients are stored in nonvolatile EEPROM (Electrically Erasable Programmable Read-Only Memory). The modules should not require any recalibration; to recalibrate a module, refer to Appendix C.

On the 6B Series analog input modules, the analog input (VN), an internal reference voltage (Vrer), and an internal zero (ground) are multiplexed with the CJC signal and a local temd e o s Determining the actual value of the analog input requires a stable reference that can be calibrated. As long as VRer (nominally 6.4 V) is stable, its absolute value is not critical. In calibrating a module at the factory, both a precisely known analog input and VreF are converted. Their ratio is stored in 1024-bit, serial in/serial out EEPROM and used as a correction factor in subsequentcalculations.

A voltage-to-frequency (V /F), charge-balancing converter takes theconditionedsignal andconvertsitinto aserialoutputthatis passed through a transformer and across the isolation barrier. The pulse-transformer signal goes directly into a custom gate array, which provides counting and frequency-to-binary number conversion. The gate array has a crystal-controlled clock oscillator and two counters, which produce counts of the V/F signal and the period of the reference clock. The count values are converted from fixed-point binary to single-precision floating point in the microcontroller. The gate array also provides a driver for the isolated front-end power.

The 80C52 microcontroller contains the entire executable program memory and performs scaling, ranging, calibration, internal temperature correction, and linearization. Linearization is needed for accurate temperature readings. The digitized analog input value points to a specific entry in a look-up table, where linearization slope (m) and intercept (b) values are stored. These values are combined with the raw value in a standard Y = mx + b calculation to produce a linearized value.

The data in the microcontroller is formatted for transmission to the RS-485 interface according to the programmable parameters stored in EEPROM. (Refer to Chapters 3 and 4 for more information on programming a 6B Series module.)

A low voltage reset monitor ensures reliable rest of the module when the supply voltage drops below 4.4 volts.

A block diagram of the 6B11 and 6B12 analog input modules is shown in Figure 5-2. A block diagram of the 6B13 analog input module is shown in Figure 5-3.

Figure 5-2. 6B11 and 6B12 Module Block Diagram

<!-- image -->

Figure5-3.6B13ModuleBlockDiagram

<!-- image -->

The 6B13 uses a unique design to measure RTD inputs. The 3wire RTD interface, shown in Figure 5-4, compares the ratio of the RTD resistance to that of an internal resistor, as measured by voltage drops.

Figure5-4.RTD InputStructure

<!-- image -->

An internal resistor string provides ranging for different types and ranges of RTDs. Excitation for the RTD and the internal resistors is furnished by a tracking pair of 250 μA current sources.

The input reading must provide lead-wire compensation, since any voltage drop in the wires to the RTD itself would otherwise be interpreted as resistance (and temperature changes) in the RTD. In the 6B13, this compensation is performed digitally. Since no current flows into the SENSE lead input, the voltage difference between the SOURCE and SENSE inputs is due entirely to IR drop in the SOURCE lead. The software subtracts twice the measured value to compensate for SOURCE plus (similar) RETURN lead resistance.

## Analog Output Modules

For the 10 Q copper RTD, the 250 μA source currentis too low to provide adequate drop across the RTD. Rather than change both current sources (or the multiplexer range resistors), a tracking 2 mA source is connected in parallel with the 250 μA RTD source. The known ratio between the RTD current source and the multiplexed resistor current source is used in the calculations.

The 6B21 analog output module receives a command from the host through an RS-485 interface and converts this command into an isolated process current output. The 80C52 microcontroller controls the 12-bit digital-to-analog converter (DAC) through an optically isolated serial interface. The DAC drives the current loop through a protected voltage-to-current (V /I) converter. The output monitor is a V/F converter whose frequency is proportional to the loop current. This variable signal frequency is fed back to the microcontroller through an optical isolator. The microcontroller then scales the frequency signal and returns thevalue to the host on command.A dc-to-dc converter generates 25 V @ 25 mA to power the current loop and output circuitry from the +5 V power supply. A reset monitor ensures the reliable reset of the module when the voltage drops below 4.7 V, independent of the power supply rise and fall times. A block diagram of the 6B21 analog output module is shown in Figure 5-5.

Figure5-5.6B21ModuleBlockDiagram

<!-- image -->

On the 6B50 digital 1/O boards, the microcontroller communicates with the host to exchange command and status information. The output drivers are open collector darlington transistor arrays with 47 kΩ pull-up resistors, each capable of sinking 500 mA of current. A reset monitor ensures the reliable reset of the module when the voltage drops below 4.7 V, independent of the power supply rise and fall times. The reset circuitry is connected to the 24 output latches. When the 6B50 board is powered up, all output latches are cleared and all output drivers are turned off. You must execute a Digital Data Out command to activate the output drivers. (The Digital Data Out command is described in Chapter 4.) A block diagram of the 6B50 digital 1/O board is shown in Figure 5-6.

## 6B50 Digital I/0 Board

Figure5-6.6B50BlockDiagram

<!-- image -->

A 6B Series backplane or 6B50 digital 1/O board can be part of a network of backplanes and boards all with a common host. The microcontroller on the backplane or board interfaces to communication lines using a pair of RS-485 line driver and receiver integrated circuits.Figure 5-7 shows how the bidirectional, half-duplex scheme is wired.

## Communication and Networking

Figure 5-7. Serial Communication Circuitry

<!-- image -->

One wire pair represents incoming/outgoing differential data, and the other pair is a differential line for RTS (Request to Send). The RTS driver input is wired high, and the driver ENABLE is controlled by the microcontroller; the differential outputs of the driver have 470 Ω pull-up (and pull-down) resistors located on the backplane or board.

Note: A 6B Series system does not use RTS in the way RTS is typically used in RS-232C communication. On a 6B Series system, RTS is not used by the host computer and no handshaking occurs.

To avoid conflicts that occur when several modules and boards try to send data at the same time, a simple command/response protocol is used. When the modules and boards are not transmitting, they are in a listen mode. Only the host can initiate a command/response sequence. When a module or board recognizes its address in a command message from the host, the module or board asserts the RTS line; this reverses the direction of any repeaters between the module or board and the host. The module or board then proceeds to transmit its response to the host without sending a handshake signal.When the module or board completes the transmission of the response, it relinquishes the RTS line. The host can then initiate anewtransaction.

The networking capabilities of 6B Series backplanes and 6B50 boards include the following:

- ·RS-232C Connector-TheRS-232C connector allows a backplane or board to communicate with a host computer. RS-232Cis anEIAstandardintendedforserialdatatransmission over distances of up to 50 feet and speeds of up to 19,200 bits per second. It is designed to act as an interface between a single communicating device and a host computer. On 6B Series backplanes and 6B50 digital 1/O boards, RS-232C is a 4-wire interface (TX, RX, and two ground connections) that can be used with most computers containing a serial port.

The RS-232C-to-RS-485 converter, shown in Figures 1-3, 1-5, 1-7, and 1-9, transforms the host signal from a full-duplex RS-232C signal (which operates on separate transmit/receive paths) to a half-duplex RS-485signal (which operates over a bidirectional bus). Communication is always sequential rather than concurrent. A module or board does not respond to the host until the complete command is received and does not accept a new command until the previous response is complete. Note that a 6B21 analog output module that is in the process of "slewing" to a programmed output current can accept a new command.

- RS-485 Connector - The RS-485 connector allows connection of one backplane or board to another backplane or board in either a daisy-chain or a multidrop configuration. The network of backplanes and boards connected to a single RS-232C port can contain up to 256 loads, where each analog I/O module counts as one load and each 6B50 digital I/O board counts as one load.

RS-485 is an EIA standard for multidropped systems, intended for serial data transmission over long distances. RS- 485 receivers have a common mode input range of --7 V to +12 V; this provides good noise rejection. On 6B Series backplanes and 6B50 digital 1/O boards, RS-485 uses two twisted/shielded wire pairs, one for differential data and the other for differential control (RTS). The RTS signal functions as a transceiver control line when connecting multidropped RS-485 devices to RS-232C and controls the direction of RS-485 repeaters.

- RS-485 Repeater - The RS-485 repeater can extend the distance a signal can be transmitted and increase the number of loads on a network. Each 6BP01-2, 6BP04- 1, 6BP04HV-1, 6BP04-2, 6BP04HV-2, 6BP16-1, and 6BP16-2 backplane cOntains an RS-485 repeater. These repeaters are shown in Figures 1-4 through 1-7. The distance between each repeater can be up to 4000 feet.

A timing diagram for communication between the host computer and an analog input module is shown in Figure 5-8. Note that an asterisk(*)indicates that thevalueis thesame as the value in the previous column.

Figure 5-8. Timing Diagram for Host Communication

<!-- image -->

|  | Fast Reply Commands | Slow Reply Commands |
| - | - | - |
| T1 | 20 char times @ current baud rate, maximum |  |
| T2 | 100 μs, typical | ￥ |
| T3 | 1 ms + 1 char time @ current baud rate, typical | 200 ms, typical |
| T4 | 100 μs, typical | ★ |

| Fast Reply Commands | Slow Reply Commands |
| - | - |
| Analog Data In | Configuration |
| Configuration Status | CJC Status |
|  | Span Calibration |
|  | OffsetCalibration |

All communication is performed by sending AsClI string commands; the complete command string is transmitted in a single word. Therefore, you cannot use a "dumb" terminal that sends one character at a time, since the module or board would timeoutbeforeitreceived acommand.

## Technical Reference

## Synchronized Sampling

The firmware of the 6B11 analog input module, 6B12 analog input module, and 6B50 digita1 1/O board allows you to sample data from all 6B11s, 6B12s, and 6B50s simultane0usly. Each module or board stores the data in a separate register within its microcontroller and can access the data with a separate command.

The 6B11 and 6B12 require a maximum of 70 ms to perform conversions and normalize the data; the 6B50 requires a maximum of 1 ms to perform conversions and normalize the data. This time period includes the delay between the receipt of the Synchronized Sampling command and the onset of the integration period, the integration period itself, and the time required for linearization and/or scaling operations. A timing diagram is shown in Figure 5-9.

Figure 5-9. Timing Diagram for Synchronized Sampling

<!-- image -->

| Timing Parameter | Description | Minimum | Typical | Maximum |
| - | - | - | - | - |
| TssI | End of simultaneous sampling command to start of integrationperiod |  | 0.2 ms | 9 ms |
| TINT | Integration period |  | 50 ms/ 60 ms (depending on config- uration) | 51 ms/ 61 ms |
| TEIC | End of integration period tostartofcommunication | 10 ms |  |  |
| Tssc | End of simultaneous sampling command to start of next command | 70 ms |  |  |

## Specifications

Table 5-1 contains the specifications for the 6B Series analog input modules. Table 5-2 contains the specifications for the 6B21 analog output module. Table 5-3 contains the specifications for the 6B50 digital 1/O board. Unless otherwise noted, specifications are based on a typical temperature of +25°C and u on pons  si ioa ins so  + e without notice.

## Technical Reference

Table 5-1.6B Series Analog Input Module Specifications

| Feature | Specification |
| - | - |
| Input Ranges 6B11 6B12 6B13 | Thermocouple, mV, V, mA mV, V, mA Pt, Ni, Cu RTDs |
| Accuracyl 6B112,6B12 6B13 | ±0.05% or better ±0.03°C (Pt, Ni) |
| Zero Drift 6B11,6B12 6B13 | ±03μV/C +0.005C/0 |
| Span Drift 6B11 6B12 6B133 | ±3 ppm/°C typical, ±25 ppm/°C maximum ±10 ppm/°C typical, ±50 ppm/°C maximum ±0.005°C/°C |
| Common-Mode Voltage, input-to-output 6B11,6B12,6B13 6B11HV,6B12HV,6B13HV | 1500Vrms'continuous" 2500Vrms.continuous |
| Common-ModeRejection at 50 Hz or 60 Hz,1 kΩ source imbalance 6B11,6B13 6B12 | 160dB 108dB |
| Normal-Mode Rejection at50Hzor60Hz,1kQ sourceimbalance 6B11,6B13 |  |
| Sensor Excitation Current (6B13 only) 100 Ω Pt,120 Q Ni 10ΩCu | 0.25 mA 2.25mA |
| Lead WireResistancein Each Lead (6B13 only) | 100maximum |

## Technical Reference

Table 5-1. 6B Series Analog Input Module Specifications (cont.)

| Feature | Specification |
| - | - |
| Lead Resistance Effect (6B13 only) 100 Q Pt, 120 Q Ni 10ΩCu | 0.0007°C/Q 0.01°C/Ω |
| Cold Junction Compensation? Accuracy@+25°℃ | ±025°C（±0.75°Cmaximum） +0.5C（±0.0125°C/°C) |
| Differential Input Protection | 240Vrms continuous |
| Differential Input Transient Protection ！ | ANSI/IEEE C37.90.1-1989 |
| Input Resistance 6B11 6B12 6B13 | 100MQ 1 MQ N/A |
|  | 4Hz |
| Conversion Rate | 9 samples/second |
| Supply Requirements Voltage(operating) Voltage (max.safe limit) Current Fuse (F1) | +5Vdc±5% +6.5Vdc 100mA@+5vdc Littelfuse 251.500,1/2 A (for single-channel) 6B Series backplanes), Littelfuse251.005,5A(formultiple-channel) 6B Series backplanes） |
| Dimensions | 2.3"(58.4 mm) x 3.1"(78.8 mm) x 0.75"(19.1 mm) |
| Temperature Range Rated Performance Storage | 25°Cto+850 40°Cto+85C |
| Relative Humidiy | 0 to 93% at 40°C Noncondensing |

## Technical Reference

## Table 5-1. 6B Series Analog Input Module Specifications (cont.)

## Notes

5-6 for specific accuracy by input range.

3Combined effect of zero drift and span drift.

26B11 and 6B11HV modules only. When measuring thermocouple signals,the CJC sensor accuracy should be added to the 6B11 and 6B11HV module accuracy to compute the overall system accuracy.

4CJC sensor accuracy refers to the AC1361 sensor mounted on 6B series backplanes.

5Voltage rise time and fall time (10% to 90% of rated voltage) must be less than 150 ms.

Table 5-2.6B21 Analog Output Module Specifications

| Feature | Specification |
| - | - |
| Range | 0 to 20 mA,4 to 20 mA |
| Overrange | +2mA±200μA |
| Initial Accuracy Output Offset Span Output Offset Readback Span Readback | ±5 μA typical, ±15 μA maximum ±0.02% FSR typical, ±0.05% FSR maximum ±100 FA ±0.5% FSR |
| AccuracyvsTemperature (TemperatureCoeffiaent) Gain Output Offset Readback GainReadback | +1uA/ ±50ppm/°℃ +5μA/C +200 ppm/°C |
| Resolution Output Performance ReadbackPerformance | ±0.02% FSR ±0.5% FSR |
| Nonlinearity Outpuf Performance ReadbackPerformance | ±0.02%FSR ±0.5%FSR |
| Bandwidth | 100 samples/second |
| Settling Time | 1 ms to 0.1% FSR |
| Noise (100 Hz bandwidth) | 1 μA P-P |
| Load Resistor | 0to7500 |
| Normal Mode Output Protection | 240 V rms |
| SlewRate | 0.125 mA to 128.0 mA per second,in11binaryranges |
| Common Mode Voltage, input-to-output | 1500Vrms continuous |
| Common Mode Rejection @60Hz | 90dBminimum |

Table 5-2. 6B21 Analog Output Module Specifications (cont.)

| Feature | Specification |
| - | - |
| Differential Input Transient Protection | ANSI/IEEEC37.90.1-1989 |
| Power SupplyRequirements Voltage' (operating) 第 Current Consumption | +5Vdc.+5% 46.5Vdcl 250mA@5V 12W Littelfuse251.5001/2A (for single-channel 6BSeriesbackplanes) Littelfuse251.005.5A (for multiple-channel 2.3"(58.4 mm) x 3.1"(78.8mm) |
| Dimensions | x 0.75"(19.1 mm) |
| TemperatureRange Rated Performance Storage | 25Cto+85°C 40Cto+85C 0 to 95% at 60C |
| Relative Humidiy (MIL-STD-883C, Method 1004.4) |  |

## Note

1Voltage rise-time and fall-time (10% to 90% of rated voltage) must be less than150 ms.

Table5-3.6B50Digital 1/OBoardSpecifications

| Feature | Speclfication |
| - | - |
| Numberof1/OChannels | 24 (configurable as input or output) |
| 1/O Circuit Configuration | Open collector outputs with 47 k0 pull-ups to +5 V |
| Inputs High-Level Low-Level | 3.5Vminimum,5.25Vmaximum 0.8 V maximum |
| Outputs High-Level Current Low-Level Current High-Level Voltage | 50μA@+5V 100 mA @ 1.1 V +5.25Vmaximum |
| Communication RS-232C and RS-485 Baud Rates RS-232C Maximum Distance RS-485 Maximum Distance | 300, 600,1200, 2400, 4800, 9600,19.2K 50 feet 4000 feet |
| Power Supply Requirements Voltage, Operating. Voltage (max. safe limit) Current, Quiescent Fuse (F1) | +5Vdc±5% +6.5 Vdc 225 mA @ 5 V (exdluding load current) Littelfuse251.01.5,1/2A |
| Temperature Range Rated Performance Storage | 0°C to +70°C -40°℃ to +85℃ |
| Relative Humidity | 0to95% |
| Dimensions | 3.47"x 6.5"(90.68 mm x 165.1 mm) |

Table 5-4 contains the specific accuracy for each 6B11 input range. Table 5-5 contains the specific accuracy for each 6B12 input range. Table 5-6 contains the specific accuracy for each 6B13 input range.

## Technical Reference

Table 5-4.Range Accuracy for 6B11,6B11HV Modules

| input Range Code (XH) | Input Range | Typical Accuracy | Maximum Error | Peak- To-Peak Noise | Units |
| - | - | - | - | - | - |
| 00 | ±15 mV | ±0.03 | ±0.06 | ±0.02 | % of FSR |
| 01 | ±50mV ±0.015 ±0.04 |  |  | ±0.01 | %of FSR |
| 02 | ±100 mV | ±0.0055 | ±0.03 | ±0.00 | % of FSR |
| 03 | +500mV | ±0.005 | ±0.03 | ±0.002 | %of FSR |
| 04 | ±1V | ±0.005 | ±0.03 | ±0.005 | % of FSR |
| 05 |  | ±0.005 | ±0.03 | ±0.0015 | %of FSR |
| 06 | ±20 mA1 | ±0.008 | ±0.03 | ±0.005 | % of FSR |
| OE. | Ithermocouple' 0to760°C | ±0.4 | ±0.75 | ±0.14 |  |
| OF | K thermocouple2 0 to 1000°C | ±0.5 | ±0.75 | ±0.22 | ℃ |
| 10 | thermocouple 100to400C | ±0.5 |  | ±0.2 |  |
| 11 | E thermocouple2 0 to 1000℃ | ±0.5 | ±0.75 | ±0.2 | ℃ |
|  | Rthermocoupl 500 to1750C | ±0.63 |  | ±0.3 | 2 |
| 13 14 | S thermocouple2 500 to 1750°C Bthermocoup 500 to1800°C | ±0.62 ±12 | ±1.5 +2.0 | ±0.4 ±0.7 | ℃ |

## Notes

Excluding error contributionfrom current conversionresistor. Includeseffects ofrepeatability,hysteresis,andlinearity.TheCJC sensor accuracy should be added to the 6B11 and 6B11HV module accuracytocompute theoverallmeasurement accuracy.

## Technical Reference

Table5-5.RangeAccuracyfor6B12,6B12HVModules

| Input Range Code (xaH) | Input Range | Typical Accuracy | Maximum Error | Peak- To-Peak Noise | Units |
| - | - | - | - | - | - |
| 07 | ±50V | ±0.006 | ±0.03 | ±0.004 | % of FSR |
| 08 AO1F 9000 ±0.03 ±0.005 %ofFSR | 08 AO1F 9000 ±0.03 ±0.005 %ofFSR | 08 AO1F 9000 ±0.03 ±0.005 %ofFSR | 08 AO1F 9000 ±0.03 ±0.005 %ofFSR | 08 AO1F 9000 ±0.03 ±0.005 %ofFSR | 08 AO1F 9000 ±0.03 ±0.005 %ofFSR |
| 60 | ±5 V | ±0.006 | ±0.03 | ±0.006 | % of FSR |
| OA H1V +0.006 +0.03 ±0.007 %of FSR | OA H1V +0.006 +0.03 ±0.007 %of FSR | OA H1V +0.006 +0.03 ±0.007 %of FSR | OA H1V +0.006 +0.03 ±0.007 %of FSR | OA H1V +0.006 +0.03 ±0.007 %of FSR | OA H1V +0.006 +0.03 ±0.007 %of FSR |
| OB | ±500 mV | ±0.01 | ±0.04 | ±0.008 | % of FSR |
| OC ±150mV ±0.03 90:0+ ±0.02 %ofFSR | OC ±150mV ±0.03 90:0+ ±0.02 %ofFSR | OC ±150mV ±0.03 90:0+ ±0.02 %ofFSR | OC ±150mV ±0.03 90:0+ ±0.02 %ofFSR | OC ±150mV ±0.03 90:0+ ±0.02 %ofFSR | OC ±150mV ±0.03 90:0+ ±0.02 %ofFSR |
| OD | ±20 mA1 | ±0.006 | ±0.03 | ±0.007 | % of FSR |

## Note

1Excludingerror contributionfrom current conversionresistor.

## Technical Reference

Table5-6.RangeAccuracyfor6B13,6B13HVModules

| Input Range Code (Hex) | Input Range | Typical Accuracy | Maximum Error | Peak- To-Peak Noise | Units |
| - | - | - | - | - | - |
| 20 | Pt, -100°C to 100°C, α=0.00385 | 0.02 | 0.15 | 0.03 | ℃ |
| Pt,0°Cto100°C α=0.00385 0.03 0.15 0.04 | Pt,0°Cto100°C α=0.00385 0.03 0.15 0.04 | Pt,0°Cto100°C α=0.00385 0.03 0.15 0.04 | Pt,0°Cto100°C α=0.00385 0.03 0.15 0.04 | Pt,0°Cto100°C α=0.00385 0.03 0.15 0.04 | Pt,0°Cto100°C α=0.00385 0.03 0.15 0.04 |
| 22 | Pt, 0°C to 200°C, α=0.00385 | 0.03 | 0.15 | 0.04 | ℃ |
| 23 | Pt,0Cto600°C α=0.00385 | 0.05 | 0.15 | 0.05 |  |
| 24 | Pt, -100°C to 100°C, α = 0.003916 | 0.03 | 0.15 | 0.03 | ℃ |
| 25 | Pt0°Cto100°C a=0.003916 | 0.05 | 0.15 | 0.03 | 9 |
| 26 | Pt, 0°C to 200°C, α = 0.003916 | 0.03 | 0.15 | 0.04 | ℃ |
| 27 Pt,0°Cto600°C =0.003916 0.04 0.15 0.05 C | 27 Pt,0°Cto600°C =0.003916 0.04 0.15 0.05 C | 27 Pt,0°Cto600°C =0.003916 0.04 0.15 0.05 C | 27 Pt,0°Cto600°C =0.003916 0.04 0.15 0.05 C | 27 Pt,0°Cto600°C =0.003916 0.04 0.15 0.05 C | 27 Pt,0°Cto600°C =0.003916 0.04 0.15 0.05 C |
| 28 | Ni, -80°C to 100℃ | 0.05 | 0.15 | 0.02 | ℃ |
| 29 Ni,0°Cto100°C 0.03 0.15 0.02 | 29 Ni,0°Cto100°C 0.03 0.15 0.02 | 29 Ni,0°Cto100°C 0.03 0.15 0.02 | 29 Ni,0°Cto100°C 0.03 0.15 0.02 | 29 Ni,0°Cto100°C 0.03 0.15 0.02 | 29 Ni,0°Cto100°C 0.03 0.15 0.02 |
| 2A | Cu (10 Ω @ 25C) 0°C to 120°C | 0.13 | 1.4 | 0.04 | ℃ |
| 2B | Cu(10Ω@0C) 0°Cto120C |  |  | 0.04 |  |

## Technical Reference

## Table5-7.PowerSupplySpecifications

(typical @ +25°℃,115 V ac,60 Hz,unless otherwise noted)

| Feature |  | Model977 | PWR-01 |
| - | - | - | - |
| Input Voltage Range | 105Vacto125V ac | 100Vacto130V ac | 85V ac to265V ac |
| Frequency | 50Hzto250Hz 全 | 47Hzto400Hz | 47Hzto63Hz |
| Output Voltage | 5Vdc | 5Vdc | 5Vdc |
| Short Crcuit Protection CurrentLimited | Short Crcuit Protection CurrentLimited | Short Crcuit Protection CurrentLimited | Short Crcuit Protection CurrentLimited |
| Overvoltage Protection | +6.2 V dc | +6.2 V dc | +6.0 V dc |
| Output Current 1000mA | Output Current 1000mA | 5000mA | 5000mA 3 |
| Voltage Accuracy | wmuxew % | ±2% maximum | ±1%, adjustable ±3% |
|  | ±0.02%/0 T |  | ±0.05%/C |
| Line Regulation | ±0.05% | ±0.05% | ±0.1% |
| ±0.15% | ±0.15% | ±0.1% | ±0.5% |
| Ripple & Noise | 2 mV rms,maximum | 100 mV pk-pk | 50 mV pk-pk maximum |
|  | 2500Vacrms,minimum | 900Vacrms,minimum | 5300V dcone-munute |
| Switching Frequency | N/A | 25 kHz | 65kHz |
|  | -25Cto+71°C |  |  |
| Storage Temperature Range | -25°℃to+85℃ | -25°℃to+85℃ | -40°℃ to+85°℃ |
|  | 40mA/Cabove50C | 15mA/Cabove.50°C | 100mA/Cabove50°℃ |
| Cooling | Free Air Convection | Free Air Convection | Free Air Convection |

## Note

Substantial overloadcanbewithstood,includingdirectshort.Prolongedoperationshouldbeavoidedsince excessivetemperatureriseswilloccur.

## Technical Reference

## Table5-8.6BP01BackplaneSpecifications

| Feature | 1 6BP01-1 | 6BP01-2 |
| - | - | - |
| Channels | 1 | 1 |
| Intertace RS-485 | Intertace RS-485 | Intertace RS-485 |
| Isolation | 2500 V rms | 2500 V rms |
| Power Supply Voltage Operating Max. Safe Limit Current Fuse | Passive N/A N/A Littelfuse? 251.500 1/2 A | +5 V dc ±5% +6.5 V dc 200 mA Littelfuse?251.005 5A |
| Dimensions 4.25 4.25×2.85 | Dimensions 4.25 4.25×2.85 | Dimensions 4.25 4.25×2.85 |
| Temperature Range RatedPerformance Storage | -25°Cto+85℃ -40°C to +85°C | -25°C to +85°C -40°C to +85°℃ |
| Relative Humidity 0.to95%@60C | Relative Humidity 0.to95%@60C | Relative Humidity 0.to95%@60C |

## Note

1Allbackplanes have the RS-485,half duplex,interface

## Technical Reference

## Table5-9.6BP04BackplaneSpecifications

| Feature | 6BP04-1 | 6BP04-2 | 6BP04HV-1 | 6BP04HV-2 |
| - | - | - | - | - |
| Channels | 4 | 4 | 4 | 4 |
| Interface |  | RS-232C | RS-485** | RS-232C |
| Isolation² | 1500V rms | 1500 V rms | 2500Vrms | 2500V rms |
| Power Voltage Operating MaxSafe Limit Overvoltage Protection urrent Fuse | 200mA Littelfuse251.005 | 200mA Littelfuse?251.005 5A | +35 65Vdc 200mA Littelfuse251.005 5A | +5Vdc±5% +35Vdc 200mA Littelfuse e251.005 |
| Dimensions | 3.47" x 6.5" | 3.47"x 6.5" | 3.47"× 6.5" | 3.47" x 6.5" |
| RatedPerformance | 25°Cto+85C 40°C-to +85C | -25° Cto.+85C 40°Cto+85° | 25°Cto+85℃ 40°Cto+85°C | 25Cto+85C -40°Cto+85C |
| Relative Humidity | 0 to 93% @ 40℃ Noncondensing | 0 to 93% @ 40℃ Noncondensing | 0 to93%@40℃ Noncondensing | 0to93%@40℃ Noncondensing |

## Notes

All backplanes have the RS-485, half duplex,interface.

Input-to-output and channel-to-channel.

3Overvoltage Protection is provided by an SCR crowbar. Power must be recycled to reset.

## Technical Reference

Table 5-10.6BP16 Backplane Specifications

| Feature | 6BP16-1 | 6BP16-2 |
| - | - | - |
| Channels | 16 | 16 |
| Isolation2 | 1500 V rms | 1500 V rms |
| Power Supply Voltage Operating Max.Safe Limit Current Fuse | +5 V dc ±5% +6.5 V dc 200 mA Littelfuse? 251.005 5A | +5 V dc ±5% +6.5 V dc 200mA Littelfuse? 251.005 5A |
| Temperature Range RatedPerformance Storage | -25°℃to +85℃ -40°C to +85℃ 0to93%@40C | -25°℃ to +85℃ -40°Cto +85℃ 0.to93% |
|  | Noncondensing iA. | Noncondensing |

## Notes

1All backplanes have the RS-485,half duplex,interface. 2Input-to-output and channel-to-channel.

<!-- image -->

## SIXBCCDforDOS Installation Instructions

## Utility/Demo Software

This appendix contains a brief description of the 6B Series Utility /Demo software. It is intended for those users who want to configure, calibrate, read data from, or write data to 6B Series modules and 6B50 digital 1/O boards without writing their own application programs.

The 6BSeriesUtility/Demosoftwareis amenu-driven program provided by Analog Devices. It is shipped on a disk with your manual. You should copy the 6B Series Utility/Demo software into an appropriate directory on your hard drive. For more detailed information than that provided in this appendix, read the various on-line Help screens or refer to Chapters 3 and 4.

Note: For multispeed host computers, you must copy the 6B Series Utility/Demo software into an appropriate directory on

1. Insert the 6B Series Configuration/Utilities Disk into your computer's 3.5" floppy drive.
2. Create a SIXBCCD sub-directory on your hard disk.
3. Copy all the files located in A:\SIXBCCD, or B:\SIXBCCD if your 3.5" disk drive happens to be drive B: to C:\SIXBCCD.
4. From the C:\SIXBCCD directory, type "sixbccd" to run the program.

## Utility/Demo Software

- 1.Start Microsoft?Windows
2. Insert the 6B Series Configuration/Utilities Disk into your computer's 3.5" floppy drive.

## 6BWINforWindows? 3.1 &amp; NT 3.51InstallationInstructions

3. From the Program ManagerTM choose Run . . . from the File Menu.
4. In the Command Line box, type "a:\setup," or "b:\setup" if your 3.5" disk drive happens to be drive B:, and click OK.
5. 6B-WIN Setup will ask for a path name, where 6B-WIN executable files and data files should be kept. If you would like Setup to create a directory for you, type in the directory name, or click on [OK] to select the default directory, "c:\6bwin."

Please refer to the 6B-WIN Help file for further information.

- 6BWIN for Windows?1.Start Microsoft Windows.

## 95&amp; NT 4.0 Installation Instructions

2. Insert the 6B Series Configuration/Utilities Disk into your computer's 3.5" floppy drive.
3. Choose Run . .. from the Start Menu.
3. "' moA  ,dnas\:a, 1o ,dnas\:e, ad 'xoq uado ay u disk drive happens to be drive B: and click OK.
5. 6BWIN Setup will ask for a path name, where 6BWIN executable files and data files should be kept. If you would like Setup to create a directory for you, type in the directory name, or click on [OK] to select the default directory, "c:\6bwin."

Please refer to the 6BWIN Help file for further information.

## Utility/Demo Software

To use the 6B Series Utility /Demo software, perform the following steps:

1. From the appropriate directory in DOS, enter the following: sixbccd [-m]

(-m forces the 6B utility to use a monochrome display)

2. From the copyright screen, press &lt;Escape&gt; to display the Main Menu.
3. Use the arrow keys to highlight the appropriate option and press &lt;Enter&gt; to select the option.

The Main Menu options are described on the following pages. Note that when you are instructed to select an option, use the arrow keys to highlight the option and then press &lt;Enter&gt;.

- ·Help - Select this option to display additional information.
- ·Quit - Select this option to return to DOS.
- ·Comport - Select this option to configure the host communication port. The Comport options are described as follows:
- Port - Select this option to indicate the serial port on the host to which the 6B Series system is connected.
- Baud Rate - Select this option to specify the baud rate.
- Map - Select this option to retrieve the current configuration data for 6B Series modules and 6B50 digital 1/O boards and save the configuration data either in memory, on a disk, or on a printed page. The Map options are described as follows:
- Search - Select this option to poll all modules and boards on the 6B Series system and store the current configuration data for all the modules and boards in memory.
- Save - Select this option to save the current configuration data for all the modules and boards to disk. Note that you must poll the modules and boards using the Search option before you can save the configuration data.

## Utility/Demo Software

- Print - Select this option to poll all modules and boards on the 6B Series system and print the current configuration data for all the modules and boards on a specified printer.
- Quit - Select this option to return to the Main Menu.
- Help - Select this option to display additional information.

Note: The system asks you to indicate the highest address to poll. If you do not enter a number, the system defaults to 255 and polls all possible addresses. To save time, you can enter the lowest appropriate address instead.

- Config - Select this option to configure a 6B Series module or 6B50 digital I/O board. Select the appropriate module or board, select the parameter you want to configure, and then select the appropriate setting.

Note: You can only access the parameters appropriate to the type of module or board you are configuring. The other parameters are shaded and cannot be accessed. For example, when configuring a 6B21 analog output module, the T(int) parameter is shaded because you cannot configure an integration time for an output module.

The Config parameters are described as follows:

- Format - Select this option to specify the data format. For more information on data formats, refer to the appropriate Data Format section in Chapter 3.
- Range - Select this option to specify the input or output range.
- Baud - Select this option to specify the baud rate. All modules and boards in a system must operate at the samebaudrate.

## Utility/Demo Software

Note: If you are specifying the baud rate for a module, the module must be installed in the socket nearest the configuration jumper (W1) with the configuration jumper installed. If you are specifying the baud rate for a 6B50 digital 1/O board, the configuration jumper (W1) must be installed in position AB on the board. Refer to Configuring Modules and Boards in Chapter 2 for more information on configuring the baud rate.

- -- Checksum - Select this option to enable or disable the checksum feature. For more information on the checksum feature, refer to the appropriate Checksum section in Chapter 3.

Note: If enabling or disabling the checksum feature for a module, the module must be installed in the socket nearest the configuration jumper (W1) with the configuration jumper installed. If you are enabling or disabling the checksum feature for a 6B50 digital1/O board, the configuration jumper (W1) must be installed in position AB on the board. Refer to Configuring Modules and Boards in Chapter 2 for more information on configuring the checksum status.

- T(int) - Select this option to specify the integration time. tion Time in Chapter 3.
- Address - Select this option to specify the address of a module or board.Enter a decimal numberbetween 0 and 255.
- Slew Rate - Select this option to specify the slew rate. For more information on slew rates, refer to Slew Rate in Chapter 3.
- Execute - After entering all appropriate data, select this option to store the new configuration in the module or board and update the system map.

## Utility/DemoSoftware

- Quit - Select this option to return to the Main Menu without storing the new configuration in the module or board.
- Help - Select this option to display additional information.

Before the system allows you to configure any modules or boards, it must poll all the modules and boards to determine which are configurable. If appropriate, the system asks you to indicate the highest address to poll. If you do not enter a number, the system defaults to 255 and polls all possible addresses. To save time, instead enter the lowest appropriate address.

Since all modules and boards are shipped with address 00H and no two modules or boards can have the same address, you must initially configure the system with only one unconfigured module or board installed at a time. Once you have changed the address of a module or board from O0H, you can leave the module or board installed.

In a network of 6B Series backplanes and 6B50 digital 1/O boards, make sure that only one backplane or board has the configuration jumper (W1) installed at any one time.

After making a physical change, such as turning the power on or off, inserting or extracting the configuration jumper (W1), or removing or inserting a module or board, you must use the Search option to remap the system.

- Calibrate - Select this option to calibrate an analog I/O module. Select the appropriate module.

For analog input modules, apply the appropriate voltage/ resistance (as indicated on the screen), and press &lt;Enter&gt;.

For analog output modules, use the arrow keys to increase or decrease the output current. Press &lt;F1&gt; when the output current is exactly 4 mA. Press &lt;F2&gt; when the output current is exactly 20 mA.

Press &lt;Escape&gt; to return to the Main Menu.

## Configuration Notes

## Utility/Demo Software

Note: Before the system allows you to calibrate any modules, it must poll all the modules and boards to determine which are available for calibration. If appropriate, the system asks you to indicate the highest address to poll. If you do not enter a number, the system defaults to 255 and polls all possible addresses. To save time, you can enter the lowest appropriate address instead.

- Browse - Select this option to display a list of all currently configured modules and boards. For each module or board, the system displays the address, the type code (Range), a description of the module or board, and the model number of the module or board. Press &lt;Enter&gt; or &lt;Escape&gt; to return to the Main Menu.
- InData - Select this option to display the input value for each currently configured analog I/O module or digital I/O board. For each module or board, the system displays the address, the model number of the module or board (Type), the present input value (Data), the units in which the data is displayed, and the type of application (Sensor).

Note: For each analog output module, the value displayed is the actual value of the current flowing through the current loop. For each digital I/O channel, the value displayed is either the state of an external device or, if no external device is attached to a channel, the last output value written to the channel.

Whenever the modules and boards are reading data, instruct all 6B11 analog input modules, 6B12 analog input modules, and 6B50 digital 1/O boards to simultaneously sample their of data. The modules and boards simultaneously sample their input values and the software displays the data on the screen. The software displays the message SYNCHRONIZED DATA SAMPLE at the bottom of the screen to indicate that you are no longer in continuous sampling mode. Note that for modules and boards that do not support the synchronized sampling of data, the software displays the message COMM ERR instead of a value.

As the user moves from screen to screen to read data from other modules and boards, the software displays a pound sign (#) next to modules and boards whose data has already been read.

Press &lt;S&gt; to initiate another synchronized sampling of data. Press &lt;C&gt; to return to continuous sampling mode. Press &lt;Escape&gt; to return to the Main Menu.

- OutData - Select this option to specify an output value for an analog output module or a digital I/O board.

For analog output modules, use the arrow keys to increase or decrease the output value (Setpoint) until you reach the desired output value. (Note that the readback value is the actual value of the current flowing through the current loop.) Press &lt;F1&gt; to store the setpoint value in the module's memory to be used as the start-up current whenever the module is powered up or reset. Press &lt;Escape&gt; to return to the Main Menu.

For digital I/O boards, use the left and right arrow keys to highlight the bit to which you want to assign a value. Use the up arrow key to set the highlighted bit; use the down arrow key to clear the highlighted bit. (Note that the readback value is either the state of an external device or, if no external device is attached to a channel, the last output value written to the channel.)

<!-- image -->

## Input/Output Ranges and Data Formats

This appendix contains examples of each of the data formats for each input and output range.

| Range Code (xay) | input Range Description | Data Formats | +F.S. | Zero | -F.S. | Displayed Resolution |
| - | - | - | - | - | - | - |
| 00 | ±15mV | Engineering Units | +15.000 | ±00.000 | -15.000 | 1μV |
| 00 | ±15mV | % of FSR | +100.00 | ±000.00 | --100.00 | 0.01% |
| 00 | ±15mV | Twos Complement | 7FFF | 0000 | 8000 | 1 LSB1 |
| 01 | ±50 mV | Engineering Units | +50.000 | ±00.000 | -50.000 | 1 μV |
| 01 | ±50 mV | % of FSR | +100.00 | ±000.00 | -100.00 | 0.01% |
| 01 | ±50 mV | Twos Complement | 7FFF | 0000 | 8000 | 1LSB1 |
| 02 | ±100mV | Engineering Units | +100.00 | ±000.00 | -100.00 | 10 μV |
| 02 | ±100mV | % of FSR | +100.00 | ±000.00 | -100.00 | 0.01% |
| 02 | ±100mV | TwosComplement | 7FFF | 0000 | 8000 | 1 LSB1 |
|  |  | Engineering Units | +500.00 | ±000.00 | -500.00 | 10 μV |
| 03 | ±500 mV | % of FSR | +100.00 | ±000.00 | -100.00 | 0.01% |
|  |  | Twos Complement | 7FFF | 0000 | 8000 | 1 LSB1 |
| 0 |  | Engineering Units | +1.0000 | ±0.0000 | -1.0000 | 100μV |
| 0 | ±1V | % of FSR | +100.00 | ±000.00 | -100.00 | 0.01% |
| 0 |  | Twos Complement | 7FFF | 0000 | 8000 | 1 LSB1 |
| 05 |  | Engineering Units | +5.0000 | ±0.0000 | -5.0000 | 100μV |
| 05 | +5V | % of FSR | +100.00 | ±000.00 | -100.00 | 0.01% |
| 05 |  | Twos Complement | 7FFF | 0000 | 8000 | 1 LSB1 |

## Data Formats

| Range Code (xay) | Input Range Description | Data Formats | +F.S. | Zero |  | Displayed Resolution |
| - | - | - | - | - | - | - |
| 06 |  | Engineering Units | +20.000 | ±00.000 | -20.000 | 1 μA |
| 06 | ±20 mA | % of FSR | +100.00 | ±000.00 | --100.00 | 0.01% |
| 06 |  | Twos Complement | 7FFF | 0000 | 8000 | 1 LSB1 |
| 20 |  | Engineering Units | +50.000 | ±00.000 | -50.000 | 1 mV |
| 20 | ±50V | % of FSR | +100.00 | ±000.00 | -100.00 | 0.01% |
| 20 |  | Twos Complement | 7FFF | 0000 | 8000 | 1LSB1 |
| 08 |  | Engineering Units | +10.000 | ±00.000 | -10.000 | 1 mV |
| 08 | ±10V | % of FSR | +100.00 | ±000.00 | -100.00 | 0.01% |
| 08 |  | Twos Complement | 7FFF | 0000 | 8000 | 1LSB1 |
| 60 |  | Engineering Units | +5.0000 | ±0.0000 | -5.0000 | 100 μV |
| 60 | ±5V | % of FSR | +100.00 | ±000.00 | --100.00 | 0.01% |
| 60 |  | Twos Complement | 7FFF | 0000 | 8000 | 1 LSB1 |
| OA |  | Engineering Units | +1.0000 | ±0.0000 | -1.0000 | 100 μV |
| OA | ±1V | % of FSR | +100.00 | ±000.00 | -100.00 | 0.01% |
| OA |  | Twos Complement | 7FFF | 0000 | 8000 | 1 LSB1 |
| OB |  | Engineering Units | +500.00 | ±000.00 | 500.00 | 10 μA |
| OB | ±500mV | % of FSR | +100.00 | ±000.00 | -100.00 | 0.01% |
| OB |  | Twos Complement | 7FFF | 0000 | 8000 | 1 LSB1 |
|  | ±150 mV | Engineering Units | +150.00 | ±000.00 | -150.00 | 10μV |
|  | ±150 mV | % of FSR | +100.00 | ±000.00 | --100.00 | 0.01% |
|  | ±150 mV | Twos Complement | 7FFF | 0000 | 8000 | 1 LSB1 |
| OD |  | Engineering Units | +20.000 | ±00.000 | 20.000 | 1μA |
| OD | ±20mA | % of FSR | +100.00 | ±000.00 | -100.00 | 0.01% |
| OD |  | Twos Complement | 7FFF | 0000 | 8000 | 1 LSB1 |

## Data Formats

| Range Code (xey) | Input Range Description | Data Formats | Maximum Speclfied Signal | Minimum Specified Signal | Displayed Resolutlon |
| - | - | - | - | - | - |
| OE | Type J Thermocouple 0°℃ to 760°℃ | Engineering Units | +760.00 | +000.00 | 0.1°℃ |
| OE | Type J Thermocouple 0°℃ to 760°℃ | % of FSR | +100.00 | +000.00 | 0.01% |
| OE | Type J Thermocouple 0°℃ to 760°℃ | Twos Complement | 7FFF | 0000 | 1 LSB1 |
| OF | Type K Thermocouple 0°℃ to 1000°℃ | Engineering Units | +1000.0 | +0000.0 | 0.1℃ |
| OF | Type K Thermocouple 0°℃ to 1000°℃ | % of FSR | +100.00 | +000.00 | 0.01% |
| OF | Type K Thermocouple 0°℃ to 1000°℃ | Twos Complement | 7FFF | 0000 | 1 LSB1 |
| 10 | Type T Thermocouple -100°C to 400℃ | Engineering Units | +400.00 | -100.00 | 0.01°℃ |
| 10 | Type T Thermocouple -100°C to 400℃ | % of FSR | +100.00 | 025.00 | 0.01% |
| 10 | Type T Thermocouple -100°C to 400℃ | Twos Complement | 7FFF | CCCC | 1 LSB1 |
| 11 | Type E Thermocouple 0°℃ to 1000℃ | Engineering Units | +1000.0 | +0000.0 | 0.1°℃ |
| 11 | Type E Thermocouple 0°℃ to 1000℃ | % of FSR | +100.00 | +000.00 | 0.01% |
| 11 | Type E Thermocouple 0°℃ to 1000℃ | Twos Complement | 7FFF | 0000 | 1 LSB1 |
| 12 | Type R Thermocouple 500°Cto1750C | Engineering Units | +1750.0 | +0500.0 | 0.1°℃ |
| 12 | Type R Thermocouple 500°Cto1750C | % of FSR | +100.00 | +028.57 | 0.01% |
| 12 | Type R Thermocouple 500°Cto1750C | Twos Complement | 7FFF | 2492 | 1LSB1 |
| 13 | Type S Thermocouple 500°C to 1750°C | Engineering Units | +1750.0 | +0500.0 | 0.1°℃ |
| 13 | Type S Thermocouple 500°C to 1750°C | % of FSR | +100.00 | +028.57 | 0.01% |
| 13 | Type S Thermocouple 500°C to 1750°C | Twos Complement | 7FFF | 2492 | 1 LSB1 |
| 14 | Type B Thermocouple 500°℃ to 1800℃ | Engineering Units | +1800.0 | +0500.0 | 0.1°℃ |
| 14 | Type B Thermocouple 500°℃ to 1800℃ | % of FSR | +100.00 | +027.77 | 0.01% |
| 14 | Type B Thermocouple 500°℃ to 1800℃ | Twos Complement | 7FFF | 238E | 1 LSB1 |
| 20 | 100Ω Platinum RTD α=.00385 -100°C to 100°℃ | Engineering Units | +100.00 | ~100.00 | 0.01℃ |
| 20 | 100Ω Platinum RTD α=.00385 -100°C to 100°℃ | % of FSR | +100.00 | +100.00 | 0.01% |
| 20 | 100Ω Platinum RTD α=.00385 -100°C to 100°℃ | Twos Complement | 7FFF | 8000 | 1LSB1 |
| 21 | Engineering Units 100Ω | Ohms | +138.50 | +060.60 | 10mQ |
| 21 | Platinum RTD | % of FSR | +100.00 | +000.00 | 0.01% |
| 21 | α=.00385 0°℃ to 100℃ | Twos Complement | 7FFF | 8000 | 1 LSB1 |
| 21 | Engineering Units 100Ω | Ohms | +138.50 | +100.00 | 10 mΩ |

## Data Formats

| Range Code (xey) | Input Range Descrlption | Data Formats | Maximum Specified Signal | Minimum Specified Signal | Displayed Resolution |
| - | - | - | - | - | - |
| 22 | 100Ω Platinum RTD α=.00385 0°℃ to 200℃ | Engineering Units | +200.00 | +000.00 | 0.01°℃ |
| 22 | 100Ω Platinum RTD α=.00385 0°℃ to 200℃ | % of FSR | +100.00 | +000.00 | 0.01% |
| 22 | 100Ω Platinum RTD α=.00385 0°℃ to 200℃ | Twos Complement | 7FFF | 8000 | 1LSB1 |
| 22 | 100Ω Platinum RTD α=.00385 0°℃ to 200℃ | Ohms | +175.84 | +100.00 | 10 mΩ |
| 23 | 100Ω Platinum RTD α=.00385 0°℃to 600℃ | Engineering Units | +600.00 | +000.00 | 0.01℃ |
| 23 | 100Ω Platinum RTD α=.00385 0°℃to 600℃ | % of FSR | +100.00 | +000.00 | 0.01% |
| 23 | 100Ω Platinum RTD α=.00385 0°℃to 600℃ | Twos Complement | 7FFF | 8000 | 1 LSB1 |
| 23 | 100Ω Platinum RTD α=.00385 0°℃to 600℃ | Ohms | +313.59 | +100.00 | 10 mΩ |
| 24 | 100Ω Platinum RTD α=.00392 -100°C to100°C | Engineering Units | +100.00 | -100.00 | 0.01°℃ |
| 24 | 100Ω Platinum RTD α=.00392 -100°C to100°C | % of FSR | +100.00 | +000.00 | 0.01% |
| 24 | 100Ω Platinum RTD α=.00392 -100°C to100°C | Twos Complement | 7FFF | 8000 | 1LSB1 |
| 24 | 100Ω Platinum RTD α=.00392 -100°C to100°C | Ohms | +139.16 | +060.60 | 10 mQ |
| 25 | 100Ω Platinum RTD α=.00392 0°℃ to 100℃ | Engineering Units | +100.00 | +000.00 | 0.01°℃ |
| 25 | 100Ω Platinum RTD α=.00392 0°℃ to 100℃ | % of FSR | +100.00 | +000.00 | 0.01% |
| 25 | 100Ω Platinum RTD α=.00392 0°℃ to 100℃ | Twos Complement | 7FFF | 8000 | 1 LSB1 |
| 25 | 100Ω Platinum RTD α=.00392 0°℃ to 100℃ | Ohms | +139.16 | +100.00 | 10 mQ |
| 26 | 100Ω Platinum RTD α=.00392 0°℃ to 200℃ | Engineering Units | +200.00 | +000.00 | 0.01°℃ |
| 26 | 100Ω Platinum RTD α=.00392 0°℃ to 200℃ | % of FSR | +100.00 | +000.00 | 0.01% |
| 26 | 100Ω Platinum RTD α=.00392 0°℃ to 200℃ | Twos Complement | 7FFF | 8000 | 1LSB1 |
| 26 | 100Ω Platinum RTD α=.00392 0°℃ to 200℃ | Ohms | +177.13 | +100.00 | 10 mQ |
| 27 | 100Ω Platinum RTD α=.00392 0°℃ t 600℃ | Engineering Units | +600.00 | +000.00 | 0.01°℃ |
| 27 | 100Ω Platinum RTD α=.00392 0°℃ t 600℃ | % of FSR | +100.00 | +000.00 | 0.01% |
| 27 | 100Ω Platinum RTD α=.00392 0°℃ t 600℃ | Twos Complement | 7FFF | 8000 | 1LSB1 |
| 27 | 100Ω Platinum RTD α=.00392 0°℃ t 600℃ | Ohms | +317.28 | +100.00 | 10 mQ |
| 28 | 120Ω Nickel RTD -80°C to100°℃ | Engineering Units | +100.00 | -080.00 | 0.01℃ |
| 28 | 120Ω Nickel RTD -80°C to100°℃ | % of FSR | +100.00 | +000.00 | 0.01% |
| 28 | 120Ω Nickel RTD -80°C to100°℃ | Twos Complement | 7FFF | 8000 | 1 LSB1 |
| 28 | 120Ω Nickel RTD -80°C to100°℃ | Ohms | +200.64 | +066.60 | 10mΩ |

## Data Formats

| Range Code (Hex) | Input Range Description | Data Formats | Maximum Specified Signal | Minimum Specified Signal | Displayed Resolution |
| - | - | - | - | - | - |
| 29 | 120Ω 0°℃ to 100℃ Nickel RTD | Engineering Units | +100.00 | +000.00 | 0.01°℃ |
| 29 | 120Ω 0°℃ to 100℃ Nickel RTD | % of FSR | +100.00 | +000.00 | 0.01% |
| 29 | 120Ω 0°℃ to 100℃ Nickel RTD | Twos Complement | 7FFF | 8000 | 1 LSB1 |
| 29 | 120Ω 0°℃ to 100℃ Nickel RTD | Ohms | +200.64 | +120.00 | 10mΩ |
| 2A | Copper RTD 10 Ω@ 25℃ 0°℃ to 120°C | Engineering Units | +120.00 | +000.00 | 0.01℃ |
| 2A | Copper RTD 10 Ω@ 25℃ 0°℃ to 120°C | % of FSR | +100.00 | +000.00 | 0.01% |
| 2A | Copper RTD 10 Ω@ 25℃ 0°℃ to 120°C | TwosComplement | 7FFF | 8000 | 1LSB1 |
| 2A | Copper RTD 10 Ω@ 25℃ 0°℃ to 120°C | Ohms | +13.665 | +09.043 | 1 mΩ |
| 2B | Copper RTD 10 Ω@0℃ 0°℃ to 120°C | Engineering Units | +120.00 | +000.00 | 0.01°℃ |
| 2B | Copper RTD 10 Ω@0℃ 0°℃ to 120°C | % of FSR | +100.00 | +000.00 | 0.01% |
| 2B | Copper RTD 10 Ω@0℃ 0°℃ to 120°C | Twos Complement | 7FFF | 8000 | 1 LSB1 |
| 2B | Copper RTD 10 Ω@0℃ 0°℃ to 120°C |  | +15.050 | +10.000 | 1 mΩ |

## Note

IResolution is one LSB of 16 bits.

| Range Code (Hex) | Output Range Description | Data Formats | Maximum Specified Signal | Minimum Specified Signal | Output Resolution |
| - | - | - | - | - | - |
| 30 | 0 to 20mA | Engineering Units | 22.000 | 00.000 | 1.5 μA |
| 30 | 0 to 20mA | % of FSR | +110.00 | +000.00 | 2μA |
| 30 | 0 to 20mA | Hexadecimal Binary | FFF | 000 | 5μA |
| 31 | 4 to 20 mA | Engineering Units | 22.000 | 00.000 | 1.5 μA |
| 31 | 4 to 20 mA | % of FSR | +112.50 | -025.00 | 1.6 μA |
| 31 | 4 to 20 mA | Hexadecimal Binary | FFF | 000 | 4 μA |

<!-- image -->

Analog Input Module Calibration

## Calibration Procedure

All 6B Series analog input and output modules are calibrated at the factory and generally do not need any recalibration. If recalibration is required, follow the analog input module or analog output module calibration procedures described in this appendix.

NOTE: 6B11HV, 6B12HV, 6B13HV Modules -These m0dules are identical to the 6B11, 6B12 and 6B13 modules, except for a higher Input-to-Output Isolation rating of 2500 V rms (vs. the "non-HV" rating of 1500 V rms). All 6B11, 6B12 and 6B13 information in this manual is applicable to the 6B11HV, 6B12HV and 6B13HV respectively, unless specifically stated otherwise.

To Calibrate an analog input module, perform the following steps.

1. Make sure that the module being calibrated is installed in a 6B series backplane.
2. Apply power to the backplane using a +5 V dc power supply, and let the module warm up for 30 minutes. Ambient temperature should be approximately +25°C.
3. If required, configure the module for the input range you are calibrating it to.
4. 4a. For 6B11 and 6B12 modules, apply the appropriate calibration voltage to the screw terminals on the +IN and -IN inputs, as shown in Figure C-1.

## Calibration Procedure

Figure C-1. Applying Calibration Voltage

<!-- image -->

Table C-1 lists calibration voltages for all input ranges.

TableC-1.CalibrationVoltage

| Module | Input Range Code (Hex) | InputRange | Calibration Voltage |
| - | - | - | - |
| 6B11 and | 00 | ±15 mV | +15 mV |
| 6B11HV | 01 | ±50mV | +50mV |
|  | 02 | ±100 mV | +100 mV |
|  | 03 | ±500mV |  |
|  | 04 | ±1 V | +1V |
|  | 05 |  | +5V |
|  | 06 | ±20 mA | +20 mA1 |
|  |  | 23 thermocoupl 0.to.760C | 50mV |

Table C-1. Calibration Voltage (cont.)

| Module | Input Range Code (Hex) | Input Range | Calibration Voltage |
| - | - | - | - |
| 6B11 and 6B11HV (cont.) | OF | K thermocouple 0 to 1000°℃ | +50 mV |
| 6B11 and 6B11HV (cont.) | 10 | Tthermocouple -100 to²+400C | +22mV |
| 6B11 and 6B11HV (cont.) | 11 | E thermocouple 0 to 1000°C | +80 mV |
| 6B11 and 6B11HV (cont.) |  | Rthermocouple 500to1750C | +22mV |
| 6B11 and 6B11HV (cont.) | 13 | S thermocouple 500 to 1750°C | +22 mV |
| 6B11 and 6B11HV (cont.) |  | Bthermocouple 500to1800C | +15mV |
| 6B12 and 6B12HV | 07 | ±50V | +50 V |
| 6B12 and 6B12HV | 08 | ±10 | 10 |
| 6B12 and 6B12HV | 60 | ±5 V | +5 V |
| 6B12 and 6B12HV | OA | +1V |  |
| 6B12 and 6B12HV | OB | ±500 mV | +500 mV |
| 6B12 and 6B12HV | OC | ±150mV | 4150mV |
| 6B12 and 6B12HV | OD | ±20 mA | +20 mA1 |

Use a low noise precision voltage source, such as a Data Precision@ Model 8200 or equivalent. Since cold junction comd si rs   pe s pr s s nently calibrated at the factory, monometallic connections must be used when calibrating voltage and thermocouple ranges.

- 4b. For 6B13 modules, apply the appropriate span calibration resistance to the screw terminals using a 3-wire connection, as shown in Figure C-2.

Figure C-2. Applying Calibration Resistance

<!-- image -->

Table C-2 lists span calibration resistances for all input ranges.

## Calibration Procedure

## Table C-2. Calibration Resistance

| Input Range Code (Hex) | Input Range | Span Calibration Resistance | Offset Callbration Resistance |
| - | - | - | - |
| 20 | Pt,-100°C to 100°C α=0.00385 | 140Ω | 60Ω |
|  | Pt, 0°C to 100°C α=0.00385 | 1400 | 600 |
| 22 | Pt, 0°C to 200C α = 0.00385 | 200Ω | 60Ω |
| 23 | Pt, 0°C to 600°C α=0.00385 | 4400 | 600 |
| 24 | Pt,-100°Cto100°C α = 0.003916 | 140Ω | 60Ω |
| 25 | Pt,0°C to 100°C α=0.003916 | 140 | 600 |
| 26 | Pt, 0°C to 200°C α = 0.003916 | 200Ω | 60Ω |
| 27 | Pt, 0°C to 600°C α=0.003916 | 4400 | 600 |
| 28 | Ni, -80°C to 100%℃ | 200Ω | 60Ω |
| 29 | N1,0°Cto 100°C | 2000 | 600 |
| 2A | Cu (10 Ω @ 25℃) 0°C to 120℃ | 15Ω | 10Ω |
| 2B | Cu(10@0C) 0°Cto120C | 150 | 100 |

Use a precision resistance decade box or discrete precision resistors with these values: 10 Ω,15 Ω, 60 Q,140 Ω, 200 Ω, and 440 Ω. The accuracy of calibration depends on the absolute accuracy of the resistor.

## Analog Output Module Calibration

Note: You must apply the voltage/resistance for at least 1 s before issuing the Span Calibration command, and you should hold it until the module acknowledges the command; this typically takes 150 ms.

5. Execute the Span Calibration command. Refer to the Span Calibration command in Chapter 4 for more information.
6. resistance to the screw terminals using a 3-wire connection, as shown in Figure C-2. Refer to Table C-2 for a list of offset calibration resistances for all input ranges.

Note: You must apply the resistance for at least 1 s before issuing the Offset Calibration command, and you should hold it until the module acknowledges the command; this typically takes 150 ms.

- 7.Execute the Offset Calibration command. Refer to the Offset Calibration command in Chapter 4 for more information.

To calibrate an analog output module, perform the following steps:

1. Make sure that the module that you are calibrating is installed in a 6B Series backplane.
2. Apply power to the backplane using a +5 V dc power supply, and let the module warm up for 30 minutes. Ambient temperature should be approximately +25°℃.

3. Attach either a 5-digit milliammeter or a 5-digit voltmeter with a shunt resistor (250 Ω, 0.01%, 10 ppm) to the appropriate module. Refer to Figure C-3.
4. Execute an Analog Data Out command with an output value of 4 mA. The module's output will be approximately 4 mA.
5. Execute the Trim Calibration command as often as necessary until the output current is equal to exactly 4 mA.
6. Execute the 4 mA Calibration command to indicate that the present output current is exactly 4 mA.
7. Execute an Analog Data Out command with an output value of 20 mA. The module's output will be approximately 20 mA.

Figure C-3. Attaching Meter to Analog Output Module

<!-- image -->

## Calibration Procedure

8. Execute the Trim Calibration command as often as necessary until the output current is equal to exactly 20 mA.
9. Execute the 20 mA Calibration command to indicate that the present output current is exactly 20 mA.

Note: Make sure that you perform the entire procedure. You must calibrate both the 4 mA output current and the 20 mA output current.

<!-- image -->

## General Troubleshooting

## Troubleshooting

This appendix contains general troubleshooting information and a procedure to follow if you have difficulty communicating with a6BSeriesmoduleor6B50digital1/Oboard.

Table D-1 lists general symptoms and possible solutions for problems you may have when using 6B Series modules and 6B50 digital 1/O boards. If, after checking out the following troubleshooting information, the module or board still fails to operate properly, contact your local Analog Devices sales office.

Table D-1. Troubleshooting a 6B Series System

| Symptom | Possible Cause | PossibleSolution |
| - | - | - |
| Module orboard does not respond to host. | The RS-485 cable may be loose or not connected properly. | Check the cable connection. Refer to Connecting Multiple Backplanes and BoardsinChapter 2 formore information. |
| Module orboard does not respond to host. | The extenal power suoply is not attached or is not supplying power. | Check the power supply. Refer to Connecling the Power Supply in Chapter 2 for more information. |
| Module orboard does not respond to host. | You are sending a command to a module orboard whose address does not exist. | Check the syntax of the command and the configuration of the module or board. Refer to Chapters 3 and 4 for more information. |
| Module orboard does not respond to host. | You are using an incorrect baud rate. | Verify that the baud rate is the same for themodule orboard and the host computer |

Table D-1. Troubleshooting a 6B Series System (cont.)

| Symptom | Possible Cause | Possible Solutlon |
| - | - | - |
| Module or board is not operating properly. | The module or board is damaged or malfunctioning. | Contact your local Analog Devices sales office. |
| Module or board is not operating properly. | Vibration or loose connectipns, | Cushion the source ofyibration and tighten connections. |
| Module or board is not operating properly. | Incorrect wiring. | Check wiring. Refer to Chapter 2 for more information. |
| Module or board is not operating properly. | Missing or broken wires or cables. | Replace cables and wires |
| Module or board is not operating properly. | Overheating. | Control temperature;the ambient temperature should be less than 60°C. |
| Module or board is not operating properly. | lectmical noise | Control electromagnetic interference through better cable shielding and planned ground connections. |
| Module or board is not operating properly. | High line resistance. | Use larger cable size (within 22-14 AWG range). |
| Erroneous data. | Application is not attached correctly | Rewre application. Refer to Application Wiring in Chapter 2 for more information |
| Erroneous data. | A module is out of calibration. | Perform the calibration procedure. Refer to Appendix C for more information. (Note that the 20 mA input range of a 6B11 analog input module uses an AC1381shuntresistormoduletoconvert the 20 mA input signal to a ±1 V input signal. Since each shunt resistor module has a tolerance of ±0.1%, you could experience a span error of up to that amount, even though the ±1 V range is precisely calibrated. If the ±0.1% of span error is too large for your application, calibrate the module and resistor as a mated pair.) |

## Troubleshooting

Table D-1. Troubleshooting a 6B Series System (cont.)

| Symptom | Possible Cause | Possible Solutlon |
| - | - | - |
| Yellow LED and green LED on 6B Series backplane or 6B50 board is continually on. | The 6B50boardor one or more of the modules on the6BSeries backplane may be faulty. | Removethe6B50board and the modules one ata time tolocate the faulty one. Begin testing on the last backplaneorboardwithboth LEDs on. |
| Green LED goes off | You may have blown fuseF1. | ReplacewithLittelfuse251.500,/:A (for single channel 6B Series backplanes)) Littelfuse251.005,5A (formultiple- channel 6B Series backplanes),or Littelfuse251.01.5,1/2A(for 6B50 digital 1/O boards). |
| 6B21 analog output module responds to all commands, but readbackindicates that no current is flowing. | The current loopis open | Check wiring. |
| When using the Search option on the 6B SeriesUtility/ Demo soflware, the soffware dcesn't recognize any of the modules or boards. | On some multispeed host computers, you cannot access the 6B utlity from a diskette. | Copy the 6B utility into an appropriate directory on your hard disk and access the 6B utility from there. |
| A TIMEOUT error occurs when using the 6B Series Utility/ Demo software. | Memory-resident pro- gramsmaybeinterfer- ing with communication tothe6BSeriesmodules and boards. | Remove the memory-resident programs and try again. |
| A TIMEOUT error occurs when using the 6B Series Utility/ Demo software. | communcation mter faces, such as modems, may not be working properly with the 6B Senes modules and boards because the 6B Series Uulity/Demo software's timeout period is not long enough. | Use the 6BSenies Utility/Demo software wthout the communication interfaces, or try other software. |

## Troubleshooting

Troubleshooting If your host computer is having difficulty communicating with Communications a 6B Series module or 6B50 board, you can perform the following procedure with one module or board, and then continue with additional modules and boards you may have:

Note: This procedure uses DEBUG, which is normally included with the DOS operating system. It is assumed that DEBUG is located in the DOs directory and that an appropriate path is provided. For more information on DEBUG, refer to your DOS documentation.

1. From the DOS prompt, enter the following:

DEBUG &lt;Enter&gt;

The system displays a hyphen (-), which is the DEBUG prompt.

2. At the DEBUG prompt, enter the following:

D 40:0 L 4 &lt;Enter&gt;

The system displays one of the following messages:

0040:0000 F8 03 00 00Indicates thatyou have one serial communication port set up as COM1. If this is correct, go to step 3. If this is incorrect, check the configuration of your communication ports; refer to Attaching the Host Computer in Chapter 2.

0040:0000 F8 03 F8 02 Indicates that you have two serial communication ports set up as COM1 and COM2. If this is correct, go to step 3. If this is incorrect, check the configuration ofyour communicationports;refer toAttachingtheHost Computer in Chapter 2.

0040:0000F80200001

Indicates that you have one serial communication port set up as COM2. If you are using only one serial communication port, it must be set up as COM1. Check the configuration of your communication ports, and reconfigure, if necessary; refer to Attaching the Host Computer in Chapter 2.

Note: If you are using serial communication ports other than COM1 and COM2, the messages displayed may be different. Before continuing, verify that you are using your serial communication ports correctly.

3. Disconnect the RS-232C cable from the 6B Series backplane or board, and short pins 2 and 3 on the male connector together.
4. Enter the following to return to the DOS prompt:

Q &lt;Enter&gt;

## 5. At the DOS prompt, enter the following BASIC program:

```
10 OPEN "COM1:9600,N,8,1,Cd,dS,CS,rS" FOR RANDOM AS 1 20 30 IF b$ = "-1" THEN GOTO 100 40 Sa+#=S（ 50 PRINT A$ 60 PRINT #1,A$ 70 INPUT #1,C$ 80 PRINT C$ 90 GOTO20
```

- 100 END

Note: This program assumes you are using COM1. If you are using COM2, change COM1 in line 10 to COM2.

6. Run the BASIC program.

The system displays the following prompt:

Input address of module (hex AA)

7. Enter any character at the prompt.

The character you entered should be displayed on the screen. If not, press &lt;Control/Break&gt; to exit the program, and check the cable and serial communication port for any problems.

8. Disconnect the short between pins 2 and 3 on the male connector, and reconnect the RS-232C cable to the 6B Series backplane or board.
9. If you are testing a 6B Series module, install the module in the leftmost position on a backplane and install the configuration jumper (W1).

If you are testing a 6B50 board, install the configuration jumper (W1) in position AB.

10. Run the BASIC program again, entering O0 at the prompt (00 indicates module address 0oH).

The response from the module or board should be displayed on the screen. If the module or board does not respond, a wire may be crossed within the RS-232C cable, the module or board may be powered incorrectly, or the module or board may be defective.

E

## Summary of Commands

Table E-1 contains a list of all commands in the 6B Series command set arranged by syntax. Table E-2 contains a list of all commands in the 6B Series command set arranged by module/board. Refer to Chapters 3 and 4 for a detailed description of these commands.

Table E-1. Summary of Commands (by Syntax)

| Command Syntax | Command Name | Modules/BoardsUsed |
| - | - | - |
| #** | Synchronized Sampling | 6B11 analog input module 6B12 analog input module 6B50 digital 1/O board |
|  | Analog Data In | Analog input modules |
| #AA(data) | Analog Data Out | Analog output modules |
| #AABB(data) | Digital Data Out | 6B50digital1/O board |
| $AAO | Span Calibration 4 mA Calibration | Analog input modules Analog output modules |
| $AAI | Offset Calibration 20mA Calibration | Analog input modules Analog output modules |
| $AA2 | Configuration Status | Analog input modules Analog output modules 6B50 digital 1/O board |
| $AA3 | CJC Status | Analog input modules |
| $AA3(#of counts) | Trim Calibration | Analog output modules |

Table E-1. Summary of Commands (by Syntax) (cont.)

| Command Syntax | Command Name | Modules/BoardsUsed |
| - | - | - |
| $AA4 | Read Synchronized Data Start-up Output Current Configuration | 6B11 analog input module 6B12 analog input module 6B50 digital 1/O board Analog output modules |
| $AA5 | Reset Status | Analog output modules 6B50 digital 1/O board |
| $AA6 | LastValue Readback Digital Data In | Analog output modules 6B50 digital 1/O board |
| $AA8 | Curent Readback |  |
| %AANNTTCCFF | Configuration | Analog input modules Analog output modules 6B50 digital 1/O board |

## Summary of Commands

Table E-2. Summary of Commands (by Module/Board)

<!-- image -->

| Module/Board | Command Syntax | Command Name | Description |
| - | - | - | - |
| Analog Input Modules | #AA | Analog Data In | Returns the input value from a specified analog input module in the currently configured data format. |
| Analog Input Modules | %AANNTTCCFF | Configuration | Allows you to set the address, input range,baud rate,data forat, checksum status, and/ or integration time for an analog input module |
| Analog Input Modules | $AAO | Span Calibration | Allows you to calibrate an analog input module to correct for gain errors. |
| Analog Input Modules | A | Offset Calibration | Allows you to calibrate a 6B13  analog input module to correct for offset errors. |
| Analog Input Modules | #** | Synchronized Sampling | Instructs all 6B11 analog input modules,6B12 analog input modules, and 6B50 digital 1/O boardstosampletheirinput valuesimmediately and simultaneously and thenstore these values in a special register. |
| Analog Input Modules |  | Read Symchronized Data | Retums the value stored by a speaified module during the Synchronized Sampling command |
| Analog Input Modules | $AA2 | Configuration Status | Allows you to read the configuration of a specified analog input module. |
| Analog Input Modules |  | CJC Status | Allows you to read the value of the CJC sensor for a specified 6B11 analog input module |

## Summary of Commands

Table E-2. Summary of Commands (by Module/Board) (cont.)

<!-- image -->

| Module/Board | Command Syntax | Command Name | Description |
| - | - | - | - |
| Analog Output Modules | #AA(data) | Analog Data Out | Specifies an output value to be used by a specified analog output module. |
| Analog Output Modules | %AANNTTCCFF | Configuration | Allows you to set the address, Output range, baud rate, data format, slew rate, and /or checksum status for an analog output module |
| Analog Output Modules | $AA4 | Start-up Output Current Configuration | Allows you to store the output value of a specified analog output module; the value is used asthe start-up current whenever themodule is powered up. |
| Analog Output Modules | $AA3 | Inm Calibration | Usedwiththe4mACalibration command and 20 mA Calibra- tion command to calibrate a specified analog output module |
| Analog Output Modules | $AAO | 4 mA Calibration | Usedwith theTrim Calibration command and 20 mA Calibra- tion command to calibratea specified analog output module. |
| Analog Output Modules | SAAI | 20mA Calibration | Used with the Trim Calibration commandand4mACalibration command to calibrate a specified analog output module. |
| Analog Output Modules | $AA2 | Configuration Status | Allows you to read the configuration of a specified analog output module. |
| Analog Output Modules |  | Last Value Readback | Returns either the last value sent to a specified analog output module by the Analog Data Out command or the start-up output current. |

Table E-2. Summary of Commands (by Module/Board) (cont.)

| Module/Board | Command Syntax | Command Name | Descriptlon |
| - | - | - | - |
| Analog Output Modules (cont.) | $AA8 | CurrentReadback | Returns themeasuredvalue of thecurrentflowingthrough the current loop. |
| Analog Output Modules (cont.) | $AA5 | ResetStatus | Indicates whether a specified analog output modulewasreset after you last executed this command |
| Digital 1/O | $AA6 | Digital Data In | Returns the input value from ports A, B, and C on a specified 6B50 digital·1/O board. |
| Digital 1/O | #AABB(data) | Digital Data Out | Writes a specified output value to a port, or a channel within a port, on a specified 6B50 digital 1/O board |
| Digital 1/O | AANNTTCCFF | Configuration | Allows you to set the address, baud rate, and/or checksum status for a 6B50 digital 1/O board. |
| Digital 1/O |  | Synchronized Sampling | Instructs all 6B11 analog input modules, 6B12 analog input  modules, and 6B50 digital 1/Q boards to sample their input values immediately and simultaneously and then store these values in a special register. |
| Digital 1/O | $AA4 | Read Synchronized Data | Returns the value stored by a specified 6B50 digital 1/O board during the Synchronized Sampling command. |
| Digital 1/O | $AA2 | Configuration Status | Allows you to read the configuration of a specified 6B50 digital 1/Oboard |
| Digital 1/O | $AA5 | Reset Status | Indicates whether a specified 6B50 digital 1/O board was reset after you last executed this command. |

## F

## Reading Input Data

## Sample Programs

This appendix contains sample programs that you can refer to when developing programs for communication to any 6B Series product.

Additional 6B sample programs (i.e., Visual Basic Program, using Custom Controls) are available from the Bulletin Board System (BBS). They may be obtained by dialing 617-461-4361 (8 Data Bits; 1 Stop Bit; No Parity; 1200/2400/4800/9600/14.2 K Baud.)

The program in this section is written in BASIC and uses a command/response routine to monitor 20 6B11, 6B12, and 6B13 modules and report the present input value of each.

You can change any of the 6B command parameters in the program to accommodate other commands or 6B devices, as described in Chapters 3 and 4. In addition, you can change the file numbers, communication ports, and baud rate. However, for successful communication to occur, do not change the parameters in the "OPEN COM" statement (n,8,1,cs,ds,rs,cd).

Use only uppercase characters when sending commands containing characters. Uppercase and lowercase characters differ in their ASClI equivalent codes, and 6B modules and boards respond only to the proper arrangement of AsCII codes, as described in Chapter 4.

```
20CLS:KEY OFF:KEY (10）ON:ON KEY (10）GOSUB 250:ON ERROR GOTO 280 35 5'Set up the com port as CoMl: and baud rate as 9600 40 PORT$="cOm1:":BAUD$="9600" 50 60 LOCATE1,10:PRINT"Module HEX Module" 70 LOCATE 2,10:PRINT "Number Address Reply" 80 85 'Open file #l as the com port and set communication parameters 90 OPEN PORT$+BAUD$+",n,8,1,CS,rS,Cd,ds" FOR RANDOM AS #1 100 FOR MODNUM=0 TO 19 105 'Convert the module address to a HEx value and assure the address has 2. characters 115 5'Assemble a DATA command for the current module address 120 CMD$="#"+MODNUM$ 125 'Output the command to 6B via the com port as a string value 130E PRINT #1,CMD$ 140 150 TIMOUT=TIMOUT+1 155 'If no data appears in the com port buffer and the timeout counter is less than 1oo, go back and wait again; if data has appeared or if the timeout counter limit is met,then proceed 160 i xa,  o d  a   s  o , otherwisegoandgetthedata valuefromthecomport buffer 170 IF EOF(1）THEN REPLY$=" "ELSE INPUT #1,REPLY$ 180 190 LOCATE（MODNUM+4），10:PRINT USING "####";MODNUM;: 200 PRINT SPC(8）MODNUM$;: 205 'Print the reply 210 PRINT SPC(14); REPLY$ 220 NEXT MODNUM 230 240 GOTO100 250 CLOSE #1 260 LOCATE25,1:PRINTSPC(40); 270 END 275 'Simple error handling routine; if error occurs, restart program 280RUN
```

## Using a Modem

The program in this section is written in Microsoft QuickBASIC? version 4.5 and demonstrates the acquisition of thermocouples.

```
CLS DIM A$ (4) 0#=()$0#=()$:"0#=()$0#=(0）$ OPEN "COM1:2400,n,8"FOR RANDOM AS #1 LOCATE 5，35:COLOR 14:PRINT "DIALING" PRINT #1，"ATDT9,123-4567":REM USE APPROPRIATE TELEPHONE NUMBER INPUT #1，B$:INPUT #1，B$ CLS :COLOR 15 LOCATE 10， 20 PRINT B$: COLOR 2 FOR I=1TO20000:NEXTI CLS:COLOR14 LOCATE 2，32: PRINT "6B SUBSYSTEM" COLOR 11 START: LOCATE 13, 14 FORX=0TO3 Z$ = INKEY$ PRINT #1， A$(X) INPUT #1,C$ C$ = MID$(C$， 2， 7) PRINT CS;1 IF （Z$ = "S" or Z$ = "s"） GOTO ABORT NEXT GOTOSTART ABORT: FOR W=1TO 20000:NEXT W PRINT #1，"+++";:FOR W=1TO 20000:NEXT W PRINT #1，"ATH" CLS:COLOR 7:END
```

.

f.-.:&lt;

<!-- image -->

## Source for Common Parts and Accessories

This appendix provides information on where to find some of the most common parts and accessory items associated with a 6B Series system. Table G-1 lists the parts and the manufacturers' part numbers. Analog Devices, Inc. makes no claims about the availability and quality of parts purchased through the vendors listed below. This information is listed for your convenience only.

Table G-1.Common Parts and Accessories for the 6BSeriesSystem

| Part Descriptlon | Part Number | Company |
| - | - | - |
| Cables |  |  |
| RS-232C cables (6B | AC1382 | Analog Devices, Inc. (800) 426-2564 |
| backplane/board to host computer) | AC1385 |  |
| 6B backplane/board to DB-16 or DB-24 Digital I/O Backplane | CAB-03 |  |
| CJC sensor | AC1361 | Analog Devices, Inc (800)426-2564 |
| Fuses |  |  |
| /2 A pico-fuse | 251.500 | Littelfuse, Inc. 800E.Northwest Highway Des Plaines, IL 60016 (708) 824-1188 |
| 5 A pico-fuse | 251.005 |  |
| 1 1/2 A pico-fuse | 251.01.5 |  |

## Common Parts and Accessories

Table G-1. Common Parts and Accessories for the 6B Series System (cont.)

| Part Description | Part Number | Company |
| - | - | - |
| Jumper clips Package of 10 jumper clips (0.1 inch) Jumper clip (0.1 inch) | AC1344 | Analog Devices Inc. (800) 426-2564 |
| Power line cord | 531-220-2 | Amp Incorporated (800) 522-6752) |
| Analog Devices lnc. (800)426-2564 | Analog Devices lnc. (800)426-2564 | Analog Devices lnc. (800)426-2564 |
| Power Supplies 1 A power supply 5 A power supply 5 A power supply | Model955 Model PWR-01 Model 977 | Analog Devices, Inc. (800) 426-2564 |
| Rack-mountkit | AC1380 （800）426-2564 | AC1380 （800）426-2564 |
| Rail mounting assemblies Base element with snap foot Side element | UM-BEFE #2955564 UM-SE #2955593 | Phoenix Terminal Blocks, Inc. P.O. Box 4100 Harrisburg, PA 17111-0100 (717) 944-1300 |
| Base element | UM-BE #2955577 | Phoenix Terminal Blocks, Inc. P.O. Box 4100 Harrisburg, PA 17111-0100 (717) 944-1300 |
| Connections pins Resistors 50Q current 多 conversion resistor, RS-485communication cards (Optically-isolated) | #2955580 AC1381 PLCP0054 | AnalogDevices, （800)426-2564 ControlandDataTechnologies 327SouthWalnutStreet Beaver, PA 15009 (412) 775-3456 |
| cards: for ISA forPCMCIA! | AT-485 PCMCLA-485 | 6504BridgePointParkway Austin,TX78730-5039 (512)794-0100 |

## Common Parts and Accessories

Table G-1. Common Parts and Accessories for the 6B Series System (cont.)

| Part Description | Part Number | Company |
| - | - | - |
| Software packages | LabVIEW LabWindows LabWindows/CVI BridgeVIEW | National Instruments 6504 Bridge Point Parkway Austin,TX78730-5039 (512) 794-0100 |
| Software packages | Genesis Conitrol Serles Winworks | Iconic,Inc. 100FoxboroughBoulevard Foxborough,MA02035 Spig.4 |
| Software packages | Paragon TNT | Intec Controls Corp. 55WestStreet Walpole, MA 02081 (508) 660-1221 |
| Software packages | FIX-DMACS FIX-MMI 3.1 | Intellution One EdgewaterDrive Norwood,MA02062 (617)769-8878 |
| Software packages | Notebook NotebookPro Control ControlPro | Labtech 400 Research Drive Wilmington, MA 01887 (508) 657-5400 |
| Software packages | AIMAX-PLUS AIMAX-WIN | TA Engineering 1150MoragaWay Moraga,CA94556 (510)376-850009 |
| Software packages | FlexPro | Geitmann GmbH Froendenberger Strasse 115 58706MendenGERMANY (49 2) 373 5093 |
| Software packages | DDE-AD6B (Dynamic Data Exchange) | KEPware,I Inc. 25Bridge Street Yarm0uth,ME04096 (207) 846-5881 * |

<!-- image -->

H

## Technical Diagrams

This appendix contains diagrams of the layouts and mechanical dimensions of 6B Series modules, backplanes, boards, and accessories. Note that the dimensions are given in inches first, followed by millimeters in parentheses.

Figure H-1.Mechanical Dimensions of the 6BSeriesModule

<!-- image -->

Figure H-2. Mechanical Dimensions of the 6B Series Module, showing location of socket pins and hold down screw

<!-- image -->

Figure H-3. Mechanical Dimensions of the 50 Ω CurrentConversionResistor,ModelAC1381

<!-- image -->

Figure H-4. Mechanical Dimensions of the CJC Sensor, ModelAC1361

<!-- image -->

<!-- image -->

## Notes

1NCindicates thatthescrewterminal isnotinternallyconnected to the power supply.

2Model977isshippedwithshortingbarsbetween+out +sense terminals and-out/-sense terminals.These must beinplacefornormaloperation.

Figure H-5. Mechanical Dimensions ofModels955and977PowerSupplies

## Technical Diagrams

<!-- image -->

<!-- image -->

| PIN | PIN-OUT |
| - | - |
| 1 | ACLINE |
| 2 | ACNEUTRAL |
| 3 | -SENSE |
| 4 | +5VRETURN |
| 5 | +5VOUT |
| 6 | +SENSE |
| 7 | NC |

## NOTE:

- 1.DIMENSIONS ARE SHOWN IN INCHES AND(mm)
- 2.MODELPWR-01IS SHIPPEDWITHSHORTINGBARS ACROSS-SENSE/+5VRETURNTERMINALSAND +SENSE/+5VOUTTERMINALS.

FigureH-6.Mechanical Dimensions of Model PwR-01Power Supply

## Technical Diagrams

Figure H-7. 6BP01-1 Backplane Layout

<!-- image -->

Figure H-8. 6BP01-2 Backplane Layout

<!-- image -->

## Technical Diagrams

Figure H-9. 6BP04-1, 6B04HV-1, 6BP04-2 and 6BP04HV-2 Backplane Layout

<!-- image -->

Figure H-10.6B50-1 and 6B50-2 Board Layout

<!-- image -->

## Technical Diagrams

Figure H-11. 6BP16-1 and 6BP16-2 Backplane Layout

<!-- image -->

## Technical Diagrams

Figure H-12.AC1380 Rack Mount Dimensions

<!-- image -->

## Channel Scanning Rates

The overall speed of communications between the host computer and a 6B Series system, will depend upon three selectable settings; (1) Baud Rate, (2) Checksum, (3) Output Data Format. In general, the fastest communication - 179 channels per second - will be achieved if checksum is disabled, baud rate is set at 19.2 K baud and twos complement format is selected. To determine the specific communication rate for other settings, refer to TablesI-1 throughI-4.

| Checksum Disabled | Table I-1 lists the time for one command/response (in ms) as a function of Baud Rate and Data Format/Command. Table I-2 lists the overall channel scanning rate (in channels per second), also as a function of the Baud Rate and Data Format/Command. |
| - | - |
| Checksum Enabled | Table I-3 lists the time for one command/response (in ms) as a function of Baud Rate and Data Format/Command. Table I-4 lists the overall channel scanning rate (in channels per second) also as a function of the Baud Rate and Data Format/Command. |

## Channel Scanning Rates

Table I-1. Time for One Command/Response, with Checksum Disabled.

|  |  |  | Timefor OneCommand/Response(ms) | Timefor OneCommand/Response(ms) | Timefor OneCommand/Response(ms) | Timefor OneCommand/Response(ms) | Timefor OneCommand/Response(ms) | Timefor OneCommand/Response(ms) | Timefor OneCommand/Response(ms) |
| - | - | - | - | - | - | - | - | - | - |
| Command | Format ndino | Characters Total | 300 | 600 | 1200 | 2400 | 4800 | 9600 | 19200 |
| Data | Eng. Units | 13 | 374 | 188 | 94 | 48 | 24 | 13 | .7 |
| Data | Twos Comp. | 10 | 294 | 148 | 74 | 88 | 19 | 10 | 6 |
| Data | % of FS | 13 | 374 | 188 | 94 | 48 |  | 13 | 7 |
| Configuration | n/a | 16 | 627 | 413 | 307 | 253 | 227 | 213 | 207 |
| Calibration | n/a | 9 | 440. | 320 | 260 | 230 | 21.5 | 208 | 204 |
| Status | n/a | 15 | 428 | 214 | 108 |  | 28 | 14 | 8 |
| CJC Data | Eng. Units | 14 | 573 | 387 | 293 | 247 | 223: | 212 | :206 |

TableI-2. Channel Scanning Rate,with ChecksumDisabled.

|  |  |  | ScanRate-ChannelsperSecond Baud Rate | ScanRate-ChannelsperSecond Baud Rate | ScanRate-ChannelsperSecond Baud Rate | ScanRate-ChannelsperSecond Baud Rate | ScanRate-ChannelsperSecond Baud Rate | ScanRate-ChannelsperSecond Baud Rate | ScanRate-ChannelsperSecond Baud Rate |
| - | - | - | - | - | - | - | - | - | - |
| Command | Format Output | Characters Total | 300 | 600 | 1200 | 2400 | 4800 | 9600 | 19200 |
| Data | Eng. Units | 13 | 3 | 5 | 11 | 21 | 41 | 79 | 146 |
| Data | Twos Comp. | 10 |  | 7 | 13 | 27 | 52 | 86 | 179: |
| Data | % of FS | 13 |  | 5 | 11 | 21 | 41 | 79 | 146. |
| Configuration | n/a | 16 | 2 | 2 |  | 4 | 4 | 5 | 5 |
| Calibration | n/a | 9 | 2 |  | 4 | 4 | 5 | 5 | 5 |
| Status | n/a | 15 | 2 | 5 | 9 | 18 | 98 | 70 | 130 |
| CJC Data | Eng. Units | 14 | 2 | 3 | 3 | 4 | 4 | 5 | 5 |

## Channel Scanning Rates

TableI-3.TimeforOneCommand/Response,withChecksumEnabled.

|  |  |  | Time-for OneCommand/Response (ms) | Time-for OneCommand/Response (ms) | Time-for OneCommand/Response (ms) | Time-for OneCommand/Response (ms) | Time-for OneCommand/Response (ms) | Time-for OneCommand/Response (ms) | Time-for OneCommand/Response (ms) |
| - | - | - | - | - | - | - | - | - | - |
|  |  |  | Baud Rate | Baud Rate | Baud Rate | Baud Rate | Baud Rate | Baud Rate | Baud Rate |
| Command | Format indino | Characters Total | 300 | 600 | 1200 | 2400 | 4800 | 9600 | 19200 |
| Data | Eng. Units | 17 | 481 | 241 | 121 | 61 | 31 | 16 | 9 |
| Data | Twos Comp. | 14 | 401 | 201 | 101 | 51 | 26 | 14 | 7 |
| Data | % of FS | 17 | 481 | 241 | 121 | 61 | 31. | 16 | 6 |
| Configuration | n/a | 20 | 733 | 467 |  | 267 | 233 | 217 | 208 |
| Calibration | n/a | 13 | 547. | 373 | 287 | 243 | 222 | 211 | 205 |
| Status | n/a | 19 | 534 | 268 | 134 | 89 | 34 | 18 | 9 |
| CJC Data | Eng. Units | 18 | 680 | 440 | 320 | 260 | 230 | 215 | 208 |

TableI-4. Channel Scanning Rates,with Checksum Enabled.

|  |  |  | ScanRate-ChannelsperSecond | ScanRate-ChannelsperSecond | ScanRate-ChannelsperSecond | ScanRate-ChannelsperSecond | ScanRate-ChannelsperSecond | ScanRate-ChannelsperSecond |  |
| - | - | - | - | - | - | - | - | - | - |
| Command | indino Format | Total Characters | Baud Rate 300 | 600 | 1200 | 2400 | 4800 | 0096 | 19200 |
| Data | Eng. Units | 17 | 2 | 4 | 8 | 16 | 32 | 62 | 118. |
| Data | Twos Comp. | 14 | 2 | 5. | 10 | 20 | 38. | 74 | 138 |
| Data | % of FS | 17 | 2 | 4 | 8 | 16 | 32 | 62 | 118 |
| Configuration | n/a | 20 | 1 | 2 | 3 | 4 | 4 | 5 | 5 |
| Calibration | n/a | 13 | 2 |  | 3 | 4 | 5 | 5 | 5 |
| Status | n/a | 19 | 2 | 4 | 7 | 15 | 29. | 57 | 107 |
| CJC Data | Eng. Units | 18 | 1 | 2 | 3 | 4 | 4 | 5 | 5 |

## RS-232-C Interface

## 6B Implementation of RS-232-C

## RS-485 Interface

## RS-232/RS-485 Primer

RS-232-Cis an EIA standardforlow speed serial data commu nications. It is intended for relatively short distances (50 feet or less) and relatively low speed (19,200 bits per second or less). It is designed to interface a single communicating device to a host computer, and does not support multi-party connections

The 6B Series implementation is a simple three wire interface and will work with most computers with a serial port. The interface with the backplane utillizes only Pin 2 (Transmit) and Pin 3 (Receive), which must be connected one-to-one (not crossed) with the host interface. The only other connection required is ground, and Pin 7 is recommended for this purpose.

RS-485 is an EIA standard developed in 1983 for multidropped systems, and is an upgraded version of RS-422-A. It is designed for a data transmission over long distances in noisy enviornments using a twisted pair cable.

RS-485is similarto theRS-422standardin thatit utilizes a balanced, differential pair for data transmission. It differs from RS-422 by sharing one differential pair of wires for both transmitting and receiving. Since a RS-485 system cannot transmit and receive at the same time it is inherently halfduplex. RS-485 receivers have a common mode input range of - 7V to'12 V, which give them good noise rejection.

## 6B Implementation of RS-485

## 6BRepeater Operation

The RS-485 standard implemented with the 6B Series utilizes two twisted pair: one for differential data and the other for differential handshake (Request to Send).

Although the use of the RTS signal means that the RS-485 has two wire pairs instead of one, it solves two problems. First, it functions as a transceiver control line when connecting multidropped RS-485 units to RS-232, a standard that does not support multidrop operation. It also controls the direction of bckplane repeaters which extend the signal distance beyond the 4000 ft. limit to another 4000 ft.; and allows more than 32 nodes to be'multidropped (which is an RS-485 limitation). The alternative method of internal timing is dependent on baud rate and affected by delays.

All transactions on the network are initiated by the host (master), and respond to by the 6B module (slave) that is addressed. When the 6B modules are not transmitting, bias resistors enable the repeater transceivers (on the backplanes) away from the master, allowing the master to transmit to all slaves. When a 6B module recognizes its address in the command message, it asserts the RTS lines, which reverses the direction of all repeaters between it and the host. It can then go ahead and transmit the response which flows back to the host.

After the module has completed transmission of its reply it relinquishes the RTS lines and a new transaction can then be initiated by the host.

<!-- image -->

## K

EMC Compatibility

## Using 6B Series Modules to meet European Union Requirements

The 6B Series Signal Conditioning Subsystem has been tested and has passed the stringent "heavy industrial" requirements of the European Union's electromagnetic compatibility (EMC) directive.

In order to comply with the European Standards in a typical heavy industrial application we recommend the following setup:

1. The modules must be mounted on a standard 6B Series backplane.
2. The 6B backplane must be mounted inside a standard metal cabinet that fully encloses the modules on all sides. The cabinet must be earth grounded at a convenient point and good electrical contact between all side panels must be assured.
3. All wiring must be routed through a metal conduit or wire chase (flexible or rigid).
4. The conduit must be earth grounded and electrically connected to the cabinet.
5. Due to the low input levels, it is recommended that all input, output and power lines be shielded. The shields must be connected as described in Section 2 of this manual (Setup and Installation).

## European Union Requirements

FigureK-1. General Wiring Configuration

<!-- image -->

The 6B Series modules have been tested and certified according to the rigorous electromagnetic constraints of the EN50081-2 and EN50082-2 European Standards.A description of each test is given below, followed by Table K-1 listing the standards for each test. Table K-2 presents a summary of the actual test results.

In conformance withEN50081-2 and EN50082-2 standards,the following tests were conducted to comply with the requirements for CE certification.

1. Radiated RF Immunity The units were subject to a RF field using a log-periodic antenna, maintained at 10 V /m by an amplifier placed outside the RF chamber. The field was swept from a frequency of 80 MHz to 1 GHz, with a 1 KHz modulation. The frequency increment size was 0.2% of the current frequency and the settling time at each frequency was 2 seconds. The field strength was supervised by a RF field monitor located next to the cabinet holding the units. The amplifier was adjusted accordingly to maintain the 10 V/m field strength. The antenna was placed exactly 1 m from the units. Readings were taken for both horizontal and vertical polarizations. The outputs of the units under test dss e yn a aa e paroe m

## CE Certification Tests

## Test Description

- matrix scanner and a precision digital voltmeter. By subtracting the baseline reading taken with no RF field, the change was obtained and then expressed and stored as a percentage of span change. This test simulated the effect of system operation in an environment that is exposed to strong (heavy industrial) radiated electromagnetic waves.
2. Conducted RF Immunity The units were subject to conducted EMI via a RF generated signal resistively injected into the conductive layer of a standard flexible wire chase housing the wires from the system backplane. The point of contact was approximately 20 cm from the units. The field was swept from a frequency of 150 KHz to 80 MHz, with a 1 KHz modulation. The frequency increment size was 1% of the current frequency and the settling time at each frequency was two seconds. Ferrite beads were placed outside the RF chamber on the wires to ensure that the disturbance wasnotreflected tothe testmeasurementinstrumentation. As in the radiated RF immunity tests, the outputs of the units were scanned in and the percentage of span change wasstored.
3. Fast Transient Immunity All field wires external to the system console are subjected to and must withstand transients occurring within the normal environment of operation. The test configuration, routing field wires through a single wire chase, requires transient testing be applied to the wire chase; thus the conduit carrying the wires were placed in a metal enclosure for testing. Positive and negative polarities of 0.5 KV, 1 KV and 2 KV with 5 ns/50 ns rise/ fall times were capacitively injected into the conduit. The outputs were scanned before and after the transients and the percent of span change was calculated and stored. (The test instrumentation and supporting test equipment were removed from the proximity of the wires during the application of the transients to avoid damage to the test equipment.)

## European Union Requirements

4. Pulsed RF Immunity The units were subjected to radiated RF at 900 MHz,10 V/m,100% square wave modulated at 200 Hz inside the RF chamber using a log-periodic. About 180 readings were taken with a settling time of two seconds for each reading. Both vertical and horizontal polarizations were tested. Once again, the percentage of span change was calculatedandstored.
5. Magnetic Field Immunity The units were placed within two coils carrying current to generate a magnetic field of 30 A/m @, 50 Hz. The field strength was measured using a loop antenna and an oscilloscope. The units were placed in three configurations, X, Y and Z. relative to the magnetic field. The outputs of the units were scanned and the percentage of change calculated. This tested the units' behavior under stray magnetic fields.
6. ESD-Contact The units were subjected to the contact method following the human model by an ESD gun four times, using positive and negative polarities at 4 KV. The ESD was applied to the units' cases, mounting screws and the DB25 connector backshell. After exposure, the units were retested to ensure proper functionality.
4. 7.1 ESD - Air The units were subjected to the air discharge method following the human model by an ESD gun eight times, using positive and negative polarities at 2 KV, 4 KV, 6 KV and 8 KV. The ESD was applied to the units' cases, mounting screws and the DB25 connector backshell. After exposure, the units were retested to ensure proper functionality.
8. Voltage Surges Immunity Five positive and five negative 2 KV pulses with 1.2 μs/50 μs rise/fall times, each lasting 1 minute, were applied directly onto the shields at the input end of the field wiring. A capacitor was connected from shield to ground near the module end of the field wiring. When a particular shield was under test, it was ensured that its shield did not contact any other shields, forcing the surge to enter the unit.Theunitswereretested after exposure to ensureproperfunctionality.

## European Union Requirements

9. Emissions The units were tested for radiated and conducted emissions. The units were biased at maximum output and readings of field strength from 30 MHz to 1000 MHz in both. vertical and horizontal polarization were taken. Readings from the AC main of the DC power supply from 50KHzto30MHzwerealsotaken.

Table K-1. List of Tests

| No. | Test | Test Specification | Basic Standard | Test Setup | Criteria |
| - | - | - | - | - | - |
| 1 | Radiated RF Immunity | 80-1000 MHz 10 V rms Modulated,1 KHz, 80% | ENV 50140 | ENV 50140 | A |
| 2 | Conducted RF Immunity | 0.15 to80MHz 10Vrms 80% AM (1KHz) | ENV 50141 | ENV 50141 | A |
| 3 | Fast Transient Immunity | 1 KV, 2 KV | IEC 801-4 | IEC 801-4 | B |
| 4 | Pulsed RF Immunity | 900MHz 50% Duty Cycle, 200 Hz | ENV 50140 | ENV 50140 | A |
| 5 | Magnetic Field Immunity | 50Hz 30A/m | EN 61000-4-8 | 3EN61000-4-8 | A |
| 6 | ESD Immunity Contact | 4 Contact |  | EN 61000-4-2EN 61000-4-2 | B |
| 7 | ESD Immunity Air | 8 Air Discharge |  | EN 61000-4-2EN 61000-4-2 | B |
| 8 | Voltage Surge Immunity | 2 KV, 5 positive, 5 negative |  |  | B |
| 9 | Emissions | Radiated&Conducted |  |  |  |

## European Union Requirements

TableK-2.Summary of Tests

| No. | Test | Method | Criteria | Average Error* |
| - | - | - | - | - |
| 1 | Radiated RF Immunity | Modulated, vertical Modulated,horizontal | A A | 0.006% of span 0.015% of span |
| 2 | Conducted RF  Immunity |  | A | 0.002% of span |
| 3 | Fast Transient Immunity |  | B | Less than published specifications |
| 4 | Pulsed RF Immunity | Horizontal Vertical | A A | 0.002% of span 0.002% of span |
| 5 | Magnetic Field Immunity | X, Y, and Z direction | A | 0.003% of span |
| 6 | ESD Immunity Contact | Contact | B | Less than published specifications |
| 7 | ESD Immunity Air | Air | B | Less than published specifications |
| 8 | Voltage Surge Immunity |  | B | Less than published specifications |
| 9 | Emissions |  |  | Less than EN50082-2 limits |

L

32-BitDDE Server

## Understanding Dynamic Data Exchange

Dynamic Data Exchange is a feature of Windows that allows two programs to share data commands with each other. DDE can be thought of as a direct link between two application programs. In most cases, one application is providing some form of data (either text or graphics) to another application. The application that is the source of the data is called the "server" and the application that is receiving the data is called the "client".

A 32-Bit DDE Server (KEPDDE) software product with support for the 6B-Series of signal conditioning products is available from:

KEPware, Inc.

25 Bridge Street Yarmouth, Maine 04096 USA TEL: (207) 846-5881 FAX: (207) 846-5947 http:/ /www.kepware.com

KEPware's DDE Server (KEPDDE) allows any Microsoft Windows application that supports DDE to exchange data with PLCs or other industrial devices such as the 6B Series. Tag names are assigned to data locations in each external device. A link is established by sending the tag address and device specificdatafrom theDDEclient toKEPDDEvia the "ApplicationlTopic!Item" syntax used in DDE client/ server applications. From then on the link for that item will automatically be updated when the data changes.

## Understanding Dynamic Data Exchange

## KEPDDE Features

KEPware's32-Bit Analog Devices 6B Series Driver Supports multiple device networks through a single interface using installable device drivers.

Supports AdvancedDDE, FastDDE, XL\_Table and CF\_Text data formats.

Supports NetDDE.

Supports concurrent serial port and PC card configurations.

Supports up to eight serial port connections simultaneously.

Dynamic client to device tag assignment capability.

Programmable scan times for each item.

Data transmission to client applications only if it has changed sincethelast update.

Channel connections displayed graphically.

Real-timereporting of DDEconversationstatus.

Configuration wizards speed device and channel configuration.

On-line help provided.

Includes simulator driver and demo project to help get you started.

No hardware lock.

## Driver System Requirements

IBM Compatible PC running Windows 95 or Windows NT. KEPware Part #: DDE-AD6B32

## Understanding Dynamic Data Exchange

| Driver Features | The 6B Series driver works in conjunction with KEPware's (KEPDDE) to provide data exchange between DDE clients and Analog Devices 6B Series modules. Data update to the server only if it has changed since the previous update. Supports synchronous data acquisition. Supports communications through eight serial ports simultaneously. Includes wizards for easy device and communications configuration. Includes online help. |
| - | - |
| Supported Features | 6B11, 6B11HV, 6B12, 6B12HV, 6B13 and 6B13HV Analog Input Modules 6B21 Analog Output Modules 6B50Digital1/OModules |
| Driver System Requirements | IBM Compatible PC running Windows 95 or Windows NT and KEPDDE. |

## Index

## A

| Accessories G-1 to G-3 |
| - |
| Accessory panels, digital 1/O 1-4, 2-32 to 2-43 |
| Accuracy of analog input modules 1-2, 5-21 to 5-24 AC1380 2-8 |
| AC1381 2-16 AC1382RS-232C cable 2-2,2-21 to 2-23 |
| AC1385RS-232C cable 2-2,2-21 to 2-24 |
| Address configuration 2-6 analog input modules 3-2 analog output modules 3-10 6B50 digital1/O board 3-16 Analog Data In command 3-9,4-3 to 4-4 |
| Analog Data Out command 3-14,4-5 to 4-6 Analog input modules 1-2, 5-3 to 5-7 accuracy 1-2, 5-21 to 5-24 application wiring 2-29 to 2-32 calibration 3-10, C-1 to C-6 commands 3-1 to 3-10 configuration 3-1 to 3-9, 4-9 to 4-14 range accuracy 5-21 to 5-24 specifications 5-16 to5-18 |
| Analog output modules 1-4, 5-7 to 5-8 |
| application wiring 2-32 calibration 3-15,C-6 to C-8 commands3-10 to 3-15 configuration 3-10 to 3-15,4-15 to 4-18 specifications 5-19 to 5-20 Application wiring 2-29 current output 2-32 digitalI/O 2-32 to 2-44 |
| millivolt signals 2-29 |

## B

Backplanes 1-9

6BP04-1 1-11, H-8

6BP04-2 1-12, H-8

6BP01-1 1-9,H-6

6BP01-2 1-10,H-7

6BP16-1 1-13,H-9

6BP16-2 1-14,H-9

Baud rate codes 4-11,4-16,4-19,4-25

Baud rate configuration 2-6 to 2-7

analog input modules 3-3

analog output modules 3-11

6B50 digital1/Oboard3-16

Boards:see also 6B50 digital I/Oboards

6B50-1 1-6 to 1-7,H-8

6B50-2 1-6 to 1-7, H-8

Broadcast command: see Synchronized

Samplingcommand

Cables

AC1382 2-2,2-21 to 2-23

AC1385 2-2,2-21 to 2-24

CAB-03 2-37,2-40

CAB-02 2-33

RS-232C 2-21,2-22

CAB-03 ribbon cable 2-37,2-40

CAB-02ribbon cable 2-33

Calibration A-5 to A-6, C-1 to C-8 analog input modules 3-10, C-1 to C-6 analog output modules 3-15, C-6 to C-8

process current input signals 2-30 RTD signals 2-31 thermocouple signals 2-29 voltage signals 2-29

## M

| H |  |
| - | - |
| Handshaking 2-24, 5-10 Hardware requirements 2-2 | Maintenance configuration 2-16 Measuringcurrent 3-15,4-27 to 4-28 |
| Hexadecimal data format 3-13 High-level digital 1/O signals 2-36,2-38, 2-39,2-42 | Mechanical dimensions H-1 to H-11 Microcontroller (8052) 5-4, 5-7 Millivolt signals 1-3, 2-28 |
| Host computer 2-2 attaching to backplane/board 2-21 to 2-24 communicating with module or board 2-25 to 2-29 | Modem 2-26 to 2-29 cable connections 2-26 sample program F-3 switch settings 2-27 Modules 1-1 to 1-2,5-1 to 5-8,H-1, H-2 analog input 12,5-3 to 5-7, see also Analoginputmodules |
| Input range configuration 3-2 to 3-3 Installing modules  2-3 Integration time configuration 3-8 Isolation 1-2,1-4,2-26,2-36,2-39,5-1, | installing 2-3 6B11 1-3,1-15,1-16,2-5,5-4, see also Analog input modules 6B13 1-3,2-5,2-32,5-5 to 5-7,see also Analog input modules 6B12 1-3, 1-16, 2-5,5-4, see also Analog |
| J J2 connector 1-4,2-32 | Mounting a power supply 2-8, 2-21 Mounting a 6B Series backplane or board 1-17, 2-7 to 2-10 |
| Jumper (W1) 1-7, 1-16,A-4, A-5 | flush mounting 2-10 rack mount dimensions H-11 rack mounting 2-8 |
|  | rail mounting 2-9 to 2-10 Multidrop configuration 2-15, see also |
| Last Value Readback command 3-15, 4-36 to 4-37 | Connectingmultiplebackplanes andboards |
| Layouts H-1 to H-11 LEDs 1-8,1-17,2-20,2-25 to 2-26 Light emitting diodes: see LEDs | N |
| Linearization 5-4 | Network 1-8,1-17,5-9 to 5-13,see also Communication,Connecting multiple |
| Low-level digital 1/O signals 2-33, 2-35 |  |
|  | daisy-chain configuration 2-13 to 2-14 |
|  | backplanes and boards |
| Loads 2-12,5-12 |  |

| limitations 2-12 multidrop configuration 2-15 | R | R |
| - | - | - |
|  | Rack mounting: see Mountinga 6B Series backplaneorboard Rail mounting:seeMountinga 6BSeries backplaneorboard | Rack mounting: see Mountinga 6B Series backplaneorboard Rail mounting:seeMountinga 6BSeries backplaneorboard |
| OffsetCalibration-command3-10,4-38to 4-39 | Read backcommands:see CurrentReadback | Read backcommands:see CurrentReadback |
| Ohms data format 3-7 | command,LastValueReadbackcommand | command,LastValueReadbackcommand |
| Output range configuration 3-10 to 3-11 | Reading data 3-9,3-17,A-6, F-1 to F-2 | Reading data 3-9,3-17,A-6, F-1 to F-2 |
| Overrange capability 3-4, 3-6, 3-12, 3-13 | ReadSynchronizedDatacommand analog input modules 3-9, 4-40 to 4-42 6B50 digital 1/O board 3-17, 4-43 to 4-45 | ReadSynchronizedDatacommand analog input modules 3-9, 4-40 to 4-42 6B50 digital 1/O board 3-17, 4-43 to 4-45 |
| P | Repeaters:seeRS-485repeaters Replacing the fuse 2-20 to 2-21 | Repeaters:seeRS-485repeaters Replacing the fuse 2-20 to 2-21 |
| Parts, spare G-1 to G-3 Percent of FSR data format 3-5 to 3-6 Percent of span data format 3-12 to 3-13 | ResetStatuscommand 4-46 to 4-47 analogoutputmodules3-15 6B50digital1/Oboard3-18 | ResetStatuscommand 4-46 to 4-47 analogoutputmodules3-15 6B50digital1/Oboard3-18 |
| Pin assignments J2 connector 2-44 | Resetting abackplane orboard: seePower-up | Resetting abackplane orboard: seePower-up |
| 6B Series modules 5-2 | Resistor:seeCurrentconversionresistor Resolution 3-4,3-5,3-6,3-7,3-12,4-7,B-1 to | Resistor:seeCurrentconversionresistor Resolution 3-4,3-5,3-6,3-7,3-12,4-7,B-1 to |
| Power supply 1-8, 1-16, 2-2, 2-18 to 2-20, H-5 | B-5 | B-5 |
| connecting to backplanes and boards 2-19 to 2-20 current requirements 2-18 fall time 2-19 mounting 2-8, 2-21 rise time 2-19 selecting 2-18 to 2-19 specifications 5-25 Power-up 1-4, 1-5, 1-7,1-16,2-7,4-36, 4-50 | Routines: see Commands RS-485communication between backplanes and boards 2-11 to 2-17 betweenhostandbackplane/board2-26 | Routines: see Commands RS-485communication between backplanes and boards 2-11 to 2-17 betweenhostandbackplane/board2-26 |
|  | RS-485 connectors 1-6, 1-7,1-9, 1-10, 1-11, 1-12, 1-13,1-14, 2-11, 2-13, 2-15, 2-17, | RS-485 connectors 1-6, 1-7,1-9, 1-10, 1-11, 1-12, 1-13,1-14, 2-11, 2-13, 2-15, 2-17, |
| Problem solving D-1 to D-7 | RS-485 repeater 1-11, 1-12, 1-13, 1-14, 2-11, 5-12 | RS-485 repeater 1-11, 1-12, 1-13, 1-14, 2-11, 5-12 |
| Process current input signals 1-3, 1-16, 2-30 | RS-232C cable 2-2,2-22,2-26,see also | RS-232C cable 2-2,2-22,2-26,see also |
| 6B50 digital1/O board 1-6,1-8 6B21 analog output module 1-4 | RS-232C connector 1-6,1-10,1-12,1-14, | RS-232C connector 1-6,1-10,1-12,1-14, |
| Programs, sample F-1 to F-3 | 2-13,2-27,5-11 to 5-12, see also Host | 2-13,2-27,5-11 to 5-12, see also Host |
| Protocol 5-11 |  |  |
|  | computer, attaching to backplane/board | computer, attaching to backplane/board |
| Programming analog input modules 1-3 |  |  |
|  | AC1382RS-232C,AC1385RS232Ccables | AC1382RS-232C,AC1385RS232Ccables |

RS-232C-to-RS 485 converter 1-6,1-10, 1-12, 1-14, 5-11 to 5-12 RTD signals 1-3, 2-30, 5-5 to 5-7

## S

| Sample network configuration 2-12 to 2-13 |
| - |
| Sample programs F-1 to F-3 Screw terminals for applications 1-5, 2-29 for power supply 1-8, 1-16, 2-19 |
| Selecting a power supply 2-18 to 2-19 Shunt diode 1-8,1-17 |
| sampling |
| Simultaneous sampling: see Synchronized |
| 6B11, 6B11HV modules 1-3, 1-15, 1-16, 2-5, 5-4, see also Analog input modules |
| 6B12,6B12HV modules 1-3,1-16,2-5,5-4, see also Analog input modules 6B13,6B13HV modules 1-3,2-5,2-31 ,5-5, |
| see also Analog input modules 6B21 module 1-4, 2-5, 5-8, see also Analog outputmodules |
| 6B50 digital 1/O boards 1-4 to 1-8, 2-5, 5-8 to 5-9, H-8 commands 3-16 to 3-17 configuration 3-16 to 3-17,4-19 to 4-21 |
| specifications 5-21 |
| 6BSeries command set:seeCommands |
| 6BSeriesbackplanes:seeBackplanes |
| 6BSeries modules:seeModules |
| 6B Series Utility /Demo software package |
| A-1 to A-8 Slew rate 1-4,3-13 |
| Software 1-3 |
| requirements 2-2 |
| supported packages G-3 |
| 6B Series Utility/Demo A-1 to A-8 |

Span Calibration command 3-10, 4-48 to 4-49 Spare parts G-1 to G-3 Specifications 5-15 to 5-28 Start-up Output Current Configuration command 3-10,4-50 to 4-51 Start-up output value 1-4, A-7 Status commands:see CJC Status command, ConfigurationStatuscommand,Current Readbackcommand,LastValueReadback command,ResetStatuscommand Statusindicators:seeLEDs STB-50AScrewTerminationBoard2-33to 2-35 Storage 2-3,5-3 Synchronized sampling 1-3, 1-8, 5-14 t0 5-15,A-7 command 3-9,3-17,4-52 to 4-53

## T

Technical diagrams H-1 to H-11 Thermocouple signals 1-3, 1-15, 2-29 Timing diagrams 5-13, 5-15 TrimCalibration command 3-14,4-54 to 4-55 Troubleshooting D-1 to D-7 TTL signals: see Low-level digital I/O signals 20 mA Calibration command 3-14,4-56 to 4-57 Twos complement hexadecimal data format 3-6 to 3-7 Type codes 4-10, 4-15, 4-19, 4-23 to 4-24

## U

Unpacking 2-2to 2-3 Utility program A-1 to A-8

Voltage signals 1-3, 2-28

## W

Wiring applications: seeApplication wiring

between multiple backplanes and boards

2-17

W1 configuration jumper: see Jumper (IM)

Writing data 3-14, 3-17, A-7 to A-8

## Statement of Warranty

AnalogDeviceswarrants thattheProductsfurnished underthisAgreementwillbefreefrommaterialdefects for a period of one year from the date of shipment. The Customer shall provide notice to Analog Devices of suchdefectwithin oneweekafter theCustomer's discovery of such defect. The sole obligation and liability of Analog Devices under this warranty shall be to repair or replace, at its option, without cost to the Customer, the product or part which is so defective and as to which such notice is given.

Upon request by Analog Devices, the product or part claimedtobedefectiveshallimmediatelybereturnedat the Customer's expense to Analog Devices. Replaced or repaired products or parts will be shipped to the Customer at the expense of Analog Devices.

There shall be no warranty or liability for any products or parts which have been subject to misuse, accident, negligence, failure of electric power or modification by the Customer without Analog Devices' approval. Final determination of warranty eligibility shall be made by Analog Devices. If a warranty claim is considered invalid for any reason, the Customer will be charged for services performed and expenses incurred by Analog Devices in handling and shipping the returned item.

As to replacement parts supplied or repairs made during the original warranty period, the warranty terminate with the termination of the warranty period with respect to the original product or part.

THEFOREGOINGWARRANTYCONSTITUTES ANALOGDEVICES'SOLELIABILITYANDTHE CUSTOMER'SSOLEREMEDYWITHRESPECT TO THEPRODUCTSANDISINLIEUOFALLOTHER WARRANTIES,LIABILITIESANDREMEDIES. EXCEPTASTHUSPROVIDED,ANALOGDEVICES DISCLAIMSALLWARRANTIES,EXPRESSEDOR IMPLIED,INCLUDINGANYWARRANTYOF MERCHANTABILITYORFITNESSFORA PARTICULARPURPOSE.

<!-- image -->