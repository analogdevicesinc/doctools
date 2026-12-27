<!-- lastmod 2025-09-24 -->
## TMC-UPS-2A24V-A-EVAL Evaluation Board

Hardware Version V1.00 | Document Revision V1.01 · 2021-JUN-16

The TMC-UPS-2A24V-A-EVAL is a universal Power Stage for usage with TMC4671-Eval. It drives up to 2A of current and is tolerant to supply voltages up to 24V. It uses half bridge gate drivers and discrete MOSFETs as well as standard connectors for supply and motor connection. Current measurement is implemented by inline shunt amplifiers.

<!-- image -->

- Laboratory Automation

## Applications

- Manufacturing
- Robotics
- Semiconductor Handling
- Test &amp; Measurement
- PowerStagefortheTMC4671-EVAL

## Features

- 4independentHalf-Bridges with Gate Driver and Phase Current up to 2A RMS for driving a 2-phase stepper motor, or a 3-phase BLDC or a single phase DC motor.
- Supply for Gatedrivers and Shunt Amplifiers (zero current level = 5.0V/2)
- Main Supply Voltage (VM) up to 24V
- 2PhaseCurrentshuntamplifiersand oneforbottomshuntwith+/-2Ameasurement range
- Life Science
- Liquid Handling
- Factory Automation

## Simplified Block Diagram

<!-- image -->

©2021 TRINAMIC Motion Control GmbH &amp; Co. KG, Hamburg, Germany Terms of delivery and rights to technical change reserved. Download newest version at: www.trinamic.com

<!-- image -->

- Biotechnology

<!-- image -->

## Contents

| 1 | Getting Started | 3 |
| - | - | - |
| 2 | Hardware Information 2.1 Connectors . . . . . . . . . . . . . | 3 |
|  |  | 3 |
| 3 | Usage with own Motion Controller | 4 |
| 4 | Supply Voltage for Shunt Amplifiers | 5 |
| 5 | Revision History 5.1 Document . . . . . . . . | 6 |
|  | Revision | 6 |

<!-- image -->

## 1 Getting Started

Please assemble all components properly according to guidelines in the respective Motion Controller Evaluation Board Manual.

The TMC-UPS-2A24V-A-EVAL is a power stage module to be used in the TMC4671 Evaluation Kit. It is based on the TMC-UPS-2A24V-EVAL V1.10.

## 2 Hardware Information

The files can be downloaded from the evaluation boards' website directly at ❤/a116/a116♣/a115✿✴✴✇✇✇✳/a116/a114✐♥❛♠✐❝✳❝♦♠✴ /a115✉♣♣♦/a114/a116✴❡✈❛❧✲❦✐/a116/a115✴ .

All design files for our evaluation boards are available for free. We offer the original ECAD files, Gerber data, the BOM, and PDF copies. Typically, the ECAD files are in KiCAD format. Some (older) evaluation boards may only be available in Eagle, Altium, or PADS format. Please check schematics for Jumper settings and input/output connector description.

Note

## 2.1 Connectors

If files are missing on the website or something is wrong please send us a note.

The TMC-UPS-2A24V-A-EVAL provides a motor connector, a power supply connector and a Evaluation system compliant connector to a motion controller Evaluation board. Please check silk screen for correct motor connection.

<!-- image -->

Figure 1: 44 pin Motor Controller Connector

<!-- image -->

<!-- image -->

<!-- image -->

The evaluation board can be automatically recognized when Ident EEPROM is properly configured. This part is only needed on an Evaluation board for user convenience.

## 3 Usage with own Motion Controller

The TMC-UPS-2A24V-A-EVAL can be used with third party motor controller. In that case 5V needs to be supplied via the Motor Controller connector. SPI signals are not needed.

<!-- image -->

## 4 Supply Voltage for Shunt Amplifiers

Equipping both resistors will short supply voltages and probably damage the module. When using the TMC4670-EVAL or TMC8670-EVAL and selected supply voltage is 5V the ADC offset will not be at medium level and not the complete current range can be measured.

With resistors R33 and R34 the supply voltage for the shunt amplifiers can be changed. The default setting is R34 = 5V, which results in a zero current offset of 5.0V/2 = 2.5V as required by TMC4671-EVAL. When using the TMC4670-EVAL or TMC8670-EVAL, R33 should be placed (0R) and R34 should not be equipped to change the zero current offset to 3.3V/2 = 1.66V.

<!-- image -->

Figure 2: Power supply select for shunt amplifiers

<!-- image -->

## 5 Revision History

## 5.1 Document Revision

Version Date Author Description

| 1.00 | 2019-APR-15 | SK | Initial release. |
| - | - | - | - |
| 1.01 | 2021-JUN-16 | LH | Updated Evalboard image |

Table 1: Document Revision

<!-- image -->