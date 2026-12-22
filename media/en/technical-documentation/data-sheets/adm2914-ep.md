<!-- lastmod 2015-12-01 -->
<!-- image -->

## FEATURES

Quad UV/OV positive/negative supervisor Supervises up to 2 negative rails Adjustable UV and OV input thresholds High threshold accuracy over temperature: ±1.5% 1 V buffered reference output Open-drain UV and OV reset outputs Adjustable reset timeout Outputs guaranteed down to VCC of 1 V Glitch immunity 62 µA supply current 16-lead QSOP package

## ENHANCED PRODUCT FEATURES

Operating temperature range of -55°C to +125°C

## APPLICATIONS

Server supply monitoring FPGA/DSP core and I/O voltage monitoring Telecommunications equipment Medical equipment

## GENERAL DESCRIPTION

The ADM2914-EP is a quad voltage supervisory IC ideally suited for monitoring multiple rails in a wide range of applications.

Each monitored rail has two dedicated input pins, VHx and VLx, which allow each rail to be monitored for both overvoltage (OV) and undervoltage (UV) conditions. A common active low undervoltage (UV) and overvoltage (OV) pin is shared by each of the monitored voltage rails.

The ADM2914-EP includes a 1 V buffered reference output, REF, that acts as an offset when monitoring a negative voltage. The three-state SEL pin determines the polarity of the third and fourth inputs, that is, it configures the device to monitor positive or negative supplies.

## Quad UV/OV Positive/Negative Voltage Supervisor

[ADM2914-EP](http://www.analog.com/adm2914)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

09789-001

The device incorporates an internal shunt regulator that enables the device to be used in higher voltage systems. This feature requires a resistor to be placed between the main supply rail and the VCC pin to limit the current flow into the VCC pin to no greater than 10 mA. The ADM2914-EP uses the internal shunt regulator to regulate VCC if the supply line exceeds the absolute maximum ratings.

The ADM2914-EP offers a latching overvoltage output that can be cleared by toggling the LATCH input pin.

The ADM2914-EP is available in a 16-lead QSOP package. The device operates over the extended temperature range of -55°C to +125°C.

Additional application and technical information can be found in the ADM2914 data sheet.

## ADM2914-EP

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| Enhanced Product Features ............................................................ | 1 |
| Applications....................................................................................... | 1 |
| Functional Block Diagram .............................................................. | 1 |
| General Description......................................................................... | 1 |
| Revision History ............................................................................... | 2 |
| Specifications..................................................................................... | 3 |

## REVISION HISTORY

6/11-Revision 0: Initial Version

| Absolute Maximum Ratings ............................................................4 |
| - |
| ESD Caution...................................................................................4 |
| Pin Configuration and Function Descriptions..............................5 |
| Typical Performance Characteristics ..............................................6 |
| Outline Dimensions..........................................................................8 |
| Ordering Guide .............................................................................8 |

## SPECIFICATIONS

TA = -55°C to +125°C. Typical values at TA = 25°C, unless otherwise noted. VCC = 3.3 V , VLx = 0.45 V , VHx = 0.55 V , LATCH = VCC, SEL = VCC, unless otherwise noted.

Table 1.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| SHUNT REGULATOR |  |  |  |  |  |
| V CC Shunt Regulator Voltage, V SHUNT | 6.2 | 6.6 | 6.9 | V | I CC =5mA |
| V CC Shunt Regulator Load Regulation, ∆V SHUNT | 6.2 | 6.6 200 | 7.0 300 | V mV | T A = -55°C to +125°C I CC =2mAto10mA |
| SUPPLY |  |  |  |  |  |
| Supply Voltage, V CC 1 | 2.3 |  | V SHUNT | V |  |
| Minimum V CC Output Valid, V CCR(MIN) |  |  | 1 | V |  |
|  |  |  | 2.1 | V |  |
| Supply Undervoltage Lockout, V CC(UVLO) | 1.9 | 2 |  |  | V CC rising |
| Supply Undervoltage Lockout Hysteresis, ∆V CC(HYST) | 5 | 25 | 50 | mV |  |
| Supply Current, I CC |  | 62 | 100 | μA | V CC = 2.3 V to 6 V |
| REFERENCE OUTPUT |  |  |  |  |  |
| Reference Output Voltage, V REF | 0.985 | 1 | 1.015 | V | I VREF =±1mA |
|  | 0.985 | 1 | 1.020 | V | T A = -55°C to +125°C |
| UNDERVOLTAGE/OVERVOLTAGE CHARACTERISTICS |  |  |  |  |  |
| Undervoltage/Overvoltage Threshold, V UOT | 492.5 | 500 | 507.5 | mV |  |
| Undervoltage/Overvoltage Threshold to Output Delay, | 50 | 125 | 500 | μs | VHx = V UOT - 5 mVor VLx = V UOT +5mV |
| VHx, VLx Input Current, I VHL |  |  | ±15 | nA |  |
|  |  |  | ±30 | nA | T A = -55°C to +125°C |
| UV/OV Timeout Period, t UOTO | 6 | 8.5 | 12.5 | ms | C TIMER = 1 nF |
|  | 6 | 8.5 | 14 | ms | T A = -55°C to +125°C |
| OV LATCH CLEAR INPUT |  |  |  |  |  |
| OV Latch Clear Threshold Input High, V LATCH(IH) | 1.2 |  |  | V |  |
| OV Latch Clear Threshold Input Low, V LATCH(IL) |  |  | 0.8 | V |  |
| LATCH Input Current, I LATCH |  |  | ±1 | μA | V LATCH > 0.5 V |
| TIMER CHARACTERISTICS |  |  |  |  |  |
| TIMER Pull-Up Current, I TIMER(UP) | -1.3 | -2.1 | -2.8 | μA | V TIMER = 0 V |
|  | -1.2 | -2.1 | -2.8 | μA | T A = -55°C to +125°C |
| TIMER Pull-Down Current, I TIMER(DOWN) | 1.3 | 2.1 | 2.8 | μA | V TIMER = 1.6 V |
|  | 1.2 | 2.1 | 2.8 | μA | T A = -55°C to +125°C |
| TIMER Disable Voltage, V TIMER(DIS) | -180 | -270 |  | mV | Referenced to V CC |
| OUTPUT VOLTAGE |  |  |  |  |  |
| Output Voltage High, UV/OV, V OH | 1 |  |  | V | V CC = 2.3 V; I UV/OV = -1 μA |
| Output Voltage Low, UV/OV, V OL |  | 0.1 | 0.3 | V | V CC = 2.3 V; I UV/OV = 2.5mA |
|  |  | 0.01 | 0.15 | V | V CC = 1 V; I UV = 100 μA |
| THREE-STATE INPUT SEL |  |  |  |  |  |
| Low Level Input Voltage, V IL |  |  | 0.4 | V |  |
| High Level Input Voltage, V IH | 1.4 |  |  | V |  |
| Pin Voltage When Left in High-Z State, V Z | 0.7 | 0.9 | 1.1 | V | I SEL = ±10 μA |
|  | 0.6 | 0.9 | 1.2 | V | T A = -55°C to +125°C |
| SEL High, Low Input Current, I SEL |  |  | ±25 | μA |  |
| Maximum SEL Input Current, I SEL(MAX) |  |  | ±30 | μA | SEL tied to V CC orGND |

1 The maximum voltage on the VCC pin is limited by the input current. The VCC pin has an internal 6.5 V shunt regulator and, therefore, a low impedance supply greater than 6 V may exceed the maximum allowed input current. When operating from a higher supply than 6 V, always use a dropper resistor.

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| V CC | -0.3V to +6V |
| UV, OV | -0.3V to +16V |
| TIMER | -0.3V to (V CC + 0.3 V) |
| VLx, VHx, LATCH, SEL | -0.3V to +7.5V |
| I CC | 10mA |
| Reference Load Current (I REF ) | ±1mA |
| I UV , I OV | 10mA |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature Range | -55°C to +125°C |
| Lead Temperature (Soldering, 10 sec) | 300°C |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## Table 3. Thermal Resistance

| PackageType | θ JA | Unit |
| - | - | - |
| 16-Lead QSOP | 104 | °C/W |

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

Figure 2. ADM2914-EP Pin Configuration

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | VH1 | Voltage High Input 1 andVoltage High Input 2. If the voltage monitored byVH1 orVH2 drops below 0.5 V, an undervoltage condition is detected. Connect toV CC when not in use. |
| 3 | VH2 | Voltage High Input 1 andVoltage High Input 2. If the voltage monitored byVH1 orVH2 drops below 0.5 V, an undervoltage condition is detected. Connect toV CC when not in use. |
| 2 | VL1 | Voltage Low Input 1 and Voltage Low Input 2. If the voltage monitored by VL1 or VL2 rises above 0.5 V, an overvoltage condition is detected. Tie to GNDwhennot in use. |
| 4 | VL2 | Voltage Low Input 1 and Voltage Low Input 2. If the voltage monitored by VL1 or VL2 rises above 0.5 V, an overvoltage condition is detected. Tie to GNDwhennot in use. |
| 5 | VH3 | Voltage High Input 3 andVoltage High Input 4. The polarity of these inputs is determined by the state of the SEL pin.When the monitored input is configured as a positive voltage and the voltage monitored byVH3 orVH4 drops below 0.5 V, an undervoltage condition is detected. Conversely, when the input is configured as a negative voltage |
| 7 | VH4 | Voltage High Input 3 andVoltage High Input 4. The polarity of these inputs is determined by the state of the SEL pin.When the monitored input is configured as a positive voltage and the voltage monitored byVH3 orVH4 drops below 0.5 V, an undervoltage condition is detected. Conversely, when the input is configured as a negative voltage |
| 6 | VL3 | Voltage Low Input 3 and Voltage Low Input 4. The polarity of these inputs is determined by the state of the SEL pin. |
| 8 | VL4 | When the monitored input is configured as a positive voltage and the voltage monitored by VL3 or VL4 rises above 0.5 V, an overvoltage condition is detected. Conversely, when the input is configured as a negative voltage and the input rises above 0.5 V, an undervoltage condition is detected. Tie to GNDwhennot in use. |
| 9 | GND | Device Ground. |
| 10 | REF | Buffered Reference Output. This pin is a 1V reference that is used as an offset when monitoring negative voltages. This pin can source or sink 1 mAanddrive loads up to 1 nF. Larger capacitive loads may lead to instability. Leave unconnected when not in use. |
| 11 | OV | Overvoltage Reset Output. OV is asserted low if a negative polarity input voltage drops below its associated threshold or if a positive polarity input voltage exceeds its threshold. The ADM2914-EP allows OV to be latched low. This pin has a weak pull-up toVCC and can be pulled up to 16V externally. Leave this pin unconnected when |
| 12 | UV | Undervoltage Reset Output. UV is asserted low if a negative polarity input voltage exceeds its associated threshold or if a positive polarity input voltage drops below its threshold. UV is held low for an adjustable timeout period set by the external capacitor tied to the TIMER pin. The UV pin has a weak pull-up toV CC and can be pulled up to 16V externally via an external pull-up resistor. Leave this pin unconnected when not in use. |
| 13 | LATCH | OV Latch Bypass Input/Clear Pin.When pulled high, the OV latch is cleared.When held high, the OV output has the same delay and output characteristics as the UV output.When pulled low, the OV output is latched when asserted. |
| 14 | SEL | Input Polarity Select. This three-state input pin allows the polarity of VH3, VL3, VH4, and VL4 to be configured. Connect toV CC or GND, or leave open to select one of three possible input polarity configurations. |
| 15 | TIMER | Adjustable Reset Delay Timer. Connect an external capacitor to the TIMER pin to program the reset timeout delay. Refer to Figure 14 in the Typical Performance Characteristics section. Connect this pin toV CC to bypass the timer. |
| 16 | V CC | Supply Voltage.V CC operates as a direct supply for voltages up to 6V. For voltages greater than 6 V, it operates as a shunt regulator. A dropper resistor must be used in this configuration to limit the current to less than 10 mA.When used without the resistor, the voltage at this pin must not exceed 6 V. A 0.1 μF bypass capacitor or greater should be used. |

## Table 4. Pin Function Descriptions

## ADM2914-EP

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 3. Input Threshold Voltage vs. Temperature

<!-- image -->

Figure 4. Supply Current vs. Temperature

<!-- image -->

Figure 5. VCC Shunt Voltage vs. Temperature

<!-- image -->

Figure 6. VCC Shunt Voltage vs. ICC

Figure 7. Buffered Reference Voltage vs. Temperature

<!-- image -->

Figure 8. Transient Duration vs. Comparator Overdrive

<!-- image -->

<!-- image -->

Figure 9. UV/OV Timeout Period vs. Temperature

Figure 10. UV Output Voltage vs. VCC

<!-- image -->

Figure 11. UV Output Voltage vs. VCC

<!-- image -->

## ADM2914-EP

Figure 12. ISINK, I UV vs. VCC

<!-- image -->

09789-013

Figure 13. UV/OV Voltage Output Low vs. Output Sink Current

<!-- image -->

Figure 14. UV/OV Timeout Period vs. Capacitance

<!-- image -->

## ADM2914-EP

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MO-137-AB

CONTROLLING DIMENSIONS ARE IN INCHES; MILLIMETER DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 15. 16-Lead Shrink Small Outline Package [QSOP]

(RQ-16)

Dimensions shown in inches and (millimeters)

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADM2914-1SRQZEP | -55°C to +125°C | 16-Lead Shrink Small Outline Package [QSOP] | RQ-16 |
| ADM2914-1SRQZEP-R7 | -55°C to +125°C | 16-Lead Shrink Small Outline Package [QSOP] | RQ-16 |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

<!-- image -->

01-28-2008-A