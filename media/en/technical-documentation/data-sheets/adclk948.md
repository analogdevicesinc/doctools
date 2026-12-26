<!-- lastmod 2016-08-17 -->
<!-- image -->

## Data Sheet

## FEATURES

2 selectable differential inputs 4.8 GHz operating frequency 75 fs rms broadband random jitter On-chip input terminations 3.3 V power supply

## APPLICATIONS

Low jitter clock distribution Clock and data signal restoration Level translation Wireless communications Wired communications Medical and industrial imaging

ATE and high performance instrumentation

## GENERAL DESCRIPTION

The ADCLK948 is an ultrafast clock fanout buffer fabricated on the Analog Devices, Inc., proprietary XFCB3 silicon germanium (SiGe) bipolar process. This device is designed for high speed applications requiring low jitter.

The device has two selectable differential inputs via the IN\_SEL control pin. Both inputs are equipped with center tapped, differential, 100 Ω on-chip termination resistors. The inputs accept dc-coupled LVPECL, CML, 3.3 V CMOS (single-ended), and ac-coupled 1.8 V CMOS, LVDS, and LVPECL inputs. A VREFx pin is available for biasing ac-coupled inputs.

The ADCLK948 features eight full-swing emitter coupled logic (ECL) output drivers. For LVPECL (positive ECL) operation, bias VCC to the positive supply and VEE to ground. For ECL operation, bias VCC to ground and VEE to the negative supply.

The output stages are designed to directly drive 800 mV each side into 50 Ω terminated to VCC - 2 V for a total differential output swing of 1.6 V .

The ADCLK948 is available in a 32-lead LFCSP and specified for operation over the standard industrial temperature range of -40°C to +85°C.

## Two Selectable Inputs, 8 LVPECL Outputs, SiGe Clock Fanout Buffer

[ADCLK948](http://www.analog.com/adclk948?doc=adclk948.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

## ADCLK948

## TABLE OF CONTENTS

| Features .............................................................................................. 1 | Features .............................................................................................. 1 | Features .............................................................................................. 1 | Features .............................................................................................. 1 | Features .............................................................................................. 1 | Features .............................................................................................. 1 |
| - | - | - | - | - | - |
| Applications....................................................................................... 1 | Applications....................................................................................... 1 | Applications....................................................................................... 1 | Applications....................................................................................... 1 | Applications....................................................................................... 1 | Applications....................................................................................... 1 |
| General Description......................................................................... | General Description......................................................................... | General Description......................................................................... | General Description......................................................................... | General Description......................................................................... | General Description......................................................................... |
| Functional Block Diagram .............................................................. 1 | Functional Block Diagram .............................................................. 1 | Functional Block Diagram .............................................................. 1 | Functional Block Diagram .............................................................. 1 | Functional Block Diagram .............................................................. 1 | Functional Block Diagram .............................................................. 1 |
| Revision History ............................................................................... 2 | Revision History ............................................................................... 2 | Revision History ............................................................................... 2 | Revision History ............................................................................... 2 | Revision History ............................................................................... 2 | Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 | Specifications..................................................................................... 3 | Specifications..................................................................................... 3 | Specifications..................................................................................... 3 | Specifications..................................................................................... 3 | Specifications..................................................................................... 3 |
| Electrical Characteristics............................................................. 3 | Electrical Characteristics............................................................. 3 | Electrical Characteristics............................................................. 3 | Electrical Characteristics............................................................. 3 | Electrical Characteristics............................................................. 3 | Electrical Characteristics............................................................. 3 |
| Absolute Maximum Ratings............................................................ 5 | Absolute Maximum Ratings............................................................ 5 | Absolute Maximum Ratings............................................................ 5 | Absolute Maximum Ratings............................................................ 5 | Absolute Maximum Ratings............................................................ 5 | Absolute Maximum Ratings............................................................ 5 |
| Determining Junction Temperature .......................................... 5 | Determining Junction Temperature .......................................... 5 | Determining Junction Temperature .......................................... 5 | Determining Junction Temperature .......................................... 5 | Determining Junction Temperature .......................................... 5 | Determining Junction Temperature .......................................... 5 |
| ESD Caution.................................................................................. 5 | ESD Caution.................................................................................. 5 | ESD Caution.................................................................................. 5 | ESD Caution.................................................................................. 5 | ESD Caution.................................................................................. 5 | ESD Caution.................................................................................. 5 |
| Thermal Performance.................................................................. 5 | Thermal Performance.................................................................. 5 | Thermal Performance.................................................................. 5 | Thermal Performance.................................................................. 5 | Thermal Performance.................................................................. 5 | Thermal Performance.................................................................. 5 |
| REVISION HISTORY 8/2016-Rev. Ato Rev. B Changed CP-32-8 to CP-32-21....................................Throughout Changes to Figure 2 and Table 7..................................................... 6 Updated Outline Dimensions....................................................... 12 Changes to Ordering Guide.......................................................... 12 | REVISION HISTORY 8/2016-Rev. Ato Rev. B Changed CP-32-8 to CP-32-21....................................Throughout Changes to Figure 2 and Table 7..................................................... 6 Updated Outline Dimensions....................................................... 12 Changes to Ordering Guide.......................................................... 12 | REVISION HISTORY 8/2016-Rev. Ato Rev. B Changed CP-32-8 to CP-32-21....................................Throughout Changes to Figure 2 and Table 7..................................................... 6 Updated Outline Dimensions....................................................... 12 Changes to Ordering Guide.......................................................... 12 | REVISION HISTORY 8/2016-Rev. Ato Rev. B Changed CP-32-8 to CP-32-21....................................Throughout Changes to Figure 2 and Table 7..................................................... 6 Updated Outline Dimensions....................................................... 12 Changes to Ordering Guide.......................................................... 12 | REVISION HISTORY 8/2016-Rev. Ato Rev. B Changed CP-32-8 to CP-32-21....................................Throughout Changes to Figure 2 and Table 7..................................................... 6 Updated Outline Dimensions....................................................... 12 Changes to Ordering Guide.......................................................... 12 | REVISION HISTORY 8/2016-Rev. Ato Rev. B Changed CP-32-8 to CP-32-21....................................Throughout Changes to Figure 2 and Table 7..................................................... 6 Updated Outline Dimensions....................................................... 12 Changes to Ordering Guide.......................................................... 12 |
| 6/2010-Rev. 0 to Rev.A Changed Output Voltage Differential Parameter to Output Voltage, Single Ended Parameter, Table 1 ..................................... | 6/2010-Rev. 0 to Rev.A Changed Output Voltage Differential Parameter to Output Voltage, Single Ended Parameter, Table 1 ..................................... | 6/2010-Rev. 0 to Rev.A Changed Output Voltage Differential Parameter to Output Voltage, Single Ended Parameter, Table 1 ..................................... | 6/2010-Rev. 0 to Rev.A Changed Output Voltage Differential Parameter to Output Voltage, Single Ended Parameter, Table 1 ..................................... | 6/2010-Rev. 0 to Rev.A Changed Output Voltage Differential Parameter to Output Voltage, Single Ended Parameter, Table 1 ..................................... | 6/2010-Rev. 0 to Rev.A Changed Output Voltage Differential Parameter to Output Voltage, Single Ended Parameter, Table 1 ..................................... |
| Changes to Output Voltage, Single Ended Parameter, Table 1... | Changes to Output Voltage, Single Ended Parameter, Table 1... | Changes to Output Voltage, Single Ended Parameter, Table 1... | Changes to Output Voltage, Single Ended Parameter, Table 1... | Changes to Output Voltage, Single Ended Parameter, Table 1... | Changes to Output Voltage, Single Ended Parameter, Table 1... |
| 3 | 3 | 3 | 3 | 3 | 3 |
| 3 | 3 | 3 | 3 | 3 | 3 |

## 7/2009-Revision 0: Initial Version

Pin Configuration and Function Descriptions  ..............................6

Typical Performance Characteristics ..............................................7

Functional Description  .....................................................................9

Clock Inputs  ...................................................................................9

Clock Outputs  ................................................................................9

Clock Input Select (IN\_SEL) Settings...................................... 10

PCB Layout Considerations  ...................................................... 10

Input Termination Options  ....................................................... 11

Outline Dimensions ....................................................................... 12

Ordering Guide .......................................................................... 12

## SPECIFICATIONS ELECTRICAL CHARACTERISTICS

Typical (Typ column) values are given for V CC - V EE = 3.3 V and T A = 25°C, unless otherwise noted. Minimum (Min column) and maximum (Max column) values are given over the full V CC - V EE = 3.3 V ± 10% and T A = -40°C to +85°C variation, unless otherwise noted.

## Table 1. Clock Inputs and Outputs

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| DC INPUT CHARACTERISTICS Input Common ModeVoltage Input Differential Range Input Capacitance Input Resistance Single-Ended Mode Differential Mode Common Mode Input Bias Current Hysteresis | V ICM V ID C IN | V EE + 1.5 0.4 | 0.4 50 100 50 20 10 | V CC - 0.1 3.4 | V V p-p pF Ω Ω kΩ µA mV | ±1.7V between input pins OpenV T x |
| DC OUTPUT CHARACTERISTICS Output Voltage High Level Output Voltage Low Level | V OH V OL V O | V CC - 1.26 V CC - 1.99 610 |  | V CC - 0.76 V CC - 1.54 960 | V V | 50 Ωto (V CC - 2.0 V) 50 Ωto (V CC - 2.0 V) V OH -V OL , output |
| Output Voltage, Single Ended Reference Voltage Output Voltage Output Resistance | V REF |  |  |  | mV | static |
|  |  |  | (V CC + 1)/2 235 |  | V Ω | -500 µA to +500 µA |

## Table 2. Timing Characteristics

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| AC PERFORMANCE |  |  |  |  |  |  |
| Maximum Output Frequency |  | 4.5 | 4.8 |  | GHz | See Figure 4for differential output voltage vs. frequency, >0.8V differential output swing |
| Output Rise Time | t R | 40 | 75 | 90 | ps | 20%to80%measureddifferentially |
| Output Fall Time | t F | 40 | 75 | 90 | ps |  |
| Propagation Delay | t PD | 175 | 210 | 245 | ps | V ICM = 2V,V ID = 1.6V p-p |
| Temperature Coefficient |  |  | 50 |  | fs/°C |  |
| Output-to-OutputSkew 1 |  |  | 9 | 25 | ps |  |
| Part-to-PartSkew |  |  |  | 45 | ps | V ID = 1.6V p-p |
| Additive Time Jitter |  |  |  |  |  |  |
| Integrated Random Jitter |  |  | 28 |  | fs rms | BW=12kHz-20MHz, CLK = 1 GHz |
| Broadband Random Jitter 2 |  |  | 75 |  | fs rms | V ID = 1.6V p-p, 8V/ns,V ICM = 2V |
| Crosstalk-Induced Jitter 3 |  |  | 90 |  | fs rms |  |
| CLOCK OUTPUT PHASE NOISE |  |  |  |  |  |  |
| Absolute Phase Noise |  |  |  |  |  | Input slew rate > 1V/ns (see Figure 11, the phase noise plot, for more details) |
| f IN = 1 GHz |  |  | -119 |  | dBc/Hz | @100 Hz offset |
|  |  |  | -134 |  | dBc/Hz | @1 kHz offset |
|  |  |  | -145 |  | dBc/Hz | @10 kHz offset |
|  |  |  | -150 |  | dBc/Hz | @100 kHz offset |
|  |  |  | -150 |  | dBc/Hz | >1MHzoffset |

| ADCLK948 | Data Sheet |
| - | - |

## Table 3. Input Select Control Pin

| Parameter | Symbol | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| Logic 1Voltage | V IH | V CC - 0.4 |  | V CC | V |
| Logic 0Voltage | V IL | V EE |  | 1 | V |
| Logic 1Current | I IH |  |  | 100 | μA |
| Logic 0Current | I IL |  |  | 0.6 | mA |
| Capacitance |  |  | 2 |  | pF |

## Table 4. Power

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| POWER SUPPLY |  |  |  |  |  |  |
| Supply Voltage Requirement | V CC -V EE | 2.97 |  | 3.63 | V | 3.3V + 10% |
| Power Supply Current |  |  |  |  |  | Static |
| Negative Supply Current | I VEE |  | 96 | 120 | mA | V CC -V EE = 3.3V ± 10% |
| Positive Supply Current | I VCC |  | 288 | 330 | mA | V CC -V EE = 3.3V ± 10% |
| Power Supply Rejection 1 | PSR VCC |  | <3 |  | ps/V | V CC -V EE = 3.3V ± 10% |
| Output Swing Supply Rejection 2 | PSR VCC |  | 28 |  | dB | V CC -V EE = 3.3V ± 10% |

## ABSOLUTE MAXIMUM RATINGS

Table 5.

| Parameter | Rating |
| - | - |
| Supply Voltage V CC -V EE Input Voltage CLK0, CLK1, CLK0, CLK1, IN_SEL CLK0, CLK1, CLK0, CLK1 toV T x Pin (CML, LVPECLTermination) CLK0, CLK1 to CLK0, CLK1 InputTermination,V T x to CLK0, CLK1, CLK0, andCLK1 | 6V V EE - 0.5V to V CC + 0.5V ±40mA ±1.8V ±2V |
| MaximumVoltage on Output Pins | V CC + 0.5V |
| Maximum Output Current | 35mA |
| Voltage Reference (V REF x) | V CC toV EE |
| OperatingTemperatureRange Ambient | -40°C to +85°C |
| Junction | 150°C |
| Storage Temperature Range | -65°C to +150°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL PERFORMANCE

## Table 6.

| Parameter | Symbol | Description | Value 1 | Unit |
| - | - | - | - | - |
| Junction-to-Ambient Thermal Resistance Still Air | θ JA |  |  |  |
|  |  | Per JEDEC JESD51-2 |  |  |
| 0 m/sec Air Flow |  |  | 49.8 | °C/W |
| Moving Air | θ JMA | Per JEDEC JESD51-6 |  |  |
| 1 m/sec Air Flow |  |  | 43.5 | °C/W |
| 2.5 m/sec Air Flow |  |  | 39.0 | °C/W |
| Junction-to-Board Thermal Resistance | θ JB |  |  |  |
| Moving Air |  | Per JEDEC JESD51-8 |  |  |
| 1 m/sec Air Flow |  |  | 30.7 | °C/W |
| Junction-to-Case Thermal Resistance | θ JC |  |  |  |
| Moving Air |  | Per MIL-STD 883, Method 1012.1 |  |  |
| Die-to-Heatsink |  |  | 8.8 | °C/W |
| Junction-to-Top-of-Package Characterization Parameter | Ψ JT |  |  |  |
| Still Air |  | Per JEDEC JESD51-2 |  |  |
| 0 m/sec Air Flow |  |  | 0.7 | °C/W |

## DETERMINING JUNCTION TEMPERATURE

To determine the junction temperature on the application printed circuit board (PCB), use the following equation:

<!-- formula-not-decoded -->

## where:

TJ is the junction temperature (°C).

TCASE is the case temperature (°C) measured by the customer at the top center of the package.

Ψ JT is from Table 6.

PD is the power dissipation.

Values of θ JA are provided for package comparison and PCB design considerations. θ JA can be used for a first-order approximation of T J by the equation

<!-- formula-not-decoded -->

where TA is the ambient temperature (°C).

Values of θ JB are provided in Table 6 for package comparison and PCB design considerations.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

Table 7. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | CLK0 | Differential Input (Positive) 0. |
| 2 | CLK0 | Differential Input (Negative) 0. |
| 3 | V REF 0 | Reference Voltage. Reference voltage for biasing ac-coupled CLK0 and CLK0 inputs. |
| 4 | V T 0 | Center Tap. Center tap of a 100 Ωinput resistor for CLK0 and CLK0 inputs. |
| 5 | CLK1 | Differential Input (Positive) 1. |
| 6 | CLK1 | Differential Input (Negative) 1. |
| 7 | V T 1 | Center Tap. Center tap of a 100 Ωinput resistor for CLK1andCLK1 inputs. |
| 8 | V REF 1 | Reference Voltage. Reference voltage for biasing ac-coupled CLK1and CLK1 inputs. |
| 9 | NC | No Connection. |
| 10, 15, 16, 25, 26, 31 11, 12 | V CC Q7, Q7 | Positive Supply Pin. Differential LVPECL Outputs. |
| 13, 14 | Q6, Q6 | Differential LVPECL Outputs. |
| 17, 18 | Q5, Q5 | Differential LVPECL Outputs. |
| 19, 20 | Q4, Q4 | Differential LVPECL Outputs. |
| 21, 22 | Q3, Q3 | Differential LVPECL Outputs. |
| 23, 24 | Q2, Q2 | Differential LVPECL Outputs. |
| 27, 28 | Q1, Q1 | Differential LVPECL Outputs. |
| 29, 30 | Q0, Q0 | Differential LVPECL Outputs. |
| 32 | IN_SEL | Input Select. Logic 0 selects CLK0 and CLK0 inputs. Logic 1 selects CLK1andCLK1 inputs. |

## TYPICAL PERFORMANCE CHARACTERISTICS

VCC = 3.3 V , VEE = 0 V , VICM = VREFx, TA = 25°C, clock outputs terminated at 50 Ω to VCC - 2 V , unless otherwise noted.

<!-- image -->

<!-- image -->

Figure 4. Differential Output Voltage vs. Frequency, VID &gt; 1.1 V p-p

<!-- image -->

Figure 5. Propagation Delay vs. Differential Input Voltage

Figure 7. Propagation Delay vs. Temperature, VID = 1.6 V p-p

<!-- image -->

<!-- image -->

Figure 8. Propagation Delay vs. DC Common-Mode Voltage vs. Temperature, Input Slew Rate &gt; 25 V/ns

<!-- image -->

<!-- image -->

Figure 9. Differential Output Voltage Swing vs. Power Supply Voltage vs. Temperature, V ID = 1.6 V p-p

<!-- image -->

Figure 10. Power Supply Current vs. Power Supply Voltage vs. Temperature, All Outputs Loaded (50 Ω to V CC - 2 V).

Figure 11. Absolute Phase Noise Measured @1 GHz

<!-- image -->

Figure 12. RMS Random Jitter vs. Input Slew Rate, V ID Method

<!-- image -->

## FUNCTIONAL DESCRIPTION CLOCK INPUTS

The ADCLK948 accepts a differential clock input from one of two inputs and distributes the selected clock to all eight LVPECL outputs. The maximum specified frequency is the point at which the output voltage swing is 50% of the standard LVPECL swing (see Figure 4). See the functional block diagram (Figure 1) and the General Description section for more clock input details. See Figure 19 through Figure 23 for various clock input termination schemes.

Output jitter performance is degraded by an input slew rate below 4 V/ns, as shown in Figure 12. The ADCLK948 is specifically designed to minimize added random jitter over a wide input slew rate range. Whenever possible, clamp excessively large input signals with fast Schottky diodes because attenuators reduce the slew rate. Input signal runs of more than a few centimeters should be over low loss dielectrics or cables with good high frequency characteristics.

## CLOCK OUTPUTS

The specified performance necessitates using proper transmission line terminations. The LVPECL outputs of the ADCLK948 are designed to directly drive 800 mV into a 50 Ω cable or into microstrip/stripline transmission lines terminated with 50 Ω referenced to V CC - 2 V, as shown in Figure 14. The LVPECL output stage is shown in Figure 13. The outputs are designed for best transmission line matching. If high speed signals must be routed more than a centimeter, either the microstrip or the stripline technique is required to ensure proper transition times and to prevent excessive output ringing and pulse width dependent propagation delay dispersion.

08280-013

Figure 13. Simplified Schematic Diagram of the LVPECL Output Stage

<!-- image -->

Figure 14 through Figure 17 depict various LVPECL output termination schemes. When dc-coupled, V S of the receiving buffer should match VS\_DRV .

Thevenin-equivalent termination uses a resistor network to provide 50 Ω termination to a dc voltage that is below V OL of the LVPECL driver. In this case, VS\_DRV on the ADCLK948 should equal V S of the receiving buffer. Although the resistor combination shown (in Figure 15) results in a dc bias point of VS\_DRV - 2 V, the actual common-mode voltage is VS\_DRV -1.3 V because there is additional current flowing from the ADCLK948 LVPECL driver through the pull-down resistor.

LVPECL Y-termination is an elegant termination scheme that uses the fewest components and offers both odd- and even-mode impedance matching. Even-mode impedance matching is an important consideration for closely coupled transmission lines at high frequencies. Its main drawback is that it offers limited flexibility for varying the drive strength of the emitter follower LVPECL driver. This can be an important consideration when driving long trace lengths but is usually not an issue.

<!-- image -->

Figure 14. DC-Coupled, 3.3 V LVPECL

Figure 15. DC-Coupled, 3.3 V LVPECL Far-End Thevenin Termination

<!-- image -->

Figure 17. AC-Coupled, LVPECL with Parallel Transmission Line

<!-- image -->

<!-- image -->

## CLOCK INPUT SELECT (IN\_SEL) SETTINGS

A Logic 0 on the IN\_SEL pin selects the Input CLK0 and Input CLK0. A Logic 1 on the IN\_SEL pin selects Input CLK1 and Input CLK1.

## PCB LAYOUT CONSIDERATIONS

The ADCLK948 buffer is designed for very high speed applications. Consequently, high speed design techniques must be used to achieve the specified performance. It is critically important to use low impedance supply planes for both the negative supply (VEE ) and the positive supply (V CC ) planes as part of a multilayer board. Providing the lowest inductance return path for switching currents ensures the best possible performance in the target application.

The following references to the GND plane assume that the V EE power plane is grounded for LVPECL operation. Note that, for ECL operation, the V CC power plane becomes the ground plane.

It is also important to adequately bypass the input and output supplies. Place a 1 µF electrolytic bypass capacitor within several inches of each V CC power supply pin to the GND plane. In addition, place multiple high quality 0.001 µF bypass capacitors as close as possible to each of the V CC supply pins, and connect the capacitors to the GND plane with redundant vias. Carefully select high frequency bypass capacitors for minimum inductance and ESR. To improve the effectiveness of the bypass at high frequencies, minimize parasitic layout inductance. Also, avoid discontinuities along input and output transmission lines that can affect jitter performance.

In a 50 Ω environment, input and output matching have a significant impact on performance. The buffer provides internal 50 Ω termination resistors for both CLKx and CLKx inputs. Normally, the return side is connected to the reference pin that is provided. Carefully bypass the termination potential using ceramic capacitors to prevent undesired aberrations on the input signal due to parasitic inductance in the termination return path. If the inputs are dccoupled to a source, take care to ensure that the pins are within the rated input differential and common-mode ranges.

If the return is floated, the device exhibits a 100 Ω cross termination, but the source must then control the common-mode voltage and supply the input bias currents.

There are ESD/clamp diodes between the input pins to prevent the application from developing excessive offsets to the input transistors. ESD diodes are not optimized for best ac performance. When a clamp is required, it is recommended that appropriate external diodes be used.

## Exposed Metal Paddle

The exposed metal paddle on the ADCLK948 package is both an electrical connection and a thermal enhancement. For the device to function properly, the paddle must be properly attached to the V EE power plane.

When properly mounted, the ADCLK948 also dissipates heat through its exposed paddle. The PCB acts as a heat sink for the ADCLK948. The PCB attachment must provide a good thermal path to a larger heat dissipation area. This requires a grid of vias from the top layer down to the V EE power plane (see Figure 18). The ADCLK948 evaluation board (ADCLK948/PCBZ) provides an example of how to attach the part to the PCB.

08280-018

Figure 18. PCB Land for Attaching Exposed Paddle

<!-- image -->

## INPUT TERMINATION OPTIONS

08280-019

<!-- image -->

Figure 19. DC-Coupled CML Input Termination

<!-- image -->

Figure 20. DC-Coupled LVPECL Input Termination

<!-- image -->

Figure 21. AC-Coupled Input Termination, Such as LVDS and LEVPECL

<!-- image -->

CONNECT VT x, V REF x, AND CLKx. PLACE A BYPASS CAPACITOR FROM V T x TO GROUND. ALTERNATIVELY, V T x, V REF x, AND CLKx CAN BE CONNECTED, GIVING A CLEANER LAYOUT AND A 180º PHASE SHIFT.

08280-022

Figure 22. AC-Coupled Single-Ended Input Termination

<!-- image -->

Figure 23. DC-Coupled 3.3 V CMOS Input Termination

## OUTLINE DIMENSIONS

PKG-004332

<!-- image -->

08-22-2013-A

Figure 24. 32-Lead Lead Frame Chip Scale Package [LFCSP] 5 mm × 5 mm Body and 0.75 mm Package Height (CP-32-21)

Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADCLK948BCPZ | -40°C to +85°C | 32-Lead Lead Frame Chip Scale Package [LFCSP] | CP-32-21 |
| ADCLK948BCPZ-REEL7 | -40°C to +85°C | 32-Lead Lead Frame Chip Scale Package [LFCSP] | CP-32-21 |
| ADCLK948/PCBZ |  | Evaluation Board |  |

## ORDERING GUIDE

1 Z = RoHS Compliant Part.

<!-- image -->