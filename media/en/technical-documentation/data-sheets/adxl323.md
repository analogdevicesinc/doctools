<!-- lastmod 2018-06-22 -->
<!-- image -->

## FEATURES

2-axis sensing Small, low-profile package 4 mm × 4 mm × 1.45 mm LFCSP\_LQ Low power 180 µA at VS = 1.8 V (typical) Single-supply operation 1.8 V to 5.25 V 10,000 g shock survival Excellent temperature stability BW adjustment with a single capacitor per axis RoHS/WEEE lead-free compliant

## APPLICATIONS

Cost-sensitive, low power, motion- and tilt-sensing applications

Mobile devices Gaming systems Disk drive protection Image stabilization

Sports and health devices

## Small, Low Power, 2-Axis ±3 g

## i MEMS ®  Accelerometer

ADXL323

## GENERAL DESCRIPTION

The ADXL323 is a small, thin, low power, complete 2-axis accelerometer with signal-conditioned voltage outputs, all on a single, monolithic IC. The product measures acceleration with a minimum full-scale range of ±3 g . It can measure the static acceleration of gravity in tilt-sensing applications, as well as dynamic acceleration resulting from motion, shock, or vibration.

The user selects the bandwidth of the accelerometer using the CX and CY capacitors at the XOUT and YOUT pins. Bandwidths can be selected to suit the application, with a range of 0.5 Hz to 1600 Hz.

The ADXL323 is available in a small, low profile, 4 mm × 4 mm × 1.45 mm, 16-lead, plastic lead frame chip scale package (LFCSP\_LQ).

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

## ADXL323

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

8/06-Revision 0: Initial Version

| Performance................................................................................ | 11 |
| - | - |
| Applications..................................................................................... | 12 |
| Power Supply Decoupling......................................................... | 12 |
| Setting the Bandwidth Using C X , C Y , and C Z .......................... | 12 |
| Self Test........................................................................................ | 12 |
| Design Trade-Offs for Selecting Filter Characteristics: The Noise/BW Trade-Off.................................................................. | 12 |
| Use with Operating Voltages Other Than 3 V........................... | 12 |
| Axes of Acceleration Sensitivity ............................................... | 13 |
| Outline Dimensions....................................................................... | 14 |
| Ordering Guide .......................................................................... | 14 |

## SPECIFICATIONS

TA = 25°C, VS = 3 V , CX = CY = 0.1 µF, acceleration = 0 g , unless otherwise noted. All minimum and maximum specifications are guaranteed. Typical specifications are not guaranteed.

## Table 1.

| Parameter | Conditions | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| SENSOR INPUT Nonlinearity Package Alignment Error | Each axis %of full scale | ±3 | ±3.6 ±0.3 ±1 ±0.1 ±1 |  | g % Degrees Degrees |
| Measurement Range Inter-Axis Alignment Error Cross Axis Sensitivity 1 SENSITIVITY (RATIOMETRIC) 2 Sensitivity at X OUT ,Y OUT Sensitivity Change Due to Temperature | Each axis V S = 3V V S = 3V | 270 | 300 ±0.015 | 330 | % mV/ g %/°C |
| ZERO g BIAS LEVEL (RATIOMETRIC) 0 g Voltage at X OUT ,Y OUT 0 g Offset vs. Temperature NOISE PERFORMANCE Noise Density X OUT ,Y OUT FREQUENCY RESPONSE 4 Bandwidth X ,Y 5 | Each axis V S = 3V | 1.35 | 1.5 ±0.6 280 | 1.65 | V m g /°C µ g /√Hz rms |
| OUT OUT T R FILT Tolerance Sensor Resonant Frequency SELF TEST T 6 Logic Input Low Logic Input High | No external filter |  | 1600 32 ± 15% 5.5 +0.6 |  | Hz kΩ kHz V |
| ST Actuation Current | Self Test 0 to Self Test |  | +2.4 +60 |  | V μA |
| Output Change at X OUT Output Change atY OUT | 1 Self Test 0 to Self Test 1 |  | -150 |  | mV mV |
| OUTPUT AMPLIFIER Output Swing Low Output Swing High POWER SUPPLY Operating Voltage Range Operating Temperature Range | No load No load |  | +150 0.1 2.8 |  | V V |
| Supply Current TEMPERATURE | V S = 3V | 1.8 | 320 | 5.25 | V μA |
| Turn-On Time 7 | No external filter |  | 1 |  | ms |
|  |  |  |  | +70 |  |
|  |  | -25 |  |  |  |
|  |  |  |  |  | °C |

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
| Average Ramp Rate (T L to T P ) | 3°C/sec max | 3°C/sec max |
| Preheat |  |  |
| MinimumTemperature (T SMIN ) | 100°C | 150°C |
| MaximumTemperature (T SMAX ) | 150°C | 200°C |
| Time (T SMIN to T SMAX ), t S | 60 sec to 120 s | 60 sec to 180 sec |
| T SMAX to T L |  |  |
| Ramp-Up Rate | 3°C/sec max | 3°C/sec max |
| Time Maintained Above Liquidous (T L ) |  |  |
| Liquidous Temperature (T L ) | 183°C | 217°C |
| Time (t L ) | 60 sec to 150 sec | 60 sec to 150 sec |
| Peak Temperature (T P ) | 240°C + 0°C/-5°C | 260°C + 0°C/-5°C |
| Time within 5°C of Actual Peak Temperature (t P ) | 10 sec to 30 sec | 20 sec to 40 sec |
| Ramp-Down Rate | 6°C/sec max | 6°C/sec max |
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
| 8 | NC | No Connect |
| 9 | NC | No Connect |
| 10 | Y OUT | Y Channel Output |
| 11 | NC | No Connect |
| 12 | X OUT | X Channel Output |
| 13 | NC | No Connect |
| 14 | V S | Supply Voltage (1.8V to 5.25 V) |
| 15 | V S | Supply Voltage (1.8V to 5.25 V) |
| 16 | NC | No Connect |

Figure 4. Recommended PCB Layout

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

N &gt; 1000 for all typical performance plots, unless otherwise noted.

Figure 7. X-Axis Zero g Bias at 25°C, VS = 5 V

<!-- image -->

Figure 10. Y-Axis Zero g Bias at 25°C, VS = 5 V

<!-- image -->

<!-- image -->

Figure 11. X-Axis Zero g Bias Temperature Coefficient, VS = 3 V

<!-- image -->

Figure 12. X-Axis Zero g Bias Temperature Coefficient, VS = 5 V

<!-- image -->

Figure 13. X-Axis Zero g Bias vs. Temperature; Eight Parts Soldered to PCB, VS = 3 V

<!-- image -->

Figure 14. Y-Axis Zero g Bias Temperature Coefficient, VS = 3 V

Figure 15. Y-Axis Zero g Bias Temperature Coefficient, VS = 5 V

<!-- image -->

Figure 16. Y-Axis Zero g Bias vs. Temperature; Eight Parts Soldered to PCB, VS = 3 V

<!-- image -->

Figure 19. X-Axis Sensitivity at 25°C, VS = 5 V

<!-- image -->

Figure 22. Y-Axis Sensitivity at 25°C, VS = 5 V

<!-- image -->

<!-- image -->

Figure 23. X-Axis Sensitivity Drift Over Temperature, VS = 3 V

<!-- image -->

Figure 24. X-Axis Sensitivity Drift Over Temperature, VS = 5 V

<!-- image -->

Figure 25. X-Axis Sensitivity vs. Temperature Eight Parts Soldered to PCB, VS = 3 V

<!-- image -->

Figure 26. Y-Axis Sensitivity Drift Over Temperature, VS = 3 V

Figure 27. Y-Axis Sensitivity Drift Over Temperature, VS = 5 V

<!-- image -->

Figure 28. Y-Axis Sensitivity vs. Temperature Eight Parts Soldered to PCB, VS = 3 V

<!-- image -->

Figure 29. Typical Current Consumption vs. Supply Voltage

<!-- image -->

Figure 30. Typical Turn-On Time; CX, CY = 0.0047 µF, VS = 3 V

<!-- image -->

## THEORY OF OPERATION

The ADXL323 is a complete 2-axis acceleration measurement system on a single, monolithic IC. The ADXL323 has a measurement range of ±3 g minimum. It contains a polysilicon surface micromachined sensor and signal conditioning circuitry to implement an open-loop acceleration measurement architecture. The output signals are analog voltages that are proportional to acceleration. The accelerometer can measure the static acceleration of gravity in tilt sensing applications, as well as dynamic acceleration resulting from motion, shock, or vibration.

The sensor is a polysilicon surface micromachined structure built on top of a silicon wafer. Polysilicon springs suspend the structure over the surface of the wafer and provide a resistance against acceleration forces. Deflection of the structure is measured using a differential capacitor that consists of independent fixed plates and plates attached to the moving mass. The fixed plates are driven by 180° out-of-phase square waves. Acceleration deflects the moving mass and unbalances the differential capacitor resulting in a sensor output whose amplitude is proportional to acceleration. Phase-sensitive demodulation techniques are then used to determine the magnitude and direction of the acceleration.

The demodulator output is amplified and brought off-chip through a 32 kΩ resistor. The user then sets the signal bandwidth of the device by adding a capacitor. This filtering improves measurement resolution and helps prevent aliasing.

## MECHANICAL SENSOR

The ADXL323 uses a single structure for sensing the X-axis and Y-axis. As a result, the sense directions of the two axes are highly orthogonal with little cross axis sensitivity. Mechanical misalignment of the sensor die to the package is the chief source of cross axis sensitivity. Mechanical misalignment can, of course, be calibrated out at the system level.

## PERFORMANCE

Rather than using additional temperature compensation circuitry, innovative design techniques ensure that high performance is built in to the ADXL323. As a result, there is neither quantization error nor nonmonotonic behavior, and temperature hysteresis is very low (typically less than 3 m g over the -25°C to +70°C temperature range).

Figure 13 and Figure 16 show the zero g output performance of eight parts (X-axis and Y-axis) soldered to a PCB over a -25°C to +70°C temperature range.

Figure 25 and Figure 28 demonstrate the typical sensitivity shift over temperature for supply voltages of 3 V . This is typically better than ±1% over the -25°C to +70°C temperature range.

## APPLICATIONS

## POWER SUPPLY DECOUPLING

For most applications, a single 0.1 µF capacitor, CDC, placed close to the ADXL323 supply pins adequately decouples the accelerometer from noise on the power supply. However, in applications where noise is present at the 50 kHz internal clock frequency (or any harmonic thereof), additional care in power supply bypassing is required because this noise can cause errors in acceleration measurement. If additional decoupling is needed, a 100 Ω (or smaller) resistor or ferrite bead can be inserted in the supply line. Additionally, a larger bulk bypass capacitor (1 µF or greater) can be added in parallel to CDC. Ensure that the connection from the ADXL323 ground to the power supply ground is low impedance because noise transmitted through ground has an effect similar to that of noise transmitted through VS.

## SETTING THE BANDWIDTH USING CX, CY, AND CZ

The ADXL323 has provisions for band limiting the XOUT pin and the YOUT pin. Capacitors must be added at these pins to implement low-pass filtering for antialiasing and noise reduction. The equation for the 3 dB bandwidth is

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

The ST pin controls the self-test feature. When this pin is set to VS, an electrostatic force is exerted on the accelerometer beam. The resulting movement of the beam allows the user to test if the accelerometer is functional. The typical change in output is -500 m g (corresponding to -150 mV) in the X-axis, and 500 m g (or 150 mV) on the Y-axis. This ST pin can be left open circuit or connected to common (COM) in normal use.

Never expose the ST pin to voltages greater than VS + 0.3 V . If this cannot be guaranteed due to the system design (for example, if there are multiple supply voltages), a low VF clamping diode between ST and VS is recommended.

## DESIGN TRADE-OFFS FOR SELECTING FILTER CHARACTERISTICS: THE NOISE/BW TRADE-OFF

The selected accelerometer bandwidth ultimately determines the measurement resolution (smallest detectable acceleration). Filtering can be used to lower the noise floor to improve the resolution of the accelerometer. Resolution is dependent on the analog filter bandwidth at XOUT and YOUT.

The output of the ADXL323 has a typical bandwidth of greater than 1600 Hz. The user must filter the signal at this point to limit aliasing errors. The analog bandwidth must be no more than half the analog-to-digital sampling frequency to minimize aliasing. The analog bandwidth can be further decreased to reduce noise and improve resolution.

The ADXL323 noise has the characteristics of white Gaussian noise, which contributes equally at all frequencies and is described in terms of μ g /√Hz (the noise is proportional to the square root of the accelerometer bandwidth). The user should limit bandwidth to the lowest frequency needed by the application to maximize the resolution and dynamic range of the accelerometer.

With the single-pole, roll-off characteristic, the typical noise of the ADXL323 is determined by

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

The ADXL323 is tested and specified at VS = 3 V; however, it can be powered with VS as low as 1.8 V or as high as 5.25 V . Note that some performance parameters change as the supply voltage is varied.

The ADXL323 output is ratiometric; therefore, the output sensitivity (or scale factor) varies proportionally to the supply voltage. At VS = 5 V , the output sensitivity is typically 550 mV/ g . At VS = 2 V , the output sensitivity is typically 190 mV/ g .

The zero g bias output is also ratiometric, so the zero g output is nominally equal to VS/2 at all supply voltages.

The output noise is not ratiometric but is absolute in volts; therefore, the noise density decreases as the supply voltage increases. This is because the scale factor (mV/ g ) increases, while the noise voltage remains constant. At VS = 5 V , the  noise density is typically 180 µ g /√Hz, while at VS = 1.8 V , the noise density is typically 360 μ g /√Hz.

Self-test response in g is roughly proportional to the square of the supply voltage. However, when ratiometricity of sensitivity is factored in with supply voltage, the self-test response in volts is roughly proportional to the cube of the supply voltage. For example, at VS = 5 V , the self-test response for the ADXL323 is approximately -700 mV for the X-axis and +700 mV for the Y-axis.

## ADXL323

At VS = 1.8 V , the self-test response is approximately -40 mV for the X-axis and +40 mV for the Y-axis.

The supply current decreases as the supply voltage decreases. Typical current consumption at VS = 5 V is 500 µA, and typical current consumption at VS = 1.8 V is 180 µA.

## AXES OF ACCELERATION SENSITIVITY

Figure 31. Axes of Acceleration Sensitivity, Corresponding Output Voltage Increases When Accelerated Along the Sensitive Axis

<!-- image -->

Figure 32. Output Response vs. Orientation to Gravity

<!-- image -->

## ADXL323

## OUTLINE DIMENSIONS

<!-- image -->

* STACKED DIE WITH GLASS SEAL.

Figure 33. 16-Lead Lead Frame Chip Scale Package [LFCSP\_LQ] 4 mm × 4 mm Body, Thick Quad

(CP-16-5a*)

Dimensions shown in millimeters

| Model | Measurement Range | SpecifiedVoltage | Temperature Range | Package Description | Package Option |
| - | - | - | - | - | - |
| ADXL323KCPZ 1 | ±3 g | 3V | -25°C to +70°C | 16-Lead LFCSP_LQ | CP-16-5a |
| ADXL323KCPZ-RL 1 | ±3 g | 3V | -25°C to +70°C | 16-Lead LFCSP_LQ | CP-16-5a |
| EVAL-ADXL323Z 1 |  |  |  | Evaluation Board |  |

## ORDERING GUIDE

1 Z = Pb-free part.

072606-A

## NOTES

ADXL323

NOTES

<!-- image -->