<!-- lastmod 2018-07-30 -->
<!-- image -->

## Enhanced Product

## FEATURES

Ultralow voltage noise (0.1 Hz to 10 Hz): 1.2 µV p-p Superb temperature drift: 5 ppm/°C Low dropout operation (supply voltage headroom): 500 mV Supply voltage operating range: 3 V to 18 V High output source and sink current +10 mA and -5 mA, respectively

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications (AQEC standard) Military temperature range (-55°C to +125°C) Controlled manufacturing baseline 1 assembly/test site 1 fabrication site Product change notification

Qualification data available on request

## APPLICATIONS

Precision data acquisition systems High resolution data converters Battery-powered instrumentation Precision instruments Military communication Unmanned systems

Avionics

## GENERAL DESCRIPTION

The ADR441-EP 1 is a XFET® voltage reference featuring ultralow noise, high accuracy, and low temperature drift performance. Using Analog Devices, Inc., temperature drift curvature correction and extra implanted junction FET (XFET) technology, voltage change vs. temperature nonlinearity in the ADR441-EP is greatly minimized.

The XFET reference offers better noise performance than buried Zener references, and the XFET reference operates off low supply voltage headroom (500 mV). This combination of features makes the ADR441-EP ideally suited for precision signal conversion applications in high end data acquisition systems, military communication, and avionics applications.

1  Protected by U.S. Patent Number 5,838,192.

## Ultralow Noise, LDO XFET Voltage Reference with Current Sink and Source

[ADR441-EP](http://www.analog.com/ADR441?doc=ADR441-EP.pdf)

## TYPICAL APPLICATION CIRCUIT

<!-- image -->

The ADR441-EP has the capability to source up to +10 mA of output current and sink up to -5 mA. The device also comes with a trim terminal to adjust the output voltage over a 0.5% range without compromising performance.

The ADR441-EP is available in an 8-lead, narrow SOIC package. The ADR441-EP is specified over the military temperature range of -55°C to +125°C. Additional application and technical information can be found in the ADR441 data sheet.

## [ADR441-EP](http://www.analog.com/ADR441?doc=ADR441-EP.pdf)

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Enhanced Product Features ............................................................ 1 |
| Applications....................................................................................... 1 |
| Typical Application Circuit ............................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Electrical Characteristics............................................................. |

## REVISION HISTORY

7/2018-Revision 0: Initial Version

## Enhanced Product

| Absolute Maximum Ratings ............................................................4 |
| - |
| Thermal Resistance.......................................................................4 |
| ESD Caution...................................................................................4 |
| Pin Configuration and Function Descriptions..............................5 |
| Typical Performance Characteristics ..............................................6 |
| Outline Dimensions..........................................................................8 |
| Ordering Guide .............................................................................8 |

## SPECIFICATIONS ELECTRICAL CHARACTERISTICS

VIN = 3 V to 18 V, TA = 25°C, and input capacitance (CIN) = output capacitance (COUT) = 0.1 µF, unless otherwise noted.

## Table 1.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| OUTPUTVOLTAGE | V OUT |  | 2.499 | 2.500 | 2.501 | V |
| INITIAL ACCURACY | V OERR |  |  |  | ±1 0.04 | mV % |
| TEMPERATURE DRIFT | TCV OUT | -55°C <T A < +125°C |  | 1 | 5 | ppm/°C |
| REGULATION Line Load | ∆V OUT /∆V IN ∆V OUT /∆I LOAD ∆V OUT /∆I LOAD | -55°C <T A < +125°C Load current (I LOAD )=0mAto10mA,V IN = 4V, -55°C <T A < +125°C I LOAD = 0mAto-5mA,V IN = 4V, -55°C <T A < +125°C | -50 -50 | 10 | 20 +50 | ppm/V ppm/mA ppm/mA |
| OUTPUT CURRENT CAPACITY Sourcing Sinking | I LOAD |  |  | 10 -5 | +50 | mA mA |
| QUIESCENT CURRENT | I IN | No load, -55°C <T A < +125°C |  | 3 | 3.75 | mA |
| VOLTAGE NOISE | e N p-p | 0.1 Hz to 10 Hz 1 kHz |  | 1.2 |  | µV p-p |
| Density | e N |  |  | 48 |  | nV/√Hz |
| TURN-ON SETTLINGTIME | t R |  |  | 10 |  | µs |
| LONG-TERM STABILITY 1 OUTPUTVOLTAGE HYSTERESIS | ∆V OUT V OUT_HYS | 1000 hours |  | 50 70 |  | ppm ppm |
| RIPPLE REJECTION RATIO | RRR | Input frequency (f IN ) = 1 kHz |  | -80 |  | dB |
| SHORT CIRCUITTO GND | I SC |  |  | 27 |  |  |
| SUPPLYVOLTAGE OperatingRange | V IN |  | 3 500 |  | 18 | mA V |

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 2.

| Parameter | Rating |
| - | - |
| Supply Voltage | 20V |
| Output Short-Circuit Duration toGND | Indefinite |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature Range | -55°C to +125°C |
| Junction Temperature Range | -65°C to +150°C |
| Lead Temperature, Soldering (60 sec) | 300°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

Thermal performance is directly linked to printed circuit board (PCB) design and operating environment. Careful attention to PCB thermal design is required.

θJA is the natural convection junction to ambient thermal resistance measured in a one cubic foot sealed enclosure.

θJC is the junction to case thermal resistance.

## Table 3. Thermal Resistance

| PackageType 1 | θ JA | θ JC | Unit |
| - | - | - | - |
| R-8 | 130 | 43 | °C/W |

1  Thermal impedance simulated values are based on a JEDEC 2S2P thermal test board. See JEDEC JESD-51.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

Figure 2. Pin Configuration

Table 4. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 8 | DNC | Do Not Connect. Do not connect to these pins. |
| 2 | V IN | Input Voltage Connection. |
| 3, 7 | NIC | Not Internally Connected. These pins are not connected internally. |
| 4 | GND | Ground. |
| 5 | TRIM | Output Voltage Trim. |
| 6 | V OUT | Output Voltage. |

## TYPICAL PERFORMANCE CHARACTERISTICS

VIN = 7 V, TA = 25°C, and CIN = COUT = 0.1 µF, unless otherwise noted.

17030-003

<!-- image -->

Figure 3. Output Voltage vs. Temperature

<!-- image -->

Figure 4. Supply Current vs. Input Voltage for Various Temperatures

Figure 5. Supply Current vs. Temperature

<!-- image -->

Figure 6. Line Regulation vs. Temperature

<!-- image -->

17030-011

Figure 7. Load Regulation vs. Temperature for Various Input Voltages

<!-- image -->

Figure 8. Supply Voltage Headroom vs. Load Current for Various Temperatures

<!-- image -->

<!-- image -->

Figure 9. Minimum Headroom vs. Temperature

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MS-012-AA

CONTROLLING DIMENSIONS ARE IN MILLIMETERS; INCH DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF MILLIMETER EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 10. 8-Lead Standard Small Outline Package [SOIC\_N] Narrow Body

(R-8)

Dimensions shown in millimeters and (inches)

|  |  | Initial Accuracy | Initial Accuracy | Temperature |  |  | Package |
| - | - | - | - | - | - | - | - |
| Model 1 | OutputVoltage (V) | ±mV | % | Drift (ppm/°C) | Temperature Range | Package Description | Option |
| ADR441TRZ-EP | 2.500 | 1 | 0.04 | 5 | -55°C to +125°C | 8-Lead SOIC_N | R-8 |
| ADR441TRZ-EP-R7 | 2.500 | 1 | 0.04 | 5 | -55°C to +125°C | 8-Lead SOIC_N | R-8 |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

<!-- image -->

012407-A