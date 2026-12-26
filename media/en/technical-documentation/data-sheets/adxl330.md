<!-- lastmod 2018-06-22 -->
<!-- image -->

## FEATURES

3-axis sensing Small, low-profile package 4 mm × 4 mm × 1.45 mm LFCSP Low power 180 µA at VS = 1.8 V (typical) Single-supply operation 1.8 V to 3.6 V 10,000 g shock survival Excellent temperature stability BW adjustment with a single capacitor per axis RoHS/WEEE lead-free compliant

## APPLICATIONS

Cost-sensitive, low power, motion- and tilt-sensing applications

Mobile devices Gaming systems Disk drive protection Image stabilization

Sports and health devices

## Small, Low Power, 3-Axis ±3 g i MEMS ®  Accelerometer

ADXL330

## GENERAL DESCRIPTION

The ADXL330 is a small, thin, low power, complete 3-axis accelerometer with signal conditioned voltage outputs, all on a single monolithic IC. The product measures acceleration with a minimum full-scale range of ±3 g . It can measure the static acceleration of gravity in tilt-sensing applications, as well as dynamic acceleration resulting from motion, shock, or vibration.

The user selects the bandwidth of the accelerometer using the CX, CY, and CZ capacitors at the XOUT, YOUT, and ZOUT pins. Bandwidths can be selected to suit the application, with a range of 0.5 Hz to 1600 Hz for X and Y axes, and a range of 0.5 Hz to 550 Hz for the Z axis.

The ADXL330 is available in a small, low profile, 4 mm × 4 mm × 1.45 mm, 16-lead, plastic lead frame chip scale package (LFCSP\_LQ).

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

## ADXL330

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Absolute Maximum Ratings............................................................ 4 |
| ESD Caution.................................................................................. 4 |
| Pin Configuration and Function Descriptions............................. 5 |
| Typical Performance Characteristics ............................................. 6 |
| Theory of Operation ...................................................................... 11 |
| Mechanical Sensor...................................................................... 11 |

## REVISION HISTORY

9/06-Rev. 0 to Rev. A

Changes to Ordering Guide .......................................................... 14

3/06-Revision 0: Initial Version

| Performance................................................................................ | 11 |
| - | - |
| Applications..................................................................................... | 12 |
| Power Supply Decoupling......................................................... | 12 |
| Setting the Bandwidth Using C X , C Y , and C Z .......................... | 12 |
| Self Test........................................................................................ | 12 |
| Design Trade-Offs for Selecting Filter Characteristics: The Noise/BW Trade-Off.................................................................. | 12 |
| Use with Operating Voltages Other than 3 V............................. | 12 |
| Axes of Acceleration Sensitivity ............................................... | 13 |
| Outline Dimensions....................................................................... | 14 |
| Ordering Guide .......................................................................... | 14 |

## SPECIFICATIONS

TA = 25°C, VS = 3 V , CX = CY = CZ = 0.1 µF, acceleration = 0 g , unless otherwise noted. All minimum and maximum specifications are guaranteed. Typical specifications are not guaranteed.

## Table 1.

| Parameter | Conditions | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| SENSOR INPUT | Each axis |  |  |  |  |
| Measurement Range |  | ±3 | ±3.6 |  | g |
| Nonlinearity | %of full scale |  | ±0.3 |  | % |
| Package Alignment Error |  |  | ±1 |  | Degrees |
|  |  |  | ±0.1 |  |  |
| Interaxis Alignment Error |  |  |  |  | Degrees |
| Cross Axis Sensitivity 1 |  |  | ±1 |  | % |
| SENSITIVITY (RATIOMETRIC) 2 | Each axis |  |  |  |  |
| Sensitivity at X OUT ,Y OUT , Z OUT | V S = 3V | 270 | 300 | 330 | mV/ g |
| Sensitivity Change Due to Temperature | S |  | ±0.015 |  | %/°C |
| ZERO g BIAS LEVEL (RATIOMETRIC) | V = 3V Each axis |  |  |  |  |
| 0 g Voltage at X OUT ,Y OUT , Z OUT | V S = 3V | 1.2 | 1.5 | 1.8 | V |
| 0 g Offset vs. Temperature |  |  | ±1 |  | m g /°C |
| Noise Density X OUT ,Y OUT |  |  | 280 |  | µ g /√Hz rms |
| Noise Density Z OUT |  |  | 350 |  | µ g /√Hz rms |
| Bandwidth Z OUT R FILT Tolerance |  |  |  |  | kΩ |
| Bandwidth X OUT ,Y OUT T 5 5 | No external filter No external filter |  | 1600 550 32 ± 15% |  | Hz Hz |
| Sensor Resonant Frequency |  |  | 5.5 |  | kHz |
| SELF TEST T 6 |  |  |  |  |  |
| Logic Input Low |  |  | +0.6 |  | V |
| Logic Input High |  |  | +2.4 |  | V |
| ST Actuation Current |  |  | +60 |  | μA |
| Output Change at X OUT | Self test 0 to 1 |  | -150 |  | mV |
| Output Change atY OUT | Self test 0 to 1 |  | +150 |  | mV |
| Output Change at Z OUT | Self test 0 to 1 |  | -60 |  | mV |
| OUTPUT AMPLIFIER |  |  |  |  |  |
| Output Swing Low | No load |  | 0.1 |  | V |
| Output Swing High | No load |  | 2.8 |  | V |
| POWER SUPPLY |  |  |  |  |  |
| Operating Voltage Range |  | 1.8 |  | 3.6 | V |
| Supply Current | V S = 3V |  | 320 |  | μA |
| Turn-On Time 7 | No external filter |  | 1 |  | ms |
| TEMPERATURE |  |  |  |  |  |
| Operating Temperature Range |  | -25 |  | +70 | °C |

1  Defined as coupling between any two axes.

2 Sensitivity is essentially ratiometric to VS.

3  Defined as the output change from ambient-to-maximum temperature or ambient-to-minimum temperature.

4 Actual frequency response controlled by user-supplied external filter capacitors (CX, CY, CZ).

5 Bandwidth with external capacitors = 1/(2 × π × 32 kΩ × C). For CX, CY = 0.003 µF, bandwidth = 1.6 kHz. For CZ = 0.01 µF, bandwidth = 500 Hz. For CX, CY, CZ = 10 µF, bandwidth = 0.5 Hz.

6 Self-test response changes cubically with VS.

7 Turn-on time is dependent on CX, CY, CZ and is approximately 160 × CX or CY or CZ + 1 ms, where CX, CY, CZ are in µF.

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| Acceleration (Any Axis, Unpowered) | 10,000 g |
| Acceleration (Any Axis, Powered) | 10,000 g |
| V S | -0.3V to +7.0V |
| All Other Pins | (COM-0.3V)to(V S +0.3V) |
| Output Short-Circuit Duration (Any Pin to Common) | Indefinite |
| Temperature Range (Powered) | -55°C to +125°C |
| Temperature Range (Storage) | -65°C to +150°C |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

Figure 2. Recommended Soldering Profile

<!-- image -->

Table 3. Recommended Soldering Profile

| Profile Feature | Sn63/Pb37 | Pb-Free |
| - | - | - |
| Average Ramp Rate (T L to T P ) | 3°C/s max | 3°C/s max |
| Preheat |  |  |
| MinimumTemperature (T SMIN ) | 100°C | 150°C |
| MaximumTemperature (T SMAX ) | 150°C | 200°C |
| Time (T SMIN to T SMAX ), t S | 60 s to 120 s | 60 s to 180 s |
| T SMAX to T L |  |  |
| Ramp-Up Rate | 3°C/s max | 3°C/s max |
| Time Maintained Above Liquidous (T L ) |  |  |
| Liquidous Temperature (T L ) | 183°C | 217°C |
| Time (t L ) | 60 s to 150 s | 60 s to 150 s |
| Peak Temperature (T P ) | 240°C + 0°C/-5°C | 260°C + 0°C/-5°C |
| Time within 5°C of Actual Peak Temperature (t P ) | 10 s to 30 s | 20 s to 40 s |
| Ramp-Down Rate | 6°C/s max | 6°C/s max |
| Time 25°C to Peak Temperature | 6 minutes max | 8 minutes max |

## ESD CAUTION

ESD (electrostatic discharge) sensitive device. Electrostatic charges as high as 4000 V readily accumulate on the human  body  and  test  equipment  and  can  discharge  without  detection.  Although  this  product  features proprietary  ESD  protection  circuitry,  permanent  damage  may  occur  on  devices  subjected  to  high  energy electrostatic discharges. Therefore, proper ESD precautions are recommended  to  avoid performance degradation or loss of functionality.

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 3. Pin Configuration

<!-- image -->

Table 4. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | NC | No Connect |
| 2 | ST | Self Test |
| 3 | COM | Common |
| 4 | NC | No Connect |
| 5 | COM | Common |
| 6 | COM | Common |
| 7 | COM | Common |
| 8 | Z OUT | Z Channel Output |
| 9 | NC | No Connect |
| 10 | Y OUT | Y Channel Output |
| 11 | NC | No Connect |
| 12 | X OUT | X Channel Output |
| 13 | NC | No Connect |
| 14 | V S | Supply Voltage (1.8V to 3.6 V) |
| 15 | V S | Supply Voltage (1.8V to 3.6 V) |
| 16 | NC | No Connect |

Figure 4. Recommended PCB Layout

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

N &gt; 1000 for all typical performance plots, unless otherwise noted.

<!-- image -->

Figure 5. X-Axis Zero g Bias at 25°C, VS = 3 V

<!-- image -->

Figure 6. Y-Axis Zero g Bias at 25°C, VS = 3 V

<!-- image -->

Figure 7. Z-Axis Zero g Bias at 25°C, VS = 3 V

<!-- image -->

Figure 8. X-Axis Zero g Bias at 25°C, VS = 2 V

Figure 9. Y-Axis Zero g Bias at 25°C, VS = 2 V

<!-- image -->

Figure 10. Z-Axis Zero g Bias at 25°C, VS = 2 V

<!-- image -->

<!-- image -->

Figure 11. X-Axis Zero g Bias Temperature Coefficient, VS = 3 V

<!-- image -->

Figure 12. Y-Axis Zero g Bias Temperature Coefficient, VS = 3 V

<!-- image -->

Figure 13. Z-Axis Zero g Bias Temperature Coefficient, VS = 3 V

<!-- image -->

Figure 14. X-Axis Zero g Bias vs. Temperature-8 Parts Soldered to PCB

Figure 15. Y-Axis Zero g Bias vs. Temperature-8 Parts Soldered to PCB

<!-- image -->

Figure 16. Z-Axis Zero g Bias vs. Temperature-8 Parts Soldered to PCB

<!-- image -->

## ADXL330

<!-- image -->

Figure 17. X-Axis Sensitivity at 25°C, VS = 3 V

<!-- image -->

Figure 18. Y-Axis Sensitivity at 25°C, VS = 3 V

<!-- image -->

Figure 19. Z-Axis Sensitivity at 25°C, VS = 3 V

<!-- image -->

Figure 20. X-Axis Sensitivity at 25°C, VS = 2 V

Figure 21. Y-Axis Sensitivity at 25°C, VS = 2 V

<!-- image -->

Figure 22. Z-Axis Sensitivity at 25°C, VS = 2 V

<!-- image -->

<!-- image -->

Figure 23. X-Axis Sensitivity Drift Over Temperature, VS = 3 V

<!-- image -->

Figure 24. Y-Axis Sensitivity Drift Over Temperature, VS = 3 V

<!-- image -->

Figure 25. Z-Axis Sensitivity Drift Over Temperature, VS = 3 V

<!-- image -->

Figure 26. X-Axis Sensitivity vs. Temperature 8 Parts Soldered to PCB, VS = 3 V

Figure 27. Y-Axis Sensitivity vs. Temperature 8 Parts Soldered to PCB, VS = 3 V

<!-- image -->

Figure 28. Z-Axis Sensitivity vs. Temperature 8 Parts Soldered to PCB, VS = 3 V

<!-- image -->

## ADXL330

Figure 29. Typical Current Consumption vs. Supply Voltage

<!-- image -->

Figure 30. Typical Turn-On Time-CX, CY, CZ = 0.0047 µF, VS = 3 V

<!-- image -->

## THEORY OF OPERATION

The ADXL330 is a complete 3-axis acceleration measurement system on a single monolithic IC. The ADXL330 has a measurement range of ±3 g minimum. It contains a polysilicon surface micromachined sensor and signal conditioning circuitry to implement an open-loop acceleration measurement architecture. The output signals are analog voltages that are proportional to acceleration. The accelerometer can measure the static acceleration of gravity in tilt sensing applications as well as dynamic acceleration resulting from motion, shock, or vibration.

The sensor is a polysilicon surface micromachined structure built on top of a silicon wafer. Polysilicon springs suspend the structure over the surface of the wafer and provide a resistance against acceleration forces. Deflection of the structure is measured using a differential capacitor that consists of independent fixed plates and plates attached to the moving mass. The fixed plates are driven by 180° out-of-phase square waves. Acceleration deflects the moving mass and unbalances the differential capacitor resulting in a sensor output whose amplitude is proportional to acceleration. Phase-sensitive demodulation techniques are then used to determine the magnitude and direction of the acceleration.

The demodulator output is amplified and brought off-chip through a 32 kΩ resistor. The user then sets the signal bandwidth of the device by adding a capacitor. This filtering improves measurement resolution and helps prevent aliasing.

## MECHANICAL SENSOR

The ADXL330 uses a single structure for sensing the X, Y, and Z axes. As a result, the three axes sense directions are highly orthogonal with little cross axis sensitivity. Mechanical misalignment of the sensor die to the package is the chief source of cross axis sensitivity. Mechanical misalignment can, of course, be calibrated out at the system level.

## PERFORMANCE

Rather than using additional temperature compensation circuitry, innovative design techniques ensure high performance is built-in to the ADXL330. As a result, there is neither quantization error nor nonmonotonic behavior, and temperature hysteresis is very low (typically less than 3 m g over the -25°C to +70°C temperature range).

Figure 14, Figure 15, and Figure 16 show the zero g output performance of eight parts (X-, Y-, and Z-axis) soldered to a PCB over a -25°C to +70°C temperature range.

Figure 26, Figure 27, and Figure 28 demonstrate the typical sensitivity shift over temperature for supply voltages of 3 V . This is typically better than ±1% over the -25°C to +70°C temperature range.

## APPLICATIONS

## POWER SUPPLY DECOUPLING

For most applications, a single 0.1 µF capacitor, CDC, placed close to the ADXL330 supply pins adequately decouples the accelerometer from noise on the power supply. However, in applications where noise is present at the 50 kHz internal clock frequency (or any harmonic thereof), additional care in power supply bypassing is required as this noise can cause errors in acceleration measurement. If additional decoupling is needed, a 100 Ω (or smaller) resistor or ferrite bead can be inserted in the supply line. Additionally, a larger bulk bypass capacitor (1 µF or greater) can be added in parallel to CDC. Ensure that the connection from the ADXL330 ground to the power supply ground is low impedance because noise transmitted through ground has a similar effect as noise transmitted through VS.

## SETTING THE BANDWIDTH USING CX, CY, AND CZ

The ADXL330 has provisions for band limiting the XOUT, YOUT, and ZOUT pins. Capacitors must be added at these pins to implement low-pass filtering for antialiasing and noise reduction. The equation for the 3 dB bandwidth is

<!-- formula-not-decoded -->

or more simply

<!-- formula-not-decoded -->

The tolerance of the internal resistor (RFILT) typically varies as much as ±15% of its nominal value (32 kΩ), and the bandwidth varies accordingly. A minimum capacitance of 0.0047 μF for CX, CY, and CZ is recommended in all cases.

Table 5. Filter Capacitor Selection, CX, CY, and CZ

| Bandwidth (Hz) | Capacitor (µF) |
| - | - |
| 1 | 4.7 |
| 10 | 0.47 |
| 50 | 0.10 |
| 100 | 0.05 |
| 200 | 0.027 |
| 500 | 0.01 |

## SELF TEST

The ST pin controls the self test feature. When this pin is set to VS, an electrostatic force is exerted on the accelerometer beam. The resulting movement of the beam allows the user to test if the accelerometer is functional. The typical change in output is -500 m g (corresponding to -150 mV) in the X-axis, 500 m g (or 150 mV) on the Y-axis, and -200 m g (or -60 mV) on the Z-axis. This ST pin may be left open circuit or connected to common (COM) in normal use.

Never expose the ST pin to voltages greater than VS + 0.3 V . If this cannot be guaranteed due to the system design (for instance, if there are multiple supply voltages), then a low VF clamping diode between ST and VS is recommended.

## DESIGN TRADE-OFFS FOR SELECTING FILTER CHARACTERISTICS: THE NOISE/BW TRADE-OFF

The selected accelerometer bandwidth ultimately determines the measurement resolution (smallest detectable acceleration). Filtering can be used to lower the noise floor to improve the resolution of the accelerometer. Resolution is dependent on the analog filter bandwidth at XOUT, YOUT, and ZOUT.

The output of the ADXL330 has a typical bandwidth of greater than 500 Hz. The user must filter the signal at this point to limit aliasing errors. The analog bandwidth must be no more than half the analog-to-digital sampling frequency to minimize aliasing. The analog bandwidth can be further decreased to reduce noise and improve resolution.

The ADXL330 noise has the characteristics of white Gaussian noise, which contributes equally at all frequencies and is described in terms of μ g /√Hz (the noise is proportional to the square root of the accelerometer bandwidth). The user should limit bandwidth to the lowest frequency needed by the application to maximize the resolution and dynamic range of the accelerometer.

With the single-pole, roll-off characteristic, the typical noise of the ADXL330 is determined by

<!-- formula-not-decoded -->

Often, the peak value of the noise is desired. Peak-to-peak noise can only be estimated by statistical methods. Table 6 is useful for estimating the probabilities of exceeding various peak values, given the rms value.

## Table 6. Estimation of Peak-to-Peak Noise

| Peak-to-PeakValue | %ofTimethat Noise Exceeds Nominal Peak-to-PeakValue |
| - | - |
| 2 × rms | 32 |
| 4 × rms | 4.6 |
| 6 × rms | 0.27 |
| 8 × rms | 0.006 |

## USE WITH OPERATING VOLTAGES OTHER THAN 3 V

The ADXL330 is tested and specified at VS = 3 V; however, it can be powered with VS as low as 1.8 V or as high as 3.6 V . Note that some performance parameters change as the supply voltage is varied.

The ADXL330 output is ratiometric, therefore, the output sensitivity (or scale factor) varies proportionally to the supply voltage. At VS = 3.6 V , the output sensitivity is typically 360 mV/ g . At VS = 2 V , the output sensitivity is typically 195 mV/ g .

The zero g bias output is also ratiometric, so the zero g output is nominally equal to VS/2 at all supply voltages.

The output noise is not ratiometric but is absolute in volts; therefore, the noise density decreases as the supply voltage increases. This is because the scale factor (mV/ g ) increases while the noise voltage remains constant. At VS = 3.6 V , the X- and Y-axis noise density is typically 230 µ g /√Hz, while at VS = 2 V , the X- and Y-axis noise density is typically 350 μ g /√Hz.

Self test response in g is roughly proportional to the square of the supply voltage. However, when ratiometricity of sensitivity is factored in with supply voltage, the self test response in volts is roughly proportional to the cube of the supply voltage. For example, at VS = 3.6 V , the self test response for the ADXL330 is approximately -275 mV for the X-axis, +275 mV for the Y-axis, and -100 mV for the Z-axis.

## ADXL330

At VS = 2 V , the self test response is approximately -60 mV for the X-axis, +60 mV for the Y-axis, and -25 mV for the Z-axis.

The supply current decreases as the supply voltage decreases. Typical current consumption at VS = 3.6 V is 375 µA, and typical current consumption at VS = 2 V is 200 µA.

## AXES OF ACCELERATION SENSITIVITY

Figure 31. Axes of Acceleration Sensitivity, Corresponding Output Voltage Increases When Accelerated Along the Sensitive Axis

<!-- image -->

Figure 32. Output Response vs. Orientation to Gravity

<!-- image -->

## ADXL330

## OUTLINE DIMENSIONS

<!-- image -->

* STACKED DIE WITH GLASS SEAL.

Figure 33. 16-Lead Lead Frame Chip Scale Package [LFCSP\_LQ] 4 mm × 4 mm Body, Thick Quad (CP-16-5a*)

Dimensions shown in millimeters

| Model | Measurement Range | SpecifiedVoltage | Temperature Range | Package Description | Package Option |
| - | - | - | - | - | - |
| ADXL330KCPZ 1 | ±3 g | 3V | -25°C to +70°C | 16-Lead LFCSP_LQ | CP-16-5a |
| ADXL330KCPZ-RL 1 | ±3 g | 3V | -25°C to +70°C | 16-Lead LFCSP_LQ | CP-16-5a |
| EVAL-ADXL330Z 1 |  |  |  | Evaluation Board |  |

## ORDERING GUIDE

1 Z = Pb-free part.

072606-A

| ADXL330 |
| - |

## NOTES

ADXL330

NOTES

<!-- image -->