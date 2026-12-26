<!-- lastmod 2017-09-01 -->
<!-- image -->

Data Sheet

## FEATURES

4.8 GHz operating frequency 75 fs rms broadband random jitter On-chip input terminations 3.3 V power supply

## APPLICATIONS

Low jitter clock distribution Clock and data signal restoration Level translation Wireless communications Wired communications Medical and industrial imaging

ATE and high performance instrumentation

## GENERAL DESCRIPTION

The ADCLK946 is an ultrafast clock fanout buffer fabricated on the Analog Devices, Inc., proprietary XFCB3 silicon germanium (SiGe) bipolar process. This device is designed for high speed applications requiring low jitter.

The device has a differential input equipped with center-tapped, differential, 100 Ω on-chip termination resistors. The input accepts dc-coupled LVPECL, CML, 3.3 V CMOS (single ended), and ac-coupled 1.8 V CMOS, LVDS, and LVPECL inputs. A VREF pin is available for biasing ac-coupled inputs.

The ADCLK946 features six full-swing emitter-coupled logic (ECL) output drivers. For LVPECL (positive ECL) operation, bias VCC to the positive supply and VEE to ground. For ECL operation, bias VCC to ground and VEE to the negative supply.

The ECL output stages are designed to directly drive 800 mV each side into 50 Ω terminated to VCC - 2 V for a total differential output swing of 1.6 V .

The ADCLK946 is available in a 24-lead LFCSP and is specified for operation over the standard industrial temperature range of -40°C to +85°C.

## Six LVPECL Outputs, SiGe Clock Fanout Buffer

[ADCLK946](http://analog.com/adclk946?doc=adclk946.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

## ADCLK946

## TABLE OF CONTENTS

| Features .............................................................................................. 1 | Thermal Performance...................................................................5 |
| - | - |
| Applications....................................................................................... 1 | Pin Configuration and Function Descriptions..............................6 |
| General Description......................................................................... 1 | Typical Performance Characteristics ..............................................7 |
| Functional Block Diagram .............................................................. 1 | Functional Description.....................................................................9 |
| Revision History ............................................................................... 2 | Clock Inputs...................................................................................9 |
| Specifications..................................................................................... 3 | Clock Outputs................................................................................9 |
| Electrical Characteristics............................................................. 3 | PCB Layout Considerations...................................................... 10 |
| Absolute Maximum Ratings............................................................ 5 | Input Termination Options....................................................... 11 |
| Determining Junction Temperature .......................................... 5 | Outline Dimensions....................................................................... 12 |
| ESD Caution.................................................................................. 5 | Ordering Guide .......................................................................... 12 |
| REVISION HISTORY |  |
| 8/2017-Rev. Ato Rev. B | 5/2010-Rev. 0 to Rev.A Changes to Table 1,DC Output Characteristics |
| Changes to Figure 2.......................................................................... 6 | ...........................3 |
| Updated Outline Dimensions....................................................... 12 Changes to Ordering Guide.......................................................... 12 | 4/2009-Revision 0: Initial Version |

## SPECIFICATIONS ELECTRICAL CHARACTERISTICS

Typical (typ) values are given for VCC - VEE = 3.3 V and TA = 25°C, unless otherwise noted. Minimum (min) and maximum (max) values are given over the full VCC - VEE = 3.3 V ± 10% and TA = -40°C to +85°C variation, unless otherwise noted.

## Table 1. Clock Inputs and Outputs

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| DC INPUT CHARACTERISTICS Input Voltage High Level Input Voltage Low Level Input Differential Range Input Capacitance Input Resistance Single-Ended Mode Differential Mode Common Mode Input Bias Current Hysteresis | V IH V IL V ID C IN | V EE + 1.6 V EE 0.4 | 0.4 50 100 50 20 10 | V CC V CC - 0.2 3.4 | V V V p-p pF Ω Ω kΩ µA mV | ±1.7V between input pins OpenV T |
| DC OUTPUT CHARACTERISTICS Output Voltage High Level Output Voltage Low Level Output Voltage, Single-Ended | V OH V OL V O | V CC - 1.26 V CC - 1.99 610 |  | V CC - 0.76 V CC - 1.54 960 | V V mV | 50 Ωto (V CC - 2.0 V) 50 Ωto (V CC - 2.0 V) V OH -V OL , output static |

## Table 2. Timing Characteristics

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| AC PERFORMANCE |  |  |  |  |  |  |
| Maximum Output Frequency |  | 4.5 | 4.8 |  | GHz | See Figure 4 for differential output voltage vs. frequency, >0.8V differential output swing |
| Output Rise/Fall Time | t R, t F | 40 | 75 | 90 | ps | 20%to80%measureddifferentially |
| Propagation Delay Temperature | t PD | 150 | 185 | 220 | ps | V ICM = 2V,V ID = 1.6V p-p |
| Coefficient |  |  | 50 |  | fs/°C |  |
| Output-to-OutputSkew |  |  | 9 | 28 | ps |  |
| Part-to-PartSkew 1 |  |  |  | 45 | ps | V ID = 1.6V p-p |
| Additive Time Jitter |  |  |  |  |  |  |
| Integrated Random Jitter |  |  | 28 |  | fs rms | BW=12kHz-20MHz, CLK = 1 GHz |
| Broadband Random Jitter 2 |  |  | 75 |  | fs rms | V ID = 1.6V p-p, 8V/ns,V ICM = 2V |
| Crosstalk-Induced Jitter 3 |  |  | 90 |  | fs rms |  |
| CLOCK OUTPUT PHASE NOISE |  |  |  |  |  |  |
| Absolute Phase Noise f IN = 1 GHz |  |  | -119 |  | dBc/Hz | Input slew rate > 1V/ns (see Figure 11 for more details) @100 Hz offset |
|  |  |  | -134 |  | dBc/Hz | @1kHzoffset |
|  |  |  | -145 |  | dBc/Hz | @10kHz offset |
|  |  |  | -150 |  | dBc/Hz | @100 kHz offset |
|  |  |  | -150 |  | dBc/Hz | >1MHzoffset |

| ADCLK946 | Data Sheet |
| - | - |

## Table 3. Power

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| POWER SUPPLY |  |  |  |  |  |  |
| Supply Voltage Requirement | V CC -V EE | 2.97 |  | 3.63 | V | 3.3V + 10% |
| Power Supply Current |  |  |  |  |  | Static |
| Negative Supply Current | I VEE |  | 90 | 115 | mA | V CC -V EE = 3.3V ± 10% |
| Positive Supply Current | I VCC |  | 245 | 275 | mA | V CC -V EE = 3.3V ± 10% |
| Power Supply Rejection 1 | PSR VCC |  | <3 |  | ps/V | V CC -V EE = 3.3V ± 10% |
| Output Swing Supply Rejection 2 | PSR VCC |  | 28 |  | dB | V CC -V EE = 3.3V ± 10% |

## ABSOLUTE MAXIMUM RATINGS

Table 4.

| Parameter | Rating |
| - | - |
| Supply Voltage V CC -V EE Input Voltage CLK, CLK | 6.0V V EE - 0.5V to V CC + 0.5V ±40mA |
| CLK, CLK toV T Pin (CML, LVPECL Termination) |  |
| CLK to CLK | ±1.8V |
| InputTermination,V T to CLK, CLK | ±2V |
| MaximumVoltage on Output Pins | V CC + 0.5V |
| Maximum Output Current | 35mA |
| Voltage Reference (V REF ) | V CC toV EE |
| OperatingTemperatureRange Ambient | -40°C to +85°C |
| Junction | 150°C |
| Storage Temperature Range | -65°C to +150°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL PERFORMANCE

## Table 5.

| Parameter | Symbol | Description | Value 1 | Unit |
| - | - | - | - | - |
| Junction-to-Ambient Thermal Resistance |  |  |  |  |
| Still Air |  |  |  |  |
| 0.0 m/sec Airflow | θ JA | Per JEDEC JESD51-2 | 54.3 | °C/W |
| Moving Air |  |  |  |  |
| 1.0 m/sec Airflow | θ JMA | Per JEDEC JESD51-6 | 47.5 | °C/W |
| 2.5 m/sec Airflow | θ JMA | Per JEDEC JESD51-6 | 42.6 | °C/W |
| Junction-to-Board Thermal Resistance |  |  |  |  |
| Moving Air |  |  |  |  |
| 1.0 m/sec Airflow | θ JB | Per JEDEC JESD51-8 (moving air) | 33.0 | °C/W |
| Junction-to-Case Thermal Resistance (Die-to-Heat Sink) |  |  |  |  |
| Moving Air | θ JC | Per MIL-Std. 883, Method 1012.1 | 2.0 | °C/W |
| Junction-to-Top-of-Package Characterization Parameter |  |  |  |  |
| Still Air |  |  |  |  |
| 0 m/sec Airflow | Ψ JT | Per JEDEC JESD51-2 | 0.9 | °C/W |

1 Results are from simulations. The PCB is a JEDEC multilayer type. Thermal performance for actual applications requires careful inspection of the conditions in the application to determine if they are similar to those assumed in these calculations.

## DETERMINING JUNCTION TEMPERATURE

To determine the junction temperature on the application printed circuit board (PCB), use the following equation:

<!-- formula-not-decoded -->

## where:

TJ is the junction temperature (°C).

TCASE is the case temperature (°C) measured by the customer at the top center of the package.

Ψ JT is as indicated in Table 5.

PD is the power dissipation.

Values of θ JA are provided for package comparison and PCB design considerations. θ JA can be used for a first-order approximation of TJ by the equation

<!-- formula-not-decoded -->

where TA is the ambient temperature (°C).

Values of θ JB are provided in Table 5 for package comparison and PCB design considerations.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

Table 6. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 6, 7, 12, 19 | V EE | Negative Supply Pin. |
| 2 | CLK | Differential Input (Positive). |
| 3 | CLK | Differential Input (Negative). |
| 4 | V REF | Reference Voltage. This pin provides the reference voltage for biasing ac-coupled CLK and CLK inputs. |
| 5 | V T | Center Tap. This pin provides the center tap of a 100 Ωinput resistor for CLK and CLK inputs. |
| 8, 9 | Q5, Q5 | Differential LVPECL Outputs. |
| 10, 11 | Q4, Q4 | Differential LVPECL Outputs. |
| 13, 18, 24 | V CC | Positive Supply Pin. |
| 14, 15 | Q3, Q3 | Differential LVPECL Outputs. |
| 16, 17 | Q2, Q2 | Differential LVPECL Outputs. |
| 20, 21 | Q1, Q1 | Differential LVPECL Outputs. |
| 22, 23 | Q0, Q0 | Differential LVPECL Outputs. |
|  | EPAD | EPAD must be soldered toV EE . |

## TYPICAL PERFORMANCE CHARACTERISTICS

VCC = 3.3 V, VEE = 0.0 V , VICM = VREF, TA = 25°C, clock outputs terminated at 50 Ω to VCC - 2 V , unless otherwise noted.

<!-- image -->

Figure 3. LVPECL Output Waveform @ 200 MHz

<!-- image -->

Figure 4. Differential Output Swing vs. Frequency

<!-- image -->

Figure 5. Propagation Delay vs. Differential Input Voltage

<!-- image -->

Figure 6. LVPECL Output Waveform @ 1000 MHz

Figure 7. Propagation Delay vs. Temperature

<!-- image -->

Figure 8. Propagation Delay vs. Common-Mode Voltage vs. Temperature, Input Slew Rate &gt; 25 V/ns

<!-- image -->

<!-- image -->

Figure 9. Differential Output Swing vs. Power Supply Voltage vs. Temperature, VID = 1.6 V p-p

<!-- image -->

Figure 10. Power Supply Current vs. Power Supply Voltage vs. Temperature, All Outputs Loaded (50 Ω to VCC - 2 V)

Figure 11. Absolute Phase Noise Measured @1 GHz with Agilent E5052

<!-- image -->

Figure 12. RMS Jitter vs. Input Slew Rate, VID Method

<!-- image -->

## FUNCTIONAL DESCRIPTION

## CLOCK INPUTS

The ADCLK946 accepts a differential clock input and distributes it to all six LVPECL outputs. The maximum specified frequency is the point at which the output voltage swing is 50% of the standard LVPECL swing (see Figure 4).

The device has a differential input equipped with center-tapped, differential, 100 Ω on-chip termination resistors. The input accepts dc-coupled LVPECL, CML, 3.3 V CMOS (single ended), and ac-coupled 1.8 V CMOS, LVDS, and LVPECL inputs. A VREF pin is available for biasing ac-coupled inputs (see Figure 1).

Maintain the differential input voltage swing from approximately 400 mV p-p to no more than 3.4 V p-p. See Figure 14 through Figure 17 for various clock input termination schemes.

Output jitter performance is degraded by an input slew rate below 1 V/ns, as shown in Figure 12. The ADCLK946 is specifically designed to minimize added random jitter over a wide input slew rate range. Whenever possible, clamp excessively large input signals with fast Schottky diodes because attenuators reduce the slew rate. Input signal runs of more than a few centimeters should be over low loss dielectrics or cables with good high frequency characteristics.

## CLOCK OUTPUTS

The specified performance necessitates using proper transmission line terminations. The LVPECL outputs of the ADCLK946 are designed to directly drive 800 mV into a 50 Ω cable or into microstrip/stripline transmission lines terminated with 50 Ω referenced to VCC - 2 V, as shown in Figure 14. The LVPECL output stage is shown in Figure 13. The outputs are designed for best transmission line matching. If high speed signals must be routed more than a centimeter, either the microstrip or the stripline technique is required to ensure proper transition times and to prevent excessive output ringing and pulse-width-dependent, propagation delay dispersion.

Figure 13. Simplified Schematic Diagram of the LVPECL Output Stage

<!-- image -->

Figure 14 through Figure 17 depict various LVPECL output termination schemes. When dc-coupled, VCC of the receiving buffer should match the VS\_DRV.

Thevenin-equivalent termination uses a resistor network to provide 50 Ω termination to a dc voltage that is below VOL of the LVPECL driver. In this case, VS\_DRV on the ADCLK946 should equal VCC of the receiving buffer. Although the resistor combination shown in Figure 15 results in a dc bias point of VS\_DRV - 2 V, the actual common-mode voltage is VS\_DRV -1.3 V because there is additional current flowing from the ADCLK946 LVPECL driver through the pull-down resistor.

LVPECL Y-termination is an elegant termination scheme that uses the fewest components and offers both odd- and even-mode impedance matching. Even-mode impedance matching is an important consideration for closely coupled transmission lines at high frequencies. Its main drawback is that it offers limited flexibility for varying the drive strength of the emitter-follower LVPECL driver. This can be an important consideration when driving long trace lengths but is usually not an issue.

<!-- image -->

Figure 14. DC-Coupled, 3.3 V LVPECL

<!-- image -->

Figure 15. DC-Coupled, 3.3 V LVPECL Far-End Thevenin Termination

Figure 16. DC-Coupled, 3.3 V LVPECL Y-Termination

<!-- image -->

Figure 17. AC-Coupled, LVPECL with Parallel Transmission Line

<!-- image -->

## PCB LAYOUT CONSIDERATIONS

The ADCLK946 buffer is designed for very high speed applications. Consequently, high speed design techniques must be used to achieve the specified performance. It is critically important to use low impedance supply planes for both the negative supply (VEE) and the positive supply (VCC) planes as part of a multilayer board. Providing the lowest inductance return path for switching currents ensures the best possible performance in the target application.

The following references to the ground plane assume that the VEE power plane is grounded for LVPECL operation. Note that, for ECL operation, the VCC power plane becomes the ground plane.

It is also important to adequately bypass the input and output supplies. Place a 1 µF electrolytic bypass capacitor within several inches of each VCC power supply pin to the ground plane. In addition, place multiple high quality 0.001 µF bypass capacitors as close as possible to each of the VCC supply pins, and connect the capacitors to the ground plane with redundant vias. Carefully select high frequency bypass capacitors for minimum inductance and ESR. To improve the effectiveness of the bypass at high frequencies, minimize parasitic layout inductance. Also, avoid discontinuities along input and output transmission lines that can affect jitter performance.

In a 50 Ω environment, input and output matching have a significant impact on performance. The buffer provides internal 50 Ω termination resistors for both CLK and CLK inputs. Normally, the return side is connected to the reference pin that is provided. Carefully bypass the termination potential using ceramic capacitors to prevent undesired aberrations on the input signal due to parasitic inductance in the termination return path. If the inputs are dc-coupled to a source, take care to ensure that the pins are within the rated input differential and common-mode ranges.

If the return is floated, the device exhibits a 100 Ω crosstermination, but the source must then control the commonmode voltage and supply the input bias currents.

There are ESD/clamp diodes between the input pins to prevent the application from developing excessive offsets to the input transistors. ESD diodes are not optimized for best ac performance. When a clamp is required, it is recommended that appropriate external diodes be used.

## Exposed Metal Paddle

The exposed metal paddle on the ADCLK946 package is both an electrical connection and a thermal enhancement. For the device to function properly, the paddle must be properly attached to the VEE pin.

When properly mounted, the ADCLK946 also dissipates heat through its exposed paddle. The PCB acts as a heat sink for the ADCLK946. The PCB attachment must provide a good thermal path to a larger heat dissipation area. This requires a grid of vias from the top layer down to the VEE power plane (see Figure 18). The ADCLK946 evaluation board (ADCLK946/PCBZ) provides an example of how to attach the part to the PCB.

08053-018

Figure 18. PCB Land for Attaching Exposed Paddle

<!-- image -->

## INPUT TERMINATION OPTIONS

<!-- image -->

Figure 19. Interfacing to CML Inputs

<!-- image -->

Figure 20. Interfacing to PECL Inputs

<!-- image -->

Figure 21. AC-Coupling Differential Signals Inputs, Such as LVDS

<!-- image -->

CONNECT VT, V REF , AND CLK. PLACE A BYPASS CAPACITOR FROM VT  TO GROUND. ALTERNATIVELY, V T , V REF , AND CLK CAN BE CONNECTED, GIVING A CLEANER LAYOUT AND A 180° PHASE SHIFT.

08053-022

Figure 22. Interfacing to AC-Coupled Single-Ended Inputs

## OUTLINE DIMENSIONS

PKG-003994/5111

<!-- image -->

COMPLIANT TOJEDEC STANDARDS MO-220-WGGD-8

Figure 23. 24-Lead Lead Frame Chip Scale Package [LFCSP] 4 mm × 4 mm Body and 0.75 mm Package Height CP-24-14 Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADCLK946BCPZ ADCLK946BCPZ-REEL7 ADCLK946/PCBZ | -40°C to +85°C -40°C to +85°C | 24-Lead LFCSP 24-Lead LFCSP | CP-24-14 |
|  |  |  | CP-24-14 |
|  |  | Evaluation Board |  |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

<!-- image -->

03-09-2017-B