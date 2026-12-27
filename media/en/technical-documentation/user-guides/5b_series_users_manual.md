<!-- lastmod 2015-01-26 -->
<!-- image -->

## THE 5B SERIES

<!-- image -->

USER'S MANUAL

## Errata Agency Certification 58 series products Effective 7/1/2009

ADI will no longer carry the Factory Mutual &gt;FM) approval Certification for the SB series of products. All other certifications for the SB series products will remain in place.

The decision to remove the FM approval Certification is an effort to control rising costs. Our decision to

remove the FM approval Certification is not a result of any changes to these products.

## The 5B Series User's Manual

## Copyright @ 1987

Analog Devices Inc.

One Technology Way P.O. B0x 9106 Norwood,Massachusetts02062-9106

Ali rights reserved. No part of this publication may be reproduced, stored in a retrieval system or transmited in any form by any means, electronic, mechanical photocopying, recoding, or otherwise, without the prior written permission of Analog Devices Inc.

## Printed in U.S.A.

Part # 98-1323301

## Revision Record

Publication#G1114-20-8/87

Revision 1.0,Released 8/87

Revision2.0,Released5/88

Revision 3.0,Released 2/90

## Table of Contents

| Chapter 1 - Introduction General Description..... | 1-1 |
| - | - |
| Applications | .1-1 |
| 5BSeries Modules | .1-2 |
| Chapter 2 - Module Specifications |  |
| Features ... | 2-1 |
| Module Description. | .2-1 |
| Performance ... | .2-1 |
| Evaluation and Test | .2-1 |
| Protection ..... | .2-1 |
| Physical Characteristics | .2-1 |
| Modules ...... | .2-3 |
| 5B30 and 5B31 Millivolt and Voltage Input Modules | 2-4 |
| 5B32 CurrentInputModule | .2-6 |
| 5B34 RTD Input Module ... | .2-8 |
| 5B37ThermocoupleInputModule | .2-10 |
| 5B38 Strain Gage Input Module | .2-12 |
| 5B39 Current Output Module | .2-14 |
| 5B45 and 5B46 Frequency Input Modules.... | .2-18 |
| 5B47LinearizedThermocoupleInputModule | .2-20 |
| AC1367SwitchInputModule | .2-22 |
| Chapter 3 - 5B Series Subsystem Solutions |  |
| 5B01 Backplane ... | 3-1 |
| Connector Pin Usage... | .3-1 |
| Grounding ..…. | ..3-3 |
| Fusing and Polarity Reversal | ..3-3 |
| Interchannel BridgeJumpers | ..3-3 |
| 5B02 Backplane .. | ..3-3 |
| Connector Pin Usage .. | .3-4 |
| Grounding ..... | .3-4 |
| AddressSelectionJumpers... | 3-6 |
| Fusing and Polarity Reversal | 3-6 |
| 5B01and5B02BackplaneSpecifications | .3-6 |
| 5B03and5B04Backplanes... | ..3-7 |
| 5B03and5B04BackplaneSpecifications | .3-7 |
| Power Requirements | .3-8 |
| Field Terminations | ...3-9 |
| Installation .... | 3-10 |
| InterfaceAccessories... | 3-11 |
| Chapter 4-SystemDesign Considerations |  |
| Physical Design Issues. | .4-1 |
| Process SideIssues | .4-3 |
| Field Terminations.. | .4-3 |
| AC1361ColdJunctionTemperatureSensor | .4-3 |
| Current ConversionResistor | .4-4 |
| Protection | 4-4 |
| Safety | .4-4 |
| Isolation | 4-4 |

## Table of Contents (cont.)

| SystemSideIssues. | 4-5 |
| - | - |
| Grounding.... | .4-5 |
| Using the Input Modules' Output Switch | .4-5 |
| Effects of the OutputSwitch | .4-5 |
| Using the Output Modules' Track-and-Hold | .4-5 |
| Miscellaneous Topics ..... | .4-5 |
| AC1360EvaluationSocket. | 4-5 |
| TwoLevels ofIsolationProtection | 4-6 |
| Use with Two Wire Transmitters | 4-6 |
| AppendixA-Accessories.. | A-1 |
| Appendix B - Drill Template | B-1 |
| Appendix C - 5B02 Jumper Configurations | C-1 |
| Appendix D -5B37 Transfer Function | D-1 |

Table

1.1

2.1

3.1

3.2

4.1

## List of Figures

| Flgure | Descrlptlon | Page |
| - | - | - |
| 1.1 | FunctionalBlockDiagramof aGeneral Measurementand Control Application Using the 5B Series ..... | 1-1 |
| 2.1 | 5BSeries Module Outline andPinDesignations | 2-2 |
| 2.2 | 5B30 and5B31FunctionalBlockDiagram | 2-4 |
| 2.3 | 5B32 Functional Block Diagram.... | 2-6 |
| 2.4 | 5B34 Functional Block Diagram..... | 2-8 |
| 2.5 | 5B37 Functional Block Diagram .... | 2-10 |
| 2.6 | 5B38Funnctional Block Diagram.... | 2-12 |
| 2.7 | 5B39 Functional Block Diagram... | 2-14 |
| 2.8 | 5B40 and 5B41 Functional Block Diagram | 2-16 |
| 2.9 | 5B45 and 5B46 Functional Block Diagram 1. | 2-18 |
| 2.10 | 5B47 Functional Block Diagram.... | 2-20 |
| 2.11 | AC1367 Functional Block Diagram...... | 2-22 |
| 3.1 | 5B01 Diagram ... | 3-1 |
| 3.2 | 5B01 Schematic ... | 3-2 |
| 3.3 | 5B01 System ConnectorPinout. | . 3-3 |
| 3.4 | 5B02 Diagram .... | 3-4 |
| 3.5 | 5B02 System Connector Pinout. | 3-5 |
| 3.6 | 5B02Schematic | 3-4 |
| 3.7 | Address Selection Pins - Default Jumpers... | 3-6 |
| 3.8 | 5B03 Wiring Diagram........ | 3-7 |
| 3.9 | 5B04 Wiring Diagram | 3-7 |
| 3.10 | Power Connection .. | 3-8 |
| 3.11 | Input Field Connections ... | .3.9 |
| 3.12 | 5B01and5B02BackplaneMountingDimensions | . 3-9 |
| 3.13 | AC1363Rack Mount Diagram... | . 3-9 |
| 3.14 | Rack Mount Assembly Drawing | 3-10 |
| 3.15 | AC1324Diagram...... | 3-10 |
| 4.1 | 5B Series Module Outline and Pin Designations | 4-2 |
| 4.2 | 5B01 Backplane Channel. | 4-1 |
| 4.3 | AC1361 Connection | 4-3 |
| 4.4 | AC1361 Outline... | 4-3 |
| 4.5 | AC1361 Test Circuit. | 4-4 |
| 4.6 | AC1362Outine. | 4-4 |
| 4.7 | AC1360. | 4-5 |
| 4.8 | DoubleIsolationProtection. | 4-6 |
| 4.9 | Current Loop Input from Loop-Powered Transmitter (2-Wire)... | 4-7 |
| 4.10 | Current Loop Input from Locally-Powered Source (or 3/4 wire Transmitter).... 4-7 |  |

## List of Tables

Description

Available5BSeriesModules..

5B Series Input Modules ...

Address Selection Jumpers....

Module Power Requirements......

AC1361Electrical Specifications...

Page

1-2

2-3

3-6

3-8

4-3

## 5B Series

## New Product Information

## Data Sheets for the following New

## 5B Series products are attached:

## 5B08/5B08-MUX

8-Channel Backplanes

5B35 4-Wire RTD input module

## 5B36

Potentiometer/Resistor input module

## 5B42

4-to-20 mA Process Current input module

Visit our new ANALOG DEVICES IOS Website @ http://www.analog.com/IOS

for...

- The Latest Data Sheets
- Technical Support (including answers to Frequently Asked Questions)
- Alternate Source Product Cross Reference
- Sales Offices - Addresses/Phone/Fax
- New 3-Year Warranty Statement
- and More!!!

<!-- image -->

## FEATURES

8-Channel,IndustryStandard 5B Series Compatibility

TwoBackplaneSelections

5B08:EightIndependentl/OChannels

5B08-MUX:EightI/OChannelsMultiplexedontoOneBus

Mixand Match5BSeriesI/OModuleCapability

Thermocouple, RTD, mV, V,Frequency, mA, Strain

Gage,Loop-Powered mA,Potentiometer, Slidewire

-25°℃ to +85°C Temperature Range

1500VrmsChan/Chan andInput/OutputIsolation

CE Approved EMC Directive In Heavy Industrial Applications

APPLICATIONS Front-End Data Acquisition Systems Process Control and Monitoring Product Test

## GENERALDESCRIPTION

The 5B08 and 5B08-MUX backplanes accept up to eight 5B Series input/output modules, providing direct screw terminal interfacing to sensors and transducers, as well as a 26-pin connectorIOinterfacetoa measurement andcontrol system (refer to Figures 2 and 3 for functional block diagrams). Model 5B08backplaneIOsignals areindependently available,while Model 5B08-MUX IO signals are controlled via an on-board multiplexer providing a busfor input signals and a separate bus for output signals. 5B Series modules can be mixed or matched andmaybechangedwithoutdisturbingfieldwiring.Each channel has a cold junction temperature sensor (Model AC1361) t0 accommodate thermocouplemodules(5B37or5B47).Both backplanes require an external +5 V dc regulated power supply. Reverse power supply protection is provided as well as a replaceable 4-ampere fuse and a power ON green LED indicator.

## SBO8SYSTEMCONNECTORS

Signal connections between the5B08and the associated measurementand control system aremadewithtwoidentical 26-pin connectors (P1 and P2), similar to the 16-channel model 5B01 backplane.Reference to these connectors is electrically identicalandmaybeusefulif a5B08isusedforboth analog separate input or output connectors.Figure1illustrates thepin assignmentsforPlandP2.

InformationfurnishedbyAnalogDevicesisbelievedtobeaccurateand reliable.However,noresponsibilityisassumedbyAnalogDevicesforits whichmayresultfromitsuse.Nolicenseis grantedbyimplication or otherwiseunderanypatentorpatentrightsofAnalogDevices.

## 5B Series 8-Channel Backplanes

5B08/5B08-MUX

<!-- image -->

Figure1.5B08SystemConnectorPinout

<!-- image -->

## 5B08/5B08-MUX-SPECIFICATI0NS (typical @ +25°℃ and +5 V dc unloss otherwise noted)

| Model | 5B08 | 5B08-MUX | 5B08-MUX | 5B08-MUX | 5B08-MUX |
| - | - | - | - | - | - |
| CHANNELS | 8 | ★ | ★ | ★ | ★ |
| DIMENSION-WITH5BSERIESMODULES | 3.5"x10.0"×3.2" (88.9mmx254.0 mmx81.3mm) | ★ ★ | ★ ★ | ★ ★ | ★ ★ |
| WEIGHT | 7 oz (200 g) | ￥ | ￥ | ￥ | ￥ |
| MOUNTINGSTANDOFFS | 5 | ★ | ★ | ★ | ★ |
| COLDJUNCTIONTEMPERATURESENSORS Provided On Backplane) Accuracy @ +25°℃ Over +5°℃ t0 +45°C | 8,ModelAC1361 ±0.25°C(±0.75°Cmax) ±0.5°C(±0.0125C/°C) | ★ ★ ★ | ★ ★ ★ | ★ ★ ★ | ★ ★ ★ |
| SYSTEM CONNECTOR 26-Pin Male Mating ADDRESSSELECTIONINPUTS Max Logic “0" |  |  |  |  |  |
|  | Amp 746290-6 | ★ | ★ | ★ | ★ |
| Min Logic“1" Max Logic “1" | N/A N/A N/A | +0.8V +2.0V +7.0 V | +0.8V +2.0V +7.0 V | +0.8V +2.0V +7.0 V | +0.8V +2.0V +7.0 V |
| POWERSUPPLY Voltage: Operating Voltage: Max Safe Limit-With Modules Current-Without Modules | +5 V dc ± 5% +6.0 V dc max 13 mA 4 Ampere | ★ 40mA | ★ 40mA | ★ 40mA | ★ 40mA |
| TEMPERATURERANGE Rated Performance | Littelfuse Type 252004 |  |  |  |  |
|  | -40°℃to+85℃ |  |  |  |  |
| Storage |  |  |  |  |  |
| Relative Humidity | 0 to 95%@ +60°C Noncondensing |  |  |  |  |
|  | -25°Cto+85°℃ |  |  |  |  |
| Fuse (F1) |  |  |  |  |  |

Specifications subject to changewithoutnotice.

Figure2.5B08FunctionalBlockDiagram

<!-- image -->

Figure3.5B08-MUXFunctionalBlockDiagram

<!-- image -->

The I/O connectors provide a signal path for each channel and, in addition, a number of grounding pins are available to provide interchannel shield conductors in the ribbon cable. In some cases, discussed below, the ground conductors will not provide an accurate signal reference, so a SENSE pin is also provided in the connectors. Several jumper and component options on the 5B08 provide optimum ground connections for various applications..

## SB08OUTPUTCHANNELSELECTION

To configure Model 5B08 I/O for different system needs, onboard jumpers are provided. A family of eight 3-pin jumpers, J8 through J15, allows the user to assign the 5B08 I/O to either the upper eight VO pins (CH0, CH1, CH2, CH3, CH4, CH5, CH6, CH7) or to the lower eight I/O pins (CH8, CH9, CH10, CH11, CH12, CH13, CH14, CH15). This capability allows two 8-channel 5B08 backplanes to be used in a 16-channel configuration, with all I/O assigned to the 16 unique IO pins, CHO-CH15. Table I illustrates the channel assignments for each of the eight jumpers, J8 through J15.

Table I. 5B08 Output Channel Assignments

| Jumper | Jumper Position | Connects | To V/I Channel |
| - | - | - | - |
| J8 | LO HI | Channel 0 | 0 8 |
| J9 | LO HI | Channei 1 | 1 9 |
| J10 | LO HI | Channel 2 | 2 10 |
| J11 | LO HI | Channel 3 | 3 11 |
| J12 | LO IH | Channel 4 | 4 12 |
| J13 | LO HI | Channel 5 | 5 13 |
| J14 | LO HI | Channel 6 | 6 14 |
| J15 | LO HI | Channel 7 | 7 15 |

## 5B08INTERCHANNELJUMPERS

The 5B08 offers the user the ability to easily connect the voltage output of any 5B Series input module directly to the voltage input of an adjacent output module (e.g., Model 5B39) by placing a jumper over two pins (J1, J2, J3, J4, J5, J6 or J7). This feature can be used toprovide an isolated current output from an isolated input module. This results in both isolated voltage andisolated currentoutputsfrom a single sensor input signal. A kit of ten jumpers is available as Model ACl344.

## 5B08/5B08-MUX

Table II shows the channel assignmenrs when Jumpers J1-J7 are used.Additional configuration flexibility is provided when the output jumper selections J8-J15) are combined with the inter-channel jumper selections (J1-J7). Table M provides the resulting signal assignments for each of the various jumper selections.

Table I1. 5B08 Interchannel Jumpers

| Jumper | Connects |
| - | - |
| J1 J2 J3 J4 J5 J6 J7 | Channel 0 Vour to Channel 1 VN Channel 1 Vour to Channel 2 VN Channel 2 Vour to Channel 3 VN Channel 3 Vour to Channel 4 VN Channel 4 Vour to Channel 5 VN Channel 5 Vour to Channel 6 VIN Channel 6 Vour to Channel 7 VIN |

Table IIl. 5Bo8 Channel Assignments Using Output and Interchannel Jumpers

| Jumper Closed | Output Channel Jumper Setting | Output Channel Jumper Setting | Connects | Connects V/I Channels |
| - | - | - | - | - |
| J1 | J8 LO J8HI J8 LO | J9 LO J9 LO IH 6[ | Channel 0 to Channel 1 | 0 to 1 8 to 1 0 to9 |
| J2 | J8 HI J9 LO IH 6[ J9 LO IH 6f | IH 6f J10 LO J10LO J10HI J10HI | Channel 1 to Channei 2 | 8 to 9 1to2 9to2 1 to 10 9 to 10 |
| J3 | J10LO J10HI J10LO J10HI | J11 LO J11HI J11HI | Channel 2 to | 2 to3 10 to3 2 to11 10to11 |
| J4 | J11LO J11HI J11 LO | J11 LO | Channel 3 |  |
|  | J11HI | J12 LO J12LO J12HI J12HI | Channel 3 to Channel 4 | 3 to 4 11to4 3 to12 11 to12 |
| J5 | J12LO J12HI | J13LO J13LO | Channel 4 to | 4to5 12to5 4 to 13 |
|  | J12LO J12HI | J13HI J13HI | Channel5 | 12 to 13 |
| J6 | J13HI J13LO J13HI J13LO | J14 LO J14LO J14HI J14HI | Channel5 to Channel 6 | 5 to6 13to6 5 to14 13 to14 |
|  | J14HI J14LO | J15 LO J15 LO | Channel 6 to | 6 to 7 14 to 7 |
| J7 |  |  |  |  |
|  |  |  |  | 6 to 15 |
|  | J14HI J14LO | J15HI | Channel 7 |  |
|  |  | J15HI |  |  |
|  |  |  |  | 14 to 15 |

## 5B08/5B08-MUX

## SBO8GROUNDJUMPERS

Model 5B08 is supplied with three grounding jumpers: W1, W3 and W4. These three jumpers are installed at the factory, but can be changed to accommodate user system configuration needs.

Jumper W1 connects the P1 and P2 shield pins Pins 3,6,9,12, 15,18,21 and 24) to the5B08 IO common (backplane measurement ground). This will usually be the primary ground connectionbetweenthe5B08backplane andthemeasurement system. Thisconnectionisrequiredifoutputmodulesareusedon the5Bo8.It is alsorequired if there is nohigh impedance sense input(input LOof a differential or pseudo-differential system)available on the measurement system.

JumperW3 connects the sense input,if available onPin 25,t0 the5B08I/O common, so it canbe read directly.W3canbe left in place at all times.

JumperW4connectsthe5B08I/Ocommontothe+5Vpower common. A connection between power common and I/O common isimportantfor the5BSeriesmodulestofunction properly; however, if this connection is made elsewhere in your system (the best place is usually near the A/D or D/A converters),W4 should be cut since a ground loop could result.

## SB08ADDITIONALINFORMATION

See the"5B08/5B08-MUX"sections of this data sheet for additionalinformationonModel5B08.

## SB08-MUXDESCRIPTION

The 5B08-MUX incorporates input and output buses that take advantageoftheinternal seriesoutputswitchesinthe5BSeries input modules as well as the track-and-hold circuit in the output modules.Designers integrating the 5B08-MUX into a measurement and control system do not need external multiplexers and can use a single digital-to-analog converter toservenumerous outputchannels.Refer toFigure3for afuncuional blockdiagram and Figure 6 for a schematic diagram of model 5B08-MIUX. Digital outputs from the host data acquisition system are used to address the5BSeriesmodules and designate inputs and outputs. Only one analog input, one analog output and a number of digital outputs are required to address up to 64 analog input/ outputchannelsusingeight5B08-MUXbackplanes.

## MODEL5B08-MUXSYSTEMCONNECTOR

Signal connectionsbetween the5B08-MUXand theassociated measurement or control system are made at P1, a 26-pin connector.Thepinoutof P1 is showninFigure 4.

One signal path is provided for inputs and one for outputs. Inputandoutputmodulesareindependentlyaddressedbytwo sets of six address pins and an enable pin.In addition, a number of grounded pins are present in the connector pinout to provide shieldconductorsintheribbon cable.Insomecases,discussed below,thegroundconductorswillnotprovideanaccurate signal reference, so a SENSE pin (SNS LO) is also provided in the pinout.Several jumper and component optionsin the backplane provide optimum ground connections for various circumstances.

Figure4.5B08-MUXSystemConnectorPinout

<!-- image -->

## SB08-MUXGROUNDJUMPERS

Model5B08-MUXis suppliedwith threegrounding jumpers: W1, W2 and W4. These three jumpers are instailed at the factory, but can be changed to accommodate user system configurationneeds.

JumperW1 connects the P1 shield pins (Pins 2,5 and 6) to the 5B08-MUX backplane common (backplane measurement ground). This will usually be the'primary ground connection betweenthe5B08-MUXbackplane and themeasurement system. This connection is required if output modules are used on the 5B08-MUX. It is also required if there is no high impedance senseinput(inputLOofadifferential orpseudo-differential system) available on the measurement system.

JumperW2connects thesenseinputfromthemeasurement system,if available onPin 4,to the5B08-MUXbackplane common,so it can be read directly.W2 can be left in place at all times.

JumperW4connects the5B08-MUXbackplane commontothe +5Vpower common.Aconnectionbetweenpower common and I/O common is important for the 5B Series modules to functionproperly;however,if thisconnectionismadeelsewhere in your system (the best place is usually near the A/D or D/A converters),W4 should be cut since aground loop couldresult.

## SB08-MUX ADDRESS JUMPERS

5B08-MUX backplane can hold eight5B Series modules in any combination of inputs or outputs. Address decoders on the backplane determine which module is read (input type)or driven (output type). Separate decoders are provided for inputs and outputs. To permit system expansion, up to eight 5B08-MUX backplanes can be daisy-chained on the system I/Oribbon cable for a total of 64 channels. Jumpers on each backplane (labeled J1-J9 and J10-J18) determine the block of eight addresses assigned to each backplane. Input (read) and cases, Jumpers J1-J9 control inputs and J10-J18 control outputs.Independent addressing might beused,for example,to update output modules without interrupting the monitoring of input modules.

Table IV.5B08-MUX Address Jumpers

| Input Jumper | ndino Jumper | Address Range |
| - | - | - |
| J2 | J11 | 56-63 |
| J3 | J12 | 48-55 |
| J4 | J13 | 40-47 |
| J5 | J14 | 32-39 |
| J6 | J15 | 24-31 |
| J7 | J16 | 16-23 |
| J8 | J17 | 8-15 |
| J9 | J18 | 0-7 |

## SB08-MUX FACTORY JUMPER SETTINGS

positions J1 and J10. This sets up the 5B08-MUX backplane as a stand-alone 8-channel system.Moving the jumpers to any other position in thetwoblocks of jumpers enables decoding of the full six address bits; the exact position of the jumper determines addresspositionfor the5B08-MUXbackplane as shown in Table IV. To use multiple 5B08-MUX backplanes in this manner, connect the corresponding I/O connector pins of each backplane in parallel. Model CAB-01 cable is a ribbon cable with three 26-pin connectors designed for this purpose.

## SB08/5B08-MUXFUSINGANDPOLARITYREVERSAL

Since reversing the polarity of the +5 V dc power source could destroyinstalledmodules,the5B08/5B08-MUXincorporate polarity reversal protection intheform of a shunt diode.A 4-ampere socketed fusewill openby the diode current if the supply is reversed.If the fuse is open, replacement with the proper type (Littelfuse Type 252 004) is essential.

## 5B08/5B08-MUX

## SB08/5B08-MUXGROUNDSTUDS

The5B Series modules meet transient voltage protection standardANSIIEEEC37.90.1-1989.

The5B Seriesmodules can prevent damage to the connected field I/O lines at the same time. However, proper grounding of the backplane is essential to ensure full protection since, in such cases, currents on the order of an ampere, with rise times on the order of one microsecond, must be delivered to ground. Both the resistance and the inductance of the ground path are critical. In applications where hazards of this magnitude exist, the large (#10-32)ground stud providedateach end of the5B08backplane (at one end of the 5B08-MUX backplane) should be connectedtosystemgroundby theshortestpracticallength of largediameterwire.

Thesurge withstand capability canbetestedwith notless than fifty2.5kVbursts per second.A test duration of two seconds is widely accepted.A rise time of 20kV/μus is specified and each mcdule could see a surge current on the order of 1 ampere.

When a safetyground is used,theconnection of backplane measurement ground to system measurement ground via the shieldwires in the ribbon cable couldresult in agroundloop.If the application involves only input modules and a sense input is used on the measurement system, W1 should be cut to prevent a ground Joop.

## SB08/5B08-MUXCAUTION

W1 is required if output modules are used or there is no high impedance sense input on themeasurement system.Inthese cases, the best defense against ground loop errors is to minimize thedistancebetweenthebackplaneandtheassociatedsystem and to route any large currents carefully to minimize ground differences.

## SB08/SB08-MUXINPUTFIELDCONNECTIONS

All field sensor and transducer connections to the 5Bo8 and 5B08-MUX are madeto4-screw terminal connectors associated with each channel.Figure7illustratesthe specificfieldconnectionsfor eachofthevarious5BSeriesmodules.

## SBSERIESMODULES

The5BSeriesprovides a selectionof over14moduletypes, covering sensors signals such as mV, V, thermocouple, potentiometer, RTD,mA,frequency and strain.Both standard input/ output ranges are available as well as custom ranges. The 5BCustom program diskerte, a Windows-based program, is availablefromAnalogDevicestoassist theuserbothin selecting a standard module range and/or verifying if a customrange is available.Additionally, a 5B Series User manual is available t0 provide detailed specifications on all 5B Series modules and application information in usingboth modules andbackplanes.

## 5B08/5B08-MUX

Figure5.5B08SchematicDiagram

<!-- image -->

2

## 5B08/5B08-MUX

Figure6.5B08-MUXSchematicDiagram

<!-- image -->

## 5B08/5B08-MUX

Figure7.FieldInputConnections

<!-- image -->

## OUTLINEDIMENSIONS

Dimensions shownininches and (mm).

<!-- image -->

<!-- image -->

## FEATURES

Accepts a Variety of RTD Types 100Ω Platinum, 10Ω Copper,120Ω Nickel Linearizes RTD Signal 1500 V rms Input/Output and input/Power isolation 250VrmsOutput/Powerlsolation 240 V rms Field Wiring Protection 4-WireLead Resistance Compensation 190 dB CMRR 116dBNMR@60Hz,108dB@50Hz Low Drift: Input Offset ±0.01°c/℃ Gain ±30 ppm/℃ Low Output Noise: 0.3 mV p-p @ 100 kHz BW 6mVp·p@5MHzBW LowPower Consumption:+5 V dc @ 15 mA ANSl/1EEEC37.90.1-1989TransientProtection

CSA, CE Approvals

## GENERALDESCRIPTION

Model5B35converts the inputfrom a widevarietyof RTD types to a linearized, high accuracy output of 0 V to +5 V. The module provides transformer isolation,RTD excitation.RTD lead-resistance compensation,signal filtering and input protectionagainst linevoltage connection.Aseriesoutput switch eliminatestheneedforexternal multiplexing.Theindustry standard 5B Series encapsulated plug-in modular package is compatiblewithall5Bbackplanes.Modules arepoweredby +5 V dc. ±5%.

proprietary techniqueforlinear,stableperformance.A demodulatorontheoutputsideofthesignaltransformerrecoversthe rate, low impedance,low noise output.

True three-port isolation includes common-mode voltage of: 1500 V rms between input and output, and between input and power; 250 V rms between output and power.

ThemodulesprovideRTDexcitationfromaprecisioncurrent source.Alow drift.chopper stabilized,differential amplifier designallowsfor theuse ofvery lowRTDexcitation currents to minimize accuracylossesfrom self-heatingoftheRTD.Thelow inputoffset driftof±0.01°C/°Candgain driftof±30ppm/C assure thataccuracyis maintainedoverawide operatingtemperaturerange.

InformationfurnishedbyAnalogDevicesisbelievedtobeaccurateand reliable.However.noresponsibilityisassumedbyAnalogDevicesfor its use.norforanyinfringementsofpatentsorotherrightsofthirdparties whichmayresultfromitsuse.Nolicenseisgrantedbyimplicationor otherwiseunderanypatent orpatent rightsofAnalogDevices.

## Linearized 4-Wire RTD Input Module

MODEL 5B35

## FUNCTIONAL BLOCK DIAGRAM

NC=NOCONNECT

<!-- image -->

Thefour-wire configuration of the5B35supplies theRTD excitation current through twoleads that arenot the signal input leads.Because there is no excitation current in the signal input leads,thelead lengths or resistances have no effect on the RTD measurement.

Anoptimizedfive-poleButterworthfilter(with4Hzbandwidth) provides 116 dB of normal-mode rejection at 60 Hz and 108 dB at 50 Hz. Output noise is an exceptionally low 0.3 mV p-p at 100 kHz bandwidth and 6 mV p-p at 5 MHz bandwidth.

Theinput circuit is protected against accidental application of voltages, such as an ac power line, up to 240 V rms continuous.

Aseriesoutput switch isincluded toeliminate theneed for external multiplexing in many applications. This switch has a lowoutputresistance andiscontrolledby anactive-lowenable input.When the output switch is not used.ground the enable input toI/Ocommonto turn on theswitch.

## MODEL 5B35-SPECIFICATI0NS (typical @ +25°C and Vs = +5 V dc)

| Model | 5B35 | Table I.Standard ModelInput/Output |  |  |  |
| - | - | - | - | - | - |
| INPUT |  | Ranges* |  |  |  |
| Standard Ranges | See Table I | Model Input Range | Accuracy | Accuracy | Accuracy |
| Custom Range Limits 100QPt | (See Table II for More Information) -200°℃t0+850℃ | 100ΩPlatinum.α=0.00385* |  |  |  |
| 120QNi | -80°℃to+320°℃ | 5B35-01 -100°Cto+100°C | ±0.26℃ | ±0.26℃ | ±0.26℃ |
| 10ΩCu | -100°℃to+260°℃ | (-148°Ft0 +212°F) | ±0.13°℃ | ±0.13°℃ | ±0.13°℃ |
| Impedance Normal (Power On) | >1000MΩ 200 kΩ 200kQ | 5B35-02 0°℃to+100℃ (+32°Ft0+212°F) |  |  |  |
| Power Off Overload |  | 5B35-03 O.002+00 (+32°F to +392°F) | ±0.26°℃ | ±0.26°℃ | ±0.26°℃ |
| Normal-Mode Rejection (NMR) Protection | 116dB (60 Hz):108 dB (50 Hz) | 5B35-04 O.009+ 01 O0 | ±0.78°℃ | ±0.78°℃ | ±0.78°℃ |
| Continuous Transient | 240Vrms max ANSI/IEEEC37.90.1-1989 | (+32°Ft0+1112°F) 5B35-05 -100°Cto+200°℃ | ±0.60°℃ | ±0.60°℃ | ±0.60°℃ |
| SENSOREXCITATIONCURRENT 100ΩPt,120Ω Ni 10ΩCu | 0.25mA 1.0 mA | (-148°Ft0+392°F) 10 Ω Copper.α = 0.004274 5B35-C-01 0°C to +120C | ±0.23℃ | ±0.23℃ | ±0.23℃ |
| LEADRESISTANCEEFFECT 100 Ω Pt. 120 Ω Ni 10ΩCu COMMON-MODE VOLTAGE (CMV) Input-to-Output.Continuous | ±0.00001°C/Q ±0.0001°C/Q | (10Ωat0°C) (+32°Ft0 +248°F) 5B35-C-02 O.021+ 01 0 | ±0.23℃ | ±0.23℃ | ±0.23℃ |
| Input-to-Power, Continuous Power-to-Output. Continuous' COMMON-MODEREJECTION(CMR).50/60Hz² ACCURACY Initial @+25°℃3 Conformity Error | 1500 V rms. max 1500 V rms.max 250V rms. max 190dB | (10Ωat+25°C) (+32°Ft0+248°F) 120ΩNickel,α=0.00672 5B35-N-01 0°℃ to +300C ±0.40°℃ |  |  |  |
| Stability vs. Temperature (-40°C to +85°C) Input Offset Output Offset Gain | See Table I ±0.05% Span ±0.01°C/°C ±20 μV/℃ ±30 ppm of Reading/C | (+32°Ft0+572°F) *Standard output range for all mode!s is O V to +5V.Custom input/output ranges are available. includingversionsforthe1ooQPlatinum(α= 0.003916) RTD.See Table II. |  |  |  |
| OUTPUT Range Resistance | 0Vto+5V | Information |  |  |  |
|  | 25Ω | Table II.Custom Model OrderingGuide OrderModcl:5B35-CUSTOM*plus CustomerSpccified |  |  |  |
| Bandwidth Step Response Time (10% to 90% range) Noise | 4Hz | Customer Specified Information: SensorType Input Range |  |  |  |
|  | 100ms | Avaliabie | Output Range Low High | Output Range Low High | Output Range Low High |
| Input. 0.1 Hz to 10 Hz Output.100kHzBandwidth Output.1MHzBandwidth | 0.2μVrms 100μV rms 0.3 mV p-p 1.5 mV p-p | Low High Sensor Types Limit Limit 100ΩPtα=0.00385 -200°℃ +850°℃ -200°C +850°℃ Consult Factory | Limit Limit ov +5V ov +5 V ov | Limit Limit ov +5V ov +5 V ov | Limit Limit ov +5V ov +5 V ov |
| Output.5 MHz Bandwidth Protection Current Limit | 6mVp-p | 100ΩPtα=0.003916 120 Ω Ni α = 0.00672 10ΩCuα=0.004274 ConsultFactory | 0v +5V +5V | 0v +5V +5V | 0v +5V +5V |
|  | ±9mA | *For coppcr(Cu)RTD sensor inputs.order 5B35-C-CUSTOM. |  |  |  |
| EnableTime(C Load=0pFto2000pF) Enable Control | Continuous Short to Ground 6 μs to ±1 mV of VouT | For nickel (Ni) RTD sensor inputs.order 5B35.N.CUSTOM. | +0.8 V | +0.8 V | +0.8 V |
| POWERSUPPLY Voltage.Rated Performance Current Sensitivity (100 QPt. 120 Q Ni. 10 Q Cu) | +2.4 V +100 V 0.5 μA +5 V dc± 5% |  |  |  |  |
| WEICHT ENVIRONMENTAL | 70 grams |  |  |  |  |
| Storage Temperature Relative Humidity | -40°Cto+85°℃ -40°Cto+85°℃ |  |  |  |  |
| RFI Susceptibility |  |  |  |  |  |
|  | 0% to 93% @ +40C. Noncondensing |  |  |  |  |
| Max Logic “1" Input Current "O.""1" | 2.275"×2.325"×0.595" (57.8mm x59.1 mm x15.1 mm) |  |  |  |  |
|  | 15mA ±0.2°C/V |  |  |  |  |
| Max Logic "0" Min Logic "1" |  |  |  |  |  |
| CASE SIZE, Maximum |  |  |  |  |  |
| TemperatureRange.RatedPerformance |  |  |  |  |  |
| ±0.5%SpanError@400MHz.5W.3 |  |  |  |  |  |

NOTES

5BScrics backplanc.

3Includes thecombined effects ofrepcatability.hysteresis and conformity.

2CMRforModcl5B35-04ss180 dB

Specifications subjct to changewithoul notice.

<!-- image -->

## FEATURES

Accepts Potentiometers up to 10,000 High Level 0V to+5V Output 1500 V rms Input/Output and Input/Power Isolation 250 V rms Output/Power Isolation 240 V rms Field Wiring Protection 170 dBCMRR 116dBNMR@60Hz,108dB@50Hz Low Gain Drift:±30 ppm/C Low Output Noise: 0.3 mV p-p @ 100 kHz BW LowPower Consumption:+5V dc@ 15 mA 6 mV p-p @ 5 MHz BW ANSl/IEEEC37.90.1-1989TransientProtection

CSA, CE Approvals

## GENERALDESCRIPTION

Model5B36convertstheinputfromavarietyofpotentiometers and variable resistors to a high level output of 0 V to +5 V. The module provides transformer isolation, potentiometer excitation, sigmal filtering and input protection against line voltage connection. The series ourput switch eliminates the need for external multiplexing.Theindustry standard 5B Series encapsulated plug-in modularpackageiscompatiblewith all5Bbackplanes. Modules are powered by +5 V dc, ± 5%.

Signal isolation is provided by transformer coupling using a proprietarytechniqueforlinear,stableperformance.A demodulatorontheoutputsideofthesignaltransformerrecoversthe input signal, which is filtered and buffered to provide an accurate, low impedance, low noise ourput.

True three-port isolation includes common-mode voltage of: 1500 V rms between input and output, and between input and power;250Vrmsbetweenoutput andpower.

Themodulesprovidepotentiometerexcitationfrom aprecision current source.A low drift,chopper stabilized,differential amplifier design allows for theuse ofvery low excitation currents tominimize accuracylossesfromself-heatingof thepotentiometer.The lowgain drift of±30ppm/°Candlow offset drift assure that accuracy is maintained over a wide operating temperature range.

The 5B36 supplies equal excitation currents to three-wire potentiometers to cancel theeffects of leadresistance.

An optimized five-poleButterworth filter(with 4 Hzbandwidth) provides 116 dB of normal-mode rejection at60Hz and108 dB

## Potentiometer Input Module

## MODEL 5B36

## FUNCTIONAL BLOCK DIAGRAM

NC=NOCONNECT

<!-- image -->

at 50 Hz. Output noise is an exceptionally low 0.3 mV p-p at 100 kHz bandwidth and 6 mV p-p at 5 MHz bandwidth.

Theinput circuit isprotected against accidental application of voltages, such as an ac power line, up to 240 V rms continuous.

Aseries output switch is included toeliminatethe needfor external multiplexing in many applications. This switch has a lowoutputresistance and is controlledby anactive-low enable input.When the output switch is not used,ground the enable input to I/O common to tum on the switch.

## MODEL 5B36-SPECIFICATI0NS (typical @ +25°℃ and Vs = +5 V dc)

| Model | 5B36 |
| - | - |
| INPUT |  |
| Standard Ranges | See Table I |
| Custom Range Limits | See TableII |
| Impedance |  |
| Normal (Power On) | >1000MΩ |
| PowerOff | 200 kQ |
| Overload | 200 kQ |
| Normal ModeRejection (NMR) | 116 dB (60 Hz);108 dB (50 Hz) |
| Protection |  |
| Continuous | 240Vrms max |
| Transient SENSOREXCITATIONCURRENT | ANSI/IEEEC37.90.1-1989 |
| 100 Ω,500 Ω,1 kQSensors | 0.25mA |
| 10kQSensor | 0.1 mA |
| LEADRESISTANCEEFFECT |  |
| 100 Ω, 500 Ω,1 kQ Sensors | ±0.005Q/Ω |
| 10kQSensor | ±0.01Q/Q |
| COMMON-MODE VOLTAGE (CMV) |  |
| Input-to-Output, Continuous | 1500Vrms,max |
| Input-to-Power,Continuous | 1500Vrms,max |
| Power-to-Output, Continuous | 250V rms, max |
| COMMON-MODEREJECTION(CMR)50Hz/60Hz | 170dB |
| ACCURACY |  |
| Initial @ +25?C2 | ±0.08% Span |
| Stability vs.Temperature (-40°C to +85°C) |  |
| Input Offset 100Q,500Ω,1kQ Sensors | ±0.004 Ω/C |
| 10 kQ Sensor | ±0.010 ΩC |
| Output Offset |  |
| Gain | ±20μV/C ±30 ppm of Reading/°C |
| OUTPUT |  |
| Range | 0Vto +5V |
| Resistance | 25Q |
| Bandwidth,-3 dB | 4Hz |
| Noise | 100ms |
| Input, 0.1 Hz to 10 Hz | 0.2 μV mms RTI |
| Output, 100 kHz Bandwidth | 100μVrms |
| Step Response Time (10% to 90% Range) | 0.3 mV p-p |
| Output, 1 MHz Bandwidth Output, 5 MHz Bandwidth | 1.5 mV p-p 6 mV p-p |
| Protection | Continuous Short to Ground |
|  | ±9 mA |
| Current Limit | 6 μs to ±1 mV of VouT |
| Enable Time (C Load = 0 pF to 2000 pF) Enable Control Max Logic “0" | +0.8V +2.4V |
| Input Current “0,""1” |  |
|  | +5Vdc±5% |
| Min Logic “1" | 0.5 μA |
| Max Logic “1" | +100V |
| POWERSUPPLY |  |
| Voltage,Rated Performance |  |
| Current | 15 mA |
| Sensitivity | ±2 μV/% RTI |
| CASE SIZE,Maximum | 2.275"×2.325"×0.595" (57.8mm×59.1mm×15.1mm) |
| WEIGHT | 70 grams |
| ENVIRONMENTAL |  |
| Temperature Range,Rated Performance | -40°℃to+85°C |
| Storage Temperarure Relative. Humidity | -40°℃to+85°℃ 0% to 93% @ +40°C, Noncondensing |
| RFI Susceptibility | ±0.5%SpanError@400MHz,5W,3' |

## NOTES

²Includes the combinedeffects of repeatability,hysteresis andnonlinearity. 'Referenced to input.

Theuser'sboardlayoutmust separatePowerGroundfromI/OCommon andwhen the5B36outputswitchisnot used,ground the enable input to1/O Common.Power-to-Output CMV is not available when the 5B36isinstalled on a5BSeries backplane.

Specifications subject to change withour notice.

Table I. Standard Model InputOutput Ranges*

Model Input Range

5B36-01

5B36-02

5B36-03

5B36-04

0Ωto500Ω

Output Range

0Vto+5V

0Ωto100Ω

0 Ωto 1 kQ

0Ωto 10 kQ

NOTE

0Vto+5V

0Vto+5V

0Vto +5V

*Custom input/output ranges are available.See Table II.

## Table II. Custom Model Ordering Guide

OrderModel:5B36-CUSTOM

Plus Customer Specified Information

Zero Suppression

Input Range

(= Low); specify

Maximum

Minimum

High; specify

Maximum

Minimum

Output Range

Low; fixed

High; specify

0Q

150Q

s+

10kΩ+ZeroSuppression

ov

+5Vmax

Examples:

Specify 0Ω to 25Ω Input Range

Smallest InputRange withNoZeroSuppression

SmallestInputRangewithHighestZeroSuppression

Largest Input Range with No Zero Suppression

Specify 150 Ω to 175 Ω Input Range

Specify 0Q to 10 kQ Input Range

Specify 150 Ω to 10.150 kΩ Input Range

LargestInputRangewithHighestZeroSuppression

<!-- image -->

## FEATURES

Accepts 4-to-20 mA Process Current Input Signal Provides Isolation and Regulated 20 V DC Loop .Power for Nonisolated 2-WireTransmitters +1Vto+5Vor+2Vto+10V0utput 1500 V rms Input/Output and Input/Power Isolation 250Vrms Output/PowerIsolation 140 dB Common-Mode Rejection 100 Hz Signal Bandwidth Accuracy: ±0.05% Linearity: ±0.01% 240V rms Field Wiring Protection Protected Internal Current Sense Resistor ANSl/lEEE C37.90.1-1989 Transient Protection CSA, CE Approvais

## GENERALDESCRIPTION

Model5B42interfaceswith2-wiretransmitters toconverttheir +1 V to +5 V or +2 V to +10 V. The module provides 1500 V isolation with 140 dB CMR, 20 V regulated loop power (at a 4-to-20 mA loop current). signal filtering, and input protection against accidental line voltage connection. The industry standard 5B Series encapsulated plug-in modular package is compatible with all 5B backplanes. Modules are powered by +5 V dc, ±5%.

## Process Current Input Module

## MODEL 5B42

True three-port isolation includes common-mode voltage of: 1500 V rms between input and output, and between input and power; 250 V rms between output and power.

Accurateperformance ismaintainedover awide40°C to +85°C operating temperature range. The 5B42's low drift design achieves an output offset drift of only ±5 μV/C and gain driftof±25ppm/C

The5B42offerssignificantadvantagesoversignalconditionersthatrequireanexternal currentsenseresistor.Anexternal resistorisnotprotectedfromaccidentalconnectiontoacline voltages,anditserrortolerancemustbeaddedtotheconditioner's specified errors.

The5B42istrimmed and specified includingitsinternal25Q current-sense input resistor. The 5B42 signal input, loop supply and thesenseresistor are allprotected against accidental application of voltages,such as an acpower line,up to 240Vrms continuous.There is no need to instali an externalresistor on thebackplane，butifoneisinstalled.ithasnoeffectonthe 5B42performance.

The module has a-3 dB bandwidth of 100 Hz,an optimized 5-polesignalfilterwithlowovershootandexceptionaloutput

Signalisolationisprovidedbytransformer couplingusingaproprietary techniqueforlinear,stableperformance.Ademodulator on theoutputsideof thesignaltransformerrecoverstheinput signal,which is filtered and buffered to provide an accurate,low impedance,low noise output.

The5B42logic-controlledseriesoutputswitcheliminates the need for external multiplexing in many applications. This low outputresistanceswitchis controlledbyan activelowenable input.When the output switchisnot used,ground the enable inputtoI/Ocommon to turnontheswitch.

## FUNCTIONALBLOCKDIAGRAM

<!-- image -->

InformationfurnishedbyAnalogDevicesisbelievedtobeaccurateand reliable.However,noresponsibilityisassumedbyAnalogDevicesforits use,norforanyinfringementsofpatentsorotherrightsofthirdparties otherwiseunderanypatent orpatent rightsofAnalogDevices.

## MODEL 5B42-SPECIFICATI0NS (typical @ +25°℃ and Vs = +5 V dc)

| Model | 5B42 |
| - | - |
| INPUT |  |
| Standard Ranges | 4 mAto20mA(See Table I) |
| Custom Range Limits | 0 mA to 20 mA (See Table II) |
| Input Resistor' | 25Ω |
| Loop Supply Voltage | 20 V@ 4mA to20 mA |
| Normal-Mode Rejection (NMR) |  |
| -3 dB @ 100 Hz | 90 dB Per Decade Above 100 Hz |
| Input/Excitation/SenseResistorProtection Continuous | 240 V rms max |
| Transient | ANSI/IEEEC37.90.1-1989 |
| COMMON-MODEVOLTAGE (CMV) |  |
| Input-to-Output, Continuous | 1500 V rms. max |
| Input-to-Power,Continuous | 1500 V rms, max |
| Power-to-Output,Continuous² | 250V rms.max |
| COMMON-MODEREJECTION(CMR)50Hz/60Hz3 | 140 dB |
| ACCURACY |  |
| Initial @ +25°C | ±0.05% Span ±4 μA RTI5 |
| Nonlinearity | ±0.01% Span |
| Stability vs. Temperature (-40°C to +85°C) | ±0.5 μV/C |
| Input Offset Output Offset | ±5μV/℃ |
| Gain | ±25 ppm of Reading/°C |
| OUTPUT |  |
| Range (See Tables I and II) | +1Vto+5V |
| 5B42-01 5B42-02 | +2 V to +10 v |
| Resistance | 25Ω |
| Bandwidth. -3 dB | 100Hz |
| Step Response Time (90% Span) | 4ms |
| Noise Input, 0.1 Hz to 10 Hz Output, 100 kHz | 10 nA rms 200 μV pk-pk Continuous Short to Ground |
| Protection |  |
| Current Limit | ±20 mA |
| Enable Time (C Load = 0 pF to 2000 pF) | 6 μs to ±1 mV of VouT |
| Enable Control |  |
| Max Logic “0" | +0.8V |
| Min Logic “1" | +2.4 V |
| Max Logic “1" | +36V |
| Input Current “0.""1" | 0.5μA |
| POWERSUPPLY |  |
| Voltage.Rated Performance | +5 V dc ± 5% |
| Current | 200mA |
| @ Transmiter Load of 20 mA @ Transmitter Load of 4 mA | 100mA |
| Sensitivity | ±1 μV/% RTI5 |
| CASE SIZE. Maximum | 2.275"×2.325"×0.595" (57.8 mm x 59.1 mm x 15.1 mm) |
|  | 70 grams |
| WEIGHT |  |
| ENVIRONMENTAL |  |
| TemperatureRange,RatedPerformance | -40°C to+85°C |
| Storage Temperature | -40°C to +85°C |
| Relative Humidity | 0% to 93% @+40°C, Noncondensing |
| RFISusceptibility | ±0.5%SpanError@400MHz,5W.3' |

## Table I. Standard Model Input/Output Ranges*

| Model | Input Range | Output Range |
| - | - | - |
| 5B42-01 | 4 mA to 20 mA | +1Vto+5V |
| 5B42-02 | 4mAto20 mA | +2Vto+10v |

## Table II.Custom Model Ordering Guide

OrderModel:5B42-CUSTOMplus

CustomerSpecifiedInformation

Customer Specified Information:

Input Range Output Range

Available Range Limit Limit Low High

0 mA to 20 mA*

OV

10V

*There is no loop power supplied by the 5B42 at 0 mA input.

## Chapter 1 Introduction

This manual serves as a guide to both designers of systems using 5B Series Modular Signal Conditioners and to users of a 5B Series Signal Conditioning Subsystem solution. Module functions and specifications are described in Chapter 2. The proper configuration and operation of the 5B Series Subsystem are discussed in Chapter 3,and system design issues are addressed in Chapter 4.Appendixesaredevoted to available accessories, drill templates, and product notes.

## General Description

The5BSeries modules arelow cost,highperformance plug-in signal conditioners. Designed for industrial applications, these modules incorporate a circuit design utilizing transformer-based isolation and automated surfacemountmanufacturingtechnology.This allowsfor long term stability and channel to channel isolation. They arecompact,economicalcomponentswhoseperformance exceedsthatavailablefrommoreexpensivedevices. Combining 1500Vrms continuous CMV isolation, ±0.05% calibrated accuracy, small size and low cost, the 5BSeries is an attractive altermative toexpensive signal conditioners and in-house designs.

All modules are hard potted and identical in pinout and size (2.25^ x 2.25^ x 0.60"). They can be mixed and matched on one backplane,permitting users to address their exact needs, and may be changed without disturbing field wiring. The isolated input modules provide O to +5 V or -5 V to +5 V outputs (depending on model type) and accept J,K,T,E,R,S,N,and B thermocouples;

<!-- image -->

100 Q platinum, 10 Q copper and 120 Q nickel RTDs; strain gages; mV, V, 4-20 mA or 0-20 mA, frequency (0 to 250 kHz), and wide bandwidth (10 kHz) mV and V signals. These modules feature complete signal conditioning functions including 240 Vrms input protection, filtering, chopper stabilized low drift (±1 μV/°C), amplification,1500Vrms isolation,linearization fo1 RTD and thermocouple inputs, and sensor excitation when required. The output module converts a O to +5 V or ±5 V input to an isolated 4-20 mA or 0-20 mA process current signal.All modules feature excellent common mode rejection and meet IEEE-STD 472 (SWC). These modules incorporate a laser trimmed resistornetwork, obviating theneedforpotentiometeradjustments and constant calibration.

The5BSeriesprovidessystemdesignerswithaneasyto usesolutionforanalogI/Oinaminimumofboardspace. The modules'standardpinout and easy installation simplify design. There are also a number of backplanes, which provide a complete signal conditioning solution for end users. Each backplane incorporates screw terminals for field wiring inputs and outputs and cold junction com pensation sensors for thermocouple applications. 19^ relay rack compatible backplanes that can hold up to sixteen modules are available,as well asDIN rail compatibleoneandtwochannelbackplanes.

Usingthe5BSeries

<!-- image -->

## Applications

The 5B Series provides an easy and convenient solution to signal conditioning problems of both designers and end users with measurement and control applications. Typical uses include mini and microcomputer based measurement systems, standard data acquisition systems, programmable controllers, analog recorders, and dedicated control systems.These modules are ideally suited to applications where monitoring and control of temperature, pressure, flow, and other analog signals are required. A general 5B Series measurement and control application is diagrammed in Figure 1.1.

## CSA Approval

The5BSeriesmodules andbackplanesare approvedby

CanadianStandardsAssociation(CSA)forusein Class I, Division 2, Groups A, B, C, and D Hazardous Locations. Theseapprovalscertifythatthe5BSeriesissuitablefor useinlocationswhere a hazardous concentration of flammable gas may exist under fault conditions of operation. Electrical equipment of this category is classified as being"Nonincendive."

## 5B Series Modules

The 5B Series includes a growing family of isolated inpul and output modules. All are identical in size (2.25"x 2.25~x 0.60)andpinout.The choice of specific modules depends on the signals involved in a particular application. The transfer function provided by each input module is:

Input: specified sensormeasurementrange Output:0 to+5V or -5V to +5 V

The transfer function provided by cach output module is:

Input:

0to+5Vor-5Vto+5V

Output: 4-20 mA or 0-20 mA

The available functions are listed in Table 1.1. Many standardconfigurationsofeachmoduleareavailable and factory laser trimmed custom units can be supplied. Wide zero suppression capability allows a user to map any portion of the input signal into the full output span, permittingimproved systemresolutionwithin aselected measurement range.

Existing, conditioned signals can be connected into the 5BSeriesbackplanethroughtheAC1367SwitchInput Module.

Table 1.1.Available5BSerlesModules

| Module | Function | Output |
| - | - | - |
| 5B30 | Isolated mV Input | 0to+5Vor-5Vto+5V |
| 5B31 | Isolated V Input | 0to+5Vor-5Vto+5V |
| 5B32 | Isolated Current Input | 0to+5V |
| 5B34 | Isolated 2, 3,or 4 Wire* RTD Input - 100 Ω Pt, 10 Ω Cu,or 120 Q Ni | 0to +5V |
| 5B37 | Isolated Thermocouple Input - Type J, K, T, E, R, S, or B | 0to+5V |
| 5B38 | Isolated Strain Gage Input for Full Bridge or Half Bridge | -5V+5V |
| 5B39 | Isolated Current Output | 4-20 mA or 0-20 mA |
| 5B40 | Isolated Wide Bandwidth mV Input | 0to+5Vor-5Vto+5V |
| 5B41 | Isolated Wide Bandwidth V Input | AS+01AS-10AS+010 |
| 5B45 | Isolated Frequency Input 0 to 10 kHz Input | 0to+5Vor-5Vto+5V |
| 5B46 | Isolated Frequency Input 0 to 250kHzInput | 0to+5Vor-5Vto+5V |
| 5B47 | Isolated Linearized Thermocouple Inpul -- Type J,K,T,E,R,S,or B | 0to+5V |

## Features

- . Compact, Low Cost Signal Conditioners
- Anaiog Input Modules for Dlrect interface to Sensors: Thermocouples, RTDs, and Strain Gages
- MllivoitandVoltageSources

Process Current Inputs

- ·Analog Output Module

4-20 mA or 0-20 mA Process Current Output

- . Complete Slgnal Conditioning Function 240 Vrms Fleld Wiring Protection, Fllterlng, Ampllflcatlon, 1500 Vrms CMV Isolation, High Nolse Rejection, RFI/EMl Immunity, and WideRange ZeroSuppression
- ·HighAccuracy:±0.05%
- Low Drlft: ±1 μV/C
- ·Mlx and Match Module Capabllity
- . -25°C to +85°C Rated Temperature Range
- ·No Potentlometer Adjustments
- ·Custom Ranges Avallable

## Module Description

The 5B Series modules were designed for harsh industrial environments, with modules hard potted for durability. They incorporate a circuit design utilizing transformer based isolation and automated surfacemount manufacturing technology, which yields devices that are small, lowcost, and highly reliable. All modules operate from a single +5 V supply.

## Performance

The 5B Series provides excellent signal conditioning performance.Each unit is laser trimmed for high calibrated accuracy. Typical calibrated accuracy is comprised of ±0.05% span ±10 μV RTI ±0.05 Vz (Vz the input voltage that results in a O V output). Refer to the specific module data page for more detailed information. Chopper-stabilized amplification provides low drift and outstandinglongtermstabilitywithout theneedfor potentiometer adjustments.1500Vrms transformer isolationforthesignal andpowersectionseliminates ground loops, guards against transients, prevents common modevoltageproblems,and ensures channel to channel isolation.160 dB common mode rejection,90 dB normal mode rejection, and RFI/EMI immunity maintain signal integrity.

## Chapter 2

## Module Specifications

<!-- image -->

## Evaluationand Test

A single channel socket,AC1360,is available for module evaluation. It is discussed in Chapter 4.

## Protection

All field wired terminations, including sensor inputs, excitation circuitry, and current outputs, are protected against the inadvertent application of 240 Vrms line voltage. The 5B Series modules have also been designed to meet the IEEE standard for transient voltage protection (IEEE-STD 472 (SWC)).

## Physical Characteristics

All5BSeriesmodules areidentical inpinout and size (Figure 2.1), and they can therefore be mixed and matched on a backplane, permitting users to address their exact needs. The modules are hard potted, typically weigh 2.25 ounces (64 grams), and have sturdy 40 mil gold plated pins. The module cases are made from a thermoplastic resin, which has a fire retardent rating of 94 V-0 and is designed for use from -55°C to +85°C. The modules are secured in the backplane by means of a tapered screw also serving as a guide for insertion. For ready identification,the isolated input modules are labeled with white lettering on a black background, the isolated output modules arelabeledwithwhiteletterson a redbackground,and thenonisolatedswitchinputs are labeled with black lettering on a white background.

| WRITEEN(O) RESERVED I/0 COM | 23 21 | 22 20 18 | READ EN(0) Vout VIN |
| - | - | - | - |
|  | 19 |  |  |
| +5V | 17 | 16 | POWERCOM |
| INLO | 5 | 6 4 2 | IN HI +EXC |
| -EXC | 3 |  | SENSOR + |
| SENSOR - |  |  |  |

Flgure 2.1. 5B Serles Module Outline and Pln Designations (dimensions in inches and (mm))

<!-- image -->

## Input Modules

- ·VarletyofSlgnalSourceInputs

- Sensors: Thermocouples, RTDs, Tachometers, Flow Meters, and Straln Gages Mlllvolt and Voltage Sources 4-20 mA or 0-20 mA Process Current Inputs

- ·Mlx and Match Input Capabllty

- ·HlghLevel Voltage Output: -5 V to+5Vor 0 to+5V

- Hlgh Accuracy: ±o.05%

- ·Low Drlft: ±1 μV/C

- ·RellableTransformerIsolatlon: 1500 VrmsCMV,160 dB CMR,MeetsIEEE- STD 472: Translent Protectlon (SWC)

- ·Input Protectlon: 240 Vrms Contlnuous

- ·Factory Ranged and Trlmmed, Custom RangesAvallable

The5BSeriesinputmodulesaregalvanicallyisolated, singlechannel,plug-insignal conditionersthatprovide input protection, amplification and filtering, and a high level, series-switched analog output, which can eliminate the need for external multiplexers. Key specifications include: 1500 Vrms isolation, calibrated accuracy of ±0.05%,±0.02% span nonlinearity,and low drift of ±I μV/℃.

5BSeriesinputmodules,listedinTable2.1,areselected to meet the requirements of each application. The transfer function provided by each module is:

Input:

specified sensor measurement range

Output:0to+5Vor-5Vto+5V

Inputmodulesareavailabletoacceptmillivolt,volt, process current, thermocouple, RTD, and strain gage inputs.Each module is available in a number of standard ranges to meet most applications.Special 5B Series input module ranges can be ordered from the factory. A wide zero suppression capability allows any portion of the input signal to be mapped into the full output span permittingimprovedsystemresolutionwithinaselected measurement range.

- ·Hlgh Level Voltage Inputs: 0 to +5 V or --5 V to +5v

- ·Process Current Output: 4-20 mA or 0-20 mA

- HlghAccuracy:±0.05%

- ·RellableTransformerIsolatlon: 1500VrmsCMV,CMR=90 dB

- MeetsIEEE-STD472:

Translent Protectlon (SwC)

- ·Output Protectlon:240 Vrms contlnuous

- ·Internal Trackand HoldAmplifier

The 5B39 current output module accepts a high level analog signal at its input and provides a galvanically isolated 4-20 mA or 0-20 mA process current signal at its output.The module features high accuracy of ±0.05%, ±0.02% nonlinearity,and 1500 Vrms common mode voltage isolation protection.

The transfer function provided by this module is:

Input:

0to+5Vor-5Vto+5V

Output:4-20 mA or 0-20 mA

## VoitageSwitch InputModule

Conditionedsignalscanbebroughtintothe5Bbackplane with the AC1367 Voltage Switch Input Module. This is a output switch.

Table 2.1. 5B Serles Input Modules

| Module | Function | Output |
| - | - | - |
| 5B30 | Isolated mV Input | 0to+5Vor-5Vto+5V |
| 5B31 | Isolated V Input | 0to+5Vor-5Vto+5V |
| 5B32 | Isolated CurrentInput | 0to+5V |
| 5B34 | Isolated 2,3or4Wire*RTDInput-100QP1,10 Q Cu,or120Q Ni | 0to+5V |
| 5B37 | Isolated Thermocouple Input - Type J,K,T,E,R, S, N, or B | 0to+5V |
| 5B38 | Isolated Strain Gage Input -Full Bridge and Half Bridge | -5Vto+5v |
| 5B40 | IsolatedWideBandwidthmVInput | 0to+5Vor-5Vto+5V |
| 5B41 | Isolated WideBandwidth V Input | 0to+5Vor-5Vto+5V |
| 5B45 | Isolated Frequency Input - 0 to 10 kHz Input | 0to+5Vor-5Vto+5V |
| 5B46 | Isolated Frequency Input - 0 to 250 kHz Input | 0to+5Vor-5Vto+5V |
| 5B47 | Isolated Linearized Thermocouple Input - Type J, K, T, E, R, S, or B | 0 to +5v |

## 5B30 and 5B31 Millivolt andVoltage Input Modules

Thc5B30millivoltinputmodulc acccpts±5to±500 millivolt input signals and provides either a -5 V to +5 V or 0 to+5V output.The 5B31voltage input module noAS+01oAS+o1AS-

Figure 2.2 is a functional block diagram for the 5B30 and a 240Vrmspowerlineisconnectedtotheinputscrcw 5B31.A protection circuit assures safe operation even if terminals,and,in the 5B31, the input signal is attenuated by a factor of 20 at this point.A three-pole filter with a 4 Hz cutoff provides 60 dB of normal-moderejection and CMR cnhancement at 60 Hz. (One pole of this filter is located at the module input,while the other twopoles are in the output stage for optimum noise performance.) A chopper-stabilized input amplificrprovides all of the module'sgain and assures low drift.This amplificr opcratcsontheinputsignal aftersubtractionofastable, lascr-trimmed voltage, which sets the zero-scalc input value. It is, thcrefore, possible to supprcss a zcro-scalc input that is many times the total span toprovide precise cxpandcd scale mcasurcmcnts.

## 5B30and 5B31 Ordering Information

| input Range | Output Range | Model |
| - | - | - |
| -10mVto+10mV | -5Vto+5v | 5B30-01 |
| -50mVt0+50mV | -5Vto+5v | 5B30-02 |
| -100 mV to+100 mV | -5Vto+5v | 5B30-03 |
| -10 mV to +10 mV | 0 to +5v | 5B30-04 |
| --50 mVto+50 mV | 0to+5V | 5B30-05 |
| -100 mV to +100mV | 0to+5v | 5B30-06 |
| -1Vto+1v | -5Vto+5v | 5B31-01 |
| -5 V to +5v | -5Vto+5V | 5B31-02 |
| -10 V to +10 v | -5Vto+5V | 5B31-03 |
| -1Vto+1V | 0to+5V | 5B31-04 |
| -5 V to +5 V | 0to +5v | 5B31-05 |
| --10 V to +10 v | 0to+5V | 5B31-06 |

NOTE: Thc -04, -05,and -06 ranges of models 5B30 n o sn ni odq d output ranges; 0 maps to+2.5 V.

<!-- image -->

INTERNALLYCOMMITTED.RESERVEDFORCJCSENSORCONNECTION.

Figure 2.2. 5B30 and 5B31 Functional Biock Diagram

Signal isolation is providcd by ransformcr coupling, using a proprictary modulation tcchniquc for lincar, stablc performance.A demodulator on thc output sidc of thc signal transformcr rccovcrs the original signal, which is thcn filtered and buffercd to providc a clcan, lowimpedance output. A scrics output switch is includcd to climinate theneedfor extcrnal multiplcxing in many applications. This switch has a low output rcsistancc and is controlled by an activc-low cnablc input.In cases where the output switch is not uscd, thc cnablc input shouldbegrounded topowcr common to turnonthe switch,as it is on thc 5B01 backplanc.

The single +5 V supply powcrs a clock oscillator, which drivcspowcrtransformcrsfortheinput andoutput circuits. The input circuit is, of coursc, fully floating. In addition, the output scction acts as a third floating port, eliminating many problcms that might bc crcated by ground loops and supply noisc. The.common-mode rangc oftheoutputcircuitislimitcd;howcvcr,outputcommon must bekcpt within±3V of powcr common.

## Note:

A current path mustexistbctwecnpowcr common and output common for proper operation of thc dcmodulator and outputswitch.SecChaptcr4for dctails.

5B30 and 5B31 Speciflcatlons (typical @ 25°C and +5 V Power)

|  | 5B30 | 5B31 |
| - | - | - |
| Input Span Limits | ±5 mV to ±0.5V | ±0.5Vto±10v |
| Output Ranges | -5Vto+5Vor0to+5V | * |
| Accuracyl | ±0.05% span ±10 μV RTI ±0.05% (Vzt) | ±0.05% span ±0.2 mV RTI ±0.05%(Vzt) |
| Nonlinearity | ±0.02% span | * |
| Stabilityvs.AmbientTemperature Input Offset Gain | ±1 μV/℃ ±20μVp℃ ±25 ppm of reading/°C | ±20μVp℃ ±50 ppm of reading/C |
| Input Bias Current | ±3nA | ±0.2 nA |
| Input Resistance |  |  |
| Normal Power Off Overload | 5MQ 40kQ 40 kΩQ | 650kQ 650 kQ 650kQ |
| Noise |  |  |
| Input, 0.1-10 Hz Output, 100 kHz | 0.2 μVrms RTI 200 μVrms RTO | 2 μVrms RTI |
| Bandwidth,-3 dB | 4Hz | * |
| Rise Time, 10% to 90% Span | 0.2 s | * |
| CMV, Input to Output |  |  |
| Continuous Transient | 1500 Vmms max meets IEEE-STD 472 (SWC) | * * |
| CMR (50 or 60 Hz) 1 kQ in Either or Both Input Leads | 160 dB (all ranges) | 160 dB (span <±2 V) 150 dB (span =±10 V) |
| NMR (50or 60 Hz) | 60 dB | * |
| Input Protection Continuous Transient | 240Vrms max continuous meets IEEE-STD 472 (SWC) | * * |
| Output Resistance? | 50Ω | * |
| Voltage Output Protection | Continuous Short to Ground | * |
| OutputSelectionTime(C, =0 to2,000 pF) | 6μs | * |
| Output SelectionInput Max Logic "0"" Min Logic “1"" Max Logic "1" Input Current "0" | +1V +2.5V +36V 0.4mA | * * * |
| Power Supply Voltage | +5 V ±5% | * |
| Power Supply Sensitivity | ±2 μV/Vs% (RTI) | ±0.4 mV/Vs% (RTI) |
| Power Consumption | 150 mW (30 mA) | * |
| Size | 2.25"x2.25"x0.60" (52mmx52mm x15mm) | * |
| Environmental Temperature Range, Rated Performance Temperature Range, Operating Temperature Range, Storage Relative Humidity (MIL 202) RFI Susceptibility | -25°℃ to +85°℃ -40°℃ to +85℃ -40℃to +85℃ 0 to 95% @ 60C noncondensing ±0.5%span error@400MHz,5W,3' | * * * * |

## 5B32Current InputModule

The 5B32 current input module measures a 4-20 mA or 0-20 mA process current input signal by reading the voltage across a precision 20 Q resistor. It provides a 0 to +5 V output signal.

Figure2.3is afunctionalblockdiagramforthe5B32. Since theresistor cannot be protected against destruction in the event of an inadvertent connection of the power line, it is provided in the form of a separate pluggable resistorcarrierassembly.Extracurrentconversion resistors are available as accessories(model number AC1362-see Note 2).A protection circuit assures safe operationevenif a240Vrmspowerlineisconnectedto theinputscrewterminals.A three-polefilterwith a 4Hz cutoffprovides60dBofnormal-moderejection andCMR enhancement at 60 Hz. (One pole of this filter is located at themoduleinput,while the other twopoles arein the outputstageforoptimumnoiseperformance.)A chopper-stabilized input amplifier provides all of the module's gainand assureslowdrift.This amplifier operatesontheinputsignal aftersubtractionofastable, lasertrimmedvoltage,whichsets thezero-scaleinput value for the 4-20 mA range.The laser trim process can alsobe used tocustomizeunits tomeet special requirements.

Signalisolationisprovidedbytransformercoupling, using a proprietary modulation technique for linear,stable pcrformance.Ademodulator on the outputsideof the signaltransformerrecoverstheoriginal signal,which is thenfiltered and buffered to provide a clean, lowimpedance output.A series output switch is included to eliminate the need for external multiplexing in many applications. This switch has a low output resistance and is controlledbyanactive-lowenableinput.Incases wherethe outputswitchisnotused,theenableinput should be grounded to power common to turn on the switch,as it is on the5B01backplane.

## 5B32Ordering Information

| Input Range | Output Range | Model |
| - | - | - |
| 4-20 mA | 0to+5V | 5B32-01 |
| 0-20mA | 0to+5v | 5B32-02 |

Flgure 2.3. 5B32 Functional Block Diagram

<!-- image -->

The single +5 V supply powcrs a clock oscillator, which drives power transformers for the input and output circuits.The input circuit is, of course,fully floating. In addition, the output section acts as a third floatingport, eliminating manyproblcms that might bc crcatcd by ground loops and supply noisc.Thc common-mode rangc of the output circuit is limited; howcvcr, output common must be kept within ±3 V of powcr common.

## Notes:

- (1）A currentpath mustcxist betwcenpower common and output common for proper operation of thc demodulator and output switch. Sec Chaptcr 4 for details.
- (2) The AC1362 is a 20 Ω2, 0.1% (typical), 1/4 watt, 20 ppm/°C resistor which is fully cncapsulatcd. Thc resistor tolerancewill dircctly affectthepcrformancc of the data acquisition systcin and should be includcd in the worst case analysis of thc systcin. Thc AC1362 is shipped with the5B32module.Sparcs may bc ordered aspart numberAC1362.

## 5B32 Speclflcatlons (typical @ 25°℃ and +5V Power)

| Input Ranges | 0 to 20 mA. 4 to 20 mA |
| - | - |
| Output Range | 0 to +5 V |
| Accuracy! | (+z1) %50'0+ ueds %50'0+ |
| Input Resistor? Value Accuracy | 20.00 Ω ±0.1% |
| Nonlinearity | ±0.02% span |
| Stability vs.Ambient Temperature Module Offset Module Gain | ±0.0025%/C of Izt ±0.0025%/°Cof reading/°C |
| Stability of SuppliedInput Resistor | ±0.001%℃ |
| Noise Input, 0.1-10 Hz Output, 100 kHz | 10 nArms RTI 200 μVrms RTO |
| Bandwidth,-3 dB | 4Hz |
| Rise Time, 10% to 90% Span | 0.2 s |
| CMV, Input to Output Continuous Transient | 1500 Vrms max meets IEEE-STD 472 (SWC) |
| CMR (50 or 60 Hz) 1 kQ in Either or Both Input Leads | 160 dB (all ranges) |
| NMR (50 or 60 Hz) | 60dB |
| Input Protection Continuous Transient | 240 Vrms max continuous meets IEEE-STD472(SWC) |
| Output Resistance3 | 50Ω |
| Voltage Output Protection | Continuous Short to Ground |
| Output SelectionTime(C,=0 to 2,000pF) | 6μs |
| Output Selection Input Max Logic "0"" Min Logic "1" Max Logic "1" Input Current "0" | +1 V +2.5 V +36V 0.4 mA |
| Power Supply Voltage | +5 V±5% |
| Power Supply Sensitivity | ±2μV/Vs% (RTI) |
| Power Consumption | 150 mW (30 mA) |
| Size | 2.25"x2.25"x0.60" (52mm x52 mm x 15 mm) |
| Environmental TemperatureRange,RatedPerformance Temperature Range, Operating Temperature Range, Storage Relative Humidity (MIL 202) RFI Susceptibility | -25°℃to +85℃ -40°℃ to +85℃ -40°℃ to +85°℃ 0 to 95% @ 60°C noncondensing ±0.5% span error @ 400MHz,5W,3' |

↑Iz is the nominal value of input current which results in an output of O V.

'Includes the combinedeffects of repeatability,hysteresis,and nonlinearity and assumes very high load resistance. Does not include input resistor error.

3The output resistance value can be used to deternine gain error when the module is driving a resistive load. Note, however, that loads heavier than 20 kQ will also degrade nonlinearity andgain temperature coefficient.

2The current-to-voltage conversion resistor (AC1362) is supplied as a plug-in component for mounting extemal to the module.

Specifications subject to change without notice.

## 5B34 RTD Input Module

The 5B34 RTD input module accepts a wide variety of RTD types as inputs and provides a linearized output of 0 to +5 V.

Figure2.4is afunctionalblockdiagramofthe5B34. Excitationfor theRTD is provided by a current source, with anidenticalcurrent taken throughthethirdRTDlead in such a way as to cancel the effects of (equal) lead resistances.Thesecond current alsoflowsinRz,whichis laser-trimmed to the value of the RTD at the temperature that is to result in a module output of zero volts. Thus the inputseenbythe differential amplifierwill be zero at that scalepoint.Since both current sources are connected to input screw terminals, they are protected against accidental application of voltages up to 240 Vrms. A pair of protectionnetworksservesthesamefunctionforthe amplifier,and inputfiltering is provided at the same points.

Thediffercntial amplifieris a chopper-stabilizeddesign featuring exceptionally low drift. This makes possible the use ofverylowRTDexcitation currents to minimize selfheating without incurring any loss of accuracy. A feedback linearizer is laser-trimmed along with the module'sgain and zero settings.The laser trim process can alsobe used to customize units to meel special requirements.

Signal isolationisprovidedbytransformer coupling, usingaproprietarymodulationtechniqueforlinear,stable performance.Ademodulator on the outputsideof the signal transformerrecoversthe original signal,which is then filtered and buffered to provide a clean, lowimpedance output. A series output switch is included 10 climinate the nced for external multiplexing in many

## 5B34 Ordering Information

| Input Range | Output Range | Model |
| - | - | - |
| 100 Ω Pt, α = 0.00385* -100°Ct0+100°C(-148°Ft0+212°F) | 010+5V | 5B34-01 |
| 0 to +100°C(+32°F to 212°F) | 010+5V | 5B34-02 |
| 0 to +200°C(+32°F to 392°F) | 010+5V | 5B34-03 |
| 0 to +600°C (+32°F to 1112°F) | 010+5V | 5B34-04 |
| 10 ΩCu |  |  |
| 0 to +120°C(10 Ω@0°C)(+32°F t0 +248°F) | 0to+5V | 5B34-C-01 |
| 0 to +120°C(10 Ω@25C)(+32°F to+248°F) | 0to+5V | 5B34-C-02 |
| 120 Q Ni 0to+300°C(+32°Ft0+572°F) | 01o+5v | 5B34-N-01 |

<!-- image -->

《NCI

Figure 2.4.5B34 Functional Block Diagram

applications. This switch has a low output rcsistancc and is controlled by an active-low cnable input.In cascs where the output switch is not uscd, thc cnable input shouldbegrounded topowercommon to turnon the switch,as it is on thc 5B01 backplane.

The single +5 V supply powers a clock oscillator, which drives power transformcrs for thc input and oulput circuits. The input circuit is, of coursc, fully floating. In addition, the output section acts as a third floating port, eliminating many problcms that might be created by ground loops and supply noise. The common-mode rangc ofthe outputcircuitislimitcd;however,outpulcommon mustbekeplwithin±3Vofpowcrcommon.

## Note:

A current path must cxist bciwccn powcr common and output common for propcr opcration of the demodulator and output switch.See Chapicr 4 for details.

5B34 Specificatlons (typical @ 25°C and +5 V Power)

| Input Span Limits | 25°℃to 1070°℃(100Ω Pt) |
| - | - |
| Output Range | 0to+5V |
| Accuracy' | ±0.05% span ±0.04 Q* ±0.05% (Rzt) |
| ConformityError | ±0.05% span |
| Stability vs. Ambient Temperature Input Offset Output Offset Gain | ±0.02°℃/℃ ±20 μV/℃ ±50 ppm of reading/°C |
| Input Bias Current | ±3nA |
| Input Resistance Normal Power Off Overload | 5MQ 40 kΩ 40kQ |
| Noise Input, 0.1-10 Hz Output, 100 kHz | 0.2 μVrms RTI 200 μVrms RTO |
| Bandwidth,-3 dB | 4Hz |
| Rise Time, 10% to 90% Span | 0.2s |
| CMV, Input to Output Continuous Transient | 1500 Vrms max meetsIEEE-STD 472(SWC) |
| CMR (50 or 60 Hz) 1 kQ in Either or Both Input Leads | 160 dB (all ranges) |
| NMR (50 or 60 Hz) | 60 dB |
| Sensor Excitation Current 100 Q Pt, 120 Ω Ni 10ΩCu | 0.25mA 1.0 mA |
| Lead Resistance Effect 100QPt,120QNi 10ΩCu | ±0.02C/Ω2 ±0.2°C/Ω |
| Input Protection Continuous | 240 rms max continuous |
| Output Resistance3 | 50Ω |
| Voltage Output Protection | Continuous Short to Ground |
| Output Selection Time (C, = 0 to 2,000 pF) | 6μs |
| Output Selection Input Max Logic "0" Min Logic "'"" Max Logic "1"" Input Current "0" | +1 V +2.5 V +36V 0.4 mA |
| Power Supply Voltage | +5 V ±5% |
| Power Supply Sensitivity 100QPt,120QNi 10ΩCu | 0.05C/V 0.5C/V |
| Power Consumption | 150 mW (30 mA) |
| Size | 2.25"x 2.25"x0.60" (52 mmx52mmx15mm) |
| Environmental Temperature Range, Rated Performance Temperature Range,Operating Temperature Range, Storage Relative Humidity (MIL 202) | -25°℃ to +85℃ 40℃to+85℃ 40°℃to +85℃ 0 to 95%@60℃ noncondensing |

*±0.025 Ω for Cu RTD's

±0.1 Q for Ni RTD's.

+Rzis thevalue of theRTDresistance at the

lowest point of the measurement range.

'Includes the combined effects of repeatability,

loadresistance.Doesnotincludesensor or

hysteresis,and linearity and assumes very high

signal source error.

2For Pt RTDs only; other types may vary.

The output resistance value can be used to

driving a resistive load.Note,however,that

determine gain error when the module is

loads heavier than 20kQwill also degrade

Specificationssubject tochangewithoutnotice.

nonlinearity and gain temperature coefficient.

## 5B37 Thermocouple Input Module

The 5B37 thermocouple input module acccpts input signals from types J, K, T, E, R, S, and B thermocouplcs and provides a 0 to +5 V output. Figure 2.5 is a functional block diagram for the 5B37.Cold junction compensationcircuitrycorrectsfortheeffectsofthe parasiticthermocouplesformedbythcrmocouplewire connections to the input screw terminals.The compensator provides an accuracy of ±0.5°C over thc+5°℃ to +45°C ambient temperature range.A bias current supplied through resistor Roc givcs a predictable upscale response to an open thermocouple. (Downscale open thermocouple detection can be provided by installing a 50 MQ resistor across screw icrminals 1 and 3. This resistor could be a 0.25 W carbon composition; ±20% tolerance is suitable.)

A protection circuit assures safe operation even if a 240Vrms power line is connected to the input screw terminals.A three-pole filter with a 4 Hz cutoff provides 60dBofnormal-moderejectionand CMRenhancement at 60 Hz.(Onepole of thisfilter is located at the module input,while theothertwopoles areinthe outputstagefor optimum noise performance.) A chopper-stabilized input amplifierprovidesallof themodule'sgainandassures low drift. This amplifier operates or the input signal after subtractionof a stable,laser-trimmedvoltage,whichsets the zero-scale input value. It is, therefore, possible to suppress a zero-scale input that is many times the total spantoprovideprecise expandedscalemeasurements.

Signal isolation is provided by transformer coupling, using aproprietarymodulation techniqueforlinear,stable performance.Ademodulatorontheoutputsideof the signal transformer recovers the original signal,which is then filtered and buffered to provide a clean,lowimpedance output.A serics output switch is included to eliminatetheneedfor extermalmultiplexinginmany applications. This switch has a low output resistance and is controlled by an active-low cnable input.In cases

## 5B37OrderingInformation

| Input Type | Range | OutputRange | Model |
| - | - | - | - |
| Type J | -100°C t0 +760°C (-148°F t0 +1400°F) | 0to+5V | 5B37-J-01 |
| Type K | -100°C t0+1350°C(-148°F t0 +2462°F) | 0to+5V | 5B37-K-02 |
| Type T | -100°Ct0+400°C(-148°Ft0+752°F) | 0to+5V | 5B37-T-03 |
| Type E | 0 to+900°C(+32°Ft0+1652°F) | 0to+5V | 5B37-E-04 |
| Type R | 0 to+1750°C(+32°F t0+3182°F) | 0to+5V | 5B37-R-05 |
| Type S | 0 to+1750°C(+32°Ft0+3182°F) | 0to+5V | 5B37-S-05 |
| Type B | 0 to+1800°C(+32°F t0+3272°F) | 010+5V | 5B37-B-06 |
| Type N | 0 to+1300°C(+32°F t0+2372°F) | 01o +5V | 5B37-N-08 |

Figure 2.5.5B37Functional BlockDiagram

<!-- image -->

wherethe outputswitch is not used,theenableinput shouldbegroundedtopowercommontoturnonthe switch,as it is on the 5B01 backplane.

The single +5 V supply powers a clock oscillator, which drives power transformers for the input and output circuits. The input circuit is, of course, fully floating. In addition, the output section acts as a third floating port, eliminating many problems that might be created by ground loops and supply noise. The common-mode range of the output circuit is limited; however,output common mustbekeptwithin±3Vofpower common.

Todeterminetheoutputvoltageof the5B37module, refer to Appendix D. The 5B37 transfer function is given for each model (e.g., 5B37-N-08).

## Note:

A current path must cxist between power common and output common for proper operation of the demodulator and output switch.See Chapter 4for details.

## Caution:

When evaluating 5B37 modules with a mV source, the cold junction temperature sensor will introduce errors. SeetheAC1360discussion in Chapter 4.

5B37 Speclfications (typical @ 25°℃ and +5 V Power)

| Input Span Limits | ±5 mV to ±0.5 V |
| - | - |
| Output Range | 0to+5V |
| Accuracy' | ±0.05% span ±10 μV RTI ±0.05% (Vzt)+ CJC Sensor, if applicable |
| Nonlinearity | ±0.02% span |
| Stability vs. Ambient Temperature Input Offset aso ndino Gain | 1μVp℃ ±20μVp℃ ±25 ppm of reading/C |
| Input Bias Current | -25 nA |
| Input Resistance Normal Power Off Overload | 5MQ 40kQ 40kQ |
| Noise Input, 0.1/10 Hz Output, 100 kHz | 0.2 μVrms RTI 200 μVrms RTO |
| Bandwidth,-3 dB | 4Hz |
| Rise Time, 10% to 90% Span | 0.2 s |
| CMV, Input to Output Continuous Transient | 1500 Vrms max meets IEEE-STD 472 (SWC) |
| CMR (50 or 60 Hz) 1 kQ in Either or Both Input Leads | 160 dB (all ranges) |
| NMR (50 or 60 Hz) | 60 dB |
| Input Protection Continuous | 240 Vrms max continuous |
| Output Resistance2 | 50Q |
| Voltage Output Protection | Continuous Short to Ground |
| Output Selection Time (C, = 0 to 2,000 pF) | 6μs |
| Output Selection Input Max Logic "0"" Min Logic "1"" Max Logic "1"" Input Current "0" | +1v +2.5 V +36 V 0.4mA |
| Open Input Response | upscale |
| Open Input Detection Time | 10 s |
| Cold Junction Compensation Initial Accuracy @ +25C3 Over +5°℃ t0 +45℃ | ±0.25°℃(±0.75°℃ max) ±0.5℃(±0.0125°C/C) |
| Power Supply Voltage | +5V ±5% |
| Power Supply Sensitivity | ±2 μV/Vs% (RTI) |
| Power Consumption | 150 mW (30 mA) |
| Size | 2.25"x2.25"x0.60"(52mmx52mmx15mm) |
| Environmental Temperature Range, Rated Performance Temperature Range, Storage Temperature Range, Operating Relative Humidity (MIL 202) RFI Susceptibility | -25°℃to +85℃ -40°℃to +85℃ -40°℃to +85℃ 0 to 95% @ 60℃ noncondensing ±0.5% span error @ 400 MHz, 5 W, 3' |

## 5B38 Strain Gage Input Module

The 5B38 wide bandwidth strain gage input module acceptssignalsfromfull bridgeandhalfbridge300Q2 to 10kQtransducers.The5B38provides+10Vexcitation and produces an output of -5 V to +5 V. This module features a bandwidth of 10 kHz.

Figure2.6is afunctionalblockdiagramof the5B38.A protection circuit assures safe operation even if a 240Vrms powerline is connected to the input screw terminals.The excitation section provides +10 V.Since the excitation lines are not sensed at the strain gage,care should be taken to minimize any IR loss in these wires. This can be accomplished by the use of heavy gage wires or the shortest length of wire possible.A one pole antialiasingfilter is located at the module's input,while a three pole low pass filter in the output stage sets the bandwidth and yields optimum noise performance. A low drift amplifierprovides themodule'sgain.

Signal isolation is provided by transformer coupling, using a proprietary modulationtechnique forlinear,stable performance.Ademodulator ontheoutputsideof the signaltransformerrecoverstheoriginalsignal,which is thenfiltered and buffered toprovide a clean,lowimpedance output. A series output switch is included to eliminate the need for external multiplexing in many applications. This switch is controlled by an active-low enableinput.Incases where the output switchis not used,theenableinput should begrounded topower commonto tum onthe switch,as it is on the5B01 backplane.

The single +5 V supply powers a clock oscillator, which drivespower transformersfor theinput andoutput circuits. The input circuit is fully floating. In addition, the output section acts as a third floating port, eliminating

## 5B38 Ordering Information

| Input Bridge | Range and Excitation | OutputRange | Model |
| - | - | - | - |
| Full Bridge | 10.0 V excitation, @ 3 mV/V Sensitivity, 300 Q to 10 kQ | -5V10 +5V | 5B38-02 |
| Half Bridge | 10.0 V excitation, @ 3 mV/V Sensitivity, 300 Ω to 10 kQ | -5 Vto +5V | 5B38-04 |
| Full Bridge | 10.0 V excitation, @ 2 mV/V Sensitivity, 300 Ω to 10 kQ | -5 Vto +5V | 5B38-05 |

Figure 2.6.5B38Functional BlockDiagram

<!-- image -->

many problems that might be creatcd by ground loops and supply noise. The common-modc rangc of thc ouiput circuit is limited; howevcr, output common must be kcpt within±3Vof power common.

The5B38can be usedwith half-bridge transducers since the module contains bridge completion circuitry.The module can be factory configurcd for wide input rangcs to accommodatetheDCoffsetcrcatedbymismatchcsinthc transducer.There is no provision for usc with quarter or three-quarter-bridge strain gagcs. However, the user may complete the bridge to thc half or full-bridge levcl extermalto themodule anduscthc5B38module.

## Note:

A current path mustexistbetwcenpowcr common and outputcommonforproper operationof thedemodulator and output switch.See Chapter 4 for dctails.

5B38 Specifications (typical @ 25°C and +5 V Power)

|  | Full Brldge | Half Brldge |
| - | - | - |
| Models | 5B38-02,5B38-05 | 5B38-04 |
| Input Span Limits | ±30 mV @ 3 mV/V Sensitivity ±20 mV@2mV/VSensitivity | ±30mV@3mV/VSensitivity |
| Output Range | -5Vto+5V | * |
| Accuracy' | ±0.08% span ±10 μV RTI | ±0.08% span ± 1 mV RTI |
| Nonlinearity | ±0.02% span | * |
| Excitation Output2 | +10V±3mV | * |
| Excitation Load Regulation | ±5 ppm/mA | * |
| HalfBridge Voltage Level | N/A | (Excitation Voltage/2)±1 mV |
| Stability vs.Ambient Temperature Input Offset aso indno Gain Excitation Voltage Half Bridge | 1 μV/℃ ±40 μVp℃ ±25 ppm of reading/C ±15 ppm/℃ N/A | * * * * ±15 ppm/℃ |
| Input Bias Current | ±3nA |  |
| Input Resistance Normal Power Off Overload | 20 MQ minimum | * * |
| Noise | 40 kQ minimum 40 kQ minimum 0.4 μVrms RTI | * ±2 μVrms RTI * |
| Input, bandwidth = 10 Hz Input, bandwidth = 10 kHz Output, bandwidth = 100 kHz Bandwidth,-3 dB Rise Time, 10% to 90% Span | ±70 nVWHz RTI 10 mV p-p RTO 10kHz | ±250 nV/WHz RTI * * |
| Settling Time (to 0.1%) CMV, Input to Output Continuous Transient | 1500 Vrms max | 7msec |
| CMR (50 or 60 Hz) 1 kQ in Either orBoth Input Leads | 40 μs 250 μsec meets IEEE-STD 472 (SWC) | * * |
| Output Resistance | 100dB | * |
| Input Protection Continuous | 240 Vrms max continuous | * |
| Voltage Output Protection Output Selection Time (C, = 0 to 2,000 pF) | 50Q | * * |
|  | Continuous Short to Ground 6μs | * |
| Output Selection Input Max Logic "0" Min Logic "1"" Max Logic “1"" Input Current "0" | +1 V +2.5 V +36V | * * * |
| Power Supply Voltage | 0.4 mA | * * |
| Power Supply Sensitivity | +5 V±5% 25 ppm reading/% ± 2.5 μV RTI/% | * |
| Power Consumption | 1 W full load, .6 W no load | * |
| Size | 2.25"x2.25"x0.60"(52mmx52mmx15mm) | * |
| Environmental |  |  |
| Temperature Range,Rated Performance |  | * |
| Temperature Range, Storage | -40℃to +85℃ |  |
| Temperature Range, Operating |  |  |
| Relative Humidity (MIL 202) |  |  |
|  | ±0.5% span error @ 400 MHz,5W,3' |  |
|  |  | * |
| RFI Susceptibility |  |  |
|  |  | * |
|  |  | * |
|  | 0 to 95% @ 60C noncondensing |  |
|  |  | * |
|  | -40°℃to +85℃ |  |
|  | -25°℃ to +85℃ |  |

## 5B39CurrentOutputModule

The 5B39 current output module accepts a high level analogsignal atitsinput andprovidesagalvanically isolated 4-20 mA or 0-20 mA process current signal at its output.The module features high accuracy of ±0.05%, ±0.02% nonlinearity and 1500 Vrms common mode voltage isolationprotection.

Figure 2.7is afunctional blockdiagram of the5B39 current output module. The voltage input, usually from a digital-to-analog converter, is buffered and a quarter scale offset is added if a 4-20 mA output is specified.

The signal is latched in a track and hold circuit. This track-and-hold allows one DAC to serve numerous output channels. The output droop rate is 80 μuA/s,which corresponds to a refresh intervalof 25msfor0.01%FS droop.The track-and-holdis controlled by an active-low enable input. On power-up, the output of the 5B39 remains at 0 mA for approximately100 ms,allowing the user toinitialize thetrack-and-hold.

In conventional applications where oneDAC is usedper channel and the track-and-hold is not used, the enable input should be grounded to power common, as it is on the 5B01 backplane. This keeps the module in tracking mode.

Thesignal is sent throughanisolationbarrier tothe current output (V-to-I converter) stage.Signal isolation is provided by transformer coupling using a proprietary modulation technique for linear, stable performance. A demodulatorontheoutputside of thesignal transformer recovers the original signal, which is then filtered and converted to a current output. Output protection allows safeoperationevenintheeventofa240Vrmspowerline being connected to the signal terminals.

Flgure 2.7. 5B39 Functional Block Diagram

<!-- image -->

A single +5.V supply powers a clock oscillator,which drivespowertransformersfor theinput circuit andthe output's high-compliance, current loop supply. The output current loop is,of course, fully floating. In addition, the input section acis as a third floating port, eliminatingmanyproblemsthatmightbccreatedby ground loops and supply noisc. The common-mode rangc of the input circuit is limited;however,input common must bekept within±1 V of power common.

## Notes:

- (1)A currentpathmust exist betweeninput common and power common at somc point for proper operation of the module.See Chaptcr 4 for details.
- (2) The 0 to 20 mA output of a 5B39-04 can bc converted to a 0 to 10 V output by dropping a 500 Q resistor across the output tcriminals.

This voltage output should bc used cautiously. Since it is not a true voltagc sourcc,the tolerance of thc resistor andload impedanccs that arc not large relativeto the conversionresistorwillintroduce errors.A load impedancc&gt;500kQ2would contribute &lt;0.1% error.

## 5B39 OrderingInformation

| Input Range | OutputRange | Model |
| - | - | - |
| 0to+5V | 4-20 mA | 5B39-01 |
| -5Vto+5V | 4-20mA | 5B39-02 |
| 0to+5v | 0-20mA | 5B39-03 |
| -5Vto+5V | 0-20 mA | 5B39-04 |

## 5B39 Speclflcatlons (typical @25°C and +5 V Power)

| Standard Input Ranges | 0t+5Vor-5V+5V |
| - | - |
| Standard Output Ranges | 4-20 mA or 0-20 mA |
| Load Resistance Range? | 0 to650Q |
| Accuracy2 | ±0.05% span |
| Nonlinearity | ±0.02% span |
| Stability vs. Ambient Temperature Zero Span | ±0.5μA°℃ ±20 ppm of reading/C |
| Output Ripple, 100 Hz bandwidth | 30 μA peak-peak |
| Common Mode Voltage Output to Input and Power Supply | 1500 Vrms continuous |
| Common Mode Rejection | 90dB |
| Normal Mode Output Protection | 240 Vrms continuous |
| Output TransientProtection | Meets IEEE-STD 472 (SWC) |
| Sample&Hold: Output Droop Rate Acquisition Time | 80 μA/s 50μs |
| Overrange Capability | 10% |
| Maximum Output Under Fault | 26 mA |
|  | 400Hz |
| Bandwidth,-3 dB |  |
| Rise Time, 10% to 90% Span | 2 ms |
| Track-and-HoldEnable Max Logic "0" Min Logic "1"" Max Logic "1"" Input Current "0" | +1v +2.5 V +36V 1.5 mA +5 V dc ±5% |
| Power Supply |  |
| Power Supply Sensitivity | ±0.25 μA/Vs% 0.85 W (170 mA) |
| MaximumInputVoltageWithoutDamage | -10 Vto+10 v |
| Size | 2.25"x 2.25x0.60 (52mm x52 mm x 15 mm) |
| Environmental Temperature Range, Rated Perfommance Temperature Range, Operating Temperature Range, Storage Relative Humidity (MIL 202) RFI Susceptibility | -25°℃ to +85°C -40°℃to +85℃ -40°℃ to +85℃ 0 to 95%@ 60°C noncondensing ±0.5% span error @ 400 MHz, 5W, 3' |

## 5B40and5B41WideBandwidthMillivolt and Voltage Input Modules

The5B40widebandwidthmillivoltinputmoduleaccepts ±5 to ±500 millivolt input signals and provides either a -5 Vto+5Vor0 to+5Voutput.The5B41wide bandwidth voltage input module accepts ±0.5 V to ±10 V input signals and provides either a -5 V to +5 V or 0 to +5 V output.Both modules feature a 10 kHz bandwidth.

Figure 2.8 is a functional block diagram of the 5B40 and 5B41.A protection circuit assures safe operation even if a 240 Vrms power line is connected to the input , and, in the 5B41, the signal is attenuated by a factor of 20 at this point.A one pole anti-aliasing filter is located at the module's input, while a thre- pole, low-pass filter in the outputstagesetsthebandwidthandyieldsoptimumnoise performance.A low drift input amplifierprovides all of the module's gain. This amplifier operates on the input signal after subtraction of a stable, laser-trimmed voltage, which sets the zero-scale input value.It is,therefore, possible to suppress a zero-scale input that is many times the total span to provide precise expanded scale measurements.

Signal isolation is provided by transformer coupling, usingaproprietarymodulationtechniqueforlinear,stable performance.Ademodulatorontheoutputsideofthe signal transformer recovers the original signal, which is then filtered and buffered to provide a clean, lowimpedance output. A series output switch is included to eliminate the needfor extermalmultiplexingin many applications. This switch has a low output resistance and is controlled by an active-low enable input. In cases

## 5B40 and 5B41 Ordering Information

| input Range | Output Range | Model |
| - | - | - |
| -10 mVto+10mV -50 mVto+50 mV -100 mV to +100 mV -10 mVto+10 mV -50 mV to+50 mV -100 mV o +100 mV | -5 V to +5V | 5B40-01 |
|  | -5 V to +5V | 5B40-02 |
|  | --5 V to +5 V | 5B40-03 |
|  | 0to+5V | 5B40-04 |
|  | 0to+5V | 5B40-05 |
|  | 0to+5V | 5B40-06 |
| -1 V to+1 v | -5Vto+5v | 5B41-01 |
| --5 Vto +5v | -5Vto+5v | 5B41-02 |
| -10 V to +10 V | -5Vto+5V | 5B41-03 |
| -1 Vto +1 V | 0to+5V | 5B41-04 |
| -5Vo+5v | 0to+5V | 5B41-05 |
| -10 V to +10 v | 0to+5V | 5B41-06 |

## NOTE:

The -04, -05, and -06 ranges of models 5B40 and 5B41 map bipolar input ranges into unipolar output ranges; 0 maps to +2.5 V.

Figure 2.8. 5B40 and 5B41 Functional Block Diagram

<!-- image -->

where the output switch is not used,the cnablc input should be grounded to power common to turn on the switch, as it is on the 5B01backplane.

A single +5 V supply powers a clock oscillator which drives power transformers for the input and output circuits. The input circuit is, of course, fully floating. In addition,the output section acts as a third floating port, eliminating many problems that might bc created by ground loops and supply noise. The common-mode range of the output circuit islimited;however,output common mustbekeptwithin±3Vofpower common.

## Note:

A current path mustexistbetwcen power common and output common for proper operation of the demodulator and output switch.See Chapter 4 for dctails.

## 5B40 and 5B41 Specifications (typical @ 25°C)

|  | 5B40 | 5B41 |
| - | - | - |
| Input Span Limits | ±5 mV to ±0.5 V | ±0.5 V to ±10 V |
| Output Ranges | -5Vto+5Vor0to+5V | 串 |
| Accuracy! | ±0.05% span ±10 μV RTI ±0.05%(Vzt) | ±0.05% span ±0.05% (Vzt) |
| Nonlinearity | ±0.02% span | * |
| Stability vs.Ambient Temperature Input Offset Output Offset Gain | ±1 μV/℃ ±40μVp℃ ±25 ppm of reading/℃ | ±20μV/℃ * ±50 ppm of reading/℃ |
| Input Bias Current | ±3nA | ±0.2nA |
| Input Resistance Normal Power Off Overload | 200MQ 40kQ 40 kΩQ | 650kQ 650kQ 650kQ |
| Noise Input, 0.1/10 Hz Output Vi=tFS Vi=0 Bandwidth,-3 dB | 0.4 μVrms RTI 20 mV, peak-peak 10 mV, peak-peak 10 kHz | 2 μVrms RTI * * * * |
| CMV, Input to Output Continuous Transient CMR (50 or 60 Hz) |  |  |
| Rise Time, 10% - 90% span | 35μs |  |
|  | 1500 Vrms meets IEEE-STD 472 (SWC) | * * |
| 1 k Q source unbalance Input Protection Continuous Transient | 100 dB (all ranges) 240Vrms meets IEEE-STD 472(SWC) | 90 dB * * |
| Output Resistance2 | 50Ω | * |
| Voltage OutputProtection | Continuous Short to Ground | * |
|  | 6μs |  |
| Output Selection Time (C, = 0 to 2,000 pF) Output Selection Input Max Logic "0"" | +1 V | * * |
| Min Logic "1" Max Logic "'"" Input Current "0" Power Supply Voltage Power Supply Sensitivity | +2.5 V +36 V 0.4mA +5 V±5% | * * * * |
|  | ±2 μV/Vs% (RT1) 150 mW (30 mA) | ±0.4 mV/Vs% (RTI) * |
| Size | 2.25"x 2.25"x 0.60" | * |
| Power Consumption |  |  |
| Environmental TemperatureRange,Rated Performance Temperature Range, Operating | -25°℃ t0 +85°℃ -40°℃ to +85°℃ | * * |
|  | (52mmx52mmx15mm) |  |

## 5B45 and 5B46 FrequencyInput Modules

The 5B45 is an isolatcd frcqucncy input modulc that acccpts full scalc input frequcncy signals ranging from 500 Hz to 20 kHz.Model 5B46 is an isolated frcquency input modulc that acccpts full scalc input signals ranging from 20kHzto275kHz.Both modulcs havc a uscr sclcctablc thrcshold of cithcr 0 V or +1.4 V,and a uscr selcctable hystcresis of cither ±25 mV or ±400 mV.

Circuit Descriptlon:Figurc 2.9 shows a functional blockdiagramformodcls5B45and5B46.Input protcction of up to 240 Vrms is provided on the four input scrcw tcrminals.Thc input signal is compared to the selcctcd thrcshold (V) and hystcresis (V). Signals of virtually anywaveshapcwhichexceed thecombined thrcshold and hystcresis levels (V, ± V),will trigger the comparator.The comparator's output frcqucncy is transmitted across a proprietary isolation barrier and convertedinto a high levcl analog signal.Thc signal is thenfilteredby atwo-polelowpassbutterworhfilter and buffcred to provide a clcan, low impcdance output signal.

Output Switch: A scries output switch is included t0 climinatetheneedfor external multiplexinginmany applications. This switch has a low output resistance (50 ohms) and is controlled by an active-low enable input. In cases where the output switch is not used,the cnable input shouldbcgrounded topowercommon to turntheswitch ON,as it is done on thc 5B01 Backplane.

ThresholdSelection:Thethresholdisdcterminedby uscr wiring on theinput backplane screw terminals.If the input signal is a zero crossing voltage input, the input signalshouldbeconnectedtothebackplancscrew tcrminals 4 and3toimplemcnt a 0Vthreshold.When the input signal is connected to scrcw tcrminals 3 and 2, the threshold is +1.4 V (scc Figure 2.9).

HysteresisSelection:Hysteresisissetat±400mVfor signalsconnectedtocither terminals3&amp;4or3&amp;2. However, the user can change the hysteresis to ±25 mV by the addition of a jumper betwecn screw terminals 1 and 4. (see Figure 2.9)

ResponseTime:Rcsponse timcis afunction of the input frequcncy range and the module bandwidth. The tablebelowindicatesthe outputrise/fall time andsetuling time for a step change input over the ratcd input ranges of thc5B45and5B46.Otherrangeswouldhavercsponse timcs in bctween thcse values.

Figure2.95B45and5B46FunctionalBlockDiagram

<!-- image -->

## 5B45and5B46ResponseTime

| Model | Rise/Fall Time 10% to 90% ms | StepResponse to ±0.1% ms |
| - | - | - |
| 5B45-01 | 80 | 150 |
| 5B45-02 | 60 | 140 |
| 5B45-03 | 50 | 130 |
| 5B45-04 | 50 | 130 |
| 5B45-05 | 50 | 130 |
| 5B46-01 | 15 | 44 |
| 5B46-02 | 7 | 22 |
| 5B46-03 | 4 | 12 |
| 5B46-04 | 4 | 9 |

Output Common Connection: The single +5 V supply powers a clock oscillator, which drives power transformcrs for both the input and output circuits. The inputcircuitisfullyfloating and isolatedfrom the output common and the power common. In addition, the output section acts as a third floatingpont,eliminatingmany problems that might be crcated by ground loops and power supply noise.The common moderange of the output circuit is limited and the output common must be kept within±3V of power common.

Note:A currentpathmust exist betweenpower common (Pin 16) and output common (Pin 19) for proper operation of theoutputswitch.SeeChapter 4fordetails.

## 5B45 and 5B46 Ordering Information

| Model | input Range | Output Range |
| - | - | - |
| 5B45-01 5B45-02 5B45-03 5B45-04 5B45-05 5B46-01 5B46-02 5B46-03 | 0 to 500 Hz 0 to 1 kHz 0 to 2.5 kHz 0 to 5 kHz 0 to 10 kHz 0 to 25 kHz 0 to 50 kHz 0 to 100 kHz | 0to+5V 0to+5V 0to+5V 0to+5V 0to+5V 0to +5V 0to+5V 0to+5v |

## 5B45 and 5B46 Specifications (typical @ +25°C and Vs = +5 V dc)

| MODEL | 5845 | 5B46 |
| - | - | - |
| FREQUENCYINPUT Frequency Ranges - Standard Ranges Span Limits - Custom Input Ranges' Overrange Voltage Range Weveforms Pulse Width (Pulse Train Inputs) Protection Continuous Threshold Options TTL Input,Low (--40°C to +85°C) TTL Input, High (-40°C to +85°C) Hysteresis Options2 Impedance Small Signal, Vin <5 V, P-P Large Signal, Vin >5 V. P-P Power Off Bias Current, Vin <5 V, p-p | See Ordering Guide 500 Hz,min-20kHz,max 20% of span 70 mV rms,min -240Vms,max Sine, Square, Triangle, Pulse Train 2 μsec, min 240 V rms, max continuous 0 V or +1.4 V 0.8 V, max 2.0V,min ±25 mV or ±400 mV 5MQ 40kΩ330 pF 40kΩI1330pF ±100μA | See Ordering Guide 20 kHz,min -275kHz,max 中 申 |
| COMMON-MODEVOLTAGE(CMV) |  |  |
| Input-to-Output, Continuous Transient | 1500 V rms, min MeetsIEEE STD 472 (SWC) | 申 |
| COMMON-MODEREJECTION(CMR) 1 k Ω source imbalance, 50/60 Hz | 120 dB |  |
| ACCURACY Initial @ +25℃ Nonlinearity Gain vs Temperature (-40°C to +85°C) Offset vs. Temperature (-40°C to +85°C) | ±0.05% span (±0.1% span max) ±0.005% span (±0.015% span max) | * |
| OUTPUT |  |  |
| Range  (RL>50k Ω) vs. Supply Voltage Resistance Protection Enable Time (C load = 0 to 2000 pF) Enable Control Max Logic “0" Min Logic “1"" Max Logic “1"" Input Currrent "0" Bandwiduh,-3 dB Step Response Time Ripple | ±20 ppm/℃ ±20 uV/PC -5Vto+5V:0o+5V ±0.005% of Span /% Vs 50Ω Continuous Short to Ground 6μsec +1.0V +2.5V +36V 400 FA 10Hz SeeTable1 10 mV, p-p@ 10% of (F-ps +Fsan) | * * * 中 中 190 Hz SeeTable1 |
| Voltage,Rated Performance Current | +5 V dc ±5% 70mA |  |
| POWERSUPPLY |  |  |
| CASESIZE | 2.25"x2.25"x0.6" | * |
| WEIGHT | 70 grams | * |
| ENVIRONMENTAL Temperature Range Rated Performance Storage Relative Humidity RFI Susceptability | -40°℃ to +85°℃ -40°℃ to +85°℃ 0 to 93%@+40°℃,noncandensing ±0.5% span error @ 400 MHz, 5 W. 3" | 中 |

## 5B47 Linearized Thermocouple Input Module

The 5B47 thermocouple input module accepts input signals from types J, K, T, E, R, S, and B thermocouples and provides a O to +5 V output. The input signal is intermally linearized to provide an output that is linear with temperature.

Figure 2.10 is a functional block diagram for the5B47. Cold junction compensation circuitry corrects for the effects of the parasitic thermocouples formed by thermocouple wire connections to the input screw terminals. The +5°C to +45°C ambient temperature range. A bias current supplied through resistor Roc gives a predictable upscale response to an open thermocouple. (Downscale openthermocouple detection can beprovided by installinga50MQresistoracrossscrewterminals1and3.This resistor could be a 0.25Wcarbon composition;±20% tolerance is suitable.)

A protection circuit assures safe operation even if a 240Vrmspowerlineis connecied to theinputscrew terminals.A three-pole filter with a 4Hz cutoff provides 60dBofnormal-moderejectionandCMRenhancement at 60 Hz.(Onepole of this filter is located at the module input, while the other two poles are in the output stage for optimum noise performance.) A chopper-stabilized input amplifier provides all of the moduie's gain and assures low drift. This amplifier operates on the input signal after subtraction of a stable,laser-trimmedvoltage,which sets the zero-scale input value. It is, therefore, possible to suppress a zero-scaleinput that ismany times thetotal span toprovideprecise expanded scale measurements.

Signal isolation is provided by transformer coupling, usingaproprietarymodulationtechniqueforlinear,stable performance.A demodulator on the output side of the signal transformer recovers the original signal, which is

## 5B47 Ordering Information

| Input Type | Range | Output Range | Modei | Accuracy'(typ) |
| - | - | - | - | - |
| Type J Type J Type J Type K Type K Type T Type T Type E Type R Type S Type B | 0 t0+760C(+32°Ft0+1400°F) -100°Ct0+300°C (-148°F to+572°F) 0 to+500C(+32°F t0+932°F) 0 to+1000°C(+32°F to+1832°F) 0 to+500C(+32°F to+932°F) -100°C to +400C (-148°F to +752°F) 0 to+200°C(+32°Fto+392°F) 0 to +1000°C(+32°F to +1832°F) +500°Ct0+1750°C(+932°Ft0+3182°F) +500°C t0+1750°C(+932°Ft0+3182°F) +500°Ct0+1800°C(+932°Ft0+3272°F) | 0to+5V 0to+5V 010 +5V 0to+5V 0to+5V 0to+5V 0to+5V 0to+5V 0to+5v 0to+5V 0to+5V | 5B47-J-01 5B47-J-02 5B47-J-03 5B47-K-04 5B47-K-05 5B47-T-06 5B47-T-07 5B47-E-08 5B47-R-09 5B47-S-10 5B47-B-11 | +1.1°℃ ±0.5°℃ ±0.6°℃ ±1.3℃ ±0.6°℃ ±1.4°℃ ±0.5°℃ +1.7°℃ ±2.5°℃ ±2.4°℃ ±5.1°℃ |

IThe CJC sensor accuracy should be added to the module accuracy for a system accuracy, if applicable.

K6

Figure2.10.5B47FunctionalBlockDiagram

<!-- image -->

then filtered and buffered toprovide a clean,lowimpedance output. A series output switch is included to eliminate theneedfor external multiplexinginmany applications. This switch has a low output resistance and is controlled by an active-low enable input.In cases where the output switch is not used, the enable input should be grounded to power common to turmn on the switch, as it is on the 5B01 backplane.

The single +5 V supply powers a clock oscillator, which drivespower transformersfor theinputand output circuits. The input circuit is, of course, fully floating. In addition,the output section acts as a third floatingport, eliminatingmanyproblems thatmightbecreatedby ground loops and supply noise. The common mode range of the output circuit is limited;however,output common must be kept within ±3 V of power common.

## Note:

A current path must exist between power common and outputcommonforproperoperationof thedemodulator and output switch.SeeChapter 4for details.

## Caution:

When evaluating5B47 modules witha mVsource,the cold junction temperature sensor will introduce errors. See the AC1360 discussion in Chapter 4.

## 5B47 Speciflcatlons (typical @ 25°℃ and +5 V Power)

| Input Span Limits | ±5 mV to ±0.5 V |
| - | - |
| Output Range | 0 to+5V |
| Accuracy' | See Ordering Information |
| Stability vs.Ambient Temperature Input Offset? Gain | ±1 μV/℃ ±25 ppm of reading/℃ |
| Input Bias Current | 25 nA |
| Input Resistance Normal Power Off Overload | 5MQ 40 kQ 40 kQ |
| Output Noise, 100 kHz | 500 μVrms RTO |
| Bandwidth,-3 dB | 4Hz |
| Rise Time, 10% to 90% Span | 0.2s |
| CMV, Input to Output Continuous Transient | 1500 Vrms max meets IEEE-STD 472 (SWC) |
| CMR (50or 60 Hz) 1 kQ in Either or Both Input Leads | 160 dB (all ranges) |
| NMR (50 or 60 Hz) | 60dB |
| Input Protection Continuous | 240Vrms max continuous |
| Output Resistance3 | 50Ω |
| Voltage Output Protection | Continuous Short to Ground |
| Output Selection Time (C, = 0 to 2,000 pF) | 6μs |
| Output Selection Input Max Logic "0" Min Logic "1" Max Logic "1" Input Curent ("0") | +1v +2.5V +36V 0.4mA |
| Open Input Response | upscale |
| Open Input Detection Time | 10 s |
| Cold Junction Compensation Initial Accuracy @ +25°C4 Over+5°Cto+45°C | ±0.25°C(±0.75°℃ max) ±0.5°℃(±0.0125°C/C) |
| Power Supply Voltage | +5 V ±5% |
| Power Supply Sensitivity | ±2 μV/Vs% (RTI) |
| Power Consumption | 150 mW (30 mA) |
| Size | 2.25"x2.25"x0.60" (52mm x52mm x15mm) |
| Environmental Temperature Range, Rated Performance Temperature Range, Operating Temperature Range, Storage Relative Humidity (MIL 202) RFI Susceptibility | -25°℃ t0 +85°℃ 40°℃t+85℃ 40°℃t+85℃ 0 to 95%@ 60°C noncondensing ±0.5%spanerror@400MHz,5W,3' |

Includes the combined effects of repeatability, hysteresis, and nonlinearity and assumes very high load resistance.

±1 μV/°C is equivalent to .020°C/°C for Type J thermocouples and .025°C/°C for Type K and T thermocouples.

The output resistance value can be used to determine gain error when the module is driving a resistive load. Note, however, that loads heavier than 20 kQ will also degrade nonlinearity and gain temperature coefficient.

4When used with AC1361 CJC sensor (see Chapter 4), which is provided on each channel of 5B Series backplanes and on the AC1360.

Specificationssubjecttochangewithoutnotice.

## AC1367 Voltage Switch Input Module

The AC1367 voltage switch input module allows the 5B user to connect an existing, conditioned signal into the 5B Series backplane. This module accepts a -5 V to +5 V input and provides a -5 V to +5 V output. The module is not isolated and there is no gain or attenuation of the signal.

Figure 2.11 is a functional block diagram of the AC1367. This module is protected for continuous inputs of ±10 V and will withstand ±20V for 10 seconds.Above these limits, a nonreplaceable fuse within the module may blow. The resistance between the input and the output is 250 Q when the module is enabled. As with all 5B Series modules,a series output switch is included to eliminate the need for extermal multiplexing in many applications. This switch has a low output resistance and is controlled by an active-low enable input. In cases where the output switch is not used, the enable input should be grounded to power common to turn on the switch,as it is on the 5B01 backplane.

Figure 2.11. AC1367 Functional Block Diagram

<!-- image -->

AC1367 Specifications (typical @ 25°C and +5 V Power)

| Input Span Limits | -5Vto +5V |
| - | - |
| Output Range | -5 Vto +5V |
| Input-to-Output Resistance,when enabled | 250Q |
| Input Resistance Normal Power Off Overrange | 10MQ 200Q 200Q |
| Output Noise | 300 μV peak to peak |
| Bandwidth | 500kHz |
| Rise Time,10% to 90% Span | 500ns |
| Input Protection | ±10 V continuous, ±20 V for10 seconds |
| Maximum Voltage at Input Low! | 0.0V |
| Maximum Current into Input Low2 | ±20 mA |
| Maximum Current intoInput High2 | ±20mA |
| MaxirmumOutputWhenInputisOverranged | ±10V |
| Feedthrough, Input to Output @ 1 kHz, Rt = 50 Ω | -100 dB |
| Output Resistance | Input SourceResistance+250Q |
| Voltage Output Protection | Continuous Short to Ground |
| Output Selection Time (C, = 0 to 2,000 pF) | 6μs |
| Output Selection Input Max Logic “"0" Min Logic "1"" Max Logic "1"" Input Current "0" | +1V +2.5 V +36V 0.4 mA |
| Power Supply Voltage | +5 V±5% |
| Power Consumption | 35 mW (6.5 mA) |
| Size | 2.25"x2.25"x0.60" (52mmx52mm x15mm) |
| Environmental TemperatureRange,RatedPerformance Temperature Range, Operating Temperature Range, Storage Relative Humidity (MIL 202) RFI Susceptibility | -25°℃to +85℃ -40°℃ to +85°℃ -40°℃to +85℃ 0 to 95%@ 60C noncondensing +0.5% span erTor @ 400 MHz,5 W, 3' |

## Note:

Input voltages above those specified may cause permanent damage to the module.

'Input Low is intermally connected to VO Com.

²Input High and Input Low are internally fused; the fuse is nonreplaceable.

Specifications subject to change without notice.

## Chapter 3 5B Series Subsystem Solutions

The5BSeriesincludes a number of backplanes which provide a complete signal conditioning solution. The two 5BSeries 16-channel backplanes currently available,the 5B01 and 5B02, provide different system configuration options. The 5B03 and 5B04,one and two channel backplanes, allow an economical means to handle a few remote signals.A single-channel socket,AC1360,is available for module evaluation.It is discussed in Chapter 4.

Both 16 channel 5B Series backplanes can be mounted in a 19^ x 3.5^ panel space. The one and two channel backplanes areDIN rail compatible.Each channel has four screw terminals for field connections.These connections satisfy all transducer inputs and process current outputs andprovidesensorexcitationwhen necessary. A cold junction sensor is supplied on each channel to accommodate thermocouple modules. All backplanes require an external +5 V power supply.

This chapter describes the backplanes and how they are used. Common topics -- power requirements, field terminations, installation, and interface accessories follow the backplane discussions.

## 5B01Backplane

The 5B01, diagrammed in Figure 3.1, is a 16-channel backplane that provides single-ended, high-level analog input/output pins on the system connector. It is pin compatiblewithAnalogDevices'3BSeriesapplications. (Note,however,that5BSeries modulesprovidea±5V output swing rather than the ±10 V swing provided by 3B Series modules.) Figure 3.2 is a schematic of the 5B01 backplane.

<!-- image -->

## Connector Pin Usage

Signal connections between the5B01 backplane and the associatedmeasurementandcontrolsystemaremadeat P1 and P2. These connectors are identical electrically. The redundant connector may be useful if a 5B01 is used for both analog input and analog output and the data acquisition systemhasseparateinput and outputconnectors. Figure 3.3 is a diagram of the voltage I/O provided on the P1 and P2 connectors of the 5B01 backplane.

A signal path is provided for each channel, and, in addition, a number of grounding pins are present in the connector pinout to provide interchannel shield conductors in the ribbon cable.In some cases, discussed below, thegroundconductorswill notprovidean accuratesignal reference, so a SENSEpin is alsoprovided in the pinout. Several jumper and component options in the backplane provide optimum ground connectionsfor various circumstances.

Figure 3.1. 5B01 Dlagram

<!-- image -->

Flgure 3.2. 5B01 Schematlc

<!-- image -->

<!-- image -->

TOP VIEW

MATINGCONNECTORAMPPN746290-6OREQUIVALENT

Figure 3.3. 5B01 System Connector Plnout

## Grounding

Each 5B01 backplane is factory configured with jumpers W1,W3, and W4 installed.

JumperW1groundstheshieldwiresinthe ribboncable (pins 3,6, 12, 15, 18, 21, and 24) at the 5B01 backplane. This will usually be the primary ground connection between the5B01and themeasurement system.This connectionisrequired if output modules willbe used on the backplane.It is also required if there is no highimpedance sense input (input Lo of a differential or pseudo-differentialsystem)availableonthemeasurement system.

Jumper W3 connects the sense input,if available, to pin 25 so that the 5B01's ground is read. It can be left in placeat all times.

Jumper W4 connects +5 V power common to input/output common (backplane measurement ground). A connection between power common and input/output common is importantfor the 5BSeriesmodules tofunction properly; however,if this connection is made elsewhere inyour system (the best place is usually near the A/D or D/A converters), W4 should be cut since a ground loop could result.

The5BSeriesmodulescanpreventharm totheconnected system even when a very large, fast transient strikes all 16 field I/O lines at the same time. However,proper grounding of the backplane is essential to get full protection,since in such cases,currents on the order of an amperewithrisetimesontheorderofonemicrosecond must be diverted to ground.Both the resistance and the inductance of the ground path are critical.In applications where hazards of this magnitude exist, the large (#10-32) ground studsprovided at each end of the5B01backplane should be connected to system ground by the shortest practical length of large-diameter wire.

Thesurgewithstandcapabilitycanbetestedwithnotless than 50 2.5 kV bursts per second. A test duration of 2 seconds is widely accepted.A rise time of 20 kV/us is specified, and each module could see a surge current on the order of 1 A.

When a safety ground is used, the connection of backplanemeasurementgroundtosystemmeasurement groundvia the shield wires in theribboncable could result in a ground loop. If the application involves only input modules and a sense input is used on the measurement system, W1 should be cut to prevent a ground loop. Caution:W1 is required if output modules are used or there is no high impedance sense input on the measurement system.In these cases,the best defense against ground loop errors is tominimize the distancebetween thebackplane and the associated system and to route any large currents carefully so as to minimize ground differences.

## Fusing and Polarity Reversal

Sincereversingthepolarityoftheconnected+5Vpower sourcecoulddestroyinstalledmodules,the5B01incorporatespolarityreversalprotectionintheformofashunt diode.Aseriesfusewill beblownbythediodecurrent if the supply is reversed.If the fuse isblown,replacement with the proper type (Littelfuse° type 252 004) is essential.

## Interchannel Bridge Jumpers

The 5B01 gives the user the capability of directing the module by simply placing a jumper between the pins of the two modules (input to channel n, output from channel n+1). This feature can be used to provide an isolated current output from an isolated input module,giving two levels of 1500Vrms isolation.Model AC1344 provides 10 jumpers.

## 5B02Backplane

The 5B02, diagrammed in Figure 3.4, is also a 16-channel backplane. It incorporates input and output buses that take advantage of theinternal series outputswitchesin the inputmodules and thetrack-and-holds in the output modules.Designers integrating the5B02 into a measurementandcontrolsystemdonotneedextermaimultiplexers and can use a single digital-to-anaiog converter to servenumerous outputchannels.Aschematicof the 5B02 is shown in Figure 3.6.Digital outputs from the host data acquisitionsystem areused to address the5B Series modules and designate inputs and outputs. Only one analog input, one analog output, and a number of digital outputs arerequiredto address upto64analog input/outputchannels.

Flgure3.4.5B02Dlagram

<!-- image -->

## Grounding

Each 5B02 backplane is factory configured with jumpers W1, W2, and W4 installed.

Jumper W1 grounds the shield wires in the ribbon cable (pins 2,5,and 6) at the 5B02 backplane. This will usually be the primary ground connection between the 5B02 and the measurement system. This connection is required if output modules will be used on the backplane. It is alsorequired if there is nohigh-impedance sense input (input Lo of a differential orpseudo-differential system) available on the measurement system.

JumperW2 connects the sense input,if available,to pin 25 so that the 5B02's ground is read. It can be left in place at all times.

Jumper W4 connects +5 V power·common to input/output common (backplane measurement ground). A connection between power common and input/output common is important for the5BSeries modules tofunctionproperly; however,if thisconnectionismadeelsewhereinyour system (the best place is usually near the A/D orD/A converters), W4 should be cut since a ground loop could result.

The5BSeriesmodules canpreventharm to the connected system even when a very large, fast transient strikes all 16 field I/O lines at the same time.However,proper grounding of the backplane is essential to get full protection, since in such cases, currents on the order of an ampere,withrisetimes onthe order of onemicrosecond, must be diverted to ground. Both the resistance and the inductance of the ground path are critical.In applications where hazards of this magnitude exist, the large (#10-32) ground stud provided at one end of the 5B02 backplane shouldbeconnectedtosystemgroundby theshortest practical length of large diameter wire.

## Connector Pin Usage

Signal connectionsbetweenthe5B02backplane andthe associated measurement or control system are made at P1. The pinout of this connector is illustrated inFigure 3.5.

Figure 3.5. 5B02 System Connector Pinout

<!-- image -->

One signal path is provided for inputs and one for outputs. Input and output modules areindependently addressed by two sets of six address pins and an enable pin. In addition, a number of grounded pins are present in the connectorpinout toprovideshield conductors in the ribbon cable. In some cases, discussed below, the ground conductors will not provide an accurate signal reference, so a SENSE pin is also provided in the pinout. Several jumper and component options in the backplane provide optimum ground connectionsforvarious circumstances.

G

NOTE: For information on configuring multiple 5B02 backplanes, see Appendix C.

<!-- image -->

Figure3.6.5B02Schematic

The surge withstand capability can be tested with not less than 50 2.5 kV bursts per second. A test duration of 2 seconds is widely accepted.A rise time of 20 kV/pus is specified, and each rnodule could see a surge current on the order of 1 A.

When such a safety ground is used, the connection of backplanemeasurementgroundtosystemmeasurement ground via the shield wires in the ribbon cable could result in a ground loop. If the application involves only input modules and a sense input is used on the measurement system, W1 should be cut to prevent a ground loop. Caution: W1 is required if output modules are used or there is no high impedance sense input on the measurement system. In these cases, the best defense against ground loop errors is to minimize the distance between the backplane and the associated system and to route any large currents carefully so as to minimize ground differences.

## Address Selection Jumpers

The 5B02 backplane can hold 16 modules in any combination of inputs or outputs.Address decoders on the backplane (separate decoders are provided for inputs and outputs) determine which module is read (inputs) or driven (outputs). To permit system expansion, up to four backplanescanbedaisy-chainedonthesystemI/Oribbon cablefor a totalof 64channels.Jumpers on each backplane (labeled SH1-5 and SH6-10) determine the block of 16 addresses assigned to each backplane. Input (read) and output (write) addressing are completely independent; in all cases, jumpers 1-5 control inputs and 6-10 control outputs. Independent addressing might be used,for example, to update output modules without interrupting the monitoring of input modules.

Backplanes are factory configured with jumpers at positions 1 and 6; Figure 3.7 shows the address jumpers in the factory configured positions. This sets up the backplane as a standalone16-channel system;the two

## 5B01 and 5B02 Backplane Specifications

|  | 5B01 | 5B02 |
| - | - | - |
| Channels | 16 | * |
| Physical Size (with modules) | 3.5" x 17.4" x 3.2" (88.9 mm x 442 mm x 81.3 mm) | * |
| Weight | 11.25 oz. (305 g) | * |
| Address Selection Inputs Max Logic “0" | N/A | 0.8 V |
| Min Logic "1" | N/A | 2.0 V |
| Max Logic “1" | N/A | 7.0 V |
| Power Supply | +5 V dc ±5% | * |
| Power Consumption | N/A | 0.16 W (32 mA) TYP |

Flgure 3.7. Address Selection Pins Default Jumpers

<!-- image -->

highest-order addressbitsin theread andwrite addresses thetwoblocks enables decodingof thefullsixaddress bits;theexactposition of thejumper determines address position for the backplane as shown in Table 3.1. To use multiple backplanes in this manner, connect the corresponding I/O connector pins of each backplane in parallel. CAB-01 is a ribbon cable with three 26 pin connectors designed for this purpose.

Table3.1.AddressSelectlonJumpers

| input Jumper | indino Jumper | Address Range |
| - | - | - |
| 2 | 7 | 48-63 |
| 3 | 8 | 32-47 |
| 4 | 9 | 16-31 |
| 5 | 10 | 0-15 |

## Fusing and Polarity Reversal

Since reversing the polarity of the connected +5 V power source could destroy installedmodules,the5B02incorporates polarity reversal protection in the form of a shunt diode.A series fuse will be blown by the diode current if the supply is reversed.lf thefuse is blown,replacement with the proper type (Littelfuse? type 252 004) is essential.

## 5B03 and 5B04 Backplanes

The 5B03 backplane holds one 5B Series module,the 5B04 holds twomodules.These backplanes may be clustered for larger groups of modules.

Figures 3.8 and 3.9 are the wiring diagrams for the 5B03 and5B04.CAUTION! The 5B03 and 5B04 are not protected against reversed power supply connections. A reversal may destroy the installed modules.

Jumper W1 connects +5 V power common to input/output common (backplane measurement ground). A connection between power common and input/output is important for the 5B Series modules to function properly; however if this connection is made elsewhere in your system (the best place is usually near the D/A or A/D converters), W1 should be cut since a ground loop could result.

Individual backplanes areDINrail compatible using Phoenix Universal Mounting UM modules. Two or more backplanes can be mounted in wider UM assemblies.

Mounting a single 5B03 or 5B04 would require the following Phoenix parts:

| Model | Description | Qty. |
| - | - | - |
| UM-BEFE | BaseElement withSnapFoot | 1 |
| UM-SE | SideElement | 2 |

Mounting 2 or more backplanes would require:

| Model | Description | Qty. |
| - | - | - |
| UM-BEFE | Base Element withSnapFoot | 2 |
| UM-SE | Side Element | 2 |
| UM-BE | Base Element | (#)-2 |
| UM-VS | Connection Pins | (4 x (#)) - 4 |

where (#) is the total number of 5B03 and 5B04 backplanes tobeDIN rail mounted.

ThesnapfootelementswillfitDINEN50022,DINEN 50035,andDINEN50045rails.

## 5B03and5B04Backplane

|  | 5B03 | 5B04 |
| - | - | - |
| Channels | 1 | 2 |
| Physical Size (with modules) | 4.25" x 1.365" (105mm x 34.7mm) | * |
| Weight | .85 oz (24.0 g) | 1.06 oz (30.2 g) |
| Power Supply | +5 V dc ±5% | * |

Figure 3.8. 5B03 Wiring Diagram

<!-- image -->

o

Figure 3.9. 5B04 Wiring

<!-- image -->

## Power Reauirements

All5BSeriesbackplanesrequire external+5Vpower. This isconnectedtoTB17onthe5B01andTB16onthe 5B02.

<!-- image -->

The power supply is bused to all signal conditioners on the backplane. The total subsystem power requirement is a function of the modules that are used.Module power requirements are listed in Table 3.2. A chassis mounting 1 A (model 955) +5 V power supply is available.

Table3.2.ModulePowerRequlrements

| Model | Current |
| - | - |
| 5B30 | 30 mA |
| 5B31 | 30mA |
| 5B32 | 30mA |
| 5B34 | 30 mA |
| 5B37 | 30mA |
| 5B38 | 200mA |
| 5B39 | 170 mA* |
| 5B40 | 30mA |
| 5B41 | 30 mA |
| 5B45 | 70 mA |
| 5B46 | 70 mA |
| 5B47 | 30 mA |

<!-- image -->

HALFBRIDGESTRAIN GAGE

Figure 3.11. Input Field Connections

Figure 3.12. 5B01 and 5B02 Backplane Mounting Dimensions in Inches and (mm)

<!-- image -->

Figure 3.13. AC1363 Rack Mount Dlagram (dimensions in inches and (mm))

<!-- image -->

## Field Terminations

Allfield terminations aremadeatterminal blocks1-16of the 5B01 and termminal blocks 1-17 on the 5B02.Input screw terminal connections are indicated inFigure 3.11; the input screw terminals in the figure are numbered 1, 2, 3, and 4 to correspond to the markings on each backplane.

Output screw terminal connections arc:

<!-- image -->

| OUTLO | tcrminal 2 |
| - | - |
| OUT HI | terminal 3 |

14-22 AWG wire may bc used with thesc terminal blocks.

<!-- image -->

Figure 3.14. Rack Mount Assembiy Drawing

<!-- image -->

Figure 3.15. AC1324 Diagram (dimensions in inches and (mm) NOTE: Mounting rack is not provided with AC1324

## Installation

The 5B Series Signal Conditioning Subsystem is designed for installation in any convenient location suitable for general purpose electronic equipment. Operating ambient temperatureshouldbebetween-25°Cand+85°C(-13°F

and +185°F) for rated performance. If the equipment will be used in a harsh or unfavorable environment, it may be necessary toinstall it inside aprotective enclosure.It is rccommended that the backplane be mounted and wired before the modules are installed.

Each5BSeries16-channelbackplanehassevenstandoffs -one ateachcorner and three alongthecenterline--and is supplied with seven 3 mm screws for mounting purposes. Figure 3.10 is a diagram of the mounting dimensions for these backplanes.A drill template is included in Appendix B.

TheAC1363is a singlepiece metal chassis for mounting a 5B01or 5B02 backplane in a19"rack.It has seven 3 mm threaded inserts for mounting a 5B01 or 5B02, six additional threaded inserts to allowmountingof an adaptorboardonthebackoftherackmountkit,andholes that allow a 955 or 976 powcr supply to be mounted on the back of the rack. Screws are also included. The backplane fits readily in the rack by sliding it in from the side under the end flanges. The AC1363 weighs 1.70 1b (775 g). Figure 3.13 is a diagram of the AC1363 rackmount kit, and Figure 3.14 is a rack mount assembly drawing.

## Interface Accessories

A numberof accessories are available,whichcomplete the 5B Series Signal Conditioning Subsystem solution by providing an interface to a host system. The AC1315 is a 2' (60 cm) 26-pin cable with two connectors that can be connectedtoeitherthe5B01orthe5B02backplane.The CAB-01 is a 26-pin cable with three connectors for daisy- chaining5B02backplanes.The number of CAB-01 cables neededis equal to thetotalnumber of 5B02 backplanes minus one.

TheAC1324 accepts the AC1315or CAB-01from a 5B Seriesbackplane andprovides26screwterminalsfor interconnecting to any analog I/O subsystem. This interfaceboard might beusedwithprogrammable controllers,for example,and is diagrammed in Figure 3.15. It can be mounted in snap track, if desired, or may bemounted to theAC1363Rack-MountKit.Standoffs areincludedwiththeAC1324andshouldbeusedifitis tobemounted onthebackof theAC1363.

TheAC1366is aninterfaceboard thatwill convert highlevel logic control signals into the TTL levels necessary for the 5B02 backplane. An application requiring this board can occur with programmable controllers that may use up to 24 V logic.

## Chapter 4 System Design Considerations

It is simple to incorporate the functionally complete 5B Series modules in your own circuit board or backplane. This chapter discusses some of the important considerations in integrating the 5B Series into your design. Physical,process side,and system side design issues are presented in turn. Miscellaneous topics are grouped at the end of the chapter.

## Physical Design Issues

The 5B Series modules are identical in size and pinout. This makes designing a system with a variety of sensor inputs and/or process outputs very simple. Figure 4.1 shows the module outline and pinout.Figure 4.2.shows a single channel of a 5B01 backplane as an example of the factors to consider in a design.You maywant torefer to this figure throughout this chapter.

<!-- image -->

Themodules'40milpinsfitintowidelyavailablesockels such asAMPInc.'s 645502-1,and the modules are securedwithself-contained,metricmountingscrews and 3 mm inserts, such as PEM's (Penn Engineering and Manufacturing Corp.)KFS2-M3.

<!-- image -->

## PINDESIGNATIONS

Figure4.1.5BSeriesInputModuleOutline andPinDesignations

| WRITE EN (O) RESERVED 1/0 COM +5V IN LO -EXC | 23 22 READ EN (0) 21 20 VoUr 19 18 VIN 17 16 POWERCOM 6 IN HI 5 4 +EXC 3 |
| - | - |

Figure 4.2. 5B01 Backplane Channel

| HOLE | INSTALL |
| - | - |
| a | AMPSOCKET-P/N645500-1 |
| b | 3MMSWAGEINSERT-PEMKFS2-M3 |
| C | 025SQPINASSY-SAMTEK |
| d | CICSOLDEREDIN |
| e | TERMBOARDSOLDEREDIN |

<!-- image -->

## Process Side Issues

This section addresses board design issues related to the process side of theisolationbarrier.

## Field Terminations

Screw terminals will usually be required for connecting field wiring to the modules. Each module will use a minimum of two terminals and a maximum of four (2 signal, 2 excitation).

## AC1361 Cold Junction Temperature Sensor

Where thermocouple wires connect to copper terminals,a correction for the thermoelectric potential of that junction must be made.In the 5B Series modules, this is accomplishedbymeasuringthetemperature atthescrew terminals and applying a correction signal in the module. The AC1361 temperature sensor was designed specifically for this purpose. It is a cold junction temperature sensoroptimizedforoperationinthetemperaturerange from +5°C to +45°C and is intended to be used exclusively with 5B Series thermocouple input modules.

Installing sensors in every channel provides maximum system flexibility. When a system is configured in this way,no advanceknowledgeofwhichchannelswill be assigned to thermocouple inputs or whether a particular channel will be an input or an output is required. The design of theAC1361 makes this possible in two ways:

- Connectionof theAC1361 to the associatedmodule willnot affect theoperationof anynon-thermocouple module in any way (see Figure 4.3).
- The calibration of theAC1361 is independent of the thermocouple module with which it is used.

Figure 4.3. AC1361 Connection

<!-- image -->

Thus there is no need tokeep a scnsor associatedwith a specific module or to dedicate channels cxclusivcly for thermocouplc use.

Figure 4.4shows thelimits of theoutlinc of theAC1361 sensor package.This sensor should be placed as closc to the field wiring terminations as possible. It is not nccessaryfor thebodyof thesensor totouchthe tcrminal block - the thermal path to the sensor is primarily through its leads.It is important,whenever thermocouples are connected to a system,to minimize thermal gradicnts in the neighborhood of thefield terminals.Hcat sources should beplacedasfarfromthescrew terminals as possible.

Electrical specifications of the sensor (Tablc 4.1) arc

<!-- image -->

(1.73}

Figure 4.4.AC1361 Outline

<!-- image -->

provided only to facilitate inspection; the accuracy specifications of5BSeries thermocouplemodulcsincludc the effects of a worst-case sensor. The test circuit for the AC1361 is shown in Figure 4.5.

## Current Conversion Resistor

Table4.1.AC1361ElectricalSpecifications

| Parameter | Value | Conditions |
| - | - | - |
| Vsat +25.0℃ | (510 ±0.75) mV | +25.0℃ |
| Avg. △ Vs with T | -(2.500 ±0.04) m V/°C&#124;+5°C to +45°℃ |  |

Figure 4.5. AC1361 Test Clrcult

<!-- image -->

## Current Conversion Resistor

The5B32 current input module measures process current signals by reading the voltage developed across a precision20Q resistor. This resistor is supplied in the form of aseparatepluggableresistorcarrier assemblysinceitcan notbeprotected againstdestructionintheeventof an inadvertent connection of the power line. (Extra current conversionresistors are available as accessories,model number AC1362.)

If the powerline is inadvertently connected across the high and low signal terminals, large currents will flow, causing the resistor to fuse internally. To protect your board, the tracks from signal high and low to the resistor shouldbewide-50milconductorwidths in1or 2ounce copper are appropriate.

TheAC1362is shown inFigure 4.6.Space must be include current inputs.Accommodation of this resistor carrierina5BSeriesbackplaneis illustrated inFigure 4.2.

Figure 4.6. AC1362 Outllne

<!-- image -->

## Protectlon

The5BSeriesmodulescanwithstandapplicationof 240V to anycombinationofI/Ofield terminations.To protect your board from being harmed by such an occurrence,a 50 mil spacing should be maintained between conductors associated with the field wiring screw terminals. For spacing purposes, track from pins 1 and 2 of theAC1361 canbe taken as equivalent toIN LO.

The5BSeriesmodulescanalsopreventharmtothe connectedsystemwhen averylargc,fasttransientstrikes all field I/O lines at the same time. However, proper grounding of your board is essential to get full protection since, in some cases, currents on the order of an ampere, withrisetimesontheorderofonemicrosecondmustbe diverted to ground. Both the resistance and the inductanceof thegroundpath arecritical.Onour5BSeries backplanes, large ground studs are provided and, when hazards of this magnitude exist, are connected to ground bytheshortestpracticallengthoflargediameterwire.

The surge withstand capability can be tested with not less than 50 2.5 kV bursts per second.A test duration of 2 seconds is widely accepted.A rise time of 20kV/us is specified,and each module couldsee a surge current on the order of 1 A.

When a safety ground is connected, care must taken to insure measurement accuracy. Refer to the grounding sectionsonthe5B01or5B02backplanesinChapter3for a discussion ofprovisions madein our5BSeries backplanes.

## Safety

Because leakage currents from high common mode voltagescouldreach thehold-downscrew,thescrew insertshouldpreferablybegroundedtopowercommonor at least surrounded by guard rings on both sides of the printed circuit board.

It is good practice to put all track connected to the HI and LOfield wiringterminals on theback of the board to prevent a hazard when high common mode voltages are present.

## lsolation

The 5B Series modules provide 1500 Vrms CMV isolation. The modules' pinout sets an upper bound of 0.300^ between input and output track (assuming a metal screw insert grounded to system common).Care should be taken in placing I/O tracks to maintain this spacing between the input and output conductors.Consult Figure 4.2 for an example of how the tracks are laid out on our 5B01 backplane so as to maintain this spacing. You should alsobe aware that safetystandards mayplace requirements on track spacings.

Boarddesignissuesrelated tothe system sideof the isolation barrier are discussed in this section.

## Grounding

A current path must exist between power common and outputcommon(inputcommonandpowercommonin output modules) at somepointforproper operation of the module. This path can be resistive; anything less than 10kQ is sufficient.Theconnection doesnotneed tobe

## Using the Input Modules' Output Switch

Thelow-resistance(&lt;50Q) series output switch(activelow) in each input module can provide a self-multiplexed outputcontrolledbyanenableinputthatiscompatible with MOS and LSTTL levels. Turning on a channel results in a settled output to a 1000 pf bus load(equivalent to roughly 30 modules) in less than 5 microseconds.

If you do not wish to use the output switch present in each 5B Series input module, simply ground the read enable input to power common.

## Effects of the Output Switch

The output switch has a typical resistance of 50 Q and a maximumresistance of100Q.Theeffectof thisresistance is twofold.

First, in analog bus applications, the bus capacitive load interactswith theswitchresistance to determinethe output selection time.The specified 6μussettling time is valid for capacitive loads up to 2,000 pF. Since the output capacitance, switch off, of a module is only 25 pF, this will not usually be a limitation, even in combination with typical backplane tracks. Larger loads will result in longer settling times.

when it is resistively loaded.In addition to the expected Second,anerrorvoltageis developed across theswitch effect on gain error, load resistances less than 20 kQ will also degrade nonlinearity and gain temperature coefficient.

## Using the Track-and-Hold Feature

which allows one DAC to serve numerous output chanEachoutputmoduleincludes atrack-and-holdcircuit nels.The output droop rate is80μA/s which corresponds to a refresh interval of 25 ms for 0.01%full-scale droop. The track-and-hold is controlled by an active-low enable input which is compatible with CMOS and LSTTL signals.

If you do not wish to use the track-and-hold present in each output module, simply ground the write enable input to power common.

## Miscellaneous Topics

Other system design considerations are groupcd in this section.

## AC1360EvaluationSocket

TheAC1360is atest or evaluation socketfor5BSerics modules.Screwterminals areprovidedfor all of the module's input, output, control, and power connections. Inaddition,anAC1361cold junctiontemperaturesensor is installed for thermocouple applications, and a pair of sockets permits installation of the AC1362 current sensingresistorusedwiththe5B32currentinputmodulc.

The AC1360 is DIN rail compatible using Phocnix Universal ModuleUMelements.Tomountasingle AC1360wouldrequirethefollowingPhoenixparts:

| Model | Description | Qty. |
| - | - | - |
| UM -BEFE | BaseElementwithSnapFoot | 2 |
| UM-SE | SideElement | 2 |
| UM-VS | Connection Pins | 4 |

ThesnapfootelementswillfitDINEN50022,DINEN 50035,and DIN EN 50045 rails.

Standoffs are included with eachAC1360forbench top use or wall mounting.

## ConfigurationOptions

The AC1360, shown in Figure 4.7, includes only two The first,labeled W1,provides a convenient point for providing the required current return path fromI/O common onthenonisolated(system side)of themodules to the +5 V supply common. In general, this is not the best place to have such a connection. In most applications, there will already be a suitable path resulting from a connection at another point so that W1 will result in a ground loop. Virtually any contact between supply common and analogmeasurement common in the surrounding system is sufficient; thetwogrounds can be several volts apart and can have a resistance of up to 10KQbetween themwithout affecting5BSeriesmodule operation. W1 should be cut if such a contact exists.

Figure 4.7. AC1360.

<!-- image -->

JumperW2isfactory installed and only affects the operation of thermocoupleinput modules.W2connects the AC1361 temperature sensor in its normal manner when a thermocoupleinput module is installed in the module socket. For applications involving connection of thermocouplewire to theHI and LOscrewterminals,this resultsinnormal correctionin themoduleforthethermal effectsof theconnections.

If,however,a5B37or5B47 thermocouple module is to beoperatedwithoutthermocouplewire atthescrew terminals -- as, for example, in a test fixture using a millivolt source - the temperature sensor must be disabled and a suitable voltage to simulate operation at a chosen terminal temperature must be substituted. This is accomplished by opening jumper W2 and connecting a voltage source to the terminals labeled CJC. The required polarity of the applied voltage is indicated at the terminals.It is absolutely essential that the source of the voltagefloatswithrespecttoanythingconnectedtothe HI and LO input terminals (or the ±EXC screws, which Mostbenchtopcalibrationsources have thenecessary isolation toworkproperly.

In these applications,a CJC voltage of 510.0 mV will simulatesensoroperation at a terminal temperature of +25°℃. Since there are no parasitic thermocouples at the screw terminals to correct, all output readings will appear to be 25°C higher than would be implied by the input voltage. With the 25°C shift taken into account, however, module operationis close to normalconditionsfor test or evaluation purposes. Alternatively, a CJC voltage of 572.5 mV can be applied, simulating operation at a terminal temperature of O°C. Millivolt inputs can then be read directlyfrom thermocoupletableswithout any temperature shift.At 572.5mV,however,since the module's cold junction correction circuitry is operating farfrom its design center,its errors will be larger than would be thecase innormal operation.

## Power Connectlon.

Caution: The AC 1360 is not protected against reversed power supply connections.A reversal may destroy the installedmodule.

## Double Isolation Protection

A board using the 5B Series modules can be configured to provide a double isolation barrier, as shown in Figure 4.8.

A common mode voltage at the input would have to break down the barrier inthe inputmodule andraiselocal common(ground)enough tobreakdown thebarrierin the output modulebeforeit could affect the output circuit.

## Use with Two-Wire Transmitters

The5BSeriescanbeusedinasystemtointerfacewith two-wiretransmitters in either of twoways.A configuration with a current loop input from a loop-powered transmitter (2-wire) is illustrated in Figure 4.9. A configurationwith a current loopinputfrom a locally powered source,or3/4wire transmitter,is illustrated in Figure 4.10.

Figure 4.8. Double Isolatlon Protection

<!-- image -->

Flgure 4.9. Current Loop Input from Loop-Powered Transmitter (2-Wire)

<!-- image -->

Figure 4.10. Current Loop Input from Locally-Powered Source (or 3/4 Wire Transmitter)

<!-- image -->

## AC1315

The AC1315 is a 2'(60 cm)26-pin cable with 2 connectors

## AC1324

The AC1324 is a universal interface board with a 26-pin connectorin and 26screwterminals out.Adiagramof the AC1324isincludedintheInterfaceAccessoriessection of Chapter 3, page 3-11.

## AC1344

The AC1344 is a package of 10 jumpers for providing two levels of isolation protection on the 5B01 backplane or replacing the address selection jumpers on the 5B02 backplane.

## AC1360

TheAC1360 is a single channcl evaluation and test socket with screw terminals and a cold junction sensor. The operation of this socket is discussed in Chapter 4, page 4-5. A diagram is included.

## AC1361

The AC1361 temperature sensor provides cold junction temperaturemeasurementforthermocoupleapplications on user-designed backplanes. This sensor is described in detail in Chapter 4, page 4-3. They are providcd on each channel of5BSeriesbackplane.

## AC1362

Supplied with each 5B32 Current input Module, the AC1362 is a replacement pluggable resistor (20 QΩ) assembly.

## AC1363

The AC1363 is a single-piece metal chassis for mounting 5BSeriesbackplanes in a 19~rack.

## Appendix A Accessories

To ease the board design process and to complete the 5B Series subsystem solution, thefollowing acccssories are available.

## AC1364

TheAC1364isthis5BSeriesUser'sManual.

## AC1365

TheAC1365 is a module case and mounting screw.

## AC1366

TheAC1366 is an interface board usedtoconvert high level control signals to the TTL logic levels used on the 5B02backplane.Thisboard canbemountedonthe backside of the metal chassis (AC1363).

## AC1367

The AC1367 voltage switch input is a nonisolated, unity gain module, allowing a preconditioned signal to be connected into the5Bbackplane.A detaileddiscussion of this module is included in Chapter 2, page 2-20.

## CAB-01

The CAB-01is a 26-pin cablewith3 connectors used to daisy-chain5B02backplanes.Thenumberof CAB-01 cablesneededisequaltothenumberof5B02backplanes tobe connected together minusone.A maximum of four 5B02 backplanes can be chained together, rcquiring threc CAB-01cables and oneAC1315cable(orsimilar cable) to connect to aninterfaceboard or controlsystem.

## 955

The 955 is a chassis mounted 1 A @ 5 V powcr supply. SeeTable3.2inordertodeterminethcpowerrequirementsfor eachsystem.

## AppendixB Drill Template

Figure B.1 is a drill template for mounting a 5B01 or 5B02 backplane.

<!-- image -->

+

<!-- image -->

+

<!-- image -->

+

## Appendix C 5B02 Jumper Configurations

The 5B02 backplane was designed to address muitiple backplane configurations with a minimum of extermal circuitry. This is accomplished by implementing analog input and output buses and taking advantage of output enable and track-and-hold circuitsbuilt into themodules.Using the address and control lines on the 5B02, up to 64 analog input/output channels can be accessed.

The following tables describe the jumper configurations required on the 5B02 backplanes for one, two, three,orfour5B02combinations.

## 5B02 Logic Table - Single Board Application

In this appliction, the jumpers on the board should be in positions 1 and 6. All other jumpers should be left open. In the single-board application, R4, R5, W4, and W5 should be tied high or low; it's best not to let them float. Also note that N.C. means NO CHANNEL SELECTED and X means DON'T CARE.

| RD EN | R5 | R4 | R3 | R2 | R1 | RO | READ | WREN | W5 | W4 | W3 | W2 | W1 | Wo | WRITE |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| 1 |  | X |  |  |  |  | N.C. | 1 |  |  |  |  | X |  | N.C. |
| 0 | X | X | 0 | 0 | 0 | 0 | CHO | 0 | X | X | 0 | 0 | 0 | 0 | CHO |
| 0 | X | X | 0 | 0 | 0 | 1 | CH1 | 0 | X | X | 0 | 0 | 0 | 1 | CH1 |
| 0 | X |  | 0 | 0 | 1 | 0 | CH2 | 0 | X | X | 0 | 0 | 1 | 0 | CH2 |
| 0 | X | X | 0 | 0 | 1 | 1 | CH3 | 0 | X | X | 0 | 0 | 1 | 1 | CH3 |
| 0 | X | X | 0 | 1 | 0 | 0 | CH4 | 0 | X | X | 0 | 1 | 0 | 0 | CH4 |
| 0 |  |  | 0 | 1 | 0 | 1 | CH5 | 0 | X | X | 0 | 1 | 0 | 1 | CH5 |
| 0 | X | X | 0 | 1 | 1 | 0 | CH6 | 0 | X | X | 0 | 1 | 1 | 0 | CH6 |
| 0 |  | X | 0 | 1 | 1 | 1 | CH7 | 0 | X | X | 0 | 1 | 1 | 1 | CH7 |
| 0 |  |  | 1 | 0 | 0 | 0 | CH8 | 0 | X |  | 1 | 0 | 0 | 0 | CH8 |
| 0 |  | X | 1 | 0 | 0 | 1 | CH9 | 0 | X |  | 1 | 0 | 0 | 1 | CH9 |
| 0 | X | X | 1 | 0 | 1 | 0 | CH10 | 0 | X | X | 1 | 0 | 1 | 0 | CH10 |
| 0 | X | X | 1 | 0 | 1 | 1 | CH11 | 0 | X | X | 1 | 0 | 1 | 1 | CH11 |
| 0 | X | X | 1 | 1 | 0 | 0 | CH12 | 0 | X | X | 1 | 1 | 0 | 0 | CH12 |
| 0 | X |  | 1 | 1 | 0 | 1 | CH13 | 0 | X |  | 1 | 1 | 0 | 1 | CH13 |
| 0 | X | X | 1 | 1 | 1 | 0 | CH14 | 0 | X |  | 1 | 1 | 1 | 0 | CH14 |
| 0 | X | X | 1 | 1 | 1 | 1 | CH15 | 0 |  |  | 1 | 1 | 1 | 1 | CH15 |

## 5B02 Logic Table - Dual-Board Application

In this appliction, the first board will be called "A" and the second board will be called "B."

Board A will have the jumpers in positions 5 and 10. Board B will have the jumpers in positions 4 and 9.

| RD EN | R5 | R4 | R3 | R2 | R1 | RO | READ/ CHANNEL | WR EN | W5 | W4 | W3 | W2 | W1 | Wo | WRITE/ CHANNEL |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| 1 |  |  |  |  |  |  | N.C. | 1 |  |  |  |  |  |  | N.C. |
|  | 1 |  |  |  |  |  | N.C. |  | 1 | X |  |  | X |  | N.C. |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | CHO/A | 0 | 0 | 0 | 0 | 0 | 0 | 0 | CHO/A |
| 0 | 0 | 0 | 0 | 0 | 0 | 1 | CH1/A | 0 | 0 | 0 | 0 | 0 | 0 | 1 | CH1/A |
| 0 | 0 | 0 | 0 | 0 | 1 | 0 | CH2/A | 0 | 0 | 0 | 0 | 0 | 1 | 0 | CH2/A |
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | CH3/A | 0 | 0 | 0 | 0 | 0 | 1 | 1 | CH3/A |
| 0 | 0 | 0 | 0 | 1 | 0 | 0 | CH4/A | 0 | 0 | 0 | 0 | 1 | 0 | 0 | CH4/A |
| 0 | 0 | 0 | 0 | 1 | 0 | 1 | CH5/A | 0 | 0 | 0 | 0 | 1 | 0 | 1 | CH5/A |
| 0 | 0 | 0 | 0 | 1 | 1 | 0 | CH6/A | 0 | 0 | 0 | 0 | 1 | 1 | 0 | CH6/A |
| 0 | 0 | 0 | 0 | 1 | 1 | 1 | CH7/A | 0 | 0 | 0 | 0 | 1 | 1 | 1 | CH7/A |
| 0 | 0 | 0 | 1 | 0 | 0 | 0 | CH8/A | 0 | 0 | 0 | 1 | 0 | 0 | 0 | CH8/A |
| 0 | 0 | 0 | 1 | 0 | 0 | 1 | CH9/A | 0 | 0 | 0 | 1 | 0 | 0 | 1 | CH9/A |
| 0 | 0 | 0 | 1 | 0 | 1 | 0 | CH10/A | 0 | 0 | 0 | 1 | 0 | 1 | 0 | CH10/A |
| 0 | 0 | 0 | 1 | 0 | 1 | 1 | CH11/A | 0 | 0 | 0 | 1 | 0 | 1 | 1 | CH11/A |
| 0 | 0 | 0 | 1 | 1 | 1 | 0 | CH12/A | 0 | 0 | 0 | 1 | 1 | 1 | 0 | CH12/A |
| 0 | 0 | 0 | 1 | 1 | 0 | 1 | CH13/A | 0 | 0 | 0 | 1 | 1 | 0 | 1 | CH13/A |
| 0 | 0 | 0 | 1 | 1 | 1 | 0 | CH14/A | 0 | 0 | 0 | 1 | 1 | 1 | 0 | CH14/A |
| 0 | 0 | 0 | 1 | 1 | 1 | 1 | CH15/A | 0 | 0 | 0 | 1 | 1 | 1 | 1 | CH15/A |
| 0 | 0 | 1 | 0 | 0 | 0 | 0 | CHO/B | 0 | 0 | 1 | 0 | 0 | 0 | 0 | CHO/B |
| 0 | 0 | 1 | 0 | 0 | 0 | 1 | CH1/B | 0 | 0 | 1 | 0 | 0 | 0 | 1 | CH1/B |
| 0 | 0 | 1 | 0 | 0 | 1 | 0 | CH2/B | 0 | 0 | 1 | 0 | 0 | 1 | 0 | CH2/B |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 | CH3/B | 0 | 0 | 1 | 0 | 0 | 1 | 1 | CH3/B |
| 0 | 0 | 1 | 0 | 1 | 0 | 0 | CH4/B | 0 | 0 | 1 | 0 | 1 | 0 | 0 | CH4/B |
| 0 | 0 | 1 | 0 | 1 | 0 | 1 | CH5/B | 0 | 0 | 1 | 0 | 1 | 0 | 1 | CH5/B |
| 0 | 0 | 1 | 0 | 1 | 1 | 0 | CH6/B | 0 | 0 | 1 | 0 | 1 | 1 | 0 | CH6/B |
| 0 | 0 | 1 | 0 | 1 | 1 | 1 | CH7/B | 0 | 0 | 1 |  | 1 | 1 | 1 | CH7/B |
| 0 | 0 | 1 | 1 | 0 | 0 | 0 | CH8/B | 0 | 0 | 1 | 1 | 0 | 0 | 0 | CH8/B |
| 0 | 0 | 1 | 1 | 0 | 0 | 1 | CH9/B | 0 | 0 | 1 | 1 | 0 | 0 | 1 | CH9/B |
| 0 | 0 | 1 | 1 | 0 | 1 | 0 | CH10/B | 0 | 0 | 1 | 1 | 0 | 1 | 0 | CH10/B |
| 0 | 0 | 1 | 1 | 0 | 1 | 1 | CH11/B | 0 | 0 | 1 | 1 | 0 | 1 | 1 | CH11/B |
| 0 | 0 | 1 | 1 | 1 | 1 | 0 | CH12/B | 0 | 0 | 1 | 1 | 1 | 1 | 0 | CH12/B |
| 0 | 0 | 1 | 1 | 1 | 0 | 1 | CH13/B | 0 | 0 | 1 | 1 | 1 | 0 | 1 | CH13/B |
| 0 | 0 | 1 | 1 | 1 | 1 | 0 | CH14/B | 0 | 0 | 1 | 1 | 1 | 1 | 0 | CH14/B |
| 0 | 0 | 1 | 1 | 1 | 1 | 1 | CH15/B | 0 | 0 | 1 | 1 | 1 | 1 | 1 | CH15/B |

## 5B02 Logic Table - Triple-Board Application

A third board can be added to a dual application, and this will be called board "C." This board will have jumpers in location3and8.

| RD EN | R5 | R4 | R3 | R2 | R1 | RO | READ/ CHANNEL | WR EN | W5 | W4 | W3 | W2 | W1 | Wo | WRITE/ CHANNEL |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| 1 | X | X |  |  | X | X | N.C. | 1 | X | X | X | .X |  | X | N.C. |
|  | 1 | 1 | X | X | X | X | N.C. |  | 1 | 1 | X | X | X | X | N.C. |
| 0 | 1 | 0 | 0 | 0 | 0 | 0 | CHO/C | 0 | 1 | 0 | 0 | 0 | 0 | 0 | CH0/C |
| 0 | 1 | 0 | 0 | 0 | 0 | 1 | CH1/C | 0 | 1 | 0 | 0 | 0 | 0 | 1 | CH1/C |
| 0 | 1 | 0 | 0 | 0 | 1 | 0 | CH2/C | 0 | 1 | 0 | 0 | 0 | 1 | 0 | CH2/C |
| 0 | 1 | 0 | 0 | 0 | 1 | 1 | CH3/C | 0 | 1 | 0 | 0. | 0 | 1 | 1 | CH3/C |
| 0 | 1 | 0 | 0 | 1 | 0 | 0 | CH4/C | 0 | 1 | 0 | 0 | 1 | 0 | 0 | CH4/C |
| 0 | 1 | 0 | 0 | 1 | 0 | 1 | CH5/C | 0 | 1 | 0 | 0 | 1 | 0 | 1 | CH5/C |
| 0 | 1 | 0 | 0 | 1 | 1 | 0 | CH6/C | 0 | 1 | 0 | 0 | 1 | 1 | 0 | CH6/C |
| 0 | 1 | 0 | 0 | 1 | 1 | 1 | CH7/C | 0 | 1 | 0 | 0 | 1 | 1 | 1 | CH7/C |
| 0 | 1 | 0 | 1 | 0 | 0 | 0 | CH8/C | 0 | 1 | 0 | 1 | 0 | 0 | 0 | CH8/C |
| 0 | 1 | 0 | 1 | 0 | 0 | 1 | CH9/C | 0 | 1 | 0 | 1 | 0 | 0 | 1 | CH9/C |
| 0 | 1 | 0 | 1 | 0 | 1 | 0 | CH10/C | 0 | 1 | 0 | 1 | 0 | 1 | 0 | CH10/C |
| 0 | 1 | 0 | 1 | 0 | 1 | 1 | CH11/C | 0 | 1 | 0 | 1 | 0 | 1 | 1 | CH11/C |
| 0 | 1 | 0 | 1 | 1 | 0 | 0 | CH12/C | 0 | 1 | 0 | 1 | 1 | 0 | 0 | CH12/C |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 | CH13/C | 0 | 1 | 0 | 1 | 1 | 0 | 1 | CH13/C |
| 0 | 1 | 0 | 1 | 1 | 1 | 0 | CH14/C | 0 | 1 | 0 | 1 | 1 | 1 | 0 | CH14/C |
| 0 | 1 | 0 | 1 | 1 | 1 | 1 | CH15/C | 0 | 1 | 0 | 1 | 1 | 1 | 1 | CH15/C |

## 5B02 LogicTable -Addition of Fourth Board

The addition of the fourth board (board "D") will utilize jumper positions 2 and 7.

| RD | EN R5 | R4 | R3 | R2 | R1 | RO | READ/ CHANNEL | WR REN | W5 | W4 | W3 | W2 | W1 | wo | WRITE/ CHANNEL |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| 1 | X | X | X | X | X | X | N.C. | 1 | X | X | X | X | X | X | N.C. |
| 0 | 1 | 1 | 0 | 0 | 0 | 0 | CHO/D | 0 | 1 | 1 | 0 | 0 | 0 | 0 | CHO/D |
| 0 | 1 | 1 | 0 | 0 | 0 | 1 | CH1/D | 0 | 1 | 1 | 0 | 0 | 0 | 1 | CH1/D |
| 0 | 1 | 1 | 0 | 0 | 1 | 0 | CH2/D | 0 | 1 | 1 | 0 | 0 | 1 | 0 | CH2/D |
| 0 | 1 | 1 | 0 | 0 | 1 | 1 | CH3/D | 0 | 1 | 1 | 0 | 0 | 1 | 1 | CH3/D |
| 0 | 1 | 1 | 0 | 1 | 0 | 0 | CH4/D | 0 | 1 | 1 | 0 | 1 | 0 | 0 | CH4/D |
| 0 | 1 | 1 | 0 | 1 | 0 | 1 | CH5/D | 0 | 1 | 1 | 0 | 1 | 0 | 1 | CH5/D |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 | CH6/D | 0 | 1 | 1 | 0 | 1 | 1 | 0 | CH6/D |
| 0 | 1 | 1 | 0 | 1 | 1 | 1 | CH7/D | 0 | 1 | 1 | 0 | 1 | 1 | 1 | CH7/D |
| 0 | 1 | 1 | 1 | 0 | 0 | 0 | CH8/D | 0 | 1 | 1 | 1 | 0 | 0 | 0 | CH8/D |
| 0 | 1 | 1 | 1 | 0 | 0 | 1 | CH9/D | 0 | 1 | 1 | 1 | 0 | 0 | 1 | CH9/D |
| 0 | 1 | 1 | 1 | 0 | 1 | 0 | CH10/D | 0 | 1 | 1 | 1 | 0 | 1 | 0 | CH10/D |
| 0 | 1 | 1 | 1 | 0 | 1 | 1 | CH11/D | 0 | 1 | 1 | 1 | 0 | 1 | 1 | CH11/D |
| 0 | 1 | 1 | 1 | 1 | 0 | 0 | CH12/D | 0 | 1 | 1 | 1 | 1 | 0 | 0 | CH12/D |
| 0 | 1 | 1 | 1 | 1 | 0 | 1 | CH13/D | 0 | 1 | 1 | 1 | 1 | 0 | 1 | CH13/D |
| 0 | 1 | 1 | 1 | 1 | 1 | 0 | CH14/D | 0 | 1 | 1 | 1 | 1 | 1 | 0 | CH14/D |
| 0 | 1 | 1 | 1 | 1 | 1 | 1 | CH15/D | 0 | 1 | 1 | 1 | 1 | 1 | 1 | CH15/D |

## Appendix D 5B37 Transfer Function

## Calculating the Output Voltage of a 5B37

The output voltage of a 5B37 thermocouple signal conditioner can be calculated by knowing: (a) the thermocouple input voltage at the measurement temperature; (b) the thermocouple input signal at the minimum point of the 5B37 module temperature range; and (c) the 5B37 gain.

## Transfer Equation for 5B37

To determine the output voltage from a 5B37 module, use the following equation:

<!-- formula-not-decoded -->

where,

- 1 - Vour is the 5B37 module output (in volts)
- 2 - T.C. Output is the thermocouple output voltage (in m V) at the temperature being measured
- 3 - Vz is the thermocouple output voltage in mV) at the minimum temperature span specified forthe5B37module
- 4 - GAIN is the throughput gain (in V/mV) of the 5B37module

| 5B37 Model | J-01 K-02 | T-03 | E-04 | R-05 | S-05 | B-06 | N-08 |
| - | - | - | - | - | - | - | - |
| Temp (C) lo Range hl | -100 -100 760 1350 | -100 400 | 0 900 | 0 1750 | 0 1750 | 0 1800 | 0 1300 |
| Vout (V) lo Range  hi | 0 0 5 5 | 0 5 | 0 5 | 0 5 | 0 5 | 0 5 | 0 5 |
| VIn (mV) lo -4.632 Range hl 42.922 | -3.553 54.125 | -3.378 20.869 | 0 68.783 | 0 20.878 | 0 18.504 | 0 13.585 | 0 47.502 |
| Vin span 47.554 | 57.678 | 24.247 | 68.783 | 20.878 | 18.504 | 13.585 | 47.502 |
| Gain (V/mV) 0.105143 | 0.086688 | 0.206211 | 0.072692 | 0.239486 | 0.270211 | 0.368052 | 0.105258 |
| Vzero (mV) -4.632 | -3.553 | -3.378 | 0 | 0 | 0 | 0 | 0 |

The tableshowbelowprovides the thermocouple output voltage at the minimum temperature span of each 5B37 module (Vzero) and the 5B37 gain.

## Sensors Software Program

For assistance in determ ining a specific thermocouple output voltage at any temperature, you may contact the Analog Devices, Inc. Technical Support Group and request a copy of the SENSORS software program. This Windows software program provides a convenient reference to lookup tables of temperature sensing devices, including thermocouples, RTD's (Platinum, Nickel, and Copper), as well as thermistors. Functions are implemented in both directions (i.e., temperature to m V and mV to temperature), as well as in both °C and °F.

## Addendum to the 5B Series User's Manual

## Important Information

for use of the 5B Series Signal Conditioning Subsystems in RFI/EMI fields.

The 5B Series Signal Conditioning Subsystem has been tested and passed the stringent "heavy industrial" requirements of the European Union's have the CE (Communité Europeenne) mark on their label indicating their approval. Only products that comply with these directives can have the CE mark affixed. Only CE marked products can be sold in the EU starting on January 1, 1996.

In order to comply with the European Standards in a typical heavy industrial application we recommend the following setup:

1. The modules must be mounted on a standard iomation 5B backplane.
2. The 5B backplane must be mounted inside a standard metal cabinet which fully encloses the modules on all sides. The cabinet must be earth grounded at a convenient point and good electrical contact between all side panels must be assured.
3. All wiring must be routed through a metal conduit or wire chase (flexible or rigid).
4. The conduit must be earth grounded and electrically connected to the cabinet.
5. Due to the low input levels, it is recommended that all input, output and power lines be shielded. The wiring must be connected as described in Chapter 3 of this manual.

<!-- image -->

## CE CERTIFICATION TESTS

The 5B Series modules have been tested and certified according to the rigorous electromagnetic constrains of the EN50082-2 and EN50081-2 European Standards.

The testsperformed in accordance with thesestandardswere:

- Radiated RF Immunity - 80 MHz to 1000 MHz.
- Pulsed RF Immunity - 900 MHz, 50% Duty Cycle, 200 Hz.
- Conducted RF Immunity - 150 KHz to 80 MHz.
- Magnetic Field Immunity - 50 Hz.
- Fast Transient Immunity.
- ESD Immunity, Contact Method.
- ESD Immunity, Air Discharge Method.
- Voltage Surge Immunity.
- Emissions.

When used according to these installation directions, any errors caused by EMI/RFI interference will be less than 0.1% of the full scale 5B measure-. ment range (typical @ 25°C), for field strengths up to 10 V /M and frequencies up to 1 GHz.

## Statement of Warranty

Analog Devices warrants that the Products furnished under this the date of shipment. The Customer shall provide notice to Analog Devices defect. The sole obligation and liability of Analog Devices under this warranty shall be to repair or replace, at its option, without cost to the notice is given.

d  sa defective shall immediately be returned at the Customer's expense to the Customer at the expense of Analog Devices.

There shall be no warranty or liability for any products or parts which have been subject to misuse, accident, negligence, failure of electric power or determination of warranty eligibility shall be made by Analog Devices. If a warranty claim is considered invalid for any reason, the Customer will be in handling and shipping the returned item.

As to replacement parts supplied or repairs made during the original shall terminate with the termination of the warranty period with respect to the original product or part.

THEFOREGOINGWARRANTYCONSTITUTESANALOGDEVICES' SOLELIABILITYANDTHECUSTOMER'SSOLEREMEDYWITH RESPECT TO THE PRODUCTS ANDIS IN LIEU OF ALL OTHER WARRANTIES, LIABILITIES AND REMEDIES. EXCEPT AS THUS PROVIDED, ANALOG DEVICES DISCLAIMS ALL WARRANTIES, EXPRESSED OR IMPLIED, INCLUDING ANY WARRANTY OF MERCHANTABILITYORFITNESSFORAPARTICULARPURPOSE.

## 98-1323301 AC1364