<!-- lastmod 2018-05-07 -->
<!-- image -->

## Enhanced Product

## FEATURES

170 MSPS throughput rate Triple, 10-bit digital-to-analog converters (DACs) SFDR -70 dB at fCLK = 50 MHz; fOUT = 1 MHz -53 dB at fCLK = 140 MHz; fOUT = 40 MHz RS-343A-/RS-170-compatible output Complementary outputs DAC output current range: 2.0 mA to 26.5 mA TTL-compatible inputs Internal reference: 1.235 V Single-supply 3.3 V operation 48-lead LFCSP package Low power dissipation: 30 mW minimum at 3 V Low power standby mode: 6 mW typical at 3 V

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications

(AQEC standard) Military temperature range: -55°C to +105°C Controlled manufacturing baseline One assembly/test site One fabrication site Product change notification Qualification data available on request

## APPLICATIONS

Digital video systems High resolution color graphics Digital radio modulation Image processing Instrumentation Video signal reconstruction

## CMOS, 170 MHz, Triple, 10-Bit

## High Speed Video DAC

[ADV7123-EP](http://www.analog.com/ADV7123?doc=ADV7123-Ep.pdf)

## FUNCTIONAL BLOCK DIAGRAM

09200-001

<!-- image -->

## GENERAL DESCRIPTION

The ADV7123-EP is a triple, high speed digital-to-analog converter (DAC) on a single monolithic chip. It consists of three high speed, 10-bit video DACs with complementary outputs, a standard TTL input interface, and a high impedance, analog output current source.

The ADV7123-EP has three separate 10-bit-wide input ports. A single 3.3 V power supply and clock are the only components required to make the part functional. The ADV7123-EP has additional video control signals: composite SYNC and BLANK. The ADV7123-EP also has a power save mode.

The ADV7123-EP is fabricated in a 5 V CMOS process. Its monolithic CMOS construction ensures greater functionality with lower power dissipation. The ADV7123-EP is available in a 48-lead LFCSP package.

Full details about this enhanced product are available in the ADV7123 data sheet, which should be consulted in conjunction with this data sheet.

## PRODUCT HIGHLIGHTS

1. Guaranteed monotonic to 10 bits.
2. Compatible with a wide variety of high resolution color graphics systems, including RS-343A and RS-170.

## [ADV7123-EP](http://www.analog.com/ADV7123?doc=ADV7123-Ep.pdf)

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Enhanced Product Features ............................................................ 1 |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Product Highlights ........................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |

## REVISION HISTORY

## 5/2018-Rev. 0 to Rev. A

| Changes to Features Section............................................................ | 1 |
| - | - |
| Added Enhanced Product Features Section.................................. | 1 |
| Updated Outline Dimensions....................................................... | 10 |
| Changes to Ordering Guide.......................................................... | 10 |

7/2010-Revision 0: Initial Version

| Dynamic Specifications................................................................4 |
| - |
| Timing Specifications ...................................................................5 |
| Absolute Maximum Ratings ............................................................7 |
| ESD Caution...................................................................................7 |
| Pin Configuration and Function Descriptions..............................8 |
| Outline Dimensions....................................................................... 10 |
| Ordering Guide .......................................................................... 10 |

## SPECIFICATIONS

VAA = 3.0 V to 3.6 V , VREF = 1.235 V , RSET = 560 Ω, CL = 10 pF. All specifications TMIN to TMAX, 1 unless otherwise noted; TJ MAX = 110°C.

## Table 1.

| Parameter 2 | Min | Typ | Max | Unit | Test Conditions/Comments 1 |
| - | - | - | - | - | - |
| STATIC PERFORMANCE |  |  |  |  |  |
| Resolution (Each DAC) |  |  | 10 | Bits | R SET = 680Ω |
| Integral Nonlinearity (BSL) | -1 | +0.5 | +1 | LSB | R SET = 680Ω |
| Differential Nonlinearity | -1 | +0.25 | +1 | LSB | R SET = 680Ω |
| DIGITALAND CONTROLINPUTS |  |  |  |  |  |
| Input HighVoltage,V IH | 2.0 |  |  | V |  |
| Input LowVoltage,V IL |  |  |  |  |  |
|  |  | 0.8 |  | V |  |
| Input Current, I IN | -1 |  | +1 | μA | V IN = 0.0V orV DD |
| PSAVE Pull-Up Current |  | 20 |  | μA |  |
| Input Capacitance, C IN |  | 10 |  | pF |  |
| ANALOG OUTPUTS |  |  |  |  |  |
| Output Current | 2.0 |  | 26.5 | mA | Green DAC, SYNC = high |
|  | 2.0 |  | 18.5 | mA | RGB DAC, SYNC = low |
| DAC-to-DAC Matching |  | 1.0 |  | % |  |
| Output Compliance Range,V OC | 0 |  | 1.4 | V |  |
| Output Impedance, R OUT |  | 70 |  | kΩ |  |
| Output Capacitance, C OUT |  | 10 |  | pF |  |
| Offset Error |  | 0 | 0 | %FSR | Tested with DAC output = 0V |
| Gain Error 3 |  | 0 |  | %FSR | FSR = 17.62mA |
| VOLTAGE REFERENCE, EXTERNAL |  |  |  |  |  |
| Reference Range,V REF | 1.12 | 1.235 | 1.35 | V |  |
| VOLTAGE REFERENCE, INTERNAL |  |  |  |  |  |
| Voltage Reference,V REF |  | 1.235 |  | V |  |
| POWER DISSIPATION |  |  |  |  |  |
| Digital Supply Current 4 |  | 2.2 | 5.0 | mA | f CLK =50MHz |
|  |  | 6.5 | 12.0 | mA | f CLK = 140MHz |
|  |  | 7.5 | 13.5 | mA | f CLK = 170MHz |
| Analog Supply Current |  | 67 | 72 | mA | R SET = 560Ω |
|  |  | 8 |  | mA | R SET = 4933Ω |
| Standby Supply Current |  | 2.1 | 5.0 | mA | PSAVE = low, digital and control inputs atV DD |
| Power Supply Rejection Ratio |  | 0.1 | 0.5 | %/% |  |

## DYNAMIC SPECIFICATIONS

VAA = 3.0 V to 3.6 V , VREF = 1.235 V , RSET = 680 Ω, CL = 10 pF. All specifications are at TA = 25°C, unless otherwise noted; TJ MAX = 110°C.

Table 2.

| Parameter 1 | Min | Typ | Max | Unit |
| - | - | - | - | - |
| AC LINEARITY |  |  |  |  |
| Spurious-Free Dynamic Range to Nyquist 2 |  |  |  |  |
| Single-Ended Output |  |  |  |  |
| f CLK = 50 MHz; f OUT = 1.00MHz |  | 67 |  | dBc |
| f CLK = 50 MHz; f OUT = 2.51MHz |  | 67 |  | dBc |
| f CLK = 50 MHz; f OUT = 5.04MHz |  | 63 |  | dBc |
| f CLK = 50 MHz; f OUT = 20.2MHz |  | 55 |  | dBc |
| f CLK = 100 MHz; f OUT = 2.51MHz |  | 62 |  | dBc |
| f CLK = 100 MHz; f OUT = 5.04MHz |  | 60 |  | dBc |
| f CLK = 100 MHz; f OUT = 20.2MHz |  | 54 |  | dBc |
| f CLK = 100 MHz; f OUT = 40.4MHz |  | 48 |  | dBc |
| f CLK = 140 MHz; f OUT = 2.51MHz |  | 57 |  | dBc |
| f CLK = 140 MHz; f OUT = 5.04MHz |  | 58 |  | dBc |
| f CLK = 140 MHz; f OUT = 20.2MHz |  | 52 |  | dBc |
| f CLK = 140 MHz; f OUT = 40.4MHz |  | 41 |  | dBc |
| Double-Ended Output |  |  |  |  |
| f CLK = 50 MHz; f OUT = 1.00MHz |  | 70 |  | dBc |
| f CLK = 50 MHz; f OUT = 2.51MHz |  | 70 |  | dBc |
| f CLK = 50 MHz; f OUT = 5.04MHz |  | 65 |  | dBc |
| f CLK = 50 MHz; f OUT = 20.2MHz |  | 54 |  | dBc |
| f CLK = 100 MHz; f OUT = 2.51MHz |  | 67 |  | dBc |
| f CLK = 100 MHz; f OUT = 5.04MHz |  | 63 |  | dBc |
| f CLK = 100 MHz; f OUT = 20.2MHz |  | 58 |  | dBc |
| f CLK = 100 MHz; f OUT = 40.4MHz |  | 52 |  | dBc |
| f CLK = 140 MHz; f OUT = 2.51MHz |  | 62 |  | dBc |
| f CLK = 140 MHz; f OUT = 5.04MHz |  | 61 |  | dBc |
| f CLK = 140 MHz; f OUT = 20.2MHz |  | 55 |  | dBc |
| f CLK = 140 MHz; f OUT = 40.4MHz |  | 53 |  | dBc |
| Spurious-Free Dynamic Range Within aWindow |  |  |  |  |
| Single-Ended Output |  |  |  |  |
| f CLK = 50 MHz; f OUT = 1.00 MHz; 1MHzSpan |  | 77 |  | dBc |
| f CLK = 50 MHz; f OUT = 5.04 MHz; 2MHzSpan |  | 73 |  | dBc |
| f CLK = 140 MHz; f OUT = 5.04 MHz; 4MHzSpan |  | 64 |  | dBc |
| Double-Ended Output |  |  |  |  |
| f CLK = 50 MHz; f OUT = 1.00 MHz; 1MHzSpan |  | 74 |  | dBc |
| f CLK = 50 MHz; f OUT = 5.00 MHz; 2MHzSpan |  | 73 |  | dBc |
| f CLK = 140 MHz; f OUT = 5.00 MHz; 4MHzSpan |  | 60 |  | dBc |
| Total Harmonic Distortion |  |  |  |  |
| f CLK = 50 MHz; f OUT = 1.00MHz |  |  |  |  |
| T A = 25°C |  | 66 |  | dBc |
| T MIN to T MAX |  | 65 |  | dBc |
| f CLK = 50 MHz; f OUT = 2.00MHz |  | 64 |  | dBc |
| f CLK = 100 MHz; f OUT = 2.00MHz |  | 64 |  | dBc |
| f CLK = 140 MHz; f OUT = 2.00MHz |  | 55 |  | dBc |

## Enhanced Product

| Parameter 1 | Typ | Max | Unit |
| - | - | - | - |
| DAC PERFORMANCE |  |  |  |
| Glitch Impulse | 10 |  | pV-sec |
| DAC-to-DAC Crosstalk 3 | 23 |  | dB |
| Data Feedthrough 4, 5 | 22 |  | dB |
| Clock Feedthrough 4, 5 | 33 |  | dB |

3  DAC-to-DAC crosstalk is measured by holding one DAC high while the other two DACs are making low-to-high and high-to-low transitions.

4  Clock and data feedthrough is a function of the amount of overshoot and undershoot on the digital inputs. Glitch impulse includes clock and data feedthrough.

5 TTL input values are 0 V to 3 V, with input rise/fall times of 3 ns, measured at the 10% and 90% points. Timing reference points are 50% for inputs and outputs.

## TIMING SPECIFICATIONS

VAA = 3.0 V to 3.6 V , VREF = 1.235 V , RSET = 560 Ω, CL = 10 pF. All specifications TMIN to TMAX, 1 unless otherwise noted; TJ MAX = 110°C.

Table 3.

| Parameter 2, 3 | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| ANALOG OUTPUTS |  |  |  |  |  |  |
| Analog Output Delay | t 6 |  | 7.5 |  | ns |  |
| Analog Output Rise/Fall Time 4 | t 7 |  | 1.0 |  | ns |  |
| Analog Output Transition Time 5 | t 8 |  | 15 |  | ns |  |
| Analog Output Skew 6 | t 9 |  | 1 | 2 | ns |  |
| CLOCK CONTROL |  |  |  |  |  |  |
| CLOCK Frequency 7 | f CLK |  |  | 170 | MHz |  |
| Data and Control Setup | t 1 | 0.68 |  |  | ns |  |
| Data and Control Hold | t 2 | 2.9 |  |  | ns |  |
| CLOCK Period | t 3 | 5.88 |  |  | ns |  |
| CLOCK Pulse Width High 6 | t 4 | 2.6 |  |  | ns | f CLK_MAX = 170MHz |
| CLOCK Pulse Width Low 6 | t 5 | 2.6 |  |  | ns | f CLK_MAX = 170MHz |
| Pipeline Delay 6 | t PD | 1.0 | 1.0 | 1.0 | Clock cycles |  |
| PSAVE UpTime 6 | t 10 |  | 4 | 10 | ns |  |

<!-- image -->

<!-- image -->

## NOTES

1. OUTPUT DELAY (t6 ) MEASURED FROM THE 50% POINT OF THE RISING EDGE OF CLOCKTO THE 50% POINT OF FULL-SCALE TRANSITION.
2. OUTPUT RISE/FALL TIME (t7 ) MEASURED BETWEEN THE 10% AND 90% POINTS OF FULL-SCALE TRANSITION.
3. TRANSITION TIME (t8 ) MEASURED FROM THE 50% POINT OF FULL-SCALE TRANSITIONTO WITHIN 2% OF THE FINAL OUTPUT VALUE.

Figure 2. Timing Diagram

09200-002

## ABSOLUTE MAXIMUM RATINGS

Table 4.

| Parameter | Rating |
| - | - |
| V AA toGND | 7V |
| Voltage onAny Digital Pin | GND-0.5VtoV AA + 0.5V |
| Ambient Operating Temperature (T A ) | -55°C to +105°C |
| Storage Temperature (T S ) | -65°C to +150°C |
| Junction Temperature (T J ) | 150°C |
| Lead Temperature (Soldering, 10 sec) | 300°C |
| Vapor Phase Soldering (1 Minute) | 220°C |
| I OUT toGND 1 | 0V toV AA |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

## NOTES

1. THE EXPOSED PADDLE ON THE UNDERSIDE OF THE PACKAGE MUST BE SOLDERED TO THE GROUND PLANE TO INCREASE THE RELIABILITY OF THE SOLDER JOINTS AND TO MAXIMIZE THE THERMAL CAPABILITY OF THE PACKAGE.

Figure 3. Pin Configuration

Table 5. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 to 10, 14 to 23, 39 to 48 11 | G0 to G9, B0 to B9, R0 to R9 BLANK | Red, Green, and Blue Pixel Data Inputs (TTL Compatible). Pixel data is latched on the rising edge of CLOCK. R0, G0, and B0 are the least significant data bits. Unused pixel data inputs should be connected to either the regular printed circuit board (PCB) power or ground plane. Composite Blank Control Input (TTL Compatible). ALogic 0 on this control input drives the analog outputs- IOR, IOB, and IOG-to the blanking level. The BLANK signal is latched on the rising edge of CLOCK.When BLANK is a Logic 0, the R0 to R9, G0 to G9, and B0 to B9 pixel inputs are ignored. |
| 12 | SYNC | Composite Sync Control Input (TTL Compatible).ALogic 0 on the SYNC input switches off a 40 IRE current source. The sync current is internally connected to the IOG analog output. SYNC does not override any other control or data input; therefore, it should only be asserted during the blanking interval. SYNC is latched on the rising edge of CLOCK. If sync information is not required on the green channel, the SYNC input should be tied to Logic 0. |
| 13, 29, 30 24 | V AA CLOCK | Analog Power Supply (3.3V ± 10%). AllV AA pins on theADV7123-EP must be connected. Clock Input (TTL Compatible). The rising edge of CLOCK latches the R0 to R9, G0 to G9, B0 to B9, SYNC, and BLANK pixel and control inputs. Typically, the CLOCK input is the pixel clock rate of the video system. CLOCK should be driven by a dedicatedTTL buffer. |
| 25, 26 | GND | Ground. The GNDpins must be connected. |
| 27, 31, 33 | IOB, IOG, IOR | Differential Red, Green, and Blue Current Outputs (High Impedance Current Sources). These RGB video outputs are specified to directly drive RS-343Aand RS-170 video levels into a doubly terminated 75 Ωcoaxial cable. If the complementary outputs are not required, these outputs should be tied to ground. |
| 28, 32, 34 | IOB, IOG, IOR | Red, Green, and Blue Current Outputs (High Impedance Current Sources).These RGB video outputs are specified to directly drive RS-343Aand RS-170 video levels into a doubly terminated 75 Ωcoaxial cable. All three current outputs should have similar output loads whether or not they are all being used. |
| 35 | COMP | Compensation Pin for the Internal Reference Amplifier. A0.1 μF ceramic capacitor must be connected between COMPandV AA . |
| 36 | V REF | Voltage Reference Input for DACs or Voltage Reference Output (1.235 V). TheV REF pin is normally terminated toV AA through a 0.1 μF capacitor. However, theADV7123-EP can be overdriven by an external 1.23V reference (AD1580), if required. |

## Enhanced Product

| Pin No. | Mnemonic | Description |
| - | - | - |
| 37 | R SET | Aresistor (R SET ) connected between this pin and GNDcontrols the magnitude of the full-scale video signal. Note that the IRE relationships are maintained, regardless of the full-scale output current. For nominal video levels into a doubly terminated 75 Ωload, R SET = 530 Ω. The relationship between R SET and the full-scale output current on IOG (assuming I SYNC is connected to IOG) is given by R SET (Ω) = 11,445 × V REF (V)/ IOG (mA) The relationship between R SET and the full-scale output current on IOR, IOG, and IOB is given by IOG (mA) = 11,445 × V REF (V)/ R SET (Ω) (SYNC being asserted) IOR, IOB (mA) = 7989.6 × V REF (V)/ R SET (Ω) The equation for IOG is the same as that for IOR and IOB when SYNC is not being used, that is, SYNC is tied permanently low. |
| 38 | PSAVE | Power Save Control Pin. Reduced power consumption is available on theADV7123-EP when this pin is active. |
| EP | Exposed Pad | The exposed paddle on the underside of the package must be soldered to the ground plane to increase the reliability of the solder joints and to maximize the thermal capability of the package. |

## OUTLINE DIMENSIONS

PKG-005092

## ORDERING GUIDE

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MO-220-WKKD-4

Figure 4. 48-Lead Lead Frame Chip Scale Package [LFCSP] 7 mm × 7 mm Body and 0.75 mm Package Height (CP-48-5) Dimensions shown in millimeters

| Model 1, 2 | Temperature Range | Speed Option | Package Description | Package Option |
| - | - | - | - | - |
| ADV7123SCP170EP-RL | -55°C to +105°C | 170 MHz | 48-Lead LFCSP | CP-48-5 |
| ADV7123SCP170ZEPRL | -55°C to +105°C | 170 MHz | 48-Lead LFCSP | CP-48-5 |

<!-- image -->

10-26-2017-B