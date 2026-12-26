<!-- lastmod 2015-01-26 -->
<!-- image -->

## FEATURES

Operating frequency: 7.0 GHz Broadband random jitter: 50 fs rms On-chip input terminations Power supply (VCC - VEE): 2.5 V to 3.3 V

## APPLICATIONS

Low jitter clock distribution Clock and data signal restoration Level translation Wireless communications Wired communications Medical and industrial imaging

ATE and high performance instrumentation

## GENERAL DESCRIPTION

The ADCLK944 is an ultrafast clock fanout buffer fabricated on the Analog Devices, Inc., proprietary XFCB3 silicon germanium (SiGe) bipolar process. This device is designed for high speed applications requiring low jitter.

The device has a differential input equipped with center-tapped, differential, 100 Ω on-chip termination resistors. The input can accept dc-coupled LVPECL, CML, 3.3 V CMOS (single-ended), and ac-coupled 1.8 V CMOS, LVDS, and LVPECL inputs. A VREF pin is available for biasing ac-coupled inputs.

## 2.5 V/3.3 V, Four LVPECL Outputs, SiGe Clock Fanout Buffer

ADCLK944

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

The ADCLK944 features four full-swing emitter-coupled logic (ECL) output drivers. For LVPECL (positive ECL) operation, bias VCC to the positive supply and VEE to ground. For ECL operation, bias VCC to ground and VEE to the negative supply.

The ECL output stages are designed to directly drive 800 mV each side into 50 Ω terminated to VCC - 2 V for a total differential output swing of 1.6 V .

The ADCLK944 is available in a 16-lead LFCSP and is specified for operation over the standard industrial temperature range of -40°C to +85°C.

## ADCLK944

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Clock Inputs and Outputs........................................................... 3 |
| Timing Characteristics ................................................................ 3 |
| Power.............................................................................................. 4 |
| Absolute Maximum Ratings............................................................ 5 |
| Determining Junction Temperature .......................................... 5 |

## REVISION HISTORY

3/10-Revision 0: Initial Version

| ESD Caution...................................................................................5 |
| - |
| Thermal Performance...................................................................5 |
| Pin Configuration and Function Descriptions..............................6 |
| Typical Performance Characteristics ..............................................7 |
| Theory of Operation .........................................................................9 |
| Clock Inputs...................................................................................9 |
| Clock Outputs................................................................................9 |
| PCB Layout Considerations...................................................... 10 |
| Input Termination Options....................................................... 11 |
| Outline Dimensions....................................................................... 12 |
| Ordering Guide .......................................................................... 12 |

## SPECIFICATIONS

Typical values are given for VCC - VEE = 3.3 V and TA = 25°C, unless otherwise noted. Minimum and maximum values are given for the full VCC - VEE = 3.3 V + 10% to 2.5 V - 5% and TA = -40°C to +85°C variation, unless otherwise noted.

## CLOCK INPUTS AND OUTPUTS

## Table 1.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| DC INPUT CHARACTERISTICS Input Common-ModeVoltage Input Differential Voltage Input Capacitance Input Resistance Single-Ended Mode Differential Mode CommonMode Input Bias Current | V ICM V ID C IN R IN | V EE + 1.35 0.4 | 0.4 50 100 50 20 | V CC - 0.1 3.4 | V V p-p pF Ω Ω kΩ µA | ±1.7V between input pins V T open |
| DC OUTPUT CHARACTERISTICS Output Voltage High Level Output Voltage Low Level Output Voltage, Single-Ended Voltage Reference Output Voltage Output Resistance | V OH V OL V O V REF | V CC - 1.26 V CC - 1.99 600 | (V CC + 1)/2 250 | V CC - 0.76 V CC - 1.54 960 | V V mV V Ω | Load = 50 Ωto (V CC - 2.0 V) Load = 50 Ωto (V CC - 2.0 V) V OH -V OL , output static -500 µA to +500 µA |

## TIMING CHARACTERISTICS

Table 2.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| AC PERFORMANCE |  |  |  |  |  |  |
| Maximum Output Frequency |  | 6.2 | 7.0 |  | GHz | Differential output voltage swing > 0.8V (see Figure 4) |
| Output Rise/Fall Time | t R | 35 | 50 | 75 | ps | 20% to 80%, measured differentially |
| Propagation Delay | t PD | 70 | 100 | 130 | ps fs/°C | V ID = 1.6V p-p |
| Temperature Coefficient |  |  | 75 |  |  |  |
| Output-to-Output Skew 1 |  |  |  | 15 | ps |  |
| Part-to-Part Skew |  |  |  | 35 | ps | V ID = 1.6V p-p |
| Additive Time Jitter |  |  |  |  |  |  |
| Integrated Random Jitter |  |  | 26 |  | fs rms | BW=12kHzto20 MHz, CLK = 1 GHz |
| Broadband Random Jitter 2 |  |  | 50 |  | fs rms | V ID = 1.6V p-p, 8 V/ns,V ICM = 2V |
| CLOCK OUTPUT PHASE NOISE |  |  |  |  |  |  |
| Absolute Phase Noise |  |  |  |  |  | Input slew rate > 1 V/ns (see Figure 11) |
| f IN = 1 GHz |  |  | -118 |  | dBc/Hz | 100 Hz offset |
|  |  |  | -135 |  | dBc/Hz | 1 kHz offset |
|  |  |  | -144 |  | dBc/Hz | 10 kHz offset |
|  |  |  | -150 |  | dBc/Hz | 100 kHz offset |
|  |  |  | -150 |  | dBc/Hz | >1 MHz offset |

## ADCLK944

## POWER

Table 3.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| POWER SUPPLY |  |  |  |  |  |  |
| Supply Voltage Requirement | V CC -V EE | 2.375 |  | 3.63 | V | 3.3V + 10% to 2.5V-5% |
| Power Supply Current |  |  |  |  |  | Static |
| Negative Supply Current | I VEE |  | 35 |  | mA | V CC -V EE = 2.5V±5% |
|  | I VEE |  | 37 | 49 | mA | V CC -V EE = 3.3V ± 10% |
| Positive Supply Current | I VCC |  | 139 |  | mA | V CC -V EE = 2.5V±5% |
|  | I VCC |  | 138 | 165 | mA | V CC -V EE = 3.3V ± 10% |
| Power Supply Rejection 1 | PSR VCC |  | -3 |  | ps/V |  |
| Output Swing Supply Rejection 2 | PSR VCC |  | 28 |  | dB |  |

## ABSOLUTE MAXIMUM RATINGS

Table 4.

| Parameter | Rating |
| - | - |
| Supply Voltage V CC -V EE Input Voltage CLK, CLK CLK to CLK Input Termination,V T to CLK, CLK Input Current, CLK, CLK toV T Pin (CML, LVPECL Termination) MaximumVoltage on Output Pins Maximum Output Current Voltage Reference (V REF ) Operating Temperature Ambient Range | 6.0V V EE - 0.5V toV CC + 0.5V ±1.8V ±2V ±40mA V CC + 0.5V 35mA V CC toV EE -40°C to +85°C |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## THERMAL PERFORMANCE

## Table 5.

| Parameter | Symbol | Description | Value 1 | Unit |
| - | - | - | - | - |
| Junction-to-Ambient Thermal Resistance |  |  |  |  |
| Still Air | θ JA | Per JEDEC JESD51-2 |  |  |
| 0.0 m/sec Airflow |  |  | 78 | °C/W |
| Moving Air | θ JMA | Per JEDEC JESD51-6 |  |  |
| 1.0 m/sec Airflow |  |  | 68 | °C/W |
| 2.5 m/sec Airflow |  |  | 61 | °C/W |
| Junction-to-Board Thermal Resistance | θ JB | Per JEDEC JESD51-8 |  |  |
| Moving Air |  |  |  |  |
| 1.0 m/sec Airflow |  |  | 49 | °C/W |
| Junction-to-Case Thermal Resistance (Die-to-Heat Sink) | θ JC | Per MIL-STD-883, Method 1012.1 |  |  |
| Still Air |  |  |  |  |
| 0.0 m/sec Airflow |  |  | 1.5 | °C/W |
| Junction-to-Top-of-Package Characterization Parameter | Ψ JT |  |  |  |
| Still Air |  | Per JEDEC JESD51-2 |  |  |
| 0.0 m/sec Airflow |  |  | 2.0 | °C/W |

## DETERMINING JUNCTION TEMPERATURE

To determine the junction temperature on the application printed circuit board (PCB), use the following equation:

<!-- formula-not-decoded -->

## where:

TJ is the junction temperature (°C).

TCASE is the case temperature (°C) measured by the customer at the top center of the package.

ΨJT is as indicated in Table 5.

PD is the power dissipation.

Values of θJA are provided for package comparison and PCB design considerations. θJA can be used for a first-order approximation of TJ using the following equation:

<!-- formula-not-decoded -->

where TA is the ambient temperature (°C).

Values of θJB are provided in Table 5 for package comparison and PCB design considerations.

## ESD CAUTION

<!-- image -->

## ADCLK944

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

Table 6. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | CLK | Differential Input (Positive). |
| 2 | V T | Center Tap. This pin provides the center tap of a 100 Ωinput resistor for the CLK and CLK inputs. |
| 3 | V REF | Reference Voltage. This pin provides the reference voltage for biasing ac-coupled CLK and CLK inputs. |
| 4 | CLK | Differential Input (Negative). |
| 5, 16 | V EE | Negative Supply Pin. |
| 6, 7 | Q3, Q3 | Differential LVPECL Outputs. |
| 8, 13 | V CC | Positive Supply Pin. |
| 9, 10 | Q2, Q2 | Differential LVPECL Outputs. |
| 11, 12 | Q1, Q1 | Differential LVPECL Outputs. |
| 14, 15 | Q0, Q0 | Differential LVPECL Outputs. |
|  | EPAD | The exposed pad must be connected toV EE . |

## TYPICAL PERFORMANCE CHARACTERISTICS

VCC = 3.3 V , VEE = 0.0 V , VICM = VREF, TA = 25°C, clock outputs terminated at 50 Ω to VCC - 2 V , unless otherwise noted.

08770-003

<!-- image -->

Figure 3. LVPECL Differential Output Waveform at 200 MHz

<!-- image -->

Figure 4. Differential Output Voltage Swing vs. Frequency

<!-- image -->

Figure 5. Propagation Delay vs. Differential Input Voltage Swing

<!-- image -->

Figure 6. LVPECL Differential Output Waveform at 1000 MHz

Figure 7. Differential Output Voltage Swing vs. Power Supply Voltage and Temperature, VID = 1.6 V p-p

<!-- image -->

Figure 8. Propagation Delay vs. DC Common-Mode Voltage

<!-- image -->

## ADCLK944

<!-- image -->

Figure 9. Power Supply Current vs. Power Supply Voltage and Temperature, All Outputs Loaded (50 Ω to VCC - 2 V)

Figure 10. Absolute Phase Noise Measured at 1 GHz with Agilent E5052B

<!-- image -->

Figure 11. Random Jitter vs. Input Slew Rate, VID Method

<!-- image -->

## THEORY OF OPERATION

## CLOCK INPUTS

The ADCLK944 accepts a differential clock input and distributes it to all four LVPECL outputs. The maximum specified frequency is the point at which the output voltage swing is 50% of the standard LVPECL swing (see Figure 4).

The device has a differential input equipped with center-tapped, differential, 100 Ω on-chip termination resistors. The input can accept dc-coupled LVPECL, CML, 3.3 V CMOS (single-ended, 3.3 V operation only), and ac-coupled 1.8 V CMOS, LVDS, and LVPECL inputs. A VREF pin is available for biasing ac-coupled inputs (see Figure 20 and Figure 21).

Maintain the differential input voltage swing from approximately 400 mV p-p to no more than 3.4 V p-p. See Figure 18 through Figure 21 for various clock input termination schemes.

Output jitter performance is significantly degraded by an input slew rate below 1 V/ns, as shown in Figure 11. The ADCLK944 is specifically designed to minimize added random jitter over a wide input slew rate range. Whenever possible, clamp excessively large input signals with fast Schottky diodes because attenuators reduce the slew rate. Input signal runs of more than a few centimeters should be over low loss dielectrics or cables with good high frequency characteristics.

## CLOCK OUTPUTS

The specified performance necessitates using proper transmission line terminations. The LVPECL outputs of the ADCLK944 are designed to directly drive 800 mV into a 50 Ω cable or into microstrip/stripline transmission lines terminated with 50 Ω referenced to VCC - 2 V , as shown in Figure 13. The LVPECL output stage is shown in Figure 12. The outputs are designed for best transmission line matching. If high speed signals must be routed more than a centimeter, either the microstrip or the stripline technique is required to ensure proper transition times and to prevent excessive output ringing and pulse-width-dependent propagation delay dispersion.

Figure 12. Simplified Schematic Diagram of the LVPECL Output Stage

<!-- image -->

Figure 13 through Figure 16 depict various LVPECL output termination schemes. When dc-coupled, VCC of the receiving buffer should match VS\_DRV.

Figure 13. DC-Coupled, 3.3 V LVPECL

<!-- image -->

Thevenin-equivalent termination uses a resistor network to provide 50 Ω termination to a dc voltage that is below VOL of the LVPECL driver. In this case, VS\_DRV on the ADCLK944 should equal VCC of the receiving buffer. Although the resistor combination shown in Figure 14 results in a dc bias point of VS\_DRV - 2 V , the actual common-mode voltage is VS\_DRV - 1.3 V because there is additional current flowing from the ADCLK944 LVPECL driver through the pull-down resistor.

Figure 14. DC-Coupled, 3.3 V LVPECL Far-End Thevenin Termination

<!-- image -->

LVPECL Y-termination (see Figure 15) is an elegant termination scheme that uses the fewest components and offers both oddand even-mode impedance matching. Even-mode impedance matching is an important consideration for closely coupled transmission lines at high frequencies. Its main drawback is that it offers limited flexibility for varying the drive strength of the emitterfollower LVPECL driver. This can be an important consideration when driving long trace lengths but is usually not an issue.

Figure 15. DC-Coupled, 3.3 V LVPECL Y-Termination

<!-- image -->

Figure 16. AC-Coupled LVPECL with Parallel Transmission Line

<!-- image -->

## ADCLK944

## PCB LAYOUT CONSIDERATIONS

The ADCLK944 buffer is designed for very high speed applications. Consequently, high speed design techniques must be used to achieve the specified performance. It is critically important to use low impedance supply planes for both the negative supply (VEE) and the positive supply (VCC) planes as part of a multilayer board. Providing the lowest inductance return path for switching currents ensures the best possible performance in the target application.

The following references to the ground plane assume that the VEE power plane is grounded for LVPECL operation. Note that, for ECL operation, the VCC power plane becomes the ground plane.

It is also important to adequately bypass the input and output supplies. Place a 1 µF electrolytic bypass capacitor within several inches of each VCC power supply pin to the ground plane. In addition, place multiple high quality 0.001 μF bypass capacitors as close as possible to each VCC supply pin, and connect the capacitors to the ground plane with redundant vias. Select high frequency bypass capacitors for minimum inductance and ESR. To improve the effectiveness of the bypass at high frequencies, minimize parasitic layout inductance. Also, avoid discontinuities along input and output transmission lines; such discontinuities can affect jitter performance.

In a 50 Ω environment, input and output matching have a significant impact on performance. The buffer provides internal 50 Ω termination resistors for both the CLK and CLK inputs. Normally, the return side is connected to the reference pin that is provided. Bypass the termination potential using ceramic capacitors to prevent undesired aberrations on the input signal due to parasitic inductance in the termination return path. If the inputs are dccoupled to a source, take care to ensure that the pins are within the rated input differential and common-mode voltage ranges.

If the return is floated, the device exhibits a 100 Ω cross-termination, but the source must then control the common-mode voltage and supply the input bias currents.

ESD/clamp diodes between the input pins prevent the application from developing excessive offsets to the input transistors. ESD diodes are not optimized for best ac performance. When a clamp is required, it is recommended that appropriate external diodes be used.

## Exposed Metal Paddle

The exposed metal paddle on the ADCLK944 package is both an electrical connection and a thermal enhancement. For the device to function properly, the paddle must be properly attached to the VEE pins.

When properly mounted, the ADCLK944 also dissipates heat through its exposed paddle. The PCB acts as a heat sink for the ADCLK944. The PCB attachment must provide a good thermal path to a larger heat dissipation area. This requires a grid of vias from the top layer of the PCB down to the VEE power plane (see Figure 17). The ADCLK944 evaluation board (ADCLK944/PCBZ) provides an example of how to attach the part to the PCB.

Figure 17. PCB Land for Attaching Exposed Paddle

<!-- image -->

## INPUT TERMINATION OPTIONS

<!-- image -->

Figure 18. Interfacing to CML Inputs

<!-- image -->

Figure 19. Interfacing to PECL Inputs

<!-- image -->

Figure 20. AC Coupling Differential Signal Inputs, Such as LVDS

<!-- image -->

CONNECT V T , V REF , AND CLK TOGETHER. PLACE A BYPASS CAPACITOR FROM V T  TO GROUND. ALTERNATIVELY, V T , V REF , AND CLK CAN BE CONNECTED TOGETHER, GIVING A CLEANE R

LAY 08770-022 OUT AND A 180° PHASE SHIFT.

Figure 21. Interfacing to AC-Coupled, Single-Ended Inputs

## ADCLK944

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TOJEDEC STANDARDS MO-220-WEED-6.

Figure 22. 16-Lead Lead Frame Chip Scale Package [LFCSP\_WQ] 3 mm × 3 mm Body, Very Very Thin Quad (CP-16-18)

Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option | Branding Code |
| - | - | - | - | - |
| ADCLK944BCPZ-R2 ADCLK944BCPZ-R7 ADCLK944BCPZ-WP ADCLK944/PCBZ | -40°C to +85°C -40°C to +85°C -40°C to +85°C | 16-Lead LFCSP_WQ 16-Lead LFCSP_WQ 16-Lead LFCSP_WQ Evaluation Board | CP-16-18 CP-16-18 CP-16-18 | Y2K Y2K Y2K |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

<!-- image -->

111808-A