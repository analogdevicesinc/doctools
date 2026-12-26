<!-- lastmod 2015-12-01 -->
<!-- image -->

## Data Sheet

## FEATURES

Complete supervisory and sequencing solution for up to 10 supplies

Extended temperature range: -40°C to +105°C

10 supply fault detectors enable supervision of supplies to &lt;0.5% accuracy at all voltages at 25°C

- &lt;1.0% accuracy across all voltages and temperatures
- 5 selectable input attenuators allow supervision of supplies to 14.4 V on VH
- 6 V on VP1 to VP4 (VPx)
- 5 dual-function inputs, VX1 to VX5 (VXx)

High impedance input to supply fault detector with thresholds between 0.573 V and 1.375 V

General-purpose logic input

10 programmable driver outputs, PDO1 to PDO10 (PDOx)

Open-collector with external pull-up

Push/pull output, driven to VDDCAP or VPx

Open collector with weak pull-up to VDDCAP or VPx

Internally charge-pumped high drive for use with external N-FET (PDO1 to PDO6 only)

Sequencing engine (SE) implements state machine control of PDOx outputs

State changes conditional on input events

Enables complex control of boards

Power-up and power-down sequence control

Fault event handling

Interrupt generation on warnings

Watchdog function can be integrated in SE

Program software control of sequencing through SMBus

Complete voltage margining solution for 6 voltage rails

12-bit ADC for readback of all supervised voltages

1 internal and 2 external temperature sensors Reference input (REFIN) has 2 input options

Driven directly from 2.048 V (±0.25%) REFOUT pin More accurate external reference for improved ADC performance

Device powered by the highest of VPx, VH for improved redundancy

User EEPROM: 256 bytes Industry-standard, 2-wire bus interface (SMBus) Guaranteed PDO low with VH, VPx = 1.2 V

Available in 40-lead, 6 mm × 6 mm LFCSP package

For more information about the ADM1063 register map, refer to the AN-698 Application Note at www.analog.com.

## [Document Feedback](https://form.analog.com/Form_Pages/feedback/documentfeedback.aspx?doc=ADM1063-EP.pdf&product=ADM1063-EP&rev=A)

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However ,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No lic ense is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

## Multisupply Supervisor/Sequencer with

## ADC and Temperature Monitoring

[ADM1063-EP](http://www.analog.com/ADM1063?doc=ADM1063.pdf)

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

## APPLICATIONS

Central office systems Servers/routers Multivoltage system line cards DSP/FPGA supply sequencing In-circuit testing of margined supplies

## GENERAL DESCRIPTION

The ADM1063-EP is a configurable supervisory/sequencing device that offers a single-chip solution for supply monitoring and sequencing in multiple supply systems. In addition to these functions, the ADM1063-EP integrates a 12-bit ADC that can be used to accurately read back up to 12 separate voltages.

The device also provides up to 10 programmable inputs for monitoring undervoltage faults, overvoltage faults, or out-ofwindow faults on up to 10 supplies. In addition, 10 programmable outputs can be used as logic enables. Six of these programmable outputs can provide up to a 12 V output for driving the gate of an N-FET that can be placed in the path of a supply.

## ADM1063-EP

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Functional Block Diagram .............................................................. 1 |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Detailed Block Diagram .................................................................. 3 |
| Specifications..................................................................................... 4 |
| Absolute Maximum Ratings............................................................ 7 |

## REVISION HISTORY

8/13-Rev. 0 to Rev. A

Changes to Serial Bus Timing Parameters; Table 1  ...................... 6

Updated Outline Dimensions ....................................................... 12

5/10-Revision 0: Initial Version

| Thermal Resistance.......................................................................7 |
| - |
| ESD Caution...................................................................................7 |
| Pin Configuration and Function Descriptions..............................8 |
| Typical Performance Characteristics ..............................................9 |
| Outline Dimensions....................................................................... 12 |
| Ordering Guide .......................................................................... 12 |

## Data Sheet

Temperature measurement is possible with the ADM1063-EP. The device contains one internal temperature sensor and two pairs of differential inputs for remote thermal diodes. These are measured by the 12-bit ADC.

The logical core of the device is a sequencing engine. This statemachine-based construction provides up to 63 different states. This design enables very flexible sequencing of the outputs based on the condition of the inputs.

## DETAILED BLOCK DIAGRAM

Figure 2.

<!-- image -->

## ADM1063-EP

The device is controlled via configuration data that can be programmed into an EEPROM. The entire configuration can be programmed using an intuitive GUI-based software package provided by Analog Devices, Inc.

Full details about this enhanced product are available in the ADM1063 data sheet, which should be consulted in conjunction with this data sheet.

09116-002

## SPECIFICATIONS

VH = 3.0 V to 14.4 V 1 , VPx = 3.0 V to 6.0 V 1 , TA = -40°C to +105°C, unless otherwise noted.

Table 1.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| POWER SUPPLY ARBITRATION |  |  |  |  |  |
| VH, VPx | 3.0 |  |  | V | Minimum supply required on one of VH, VPx |
| VPx |  |  | 6.0 | V | MaximumVDDCAP = 5.1 V, typical |
| VH |  |  | 14.4 | V | VDDCAP = 4.75V |
| VDDCAP | 2.7 | 4.75 | 5.4 | V | Regulated LDO output |
| C VDDCAP | 10 |  |  | µF | Minimum recommended decoupling capacitance |
| POWER SUPPLY |  |  |  |  |  |
| Supply Current, I VH , I VPx |  | 4.2 | 6 | mA | VDDCAP = 4.75 V, PDO1 to PDO10 off, ADC off |
| Additional Currents |  |  |  |  |  |
| All PDOFET Drivers On |  | 1 |  | mA | VDDCAP = 4.75 V, PDO1 to PDO6loaded with 1 µA each, PDO7 to PDO10 off |
| Current Available fromVDDCAP |  |  | 2 | mA | Maximum additional load that can be drawn from all PDO pull-ups toVDDCAP |
| ADC Supply Current |  | 1 |  | mA | Running round-robin loop |
| EEPROM Erase Current |  | 10 |  | mA | 1 ms duration only,VDDCAP = 3V |
| SUPPLY FAULT DETECTORS |  |  |  |  |  |
| VH Pin |  |  |  |  |  |
| Input Impedance |  | 52 |  | kΩ |  |
| Input Attenuator Error |  | ±0.05 |  | % | Midrange and high range |
| Detection Ranges |  |  |  |  |  |
| High Range | 6 |  | 14.4 | V |  |
| Midrange | 2.5 |  | 6 | V |  |
| VPx Pins |  |  |  |  |  |
| Input Impedance |  | 52 |  | kΩ |  |
| Input Attenuator Error |  | ±0.05 |  | % | Low range and midrange |
| Detection Ranges |  |  |  |  |  |
| Midrange | 2.5 |  | 6 | V |  |
| Low Range | 1.25 |  | 3 | V |  |
| Ultralow Range | 0.573 |  | 1.375 | V | No input attenuation error |
| VXx Pins |  |  |  |  |  |
| Input Impedance | 1 |  |  | MΩ |  |
| Detection Range |  |  |  |  |  |
| Ultralow Range | 0.573 |  | 1.375 | V | No input attenuation error |
| Absolute Accuracy |  |  | ±1 | % | VREF error +DACnonlinearity+comparator offset error+ input attenuation error |
| Threshold Resolution |  | 8 |  | Bits |  |
| Digital Glitch Filter |  | 0 |  | µs | Minimum programmable filter length |

## Data Sheet

## ADM1063-EP

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| ANALOG-TO-DIGITAL CONVERTER |  |  |  |  |  |
| Signal Range | 0 |  | V REFIN | V | The ADC can convert signals presented to the VH, VPx, andVXx pins; VPx andVH input signals are attenuated depending on the selected range; a signal at the pin corresponding to the selected range is from 0.573V to 1.375V at the ADC input |
| Input ReferenceVoltage on REFIN Pin,V REFIN |  | 2.048 |  | V |  |
| Resolution |  |  |  |  |  |
|  |  | 12 |  | Bits |  |
| INL |  |  | ±2.5 | LSB | Endpoint corrected,V REFIN = 2.048V |
| Gain Error |  |  | ±0.05 | % | V REFIN = 2.048V |
| Conversion Time |  | 0.44 |  | ms | One conversion on one channel averaging |
|  |  | 84 |  | ms | All 12 channels selected, 16× enabled |
| Offset Error |  |  | ±2 | LSB | V REFIN = 2.048V |
| Input Noise |  | 0.25 |  | LSBrms | Direct input (no attenuator) |
| TEMPERATURE SENSOR 2 |  |  |  |  |  |
| Local Sensor Accuracy |  | ±3 |  | °C | VDDCAP = 4.75V |
| Local Sensor Supply Voltage Coefficient |  | -1.7 |  | °C/V |  |
| Remote Sensor Accuracy |  | ±3 |  | °C | VDDCAP = 4.75V |
| Remote Sensor SupplyVoltage Coefficient |  | -3 |  | °C |  |
| Remote Sensor Current Source |  | 200 |  | µA | High level |
|  |  | 12 |  | µA | Low level |
| Temperature for Code 0x800 |  | 0 |  | °C | VDDCAP = 4.75V |
| Temperature for Code 0xC00 |  | 128 |  | °C | VDDCAP = 4.75V |
| Temperature Resolution per Code |  | 0.125 |  | °C |  |
| REFERENCE OUTPUT |  |  |  |  |  |
| Reference Output Voltage | 2.043 | 2.048 | 2.053 | V | No load |
| Load Regulation |  | -0.25 |  | mV | Sourcing current, I DACxMAX = -100 µA |
|  |  | 0.25 |  | mV | Sinking current, I DACxMAX = 100 µA Capacitor required for decoupling, stability |
| Minimum Load Capacitance PSRR | 1 | 60 |  | µF dB | DC |
| PROGRAMMABLE DRIVER OUTPUTS |  |  |  |  |  |
| HighVoltage (ChargePump)Mode (PDO1 to PDO6) |  |  |  |  |  |
| Output Impedance |  | 500 |  | kΩ |  |
| V OH | 11 | 12.5 | 14 | V | I OH = 0 µA |
|  | 10.5 | 12 | 13.5 | V | I OH = 1 µA |
| I OUTAVG |  | 20 |  | µA | 2V<V OH < 7V |
| Standard (Digital Output) Mode (PDO1 to PDO10) |  |  |  |  |  |
| V OH | 2.4 |  | 4.5 | V V | V PU (pull-up toVDDCAP orVPx)= 2.7 V, I OH = 0.5mA V PU toVPx = 6.0 V, I OH =0mA |
|  | V PU -0.3 |  |  | V | V PU ≤ 2.7 V, I OH = 0.5mA |
| V OL | 0 |  | 0.50 | V | I OL =20mA |
| I OL 3 |  |  | 20 | mA | Maximum sink current per PDOx pin |
| I SINK 3 |  |  | 60 | mA | Maximum total sink for all PDOx pins |
| R PULL-UP | 19 | 20 | 29 | kΩ | Internal pull-up |
| I SOURCE (VPx) 3 |  |  | 2 | mA | Current load on anyVPx pull-ups, that is, total source current available through any number of PDOx pull-up switches configured onto any one VPx pin |
| Three-State Output Leakage Current |  |  | 10 | µA | V PDO = 14.4V |
| Oscillator Frequency | 90 | 100 | 110 | kHz | All on-chip time delays derived from this clock |

## ADM1063-EP

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| DIGITAL INPUTS (VXx, A0, A1) |  |  |  |  |  |
| Input HighVoltage,V IH | 2.0 |  |  | V | MaximumV IN = 5.5V |
| Input LowVoltage,V IL |  |  | 0.8 | V | MaximumV IN = 5.5V |
| Input High Current, I IH | -1 |  |  | µA | V IN = 5.5V |
| Input Low Current, I IL |  |  | 1 | µA | V IN = 0V |
| Input Capacitance |  | 5 |  | pF |  |
| Programmable Pull-Down Current, I PULL-DOWN |  | 20 |  | µA | VDDCAP = 4.75 V, T A = 25°C if known logic state is required |
| SERIAL BUS DIGITAL INPUTS (SDA, SCL) |  |  |  |  |  |
| Input High Voltage,V IH | 2.0 |  |  | V |  |
| Input LowVoltage,V IL |  |  | 0.8 | V |  |
| Output LowVoltage,V OL 3 |  |  | 0.4 | V | I OUT = -3.0mA |
| SERIAL BUSTIMING 4 |  |  |  |  |  |
| Clock Frequency, f SCLK |  |  | 400 | kHz |  |
| Bus Free Time, t BUF | 1.3 |  |  | µs |  |
| Start Setup Time, t SU;STA | 0.6 |  |  | µs |  |
| Stop Setup Time, t SU;STO | 0.6 |  |  | µs |  |
| Start Hold Time, t HD;STA | 0.6 |  |  | µs |  |
| SCL LowTime, t LOW | 1.3 |  |  | µs |  |
| SCL HighTime, t HIGH | 0.6 |  |  | µs |  |
| SCL, SDA Rise Time, t R |  |  | 300 | ns |  |
| SCL, SDA Fall Time, t F |  |  | 300 | ns |  |
| Data Setup Time, t SU;DAT | 100 |  |  | ns |  |
| Data Hold Time, t HD;DAT | 5 |  |  | ns |  |
| Input Low Current, I IL |  |  | 1 | µA | V IN = 0V |
| SEQUENCING ENGINETIMING |  |  |  |  |  |
| State Change Time |  | 10 |  | µs |  |

## ABSOLUTE MAXIMUM RATINGS

## Table 2.

| Parameter | Rating |
| - | - |
| Voltage onVH Pin | 16V |
| Voltage onVPx Pins | 7V |
| Voltage onVXx Pins | -0.3V to +6.5V |
| Voltage on A0, A1 Pins | -0.3V to +7V |
| Voltage on REFIN, REFOUT Pins | 5V |
| Voltage onVDDCAP,VCCP Pins | 6.5V |
| Voltage on PDOx Pins | 16V |
| Voltage on SDA, SCL Pins | 7V |
| VoltageonGND,AGND,PDOGND,REFGNDPins | -0.3V to +0.3V |
| Voltage on DxN, DxP Pins | -0.3V to +5V |
| Input Current at Any Pin | ±5mA |
| Package Input Current | ±20mA |
| Maximum Junction Temperature (T J max) | 150°C |
| Storage Temperature Range | -65°C to+150°C |
| Lead Temperature (Soldering Vapor Phase, 60 sec) | 215°C |
| ESD Rating, All Pins | 2000V |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## THERMAL RESISTANCE

θJA is specified for the worst-case conditions, that is, a device soldered in a circuit board for surface-mount packages.

## Table 3. Thermal Resistance

| PackageType | θ JA | Unit |
| - | - | - |
| 40-Lead LFCSP | 26.5 | °C/W |

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 3. Pin Configuration

<!-- image -->

Table 4. Pin Function Descriptions

| Pin No. | Mnemonic |
| - | - |
| 1 to 5 | VX1 toVX5 (VXx) |
| 6 to 9 | VP1 toVP4 (VPx) |
| 10 | VH |
| 11 | AGND (In a typical application, all ground pins are connected together.) |
| 12 | REFGND (In a typical application, all ground pins are connected together.) |
| 13 | REFIN |
| 14 | REFOUT |
| 15, 16, 19, 20 | NC |
| 17 | SCL |
| 18 | SDA |
| 21to 30 | PDO10toPDO1 |
| 31 | PDOGND (In a typical application, all ground pins are connected together.) |
| 32 | VCCP |
| 33 | A0 |
| 34 | A1 |
| 35 | D2N |
| 36 | D2P |
| 37 | D1N |
| 38 | D1P |
| 39 | VDDCAP |
| 40 | GND(In a typical application, all ground pins are connected together.) |
| EPAD | Exposed pad.This padis anoconnect(NC). If possible, this padshouldbesolderedto the boardfor improved mechanical stability. |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

<!-- image -->

Figure 5. VVDDCAP vs. VVH

<!-- image -->

Figure 6. IVP1 vs. VVP1 (VP1 as Supply)

<!-- image -->

Figure 7. IVP1 vs. VVP1 (VP1 Not as Supply)

Figure 8. IVH vs. VVH (VH as Supply)

<!-- image -->

Figure 9. IVH vs. VVH (VH Not as Supply)

<!-- image -->

## ADM1063-EP

<!-- image -->

Figure 10. Charge-Pumped VPDO1 (FET Drive Mode) vs. ILOAD

<!-- image -->

Figure 11. VPDO1 (Strong Pull-Up to VPx) vs. ILOAD

<!-- image -->

Figure 12. VPDO1 (Weak Pull-Up to VPx) vs. ILOAD

<!-- image -->

Figure 13. DNL for ADC

Figure 14. INL for ADC

<!-- image -->

Figure 15. ADC Noise, Midcode Input, 10,000 Reads

<!-- image -->

## Data Sheet

Figure 16. REFOUT vs. Temperature

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

Figure 17. 40-Lead Lead Frame Chip Scale Package [LFCSP\_WQ] 6 mm × 6 mm Body, Very Thin Quad (CP-40-9) Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADM1063BCPZ-EP-RL7 | -40°C to +105°C | 40-Lead LFCSP_WQ | CP-40-9 |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

<!-- image -->

05-06-2011-A