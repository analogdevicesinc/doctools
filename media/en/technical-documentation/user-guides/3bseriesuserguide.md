<!-- lastmod 2025-09-05 -->
<!-- image -->

## USER'S MANUAL

## The 3B Series Signal Conditioning I/O Subsystem

## Errata Agency Certification 3B series products Effective 7/01/2009

ADI will no longer carry the Factory Mutual (FM) approval Certification for the 3B series of products. All other certifications for the 3B series products will remain in place.

The decision to remove the FM approval Certification is an effort to control rising costs. Our decision to remove the FM approval Certification is not a result of any changes to these products.

## USER'SMANUAL 3BSERIES

## Copyright @ 1986

Analog Devices, Inc. One Technology Way P.O.Box9106 Norwo0d,Massachusetts02062-9106

All rightsreserved.Nopart of this publication may be reproduced, s n e  s means, electronic, mechanical photocopying, recoding, or otherwise, without the prior written permission of Analog Devices, Inc.

Printed in U.S.A.

## REVISIONRECORD

Publication #

E762d-5-1/87

| 4.01 4.02 | Modified 3B45/46 Gain setting Relation Corrected 3B17 Calibration calibration section (2/13) |
| - | - |

## STATEMENT OF WARRANTY

Analog Devices warrants that the Products furnished under this Agreement will be free from material defects in workmanship for a period of 1 year from the date of shipment. The Customer shall provide notice to Analog Devices of each such defect within one week after the Customer's discovery of such defect. The sole obligation and liability of Analog Devices under this warranty shall be to repair or replace, at its option, without cost to the Customer, the product or part which is so defective and as to which such notice is given.

Upon request by Analog Devices, the product or part claimed to be defective shall immediately be returned at the Customer's expense to Analog Devices. Replaced or repaired products or parts will be shipped to the Customer at the expense of Analog Devices.

There shall be no warranty or liability for any products or parts which have been subject to misuse, accident, negligence, failure of electric power or modification by the Customer without Analog Devices' approval. Final determination of warranty eligibility shall be made by Analog Devices. If a warranty claim is considered invalid for any reason, the Customer will be charged for services performed and expenses incurred by Analog Devices in handling and shipping the returned item.

As to replacement parts supplied or repairs made during the original warranty period, the warranty period of the replacement or repaired part shall terminate with the termination of the warranty period with respect to the original product or part.

THE FOREGOING WARRANTY CONSTITUTES ANALOG DEVICES' SOLE LIABILITY AND THE CUSTOMER'S SOLE REMEDY WITH RESPECT TO THE PRODUCTS AND IS IN LIEU OF ALL OTHER WARRANTIES, LIABILITIES AND REMEDIES. EXCEPT AS THUS PROVIDED, ANALOG DEVICES DISCLAIMS ALL WARRANTIES, EXPRESS OR IMPLIED, INCLUDING ANY WARRANTY OF MERCHANTIBILITY OR FITNESS FOR A PARTICULAR PURPOSE.

<!-- image -->

## TABLEOFCONTENTS

| CHAPTER 1 INTRODUCTION-Scope of the Manual .. | CHAPTER 1 INTRODUCTION-Scope of the Manual .. | CHAPTER 1 INTRODUCTION-Scope of the Manual .. | -] |
| - | - | - | - |
| 1.1 | General Description | General Description | 1-1 |
|  | 1.1.1  FM Approval/The 3B Series | 1.1.1  FM Approval/The 3B Series | 1-1 |
| 1.2 | Applications | Applications | 1-1 |
| 1.3 | Description of 3B Modules . | Description of 3B Modules . | 1-2 |
| 1.4 | Wide Zero Suppression Capability | Wide Zero Suppression Capability | 1-3 |
| 1.5 | Application Example ... | Application Example ... | 1-3 |
| 1.6 | Backplane Functional Description | Backplane Functional Description | 4 |
| 1.7 | Power Supply... | Power Supply... | -4 |
| CHAPTER2SPECIFICATIONS | CHAPTER2SPECIFICATIONS | CHAPTER2SPECIFICATIONS | 2-1 |
| 2.1 | General Input Module Specifications . . | General Input Module Specifications . . | 2-1 |
| 2.1 | 2.1.1 | Models3B10 and3B11MillivoltandVoltageInputs. | 2-5 |
| 2.1 | 2.1.2 | Models3B12 and 3B32CurrentInputs... | 2-7 |
| 2.1 | 2.1.3 | Model 3B13 AD590Input.. | 2-9 |
|  | 2.1.4 | Models 3B14 and 3B15 RTD Inputs .: | 2-11 |
|  | 2.1.5 | Model 3B16 Strain Gage Input .. | 2-13 |
|  | 2.1.6 | Model 3B17 LVDT Input. | 2-15 |
|  | 2.1.7 | Model 3B18WideBandwidth Strain GageInput. | 2-17 |
|  | 2.1.8 | Models3B30and3B31MillivoltandVoltageInputs | 2-19 |
|  | 2.1.9 | Model3B34 RTDInput.. | 2-21 |
|  | 2.1.10 | 0Model3B37ThermocoupleInput.: | 2-23 |
|  |  |  | 2-25 |
|  |  | 2.1.12 Models 3B42, 3B43 and 3B44 ac Inputs . . .. | 2-27 |
|  |  | 2.1.13Models 3B45 and 3B46FrequencyInputs.. | 2-29 |
|  | 2.1.14 Model 3B47 Linearized Thermocouple Input | 2.1.14 Model 3B47 Linearized Thermocouple Input | 2-31 |
| 2.2 | Output Modules.. | Output Modules.. | 2-33 |
| 2.3 | Backplane Functional Description | Backplane Functional Description | 2-36 |
| 2.4 | Power Supply... | Power Supply... | 2-38 |
| CHAPTER3INSTALLATION | CHAPTER3INSTALLATION | CHAPTER3INSTALLATION | 3-1 |
| 3.0 | Backplane Mounting. | Backplane Mounting. | 3-1 |
| 3.1 | 19"Rack Mount Kit(AC1330).: | 19"Rack Mount Kit(AC1330).: | 3-1 |
| 3.2 | 3B Series Surface MountKits(AC1331,AC1332,AC1333) | 3B Series Surface MountKits(AC1331,AC1332,AC1333) | . 3-2 |
| 3.3 | Power Supply Installation . . | Power Supply Installation . . | 34 |
| 3.4 | Electrical Connections | Electrical Connections | 3-4 |
| 3.5 | Module Installation. | Module Installation. | 3-7 |
| CHAPTER4OPERATION | CHAPTER4OPERATION | CHAPTER4OPERATION | 41 |
| 4.1 | Backplane Jumper Options . : | Backplane Jumper Options . : | 41 |
|  | 4.1.1 | Surge Withstand Capability | .41 |
|  | 4.1.2 | ±15V and+24V LoopPower Commons | .42 |
| 4.2 | Interface Boards.. | Interface Boards.. | .42 |
|  | 4.2.1 | RTI Interface Boards .. | 42 |
|  | 4.2.2 | 3BtoRTI/MACSYMCableAssemblies | 43 |
| 4.3 | 4.2.3 Current Output Considerations .. | Universal Interface Boards.. | .4s |
|  | 4.3.1 | Power Considerations .. | 46 |
|  | 4.3.2 | Current Output Load Configurations . | 46 |

| 4.4 Module Operation 4-6 .................................................................................................................... | 4.4 Module Operation 4-6 .................................................................................................................... |
| - | - |
|  | 4.4.1 Module Jumpers 4-6 ........................................................................................................... |
|  | 4.4.2 Module Calibration 4-7 ........................................................................................................ |
|  | 4.4.3 Custom Ranging (Zero Suppression) 4-7 .......................................................................... |
|  | 4.4.4 Modules Color Coding 4-7 ................................................................................................. |
|  | 4.4.5 Module Construction 4-7 .................................................................................................... |
| 4.5 Individual Module Mounting Kit ......................................................................................... | 4-7 |
| CHAPTER 5 SCHEMATICS 5-1 ............................................................................................................. | CHAPTER 5 SCHEMATICS 5-1 ............................................................................................................. |
| APPENDICES A-1 .................................................................................................................................. | APPENDICES A-1 .................................................................................................................................. |
| A | Custom Ranging A-1 ...................................................................................................................... |
| Al | Custom Ranging mV, V, mA, Thermocouple, Strain Gage and AD590 Models A-1 ............................................................................................................ |
| A2 | Custom Ranging RTD Models A-4 ............................................................................................ |
| A3 | Custom Ranging LVDT Module A-6 ........................................................................................ |
| A4 | Ranging Limits A-7 ..................................................................................................................... |
| B | Multiple LVDT Installations B-1 .................................................................................................. |
| C | Accessories C-1 ................................................................................................................................ |
| D | FM Approval/The 3B Series (Documentation) D-1 .................................................................... |

E

The 3B Series Subsystem: Commonly Asked Questions

..................................................... E-1

## LISTOFILLUSTRATIONS

| FIGURE | 3BSeriesSystemFunctionalBlockDiagram | 1-2 |
| - | - | - |
| 1.2.1 1.5.1 | Functional Block Diagram of a Typical Measurement and Control Application Using the3BSeriesSubsystem | 1-3 |
| 2.1.1 | Model 3B37 Functional Block Diagram .·. | 2-1 |
| 2.1.2 | Input Module Connectors .: | 2-3 |
| 2.1.3 | Module Outline Dimensions .. | 2-4 |
| 2.1.4 | Module Input Connectors .. | 2-4 |
| 2.1.1.1 | 3B10 and 3B11 FunctionBlock Diagram | 2-5 |
| 2.1.1.2 | 3B10 and 3B11 CustomRanging ：： | 2-5 |
| 2.1.1.3 | 3B10 and 3B11 Zero Suppression Resistors | 2-6 |
| 2.1.2.1 | 3B32 Functional Block Diagram | 2-7 |
| 2.1.2.2 | 3B12 and 3B32 Custom Ranging | 2-7 |
| 2.1.2.3 | 3B12 and 3B32 Zero Suppression Resistors | 2-8 |
| 2.1.3.1 | 3B13FunctionalBlockDiagram | 2-9 |
| 2.1.3.2 | 3B13 Custom Ranging... | 2-10 |
| 2.1.3.3 | 3B13 Zero Suppression Resistors .. | 2-10 |
| 2.1.4.1 | 3B14 and 3B15 Functional Block Diagram.. | 2-11 |
| 2.1.4.2 | RTD Values Needed for Ranging Models 3B14 and 3B15 | 2-12 |
| 2.1.4.3 | 3B14 and 3B15 Custom Ranging | 2-12 |
| 2.1.5.1 | 3B16 Functional Block Diagram | 2-13 |
| 2.1.5.2 | 3B16 Custom Ranging..: | 2-13 |
| 2.1.5.3 | 3B16 ZeroSuppression Resistors | 2--14 |
| 2.1.6.1 | 3B17 Functional Block Diagram | 2-15 |
| 2.1.6.2 | 3B17 Custom Ranging... | 2-16 |
| 2.1.7.1 | 3B18Functional Block Diagram | 2-17 |
| 2.1.7.2 | 3B18 Custom Ranging... | 2-17 .2-19 |
| 2.1.8.1 2.1.8.2 | 3B30 and3B31FunctionalBlockDiagram 3B30 and 3B31 Custom Ranging | ：2-19 |
| 2.1.8.3 | 3B30 and 3B31 Zero Suppression Resistor | .2-20 |
| 2.1.9.1 | 3B34 Functional Block Diagram | .2-21 |
| 2.1.9.2 | RTD Values Needed for Ranging Model 3B34 | .2-22 |
| 2.1.9.3 | 3B34 Custom Ranging.... | .2-22 |
|  | 2.1.10.1 3B37 Functional Block Diagram | .2-23 |
|  | 2.1.10.2 3B37 Custom Ranging .. | .2-24 |
|  | 2.1.10.3 3B37 Zero Suppression Resistors | .2-24 |
|  | 2.1.11.1 3B40 and 3B41 Functional Block Diagram | .2-25 |
|  | 2.1.11.2 3B40 and 3B41 Custom Ranging | .2-25 |
|  | 2.1.11.33B40 and 3B41 ZeroSuppressionResistors. | .2-26 |
|  | 2.1.12.1 3B42, 3B43 and 3B44 Functional Block Diagram .. | .2-27 |
|  | 2.1.12.2 3B42 and 3B43 and 3B44 Custom Ranging | 2-27 |
|  | 2.1.13.1 3B45 and 3B46 Functional Block Diagram | .2-29 |
|  | 2.1.13.2 3B45 and 3B46 Custom Ranging | .2-29 |
|  | 2.1.13.3 Threshold Selection | .2-30 2-31 |
|  | 2.1.14.1 3B47 Functional Block Diagram | 2-31 |
|  | 2.1.14.2 3B47 Custom Ranging.. | 2-32 |
| 2.1.14.3 | 3B47ZeroSuppressionResistors |  |
| 2.2.1 | Model 3B39 Isolated Voltage to Current Converter FunctionBlock Diagram.. | .2-33 |
| 2.2.2 2.2.3 | Output Module Connectors.. Output Module Dimensions .: | 2-35 2-35 |
| 2.3.1 2.3.2 | Backplane Outline Dimensions Backplane Pin Designations | 2-36 2--37 |
| 2.4.1 | Power Supply Connections | 2-38 |

| 3.0.1 | Backplane Mounting Dimensions | 3-1 |
| - | - | - |
| 3.1.1 | Rack Mount Options | 3-2 |
| 3.1.2 | Rack Mount Assembly | 3-2 |
| 3.2.1 | Surface MountDrill Template | 313 |
| 3.2.2 | Surface Mount Dimensions | 3-3 |
| 3.2.3 | Surface Mount Assembly | 3-3 |
| 3.3.1 | Power Supply Installation | 34 |
| 3.4.1 | AC Power Connections | 34 |
| 3.4.2 | DC Power Connections. | 3-5 |
| 3.4.3 | Screw Terminal Connection | 3-5 |
| 3.4.4 | Voltage IO Connector.. | 3-6 |
| 3.4.5 | Interface Boards-Surface Mount Dimensions | 3-7 |
| 3.4.6 | Interface Boards - Surface Mount Drill Template . : | 3-8 |
| 4.1.1 | Adjacent Channels that can be Connected . . . | 41 |
| 4.1.2.1 | Relationship between ± 15V and Loop Power Supply Commons | '42 |
| 4.2.1.1 | AC1320 | 43 |
| 4.2.1.2 | AC1321 | 43 |
| 4.2.1.3 | AC1322 | 4-4 |
| 4.2.1.4 | AC1323 | 4-4 |
| 4.2.2.1 | AC1324 | 4-5 |
| 4.2.2.2 | AC1325 | 4-5 |
| 4.3.1 | Jumper Strapping + 15V Power to Loop Power . | 46 |
| 4.3.2 | Preferred Current Output Load Connection . . | 46 |
| 4.3.3 | Optional Current Output Load Connection | 46 |
| 4.5.1 | Cold Junction Compensation Connections . . | 47 |
| 4.5.2 | Individual Module Mounting Dimensions | 48 |
| 5.1 | 3B01 Schematic .. | 5-1 |
| 5.2 | 3B02 Schematic . | 5-2 |
| 5.3 | 3B03 Schematic | 5-3 |
| 5.4 | AC1320 Schematic . | 5-4 |
| 5.5 | AC1321Schematic. | 5-5 |
| 5.6 | AC1322 Schematic .. | 56 |
| 5.7 | AC1323 Schematic.. | 5-7 |
| B1 | MultipleLVDTInstallations | B-1 |
| B2 | Synchronizing Multiple LVDTs . | B-1 |
| 1.3.1 | Module Selection Table. | 1-2 |
| 2.4.1 | ModulePower Requirements | 2-36 |
| 4.2.1.1 | AdapterBoardsforAnalogDevicesRTIBoards | 42 |
| 4.2.1.2 | 3B Series Cables and Connectors. | 44 |

## CHAPTER 1

## INTRODUCTION - SCOPE OF THE MANUAL

The intent of this manual is to serve as a guide to the proper configuration and operation of the 3B Series Subsystem as well as present the functional theory and specifications. A separate section is devoted to custom calibration and interfaces to user equipment. Appendices are included which contain accessories and custom ranging information.

## 1.1 GENERAL DESCRIPTION

The 3B Series Signal Conditioning I/O Subsystem provides a low cost, versatile method of interconnecting real-world analog signals to a data acquisition, monitoring or control system. It is designed to interface directly to sensor or analog signals such as thermocouple, RTD, strain gage, frequency inputs, wideband mV and V, LVDT or AD590/AC2626 solid state temperature sensor outputs or millivolt or process current signals and convert the inputs to standardized analog outputs compatible with high level analog I/O subsystems.

The 3B Series Subsystem consists of a 19" relay rack compatible universal mounting backplane and a family  of  plug  in  (up  to  16  per  rack)  input  and  output  signal  conditioning  modules.  Eight  and  four channel backplanes are also available. Each backplane incorporates screw terminals for sensor inputs and current outputs and tracks for high level single ended outputs to the connector which interfaces with the user's equipment.

The  high  performance  of  the  3B  Series  Subsystem  is  assured  by  high  quality  signal  conditioning featuring 130V or 220V rms input protection, galvanic isolation, high common mode rejection, filtering, low drift, rugged packaging, and, when required, sensor excitation. A wide zero suppression capability and easy field calibration are available with a unique plug-on ranging card.

The input and output modules are offered in both isolated (± 1500V peak) and nonisolated versions. The input modules feature complete signal conditioning circuitry optimized for specific sensors or analog signals and provide high level analog output. Each input module provides two simultaneous outputs: 0 to + 10V (or ± 10V) to the system connector and 4-20mA (or 0-20mA) to the output screw terminals. Output modules accept high level single ended voltage signals and provide an isolated or nonisolated 420mA (or 0-20mA) process signal. All modules feature a universal pin-out and may be readily "mixed and matched" and interchanged without disrupting field wiring.

Each backplane contains the provision for a subsystem power supply. The 3B Series Subsystem can be powered either from a common dc/dc or ac power supply mounted on each backplane or from an externally provided dc power supply. Two LEDs are used to indicate that power is being applied.

## 1.1.1    FM APPROVAL/THE 3B SERIES

The  3B  Series  Signal  Conditioning  Subsystem  is  approved  by  Factory  Mutual  for  use  in  Class  I, Division 2, Groups A, B, C and D locations. This approval certifies that the 3B Series is suitable for use in locations where a hazardous concentration of flammable gas exists only under unlikely conditions of operation.  Equipment  of  this  type  is  called  "nonincendive"  and  needs  no  special  enclosure  or  other physical safeguards. For additional information on the 3B Series FM Approval, see Appendix D.

## 1.2 APPLICATIONS

The Analog Devices' 3B Series Signal Conditioning Subsystem is designed to provide an easy and convenient solution to signal conditioning problems in measurement and control applications. Some typical uses are in mini- and microcomputer based systems, standard data acquisition systems, programmable controllers, analog recorders, dedicated control systems, and other applications where monitoring and control of temperature, pressure, flow, position and analog signals are required. Since each input module features two simultaneous outputs, the voltage output can be used to provide an input to a microprocessor based data acquisition and control system while the current output can be used for analog transmission, operator interface, or an analog backup system. Figure 1.2.1 is a functional diagram of the 3B Series Subsystem.

Figure 1.2.1 3B Series System Functional Block Diagram

<!-- image -->

## 1.3 DESCRIPTION OF 3B MODULES

The 3B input modules are single channel analog input conditioners that plug into sockets on the backplane. The choice of a specific 3B module depends on the type of input signal and also whether an isolated or nonisolated interface is required (refer to Table 1.3.1). The choice of the 3B output module depends on whether an isolated or nonisolated process current signal.is required. Each module is identical in size (3.150" x 0.775" x 3.395") and has the same pin out. The transfer function provided by each input module is:

Input - specified sensor measurement range

<!-- formula-not-decoded -->

4-20mA or 0-20mA, nonisolated with respect to voltage output

The transfer function provided by each output module is:

<!-- formula-not-decoded -->

Output - 4-20mA or 0-20mA

All modules include a printed circuit board incorporating electronic circuitry housed in a protective plastic shell. The shell contains provisions for securing each module to the backplane.

Table 1.3.1 Module Selection Table

|  | INPUTMODULES | INPUTMODULES |  |  |
| - | - | - | - | - |
| Input Type/Span | Voitage Output | Current ndno | Nonisolated Modules | Isolated Modules |
| dc,±10mV,±50mV,±100mV | ±10V | 420mA/0-20mA | 3B10 | 3B30,3B40 |
| dc,±1V,±SV | ±10V | 420mA/0-20mA | 3B10 | 3B31,3B41 |
| dc,±10V | ±10V | 4-20mA/0-20mA | 3B11 | 3B31,3B41 |
| dc,4-20mA,0-20mA | 0-10V | 420mA/0-20mA | 3B12 | 3B32 |
| Thermocouple Types J, K, T, E,R,S,B | 0-10V | 4-20mA/0-20mA |  | 3B37,3B47 |
| 100ΩPlatinumRTD,2,3,4wire α = 0.00385(linearized) | 0-10V | 4-20mA/0-20mA | 3B14 | 3B34 |
| 1000 Platinum RTD, Kelvin 4wire α = 0.00385(linearized) | 0-10V | 4.20mA/0-20mA | 3B15 |  |
| 10Ω Copper RTD, 2 or3 wire | 0-10V | 4-20mA/0-20mA |  | 3B34-C |
| 120NickelRTD,2,3,or4wire | 0-10V | 420mA/0-20mA |  | 3B34N |
| Strain Gage ±30mV,± 100mV | ±10V | 4-20mA/0-20mA | 3B16,3B18 |  |
| LVDT4,S,6wire or RVDT4,S6wire | ±10V | 4-20mA/0-20mA | 3B17 |  |
| AD590/AC2626Solid State |  |  |  |  |
| Temperature Transducer | 0-10V | 420mA/0-20mA | 3B13 |  |
| ac,0-50mV rms,0-100mV rms | 0-10V | 420mA/0-20mA |  | 3B42 |
| ac,0-10V rms | 0-10V | 4-20mA/0-20mA |  | 3B43 |
| ac, 0-150V rms, 0-250V rms | 0-10V | 420mA/0-20mA |  | 3B44 |
| Frequency 0-25Hz,0-300Hz | 0-10V | 420mA/0-20mA |  | 3B45 |
| Frequency0-1500Hz,0-3000Hz, 0-25kHz | 0-10V | 420mA/0-20mA |  | 3B46 |

The modules are available in several factory calibrated input ranges. Each input module includes separate screwdriver adjustable zero and span potentiometers for both the voltage output and the current output which can be used for fine calibration within the chosen range. The voltage and current adjustments are independent and noninteractive which allows for precise calibration of both outputs. Each output module has two adjustable zero and span potentiometers for fine calibration of the output current. Each potentiometer has an adjustment range of ±5% span.

## 1.4       WIDE ZERO SUPPRESSION CAPABILITY

A wide zero suppression capability and easy field recalibration are available with a unique plug-on ranging card (AC1310). I f  a special input range is desired, it can be provided by ordering the externally programmable version of the desired module (i.e., 3B32-00) and the plug-on ranging card, AC1310. This card houses user supplied resistors that determine the zero and span of the desired range. The RTD modules accept an additional resistor that is used for linearization of the input signal, while the thermocouple module uses an additional resistor to set the cold junction compensation level. This feature allows the user to provide zero suppression of up to and beyond 100% of the input range and provide a wide range of span modification. The capability allows the user to map any portion of the input signal to the full output span. For example, a user who wants to measure temperature with a thermocouple in the range of 800-900°C can use this ranging card for greater system resolution in that 100°C temperature span. This tremendous flexibility should satisfy virtually any requirement. The resistor values are determined by equations defined for each module. See the appropriate data page for each module within the User's Manual for further details. Special ranges can also be factory configured. Analog Devices will provide the function when a model 3B\_ \_ - CUSTOM is ordered with the desired range.

## 1.5 APPLICATION EXAMPLE

An example of how the 3B Series Subsystem might be used with an analog I/O subsystem in a measurement and control application is diagrammed in Figure 1.5.1. The sensor, which could be a thermocouple, is connected directly to the input screw terminals. The high level voltage output of the input module is compatible with any high level multiplexer or analog-to-digital converter which converts the data to the digital form that the microprocessor requires. The digital output of the microprocessor is connected to a digital-toanalog converter which provides a high level voltage output. The output module converts this high level voltage output to a process current which can be used to drive an actuator or any other control element.

Figure 1.5.1 Function Block Diagram of a Typical Measurement and Control Application Using the 3B Series Subsystem

<!-- image -->

## 1.6      BACKPLANE FUNCTIONAL DESCRIPTION

The three backplane models: 3B01, 3B02, and 3B03 are designed for sixteen, eight, and four channels respectively which offers users the flexibility to match the size of a system to specific applications. The sixteen  channel  backplane  can  be  mounted  in  a  19"  x  5.25"  panel  space  while  all  backplanes  can  be surface mounted or mounted in a NEMA enclosure.

## 1.7       POWER SUPPLY

The 3B Series Subsystem can operate from a common ac power supply or dc/dc ( + 24V input) power supply mounted in the subsystem or an externally provided ± 15V or + 24V supply. The power supply is bussed  to  all  signal  conditioners  in  the  system.  Several  power  supplies  are  available  to  satisfy  various current requirements.

## FEATURES

CompleteSignal Conditioning FunctionPerModule

WideVarietyofSensorInputs

Thermocouples, RTDs, Strain Gages, Frequency Inputs, LVDT, AD590/AC2626 Dual High Level Outputs

Voltage:0 to+10Vor±10V

Current:4-20mA/0-20mA

Mix and Match Input Capability

Sensor Signals, mV, V, 4-20mA, 0-20mA

High Accuracy: ± 0.1%

LowDrift:±1μV/°C

Reliable Transformer Isolation:

±1500V CMV

160dB CMR

MeetsIEEE-STD 472:TransientProtection(SWC)

Input Protection:130V or 220V rms Continuous

Reliable Pin and Socket Connections

Low Cost Per Channel

## 2.1 INPUTMODULE

Each input module is a single channel signal conditioner that plugs into a socket on the backplane and accepts its signal from the input screw terminals. All input modules provide input protection, amplification and filtering of the input signal, accuracy of ±0.1%, low drift of 1μV/C, and feature two high level analog outputs that are compatible with most process instrumentation. The isolated input modules also provide ± 150oV of CMV isolation.

The choice of a specific 3B module depends on the type of input signal and also whether an isolated or nonisolated interface is required. Input modules are available to accept millivolt, volt, process current, thermocouple, RTD, strain gage, frequency, LVDT and AD590 inputs. The voltage output of each module is available from the voltage I/O connector while the current outputis available on theoutputscrewterminals.

The transfer function provided by each input module is:

```
Input - specified sensor measurement range Output-0 to+10V dc or ±10V 4-20mA, nonisolated with respect to voltage output
```

Figure2.1.1Model3B37FunctionalBlockDiagram

<!-- image -->

## CHAPTER 2

## GENERALINPUTMODULESPECIFICATIONS

For example, Figure 2.1.1 shows a functional diagram for the Model 3B37 isolated thermocouple signal conditioner. The input signalis filtered,amplified and has cold junction compensation applied before the isolationbarrier.Reliable magnetic isolation is used to provide isolation protection.The outputs of the module are isolated from the input(up to±150oVpeak) and calibrated for 0 to + 10V (voltage output) and 4-20mA (current output) which corresponds to the specified input span.

## GENERAL INPUT MODULE SPECIFICATIONS

(typical @+25°℃and ±15V,+ 24V dc power)

| Model | Isolated Modules |
| - | - |
| Inputs | PerSelectionTable |
| Outputs1 | 0to+10V@5mAor±10V@ ±5mA 4-20mAor0-20mA@ |
| Accuracy3 | ±0.1% span |
| Nonlinearity4 | ± 0.01% span |
| Stability vs.AmbientTemperature |  |
| Voltage Output |  |
| Zero | ± 1μV/PC forG >100 (RTI) |
| Span | ± 0.0025% reading/C |
| Current Output (w.r.t. Voltage Output) |  |
| Zero | ±0.0025% span/℃ |
| Span | ±0.0025% reading/C |
| CommonModeVoltage,Input toOutput | ± 1500V pk max |
| CommonModeRejection@50Hzor60Hz 1kΩ Source Unbalance6 |  |
|  | 160dB |
| Normal Mode Rejection @ 50Hz or 60Hz? | 60dB |
| Differential Input Protection& | 220V rms, cont. |
| Voltage OutputProtection | ContinuousShorttoGround |
| CurrentOutputProtection | 130V rms, cont. |
| Zero and Span Adjustment Range? | ± 5% of span |
| Input Transient Protection | MeetsIEEE-STD472(SWC) |
| Input Resistance | 15MΩ |
| Bandwidth 10 | 3Hz(-3dB)or 10kHz( - 3dB) |
| Power Supply11 | ± 15V dc, + 24V dc |
| Environmental |  |
| TemperatureRange,RatedPerformance | - 25°℃ to + 85℃ |
| Storage TemperatureRange | -- 55°℃ to +85°℃ |
| Relative Humidity Conforms to MIL Spec 202 | 20to95%@60℃ noncondensing |
| RFISusceptibility | ±0.5% span error, 5W@400MHz@3ft. |

## NOTES

2Fora 0-20mA range,a typical minimum output current is 10μ.A.

'Voltage output range is determined by the module input range while the current output range is user selectable. Model3B47does not have a current output.

Accuracy spec inciudes the combined effectsof repeatability,hysteresis and linearity.Does not include sensor or signal source error.3B42,3B43 and3B44 have a±0.5% accuracy.3B17has±0.1% accuracy whencalibrated.

Models3B13,3B14,3B15,3B16,and3B17eachhave thecommonmodevoltagedeterminedby theinternal excitation circuitry.

RTDModels3B14,3B15,3B34andLVDTModel3B17havealinearizationconformityerrorof±0.05%.

6Only applies to units with 3Hz bandwidth.Models 3B18,3B40, 3B41 havea CMR of 100dB.

Includsexcitainircuitryrmdels1B456178and3.

esse

A widerange of zero suppression and custom calibration maybe accomplished with acustom referred zero suppressionrangeof±5V.

11 + 24V dc power is only needed for driving the current output at up to 850Ω.If only voltage output is used,oracurrent output load of400Q orless is desired,±15Vis allthat is required.

10Model3B18has a20kHz bandwidth;models3B40and3B41havea10kHz bandwidth;model3B17has a 100Hz bandwidth.

*Specifications same asisolated modules.

Specifications subject tochangewithoutnotice.

If a special input range is desired, it can be provided with the externally programmable version of the desired module, the plug-on ranging card, and user supplied resistors. See the discussion of the module of interest within the User's Manual for further details.

Each input module has two user programmable jumper options. One option allows the user to program the current output to be proportional to either the 0 to + loV output or a - 1oV to + 10V output. The second option allows the user to determine if the current output is 4-20mA or 0-20mA. All modules are shipped from the factory configured so that the current output is proportional to the 0 to + 10V output and each current output is 4-20mA. If the push-on jumpers are changed, the zero and full scale points will shift by approximately 0.25% of span and will needtoberecalibratedtoremovethiserror.

The current output of all input modules requires a grounded return. The grounded return of the current output can only be used for the return of ONE MODULE. Two or more modules SHOULDNOT BE connected to the same RETURN terminal.If several current loops are to be returned with one ground, that connection should be made to the Loop Common on the DC POWER connector.

Figure2.1.2InputModuleConnectors

<!-- image -->

<!-- image -->

Figure 2.1.3Module Outline Dimensions(Dimensions shownininches and (mm).

<!-- image -->

INPUTCONNECTIONS:

ALLINPUTCONNECTIONSUSE#6-32SCREWTERMINALS,

COMPATIBLEWITH14AWGWIRE.

Figure2.1.4ModuleInputConnections

## 2.1.1 MODELS3B10AND3B11

## FEATURES

AcceptsMillivoltandVoltInputs

3B10:±10mVto±5V

3B11:±10V

## FUNCTIONALDESCRIPTION

Model 3B10 is a nonisolated voltage input device that is designed to accept a wide range of input voltages, ranging from ± 10mV to ±5V.Model 3B11 is a nonisolated high level voltage input device that is designed to accept ± 10V.

Figure 2.1.1.1 shows a functional diagram for models 3B10 and 3B11. Input protection of up to 130V is provided on the input screw terminals.The signal is then amplified andfiltered to give the high level voltage output. Chopper based amplification is used to assure low drift and excellent long term stability. Both the voltage and current outputs can be independently adjusted over a± 5% span range for zero and span with the frontpanel accessible potentiometers. The current output, which has 130V output protection, interfaces with user equipment through screw terminal connections.

Bothmodels3B10and3B1lrequire aground returnfor the input connections-toreturn thebias current toground.

## FINECALIBRATION

Each modelis factory calibratedfora specifiedrange to provide zero and span accuracy of ±0.1% of span. User accessible zero and span trim potentiometers providing a ± 5% adjustment range permit precise field calibration of both the voltage output and the current output.The two The following nonrecursive adjustment procedure is outputsareadjustedindependentlyandarenoninteractive. recommended:

1. Connect model3B10(3B11)as shownin Figure 2.1.1.1 withRL=250Ω.
2. Apply V1n = 0 volts, adjust Vz for VouT = 0V ± 10mV and IzforIouT = 4mA ±0.016mA or the measured voltage across RL = + 1V ± 4mV.
3. Apply V1n = + Full Scale,adjust Vs for VouT = + 10V ± 10mV and adjust Is for IouT = 20mA ± 0.016mA or the measured voltage across R, = +5V ±4mV.

If a 0-20mA output is desired for a 0 to + 10V output, adjust Iz for IouT = 0mA ±.020mA in Step 2 and Is for IouT = 20mA ±.020mA in Step 3.(A typical minimum output current is 10μA with 0-20mA operation).

If the current output is to be proportional to a - loV to + 10V output instead of a 0 to + 10V output, Iz should be adjusted for a -- Full Scale input in Step 2.

## OPTIONALZEROSUPPRESSION/CUSTOM CALIBRATION

A wide zero suppression capability and easy field calibration are available with a plug-on ranging card, AC1310. If a special input range is desired,it can be provided by ordering the externally programmable version of the desired module (i.e., 3B10-00)and theAC1310whichhouses user suppliedresistors that determine thezero and span of thenewrange.A special range can also be factory configured.Consult the factory for details.

Figure2.1.1.1.3B10 and 3B11FunctionalBlockDiagram

<!-- image -->

The basictransferfunction of both the 3B10 and 3B11 is:

Where

$$Vo = Gx(Vin - Vz)$$

Vo = Output Voltage

G

= Gain

VIN =

Input Voltage

Vz =

Zero Suppression Voltage

## GAINSETTINGRELATION

With the AC1310, the gain G is set by Ri,which forms part of an internal divider and is determined from the following relation:

<!-- image -->

GainGis aratioof thechangeofoutputtotheinputchange that produced it.Model 3B11 is a3B10 with a10× normal modeinputattenuator.The attenuation is donebefore the zero suppression or gain,which causes a change in these relations. If there is to be no zero suppression, R2 should be a jumper and R should be left open.These resistors should be installed as indicated in Figure 2.1.1.2.

Figure 2.1.1.23B10and 3B11 CustomRanging

<!-- image -->

<!-- image -->

| GAINSELECTION ONLY | GAIN ANDZERO SUPPRESSION |
| - | - |
| Gain Resistor Jumper Open Open | GainResistor Zero SuppressionResistor ZeroSuppressionResistor Open |

## SPECIFICATIONS

(typical @+25°℃ and±15V,+24Vdc power)

30μV℃

| Mode! | 3B10 | 3B11 |
| - | - | - |
| Inputs | ± 10mVto=5V | =10V |
| sindino | ± 10V ( 5mA |  |
|  | 4-20mA or0-20mA  R.=0to850 |  |
| Maximum Current Output Range | 0-31mA |  |
| Accuracy2 | ± 0.1% span |  |
| Nonlinearity | ±0.01%span |  |
| Stability vs.Ambient Temperature |  |  |
| Voltage Output |  |  |
| Zero | ±lμV℃3 |  |
| Span | ± 0.0025% reading/C |  |
| CurrentOutput(w,r.t.Voltage Output) |  |  |
| Zero | ±0.0025% span/C |  |
| Span | 0.0025%reading/C |  |
| Common ModeVoltage,Inpur toOutput | ±6.5V |  |
| Common ModeRejection(a 50Hzor60Hz |  |  |
| 1kfSource Unbalance | 90dB4 | 70dB |
| NormalModeRejection( 50Hzor60Hz | 60dB |  |
| Differential InputProtection | 130V rms,cont. |  |
| Voltage Output Protection | Continuous Short to Ground |  |
| Current OutputProtection | 130V rms,cont. |  |
| Zero and Span Adjustment Ranges | ±5%of span |  |
| Response Time to 90% Span | 0.2sec |  |
| Input Resistance | 100M | 400k{) |
| Inpur Bias Current | 3nA |  |
| Input Noise | 0.2μV rms at 10Hz bandwidth |  |
| Output Noise | 50μV rms in100kHz bandwidth |  |
| Bandwidth | 3Hz(-3dB) |  |
| Power Supplies6 |  |  |
| 15V Input Supplies Range |  |  |
| (RatedOperation) | ±(11.SVto16.5V) |  |
| Supply Rejection | ±0.01% span/V |  |
| Supply Current | ±10mA |  |
| +24V Loop Supply Range | +12V to + 30V |  |
| Supply Rejection | 0.0002% span/V |  |
| Supply Current | 27mA (at +FS) |  |
| Size | 3.150" × 0.775" × 3.395" |  |
| Environmental |  |  |
| TermperatureRange,RatedPerformance | -25°℃to+85°℃ |  |
| StorageTemperatureRange | -SS°℃o+85°℃ |  |
| RelativeHumidityConformstoMIL Spec202 | 20to95%60°℃ noncondensing |  |
| RFISusceptibility | ±0.5% span error, |  |

## NOTES

5W( 400MHz(α3ft.

Fora0-20mArange,atypicalminimumouipuicurrentis 10μA.

Models3B10-04and3B10-05havezerodriftvalues of3μVCand15VCrespectively.

Accuracypeinudethcombnedfcsretbilyyresindlinarits notincludesensororsignalsourceerror.

Modeis3B0-03,3B10-04and3B0-05haveCMRvaluesof85dB,80dBand75dBrespeclively. Awiderangeof zerosuppressionand custom calibrationmay be accumplished witha custum ranging card、AC1310.

Specifications subjectlo change withoul notice.

24Vdcpowerisonlyneededfordrivinghecurrentoutputatupto85011.onlyvoltage output is used,oracurrentoutput load uf400forlessis desired,15Visallthatisrequired. *Specifications same as 3B10.

## ORDERINGINFORMATION

| Input Range | Model Number |
| - | - |
| Low Level, |  |
| ExternallyProgrammable | 3B10-00 |
| ±10mV | 3B10-01 |
| ±50mV | 3B10-02 |
| ±100mV | 3B10-03 |
| ±1V | 3B10-04 |
| ±5V | 3B10-05 |
| High Level, |  |
| ExternallyProgrammable3B11-00 |  |
| ±10V | 3B11-01 |

## ZEROSUPPRESSIONVOLTAGE

For the 3B10, the zero suppression voltage,Vz, can be set for any value between--6.35V and-6.35V through the use of Rand RwhileVz can be set to any value from-63.5V to + 63.5V for model 3B11. Vz is determined from the following relations:

<!-- formula-not-decoded -->

with thesignof Vzdeterminedby the choice of locationA (positive) or location B (negative) for R;(see Figure 2.1.1.3). The total resistance of (R2 + R3) should be approximately 10kΩto avoidtaking excessive currentfrom thevoltage reference or self heating in the resistors.(For the 3B1l,the 63.5Vtermis afunction of the10xattenuationof theinput signal.Theinternalvoltagereference is 6.35Vandhighwatt resistors are not required for zero suppression).Using 10kΩ as the total value, Rz and R3 are determined from the following relations:

<!-- formula-not-decoded -->

Figure2.1.1.33B10and3B11ZeroSuppressionResistors

<!-- image -->

## LIMITS

The ranging card can be used to create a wide range of special transfer functions, but there are practical limits that must be observed. For the 3B10, the maximum input voltage for normallinearoperation ateither theHIorLOinputterminal is ±6.6V with respect to output (system) common.For the 3B11,a similar relation applies after the input signal has beenattenuatedbyafactorof10.Theserelationsareshown below:

<!-- formula-not-decoded -->

The range of the module's voltage output adjustment is at least±0.5Vat the module outputand cantherefore correct anyinput offset error of less than0.5V/Gainfor the3B10 and5V/Gain for the3B1l.Ifpossibletheresistors used should be 1% tolerance,10ppm.SeeAppendix A for a detailed discussion of limits,error contributions,andtemperature effects of the ranging card.

## 2.1.2 MODELS3B12AND3B32

## FEATURES

Accepts Process Current Inputs (4-20mAor0-20mA)

ReliableTransformerIsolation(3B32)

±1500VCMV

160dB CMR

Meets IEEE-STD 472:TransientProtection(SWC)

## FUNCTIONALDESCRIPTION

Model3B32is anisolatedcurrentinputdevicethatis designed to accept a process current (4-20mA or 0-20mA). The 3B12 offers afunctionallyequivalentdesignwithoutinput tooutput isolation.

Figure 2.1.2.1 shows a functional diagram for the model 3B32.Themodel3B12offersthesamefunctionalcharacteristics asthe3B32butdoesnotincludeisolationcircuitry.Acurrent sensing resistor,supplied with each module,is connected to screw terminals 2 and 3.

Inputprotection of upto220V is provided for the3B32 (130V for the 3B12) on the input screw terminals. The signal is then amplified and filtered to give the high level voltage output.Chopperbasedamplificationisusedtoassurelow drift and excellent long term stability.Transformer coupling is used to achieve stable,galvanicisolationbetween input andoutput.Both thevoltage andcurrent output canbe independently adjusted over a±5%spanrangeforzero and span with the frontpanel accessible potentiometers.The current output,which has 130V output protection,interfaces withuserequipmentthroughscrewterminalconnections.

Model 3B12requires a ground returnfor the input connection toreturn the bias current to ground.

## FINECALIBRATION

Each model is factory calibrated for a specified range to provide zero and span accuracy of ±0.1% of span. User accessible zero and span trim potentiometers providing a ± 5% adjustment range permit precise field calibration of both the voltage output and the current output.The two outputs are adjusted independently and arenoninteractive. The following nonrecursive adjustment procedure is recommended:

- Connect model 3B12 (3B32)as shown in Figure 2.1.2.1 withR = 250Ω.
2. Apply I1n = 4mA,adjust Vzfor VouT = 0V ± 10mV and Iz for IouT = 4mA ± 0.016mA or the measured voltageacross RL = + 1V ±4mV.
3. Apply I1n = 20mA,adjust Vsfor VouT = + 10V ± 10mV and Is for IouT = 20mA ± 0.016mA or the measured voltage across R, = + 5V ± 4mV.

If a 0-20mA input is used, I1n should be 0mA in step 2. If a 0-20mA output is desired,Iz should be adjusted for OmA ± 0.020mA in step 2 and Is should be adjusted for IouT = 20mA ± 0.020mA.in step 3 (a typical minimum output current is 10μA with 0-20mA operation).

## OPTIONAL ZERO SUPPRESSION/CUSTOM CALIBRATION

A wide zero suppression capability and easy field calibration are available with a plug-on ranging card, AC1310. If a special input range is desired, it can be provided by ordering the externallyprogrammableversion ofthe desiredmodule(i.e. 3B32-00)and the AC1310 which houses user supplied resistors thatdetermine the zero and spanofthenewrange.A special range can also be factory configured. Consult the factory for details.

Figure2.1.2.13B32FunctionalBlockDiagram

<!-- image -->

Thebasictransferfunctionofboththe3B12and3B32is:

Where

$$Vo = G(VIN - Vz)$$

Vo

Output Voltage

G =

Gain

VIN =

IIN (1000)

Vz =

Iz (100Ω)

IN

Input Current

Iz

Zero Suppression Current

Theserelations assume theuse of the10oQresistor supplied with each module.

## GAINSETTINGRELATION

With the AC1310, the gain G is set by R1, which forms part of an internal divider and is determined from the following relation:

3B12

3B32

<!-- formula-not-decoded -->

Gain G is a ratio of the change of output to the input change that produced it. If there is to be no zero suppression, R2 should be a jumper and R should be left open.These resistors should be installed as indicated in Figure 2.1.2.2.

Figure2.1.2.23B12and3B32CustomRanging

<!-- image -->

<!-- image -->

|  | GAIN SELECTION ONLY | GAINANDZERO SUPPRESSION |
| - | - | - |
| R1 R2 R3 R4 | Gain Resistor Jumper Open Open | Gain Resistor Zero Suppression Resistor Zero Suppression Resistor Open |

## SPECIFICATIONS

## (typical @+ 25°℃ and ±15V,+ 24V dc power)

130Vrms,cont.

| Mode! | 3B32 | 3B12 |
| - | - | - |
| Inputs | 4-20mA,0-20mA |  |
| Ourputs | 0to+10V5mA 4-20mA or0-20mA ( |  |
| Maximum Current Output Span | 0~31mA R.=0to850 |  |
| Accuracy' | ± 0.1% span |  |
| Nonlincarity | ±0.01% span |  |
| Stability vs.Ambient Temperature |  |  |
| V'oltageOutput |  |  |
| Zero | ± 0.0025% span/℃ | 30μV℃ |
| Span | ± 0.0025% reading/C |  |
| CurrentOutput(w.r.t.Voltage Output) |  |  |
| Zero | ±0.0025% span/℃ |  |
| Span | ±0.0025% reading/C |  |
| CommonModeVoltage,Input toOutput | ±1500V pk max | ±6.5V |
| CommonModeRejection(50Hzor60Hz Ik Source Unbalance | 160dB | 90dB |
| Normal ModeRejection(a 50Hzor60Hz | 60dB |  |
| DifferentialInputProtection | 220V rms, cont. |  |
| Voltage Ourput Protection | Continuous Short to Ground |  |
| CurrentOutput Protection | 130Vrms,cont. |  |
| Zero and SpanAdjustmentRange | ± 5% of span |  |
| Response Time to 90% Span | 0.2sec |  |
| InputTransientProtection | Meets IEEE-STD472(SWC) | N/A |
| InputResistance | 15MN | 100MN |
| InputBiasCurrent | 3nA |  |
| Input Noise | 0.2pVrms at I0Hz .bandwidth |  |
| OutputNoise | 50μV rms in100kHz bandwidth |  |
| Bandwidth | 3Hz(-3dB) |  |
| Power Supplies4 |  |  |
| I5V Input SuppliesRange |  |  |
| (RatedOperation) | ±(11.5Vto16.5V) |  |
| Supply Rejection | ±0.01% span/V |  |
| Supply Current | ±10mA |  |
| +24VLoop Supply Range | +12Vo+30V |  |
| SupplyRejection | 0.0002% span/V |  |
| Supply Current | 27mA(at +FS) |  |
| Size | 3.150”× 0.775"× 3.395" |  |
| Environmental |  |  |
| TemperatureRange,RatedPerformance | e-25Ct0+85°℃ |  |
| StorageTemperatureRange | -55℃10+85℃ |  |
| RelativeHumidityConformstoM1L | 0to95%(60℃ |  |
| Spec 202 | noncondensing |  |
| RF1Susceptibility | ± 0.5% spanerror, |  |

## NOTES

Accuraycinldesombinedeffesfrabilysresisandlinritys nol include sensoror sigmal source error.

5W (t 400MHz(a 3ft.

Fora0-20mA range,atypica)minimum outpu1currentis 10μA.

Awiderangeofzerosuppressionandcustomcalibrationmaybeaccomplished withacustom rangingcard,ACI310.

ouiput is used, oracurrent output loadof400f orless is desired, ± ISV isalltha1 is required.

Specifications subjecitochange winhout notice.

*Specifications same as3B32.

## ORDERINGINFORMATION

| Input Ranges | (Isolated) | Model Number ModelNumber (Nonisolated) |
| - | - | - |
| Externally Programmable 3B32-00 |  | 3B12-00 |
| 4-20mA | 3B32-01 | 3B12-01 |
| 0-20mA | 3B32-02 | 3B12-02 |

## ZEROSUPPRESSIONVOLTAGE

For the 3B12,the zero suppression term,Iz, can be set for any value between -63.5mA and +63.5mA through the use of Rand R;while Iz can be set to any value from -31.75mA to +31.75mA for model 3B32.Iz is determined from the following relations:

<!-- formula-not-decoded -->

with thesign of Izdetermined by the choiceof location A (positive) or location B (negative) for R; (see Figure 2.1.2.3). The total resistance of(R2+ R3) should be approximately 10kΩto avoidtaking excessive current from thevoltage reference or self heating intheresistors.Using10kΩ as the total value, R2 and R are determined from the following relations:

Figure 2.1.2.3 3B12 and 3B32Zero SuppressionResistors

<!-- image -->

## LIMITS

Therangingcard can be used to create awide range of special transfer functions,but there are practical limits that must be observed.For the 3B12,the maximum input at either the HI orLOinput terminal is±6.6Vwith respect to output (system)common,which impliesa 66mA current through the 100Ωresistor. The supplied resistor is 1/8W which means a higher watt resistor should beused if this much current is required.Themaximuminputcurrentforthe3B12is30mA. The range of both module's voltage output adjustment is at least±0.5V at the module output and can therefore correct any input offset error of less than0.5V/Gain or5mA/Gain withthe100Qexternalresistor.Ifpossibletheresistorsused should be1% tolerance,10ppm.SeeAppendixA for a detailed discussionoflimits,errorcontributions,andtemperature effects of the ranging card.

## 2.1.3 MODEL3B13

## FEATURES

AcceptsAD590/AC2626 Input

## FUNCTIONAL DESCRIPTION

The3B13is designed tointerface withAnalogDevices'AD590 temperature transducer.The 3B13is a nonisolated device thataccommodatestheAD590temperaturemeasurement range of -55°℃ to + 130°℃.

Figure 2.1.3.1 shows a functional diagram for model 3B13. A current sensing resistor, supplied with each module, is connected to screw terminals 2 and 3.Sensor excitation of up to +6V is provided by the modules. Input protection of up to 130V for the input and excitation screw terminals is provided in each device. The signal is then amplified and filtered to give the high levelvoltage output.Chopper based amplification is used to assure low drift and excellent long term stability.Both the voltage and current outputs can be independently adjusted over a ± 5% span range for zero and span with the front panel accessible potentiometers. The current output, which has 130V input protection, interfaces with user equipment through screw terminal connections.

## FINECALIBRATION

The 3B13 is factory calibrated to operate over most of the full range of the AD590 (--55°C to +130°C) and provides zero and span accuracy of ±0.1% span.User accessible zero and span trim potentiometers providing a ± 5% adjustment range permit precise field calibration of both the voltage and current output.The two outputs are adjusted independently and are noninteractive. The following nonrecursive adjustment procedure is recommended:

- 1.Connect model 3B13 as shown in Figure 2.1.3.1 with RL=250Ω.
2. Apply Irn = 218.15μA,adjust Vzfor VouT = 0V ±10mV and Izfor IouT = 4mA ±0.016mA or the measured voltage access R, = + 1V ±4mV.
3. Apply I1N = 403.15μA,adjust Vs for VouT = + 10V ± 10mV and Is for IouT = 20mA ±0.016mA or the measuredvoltage accessR=+5V±4mV.

If a 0-20mA output is desired, Iz should be adjusted for OmA ±0.020mA in step 2 and Is should be adjusted for IouT = 20mA ± 0.020mA in step 3 (A typical minimum outputcurrentis10uAwith0-20mAoperation).

TheAD590provides an output of 1μA/K and the value of IIN above is determined by the relation °K = °℃ + 273.15. Thus for the AD590 range, - 55°℃ = 218.15°K and + 130°℃ = 403.15°K. The calibration is most readily accomplished with a current source and the AD590 could be used if it can be maintained at both reference temperatures.

The AD590 is available in many accuracy grades with calibration errors ranging from ±0.5°C to ± 10.0°C. It is recommended that the higher quality grades be used (grades K, L or M) to assure that the 3B13 can be properly calibrated for system zero if desired. The accuracy of the 3B13 does not include sensor error.

## OPTIONAL ZERO SUPPRESSION/CUSTOM CALIBRATION

A wide zero suppression capability and easy field calibration are available with a plug-on ranging card, AC1310. If a special input range is desired,it can be provided by ordering the externally programmable version of the desired module (i.e., 3B13-00)and theAC1310which houses user supplied resistors that determine the zero and span of the new range.A special range can also be factory configured. Consult the factory for details.

Figure2.1.3.13B13FunctionalBlockDiagram

<!-- image -->

The3B13isdesignedforusewithAD590/AC2626temperature sensors,whose outputis 1μAper degreeKelvin.This current is converted to a voltage of 2mV per °K by a 2kΩ sensing resistorsuppliedwiththe3B13.The3B13processesthis signal exactly as would a 3B10, and the same rules for computing ranging components apply. However, it may be more convenienttoworkdirectlywith the endpoint temperatures neededforanapplication.Usethefollowingprocedure:

1. Convert all temperatures to °K. To convert from°Cto°Kadd 273. To convert from °F to °K, multiply by % and add

255.2.

To convert from °R to °K, multiply by %

2. Compute the values for the gain setting resistors, R1 and the zero suppression resistors R2 and RsA.If a 0V to +10V output span is desired, the relations are:

$$Gain Setting Resistor: R = 3 AT 5000 -△T × 10kΩ$$

Zero Suppression R2 = TLo × 3.150 Resistors: RA = 10kΩ- R2

Where TLo is the Kelvin temperature that is to read OVouT and AT is the total temperature from TLo to the temperature that is to read + 10VouT.

- 3.If an output range of other than 0 to + 10V is desired, the following relations should be used:

$$Gain Setting Resistor: R = 500AV-△T ×10kΩ$$

$$AT$$

$$Tlo AV --VloAT Zero Suppression R2 = - × 3.150 AV Resistors: RA = 10kΩ - R2$$

Where Tio is the Kelvin temperature at the low end of the measurement range that is to produce an output of VLO

TH1 is theKelvin temperature atthehigh end of the measurement range that is to produce an output of VHI.

△T is the total temperature range (TH1 - TLo) △V is the total output span (VH1 -VLo)

## SPECIFICATIONS

(typical @ + 25°℃ and ± 15V, + 24V dc power)

| Modei | 3B13-01 |
| - | - |
| inputs | AD590(-55²Ct0+130°C) |
| Outputs | 0to +10V(5mA 4-20mA or0-20mA(t R.= 0to8505) |
| MaximumCurrentOutputSpan | 0-31mA |
| Accuracy' | ± 0.1% span |
| Nonlinearity | ± 0.01% span |
| Stabilityvs.Ambient Temperature |  |
| VoltageOutput |  |
| Zero | +0.01°℃℃ |
| Span | ±0.0025% reading/℃ |
| Current Output(w.r.t.Voltage Output) |  |
| Zero | ±0.0025% span/°C |
| Span | ±0.0025% reading/C |
| Normal ModeRejection@50Hzor60Hz | 60dB |
| DifferentialInputProtection3 | 130Vrms.cont. |
| Voltage Output Protection | Continuous Short to Ground |
| Current OutputProtection | 130V rms,cont. |
| Zeroand SpanAdjustment Range | ± 5%of span |
| ResponseTime to90%Span | 0.2sec |
| input Resistance | 100MΩ |
| Input Bias Current | 3nA |
| Excitation Voltage | +6V |
| Input Noise | 0.2uV rms at10Hzbandwidth |
| OutputNoise | 50pVrmsini00kHzbandwidth |
| Bandwidth | 3Hz(-3dB) |
| Power Suppliess |  |
| ±15V Input Supplies Range (Rated Operation) |  |
|  | ±(11.5V to 16.5V) |
| Supply Rejection | ±0.01% span/V |
| Supply Current | ±12mA |
| + 24V Loop Supply Range | + {2V to + 30V |
| Supply Rejection | 0.0002% span/V |
| Supply Current | 27mA(at +FS) |
| Size | 3.150"×0.775"×3.395" |
| Environmental |  |
| TemperatureRange,RatedPerformance | -25°℃to+85°℃ |
| Storage Temperature Range | -55°℃to+85°℃ |
| RelativeHumidityConformstoMILSpec202 | 20to95%a60℃noncondensing |
| RFI Susceptibility | ±0.5% span error,5W ( |

## NOTES

Accuracypeincludesthcombinedfctsfrepeatabiltyhyteresisandinearitos not include sensor or signal source error. Includes excitationcircuitry.

400MHz(3ft.

Fora0-20mArange,atypicalminimum outputcurrent is10μA.

A widerange of zerosuppressionandcustomcalibrationmaybeaccomplishedwithacustom rangingcard,AC1310.

5+24Vdcpowerisonlyneededfordrivingthecurrentoutputatupto850s.Ifonlyvoltage outputisused,oracurrent outputload of400forlssisdesired,15Visallthatisrequired. Specifications subject tochange without notice.

## ORDERINGINFORMATION Input Ranges

Model Number

Externally Programmable

3B13-00

-55°℃to +130℃

3B13-01

(-67°Ft0 +266°F)

4. R; should always go in location A. The total resistance of R2 + R; should be approximately 10kΩ to avoid taking excessive current from the voltage reference or self heating in the resistors. If there is no zero suppression, (-273°K = OV), R should be a jumper and R; left open (see Figure 2.1.3.3.).

Figure 2.1.3.2 3B13 Custom Ranging

<!-- image -->

<!-- image -->

|  | GAINSELECTION ONLY | GAINANDZERO SUPPRESSION |
| - | - | - |
| R1 R2 R3A R4 | Gain Resistor Jumper Open Open | Gain Resistor Zero Suppression Resistor Zero Suppression Resistor Open |

Rshould always go in location A.

<!-- image -->

Figure2.1.3.33B13ZeroSuppressionResistors

## LIMITS

The ranging card can be used to create a wide range of special transfer functions, but there are practical limits that must be observed.For the 3B13, the maximum input at either the HI or LO input terminal is ±6.6V with respect to output (system) common,which implies a 3.3mA current through the2kΩresistor.Therangeof the modules voltage output adjustment is at least±0.5V at the module output and can therefore correct any error less than 0.5V/ Gain or 250μA/Gain with the 2kΩ external resistor.* If possible, the resistors used should be 1% tolerance 10ppm. See Appendix A for a detailed discussion of limits, error contributions, and temperature effects of the ranging card.

★With the AD590,thereis 273°Kofzero suppressionfor any range beginning at O°C. This large amount of zero suppression limits the amount of gain that

## 2.1.4 FEATURES MODELS3B14AND3B15

Accepts RTD Inputs Linearized Outputs Low Conformity Error Sensor ExcitationProvided LowLead Resistance Effect

## FUNCTIONALDESCRIPTION

The 3B14 and 3B15 are designed to accept a platinum RTD (Resistance Temperature Detector) input from the input screwterminals.The3B14acceptsinputsfrom2or3wire RTDswhile the3B15is specifically designedfor 4wire RTDs where high accuracy is required. The 3B14 provides automaticleadwirecompensationtoeliminatetheeffect of lead resistance from3wire sensors with an accuracy of±0.02°C/ Q. The 3B15 provides automatic lead wire compensation for 4 wire sensors with an accuracy of ±0.0oo01°C/Q. The RTD signal is internally linearized in each model to provide an outputthatislinearwithtemperature.

Figure 2.1.4.1 shows a functional diagram for models 3B14 and3B15.A sensor excitation current of.25mA is provided by eachmodule.Input protection of up to130Vfor the input and excitation circuitry is provided. The signal is then amplified,linearized,andfilteredtogivethehighlevelvoltage output.Chopper based amplification is used to assure low drift and excellent long term stability. Both the voltage and current outputs can be independently adjusted over a ± 5% span range for zero and span with the front panel accessible potentiometers. The current output, which has 130V output protection, interfaces with user equipment through screw terminal connections.

## FINECALIBRATION

Eachmodelis factory calibrated for a specifiedrange to provide zero and span accuracy of ±0.1% of span. User accessiblezero and span trimpotentiometersproviding a ± 5% adjustment range permit precise field calibration of both the voltage output and the current output. The two outputs are adjusted independently and are noninteractive. The following nonrecursive adjustment procedure is recommended:

- 1.Connect model 3B14(3B15) as shown in Figure 2.1.4.1.with R=250Q.Substitute a resistance standardfor theRTD.
2. Determine the minimum and maximumresistance values oftheplatinumRTDfrom standardresistance/ temperaturetables.(Forexample,ameasurement rangeof0to100Cfora100ΩplatinumRTDcorresponds to a resistance range of 100.00Ω to 138.50Ω.)
3. Connect the required minimum input resistance standard, adjust Vz for Vour = 0V ± 10mV and Iz for Iour = 4mA ±0.016mA or the measured voltage acrossRL=+1V±4mA.
4. Connect therequiredmaximum inputresistance standard, adjust Vs for Vour = + 10V ±20mV and Is for Iour = 20mA ±0.016mA or the measured voltage across RL = + 5V ±4mV.

If a 0-20mA output is desired, Iz should be adjusted for Iour = 0mA ±0.020mA in step 2 and Is should be adjusted for Iour = 20mA ±0.020mA in step 3. (A rypical minimum output current is10pA with 0-20mA operation).

## OPTIONALZEROSUPPRESSION/CUSTOM CALIBRATION

A wide zero suppression capability and easy field calibration are available with a plug-on ranging card, AC1310. If a special input range is desired,it can be provided by ordering the externally programmable version of the desired module (i.e., 3B14-00)andtheAC1310whichhousesusersuppliedresistors that determine the zero and span of the new range.A special range can also be factory configured. Consult the factory for details.

Figure2.1.4.13B14and3B15FunctionalBlockDiagram

<!-- image -->

The ranging relations are identical for the 3B14 and 3B15. Ranging applications can be divided into two categories, depending on whether the module's internal linearizing circuit is used. If internal linearization is required, the following procedure applies:

- 1.The module's output voltage must always be positive since the linearizing circuit is active only forVo&gt;O.The relations assume the use of a 0 to + 1oV output span. Other output ranges are possible, contact the factory for information on any otherpositive outputrange.
- 3.Ranging component values are found from:
- 2.Any type of RTD can be used provided that its resistance does not exceed 10kΩ in the range of interest and its temperature characteristicisconcave down.Whilevirtually all RTDs have these properties, the conformiry errors specified for these models apply specifically to 100Ω platinum RTDs following the European curve(α = 0.00385).Conformity errors for other RTD types can be supplied by the factory.

$$Gain Setting Resistor: R = 20kΩ$$

$$G-1$$

Zero Suppression

Resistor:

$$3B15:R2=Rz3B14:RA=Rz$$

Linearization Resistor:RA: Q-1 2-Q × 20kΩ

$$Where Gain G = 40kΩ x$$

$$△RMS △RFS$$

Rz = Resistance of the RTD at the temperature Tmin that is to give Vo = OV

<!-- formula-not-decoded -->

△Rrs is the change in resistance from Tmin to TMAX, which will give Vo = + 10V

△Rms is the change in resistance from TmiN to TMID; which will give Vo =+5V

Figure 2.1.4.2 graphically shows the RTD values needed for ranging the 3B14 and 3B15while Figure 2.1.4.3 depicts the mountinglocationsoftherangingresistors.

If internal linearization is not required, then the following procedure applies:

- 1.Output voltages at the endpoints of the span may be anywhere in the range of - 10V to + 10V.

## SPECIFICATIONS

(typical @+ 25°℃ and ±15V,+ 24V dc power)

Model

3B14

## 3B15

Inputs

100{Platinum RTD,

100PlatinumRTD,

2or3wire,α=0.00385

4 wire,α=0.00385

Outputs

0to+10V 5mA

4-20mA or 0-20mA (1

R.=0to850

Maximum Current Output Range

0-31mA

Accuracy?

± 0.1% span

Nonlincarity

±0.05% span

Stability vs.Ambient Temperature

VoltageOutput

Zero

±0.005%°℃/℃

Span

±0.0025% reading/℃

Curren:Output(w.r.t.Voltage Output)

Zero

±0.0025% span/℃

Span

±0.0025% reading/C

Lead Resistance Effect

±0.02°C/Ω

/。100000

Sensor Excitation Current

0.25mA

Normal ModeRejection(a 50Hzor60Hz

8P09

Differential InputProtection

130V rms,cont.

Current Output Protection

VoltageOutputProtection

ContinuousShort toGround

130V rms,cont.

ZeroandSpanAdjustmentRange

± 5% of span

Response Time to90% Span

0.2sec

Input Resistance

100MΩ

Input Bias Current

3nA

Input Noise

0.2μV rms at 10Hz bandwidth

Output Noise

50μVrms in100kHz

bandwidth

## Bandwidth

3Hz(-3dB)

Power Suppliess

±15V Input Supplies Range

(Rated Operation)

±(11.5V to 16.5V)

Supply Rejection

±0.01% span/V

Supply Current

±20mA

+24V Loop Supply Range

+ 12V to + 30V

Supply Rejection

0.0002% span/v

Supply Current

27mA (at + FS)

Size

3.150" × 0.775" × 3.395"

Environmental

TemperatureRange,RatedPerformance

-25°Ct0+85°℃

StorageTemperatureRange

-55℃0+85℃

Relative Humidity Conforms to MIL

0 to 95% ( 60℃

Spec 202

noncondensing

RFI Sesceptibility

±0.5% span error,

## NOTES

Accuracyspecncleshcomineefsrpatabilityysressnlinarity not include sensor or signal source error. 'Includesexcitation circuitry.

5W (t400MHz(a3ft.

Fora0.20mArange,typicalminimumouipurcuren1is10μA.

A widerange of zerosuppressionandcusiom calibrarionmaybe accomplished withacustom ranging card,AC1310.

output is used, oracurrent output load of400f1 orless isdesired.± 15Vis allthat isrequired. *Specifications sameas3B14.

Specifications subjecr to change without notice.

## ORDERINGINFORMATION

| Range in °C | 2 or3Wire RTD α=0.00385 | 4 Wire RTD α=0.00385 |
| - | - | - |
| Externally Programmable 3B14-00 |  | 3B15-00 |
| -100 to +100 | 3B14-01 | 3B15-01 |
| 0to+100 | 3B14-02 | 3B15-02 |
| 0to+200 | 3B14-03 | 3B15-03 |
| 0to +600 | 3B14-04 | 3B15-04 |

<!-- image -->

Figure 2.1.4.2 RTD Values Needed for Ranging Models 3B14and3B15

<!-- image -->

GAIN,ZERO

|  | GAINSELECTION ONLY | GAINANDZERO SUPPRESSION | SUPPRESSIONAND LINEARIZATION |
| - | - | - | - |
| R1 R2* R3 R | GainResistor Jumper Open Open. | GainResistor ZeroSuppressionResistor Open Open | GainResistor ZeroSuppressionResistor Open Linearization Resistor |

Figure 2.1.4.3 3B14 and 3B15 Custom Ranging

- 2.Any type of RTD can be used provided that its resistance doesnot exceed 10k in the measurementrange of interest.
3. Ranging components are computed from:

$$△RFS Gain Setting Resistor:R= 4000 VFs - RFs × 20kΩ$$

Zero Suppression

Resistor:

$$3B15:R2=Rz 3B14:RA =Rz$$

Where VFS =Positivefull scaleoutput voltage desired Rz =Resistanceof the RTD at the temperature that is to give Vo = OV

△Rrs = Change in RTD resistance from Rz t0 the full scale temperature.

Thefact thatRzis set to the zero volt outputpoint does not mean that negative outputs will not be meaningful; it just provides the simplest relation.Once Rand Rz are determined,the outputvoltageatanyRTDtemperature can befound,given theRTD's resistance at that temperature (RrTD), from the following relation:

<!-- formula-not-decoded -->

This relation is the general transfer function for the modules when linearization is not used.

## LIMITS

The ranging card can be used to create a wide range of special transfer functions,but there are practical limits that must be observed.ThemaximumRTDvalue that canbeused with these modules is 10kΩ.The range of the module's voltage output adjustment is at least ± 0.5V at the module output and can therefore correct any error less than 0.5V/Gain. If possible the ranging resistors used should be 1%tolerance, 10ppmwhile thelinearization resistorcanbe a50ppm part. SeeAppendix A for a detailed discussion of limits,error contributions, and temperature effects of theranging card.

FEATURES Accepts Strain Gage Input Provides Bridge Excitation

## FUNCTIONALDESCRIPTION

The 3B16 is designed to accept inputs from full four arm bridge strain gage-type transducers on the input screw terminals.The3B16provides-aconstant+10Vexcitation andcan be used with 300Ω to 1000Ω strain gage bridges. The module has a fixed 3Hz bandwidth to eliminate high frequency noise.

Figure 2.1.5.1 shows a functional diagram for the model 3B16.A constant bridge excitation voltage of+1oV is provided on screw terminals 1 and 4. Input protection of up to 130V for the input and excitation circuitry is provided. The signal is then amplified and filtered to give the high level voltage output. Chopper based amplification is used to assure low drift and excellent long term stability. Both the voltage and current outputs canbeindependently adjusted over a±5% span range for zero and span with the front panel accessible potentiometers. The current output, which has 130V output protection, interfaces with user equipment.

Model 3B16 requires a ground return for the input connection to return the bias current to ground.

## FINECALIBRATION

The 3B16-01 is factory calibrated for a strain gage with a ± 30m V span and provides a zero and span accuracy of ± 0.1% ofspan.Useraccessiblezeroandspantrimpotentiometers providing a ± 5% adjustment range permit precise field calibration of both thevoltage output and the current output. The twooutputs are adjustedindependentlyand arenoninteractive. The following nonrecursive procedure is recommended:

1. Connect model 3B16 as shown in Figure 2.1.5.1 with RL = 250Ω.
2. Apply V1n = 0 volts, adjust Vz for VouT = OV ±10mV and Iz for IouT = 4mA ±0.016mA or the voltage measured across RL = + 1V ± 4mV.
3. Apply Vin = + 30mV, adjust Vs for VouT = + 10V ± 10mV and Is for IouT = 20mA ±0.016mA or the voltage measured across R = +5V ± 4mV.

If  0-20mA output is desired for a 0 to + 10V output, adjust Iz for IouT = 0mA ±0.020mA in step 2 and Is for IouT = 20mA ±0.020mA in step 3.(A typical minimum output current is 10pA with 0-20mA operation).

If the current output is to be proportional to a - 1oV to + 10V output instead of a 0 to + 10V output, Iz should be adjusted for a-30mV input in step 2.

## OPTIONALZEROSUPPRESSION/CUSTOM CALIBRATION

A wide zero suppression capability and easy field calibration are available with a plug-on ranging card, AC1310. If a special input range is desired, it can be provided by ordering the externally programmable version of the desired module (i.e., 3B10-00)and the AC1310 which houses user supplied resistors that determine the zero and span of the new range.A special range can also be factory configured.Consult the factory for details.

Figure2.1.5.13B16FunctionalBlockDiagram

<!-- image -->

The basic transfer function of the 3B16:

$$Vo Gx(Vin - Vz)$$

Where

Vo =

Output Voltage

G

= Gain

VIN

Input Voltage

Vz

Zero SuppressionVoltage

## GAIN SETTING RELATION

With the AC1310, the gain G is set by R1,which forms part of an internal divider and is determined from the following relation:

<!-- formula-not-decoded -->

GainGis a ratioofthechangeofoutputtotheinputchange that produced it. If there is to be no zero suppression, R2 should be a jumper and Rshould beleft open.These resistors should be installed as indicated in Figure 2.1.5.2.

Figure 2.1.5.2 3B16 Custom Ranging

<!-- image -->

## ZEROSUPPRESSIONVOLTAGE

The zero suppression volrage, Vz, can be set for any value between -6.35V and +6.35V through the use of R2and R3 andisdeterminedfromthefollowingrelations:

<!-- formula-not-decoded -->

with the signof Vzdetermined bythechoice of locationA (positive) or location B (negative) for R (see Figure 2.1.5.3). The total resistance of (R2 + R3) should be approximately

## SPECIFICATIONS

(typical @ + 25°℃ and ±15V, + 24V dc power)

## Model

3B16-01

Inputs

3mV/V

Outputs

±10V(a±5mA

4-20mA or0-20mA (t

R.=0t0850

Maximum Current Output Range

0-31mA

Accuracy2

± 0.1% span

Nonlinearity

± 0.01% span

Stability vs.AmbientTemperature

Voltage Output

Zero

±1μV/C(RTI)

Span

±0.0030% reading/C

Current Output(w.r.t.Voltage Ourput)

Zero

± 0.0025% span/C

Span

±0.0025% reading/C

Bridge Excitation

+10V

Bridge Resistance Range

300toIkΩ

NormalModeRejection(i50Hzor60Hz

60dB

Differential InputProtection3

130V rms,cont.

VoltageputProtection

ContinuousShort toGround

Current...put Protection

130V' rms,cont.

Zero and Span Adjustment Range4

±5% of span

Response Time to90%Span

0.2sec

Input Resistance

100MQ

Input Bias Current

3nA

InputNoise

0.2pVrms at10Hzbandwidth

Output Noise

50pVrmsin100kHz bandwidth

Bandwidth

3Hz(-3dB)

Power Suppliess

±15V Input Supplies Range

(Rated Operation)

±(12.7V to 16.5V)

SupplyRejection

±0.01% span/V

SupplyCurrent

+45mA,-10mA

+ 24V Loop Supply Range

+ 12V to + 30V

Supply Rejection

0.0002% span/V

Supply Current

27mA (at +FS)

Size

3.150"×0.775"×3.395"

Environmental

TemperatureRange,Rated Performance

-25℃to+85℃

Storage Temperature Range

-55°℃0+85°℃

RelativeHumidityConformstoMILSpec202

20 to95%(a60°Cnoncondensing

RFI Susceptibility

±0.5% span error,5W (c

## NOTES

A widerange of zerosuppressionand customcalibrationmay oe accomplishedwithacustom rangingcard,AC1310.

400MHz(a 3ft.

'Fora0-20mArange,atypicalminimum outputcurrent is 10μA. AccuracypindethcmbinedfftsfrpeatabiltyhystrisandlneariyD not include sensor or signal source error. 1ncludesexcitationcircuitry.

+24Vdcpowerisonly needed fordrivingthecurrentoutputat upto8505.Ifonlyvoltage

Specifications subject tochange without notice.

## ORDERINGINFORMATION

Input Ranges

Model Number

ExternallyProgrammable 3mV/V

3B16-00

3B16-01

Figure2.1.5.33B16ZeroSuppressionResistors

<!-- image -->

10kΩto avoidtakingexcessive currentfrom thevoltage reference or self heating in the resistors.Using1okQ as the total value,Rz and R are determined from the following relations:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

## LIMITS

The ranging card can be used to create a wide range of special transfer functions,but there are practicallimits that must be observed.The allowableinputvoltage forthe3B16is 0 to +12V. The range of the module's voltage output adjustment isatleast±0.5Vatthemoduleoutputandcantherefore correct any error less than 0.5V/Gain.If possible the resistors used should be 1% tolerance,10ppm.See Appendix A for a detailed discussion of limits, error contributions, and temperature effects of therangingcard.

## 2.1.6 MODEL 3B17 FEATURES

Accepts LVDT or RVDT Input Provides Complete LVDT Conditioning Provides 1kHz to 10kHz AC Excitation 100Hz Bandwidth High Accuracy: ±0.1% Low Drift: ±0.01%/ºc

## FUNCTIONAL DESCRIPTION

The 3B17 is a wideband input module that is designed to accept signals from 4, 5 or 6 wire LVDT or RVDT transducers. The 3B17 provides an ac excitation of 1-5V rms at frequencies ranging from 1kHz to 10kHz.

Figure 2.1.6.1 shows a block diagram for the 3B17. The ac excitation is provided on terminals 1 and 4. The amplitude and frequency of the ac excitation can be specified when ordered or can be configured externally with the AC1310 custom ranging card. Input protection of up to 130V is provided for the input and excitation circuitry. The signal is amplified to give the high level voltage output and automatically synchronously demodulated to correct for any phase shift errors from the primary to the secondaries of the LVDT, eliminating the need for a phase adjustment.

Unlike other 3B Series modules, all of the gain and zero suppression is accomplished with a screwdriver through the sliding door on top of the module. The gain adjustment has a 256:1 adjustment range which is accomplished with a combination of a digital gain set rotary switch for coarse adjustment and a fine trim potentiometer for precise calibration. The  zero suppression is output referred and can adjust the output over ±5V from the center setting. After the voltage output is calibrated, the 130VAC protected current output can be independently adjusted over a ±5% span range for zero and span with front panel accessible potentiometers. The current output is provided on screw terminal connections.

Historically,  users  of  LVDTs  have  had  to  contend  with  various error  terms.  For example, quadrature  voltages or null voltages are  caused  by  interwinding  capacitance  and  winding  assymmetries. This error term is a residual ac voltage that appears at the differential output of the LVDT. It is called quadrature because it  appears  as  a  90° out  of  phase  voltage  to  the  output  signal. Another source of error is a fixed phase shift from the primary to the secondary of the LVDT. This error is often accounted for by synchronizing the demodulator on a phase shifted version of the excitation. In this approach the user must manually trim the phase of the demodulator and hope that the phase relationship does not shift with time or temperature.

The 3B17 uses a unique approach to compensate for these errors. The two secondary windings are identified as A and B in Figure 2.1.6.1, with the normal output being A - B. The function A + B is a voltage that is in phase with the secondaries and nearly invariant with the core displacement. Since this term is much larger than the quadrature voltage,  it can be used to drive the demodulator directly. The 3B17 generates the A + B term by manipulating the A and A - B outputs. This approach automatically compensates for any phase  error  between  the  primary  and  secondaries  of  the  LVDT and eliminates the need for a phase adjustment. It also rejects any residual  quadrature  voltages  automatically.  The 3B17 is the complete solution for your LVDT needs.

Figure 2.1.6.1 3B17 Functional Block Diagram

<!-- image -->

The 3B17 has the flexibility to address the broad array of LVDTs available with its extensive gain and zero adjustment range. The AC excitation is limited to a 20mA rms load which sets a lower circuit primary impedance of 50 Ω for a 1V excitation and 250 Ω for a 5V excitation. If the primary impedance of the LVDT is below 50 Ω , the impedance of the LVDT can be increased by increasing the excitation frequency. This excitation capability addresses the vast majority of the LVDTs on the market.

## CALIBRATION

Each model, with the exception of the 3B17-00, is setup by the factory for a specified excitation voltage and frequency. The voltage output must be trimmed before the current output, because the large dynamic range of adjustment is accomplished in the voltage stage. Once the voltage output is calibrated, the current output can be independently adjusted. The following procedure is recommended:

1. Connect model 3B17 as shown in Figure 2.1.6.1 with R L = 250 Ω , leaving the +EXC wire disconnected.
2. Adjust Vz for Vo =0V ±10mV
3. Connect the LVDT +EXC lead and adjust the mounting scheme so the voltage output is 0V ±100mV. If minimal response to core position is noticed, first turn the rotary switch clockwise until full displacement of the core causes a change of several volts at the output. The dot is at minimum gain. Gain increases in the direction of the arrow on the face of the switch. This centers the LVDT core travel for maximum linearity.
4. Alternately position the core at both ends of travel and adjust the rotary switch to be close to the desired output span. Fine tune the span with the gain adjustment potentiometer. Each stop on the rotary switch represents a doubling of gain. Any gain in between two stops can be achieved by using the potentiometer.
5. Adjust Vz when the core position is at center to 0V ±10mV. Adjust Iz =4rnA ± 0.016mA or the voltage measured  across RL =1V ± 4mV.
6.  Place  the  LVDT in the desired  full scale  output  position and  adjust  Is  for  Iout = 20mA  ±  0.016mA  or  the  voltage measured occurs R L = 5V ±4mV.

If a 0-20mA output is desired for a 0 to +10V output, adjust Iz for Iout = 0mA ± 0.020mA in step 5 and Is for Iout = 20mA ± 0. 020mA in step 6. A typical minimum output current is 10uA with 0-20mA operation.

If  the  current  output  is  to  be  proportional  to  a  -10V  to +10V  output  instead  of  0  to  +  10V  output,  Iz  should  be adjusted for a - Full Scale input in step 5.

## SPECIFICATIONS

(typical@+25°℃ and±15V,+24Vdcpower)

Mode!

## NOTES

| Mode! | 3B17 |
| - | - |
| Inputs | 20mV rms -5V rms |
| Outputs' | ± 10V (! ± 5mA and 4-20mA or 0-20mA @ |
| Maximum Current Output for | R.=850Ω 40mA |
| Input Overload Accuracy,when Calibrated | ± 0.1% Span |
| Nonlinearity | ±0.05% Span |
| Stability vs.Ambient Temperatures Voltage Output? Zero Span Current Output(w.r.t.Voltage Output) | ± 0.005% Span/C ±0.01% Span/C |
| Zero LVDTExcitation Span ExcitationVoltage Excitation Tolerance ExcitationFrequency Excitation Drive ExcitationHarmonicDistortion VoltageOutput Protection Differential InputProtection | ±0.0025% Span/C ±0.0025% Reading/C iV rms- 5V rms ±10% 1kHz-10kHz±15% |
| (Rated Operation) SupplyRejection SupplyCurrent? | ±5V 256:1 ±5% of Span 100Hz 5ms 100MN 1μA ±(13Vto18V) |
| Voltage SpanAdjustment Range Input Resistance Input BiasCurrent PowerSupplies +15V Input Supplies Range | Up to 20mA rms min <0.5% 130V rms, Continuous Continuous Short to Ground |
| Response Time to 90% Span |  |
|  | ± 0.03% Span/V + 13.5V to + 30V |
| Environmental |  |
| CurrentZero/SpanAdjustmentRange Bandwidths | 130V rms,Continuous |
| Current OutputProtection VoltageZeroAdjustmentRange |  |
|  | ±65mA max plus LVDTCurrent |
| + 24V Loop Supply Range Supply Rejection | 0.001% Span/V 27mA (at + F.S.) |
| Supply Current |  |
| Size |  |
|  | 3.150" × 0.775" × 3.395" |
|  | -25°℃t0+85°℃ |
| TemperatureRange,RatedPerformance StorageTemperatureRange | -55°℃to+85°℃ 0to95%(u60°CNoncondensing |
| RelativeHumidityConformstoMILSpec20z RFI Susceptability |  |
|  | ±0.5% Span Error 5W (α 400mHz (ca 3ft. |

3B17

Fora0.20mArangc,atypicalmirunum output curentis10A.

Includes excitation dnft. Includes excitatton circuitry.

Accuracyspecincludesthccombinedeffectsofrepeatabiliry,hysteresisandlincarily.Does not include sensor error.

Bandwidthcanbesetforupto/10 theexcitationfrequencywhenorderinga3B17-CUSTOM.

outputisused，oracurrent output loadof400rlessis desired,15Visallthatisrequired. Tvpical numberis40mA permoduleplus SmAforLVDT drivecurrent.Supply currentrequirements for LVDTcurrent is75%of theLVDTrms current.

Specifications subject to change without notice.

## ORDERINGINFORMATION

ExcitationVoltage and Frequency

Model Number

Externally Programmable

3B17-00

3V rms @2.5kHz

3B17-01

5Vrms @ 5kHz

3B17-02

5V rms @ 7.5kHz

3B17-03

1V rms @ 10kHz

3B17-04

## The following models address differential coil applications.

ExternallyProgrammable

3B17-D-00

3V rms @ 2.5kHz

3B17-D-01

5Vrms @5kHz

3B17-D-02

5Vrms @7.5Hz

3B17-D-03

IVrms @ 10kHz

3B17-D-04

<!-- image -->

## EXCITATIONVOLTAGEAND FREQUENCYSELECTION

R1

Excitation Voltage

R3A

ExcitationFrequency

R2

ExcitationFrequency

RaA

Open

Figure 2.1.6.2 3B17Custom Ranging

## MULTIPLELVDTINSTALLATIONS

LVDTs areACdevices andhavepotentialtocauseinterference between units. Carefulinstallation may eliminate this in many cases.For a complete discussion of wiring practices in multiple LVDT installations, refer to Appendix B1.

## SYNCHRONIZINGMULTIPLELVDTs

The3B17hasthe abilityto synchronize itsexcitationwith other 3B17s.For an extended discussion of that feature, please refer to Appendix B2.

## DIFFERENTIALCOILCONDITIONING

The 3B17-D is aversion of the 3B17designed to address differential coil applications. The functional description and specifications areidentical to the3B17.

The 3B17-D mustbe connected as shown in the diagram below:

<!-- image -->

And,because the 3B17-D differential coil input module is intolerantof capacitiveloads across the excitation terminal greater than 100pF, any capacitor across the entire differential coil must be removed.

## CUSTOMCONFIGURATION

A powerful custom-ranging capability is provided with a plug-on ranging card, AC1310. If a special excitation voltage orfrequency is desired it can be providedby ordering the externally programmable version (3B17-00) and the AC1310 which houses the user supplied resistors that determine the excitationvoltageandfrequencyofthenewrange.Ifpossible, the excitation voltage resistor should be1% tolerance,10 ppm. The frequency resistors need only be 100 ppm. See AppendixAfor a detailed discussion of limits of theranging card. The excitation ranging flexibility and the wide calibration capability availablewithastandard3B17togetherprovide theflexibilityneededforthecompletesignal conditioning solution to virtually any LVDT requirement. The bandwidth ofallstandard 3B17s is100Hz.Afactoryconfigured3B17-CUSTOMcanhaveabandwidththatvariesupto1/10 theexcitation frequency.A special range canalsobefactory configured with theexcitationvoltagesettablebetween1Vand5Vand the excitation frequency can vary between 1kHz and 10kHz. Consultthefactoryfordetails.

## EXCITATIONVOLTAGESETTINGRELATION

With the AC1310, the excitation voltage amplitude is set by R1which is determined from thefollowingrelation:

<!-- formula-not-decoded -->

Vrms is the desired rms amplitude of the oscillation,and it can be selected for any value between 1V and 5.V. The accuracy of the excitation is±10%with a harmonic distortion of less than 0.5%.

## EXCITATIONFREQUENCYRELATION

The excitation frequency can be set for any value between 1kHz and 1okHz by resistors R2 and RsA. These values are determined by the equation below:

<!-- formula-not-decoded -->

where fis the desired frequency of oscillation.These resistors should be installed as indicated in Figure 2.1.6.2.

## 2.1.7 MODEL3B18

## FEATURES

Accepts Strain Gage Input 20kHzBandwidth ProvidesBridgeExcitation

Dual High Level Outputs

Voltage:±10V

Current:4-20mA/0-20mA

High Accuracy: ±0.1%

LowDrift: ±3μV/C

InputProtection:130VrmsContinuous

ReliablePinandSocketConnections

## FUNCTIONALDESCRIPTION

The3B18isawidebandinputmodulethatisdesignedto accept signals from full four arm bridge strain gage-type transducers on the input screw terminals.The 3B18 provides a switchselectableexcitation of+3.3Vor+10.0Vandcan be used with 100Ω to 10kΩ strain gage bridges. The module has a 20kHz bandwidth to interface to dynamic signals.

Figure 2.1.7.1 shows a block diagram for the model 3B18.A regulated bridge excitation of either + 3.3V or +10.0V is provided on screw terminals 1 and 4.Input protection of up to 130V is provided for the input and excitation circuitry. The signal is amplified to give the high level voltage output. Both the voltage and current outputs can be independently adjusted over a±5%spanrangefor zero and span with the front panel accessible potentiometers. The current output, which has 130V output protection, interfaces with user equipment through screw terminal connections.

Model3B18requires agroundreturnfor theinputconnection to return the bias current to ground.

## FINECALIBRATION

Each model is factory calibrated for a specified range to provide zero and span accuracy of ±0.1% of span. The excitationvoltage should be used in the calibration setup since it has a ± 2% tolerance.User accessible zero and span trim potentiometers providing a ± 5% adjustment range permit precise field calibration of both the voltage output and the current output. The two outputs are adjusted independently and are noninteractive.The following nonrecursive procedure is recommended:

- 1.Connect model 3B18 as shown in Figure 2.1.7.1 with R = 250Ω.
2. Apply Vin = 0 volts, adjust Vz for VouT = 0V ±10mV and Iz for IouT = 4mA ±0.016mA or the voltage measured across R = + 1V ± 4mV.
3. Apply V1n = + Full Scale, adjust Vs for VouT = + 10V ± 10mV and Is for IouT = 20mA ±0.016mA or the voltage measured across R = + 5V ±4mV.

If a 0-20mA output is desired for a 0 to+10V output,adjust Iz for IouT = 0mA ±0.020mA in step 2 and Is for IouT = 20mA ±0.020mA in step 3.(A typical minimum output current is 10μA with 0-2QmA operation).

If the current output is to be proportional to a - 1oV to + 10V output instead of a 0 to + 10V output, Iz should be adjusted for a -Full Scale input in step 2.

## CUSTOMCALIBRATION

A powerful custom ranging capability is provided with a plug-on ranging card,AC1310. If a special gain is desired, it can be provided by ordering the externally programmable version of the desired module and the AC1310 which houses a user suppliedresistor that determines the span of thenew range. If desired, the 20kHz bandwidth can be reduced with user supplied capacitors installed in the AC1310. A special range can also be factory configured. Consult the factory for details.

Figure2.1.7.13B18FunctionalBlockDiagram

<!-- image -->

The basic transfer function of the 3B18is:

Vo GxVIn

Where

Vo Output Voltage

G = Gain

VIN

InputVoltage

There is no provision for zero suppression beyond the ± 5% availablewiththezeropotentiometers.

## GAINSETTINGRELATION

With the AC1310, the gain G is set by R3A which is determined from the following:

3B18

<!-- formula-not-decoded -->

Gain G is a ratioof thechange of output totheinputchange that produced it. If there is to be no bandwidth reduction, RqA and R, should be left open. The gain-setting resistor should be installed as indicated in Figure 2.1.7.2.

<!-- image -->

GAINSELECTION

GAINSELECTIONAND BANDWIDTHREDUCTION

ONLY

R

Open

Filter Capacitor,C2

R2

Open

Open

R3A

GainResistor

GainResistor

RA

Open

FilterCapacitor,C,

Figure2.1.7.23B18CustomRanging

## SPECIFICATIONS

(typical (r·+ 25°℃ and ± 15V,+ 24V dc power)

Model

3B18

Inputs

3B18-01

±30mV at 3mV/V Sensitivity

3B18-02

±10mVat 3mV/V Sensitivity

Outputs

±10V@α±2mA

4-20mAor0-20mA@

RL = 0to 85001

MaximumCurrentfor Input Overload

31mA

Accuracy2

±0.1% span

Nonlinearity

± 0.01% span

Stabilityvs.AmbientTemperature

Voltage Output

Zero

±3μV/C(RT1)

Span

±0.0025% reading/C

Current Output(w.r.t. Voltage Output)

Zero

± 0.0025% span/°C

Span

±0.0025% reading/C

Excitation Voltage

±0.0015%/℃

Bridge Excitation(UserSelectable)

+10V,+3.33V

ExcitationTolerance

± 2%

Bridge Resistance Range

Bridge Resistance Range

@Vexc= +10.0v

3000to1kΩ

@Vexc= +3.33V

1000to10kΩ

CommonModeVoltage,InputtoOutput

±10V

CommonModeRejection@50Hzor

60Hz1kNSourceUnbalance

100dB

Differential Input Protection?

130V rms,Continuous

Voltage Output Protection

ContinuousShorttoGround

Current OutputProtection

130V rms, Continuous

Zero and Span Adjustment Ranged

± 5% of span

Bandwidth

20kHz

ResponseTime to 90%Span

24μs

InputResistance

100MN

Input Bias Current

25nA

Power Suppliess

±15V InputSuppliesRange

(Rated Operation)

±(13.5Vto 16.5V)

Supply Rejection

±0.01% span/V

Supply Current

+50mA,-15mA

+24V Loop Supply Range

+ 13.5V to + 30V

Supply Rejection

0.0002% span/V

Supply Current

27mA(at +FS)

Size

3.150"× 0.775"× 3.395"

Environmental

TemperatureRange,Rated Performance

-25°℃to+85°℃

StorageTemperatureRange

-55°℃0+85°℃

RelativeHumidityConformstoMILSpec202 RFI Susceptibility

20to95%@a60Cnoncondensing

±0.5% span error,5W(a

## NOTES

Accuracy spec includes the combined effects of repeatability,hysteresis and linearity.Does not include sensor or signal source error. 1ncludes excitation circuitry.

Custom calibration maybe accomplished with a custom ranging card,AC1310.

output is used, or a current output load of 400f or less is desired, ± 15V is all that is required. Specifications subject to change without notice.

## ORDERINGINFORMATION

## Input Ranges

## Model Number

ExternallyProgrammable

3B18-00

±30mV,3mV/VSensitivitywith

3B18-01

10V Excitation

±10mV,3mV/V Sensitivity with

3B18-02

3.33VExcitation

400MHza.3ft.

## FREQUENCYRESPONSE

Model 3B18's standardbandwidthis 20kHz.Thebandwidth can be set for any value less than 20kHz using the ACl310. The required capacitors, C and C2, are determined from the following relations:

C,=8.4μF/Fc

Note:For values of C,below 3nF、

C2=4.2μF/Fc

reduce C,by 320pF and C2 by 160pF.

where Fcis the desired cutoff frequency.Bipolar capacitors capable of withstanding±10Vshould beused.The space limitations of theAC1310 must be considered when choosing therequiredcapacitors.Thesecapacitorsaretobeinstalled in thepositions designated as R4A and Rrespectively as indicated in Figure 2.1.7.2. The AC1310 can be used to reduce thebandwidthin factoryranged units.

## EXCITATIONVOLTAGESELECTION

Theexcitationvoltageisselectedbydipswitchesaccessible behindtheslidingdooronthefrontofthemodule,just below the zero and span trim potentiometers.The switch settings forthe excitationvoltage areindicated inTable 2.1.7.1. No other combinations of switch settings are useful.

When the excitation terminals are open-circuited and the 3.33V excitation voltage is selected, the actual terminal voltage will rise to over 8V. This is not a harmful effect, but must be considered when the product is being tested.A load as small as 0.25mA will bring the voltage down to its specified value.

| Excitation | Switch | Switch |
| - | - | - |
| Voltage | 1 | 2 |
| 10.0V | OFF | ON |
| 3.33V | ON | OFF |

Table2.1.7.13B18ExcitationVoltageSwitchSelections

## LIMITS

The ranging card can be used to create a wide range of special transfer functions, but there are practical limits that must be observed.The allowable input voltage for the 3B18 is ±10V. The range of themodule'svoltage output adjustment is at least+0.5V at the module output and can,therefore,correct any input offset error of less than 0.5V/Gain.If possible, the resistor should be 1% tolerance,10ppm.See Appendix A for a detailed discussion of limits,error contributions, and temperature effects of the ranging card.

## Model 3B20

## FEATURES

Accepts Straln Gage or Torque Transducer inputs

Provldes Complete Straln Gage Conditlonlng Provides1kHzto10kHzACExcitatlon Dual Hlgh Level Outputs

Voltage: ±10V

Current: 4-20mA/0-20mA

Hlgh Accuracy: ±0.1%

Low Drift: ±0.01%/°C

100HzBandwidth

## FUNCTIONALDESCRIPTION:

The3B20isawidebandinputmodulethatisdesignedto interface to four arm bridge transducers. The 3B20 provides an ac excitation of 2-10V rms at frequencies ranging from 1kHz to 10KHz. This module can accept inputs from 1.5mV rms to 150mV rms, accommodating most four arm bridge values.

Figure 1 is a functional block diagram for the 3B20. The ac excitation is provided on terminals 1 and 4. The fiedwhenorderedorcanbeconfiguredexternailywiththe AC1310 custom ranging card. Protection of up to 130V ms is provided for the input and the excitation circuitry. The signal is amplified to give the high level voltage output. The gain of the module can be a standard range, custom range or user configured with the AC1310. Both the current and voltage outputs can be adjusted by potentiometers for a minimum of 25% of the span range and ±lV for the zero adjustment. The current output, which has 130V output protection, interfaces with user equipment through screw terminal connections. In order to compensate for any phase shift between the excitation signal and the output signal from the transducer, a phase adjustmentpotentiometer is included in thefrontwindow of themodule.

## 3B20FINECALIBRATION:

Each model,with the exception of the 3B20-00,is set up by the factoryfora specified excitation voltage and frequency.Thevoltage andcurrentoutputs must befinely calibrated and thephase adjustmentmust be setfor a specific transducer. The voltage output must be trimmed beforethecurrentoutputbecausethelargedynamicrange of adjustment is accomplished in the voltage stage. Once thevoltage output is calibratedthe current outputcanbe independently adjusted. The following procedure is recommended.

Figwre13B20FunctionalBlockDiagram

<!-- image -->

- 1.Connect the 3B20 as shown in the block diagram,with R= 250Q. Rotate the 0 adjustment counterclockwise until it clicks. This is zero phase adjustment. Apply a load or torque to the transducer that is at least 25% of full scale. Adjust O for the maximum V. This will compensate for any phase errors in the transducer.
2. Remove all load or torque from the transducer and adjust V, for V\_ = 0V ± 10m V.
3. Connect a full load to the transducer and adjust V, for V\_=10.0V ± 10mV.
4. Remove all load or torque from the transducer and adjust I, for 4mA ±0.016mA or the voltage measured across R, = +1V ± 4m V.
5. Connect a full load to the transducer and adjust I, for I. = 20mA ±0.16mA or the voltage measured across R, = +5V ± 4m V.

If a 0 - 20mA output is desired for a0 to +10V output, adjust I, for Iat = 0mA ± 0.020mA in step 4 and I, for It 20mA ± 0.020mA in step 5.A typical minimum output current is 10uAwith 0-20mA operation.

If the current output is to be proportional to a -10V to +10V output instead of a 0 to +10V output, I, shouid be adjusted for a -Full Scale input in step 4.

## CUSTOMCONFIGURATION:

A powerful custom-ranging capability is provided with a plug-on ranging card, AC1310. If a special excitation provided by ordering the extermally programmable version (3B20-00) and the AC1310 which houses the user supplied resistors that determine the excitation voltage and frequency and the module's gain. The bandwidth of ail standard 3B20's is 100Hz. A factory configured 3B20CUSTOM can have a bandwidth thatvaries up to1/10 the excitation frequency.

## SPECIFICATIONS

(typical @ +25°℃ and ±15V, +24Vdc power)

Modet

38:20

1SmV s · 150mV res

Minimum Segitiv ity

.75mVN

10V@ +5mAmd←20A r 020mA RL =8500

rho m

Aocuresy

±0.1% Spems

Noelirnerity

±0.05% Spun

Vaitrm Ougae?

Zaro

±0.005% Spm/C

Gpto elnp&gt;rindo m

ods

±0.01% Spun/C

Zoro

±0.00254% Spmn/C

Spin

±0.0025% RendingC

Excitatian

Valtua

22 r · 10V s

Voltag Tolarinos

±2.5%

Proqpnocy

1kHz · 10kHs

Bxcitntian Driv

Up to 20mA rm min

Bxcitnton Harmonic Dintortioe

130V rs,Cotino

Valtage Output Protactian.

ContioonsShort toGround

paoig sdo xey

130V reas, Coxtinnous

Span Adjestmnt?

±25h of apen, mminimm

Zaro Adjutimane

±lV,miim

Phare Adjentmmut Rango

0. 4.25°min 1HHs

0- 14°min@3.28kHs

0.37.25mim@10ds

## Bendwidttr

100Hs

06 0 wLL modnd

Ses

Ioput Rerirtnnce

100MQ

Input Bis Crut

100A

Power Supplins?

±15V lnpur Suppliou Raog

13V18V)

Suppty Rajectiou

±0.03% Spm/

Supply Ceecs

±6SunA mx ptus cxcitncon curens

+24V Loop Supply Rsnge

+13.5V∞+30V

Supply Rajoction

0.001% Spaa/V

Supply Carnct

27A(n+PS)

Si3.150"x0.775"x3.395"

Bnvirawotl

Teupundure Rungo, Rated

2+

smpumdim ehuns

+

Relative Humidiry

0t 95% @ 60C Nancondening

RP1 Sascaptiblity

+0.5% Span Errar 5W @40am0@ 3fL

## NOTES:

## Ouput sp4n  20 Vdls

- 1 Por a 0-20nA mmga, sypical mtc 10A

3 Incindu cadutdn ddif.

4 Locodu encudet ctntcry.

C

cellhncon l de

7 +24V c pr  r g e

7g m  P a ASf     130    m

Specifcadou mtje co chnge wns m.

## ORDERINGINFORMATION

Model Number

Excitation and Sensitivity

3B20-00

ExtemallyProgrammable

3B20-01

5Vrms @3kHz,2mV/V

## GAINSETTINGRELATION

The gain G is set by R4B which is determined from the following equation:

R4B = 20k*Vrms FS/(1.11-VmmsFS)

(VrmsFS =Full Scale rms Input)

## EXCITATIONVOLTAGESETTINGRELATION

With the AC1310, the excitation voltage amplitude is set by R1 whichis determined from the relation:

R1 = (10kQ x Vrms)/(14.33V - Vrms)

Vrms is the desired rms amplitude of the oscillation, and it can be selected for any value between 1V and 10V.

## EXCITATIONFREQUENCYRELATION

The excitation frequency can be setfor any value between 1kHz and 10kHz by resistors R2 and R3A. These values are determined by the equation below:

R2, R3A = 10%/(f x 6.3)

where f is the desired frequency of oscillation. These resistors should be installed as indicated in figure 2.

## LIMITS

The ranging card can be used to create a wide range of special transfer functions, but there are practical limits that must be observed. The allowable limit for the excitation voltage is 2Vrms to 10Vrms and 1kHz to 10kHz. The allowable input voltage for the 3B20 is ±150m V rns. The range of the module's voltage output adjustment is at least +0.5V at the module output and can, therefore, correct any input offset error of less than 0.5V/Gain for the 3B20. If possible the resistors used should be 1% tolerance, 10ppm. See Appendix A for a detailed discussion of limits, crror contributions, and temperature effects of the ranging card.

Figure 23B20 CustomRanging

<!-- image -->

## Gain, Excitation Voltage and Frequency Selection

R1

Excitation Amplitude

R2

Excitation Frequency

R3A

Excitation Frequency

R4B

Gain

## 2.1.8 MODELS3B30AND3B31

## FEATURES

Accepts Millivolt and Volt Inputs

3B30:±10mVto±100mV

3B31:±1Vto±10V

ReliableTransformerIsolation ±1500V CMV 160dB CMR Meets IEEE-STD 472:TransientProtection(SWC)

## FUNCTIONALDESCRIPTION

Model3B30is anisolatedmillivoltinputdevicethatisdesigned to accept millivolt signals ranging from ± 10mV to ± 100mV. Model 3B31 is an isolated voltage input device that is designed to accept voltage signals ranging from ± 1V to ± 10V.

Figure 2.1.8.1 shows a functional diagram for models 3B30 and 3B31.Input protection of up to 220V is provided on the input screw terminals. The signal is then amplifed and filtered to give the high level voltage output. Chopper based amplification is used to assure low drift and excellent long term stability.Transformercouplingisusedtoachievestable, galvanic isolation between input and output.Both the voltage andcurrent outputs canbeindependently adjustedover a ± 5% span range for zero and span with the front panel accessible potentiometers. The current output,which has a 130V output protection, interfaces with user equipment through screw terminal connections.

## FINECALIBRATION

Eachmodelis factory calibratedfor a specifiedrange to provide zero and span accuracy of ± 0.1% of span. User accessible zero and span trim potentiometers providing a ±5% adjustment range permit precise field calibration of boththevoltage output andthe current output.The two outputs are adjusted independently and are noninteractive. The following nonrecursive adjustment procedure is recommended:

1. Connect model 3B30(3B31)as shown in Figure 2.1.8.1 with Rl = 250Ω.
2. Apply V1n = 0 volts, adjust Vz for VouT = OV ± 10mV and Iz for IouT = 4mA ±0.016mA or the measured voltage across RL = + 1V ±4mV.
3. Apply V1n = + Full Scale adjust Vs for VouT = + 10V ± 10mV and Is for IouT = 20mA ±0.016mA or the measured voltage across RL = + 5V ± 4mV.

If a 0-20mA output is desired for a 0 to + 10V output, adjust Iz for IouT = 0mA ±0.020mA in step 2 and Is for IouT = 20mA ±0.020mA'in step 3.(A typical minimum output current is 10μA with 0-20mA operation).

If the current output is to be proportional to a -- 10V to +10V output instead of a 0 to + 10V output, Iz should be adjusted for a - Full Scale input in step 2.

## OPTIONALZEROSUPPRESSION/CUSTOM CALIBRATION

A wide zero suppression capability and easy field calibration are available with a plug-on ranging card, AC1310. If a special input range is desired, it can be provided by ordering the externally programmable version of the desired module (i.e., 3B30-00)and the AC1310 which houses user supplied resistors that determine the zero and span of the new range.A special range can alsobefactory configured.Consult thefactory for details.

Figure2.1.8.13B30and3B31FunctionalBlockDiagram

<!-- image -->

The basic transfer function of both the3B30 and 3B31 is:

Where

$$Vo = Gx(Vin - Vz)$$

Vo =

Output Voltage

G =

Gain

VIN =

Input Voltage

Vz

Zero SuppressionVoltage

## GAINSETTINGRELATION

With the AC1310, the gain G is set by R1, which forms part of an internal divider and is determined from thefollowing relation:

3B30

3B31

<!-- formula-not-decoded -->

Gain G is a ratio of the change of output to the input change that produced it.Model 3B31 is a 3B30 with a 10× normal modeinput attenuator.The attenuation is done before the zero suppression or gain,which causes a change in these relations. If there is to be no zero suppression, R2 should be a jumper and R; should be left open. These resistors should be installed as indicated in Figure 2.1.8.2.

Figure 2.1.8.2 3B30 and 3B31 Custom Ranging

<!-- image -->

| GAINSELECTION ONLY | GAINANDZERO SUPPRESSION |
| - | - |
| Gain Resistor Jumper Open Open | Gain Resistor Zero Suppression Resistor Zero Suppression Resistor Open |

## SPECIFICATIONS

## (typical @+25℃ and ±15V,+ 24V dc power)

| Model | 3B30 | 3B31 |
| - | - | - |
| Inputs | =10mVto=100mV | 1Vto±10V |
| Outputs | ±10V'±5mA 4-20mA or 0-20mA |  |
| MaximumCurrent Output Range | R.=0to850 0-31mA |  |
| Accuracy | ± 0.1% span |  |
| Nonlincarity | ± 0.01% span |  |
| Stability vs.Ambicnt Temperature |  |  |
| Voltage Output |  |  |
| Zero | lμV/C(RTI) |  |
| Span | ± 0.0025% reading:C |  |
| Current Output(w.r.t.Voltagc Output) |  |  |
| Zero | ±0.0025% span/℃ |  |
| Span | ±0.0025% rcading/C |  |
| Common ModeVoltage,Input toOutput | ±1500V pk max |  |
| CommonModeRejection(50Hzor60Hz |  |  |
| Ikf)Source Unbalance | 160dB | 160dB3 |
| Normal Mode Rejection(t 50Hzor60Hz | 60dB | 食 |
| DifferentialInputProtection | 220V rms,cont. |  |
| Voltage OutputProtection | Continuous Short to Ground |  |
| Current Output Protection | 130V rms, cont. |  |
| Zero and Span Adjustment Range | ± 5% of span |  |
| Response Time to 90% Span | 0.2sec |  |
| lnputTransientProtection | Meets IEEE-STD472(SWC)* |  |
| Input Resistance | 15M{1 | 650kΩ |
| Input Bias Current | 3nA |  |
| Input Noise | 0.2μVrmsat10Hz bandwidth |  |
| Output Noise | 50μV rms in 100kHz bandwidth |  |
| Bandwidth | 3Hz(-3dB) |  |
| Power Suppliess |  |  |
| 15V Input Supplies Range |  |  |
| (RatedOperation) | ±(11.5V to 16.5V) |  |
| Supply Rejection | ± 0.01% span/V |  |
| Supply Current | ±10mA |  |
| +24V Loop Supply Range | + 12V to + 30V |  |
| SupplyRejection | 0.0002% span/V |  |
| Supply Current | 27mA(at +FS) |  |
| Size | 3.150" × 0.775" × 3.395" |  |
| Environmental |  |  |
| TemperatureRange,Rated Performance | -25°℃to+85℃ |  |
| StorageTemperatureRange | -55°℃to+85°℃ |  |
| RelativeHumidity Conforms toM1L Spec2020to95%(60°C | noncondensing |  |
| RFISusceptibility | ±0.5% span error, |  |

±0.0025% span.C

NOTES Fora0-20mArange,atypicalminimum ouiputcurrentis 10μA. Accuracyspecincludesthecombinedeffcisfrepaabilityhystereisandlinearityos notinclude sensor or signal source error. Models3B31-02and3B31-03haveCMRvaluesof150dBand145dBrespectively. Awiderangeoferosuppressionandcustomcalbrationmaybeaccomplished withacusom rangingcard，AC1310. sd output is used, or a current output load of 400f1 or less is desred, - 1V is allthat is required. *Specifications same as 3B30. Specifications subject to change wighnut notice.

5W( 400MHz(r3ft.

## ORDERINGINFORMATION

Model Number

| Input Range |  |
| - | - |
| Low Level, |  |
| ExternallyProgrammable3B30-00 |  |
| ±10mV | 3B30-01 |
| ±50mV | 3B30-02 |
| ±100mV | 3B30-03 |
| High Level, |  |
| ExternallyProgrammable3B31-00 |  |
| ±1V | 3B31-01 |
| ±5V | 3B31-02 |
| ±10V | 3B31-03 |

## ZEROSUPPRESSIONVOLTAGE

The zero suppression voltage,Vz, can be set for any value between -3.175V and +3.175V for the 3B30 and -31.75V to + 31.75V for the 3B31 through the use of R2 and R; and isdeterminedfromthefollowingrelations:

<!-- image -->

with thesignof Vzdeterminedby the choice of locationA (positive)or locationB(negative)forR;(see Figure 2.1.8.3). The total resistance of (R2+R3) should be approximately 10k2to avoid takingexcessive currentfromthevoltage reference or self heating in the resistors.(For the 3B31,the 31.75V term is a function of the10× attenuation of the input signal.The internal voltage reference is 3.175V and high watt resistors are not required for zero suppression). Using 10kΩ as the total value, R2 and R are determined from the following relations:

×10kΩ

Figure2.1.8.33B30and 3B31ZeroSuppressionResistors

<!-- image -->

## LIMITS

The ranging card can be used to create a wide range of special transfer functions,but there are practical limits that must be observed.For the3B30,the maximum differential input voltage for normallinear operation is±1V.For the 3B31, themaximumdifferentialinputvoltagefornormallinear operation is ± 2oV. The range of the voltage output adjustment is at least±0.5Vatthemodule output andcan therefore correct any input offset error ofless than 0.5V/Gainforthe 3B30 and5V/Gainforthe3B31.If possible theresistors used should be 1% tolerance, 10ppm. See Appendix A for a detailed discussion of limits,error contributions,and temperature effects of the ranging card.

## 2.1.9 MODEL3B34

## FEATURES

Linearized Outputs

Accepts RTD Inputs

Sensor ExcitationProvided

Reliable Transformer Isolation

±1500VCMV

160dB CMR

MeetsIEEE-STD 472:TransientProtection(SWC)

Low Conformity Error

Low Lead Resistance Effect

## FUNCTIONALDESCRIPTION

The 3B34 provides 3 wire lead resistance compensation and canbeconnectedto2,3,or 4wire100ΩplatinumRTDs (Resistance Temperature Detectors),2 or 3wire 10Ω copper RTDs,and 2,3,or 4 wire 120Ω nickel RTDS.The automatic lead wire compensation eliminates the effect of lead resistance from 3wire sensorswith an accuracy of ±0.02°C/Ω.Platinum and nickel RTD signals are internally linearized. Copper RTDs are linear devices.

Figure 2.1.9.1 shows a functional diagram for model 3B34. A sensor excitation current is provided for each module: 0.25mA for platinum and nickel RTDs,1.0mA for copper RTDs. Input protection of up to 220V for the input and excitation circuitry is provided. The signal is then amplified, linearized, and filtered to give the high level voltage output. Chopper based amplification is used to assure low drift and excellentlongterm stability.Transformer coupling isused to achieve stablegalvanicisolationbetween input andoutput. Both the voltage and current outputs can be independently adjusted over a ±5% span range for zero and span with the front panel accessible potentiometers. The current output, which has 130V output protection, interfaces with user equipmentthroughscrewterminalconnections.

## FINECALIBRATION

The 3B34 is factory calibrated for a specified range to provide zero and span accuracy of ±0.1% of span.User accessible zero andspantrimpotentiometersprovidinga±5%adjustment rangepermitprecisefieldcalibrationofboth thevoltage output and the current output. The two outputs are adjusted independently and arenoninteractive.Thefollowing nonrecursive adjustmentprocedureisrecommended:

- Connect model 3B34 as shown in Figure 2.1.9.1 with R,=250Ω.Substitute a resistance standard for the RTD.
2. Determine theminimum and maximum resistance valuesof theRTDfromstandardresistance/temperature tables. (For example, a measurement range of 0 to 100°C for a 10oΩ platinumRTD corresponds to a resistance range of 100.00Ω to138.50Ω.)
3. Connect the required minimum input resistance standard, adjust Vz for VouT = 0V ± 10mV and Iz for IouT = 4mA ±0.016mA or the measured voltage across R, = + 1V ±4mV.
4. Connect the required maximum inputresistance standard, adjust Vs for VouT = + 10V ± 10mV and Is for IouT = 20mA ±0.016mA or the measured voltage across R, = + 5V ±4mV.

If a 0-20mA output is desired,Iz should be adjusted for OmA±0.020mA in step 2 andIs should be adjusted for IouT = 20mA ±0.020mA in step 3. (A typical minimum output current is 10uA with 0-20mA operation).

Figure2.1.9.13B34FunctionalBlockDiagram

<!-- image -->

## OPTIONALZEROSUPPRESSION/CUSTOM CALIBRATION

A wide zero suppression capability and easy field calibration are available with a plug-on ranging card, AC1310. A special input range can be provided by ordering the externally programmable version of the desired module(i.e., 3B34-00) and theAC1310whichhouses usersuppliedresistors that determine the new range. A special range can also be factory configured. Consult the factory for details.

For platinum and nickel RTD applications where internal linearizationisrequired,thefollowingrelations determine the values of the custom ranging components. These relations assume the use of a 0 to +10V output span. Contact the factoryfor information on any other output range.

Linearization Resistor:

<!-- formula-not-decoded -->

Zero Suppression

Resistor: RA = Rz △RFS Where Q： △RMS (a measure of nonlinearity) Rz = Resistance of the RTD at the temperature TmIn that is to give Vo = OV ARFS 1 G 2×104(Q-1

△RFs is the change in resistance from TmIN to TmAx, which will give Vo = + 10V △Rms is the change in resistance from TMIN to TMID, which

will give Vo = +5V

Figure 2.1.9.2 graphically shows the RTD values needed for ranging the 3B34 while Figure 2.1.9.3 depicts the mounting locations of the ranging resistors.

Figure 2.1.9.2 RTD Values Needed for Ranging Model 3B34

<!-- image -->

## SPECIFICATIONS

(typical @ + 25°℃ and ±15V,+ 24V dc power)

Model

3B34

Iaputs

100Platinum RTD,2,3,or4wire,α =0.00385 10nCopper RTD,

2or3Wire

120NNickel RTD,2,3,or4 Wire

Outputs

4-20mA or0-20mA (@ R, =0to 850Ω1

0to+10V@5mA

Maximum Current Output Range

0-31mA

Accuracy' Noolincarity

± 0.1% span

± 0.05% span

Stability vs.AmbientTemperature

Voltage Output

Zero

±0.02°℃C

Current Output(w.r.t.Voltage Output) Zero Span

Span

± 0.0025% reading/℃

± 0.0025% span/℃

± 0.0025% reading/C

Common ModeVoltage,inputtoOutput Common ModeRejection @ 50Hzor60Hz ikn Source Unbalance

±1500V pk max

160dB

NormalModeRejection@50Hzor60Hz

60dB

SensorExcitationCurrent(100nPt,i20nNi)

0.25mA

(10nCu)

1.0mA

Lead Resistance Effect(i00Pt,120Ni) (10nCu)

±0.02°℃/n

±0.2°℃/n

Differential lopurProtection?

220V rms,cont.

Voltage OutputProtection

Continuous Short to Ground

130V rms,cont.

Zero and Span AdjustmentRange

± 5% of span

Response Time tn 90% Span

0.2sec

Input Resistance

15Mn

InputBiasCurrent

3nA

InputNoise

0.2μVrmsat 10Hzbandwidth

Output Noise

Bandwidth

50μVrmsin 100kHzbandwidth

3Hz(-3dB)

Power Suppliess

15Vinput Supplies Range

(RatedOperation)

±(11.5Vto 16.5V)

Supply Rejectinn

± 0.01% span/V

Supply Current

± 10mA

+24V Loop Supply Range

+ 12V to + 30V

Supply Rejectinn

0.0002% span/V

SupplyCurrent

27mA(at +FS)

Size

3.150* × 0.775" × 3.395"

Environmcntal

Temperature Range,Rated Performance

-25°℃0+85°℃

Storage TemperatureRange

-55℃to+85℃

Relative HumidityConfnrmsnMILSpec2020tn95%@60°Cnnncondensing RFISusceptibility

±0.5% span error, 5W @ 400MHz @·3ft.

NOTES

Fora0-20mAnoge,a typical minimum outputcurreur is 10A.

AcucypeicludescobidefectfrpbiltyyrisndlncrityDos not include sensor or sigmal source error.

1ncludes excitation circuitry.

A widerangef zeroupprionandcustom calibrtion maybe sccoplised withuslom rngingcurd,AC1310.

output is ued, oracrretoutu ld f400orles sdesired, ± 15Visll thatisrequied. Specifications subject to chsnge witbour notice.

## ORDERINGINFORMATION

Range in °℃C

2,3 or4 Wire RTD

U001

α=0.00385

Externally Programmable

3B34-00

-100 to +100

3B34-01

0to+100

3B34-02

0to + 200

3B34-03

0to+600

3B34-04

Range in °℃

2or3WireRTD

100Copper

Externally Programmablc

3B34-C-00

0to120(10Ω@0℃)

3B34-C-01

0 to 120(100 @ 25℃)

3B34-C-02

Range in °℃

2,3,or4 Wire RTD

1200 Nickel

ExternallyProgrammable

3B34-N-00

0to+300

3B34-N-01

Figure 2.1.9.3 3B34 Custom Ranging

<!-- image -->

For copper RTDs, or for platinum or nickel RTD applications which do not require internal linearization, the following customrangingprocedureapplies:

1. Output voltages at the endpoints of the span may be anywhere in the range of-10V to +10V.
2. 2.Ranging components are computed from:

Gain Setting Resistor:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Zero Suppression

Resistor:

Where VFs =Positive full scaleoutput voltage desired

Rz =Resistance of the RTD at the temperature that is to give Vo= OV

ARFS =Change in RTD resistance from Rz to the full scale temperature.

The fact that Rz is set to the zero volt output point does not mean that negative outputs will not be meaningful; it just provides the simplest relation.Once R, and Rz are determined, the output voltage at any RTD temperature can befound,given the RTD's resistance at that temperature (RrrD), from the following relation for the 3B34-00 or the 3B34-N-00:

<!-- formula-not-decoded -->

For the 3B34-C-00,the relation is:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

These relations are thegeneraltransferfunctionsfor the modules when linearization is not used.

The ranging card can be used to create a wide variety of special transfer functions with virtually any type RTD. RTDs withaconcavedowntemperaturecharacteristic shouldbe conditioned with the 3B34-00. RTDs with a concave up temperature characteristic should be conditionedwith the 3B34-N-00. Any type RTD can be used with nonlinearized custom ranging.

## LIMITS

There are practical limits that must be observed when ranging the 3B34.The maximum RTDvalue in the measurement range of interestmustnot exceed10kQforthe3B34-00and 3B34-N-00 or 2.5kQ for the 3B34-C-00.The range of the voltage output adjustment is at least ± 0.5V at the module output andcanthereforecorrect any errorless than0.5V/Gain. If possible the ranging resistors used should be 1% tolerance, 10ppmwhile thelinearization resistor canbe a50ppmpart. contributions, and temperature effects of the ranging card. See Appendix Afor a detailed discussion of limits,error

## FEATURES

Accepts J,K,T,E,R,S or B Thermocouple Inputs Reliable Transformer Isolation

- ±1500VCMV

160dB CMR

MeetsIEEE-STD472:TransientProtection(SWC) Internal Cold Junction Compensation Open Thermocouple Detection

## FUNCTIONALDESCRIPTION

The 3B37 accepts its signal from type J, K,T, E, R,S, and B thermocouples and provides two high level outputs that are proportional to the input signal.

Figure 2.1.10.1 shows a functional diagram for the model 3B37.Input protection of up to220V is provided for the input circuitry. Cold Junction Compensation with an initial accuracy of±0.5°C is performed in each unit with the external sensorprovided on all channelsof the3BSeriesbackplane. The signal is amplified and filtered to give the high level voltage outputs. Chopper based amplification is used to assure low drift and excellent long term stability. Transformer coupling isused to achieve stable galvanicisolationbetween input and output. Both the voltage and current outputs can be independently adjusted over a ± 5% span range for zero and span with the front panel accessible potentiometers. The current output, which has 130V output protection, interfaces with user equipment through screw terminal connections.

## DOWNSCALEOPENINPUTDETECTION

The3B37provides upscale open thermocouple detection when used under normal operation.Downscale open thermocoupledetection canbeprovidedbyinstallinga220MQ resistor across screw terminals 2 and 4. This resistor could be a 0.25W carbon comp and need not be a tight tolerance (± 20%). The addition of this resistor reverses the input bias current which provides downscale open input detection.

## FINECALIBRATION

The3B37isfactory calibratedfor a specifiedrange toprovide zero and span accuracy of ± 0.1% of span.Cold junction sensors, with an initial accuracy of ±0.5°C are provided on eachbackplane channel.Ifgreater accuracyisdesired,the modules shouldbecalibratedin the actualbackplanechannel that they will be installed in. User accessible zero and span trimpotentiometers providing a± 5% adjustment range permit precise field calibration of both the voltage output and the current output. The two outputs are adjusted independently and are noninteractive.Thefollowing nonrecursive adjustment procedure is recommended:

1. Make connections as showninFigure 2.1.10.1with RL = 250Q. Use a precision millivolt source.
2. Measuretheambienttemperatureofthescrew terminalblockanddeterminethemillivoltoutputfor the thermocouple typebeing used from standard millivolt/temperature tables. This value will be inverted andadded to themillivolt span of the thermocouple being simulated.
3. Determinethezeroandfullscalepointsfor the measurement range from standard millivolt/temperature tables, and add to the number determined in step 2.
4. Apply Vin for the minimum input signal (determined in step 3), adjust Vz for VouT = .0V ± 10mV and Iz for IouT = 4mA ±0.016mA or the measured voltage across RL=+1V ±4mV.
5. Apply V1n for the maximum input signal (determined in step 3), adjust Vs for VouT = + 10V ±10mV and Is for IouT = 20mA ±0.016mA or the measured voltage across RL = + 5V ±4mV.

Example: Type J 0°C -500°℃

Zero and full scale values:

0mVto+27.388mV 1.277mV(invert sign) -1.277mVto+26.111mV

Outputatambienttemperature:

Correctedzero andspanvalues:

Figure2.1.10.13B37FunctionalBlockDiagram

<!-- image -->

If a 0-20mA output is desired,Iz should be adjusted for IouT = 0mA ± 0.020mA in step 4 and Is should be adjusted for IouT = 20mA ±0.020mA in step 5. (A typical minimum output current is 10μA with 0-20mA operation).

The 3B37 might alsobe calibrated using an ice bath setup.

## OPTIONALZEROSUPPRESSION/CUSTOM CALIBRATION

A wide zero suppression capability and easy field calibration are available with a plug-on ranging card, AC1310. If a special input range is desired, it can be provided by ordering the externally programmable version of the desired module (i.e., 3B37-X-00)and theAC1310whichhouses user supplied resistors that determine the zero and span of the new range. A special range can also be factory configured.Consult the factory for details.

The basic transfer function of the3B37 can be expressed as:

Where

$$Vo Gx(Vin - Vz)$$

Vo

Output Voltage

G =

Gain

VIN

Input Voltage

Vz =

ZeroSuppressionVoltage

The output voltages for a given temperature span and thermocouple type are available from standard tables,and these values should be substituted in the above equation.

## GAINSETTINGRELATION

With the AC1310, the gain G is set by R1, which forms part of an internal divider and is determined from the following relation:

<!-- formula-not-decoded -->

Gain G is a ratio of the change of output to the input change that produced it. If there is to be no zero suppression, (i.e., 0°C = OmV = 0V output) then R2 should be a jumper and R3 should be left open.Refer to the cold junction compensation sectionfor thevalueforR4B. These resistors should be installed as indicated in Figure 2.1.10.2.

## SPECIFICATIONS

(typical @ + 25°℃ and ± 15V, + 24V dc power)

Model

| Inputs |  |
| - | - |
| Outputs | Thermocouple Types J,K,T,E、R,S,B 01o+10V（5mA 4-20mA or0-20mA  R.=0to850 |
| Accuracy? | ± 0.1% span |
| Nonlincarity | ± 0.01% span |
| Stability vs.AmbicntTemperature |  |
| VoltageOutput |  |
| 0 | 0.02℃℃ |
| Span | ±0.0025% reading/C |
| Current Output(w.r.t.Voltage Output) |  |
| Zero | ± 0.0025% span/C |
| Span | ±0.0025% reading/²C |
| CommonModeVoltage,InputtoOutput | ±1500V pk max |
| CommonModeRejection50H2or60H2 1k{ Source Unbalance | 160dB |
| Normal ModeRejection(50Hzor60H2 | 60dB |
| Differential InputProtection | 220Vrms,cont. |
| VoltageOutputProtection | Continuous ShorttoGround |
| Current OutputProtection | 130V rms, cont. |
| Zeroand Span Adjustment Range | ± 5% of span |
| Response Time to 90% Span | 0.2sec |
| InputTransientProtection | MeetsIEEE-STD472(SWC) |
| Input Resistance | 15MS |
| Input BiasCurrent | 15nA |
| Input Noise | 0.2μVrms at 10Hzbandwidth |
| Open Input Response | Upscale |
| Open Input Detection Time | 10sec |
| Output Noisc | 50μVrmsin100kH2bandwidth |
| Bandwidth | 3Hz(-3dB) |
| Cold Junction Compensation |  |
| Initial Accuracy | ±0.5°℃ |
| vsTemperature（+5°Cto+45°℃) | ±0.5°℃ |
| Power Supplies6 |  |
| 15VInput Supplies Range |  |
| (Ratcd Operation) | ±(11.5V to 16.5V) |
| Suppiy Rejection | ±0.01% span/V |
| Supply Current | ± I2mA |
| +24V Loop Supply Range | +12V to + 30V |
| Supply Rejection | 0.0002% span/V |
| Supply Current | 27mA (at + FS) |
| Size | 3.150" × 0.775" × 3.395" |
| Environmental |  |
| TemperatureRange,Rated Performancc | -25°℃to+85℃ |
| StorageTemperaturcRange | -55℃to+85°℃ |
| Relative Humidity Conforms toMILSpec202 | 0to95%(α60°Cnoncondensing |
| RFISusceptibility | ±0.5% span error,5W (c |

## NOTES

Accuracyspecincludesthecombinedefectsofrepeatability，hysteresisandlinearityDoes not include sensor or signal source error.

3B37

400MHz(α 3ft.

Fora0-20mArange,atypicalminimum outputcurrent is10μA.

'A wide range of zero suppressionand custom calibration may be accomplished with acustom ranging card，AC1310.

Compensation errorcontributed byambienttemperature changes.

WhenusedwithCJCsensorprovidedon3BSeriesbackplanes.

Specifications subject to change without notice. outputis used,oracurrent output load of 400flor less is desired, 15V is allthatis required.

## ORDERINGINFORMATION

EXAMPLE

MODEL3B37-K - 02

Select Thermocouple Type

J,K,T,E,R,S or B

Select Temperature Range 01 through 06

| Range in °C(°F) | TC Type | No. |
| - | - | - |
| -100 to + 760 | J | 01 |
| (-148 to + 1400) -100 to + 1350 | K | 02 |
| (-148to +2462) -100 to +400 | T | 03 |
| (-148 to + 752) 006+ 010 | E |  |
| (32to + 1652) 0 to + 1750 (32to + 3182) | R,S | 05 |
| 0 to + 1800 (32to + 3272) | B | 06 |

<!-- image -->

GAIN,ZEROSUPPRESSION

GAINSELECTION

ONLY

SUPPRESSION

GAIN AND ZERO

ANDCOLDJUNCTION

COMPENSATION

R

Gain Resistor

GainResistor

GainResistor

R2

R3

Open

Jumper

ZeroSuppressionResistor ZeroSuppression Resistor

ZeroSuppression Resistor ZeroSuppression Resistor

RB

Open

Open

CJCResistor

Figure2.1.10.23B37CustomRanging

## ZEROSUPPRESSIONVOLTAGE

The zero suppression voltage, Vz, can be set for any value between -3.175V and + 3.175V through the use of R2 and R and is determined from the following relations:

<!-- formula-not-decoded -->

with the sign of Vz determined by the choice of location A (positive) or location B (negative) for R3, (see Figure 2.1.9.3). The total resistance of (R2 + R3) should be approximately 10ktoavoid takingexcessive currentfromthevoltage reference or self heating in the resistors.Using 10k as the total value, R2 and R; are determined from the following relations:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Figure2.1.10.33B37ZeroSuppressionResistors

<!-- image -->

## COLD JUNCTION COMPENSATION SELECTION

The3B37incorporatesinternalcold junction compensation circuitrywhichisusedwiththeexternalsensorsincorporated in the 3B Series backplanes.The calibration of this circuitry is accomplished with a resistor installed in position R4B. The values for thermocouple types J, K, T, E, R, S and B are defined below; if another type is required, consult the factory for the required resistor value.

TCType J K T E R S B R4B 2100 1650 165Ω 243Ω 23.7Ω 23.70 Jumper(0Ω)

## LIMITS

The ranging card can be used to create a wide range of special transfer functions, but there are practical limits that must be observed.Themaximumdifferentialinputvoltagefornormal linear operation is ± 1V. The range of the voltage output adjustment is at least±0.5V at the module output and can therefore correct any error of less than 0.5V/Gain.If possible the resistors used should be 1% tolerance, 10ppm. See Appendix A for a detailed discussion of limits, error contributions, and temperature effects of the ranging card.

## FEATURES

AcceptsInputsfrom±10mVto±10VInputs 10kHzBandwidth

Dual High Level Outputs

Voltage:±10V

Current:4-20mA/0-20mA

High Accuracy:±0.1%

LowDrift:±2μV/C

ReliableTransformerIsolation

±1500VCMV,CMR=100dB

MeetsIEEE-472:TransientProtection(SWC)

InputProtection:22oVrms Continuous

ReliablePinandSocketConnections

## FUNCTIONALDESCRIPTION

that is designed to accept signals ranging from ± 10mV to The3B40isanisolatedwidebandmillivoltinputmodule ± 100mV. Model 3B41 is an isolated wideband voltage input from±1Vto±10V.Eachmodelhas a10kHzbandwidthto interface to dynamic signals.

Figure 2.1.11.1 shows a functional diagram for models3B40 and 3B41. Input protection of up to 220V rms is provided on the input screw terminals.Transformer coupling is used toachievestablegalvanicisolationbetweeninputandoutput. Both the voltage and current outputs can be independently adjusted over a± 5%span range for zero and span with front panel accessible potentiometers. The current output, which has 130V rms output protection, interfaces with user equipmentthrough screwterminalconnections.

## FINECALIBRATION

Each model is factory calibrated for a specified range to provide zero and span accuracy of ±0.1% of span.User accessible zero and span trimpotentiometers providing a ± 5% adjustment range permit precise field calibration of both thevoltage output and the current output.The two outputsareadjustedindependentlyandarenoninteractive. Thefollowing nonrecursiveprocedure isrecommended:

1. Connect model 3B40 (3B41) as shown in Figure·2.1.11.1 with RL= 250Ω.
2. Apply V1n = 0 volts, adjust Vz for VouT = 0V ± 10mV and Iz for IouT = 4mA ±0.016mA or the voltage measured across RL = .+ 1V ±4mV.
3. Apply V1n = + Full Scale, adjust Vs for VouT = + 10V ±10mV and Is for IouT = 20mA ±0.016mA or the voltage measured across R = + 5V ±4mV.

If a 0-20mAoutput is desiredfor a0to+10Voutput,adjust Iz for IouT = 0mV ±0.020mA in step 2 and Is for IouT =20mA ±0.020mA in step 3.(A typical minimum output currentis 10pA with 0-20mA operation.)

If the current output is to be proportional to a - 1oV to + 10V output instead of a 0 to + 10V output, Iz should be adjusted for a --Full Scale input in step 2.

## CUSTOMCALIBRATION

A powerful custom ranging capability is provided with a plug-on ranging card, AC1310. If a special gain is desired, it can be provided by ordering the externally programmable versionofthedesiredmoduleandtheAC1310whichhouses user suppliedresistors that determine thezero and span of the new range. Special ranges can also be factory configured. Consult thefactoryfor details.

Figure2.1.11.13B40and3B41FunctionalBlockDiagram

<!-- image -->

The basictransfer function of both the 3B40 and 3B41 is:

$$Vo G x(Vin - Vz)$$

Where

Vo =

Output Voltage

G

Gain

VIN =

Input Voltage

Vz 二

ZeroSuppressionVoltage

## GAIN SETTING RELATION

With the AC1310, the gain G is set by R1, which is determined from thefollowing relations:

<!-- image -->

R=G-0.4

GainGisaratioofthechangeofoutputtotheinputchange that produced it. Model 3B41 is a 3B40 with a 10× normal mode input attenuator.The attenuation is donebefore the zero suppression and gain.If there is to be no zero suppression, R2 should be a jumper and R should be left open. These resistors should be installed as indicated in Figure 2.1.11.2.

<!-- image -->

GAINSELECTION

SUPPRESSION

R

GainResistor

GainResistor Zero Suppression Resistor

R

Jumper

Open

Zero Suppression Resistor

R4

Open

Open

Figure 2.1.11.2 3B40 and 3B41 Custom Ranging

## SPECIFICATIONS

(typical @+25° and ±15V,+ 24V dc power)

| Model | 3B40 | 3B41 |
| - | - | - |
| Inputs | ±10mVto±1V | 1Vto=10V |
| Ouiputs | ± 10\'2mA |  |
|  | 4-20mA or 0-20mA  R.~0to850 |  |
| Accuracy' | 0.1% span |  |
| Nonlincarity | = 0.02% span |  |
| Stabilityvs.Ambient Temperature |  |  |
| Voltage Output |  |  |
| Input Zeru | 2μVC(RT1) | 10μVC |
| Output Zeru | ±25V | R |
| Span | ±0.0025%reading.C |  |
| Current Output(w.r.t.Voltagc Output) |  |  |
| Zero | ± 0.0025% span/C |  |
| Span | ±0.0025%readingC |  |
| Common ModeVoltage,Input to Output | ±1500V pk max |  |
| Common ModeRejection( 50Hzor60Hz |  |  |
| Ik Source Unbalance | 100dB | 85dB |
| Differential InputProtection | 220V rms,cont. |  |
| VoltageOutpu!Protection | Continuous Short to Ground |  |
| CurrentOutput Protection | 130V rms,cont. |  |
| Zero and Span AdjustmentRange | ±5%of span |  |
| Bandwidth(-3dB) | 10kHz |  |
| Response Time to 90% | 55μs |  |
| Input Resistance | 200MI) | 250k{1 |
| Input BiasCurrent | 5nA |  |
| Input Noise |  |  |
| (dc-IMHz;Rs=I0k{2) | 5μV rTc.s |  |
| OutputRippleand Noise | 25mVpktopk |  |
| Power Supplies+ |  |  |
| ±15V Inpur Supplies Range | (12Vto16.SV) |  |
| SupplyRejection | ±0.01% span/V |  |
| SupplyCurrent | 10mA |  |
| + 24V Loop Supply Range | + 12V to + 30V |  |
| SupplyRejction | 0.0002% span/V |  |
| Supply Current | 27mA(at + FS) |  |
| Size | 3.150"0.775"3.395" |  |
| Environmental |  |  |
| Temperature Range,Rated Performance | - 25°℃to+85℃ |  |
| StorageTempcratureRange | -55°℃to +85"℃ |  |
| RtlativeHumidity ConformstoMILSpec2020to95%40℃ | noacondensing |  |
| RFISusceptibility | ±0.5% span crror, 5W(:400MHz(r3 ft. |  |

NOTES

Accuracy spec includes che combined effecis of repeatabilsty.hysteresis and linearitv.Iuxes not include senxir or signal source error.

For a 0.20mA range, a typical minimum upur current is 10μA.

Customcalibration may he accomplished with a custom ranging card.AC1310.

Specificatons subject to change without notice.

24Vdepowersnlynecdedfordriving thecurrent oupu atupt50.1fnlvltage output is used, or a currenr output lkoad of 400f1 or less is desired. · I5V is al that s rcqured *Spccifications samc 2s 3R40.

## ORDERINGINFORMATION

| Input Range | Model Number |
| - | - |
| Low Level, |  |
| Externally Programmable 3B40-00 |  |
| ±10mV | 3B40-01 |
| ±50mV | 3B40-02 |
| ±100mV | 3B40-03 |
| High Level, |  |
| ExternallyProgrammable | e3B41-00 |
| ±IV | 3B41-01 |
| ±5V | 3B41-02 |
| ±10V | 3B41-03 |

## FREQUENCYRESPONSE

The standard bandwidth of the 3B40 and 3B41 is10kHz. This frequency response is determined by a two pole filter. A thirdpole is available toreduce thefrequency response of custom ranged units if desired. These modules can be configured at the factory with a 100Hz minimum bandwidth.

## ZEROSUPPRESSIONVOLTAGE

The zero suppression voltage, Vz, can be set for any value between -3.175V and + 3.175V for the 3B40 and -31.75V to+31.75V for the 3B41 through the use of R2and R; and is determinedfrom thefollowingrelations:

<!-- image -->

with thesignofVzdeterminedby thechoiceoflocationA (positive) or location B (negative)for R (see Figure 2.1.1l.3). The total resistance of (R2+ R3) shouid be approximately 10kΩto avoid taking excessive currentfrom thevoltage reference or self heating in the resistors.(For the 3B4l, the 31.75V term is a function of the10x attenuation of the input signal.The internal voltage reference is 3.175V so standard 100m W resistors are suitable for zero suppression.) Using 10kQ as the total value,Rz and R; are determined from the following relations:

Figure2.1.11.3 3B40and3B41ZeroSuppressionResistors

<!-- image -->

<!-- image -->

## LIMITS

The ranging card can be used to create a wide range of special transfer functions,but there are practical limits that must be observed.For the3B40,themaximum differential input voltage for normal linear operation is ±2.5V.For the 3B41, themaximum differentialinputvoltagefornormallinear operation is ± 25V. The range of the voltage output adjustment is atleast±0.5V atthemodule output andcan therefore correct anyinput offset error ofless thanO.5V/Gainfor the 3B40and5V/Gainforthe3B41.Ifpossible,theresistors used should be 1% tolerance,10ppm.See Appendix A for a detailed discussion of limits,error contributions,and temperature effects of theranging card.

## 2.1.12MODELS 3B42,3B43AND 3B44

## FEATURES

Dual High Level Outputs

Accepts20mVto550Vacinputs

Voltage:0 to+10V

Current:4-20mA/0-20mA

High Accuracy: ±0.5%

Low Drift: 50ppm/C

ReliableTransformerIsolation

±1500VCMV,CMR=100dB

MeetsIEEE-472:TransientProtection(SWC)

Input Protection: 220V rms Continuous (550V rms

for 3B44)

ReliablePinandSocketConnections

## FUNCTIONALDESCRIPTION

Models3B42,3B43and3B44aredesignedtoacceptac sinewave input signals.Model3B42 accepts signals ranging from 20mV to 1V rms, model 3B43 accepts signals ranging from 1V to 50V rms and model 3B44 accepts inputs ranging from 50V rms to 550V rms.

Figure 2.1.12.1 shows a functional block diagram for models 3B42,3B43 and 3B44.Input protection ofup to 220V rms (550Vrms for model 3B44)is provided on the input screw terminals. Each module uses an ac averaging technique. The input signal is rectified,filtered and scaled to give an rms reading for a sine-wave input. This scaling is not accurate for other input waveforms. Transformer coupling is used to achieve stable,galvanic isolationbetween input and output. Both the voltage and current outputs can be independently adjusted over a±5% span range for zero and span with front panel accessible potentiometers. The current output, which has 130V rms output protection, interfaces with user equipment through screw terminal connections.

## FINECALIBRATION

Eachmodel is factory calibratedfor a specifiedrangeto provide zero and span accuracy of ±0.5% of span. User accessible zeroand span trimpotentiometersproviding a ±5% adjustment range permit precise field calibration of both the voltage output and the current output. The two outputsareadjustedindependentlyandarenoninteractive. The following nonrecursive procedure is recommended:

1. Connect the unit as shown in Figure 2.1.12.1 with R. = 250Ω.
2. Apply V1n =0 volts, adjust Vz for VouT =0V ± 10mV and Iz for IouT = 4mA ± 0.016mA or the measured voltage acrossRL=+1V±4mV.
3. Apply V1n = + Field Scale, adjust Vs for VouT = + 10V ± 10mV and Is for IouT= 20mA ±0.016mA or the voltage measured across R=+5V±4mV.

If a 0-20mAoutput is desired for a 0 to+10Voutput,adjust Iz for IouT = 0mA ±0.020mA in Step 2 and Is for louT = 20mA ±0.020mA in Step 3.(A typicai minimum output current is 10μA with 0-20mA operation.)

## OPTIONALZEROSUPPRESSION/CUSTOM CALIBRATION

A powerful custom ranging capability is provided with a plug-on ranging card, AC1310. If a special range is desired, it can be provided by ordering the externally rangable version of the desired module(i.e.,3B42-00)and theAC1310 which houses user supplied resistors that determine the zero and span of the new range. Special ranges can also be factory configured. Consult the factory for details.

Figure2.1.12.13B42,3B43and3B44FunctionalBlock Diagram

<!-- image -->

The basic transfer function of the 3B42,3B43 and 3B44 is:

<!-- formula-not-decoded -->

where

Vo = Output Voltage

G = Gain

VIn = Input Voltage(rms)

Vz = Zero Suppression Voltage(rms)

Gain G is the ratio of the change of output to the input change that produced it.

## SCALINGRELATIONS

With the AC1310, the gain is set by R and R4B.R is used to control the scaling of input in each of these three models while R4B determines the gain from the rectifier on.Ris determinedfrom thefollowingrelations:

Where K =V av/V rms =0.900 for sinusoids Vm=full scale rmsinput voltage

<!-- image -->

Figure2.1.12.23B42,3B43and3B44CustomRanging

<!-- image -->

| SCALING SELECTIONONLY | SCALINGAND ZEROSUPPRESSION |
| - | - |
| R Input Scaling Resistor R2 Jumper R3 Open RB&#124;OutputScalingResistor | Input Scaling Resistor ZeroSuppressionResistor Open Output Scaling Resistor |

## SPECIFICATIONS

(typical @ + 25°℃ and ± 15V, + 24V dc power)

550V rms, continuous

| Model | 3B42 | 3B43 | 3B44 |
| - | - | - | - |
| lnputs,50Hz-400Hz | 20mV to 1V | 1Vto50V | 50Vto550V |
| Outputs | 0-10V @ 5mA |  |  |
|  | 4-20mA or0-20mA |  |  |
| Accuracy2 | @R=0108500 |  |  |
| Stability vs.Ambient Temperature | ± 0.5% span |  |  |
| VoltageOutput |  |  |  |
| Zero | ±0.005% span/℃ |  |  |
| Span | ±0.005% resding/℃ |  |  |
| Current Ourput(wrt Voltage Output) |  |  |  |
| Zero | ±0.0025% span/℃ |  |  |
| Span | ±0.0025% reading/C |  |  |
| Common-Mode Voltage |  |  |  |
| Input toOutput | ± 1500V peak tmax |  |  |
| Common-ModeRejection @50Hz or60Hz,1k source unbalance | 100dB |  |  |
| Differential Input Protection | 220Vrms,continuous |  |  |
| Vcltage Output Protection | Continuous Short toGround |  |  |
| Current Output Protcction | 130V rms, continuous |  |  |
| Zero and Span Adjustment Range | ±5% of span |  |  |
| Bandwidth | 3Hz |  |  |
| Response Time to 90% Span | 0.2 sec |  |  |
| lnput Transient Protection | McetsIEEE-STD-472(SWC) |  |  |
| InputResistance | 100M0 | 250kQ | IMQ |
| Input Bias Current | 1nA | SnA | 3nA |
| Output Noise | 50μVrms on100kHz |  |  |
| Power Suppliess | Bandwidth |  |  |
| ±15V Inpur Supplies Range |  |  |  |
| (Rated Operation) | (11.5V to I6.5V) |  |  |
| Supply Rejection | ±0.01% span/V |  |  |
| SupplyCurrent | +10mA,-10mA |  |  |
|  | + 12V to + 30V |  |  |
| SupplyRejection | 0.002% span/V |  |  |
| SupplyCurrent | 27mA(at+FS) |  |  |
| Size | 3.150*×0.775*×3.395* |  |  |
| Environmental |  |  |  |
| Temperature Range,Rated Performanct | -25°℃to+85°℃ |  |  |
| StorageTemperature Range | -55*Ct0+85°℃ |  |  |
| Relative Humidity Conforms to MIL Spec 202 | 09%60 Noncondensing |  |  |
| RFISusceptibility | 0.5% span error 5W@400MHz@3fcct |  |  |

NOTES

Custom calibration may be accoplisbed witb cutom rnging card,AC1310.

Fot a 0-20mA range, a typical minimun output current is t0μA. Acuypecincludesb cbiedeffecsfbiliy，ystreisippe dlinrity.Doesincderrl source error.

*Bandwidth represents = response to a chunge in amoplitude.

*Specifications sume as 3B42.

24Viledrdintlyvgutsd output loed of 400f2 or les is desired, ± I5V is sll that is required.

Specifications subject to change without nouice.

## ORDERINGINFORMATION

| Input Range | Model Number |
| - | - |
| Low Level ac(20mV - 1V rms), ExternallyProgrammable | 3B42-00 |
| 0-50mVrms | 3B42-01 |
| 0- 100mV rms | 3B42-02 |
| Volt ac(1V-50V rms), ExternallyProgrammable | 3B43-00 |
| 0-10V rms | 3B43-01 |
| Voltac(50V-550Vrms), ExternallyProgrammable | 3B44-00 |
| 0-150Vrms | 3B44-01 |
| 0-250Vrms | 3B44-02 |

The difference between these three models is in the input scaling.The scaling is done before the zero suppression or gainsothat themaximumvaluepresentedtotherectifier is 1Vrms.Thesignalisprocessedthesamefromthispointon in each of the three models.R4B is determined from the following relation,which is the same for all models:

<!-- formula-not-decoded -->

(10V represents the module's output span.)

If there is to be no zero suppression, R should be a jumper. These resistors should be installed as indicated in Figure 2.1.12.2.

## ZEROSUPPRESSIONVOLTAGE

The zero suppression voltage, Vz, can be set for any value between 0 and 1.23V. Since the signal varies from 0 to 1V dc at the amplifier input, a zero suppression voltage of 0 to 1V dc corresponds linearly to a 0-100% of full scale zero suppression.

The zero suppression resistor,Rz,is determined from the following relations for all three models:

<!-- formula-not-decoded -->

Rshouldbe installed as indicated inFigure 2.1.12.2.

## LIMITS

The ranging card can be used to create a wide range of special transferfunctions,but there are practical limits that must be observed.The allowableinput voltages are 20mV-1Vrms for the 3B42, 1-50V rms for the 3B43, and 50-550V rms for the3B44.The range of themodulesvoltage output adjustment is at least ±0.5V at the module output and can, therefore, correct any inputoffset error ofless than 0.5V/Gainfor the 3B42,25V/Gainforthe3B43,and275V/Gainforthe3B44. If possible, the resistors should be a 1% tolerance,10ppm. SeeAppendixA for a detailed discussion of limits,error contributions, and temperature effects of the ranging card.

## 2.1.13M0DELS3B45AND3B46

## FEATURES

Accepts Frequency Inputs

Dual High Level Outputs

Voltage:0to+10V

Current:4-20mA/0-20mA

High Accuracy:±0.1%

LowDrift:±500μV/C

ReliableTransformerIsolation

±1500VCMV

Meets IEEE-472:TransientProtection(SwC) InputProtection:22oVrmsContinuous ReliablePin and SocketConnections

## FUNCTIONALDESCRIPTION

Model3B45is anisolatedfrequencyinputmodule that is designed to acceptfull scale frequency signalsrangingfrom 25Hzto 1100Hz.Model3B46is an isolated frequencyinput module that is designed to acceptfull scalefrequency signals rangingfrom520Hzto25kHz.The3B45hasa15msdebounce optionthatisfactoryinstalledforrangeslessthan30Hz. Bothmoduleshave a user selectablethresholdofeither OV or1.6V,and an internal pull-up resistor for usewith switch closure inputs.

Figure2.1.13.1showsafunctionalblockdiagramformodels 3B45 and 3B46. Input protection of up to 220V rms is provided on thefourinput screwterminals.Theinput signal is compared tothe selectedthreshold and hysteresisand the comparator's output frequency is converted to a voltage.The signal is then amplified and filteredtogivethehigh levelvoltage output.Chopperbasedamplificationisusedtoassurelow drift and excellentlong term stability.Transformer coupling is used to achieve stable,galvanic isolation between input and output.Both the voltage and current outputs can be independentlyadjustedover a±5%spanrangefromzero and span with thefront panel accessible potentiometers.The current outputwhichhasI30Voutputprotectioninterfaces withuser equipmentthrough screw terminal connections.

## FINECALIBRATION

Eachmodelis factorycalibratedforaspecifiedrange to providezero and span accuracy of=0.1% of span.User accessible zero and span trim potentiometersprovidinga ±5% adjustment range permit precise field calibration of both thevoltageand current output.The two outputs are adjusted independently and are noninteractive.The following nonrecursive procedure is recommended:

- 1.Connect model 3B45(3B46)as shown in Figure 2.1.13.1 withR=2500.
- 2.Apply FIN=0Hz,adjust VzforVouT=0V ±10mV and Iz for LouT=4mA±0.016mA or the measured voltage acrossR=+1V±4mV.
- 3.Apply FIN=Full Scale, adjust VsforVouT=+10V ±10mVandIsforIour=20mA±0.016mAonthe measuredvoltage across R=+5V±4mV.

If a 0-20mA output is desired, adjust Iz for IouT =0mA ±0.020mA in Step 2 and Is for IouT= 20mA ± 0.020mA in Step3.(A typical minimum output current is 10uA with 020mA operation).

Figure2.1.13.13B45and3B46FunctionalBlockDiagrant

<!-- image -->

## OPTIONALZEROSUPPRESSION/CUSTOM CALIBRATION

A wide zero suppression capability and easy field calibration are available with a plug-on ranging card,AC1310.Ifa special input range is desired,it can be provided by ordering the externally programmable version of the desired module (e.g., 3B45-00)and theAC1310whichhousesuser suppliedresistors that determine the zero, span and hysteresis of the new range. Aspecialrangecan alsobefactoryconfigured.AnalogDevices willprovidethefunctionwhenamodel3B\_\_CUSTOMis ordered with the desired range.

Thebasic transfer function ofboth the 3B45and 3B46is:

Vo = Gx(FIN-Fz)

When

Vo =

Output Voltage

G = Gain(V/Hz)

FIN =

Input Frequency

Fz 二

ZeroSuppressionFrequency

## GAINSETTINGRELATION

With theAC1310,thegain G is set byR,which is determined fromthefollowingrelation:

3B45

3B46

R=GX1.20X106 R=GX2.65X107

Gain Gis a ratioofthe change ofoutput to theinput change that produced it.If there is to be no zero suppression,R should beleft open.If a hysteresis of 4V is acceptable,RA should be leftopen.Ifno hysteresis is desired,install'a jumper in RA.The gain resistor R,should be installed asindicated in Figure 2.1.13.2.

Figure2.1.13.23B45and3B46Custom Ranging

<!-- image -->

## SPECIFICATIONS

(typical @ + 25°℃ and ±15V, + 24V dc power)

Mode!

3B45

3B46

Inputs (Min and Max Spen)

25Hz~1100Hz

520Hz~25kHz

Input Voltage Level

10mV-220Vrms

Outputs

0-10V@5mA

420mA or0-20mA @

R=0to850n

Accuracy²

forIoput Overloed

31mA

±0.1% spen

Nonlinearity

± 0.02% spen

Voltage Output

Zero

500μV/℃

Span

±0.0050% reading/C

Current Output(w.r.t.Voltage Output)

Zero

±0.0025% span/C

Span

±0.0025% resding/℃

Common-ModeVoltage,Input toOutput

± 1500V peak mx

Differentinl Ioput Protection

220V rms continuous

VoltageOutputProtection

Continuous Short to Ground

Current Output Protection

Zeroand Span Adjustment Range3

130V rms continuous

± 5% spen

Input TransientProtection

Mcets1EEE-STD472(SWC)

Ioput Resistance

(SmallSigmal)

15MQ

(Large Sigmal, VN&gt;4V)

82k0

OutputRipple

Input Bius Curent

3nA

10m V rms @ 10% spen max

OutputNoise

75μVrmsat100kHz

Power Supplies

±15V Input Supplies Range

(Rated Operation)

±(11.5V to 16.5V)

Supply Rejection

±0.01% span/V

Supply Current

±16mA

±19mA

+24VLoop Supply Range

+13.5Vto+30V

Supply Rejection

0.0002% span/V

Environmental

Size

Supply Range

27mA (at + FS)

3.150"× 0.775" × 3.395"

TemperatureRange,Rated Performance

-25°℃to+85°℃

Storage Temperarure Range

-55°℃to+85°℃

Relntive Humidity Conforms toMIL Spec202

0to95%@60℃

noncondensing

RFISusceptibility

±0.5% spen error,

5W@400MHz@3ft.

## NOTES

Accucypecincudesteciedffcofrepbility，ystreindlineriyDos pot include sensor or sigmal ource error.

Fora0-20mAmange,typicalminimum outputcurent iz10μA.

Cusomcalibrationmaybeccomplishedwithcustomrangingcard，AC1310.

outputidorcrreoutpuldof400oridesied15Vll hisreqid *Specifications sme a3B45.

Specifications subject to change writbout notice.

## ORDERINGINFORMATION

## Input Range

|  | Model Number |
| - | - |
| Frequency Input |  |
| Externally Programmable |  |
| (MinSpan:25Hz,MaxSpan:1100Hz) | 3B45-00 |
| 0-25Hz | 3B45-01 |
| 0-300Hz | 3B45-02 |
| Frequency Input |  |
| Externally Programmable |  |
| (MinSpan:520Hz,MaxSpan:25kHz) | 3B46-00 |
| 0-1.5kHz | 3B46-01 |
| 0-3kHz | 3B46-02 |
| 0-25kHz | 3B46-03 |

## ZEROSUPPRESSIONFREQUENCY

The zero suppression frequency, Fz, can be set for any value up to 80%of the desired input span through the use of R2. Zero suppression is limited by temperature drift. Values larger than 80%of the input span will have a larger amount of temperature drift. The value for R2 is determined from the following relations:

3B45

3B46

<!-- formula-not-decoded -->

## HYSTERESIS SELECTION

A standard3B45or3B46is shippedwithzerohysteresis since a jumper is installed on the range carrier pins.If the jumper is removed, there will be nominally ±4V (± 20%) of hysteresis. If less hysteresis is desired, it can be accomplished with the following equation:

3B45

3B46

<!-- formula-not-decoded -->

where VH is the desired hysteresis.VH can be set for any value between 0 and 4V with a± 20% tolerance.

## THRESHOLDSELECTION

The threshoid is determined by user wiring on the input screw terminais.If the input signal is a zero crossing voltage input, the LO input screw terminai must be tied to the --EXC screw terminal to implementa OV threshoid(seeFigure terminal (as in Figure 2.1.13.3b), the threshold is 1.6V which is usefui for TTL level inputs. For open collector outputs, an internal puli-up resistor is provided at the+EXC screw terminal. The puil-up resistor, and 1.6V threshold are used with switch closure inputs (Figure 2.1.13.3c).

<!-- image -->

c.1.6VThresholdwith

a.Zero Crossing b.1.6V Threshold

Threshold Contact Excitation

Figure 2.1.13.3 Threshold Selection

## RESPONSE TIME

Response time is a function of the frequency range. The table below indicates the time required to reach 90%of the output ranges of the 3B45 and 3B46.Other ranges will have response times in between these extremes.

| Model | Range | Response Time |
| - | - | - |
| 3B45 | 0-25Hz | 1.6sec |
| 3B45 | 0-1.1kHz | 0.6sec |
| 3B46 | 0-520Hz | 0.07sec |
| 3B46 | 0-25kHz | 0.03sec |

## LIMITS

The ranging card can be used to create a wide range of special transfer functions, but there are practical limits to be observed. The 3B46 can accept ranges between 25kHz and 50kHz with a gradual decrease in·linearity. A 0 to 30kHz range has 0.02% nonlinearity, 040kHz has 0.12% nonlinearity and a 0-50kHz range has 0.5% nonlinearity. The 3B45 and 3B46 offer input o dn u ndo m p Ao i dn u value. However, the user may want to externally attenuate large signals toreducethenoise levelbelowthe available hysteresis. The range of the module's output adjustment is at least ±0.5V at the module output and can, therefore, correct any error of less than 0.5V/Gain. If possible, the resistors should be 1% tolerance 10ppm.See Appendix A for a detailed discussion of limits, error contributions, and temperature effects of the ranging card.

## 2.1.14MODEL 3B47

## FEATURES

Accepts J, K, T, E,R, S or B Thermocouple Inputs Reliable Transformer Isolation Provides Linearized 0-1oV Output

±1500V CMV

160dBCMR

Internal Cold JunctionCompensation MeetsIEEE-STD-472:TransientProtection(SWC) OpenThermocoupleDetection

## FUNCTIONALDESCRIPTION

The 3B47 accepts its signal from type J, K,T,E,R,S,and B thermocouples and provides a 0 to + 1oV output..The input signal is internallylinearized toprovide anoutput which is linear with temperature.Figure 2.1.14.1 shows a functional diagram for the model 3B47. Input protection of up to 220V is provided for the input circuitry.Cold Junction Compensation with an initial accuracy of±0.5°C is performed ineach unit with the external sensor provided on all channels of the3BSeries backplane.The signal is amplified and filtered togivethehighlevelvoltageoutput.Chopperbasedamplification is used to assure low drift andexcellent long term stability.Transformer coupling is used to achieve stable galvanic isolation between input and output. The voltage output canbe adjusted over a±5% span range forzero and span with the frontpanel accessible potentiometers.

## DOWNSCALEOPENINPUTDETECTION

The 3B47provides upscale open thermocouple detection when used under normal operation.Downscale open thermocouple detection canbeprovidedby installing a220MQ resistor across screw terminals 2 and 4. This resistor could be 0.25W carbon comp and need not be a tight tolerance (± 20%).The addition of this resistor reverses the input bias currentwhichprovides downscale openinputdetection.

## FINECALIBRATION

The3B47isfactory calibratedfor aspecifiedrangetoprovide zero and span accuracy of ±0.1% of span.Cold junction sensors,withaninitialaccuracyof ±0.5°C,areprovided oneachbackplanechannel.Ifgreateraccuracyisdesired, the modules should be calibrated in the actual backplane channelthattheywillbeinstalledin.Useraccessiblezero andspantrimpotentiometersprovidinga±5%adjustment range permit precise field calibration of the voltage output. The following nonrecursive adjustment procedure is recommended:

- 1.Make connections as shown in Figure 2.1.14.1.Use a precision millivolt source.
- 2.Measure the ambient temperature of the screw terminal blockanddeterminethemillivoltoutputformillivolt/ temperature tables.This value will be inverted and added tothemillivoltspanofthethermocouplebeingsimulated.
- 3.Determine thezeroandfullscalepointsforthemeasurement rangefrom standard millivolt/temperature tables,and add to the number determined in step 2.
- 4.ApplyViN for the minimum input signal(determined in step 3), adjust Vz for Vour = 0V ± 10mV.
- 5.Apply VIn for the maximum input signal (determined in step 3),adjust Vs for VouT = + 10V ± 10mV.
5. Apply VIn for the maximum input signal (determined in step 3), adjust Vs for Vour = + 10V ± 10mV.

Example: Type J 0-500°℃

Zero andfull scale values:

0mVto+27.388mV

Outputat ambient temperature:1

1.277mV (invert sign)

Correctedzero andspanvalues:

-1.277mVt0+26.111mV

Figure2.1.14.13B47FunctionalBlockDiagram

<!-- image -->

The3B47 may alsobe calibrated using an ice bath setup.

## OPTIONALZEROSUPPRESSION/ CUSTOMCALIBRATION

The 3B47-CUSTOMis recommended for the user needing a 3B47with special ranging. This is a factory configured unit inwhich the factory will installthe resistors needed for zero, span, and cold junction compensation as well as the fifteen separate components needed forlinearization.(Consult the factory for details.)

## OPTIONALCURRENTOUTPUT

A currentoutputcanbeprovidedfor the3B47byinstalling a3B19or3B39in an adjacentchannel and installingajumper onthebackplanethatconnectsthe3B47outputtotheCurrent Output Module's (either 3B19 or 3B39) input. If utilizing this feature with the 3B19 Non-Isolated Current Output· Module,the3B47willhavea current output capability comparable to that of the 3B37 Thermocouple Module.If, on the other hand,the 3B39Isolated Current Output Module is used,theuser wouldbeprovidedwithtwolevelsof±1500 CMVisolation:anisolatedcurrentoutputfromanisolated input module.

If the Optional Current Output feature is desired, it is implementedbyusingwirewrapsor jumperson the appropriate pins of thejumperpostslocated nearthevoltageI/Oconnectors. Figure 2.1.14.2 defines the channel pairs that can have this feature.

Figure2.1.14.2Adjacent ChannelsThat CanBeConnected

<!-- image -->

## SPECIFICATIONS

(typical @ + 25°℃ and ± 15V, + 24V dc power)

| Model | 3B47 | (J,K,T,E,R,S or B) and Range | (J,K,T,E,R,S or B) and Range | (J,K,T,E,R,S or B) and Range | (J,K,T,E,R,S or B) and Range |
| - | - | - | - | - | - |
| Inputs | Thermocouple Types J, K, T,E, R, S, B 0to+10V@5mA |  | TC |  |  |
| Outputs | See ordering information | Accuracy' | Type | No. | Accuracy |
| Stability vs.Ambient Temperature |  |  | J | 01 | 0.76℃ |
| Voltage Output Zero |  |  |  |  |  |
|  | ±0.02°C℃ |  |  |  |  |
| Span | ± 0.0025% reading/°C |  | J | 02 | 0.4℃ |
| CommonModeVoltage,InputtoOutput | ±1500V pk max |  | J |  |  |
| CommonModeRejection@50Hzor60Hz 1kSource Unbalance | 160dB |  |  | 03 | 0.36°℃ |
| NormalModeRejection@50Hzor60Hz | 60dB |  | K |  |  |
|  |  |  |  | 0 | 1.0℃ |
| Differential InputProtection | 220V rms, cont. Continuous Short to Ground |  |  |  |  |
| VoltageOutputProtection | ± 5% of span |  | K | 05 | 0.38℃ |
| Zero andSpanAdjustment Range | 0.2sec |  | T | 06 |  |
| Response Time to 90% Span Input Transient Protection | MeetsIEEE-STD472(SWC) |  |  |  | 1.1°℃ |
| Input Resistance | 15MΩ |  |  | 07 |  |
| Input Bias Current | 15nA 0.2μV rms at 10Hz bandwidth |  | T |  | 0.3°℃ |
| Input Noise | Upscale |  | E | 08 | 1.5℃ |
| Open Input Response | 10sec |  |  |  |  |
| OpenInputDetectionTime |  |  | R |  |  |
| Output Noise | 100μV rms in100kHz bandwidth 3Hz(--3dB) |  |  | 09 | 1.6℃ |
| Bandwidth Cold Junction Compensation | ±0.5°℃ |  | S |  | 1.5°℃ |
| Initial Accuracy3 | ±0.5℃ |  |  | 10 |  |
| vsTemperature(+5Cto+45°C) Power Supplies ± 15V Input Supplies Range |  |  |  |  |  |
|  |  |  | B | 11 | 3.3℃ |
| (Rated Operation) | ±(11.5V to 16.5V) ± 0.01% span/V |  |  |  |  |
| Supply Rejection |  |  |  |  |  |
| Supply Current | +16mA,- 14mA |  |  |  |  |
| Size | 3.150"×0.775"×3.395" |  |  |  |  |
| Environmental |  |  |  |  |  |
| TemperatureRange,RatedPerformance Storage Temperature Range | -25°℃to+85℃ -55°℃t0+85°℃ |  |  |  |  |
|  | ± 0.5% span error, 5w @ |  |  |  |  |
| RelativeHumidityConformstoMILSpec202 |  |  |  |  |  |
| RFI Susceptibility |  |  |  |  |  |
|  | 400MHz@3ft. |  |  |  |  |
|  | 0 to 95% @60°C noncondensing |  |  |  |  |

## NOTES

2A widerange of zero suppression and customcalibrationmaybeaccomplished withacustom rangingcard,AC1310.

400MHz@3ft.

Accuracyspecincludes thecombinedeffectsofrepeatability,hysteresis and linearity.Does notincludesensororsignalsourceerror.

3When used withCJCsensor provided on3BSeries backplanes.

Specifications subject tochange without notice.

Compensationerrorcontributed byambient temperarure changes.

## ORDERINGINFORMATION

EXAMPLE

MODEL3B47-J-01

Select Thermocouple Type

(J,K,T,E,R,S or B) and Range

## 2.2 OUTPUTMODULES

## FEATURES

High Level Voltage input (0-10V,±10V)

ProcessCurrentOutput(4-20mA/0-20mA)

High Accuracy: ± 0.1%

ReliableTransformer Isolation

±1500V CMV

90dB CMR

Meets IEEE-STD.472: Transient Protection (SWC)

OutputProtection:130Vor220VrmsContinuous

ReliablePinandSocketConnections

Low Cost per Channel

## APPLICATIONS

Process Control,FactoryAutomation,EnergyManagement, DataAcquisition,and Control Systems.

## OUTPUTMODULE

## General Description

Each output module accepts a high level analog signal from the Voltage I/O Connector and provides a current output on the output screw terminals. The output modules can be powered from an external + 24V with a load of up to 850Q. If desired, + 15V can be used to power the output modules with a smaller load (up to 40oQ).Each output module featureshigh accuracy of ± 0.1%. If isolation is required, the 3B39 provides ± 1500V peak of common mode voltage isolation protection.

The transfer function provided by each output module is:

Input:0 to+10Vor±10V

Output:4to20mA/0-20mA

Figure 2.2.1 shows a functional diagram for the model 3B39 isolated voltage to current converter. Each unit is plugged into a 3B Series backplane, which provides the power for each module. The input signal drives a voltage to current converter through the isolation barrier. Transformer coupling is used to achieve stable galvanic isolation. The current output can be adjusted over a ± 5% span range for zero and span with front panel accessible potentiometers. Output protection ofupto220V(130Vforthe3B19)isprovidedforthecurrent outputs.

Model 3B39 has been specifically designed for high accuracy applications in process control and monitoring systems to offer complete galvanic isolation and protection against damage from transients and fault voltage in transmitting information between subsystems or separated system elements. It provides total ground isolation and transient protection when interfacing D/A converters to standard 4-20mA current loops. This requirement is common in microcomputer-based control systems.

Figure 2.2.1 Model 3B39 Isolated Voltage to Current Converter Functional Block Diagram

<!-- image -->

Each output module has two user programmable jumper options. One option allows the user to program the current output to be proportional to either a 0 to + 10V span input or a - 10V to + 10V input.

The second option allows the user to set the current output to 4-20mA or 0-20mA. All output modules areshippedfrom thefactoryso thatthecurrent outputisproportionaltotheOto +10V input and all current outputs are 4-20mA.

## FINECALIBRATION

The 3B19and 3B39 are factory calibrated to±0.1%of span for a 0 to+10Vinput.If field calibration is required, the following nonrecursive procedure is recommended:

- 1.Connect the 3B39(3B19)as indicated in Figure 2.2.1 with R. = 250Ω.
- 2.Apply V1n = 0V and adjust Iz so that Io = 4mA ±0.016mA or the voltage measured across RL = 1V ±4mV.
- 3.Apply V1n = + 10V and adjust Is so that Io = 20mA ±0.016mA or the voltage measured across R, = 5V ±4mV.

e i    )

## GENERAL OUTPUT MODULESPECIFICATIONS

(typical @+ 25°℃ and ±15V,+24V dc power)

Model

3B39, Isolated

3B19, Nonisolated

Inputs

0 to+10V,±10V

Outputs

4-20mA or0-20mA

@R, = 0to 850Ω

Accuracy

+ 0.1% span

★

Nonlinearity

±0.01%

★

Stability vs. Ambient Temperature

Zero

±0.0025% span/C

Span

±0.002% reading/C

CommonModeVoltage,Output to

Input and Power Supply

±1500V pk max

N/A

CommonMode Rejection

90dB

N/A

NormalModeOutputProtection

220V rms,Continuous

130V rms,Continuous

Zero and Span Adjustment Range

± 5%of span

★

OutputTransientProtection

Meets IEEE-STD 472(SWC)

N/A

Input Resistance

10kΩ

★

Power Supply2

±15Vdc,+24Vdc ★

Maximum Input Voltage Without Damage ± 20V

★

Size

3.150"×0.775"×3.395"

★

Environmental

Temperature Range, Rated Performance - 25°Cto + 85°℃

★

Storage TemperatureRange

- 55℃to +85℃

:Relative Humidity Conforms to

MIL Spec 202

0 to 95% @:60°℃, noncondensing

RFI Susceptibility

± 0.5% span error,

5W@400MHz@3ft.

'Accuracy spec includes combined effecrs of repeatability,hysteresis and linearity.

## NOTES

2 + 24V dcsupply is only needed for driving loads ofup to850Ω.

+ 15V dc can be used for driving a 400smaximum load.

*Specifications same as 3B39.

Specifications subject to change without notice.

<!-- image -->

BottomViewof Connectors

Figure 2.2.2 Output Module Connectors

<!-- image -->

Figure 2.2.3.Output Module Dimensions Dimensions shown in inches and (mm).

## 2.3 BACKPLANEFUNCTIONALDESCRIPTION

The3BSeries Signal ConditioningSubsystem consists of a family of backplanes,input modules, output modules and power supplies. The three backplane models, 3B01, 3B02 and 3B03 are designed for 16, 8 and 4 channels, respectively, to offer users the flexibility to match the size of a system to specific applications. The sixteen channel backplane can be mounted in a 19"x 5.25" panel space. Several mounting options are offered, including rack, surface, and NEMA enclosure mounting.

The 3B01 backplane can accommodate up to 16 signal conditioning modules. Modules can be mixed and matched in the backplane to provide the desired number of channels for a specific function.Each channelhas four screw terminals forinput connections.These connections satisfy all transducer inputs and provide transducer excitation when necessary. A cold junction sensor is supplied on eachchannel to accommodate thermocouplemodules.Each channel has two screw terminalsfor the output connectionsfor the 4-20mA output.Two26-pin system connectors provide high level voltage I/O for all channels.

The 3B Series Subsystem offers high densitypackaging to conserve mounting space and can be easily tailored tofittheuser'sneeds.All modules feature a universalpin out which assures interchangeability. The plug-in design allows easy reconfiguration.

<!-- image -->

3B028-ChannelBackplane

3B034-ChannelBackplane

Figure2.3.1BackplaneOutlineDimensions Dimensionsshownininchesand(mm).

## BACKPLANESPECIFICATIONS

| Model | 3B01 | 3B02 | 3B03 |
| - | - | - | - |
| Channels | 16 | 8 | 4 |
| Power Supply Options' |  |  |  |
| External Power | ±15V |  |  |
| Requirements | +24V |  |  |
| AC Power Supply2 | 100,115,220, 240Vac |  |  |
| DC Power Supply3 | +24V | ★ |  |
| Cold Junction Sensor PowerIndicator | ProvidedoneachChannel LEDsindicate ±15V and + 24V power applied | ★ |  |
| Physical Size(with modules) Fuse | 17.400"×5.200"×4.373" 220VFuseat500mA (5mm × 20mm) | 11.000"×5.200"×4.373"7.800"×5.200"×4.373" ★ |  |

## NOTES

2ACPowerSuppliesincludeAC1300andAC130l.Eachisofferedinonedomesticandthreeforeignversions.

ActualPowerSupplyrequirementsareafunctionof thequantityand typesofmoduleused(seeTable l)

Refer toPowerSupplySpecifications.

*Specifications same as 3B01.

'AC1302is anoptionaldcPowerSupply

Specificationssubject tochange without notice.

Power Connector

DC Power

。

LOOPV+

2

3

4

5

。

。

。

LOOPCOM

NC

+15V

±15VCOM

6

。

-15V

TOPVIEW

MATING CONNECTOR: AMP P/N 202237-1 (6 PCS) .AMP P/N 207377-1 (1 PC) OREQUIVALENT AC1352

<!-- image -->

MATING CONNECTOR: AMP P/N 499958-6 OREQUIVALENT AC1312

Figure2.3.2BackplanePinDesignations (3B01,3B02,3B03)

## 2.4 POWERSUPPLY

The 3BSeries Subsystem can operatefrom an ac power supply or dc/dc(+24Vinput)power supply mounted on the backplane or external ± 15V and + 24V supplies can be used. The of the modules that are actually used (see Table 2.4.1). The power supply outputs listed in the Specifications cover mostcases.Each power supply operates over a-25°C to+71°C temperature range.

If the user wishes to use a + 15V supply for current output, the + 15V can be strapped to the loop power on connector P3 (see Figure 4.3.1). With this arrangement, the load resistance on currentoutputsislimitedto40oΩmax.

If + 24V is supplied from an external source,a dc/dc converter(ADI modelAC1302) can be source which must be capable of handling the desired number of current loop outputs.

If both + 24V and ± 15V are supplied from an external source,the power supply requirements mustbesatisfiedfor thedesirednumberofmodules.

| Model | +15Vdc Current | -15Vdc Current | +24Vdc Current |
| - | - | - | - |
| 3B10 | 10mA | 10mA | 27mA |
| 3B11 | 10mA | 10mA | 27mA |
| 3B12 | 10mA | 10mA | 27mA |
| 3B13 | 12mA | 12mA | 27mA |
| 3B14 | 20mA | 20mA | 27mA |
|  | 20mA | 20mA | 27mA |
| 3B15 |  |  |  |
| 3B16 3B17 | 45mA 65mA* | 10mA 65mA* | 27mA 27mA |
| 3B18 | 50mA | 15mA | 27mA |
| 3B19 | 4mA | 4mA | 27mA |
| 3B30 | 10mA | 10mA | 27mA |
| 3B31 |  | 10mA | 27mA |
|  | 10mA 10mA | 10mA | 27mA |
| 3B32 3B34 | 10mA | 10mA | 27mA |
| 3B37 | 12mA | 12mA | 27mA |
| 3B39 | 5mA | 5mA | 35mA |
| 3B40 | 10mA | 10mA | 27mA |
| 3B41 | 10mA | 10mA | 27mA |
| 3B42 | 10mA | 10mA | 27mA |
| 3B43 | 10mA | 10mA | 27mA |
| 3B44 | 10mA | 10mA | 27mA |
| 3B45 | 16mA | 16mA | 27mA |
| 3B46 | 19mA | 19mA | 27mA |
| 3B47 | 16mA | 14mA | N/A |

Table2.4.1ModulePowerRequirements

Figure2.4.1PowerSupplyConnections

<!-- image -->

## POWER SUPPLY SPECIFICATIONS

Model

AC1300

## AC1301

AC1302

AC1307

Input Voltage

105-125V ac,50Hzto400Hz

105-125V ac,50Hzto 400Hz

22.3V-26.4V

105-125Vac,50Hzto400Hz

205-240V ac,50Hzto400Hz(AC1300E)

205-240V ac,50Hzto 400Hz(AC1301E)

205-240V ac,50Hzto400Hz(AC1307E)

90-110V ac,50Hzto400Hz(AC1300F)

90-110Vac,50Hzto400Hz(AC1301F)

220-260V ac,50Hzto400Hz(AC1300H)

220-260Vac,50Hzto400Hz(AC1301H)

Output Voltage

± 15V

±15V

±15V

+15V,-15V,+24V*

OutputCurrent

±200mA

±350mA

±190mA

+800mA,-225mA,+350mA

OperatingTemperature

-25°℃to+71℃

-25°℃to+71℃

-25°℃to+71°℃

-25°℃to+71°℃

StorageTemperature

-25°℃to+85℃

-25°℃to+85°℃

-40°Cto+100°℃

-25°℃to+85°℃

Dimensions (inches)

3.5 × 2.5 × 1.25

3.5 × 2.5 × 1.62

2.0 × 2.0 × 0.38

4.0 × 2.8 × 3.4

NOTE

*The + 24V output is unregulated.

## CHAPTER 3

## INSTALLATION

The3BSeriesSignal ConditioningI/OSubsystem is designed tobeinstalledin any convenient location --25°C to+85°C(-13°F to+185°F)for satisfactory performance of the complete system.If the equipment is going to be used in a harsh or unfavorable environment, it may be necessary to install it inside a protective enclosure.It is recommended that the backplane be mounted and wired before the modules are installed.

If a plug-in module requires calibration, refer to the calibration instructions for the particular module. (PLEASE NOTE: The 3B Series is approved by Factory Mutual for use in Class I, Division 2, Groups

A,B, C, and D locations when meeting the installment requirements shown in the drawing in Appendix C.)

## 3.0 BACKPLANEMOUNTING

Four 6-32 × 1" screws and through standoffs at the four corners of each backplane are provided for mounting purposes. Figure 3.0.1 shows the location of the mounting standoffs.

Securingthe'backplanewiththefour corner screws shouldbe sufficientfor most applications. If additional rigidity isrequiredon the3B01 and3B02,they can alsobe securedwith the through standoffs found on the center of each backplane (see Figure 3.0.1). The additional 6-32 x 1" screwsareprovidedwiththe3B01and3B02.

Figure3.0.1BackplaneMountingDimensions

<!-- image -->

## 3.1 19' RACK M0UNT KIT (AC1330)

The AC1330 includes a two piece metal device that is designed for mounting the 3B Series Subsystem in a 19"rack.The bottom plate hasthreaded inserts for mounting each of the three backplanesusing thefour screws(6-32×1"long) that are shipped with eachbackplane.The top piece provides a rigid module holddown and is secured to the bottom piece with two quarterturn fasteners. Figure 3.1.1 provides the location of the mounting holes on the bottom plate. Figure 3.1.2 is an assembly drawing for the AC1330 option. The backplane is readily fitted to the base plate by sliding it in from the side under the protruding metal used for stiffening. If a power supply is to be secured from the back of the backplane, it should be secured to the backplane before the backplane is mounted to the AC1330.If an interface board (i.e.AC1320) is to be mounted on the AC1330,it should be connected before the AC1330 is placed in a rack.

TYP,4CORNERS

Figure3.1.1RackMountOptions

<!-- image -->

Figure3.1.2RackMountAssembly

<!-- image -->

## 3.2 3BSERIESSURFACEMOUNTKITS(AC1331,AC1332,AC1333)

The AC1331,AC1332, and AC1333 are surface mount kits that are designed for the sixteen (3B01), eight (3B02), and four (3B03) channel backplanes respectively. These accessories allow for easy panel and NEMA enclosure mounting. The AC1331 will mount the 3B01 in an 18.824" × 5.375" area.The AC1332 will mount the 3B02 in a 12.42"× 5.375" area,and the AC1333 will mount the 3B03 in a 9.22" × 5.375" area. A backplane and appropriate accessory are mounted to any surface by drilling and tapping the appropriate eight holes (four 6-32 and four 10-24). If additional rigidity is required on the 3B01 or 3B02, they can also be secured by drilling and tapping additional holes for 6-32 screws to pick up the through standoffs on the center of each backplane.

Figure 3.2.2 shows the mounting location for each of the three accessories, and Figure 3.2.3 shows an assemblydrawingfortheACl331surfacemountoption.

Mount the backplane first using four 6-32 × 1" screws provided.(On 3B01 and 3B02, additional screwsmaybeinsertedforadditionalrigidity.)Insertamoduleintheleft-mostpositionandthe right-most position.Attach the module retaining bar to the two end brackets with the quarter turn fasteners as shown in Figure 3.2.3.Place the holddown assembly over the backplane so that the two modules fit up inside of the module retaining bar. Attach the end brackets to the mounting surfaceusing thefour 10-24screwsprovided andflatwashers.Remove themodule retainingbar and install modules as desired.

<!-- image -->

- 1.Holes Marked"AAre to Secure End Brackets.Drill and Tap for 10-24 Screw.Use Flat Washers Under the Screw Heads#25Dril(0.1495Inches)isRecommendedfor10-24Tap.

ProvidedDrill andTap for6-32Screw.#36Drill(0.1065Inches)isRecommended for6-32Tap.

2.HolesMarked"B'AreforSecuring Corner Standoffsof3BSeriesBackplaneswith6-32x1"Screws

- 3.Holes MarkedC"AreOptional Mounting for AC1331 and AC1332.Use 6-32x1°Screws Provided.DrillandTap for632Screw.#36Drill(0.1065Inches)isRecommendedlor 6.32Tap.

Figure3.2.2SurfaceMountDimensions

<!-- image -->

Figure3.2.3Surface Mount Assembly

## 3.3 POWERSUPPLY INSTALLATION

Each power supply comes with a retainer clip and required hardware that can be used to secure the power supply to any backplane. This feature allows each power supply to be removed from the backplane without disturbing the mounted backplane. If desired, the ac power supplies can be secured to the backplane from the back with #4 screws and a large diameter washer. The clip mounting is diagrammed in Figure 3.3.1.

Figure3.3.1Power Supply Installation

<!-- image -->

## 3.4 ELECTRICALCONNECTIONS

The wiring discussion is divided into three areas: power connections, field terminations, and user equipment termination.

.Power Connections: The 3B Series Subsystem can operate from an ac power supply, a dc/dc power supply or an externally provided ± 15V and + 24V supply. If an ac power (i.e. AC1300, AC1301)is used,it should be secured to the backplanewith the retainer clip or holddown screws as discussed in Section 3.3. The input wiring is connected to TB33 as indicated in Figure 3.4.1. screws that secure the yellow safety cover to the connector. This enables the cover to be easily removed sothattheacterminals are accessible.

Figure3.4.1ACPowerConnections

<!-- image -->

The AC1340-D power cord can be used with the ac connector and plugged into a standard wall outlet (the AC1340-C version is available for the European continental plug). If a different cable is used, proper wiring practice should be used so that no wiring is exposed.

It is recommended that the yellow safety cover be reinstalled after the ac power connector is wired so that no ac wiring is exposed.

If a dc/dc converter (AC1302) or external power is used, the wiring is brought to connector P3. This connector is compatible with an AMP mating connector or equivalent (see Figure 3.4.2). The AC1341 dc power cord can be used to interface the 3B Series to any external dc power source. If a user supplied cable is used, proper wiring practice should be employed to ensure that no wiring is exposed.

Note that if + 15V is to be used to supply loop power, a jumper should be installed between pins 1 and 4 on the dc power connector (see Figure 4.3.1).

<!-- image -->

Figure3.4.2DCPowerConnector

<!-- image -->

INPUTCONNECTIONS:

ALLINPUTCONNECTIONSUSE#6-32SCREWTERMINALS, COMPATIBLEWITH14AWGWIRE.

Figure3.4.3ScrewTerminalConnections

<!-- image -->

Field Terminations:All screw terminal connections are indicated in Figure 3.4.3. Input terminals numbered 1, 2,3, and 4 correspond to the markings on each backplane. The output connectors each are marked 1 and 2 where 1 represents the current loop out and 2 represents the return. Calibration information may be found by referring to the instructions for the appropriate module. Allinputandoutputconnectionscan accommodate14-20gaugewire.

ground return for the input connections to return the bias current to ground. The remaining

User Equipment Terminations:All channels are single ended and share a common reference to all other channels and to the power supply common.The pinout of the system connector is by means ofvarious interconnection boards.Four interface boards are available that interface directly with Analog Devices'Real Time Interface (RTI)Boards while there are two universal boards that are designed to satisfy most user interface needs.Five of these interface boards have identical mechanical dimension (5"× 4.5"with 3"× 3" mounting holes see Figure 3.4.5) while the AC1324 has smaller dimensions. (See Figure 4.2.2.1). There is also a selection of 3B to RTI CableAssemblies(a cable assemblybeing defined as a cable with two connectors) that allow directinterfacewithmanyAnalogDevices'RTIBoards.

Figure3.4.4VoltageI1OConnector

<!-- image -->

Figure 3.4.6 is a drill template that can be removed from the User's Manual and used for mounting any 5" × 4.5" interface board (see page following 3-7). Each board can be mounted on the back of the AC1330 Rack MountKit,the side of a cabinet,NEMA box,orany other convenient surface. The AC1315, a 2 foot, 26-pin cable that plugs into one of the system connectors and plugs into a 26-pin connector on the interface board, can be used with any interface board. The cable(s)from the interface board to the user equipment are also available as separate accessories.

Figure3.4.5InterfaceBoardsSurfaceMountDimensions

<!-- image -->

## 3.5 MODULEINSTALLATION

Before modules are installed, the proper jumper configuration must be chosen and the ranging card,AC1310, must be installed if used. Alignment marks are provided on the inside of the case skirt to aid the installation of the AC1310. When ready, the modules are plugged into the appropriate slot on the backplane. Each module and backplane is keyed to assure each module is plugged in properly. Each backplane location has two plastic clips that help align and retain the modules when they are plugged in. If a more rigid holddown is desired, a rack mount (AC1330) or surface mount (AC1331,AC1332,AC1333) option may be used.

Figure 3.4.6 Interface Boards Surface Mount Drill Template

<!-- image -->

## CHAPTER4

## OPERATION

This section discusses the various options available to the user with the 3B Series Subsystem. These features must be understood to assure that each system is properly configured.

## 4.1 BACKPLANEJUMPEROPTIONS

Each backplane has a power supply jumper option that must be addressed. This jumper, marked W4,provides the capability of tying the±15Vpower supply commonto the+24Vpower supply common. If the + 24V power supply is used, its common must be tied to the ± 15V externally,W4 should be disconnected on the backplane to help prevent ground loops.

Each backplane is configured withW2installed for external voltage sensing(See Figure 5.1). This allows the 3B Series Subsystem tobe used with Analog Devices'RTI boards measuring in a pseudo-differential mode to provide higher noise rejection.In this mode, pin 25 of connectors Pl and P2 is used as a common point for all voltage outputs. The common pins on Pl and P2 (See Figure 2.3.2) are connected to the ± 15V power supply common on the 3B Series backplane and may be used as signal common in a single ended measurement system. Optionally, Wl and W3 canbe installed andW2 removed to force pin 25 to power supply common.

A third option available to the user provides the capability of directing the voltage output of any input module to an adjacent output module. This feature could be used to provide an isolated current output from an isolated input module,whichgives twolevels of±15ooV CMV isolation. If this feature is desired,it is implemented by using wire wraps or jumpers on the appropriate pins of the jumper posts located near the voltage I/O connectors.Figure 4.1.1 defines the channel pairs that can have this feature.

Each backplane has been keyed to prevent modules from being improperly plugged in. The keys and plastic module retainer clips assure that all modules will be properly plugged in. EachbackplanecontainstwovoltageI/Oconnectorsthat areidentical electrically.Both connectors maybe useful whenusinga3BSeriesbackplaneforboth analoginput and analog output when the data acquisition system has separate input and output connectors.

Figure4.1.1AdjacentChannelsThatCanBeConnected

<!-- image -->

## 4.1.1 SURGEWITHSTANDCAPABILITY

The 3B Series isolated modules have been designed to meet the IEEE Standard for transient voltage protection (IEEE-STD 472). The Surge Withstand Capability can be tested with not less than 50 2.5KV bursts per second. A test duration of 2 seconds is widely accepted. A rise time of 20KV/μs is specified. Since I = C dv/dt and a typical module capacitance to ground is 10pF, each module could see 200mA of surge current.The 3B Series backplanes,which havebeen designed to accommodate up to 16 channels of this surge current, have a large ground plane and two large ground lugs that should be used with heavy cabling to return the surge current to earth ground in systems requiring surge withstand capability. /

## 4.1.2 ±15V AND+24VLO0P POWER COMMONS

with jumper W4.If the commons of the two supplies are tied externally, this connection W4 should be disconnected to avoid ground loops withia the subsystem. If it is desired that the commons of the ± 15V and + 24V loop supply be ciiferent, because of the existing hardware, the commons can vary by several volts and still operate.The precise relationship is defined in Figure 4.1.2.1where the area between the limits defines the allowed differences between the power commons. The + 15V supply can be used to power the current outputs if desired. The only limitation when using the+ 15V to power a current loop is that the output load must be 400Ω or less.

Figure 4.1.2.1RelationshipBetween±15VandLoopPowerSupplyCommons

<!-- image -->

## 4.2 INTERFACE BOARDS

There arefour adapterboards availabletointerfacetospecificAnalogDevices'families ofReal Time Interface (RTl) boards.These accessories provide a direct signal path to the appropriate RTI board.There are also two Universal Interface Boards that can be used for any interconnection needs.Each of these accessories can be mounted on the backof theAC1330RackMount or on anyflatsurface.SeeSection3.4formountingdetails.

## 4.2.1 RTIINTERFACEBOARDS

AC1320-AC1323provideadirectsignalconnectionfromthe3BSeriestothe analoginputs and/or outputs of Analog Devices' RTI boards. Refer to Table 4.2.1.1 to determine the correct accessory for the appropriateboard.The3BSeries26pinconnector(s)interfaces directlywith theappropriate connector for each RTI board.All that is required.to install the system is flat ribbon cables from the 3B Series backplane to the 26 pin connector on the board and a ribbon cable from the RTI connector to the RTI board. Each interface board is configured for all analog inputs and outputs to the appropriateRTI family.

Analog Devices'RTI products have a hardware settling time of at most 15μs which delays the start of anA/D conversion until the input amplifier has had time to settle after a MUX change. When 3B modules are selected from theseRTI boards,the modules take approximately50μs to settle to within ± 1LSB (±0.02% FSR).The A/D conversion delay should be lengthened by increasing the hardware delay or by software changes to assure that accurate data is obtained.

## ADIP/N Description

## Used With

Table4.2.1.1AdapterBoardsforAnalogDevicesRTIProductsBoardwithCables

| AC1320 AC1321 | RTI-1225/26/60/62 Family Adapter Board RT1-1230/31/32 Family Adapter Board AlsoSupports Analog Inputs for RT1-1200,RT11250, RT1-1260,AIM03 andAIM100 | RTI-1225,RTI-1226,RTI-1260,RTI-1262 RTI-1230,RTI-1231,RTI-1232 RTI-1200,RTI-1250, RTI-1260,AIM03,AIM100 |
| - | - | - |
|  |  | RTI-1240,RTI-1241,RTI-1242,RTI-1243 RTI-711,RTI-724,RTI-732 |
| AC1322 | RTI-1240/41/42/43FamilyAdapterBoard AC1323RT1-711/24/32FamilyAdapterBoard IOB120-01 RT1-800/815 Family Adapter Board | RTI-800,RTI-815 |
|  | withCables |  |

TheACl320interfacesthe3BSeriestoAnalogDevices'analogI/Oboards thatare compatible with the STD Bus (see Figure 4.2.1.1). Connector J1 is used to interface one 3B Series backplane while connector J2 is available to interface a second 3B Series backplane (up to 32 analog inputs) to the RT1-1260 (connector J3 interfaces to the RTI-1260). Connector J4 provides a direct analog input for the RT1-1225.If the two analog outputs of the RTI-1225 are to be used, they are interfaced by installing two jumpers (W1 and W2) on the AC1320. This process connects the outputs to 3B channels 0 and 1. Connectors J5 and J6 provide direct analog output connections from 3B channels 0-3 and 4-7 respectively and can be used to interface to the RTI-1262. If more than eight analog outputs are required, up to two additional connectors can be installed in positions J7 and J8.

Figure4.2.1.1AC1320

<!-- image -->

Figure4.2.1.2AC1321

<!-- image -->

TheAC1321 interfaces the3BSeries toAnalogDevices'MotorolaBusAnalogI/OBoards(see Figure 4.2.1.2).Connectors J1 and J2 are used to interface up to two 3B Series backplanes (32 analog inputs)totheRTI-1230 and RTI-1231 with connectorJ3.If the twoanalog outputs of the RT1-1232 are to be used,they are interfaced with connector J4.Connectors J5 and J7 can be usedtointerface3Bchannels0-3and 4-7respectively touptotwoRTI-1262boards.If additional

Connector J3 can also be used to interface analog inputs only to Analog Devices' RTI-1200, RTI-1250,RTI-1260,AIM03 and AIM100 AnalogI/O products.Connectors J1 and J2 are used to interface from the 3B backplane(16 and 32 single ended inputs respectively)while connector J3 is used to interface toRTI or MACSYMproducts.

TheAC1322interfacesthe3BSeriestoAnalogDevices'analogI/Oboardsthat arecompatible with Texas Instruments TM990 Bus (see Figure 4.2.1.3).Connectors J1 and J2 are used to interface up to two 3B Series backplanes (32 analog inputs) to the RTI-1240 and RTI-1241 with connector J3.If the two analog outputs of the RTI-1241 are to be used, they are interfaced with connectorJ4.ConnectorJ5isused tointerface to theRT1-1242andRTI-1243analog output boards. If more than eight analog outputs are required, connector J6 can be used as the interface for an additional eight analog outputs.

TheAC1323interfacesthe3BSeriestoAnalogDevices'analogI/Oboardsthatarecompatible withIntel'sMULTIBUS(seeFigure 4.2.1.4).ConnectorJ1isused tointerfaceone3BSeries backplane(up to16 channels) to theRT1-711 and RTI-732with connector J2.Connectors J3-J6 areeach used to interface four analog output channels to theRTI-724and RTI-732.The AC1323 canbe usedto accommodate anymixof16inputs andoutputs.

TheIOB120-01interfaces the3BSeries toAnalogDevices'I/Oboards that arecompatiblewith the IBM-PCTM, IBM-XTTM and IBM-ATTM. J1 on the IOB120-01 provides direct 3B interface to the RT1-800,RTI-815,and MIO120-A via J1 andJ3.W1 and W2 can either be jumpered to channels14 and15of the3Bbackplanefor input or canbe configured toprovide analog output on channels 14 and15. Terminal Block 2(TB2)provides continuous analog output for theRT1-815 andMIO120-A only.TBlprovidesthe capabilityforexternal convert commands on allboards.

Cables and connectors are offered that interface with these accessories.These accessories are defined in Table 4.2.1.2.

## 4.2.2 3BTORTVMACSYMCABLEASSEMBLIES

In addition to the RTI Interface Boards,there are also several cable assemblies that provide direct connection tomany of the RTI Series products as well as MACSYMproducts.Acable assembly is defined as a cable with two connectors.

SeeTable4.2.1.2forpertinentpartnumbers and descriptions.

<!-- image -->

Figure 4.2.1.3 AC1322

<!-- image -->

Figure4.2.1.4AC1323

| ADIP/N | Description | Used With |
| - | - | - |
| AC1315 | 2' 26-Pin Cable Assembly* | 3B01-3B03,AC1320-AC1325 |
| AC1326 | 3BtoRTI-1225/1226CableAssembly | 3B01-3B03 |
| AC1327 | 3BtoRTI-711/732CableAssembly | 3B01-3B03 |
| AC1328 | 3B to RTI-724Cable Assembly | 3B01-3B03 |
| AC1329 | AC1323toRTI-711/732CableAssembly | AC1323 |
| AC1335 | 3B to MIO-120 Cable Assembly | 3B01-3B03 |
| AC1553 | 50-Pin CableConnector with 3' Cable | AC1321-AC1323,AC1325 |
| AC1554 | 26-PinCableConnectorwith3'Cable | 3B01-3B03,AC1320-AC1325 |
| AC1555 | 20-PinCableConnectorwith3'Cable | AC1321-AC1323,AC1325 |
| AC1562 | 34-PinCableConnectorwith3'Cable | AC1320,AC1325 |
| AC1585-6 | 3BtoRTI-1260 CableAssembly | 3B01-3B03 |
| AC1585-7 | 3B toRTI-1262CableAssembly | 3B01-3B03 |
| CCA11 | 3BtoMACSYM150CableAssembly | 3B01-3B03 |
| Connectors | Connectors |  |
| ADIP/N | Description | Used With |
| AC1311 | 20-Pin Female Mating Connector | AC1321-AC1323,AC1325 |
| AC1312 | 26-Pin Female Mating Connector | 3B01-3B03,AC1320-AC1325 |
| AC1313 | 34-PinFemale Mating Connector | AC1320,AC1325 |
| AC1314 | 50-Pin Female Mating Connector | AC1321-AC1323,AC1325 |
| AC1316 | 20-Pin Board Mounted Male Connector | AC1325 |
| AC1317 | 26-PinBoard Mounted Male Connector | AC1325 |
| AC1318 | 34-PinBoardMountedMaleConnector | AC1325 |
| AC1319 | 50-PinBoardMountedMaleConnector | AC1325 |
| AC1352 | 6-PindcPowerFemaleMatingConnector | 3B01-03 |

## Cables

*Acableassemblyisdefined asacablewithtwoconnectors.

Table4.2.1.23BSeriesCablesandConnectors

## 4.2.3 UNIVERSALINTERFACEBOARDS

Two universal interface boards are available to help satisfy any interconnection. The AC1324 accepts the26pin connectorfrom the3BSeriesBackplanes andprovides26screwterminalsfor interconnecting to any analog I/O subsystem. This interface board might be used with programmable controllers and is diagrammed in Figure 4.2.2.1.

## OUTLINEDIMENSION

Dimensions shown in inches and(mm).

Figure 4.2.2.1 AC1324

<!-- image -->

The AC1324 can be mounted in snap track if desired or could be mounted to the back of the AC1330 Rack Mount Kit. Standoffs are included with the AC1324 and should be used if the AC1324 istobemountedonthebackoftheAC1330RackMountedKit.

The AC1325 accepts up to two 26-pin connectors from 3B Series backplanes and has four patterns of holes that accommodate flat cable connectors of up to 50 pins each. The AC1325 (Figure 4.2.2.2) mates with the appropriate connectors required to interface with any user's equipment. The AC1325 will accept the AC1316-AC1319 board mount connectors or any standard flat cable connector with 0.1" spacing and has plated through holes for the necessary custom connections.

Cables and connectors are offered to interface with the interface boards. These are defined in Table 4.2.1.2.

Figure 4.2.2.2AC1325

<!-- image -->

## 4.3 CURRENTOUTPUTCONSIDERATIONS

## 4.3.1 POWERCONSIDERATIONS

Loads of up to 850Q can be used if an external + 24V is supplied.If the user wishes to use a (see Figure 4.3.1). With this arrangement, the load resistance on current outputs is limited to 4000 max. Note also that this approach will require an additional 27mA per module from the backplane power supply.

Figure 4.3.1 Jumper Strapping + 1SV Power to Loop Power

<!-- image -->

## 4.3.2 CURRENTOUTPUTLOADCONFIGURATION

The nonisolated current outputs (all modules except3B39) are configured for a loop output and a grounded return. The typical configuration is shown in Figure 4.3.2 with the output dropped across theload resistor and connected to theRETURN screw terminal.Since theRETURN ground (Figure 4.3.3). This connection will offer the user an additional 1V compliance. In most cases, the screw terminalconnection will be thepreferred connection.

The grounded return of the current output can only be used for the return of one module. Two or more modules should notbe connected to the same RETURN terminal.If several current loops are to be returned with one ground, that connection should be made to the common on the Loop power connector.

The isolated current output module (3B39) should use the RETURN screw terminal since it is floatingwith respect toground.

Figure 4.3.2Preferred Current Output Load Connection

<!-- image -->

## 4.4 MODULEOPERATION

This section covers the options and features that are available with each module. The appropriate modulesectioninChapter2should alsobereviewed.

## 4.4.1 MODULEJUMPERS

Each module has two push-on jumper options. All modules are shipped from the factory configured for 4-20mA output and the current output is proportional to 0 to + 10V output. If a 0-20mA these parameters can be readily changed. If the push-on jumpers are changed, the zero and full scale points will shift by approximately 0.25% of span and will need to be recalibrated to remove this error. The details are defined in Section 2.1 for input modules and Section 2.2 for output modules.

Figure4.3.3OptionalCurrentOutputLoadConnection (nonisolated ouiputs only)

## 4.4.2 MODULE CALIBRATION

Each module has adjustment potentiometers that provide a ± 5% adjustment range. If fine calibration or minor range variations are desired, it can be accomplished by the calibration procedure defined for each module (see the calibration section of the appropriate module in Section 2). All units are shipped with a zero and span accuracy of ±0.1% of span.

## 4.4.3 CUSTOMRANGING(ZEROSUPPRESSION)

programmable version of the desired module (i.e. 3B32-00) and the AC1310 which houses user pd pre  ind  yo oi pu pe on n yo ussdns orz pd on very wide range of span modification. The capability allows the user to map any portion of the input signal to the full output span. See the Custom Ranging section of the appropriate module in Section 2 to determine the required resistor values. The error contributions and temperature effects of custom ranging are discussed in Appendix A.

## 4.4.4 MODULESCOLORCODING

Thetoplabelsof eachmodulehavebeencolor codedtodifferentiateisolatedunitsfrom nonisolated ones and input modules from output units. The colors of the labels are defined as:

ISOLATED INPUT - white lettering on a black background

NONISOLATED INPUT - black lettering on a white background

ISOLATED OUTPUT -white lertering on aredbackground

NONISOLATEDOUTPUT-blackletteringon ayellowbackground

## 4.4.5 MODULECONSTRUCTION

Allmodule cases are made from a thermoplastic resin which has a fire retardent rating of 94V-0 and is designed for use from -55°C to + 85°C.Each module's printed circuit board is 0.031 inch thick glass epoxy and the module's pins are gold plated contacts with a nickel undercoat.

## 4.5 INDIVIDUALMODULEMOUNTINGKIT

The ACl345 individual module mounting kit is to be used when a user defined backplane is substituted for a 3B Series backplane. Figure 4.5.2 shows the outline of a 3B Series module when plugged into a 3B Series backplane, and gives the dimensions of the mating connectors and retaining clips and the spacing between them. 0.200" m inimum spacing is required between the input conductors and 0.400" minimum spacing is used between input and output conductors. This spacing is required to maintain the 150oV CMV isolation provided by the isolated 3B modules. The dimensions of the figure should be considered when individual module mounting is desired.

The pinout of the input modules is defined in Section 2.1 and the pinout for the output modules is defined in Section 2.2.

Each AC1345comes with a transistor-resistor pair that is tobeused as acold junction compensation sensor in thermocouple applications. This sensor is to be installed as indicated in Figure 4.5.1. The cold junction sensor will give an initial accuracy of ± 0.5°C.

Figure 4.5.1 Cold Junction Compensation Connections

<!-- image -->

Figure 4.5.2Individual Module Mounting Dimensions

<!-- image -->

Dimensions shown in inches and (mm).

Figure5.13B01Schematic

<!-- image -->

<!-- image -->

CH'S2THRU6

Figure5.23B02Schematic

Figure5.33B03Schematic

<!-- image -->

Figure5.4AC1320Schematic

<!-- image -->

Figure5.5AC1321Schemaic

<!-- image -->

Figure5.6AC1322Schematic

<!-- image -->

Figure5.7AC1323Schematic

<!-- image -->

## APPENDIX A

## CUSTOMRANGING

Wide zero suppression and easy field ranging are available with the AC1310 plug-on ranging card and the externally programmable version of the desired input module (3B\_ \_-00). The AC1310 houses user supplied resistors that determine the zero and span of the custom range. This section discusses custom ranging and its error contributions, temperature effects, and limitations.

## APPENDIX A1

## CUSTOM RANGING mV, V, mA, THERMOCOUPLE, STRAIN GAGE, FREQUENCY AND AD590M0DELS

For the purposes of custom ranging, the 3B Series modules can be discussed in three categories; the RTD models, the LVDT model, and all others. The basic transfer function of all modules other than the RTD and LVDT modules can be characterized as:

$$Vo = Gx(Vin - Vz)$$

Where

Vo =

Output Voltage

G = Gain

VIN =

Input Voltage

Vz = Zero Suppression Voltage

This equation applies directly to millivolt and voltage input models (3B10, 3B11, 3B16, 3B18, 3B30, 3B31, 3B40, 3B41) and indirectly to the thermocouple input model (3B37) the current input models (3B12,3B13, 3B32) and the ac input models (3B42,3B43, 3B44).For the 3B37,the input temperature must be converted to a millivolt signal from standard tables.For the current input devices, the input current is converted to a voltage with an external sensing resistor. For the ac input devices, a scale factor must be considered.

The 3B47 cannot be externally custom ranged because of the complexity of the linearization circuitry. A 3B47-CUSTOM can be factory configured to satisfy a special range.

The transfer function for the frequency input models (3B45, 3B46) is:

$$Vo = Gx(Fin - Fz)$$

Where

Vo =

Output Voltage

G = Gain (V/Hz)

FIN =

Input Voltage

Fz =

Zero Suppression Voltage

## GAINSETTINGRELATIONS

With the AC1310, the gain G is set by R (R3A for 3B18), which forms part of an internal divider and is determinedfromthefollowing:

Models:

3B10,3B12,3B13,3B16

3B11

3B30,3B32,3B37

3B31

$$10kΩ 1kΩ 40kΩ 4kΩ R= R = G - 0.1 R=G-2 R =G - 0.2 G-1$$

Relations:

Models:

3B18

3B40

3B41

$$200kΩ 400kΩ 40kΩ R3A G R1 G-4 R= G -0.4$$

Relations:

Models:

3B45

3B46

Relations:

R = Gx 1.18 × 106

R = G×2.60× 10?

For the ac input modules, the gain is set by R and R4B. R is used to control the scaling of input in each of these three models while RB determines the gain from the rectifier on. R is determined from the following relations:

<!-- formula-not-decoded -->

The difference between these three models is in the input scaling. The scaling is done before the zero the same from this point on in each of the three models. R4B is determined from the following relation, which is the same for all models:

<!-- formula-not-decoded -->

(10Vrepresents themoduie's output span.)

## ZEROSUPPRESSIONVOLTAGE

The zero suppression voltage, Vz, can be set for any value between -6.35V and +6.35V for nonisolated models(-63.5V to +63.5V for model 3B11) and -3.175V and + 3.175V for isolated models(-31.75V to + 31.75V for model 3B31 and 3B41). There is no zero suppression for the 3B18. The ac input modules are discussed separately at the end of this section.The relations for Vz are defined below:

Modeis:

Relations:

Model:

Relations:

3B10,3B12,3B13,3B16

<!-- formula-not-decoded -->

3B31,3B41

<!-- formula-not-decoded -->

The sign of Vz is defined by the mounting of R; in location A (positive)or B (negative). The total resistance of R2 + R; shouid be approximately lokQ to avoid taking excessive current from the voltage reference or self heating of the resistors.(For the 3B11 and 3B31(3B41),the63.5V and 31.75V terms arefunctions of the 10× attenuation of the input signal. The internal references are 6.35V and 3.175V respectively, aredeterminedfromthefollowing:

<!-- formula-not-decoded -->

For the ac input moduies, the zero suppression voltage, Vz, can be set for any value between O and 1V dc corresponds linearly to a 0-100% of full scale zero suppression.

The zero suppression resistor, Rz, is determined from the following relations for all three models:

<!-- formula-not-decoded -->

3B11

<!-- formula-not-decoded -->

3B30,3B32,3B37,3B40,3B47

<!-- formula-not-decoded -->

The zero suppression frequency, Fz, can be set for any value up to 80% of the desired input span through the use of R2. Zero suppression is limited by temperature drift. Values larger than 80% of the input span will have a larger amount of temperature drift. The value for R2 is determined from the following rela:suon

<!-- formula-not-decoded -->

## ADDITIONALCUSTOMRELATIONS

Model 3B18's standard bandwidth is 20kHz.The bandwidth can be set for any valueless than20kHz using the AC1310. The required capacitors, C and C2, are determined from the following relations:

$$C =8.4μF/Fc Note: For values of Cbelow 3nF, C2 =4.2μF/Fc reduceCby320pFand C2by 160pF.$$

used. The space limitations of the AC1310 must be considered when choosing the required capacitors. These capacitors are to be installed in the positions designated as RA and R respectively. The AC1310 can be used to reduce the bandwidth in factory ranged units.

Model 3B37 and 3B47 requires an additional resistor to set the cold junction compensation for the appropriate thermocouple type. These values are defined in Section 2.1.9 (3B37) and Section 2.1.12 (3B47).

A standard3B45or3B46is shippedwith zero hysteresis since a jumperis installedon the range carrier pins. If the jumper is removed,there will be nominally ± 4V (± 20%)of hysteresis.If less hysteresis is desired, it can be accomplished with the following equation:

<!-- formula-not-decoded -->

where Vh is the desired hysteresis. VH can be set for any value between 0 and 4V with a ± 20% tolerance.

## APPENDIXA1.1

## ERRORCONTRIBUTIONS

The tolerance of the references (typically better than ± 2%) will directly affect all nonzero values of Vz. The contribution of the resistors used will be the total tolerance error of the tworesistors multiplied by the fraction R;/(R2 + Rs). In practical terms, this amounts to . . :

- ... the total of the resistor tolerances for small Vz.
- ...half the total resistor tolerance at Vz = 3V.
- :..virtualy no effect from resistors at Vz = 6V.

Thus if Vz is to be,for example,l00mV, the use of 1% tolerance resistors will result in a total possible error of ±4% of Vz, or ±4mV(assumes a 2% error in the reference voltage).This error is as seen at the module input, independent of gain.

For models 3B11 and 3B31, a 10 × input attenuator is used to extend the input signal range of the basic amplifierin the3B10and3B30respectively.The tolerance of the attenuator(2%max)must be considered with custom ranging and is additive to the above terms.

The range of the module's voltage output ZERO ADJUST is at least ±0.5V at the module output, and it can therefore correct any input offset error of less than 0.5V/G. Thus the ± 4m V input offset in the example above can be adjusted to zero for any gain less than 125. If more gain is to be taken, it will be necessary to use more accurate resistors at R2 and/or R; to guarantee that the offset can be zeroed.

The tolerance of the gain-setting resistor, R1, affects the accuracy of the selected gain directly. Since the module's SPAN ADJUST pots have at least a ± 5% adjustment range, the use of 1% tolerance resistors for R, will be sufficient.

## APPENDIX A1.2

## TEMPERATUREEFFECTS

The temperature drift of the zero suppression voltage Vz will depend upon the temperature coefficients of the resistors used in the same way that accuracy depends upon tolerance; that is, the total drift of R2 and R; will be seen through a multiplier of Rs/(R2 + Rs). As before, the practical effect of this is that the total of the resistor temperature coefficients will be seen for small values of Vz; one-half the total will be seenfor Vz in the vicinity of 3V,and almost no drift will be contributed by the resistors for Vz resistor, with a value of 10kf, 1% tolerance, and a drift of 10ppm/°℃.

The reference voltages supplied by the module have a typical drift of less than 25ppm/°C. This drift will add directly to the resistor drift for any value of Vz. Thus,for Vz =1o0mV as in the example above, the use of a pair of 50ppm/°C resistors will result in a total drift of 125ppm of Vz per °℃, or 12.5 microvolts per °C. This drift adds directly to the module's basic input offset drift. A lower value can, of course, be obtainedby theuseofbetterresistorsforR2andR3.

Temperature drift in the value of the gain-setting resistor, R1,will directly affect the module's gain drift. Note, however, that the basic drift specifications for the modules include the effect of a gain-setting resistor drift of ±10ppm/C;rated performance will beobtained if the drift of Risless than or equal to this value.

## APPENDIXA2

## CUSTOMRANGINGRTDMODELS

RTD Ranging applications can be divided into two categories, depending on whether the module's internal linearizing circuit is used. If internal linearization is required, the following procedure applies:

1. For models 3B14 and 3B15, the module's output voltage must always be positive since the linearizing circuit is active only for Vo&gt;0.The relations assume the use of a 0 to+ 1oV output span.Other
2. and its temperature characteristic is concave down. While virtually all RTDs have these properties, the conformity errors specified for these models apply specifically to 10oΩ platinum RTDs following factory.
3. Ranging component values are found from:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Zero Suppression

Resistors:

<!-- formula-not-decoded -->

Linearization Resistor:R4A 20kΩ

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

3B34-00,3B34-N-00*

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Rz = Resistance of the RTD at the temperature TmIn that is to give Vo = OV

<!-- formula-not-decoded -->

*Since copper RTDs are linear devices, the 3B34-C-00 does not need a linearization resistor.

△Res is the change in resistance from TmIn to TmAx, which will give Vo = + 10V

△Rms is the change in resistance from Tmin to TmiD, which will give Vo = +5V

If internal linearization is not required, then the following procedure applies:

1. Output voltages at the endpoints of the span may be anywhere in the range of -- 10V to + 10V.
3. Ranging components are computed from:
2. Any type of RTD can be used provided that its resistance does not exceed 10kΩ in the measurement range of interest.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

3B34-C-00

<!-- formula-not-decoded -->

Zero Suppression

Resistors:

Where

<!-- formula-not-decoded -->

Rz = Resistance of the RTD at the temperature that is to give Vo = OV

VFS =Positivefull scale output voltage desired

△Res = Change in RTD resistance from Rz to the full scale temperature.

The fact that R is set to the zero volt output point does not mean that negative outputs will not be meaningful; it just provides the simplest relation. Once R and Rz are determined, the output voltage the followingrelations:

3B14,3B15,3B34-00,3B34-N-00

<!-- formula-not-decoded -->

3B34-C-00

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

## APPENDIX A2.1

## ERRORCONTRIBUTIONS

The tolerance of the resistor chosen for zero suppression and the mismatch of the current sources (typically 0.2%) define the error introduced with zero suppression. As an example, if when using the 3B34-00 the low end of a range is to be 100°℃ (which gives Rz = 175.84Ω from standard tables), the use of a 1% tolerance resistor will result in a total possible error of ± 1.2% or ±2.1Ω. This error is seen at the module input, independent of gain.

The range of the module's voltage output zero adjust is at least ± 5.0% of the output span. Thus, the ± 2.1Ω input offset in the example above can be adjusted to zero for any output span greater than 420 (approximately 110°C). If a smaller output span is desired, it will be necessary to use a more accurate resistor at R to guarantee that the offset can be zeroed.

The tolerance of the gain-setting resistor, R1, affects the accuracy of the selected gain directly. Since the modules SPAN ADJUST have at least a ± 5% adjustment range, the use of 1% tolerance resistors for R1 will be sufficient.

## APPENDIXA2.2

## TEMPERATUREEFFECTS

The temperature drift of the zero suppression resistor Rz directly affects the module's input offset drift. Thus,if a 50ppm/°C resistor is used,the drift should be added directly to a module's input offset drift. A lowervalue can of coursebe obtainedby the use of a betterresistor.

Temperature drift in the value of the gain setting resistor, R1, will directly affect the module's gain drift. Note, however, that the basic drift specification for the modules includes the effect of a gain-setting resistor drift of±10ppm/C.Rated performance will be obtained if the drift of Ris less than or equal to this value.

## APPENDIXA3

## CUSTOM RANGING LVDT MODULE

Theexcitationvcltageamplitudeofthe3B17LVDTinputmoduleissetbyRwhichisdetermined fromthefollowingrelation:

<!-- formula-not-decoded -->

Vrms is the desired rms amplitude ofthe oscillation,and it canbe selectedfor anyvaluebetween1V and 5V.The accuracy of the excitation is ± 10% with a harmonic distortion of less than 0.5%.

Using resistors R2 and R3A,the excitation frequency can be set for any value between 1kHz and lokHz. Thesevaluesaredeterminedbytheequationbelow:

<!-- formula-not-decoded -->

wheref is the desiredfrequency of oscillation.

Since the excitation voltage resistor is used to set the amplitude of the excitation,its drift is reflected directly in the output of the module.Therefore,the excitation voltage resistor should be 1% tolerance, 10ppm. The frequency setting resistors on the other hand need only be 100ppm, since the module is insensitive to changes in frequency.

## APPENDIX A4

## RANGING LIMITS

Therange carrier can be used effectivelyto create avery wide range of special transferfunctions,but there are practical limits which must be observed. The limits are of three fundamental types:

- a.Module input restrictions. Independent of the amount of gain or zero suppression taken, the maximum voltage for normal, linear operation at either the HI or LO input terminal for the nonisolated units is:

3B10,3B12,3B13

±6.6Vwithrespecttooutput(system)common

3B16

0 to + 12V with respect to output(system)common

3B17*

± 10V peak with respect to output (system) common

3B18

± 11Vwithrespect to output(system)common

For isolated units, the maximum differential voltage input is:

3B30,3B37,3B47

± 1V differential input

3B31

± 20V differential input

3B32

± 2V differential input

3B40

±2.5V differentialinput

3B41

±25V differential input

*The 3B17 requires no zero or gain serting resistors.

For isolated ac input modules, the maximum ac voltage input is:

3B42

1V rms

3B43

50 Vrms

3B44

550Vrms

Model 3B11 has a 10x input attenuator that affects its restriction.For this product, the sum of common mode voltage plus one tenth the normal mode voltage must be less than 6.6V. The RTD models (3B14, 3B15, 3B34) will work for any RTD value less than 10kΩ (2.5kΩ for Copper RTDs).

up to that value. The 3B46 can accept ranges between 25kHz and 50kHz with a gradual decrease in linearity. A 0-30kHz range has 0.02% nonlinearity and a 050kHz range has 0.5% nonlinearity.

- b.Adjustability of offset. As was mentioned above, the range of the voltage output ZERO pot is ± 0.5 volts at the module output. Equivalently, it can correct for INPUT offsets of up to ±0.5V/G. (no zero suppression),the offset adjustment need only cover the module's input offset voltage (typically less than ± 50 microvolts), so that gains up to 100o0 are practical in many cases. Some exceptions are:the3B37 and 3B47,where CJC errors limit gain to about 4000;the3B18,whose larger input offset implies a gain limit of 5000; and the 3B40, where oscillation may occur for gainsabove5ooo.
- c. Noise. At the higher gains (beyond 10o0) all of the noise seen at the module output is a reflection of the module's input noise seen through the chosen gain. Although the noise does not rise in proportion to gain (due to a gradual decrease in module bandwidth beyond G = 10o0) there may well be a point beyond which system resolution is limited by noise rather than by the resolution of the data converter. There is, in general, no benefit in increasing gain beyond that point.

## APPENDIXB1

## MULTIPLELVDTINSTALLATIONS

When multiple LVDTs are used in the same installation, good wiring practice is recommended to minimize interference between channels.This interference,which can occur when the difference in the LVDT excitation frequencies is smaller than the bandwidth of the module, can be virtually eliminated by keeping the wires from each LVDT as far apart as possible. It is best to use shielded cable,tying the shield to backplane common,andkeeping the LVDT leadsas short aspossible.

To eliminate any interference, the oscillator of one 3B17 can be used to excite several LVDTs. Theprimary leads of all theLVDTs are connected in parallel to screws 1 and 4 of themodule whose oscillator is tobeused.The secondaryleads are connected in the normal manner totheir respective 3B17s. A jumper, AC1344, must be installed between pins 1 and 3 of the optional ranging cardconnectorofthemoduleswhoseexcitation circuits arenotbeingused toturn off thosemodules oscillators(see Figure below).This technique is limited in that the sum of the primary currents of all theLVDTs connected to one3B17must not exceed 20mA rms.

FigureB1.3B17Module...BottomViewofConnectors

<!-- image -->

## APPENDIXB2

## SYNCHRONIZINGMULTIPLELVDTS

Itis possible to synchronize the oscillators of any number of 3B17s on the samebackplane.All of the3B17stobesynchronizedmusthavethesamenominalexcitationvoltageandfrequency.An AC1310 with a jumper soldered into position R3B (see Figure below) is placed on the ranging connectorofeach3B17tobe synchronized.This connectsa controlnodeof theexcitation oscillator to Bus 3 on the 3B01,3B02,3B03(16,8,and 4 channel backplanes).Other 3B modules may still be used on the same backplane,but only3B17s with identicalnominal excitationvoltages and frequencies may be connected to the synchronization bus. User programmed units (i.e., 3B17-00s) cannotbe synchronized because the AC1310 custom ranging card is required to provide the connection to the synchronization bus. The synchronization capability is available only on 3B17s with a date codeof8646orhigher.

Figure B2.To Synchronize Like.3B17s SolderJumper in Position R3B

<!-- image -->

## Custom Ranging Card

ADIP/N

Description

## Used With

AC1310

Plug-on Card Requiring Customer Supplied Resistors

Any3BInputModule

## Power Supply Kits

| ADIP/N | Input Voltage | Output Voltage | Output Current* | Description |
| - | - | - | - | - |
| AC1300*★ | 115Vac | ±15V | ±200mA | AC Power Supply and Hold Down |
| AC1301** | 115Vac | ±15V | ±350mA | AC Power Supply and Hold Down |
| AC1302 | 24Vdc | ±15V | ±190mA | DC/DCConverterandHoldDown |
| AC1307 | 115Vac | ±15V +24V*** | +800mA,-225mA +350mA | ACPowerSupplyandHoldDown |

*Power supply current is a function of the actual modwles used.See TableII in the 3B Series data sheet for current requirements. **Add "E","F"or"H" suffx to model number for 220V ac,100V ac or 240V ac input voltages, respectively. ***The + 24V output is unregulated.

## Power Cords

| ADIP/N | Description | Used With |
| - | - | - |
| AC1340-D | ）7ft.Domestic Power Cord | 3B01,3B02,3B03 |
| AC1340-C | 7ft.ContinentalPowerCord | 3B01,3B02,3B03 |
| AC1341 | 6 ft.dc Power Cable | 3B01,3B02,3B03 |
| Mounting Kits |  |  |
| ADIP/N | Description | Used With |
| AC1330 | 19' Rack Mount Kit | 3B01,3B02,3B03 |
| AC1331 | 16-Channel Surface Mount Kit | 3B01 |
| AC1332 | 8-Channel Surface Mount Kit | 3B02 |
| AC1333 | 4-ChannelSurfaceMountKit | 3B03 |

## INTERCONNECTIONACCESSORIES

<!-- image -->

AC1325

Thisdiagram depictshow the3BSeriesmaybeinterfacedto the user's equipment. The AC1315 ribbon cable provides a directelectricalconnection toalladapterboards.Four adapter boards(AC1320-AC1323)aredesignedforspecificAnalogDevices' RTIboardsand two(AC1324-AC1325)aredesignedforuniversal connections. All adapter boards accept either connectors or ribbon cablesthatcaninterfacewith the user'sequipment.

## APPENDIX C

## ACCESSORIES

## Cables

| ADIP/N | Description | Used With |
| - | - | - |
| AC1315 | 2' 26-Pin Cable Assembly* | 3B01-3B03,AC1320-AC1325 |
| AC1326 | 3BtoRTI-1225/1226CableAssembly | 3B01-3B03 |
| AC1327 | 3BtoRTI-711/732CableAssembly | 3B01-3B03 |
| AC1328 | 3B to RTI-724 Cable Assembly | 3B01-3B03 |
| AC1329 | AC1323toRTI-711/732CableAssembly | AC1323 |
| AC1335 | 3BtoMIO-120(orRTI-800/815)Cable Assembly | 3B01-3B03 |
| AC1553 | 50-PinCableConnectorwith3'Cable | AC1321-AC1323,AC1325 |
| AC1554 | 26-Pin Cable Connector with3' Cable | 3B01-3B03,AC1320-AC1325 |
| AC1555 | 20-Pin Cable Connector with 3'Cable | AC1321-AC1323,AC1325 |
| AC1562 | 34-PinCable Connector with 3'Cable | AC1320,AC1325 |
| AC1585-6 | 3B to RTI-1260 Cable Assembly | 3B01-3B03 |
| AC1585-7 | 3Bto RTI-1262CableAssembly | 3B01-3B03 |
| CCA11 | 3BtoMACSYM150CableAssembly | 3B01-3B03 |
| Connectors |  |  |
| ADI P/N | Description | Used With |
| AC1311 | 20-Pin Femaie Mating Connector | AC1321-AC1323,AC1325 |
| AC1312 | 26-Pin FemaieMating Connector | 3B01-3B03,AC1320-AC1325 |
| AC1313 | 34PinFemaieMatingConnector | AC1320,AC1325 |
| AC1314 | 50-Pin Female Mating Connector | AC1321-AC1323,AC1325 |
| AC1316 | 20-Pin Board Mounted Male Connector | AC1325 |
| AC1317 | 26-PinBoardMountedMaleConnector | AC1325 |
| AC1318 | 34-Pin Board Mounted Male Connector | AC1325 |
| AC1319 | 50-PinBoard Mounted Male Connector | AC1325 |
| AC1352 | 6-PindcPowerFemaleMatingConnector | 3B01-03 |
| Miscellaneous |  |  |
| ADI P/N | Description | Used With |
| AC1342 | 100Ω Current Sense Resistor(Spare | 3B12,3B32 |
| AC1343 | 2kΩ Current Sense Resistor(Spare) | 3B13 |
| AC1344 | 10 Jumpers (Spare) | Any 3B Module |
| AC1345 | Individual Module Mounting | Any 3BModule |
|  | Kit with CJC Sensor |  |
| AC1346 AC1350 | 3B Series Manual |  |
|  | Blank Module (Includes PC Board, Case and Connector) | CustomFunctionwith 3B Series |
| AC1351 | Blank Module (Includes Case and Connector only) | Custom Function with 3B Series |
| Adapter Boards for Analog Devices RTI Products |  |  |
| ADIP/N | Description | Used With |
| AC1320 | RTI-1225/26/60/62 Family Adapter Board | RTI-1225,RTI-1226, RTI-1260,RTI-1262 |
| AC1321 | RTI-1230/31/32 Family Adapter Board | RTI-1230,RTI-1232 RTI-1232 |
|  | Also Supports Analog Input for RTI-1200,RTI-1250,RTI-1260,AIM03, and AIM100 | RTI-1200,RTI-1250, RTI-1260,AIM03,AIM100 |
| AC1322 | RTI-1240/41/42/43 Family AdapterBoard | RTI-1240, RTI-1241 RTI-1242,RTI-1243 |
| AC1323 | RTI-711/24/32 Family Adapter Board | RTI-711,RTI-724,RTI-732 |
| IOB120-01 | RTI-800/815 Family Adapter Board with Cables | RTI-800,RTI-815 |

## UNIVERSALADAPTERBOARDS

The universal adapterboards are intended toprovide connections t0 any external equipment.The AC1324 has a 26-pin connector which acceptsthehigh level voltageI.Ofrom a3BSeries backplane (the AC1315 might be used for this purpose).User connections arethenmadet0screwterminalsontheAC1324,which allows the 3B Series to interface to any equipment with just a screw

## ADIP/N Description

AC1324

L'niversalAdapterwith26-PinConnectorin.26ScrewTerminalsout U'niversalAdapterwithrwo26-PinConnectorsin/4patternsof50sockets out.Accommodatesthenecessaryconnectorsforeachapplication

AC1325

driver.The AC1325 has two 26-pin connectors that can interface with two 3B Series backplanes and has 4patterns of holes that accommodateflat cable connectors of upto 50 pins cach.The terface with the users'equipment. The AC1325 will accept the AC1316-AC1319 board mount connectors or any standard flat cable connector with 0.1" spacing.

<!-- image -->

## Factory Mutual Research

1151Boston-ProvidenceTurnpike P.0. Box 688 Norwood, Massachusetts 02062

## APPENDIXD

## NOTtobedistributedoutsidetheFACTORYMUTUALSYSTEM,exceptbyCLIENT.

MODELS 3B01，3B02，3B03 SIGNAL CONDITIONING

SUBSYSTEM

for

HAZARDOUSLOCATIONS

from

ormatior

ANALOG DEVICES INC. ROUTE1INDUSTRIALPARK NORW00D,MASS.02062

Historica

J.I.0K5A8.AX (3611)

DECEMBER 26,1984

<!-- image -->

## Factory Mutual Research

1151Boston-ProvidenceTurnpike P.O. Box 688 Norwood,Massachusetts 02062

0K5A8.AX (3611)

December 26，1984

MODELS 3B01，3B02,3B03 SIGNAL CONDITIONING 1/O SUBSYSTEM

for HAZARDOUS LOCATIONS

from

ANALOG DEVICES INC.

ROUTE 1 INDUSTRIAL PARK NORWOOD，MASS. 02062

<!-- image -->

## INTRODUCTION

1.1 Analog DevicesInc.requested approval of the apparatus listed in Section l.2 to be in compliance with the applicable requirements of the following standards:

Title

Issue Date

Electrical Equipment for Use in Class I,Division Hazardous(Classified) Locations

ISA dS12.12 （Draft12)

1983

Electrical Utilizatior Equipment

Class No.3820

September l979

nsio aapuaouuou ya 'aapuaouuou s. sneiedde Suimoilog aui z'l field wiring for Class I, Division 2, Groups A, B,C and D hazardous locations in accordance with Drawing 03-0952800, Rev.A and will appear in the Approval Guideas fo llows:

ANI/I/2/ABCD-03-0952800/A*

*See Dwg.03-0952800 for nonincendive circuit field wiring parameters

SignalConditioning Subsystem. Mode1s 3B01，3B02,3B03

## II DESCRIPTION

2.1 The attached documents describe the major functions and operation of the signal conditioning subsystem. The manufacturer has made available all necessary component information, system specification, and test procedures which thoroughly describe each major assembly, initial installation, testing; periodic adjustments and trouble shooting techniques.

0K5A8.AX

Page 3

- 3.3 There are no relays, switches, or contacts in any of the plug-in modules, power supplies, or backplane of the 3B Series Subsystem. Therefore, no arcing or sparking contacts.
- 3.4Modules 3B30,3B31,3B32,3B34,and 3B37 each contain two sma11 signal isolation transformers. The maximum inductance was measured as 0.9H. The circuits using these transformers were examined to determine if any hazardous stored energy could reach the nonincendive circuit field wiring o energy was prevented from reaching these terminals by the following components.
- 3.5 Nonincendive circuit field wiring parameters.
- 3.5.l Nonincendive circuit field wiring parameters for Terminals 1 and 2 of TBl-TB3l （odd numbered only) and Terminal l of TB2-TB32 （even numberedonly)are as follows:
- 3.5.2 Nonincendive circuit field wiring parameters for Terminals 2, 3,and4of TB2-TB32（even numberonly).
- 3.5.3 Nonincendive circuit field wiring parameters for all pins on ConnectorPl, and P2, except when 3B19 or 3B39 output modules are used.

| Component | Type |
| - | - |
| R46 | 2.2M ohms |
| R47 | 20K ohms |
| R48 | 100Kohms |
| R49 | 100Kohms |
| R28 | 470K ohms |

<!-- image -->

Voc=30V

50mH

Isc=30mA

=0.2μfd

<!-- image -->

yoc = 15V

Isc=10mA

La =300mH

Ca=lμfd

- Nonincendive circuit field wiring parameters for all pins on Connector Pl,and P2 using 3Bl9 or 3B39 output modules.

Vmax=30V

Li=0

Imax=30mA Ci=0

## 3.6 Electrical Utilization Examination

- 3.6.1 Power supplies ACl300 and Acl30l, representative of the power supplies described in Paragraph 2.4, were tested under fault conditions by separately shorting each Dc output. Under these conditions, the maximum temperature measured on the case was 75? (Referenced to 40oc).

## 0K5A8.AX

Page5

- 4.3 Marking on the individual plug-in modules displays the following information:
- a. Model number
- b. Manufacturer's name
- c. Input and output parameters

## V REMARKS

- 5.1 Installation, use and maintenance should be in accordance with the manufacturer's documents and the National Electrical Code.
- 5.2 affect the safe use of the system.

## VI CON CLUS ION

The apparatus described in Section l.2 meets Factory Mutual requirements. Approval is effective when the Approval Agreement is signed and returned to Factory Mutual.

## VII DOCUMENTATION FILE

<!-- image -->

The following documentation is applicable to this approval andis on file at Factory Mutual. No changes of any nature shall be made unless notice of the proposed change has been given and 1written authorization obtained from Factory Mutual. The Approved Product - Revision Report, FMRC Form 797 shall he forwarded to Factory Mutual as notice of proposed changes.

| Document No. | Revision | Title |
| - | - | - |
| 03-0952800 75-1123200 02-0951500 02-0951600 02-0951700 02-0951800 02-0951900 02-0952000 02-0951200 02-0952200 | A A | 3B Series Nonicendive Installation Diagram |
|  |  | 3B Series FM Approval |
|  |  | Schematic Drawing Model 3B10 |
|  |  | Schematic Drawing Model 3Bll |
|  | EE | Schematic Drawing Mode13B12 |
|  | 5 | Schematic Drawing Model 3B13 |
|  |  | Schematic Drawing Mode1 3B14 |
|  | F | Schematic Drawing Mode13B15 |
|  | E | Schematic Drawing Mode1 3B16 |
|  | D | Schematic Drawing Mode13B19 |
| 02-0952300 | C | Schematic Drawing Model 3B30 |
| 02-0952400 | C | Schematic Drawing Model 3B31 |
| 02-0952500 | C | Schematic Drawing Model 3B32 |
| 02-1006100 | B | Schematic Drawing Model 3B34 |
| 02-0952600 | D | Schematic Drawing Model 3B37 |
| 02-0952700 | B | Schematic Drawing Model 3B39 |
| 02-0951300 | B | Schematic Diag.Manifold Tyoe 3 Board |
| 02-0953000 | A | Schematic Diag.Manifold 4 Channel Backolane |
| 02-0952900 | A | Schematic Diag.Manifold 8 channel backplane |

<!-- image -->

## APPROVED PRODUCT-REVISION REPORT ORADDRESS/CONTACT CHANGE REPORT

<!-- image -->

<!-- image -->

SENDER:Forward original and one (1) copy with updeted drawings or other appropriete change informstion to the ettention of the Approvsls Division.Original wii be returned showing course of action taken.

Additional forms maybe requested by writing to the ottention of the

FORWARD TO:

FectoryMutual Stockroom.

1151 Borton-Providenca Turnpike FACTORY MUTUAL RESEARCH P.O.Box688 Norwood MA 02062

Please type below your Compeny Name, Addres, City, State &amp; Zip Code.

Attention:

R. T. Burke

DATE May 20, 1986

Analog Devices,Inc. P.0.Box280 Norwood,MA 02062

QTA. Engineer

MODEL(S)AFFECTEO

PRODUCT(S),

3B01, 3B02, 3B03

ISAFACTORYMUTUALLISTEDMODEL/TYPENO.REVISEDBY THISCHANGE7IFYES,EXPLAIN(USESEPARATESHEETIFREOUIRED):

INDICATEFACTORYMUTUALJOB IDENTIFICATION(S)AFFECTED OK5A8.AX

- [x] αYes

- [ ] □No

HASTHEMANUFACTURINGLOCATION,LISTINGADDRESS,TELEPHONE NUMBERORCONTACTPERSONCHANGED?IFYES.EXPLAINBELOW:

- [ ] YESNO

REVISIONDETAILS

DWGNO.AFFECTED

NEWDWG.NO.

Analog Devices requests additional modules to be added to the 3B01, 3B02 and 3B03 signal conditioning subsystem approved nonincendive as described 1n FM J.I. OK5A8.Ax. There are ten new plug-in signal modules and two new plug-in power supplies as listed below:

## Signal Module

## Input Type

3B17

Linear Variable Differential Transformer

3B18

Wideband Strain Gage Inputs

3B40,3B41

Wideband Isolated mV and V inputs

3B42，3B43,3B44

Isolated AC mV and V inputs

3B45,3B46

Isolated Frequency inputs

3B47

Isolated Linearized Thermocouple input

Fower Suppiy Modtl

Input Voltage

Output (Both Models)

AC1307

105 Vac to125 Vac

+15Vdc@800mA

-15Vdc@225mA

AC1307E

205VActo240Vac

+24Vdc@350mA

The plug-in 8ignal modules contain circuits that are very similar to the modules examined a8 described in FM J.I. OR5A8.Ax.

BELOWFORFACTORYMUTUALUSE

COMMENTS:

REVISION REPORTJ.I.

REVISION NOTICENO.

1M4A0.AX

/A

FORWARDAPPROVALAGREEMENT

FILE

- [ ] YESNO

3611

AUTHORIZED REVISION(S)

- [ ] NOTAUTHORIZED

REVISIONRE REVISJONAPPROVEDOATE 长-心

797(8-84）FMRC PRINTEOINJSA

lliere are lo relays, switches or contacts in any of the new plug-in modules. Therefore, no arcing or sparking contacts. Temperature tests were conducted on one of the new power supplies. The maximum temperature measured on Model AC1307 power supply was 95oC at an ambient of 40oc. Model AC1307E has a 240 ac power input and both have the same regulating circuitry. Analysis indicates Model ACl307E would produce the same maximum temperature on the l5 volt regulator transistor.

Report J.I. 0K5A8.AX identified a maximum temperature of 107oc, referenced to 40oC, on Signal Module 3Bl6. Analysis of the new signal module circuitry points to the same maximum temperature. Therefore, the existing temperature rating of T4A for the 3B subsystem remains unchanged with this report.

The power transformer in supplies ACl307 and AC1307E are identical, and 1 both g       e   g   a conditions by separately shorting each secondary winding and applying rated primary voitage. In all cases, the 0.5 amp primary fuse opened within 5 seconds. Test results were satisfactory. Sections 3.6.2, 3.6.3 and 3.6.4 of the original Report 0K5A8.AX also apply to this revision report. These as 8pecified in FM Standard No. 3820.

The nonincendive field wiring parameters remain the same as listed on System Drawing 03-0952800/B and the 1isting guide will be changed to Revision B.

## Documentation File

| Document No. | Revision Title |
| - | - |
| 91-1174400 02-1182100 02-1J45800 02-1056200 02-1047300 02-1080100 02-1105800 03-0952800 | C Specification Control Drawing ACl307 A Schematic Diagram (3B17) A Schematic Diagram (3B18) B Schematic Diagram (3B40/41) B Schematic Diagram (3B42, 3B43, 3B44) B Schematic Diagram (3B45, 3B46) A Schematic diagram (3B47) B 3B Series Nonincendive Instal. Diag. |

<!-- image -->

<!-- image -->

## APPENDIX E

## THE3BSERIESSUBSYSTEM:

## COMMONLYASKEDQUESTIONS

- Q.Is the 4-to-20mA output of the the 3B39 isolated from loop power?
- A. Yes, the current output is isolated from the input and from the loop power.
- Q. On the 3B system, where do I get the 24V for current output?
- A. Up to 400Ω max load per module can be supplied from the ± 15V power supply mounted on the backplane (within the power supply current output specification). This is obtained by strapping pins d  e  xa s q
- Q. Are the outputs from a 3B37 thermocouple module linearized?
- A. No. A common practice is to use a ""poly" statement via software in the user's system. The transfer function of the 3B37 is in the 3B Users' Manual. A 3B47 thermocouple module does provide a linearized output.
- Q. How can I isolate an input signal and also isolate the output from the power supply ground?
- A. Use an output module in conjunction with an input module, i.e., a 3B31 and a 3B39. The output of
- Q. I have a 3B16 strain gage module, but I need bandwidth of 1kHz. Can I cut out the filter inside the
- A. No. It's not that simple. What you need ia a 3B18 module!
- Q. How do I correspond my desired 4-20mA output with - 10V to + 10V or 0 to + 10V output?
- A. All modules are shipped 4-20mA corresponding to 0 to + 10V output. For a - 10V to + 10V proportion, the user would select by a jumper on the bottom of the module. A jumper also exists for 0-20mA output.
- Q. When I plug my "-00" 3B module into the backplane, I get - 10 volts out. What should I do?
- A.Plug the configured AC1310 onto the module.
- Q. On our 3B RTD modules, how do we linearize? Do we use two endpoints, worst case or what?
- A. We use Tmin, Tmid and Tmax - three (3) points!
- Q. I'm using a 3B39 (output module) and have 0 to + 10V input going to my screw terminals #2 and #3,butI can'tget4-20mAoutput?
- ms   -9 7 o 1   0 s (1 + 0 1 - ' +  0) 1d nals.
- Q. I have a 3B18 module. How do I zero suppress? It's not in the manual.
- A. There is no zero suppression available on the 3B18.
- Q. Do you have an isolated input strain gage module?
- A. Not at this time, the output from the 3816/18 could be put into a 3B31 though.
- Q. Why can't the 3B16 strain gage module handle 100Q load cells?
- A. The 3B16 provides + 10V of excitation with approximately 35mA driving capability. With a 100Ω strain gage requiring 10V excitation, there would be a need for 100mA driving capability. If using the 3B18 with the 3.3V excitation, only 33mA is required.
- Q. Do I have to return the 20mA output from 3B modules back into the same module or can I use a commonreturnpathfor allmy3Boutputs?
- A. With nonisolated modules you may use the loop power supply return for all the modules. You will of course lose the overvoltage protection that each module offers on its current return.

## NOTES

## Addendum to the 3B Series User's Manual

## Important Information

for use of the 3B Series Signal Conditioning Subsystems in RFI/EMI fields.

The 3B Series Modular Signal Conditioners has been tested and passed the stringent "heavy industrial" requirements of the European Union's electromagnetic compatibility (EMC) directive. The 3B Series modules have the CE (Communité Europeenne) mark on their label indicating their approval. Only products that comply with these directives can have the CE mark affixed. Only CE marked products can be sold in the EU starting on January 1, 1996.

In order to comply with the European Standards in a typical heavy industrial application we recommend the following setup:

1. The modules must be mounted on a standard iomation 3B backplane.
2. The 3B backplane must be mounted inside a standard metal cabinet which fully encloses the modules on all sides. The cabinet must be earth grounded at a convenient point and good electrical contact between all side panels must be assured.
3. All wiring must be routed through a metal conduit or wire chase (flexible or rigid).
4. The conduit must be earth grounded and electrically connected to the cabinet.
5. Due to the low input levels, it is recommended that all input, output and power lines be shielded. The wiring must be connected as described in Chapter 3 of this manual.

<!-- image -->

## CE CERTIFICATIONTESTS

The 3B Series modules have been tested and certified according to the rigorous electromagnetic constrains of the EN50082-2 and EN50081-2 European Standards.

The tests performed in accordance with these standards were:

- Radiated RF Immunity - 80 MHz to 1000 MHz.
- Pulsed RF Immunity - 900 MHz, 50% Duty Cycle, 200 Hz.
- Conducted RF Immunity - 150 KHz to 80 MHz.
- Magnetic Field Immunity - 50 Hz.
- ·Fast Transient Immunity.
- ESD Immunity, Contact Method.
- ESD Immunity, Air Discharge Method.
- Voltage Surge Immunity.
- Emissions.

When used according to these installation directions, any errors caused by EMI/RFI interference will be less than 0.1% of the full scale 3B measure-unba pue N/A oi o dn syuans py roy '(o ? [eid) auei quau cies up to 1 GHz.