<!-- lastmod 2015-01-26 -->
<!-- image -->

## FEATURES

Dual axis accelerometer on a single IC chip 5 mm × 5 mm × 2 mm LCC package 5 m g resolution at 60 Hz Low power: 700 µA at VS = 5 V (typical) High zero g bias stability High sensitivity accuracy Pulse width modulated digital outputs X- and Y-axis aligned to within 0.1° (typical) Bandwidth adjustment with a single capacitor Single-supply operation 3500 g shock survival

## APPLICATIONS

Automotive tilt alarms

Vehicle dynamic control (VDC)/electronic stability program (ESP) systems

Electronic chassis control Electronic braking Data projectors Navigation Platform stabilization/leveling Alarms and motion detectors High accuracy, 2-axis tilt sensing

## Precision ±2 g Dual Axis,

## PWM Output Accelerometer

[ADXL212](http://www.analog.com/ADXL212)

## GENERAL DESCRIPTION

The ADXL212 is a high precision, low power, complete dual axis accelerometer with signal conditioned, duty cycle modulated outputs, all on a single monolithic IC. The ADXL212 measures acceleration with a full-scale range of ±2 g (typical). The ADXL212 measures both dynamic acceleration (such as vibration) and static acceleration (such as gravity).

The outputs are digital signals whose duty cycles (ratio of pulse width to period) are proportional to acceleration (12.5%/ g ) in each of the two sensitive axes. The duty cycle outputs can be directly measured by a microcontroller without an analog-todigital converter (ADC) or glue logic. The output period is adjustable from 0.5 ms to 10 ms via a single resistor (RSET).

The typical noise floor is 500 µ g /√Hz, allowing signals below 5 m g (0.3° of inclination) to be resolved in tilt sensing applications using narrow bandwidths (&lt;60 Hz).

The user selects the bandwidth of the accelerometer using Capacitors CX and CY at the XFILT and YFILT pins. Bandwidths of 0.5 Hz to 500 Hz can be selected to suit the application.

The ADXL212 is available in a 5 mm × 5 mm × 2 mm, 8-lead hermetic LCC package.

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

www.analog.com

## ADXL212

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Absolute Maximum Ratings............................................................ 4 |
| Thermal Resistance ...................................................................... 4 |
| ESD Caution.................................................................................. 4 |
| Pin Configuration and Function Descriptions............................. 5 |
| Typical Performance Characteristics ............................................. 6 |
| Theory of Operation ........................................................................ 9 |
| Performance.................................................................................. |

Performance.................................................................................. 9

## REVISION HISTORY

5/11-Revision 0: Initial Version

| Applications Information.............................................................. 10 |
| - |
| Power Supply Decoupling......................................................... 10 |
| Setting the Bandwidth Using C X and C Y ................................. 10 |
| Self Test........................................................................................ 10 |
| Design Trade-Offs for Selecting Filter Characteristics: Noise vs. Bandwidth ............................................................................. 10 |
| Using the ADXL212 with Operating Voltages Other Than5V ....................................................................................................... 11 |
| Using the ADXL212 as a Dual Axis Tilt Sensor..................... 11 |
| Outline Dimensions....................................................................... 12 |
| Ordering Guide .......................................................................... 12 |

## SPECIFICATIONS

TA = -40°C to +85°C, VS = 5 V , CX = CY = 0.1 μF, acceleration = 0 g , unless otherwise noted. All minimum and maximum specifications are guaranteed. Typical specifications are not guaranteed.

Table 1.

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| SENSOR INPUT | Each axis |  |  |  |  |
| Measurement Range 1 |  | ±1.5 | ±2 |  | g |
| Nonlinearity | Best fit straight line |  | ±0.2 |  | %of FS |
| Package Alignment Error |  |  | ±1 |  | Degrees |
| Alignment Error | X sensor toY sensor |  | ±0.01 |  | Degrees |
| Cross Axis Sensitivity |  |  | ±2 |  | % |
| SENSITIVITY (RATIOMETRIC) 2 | Each axis |  |  |  |  |
| Sensitivity at X OUT ,Y OUT | V S = 5V | 10 | 12.5 | 15 | %/ g |
| Sensitivity Change Due to Temperature 3 | V S = 5V |  | ±0.5 |  | % |
| ZERO g BIAS LEVEL (RATIOMETRIC) | Each axis |  |  |  |  |
| 0 g Duty Cycle at X OUT ,Y OUT |  | 25 | 50 | 75 | % |
| Initial 0 g Output Deviation from Ideal | T A = 25°C |  | ±2 |  | % |
| 0 g Duty Cycle vs. Supply |  |  | 1.0 | 4.0 | %/V |
| 0 g Offset vs. Temperature |  |  | ±2 |  | m g /°C |
| NOISE PERFORMANCE |  |  |  |  |  |
| Noise Density | T A = 25°C |  | 500 | 1000 | µ g /√Hz rms |
| FREQUENCY RESPONSE 4 |  |  |  |  |  |
| 3 dB Bandwidth 5 |  |  | 500 |  | Hz |
| C X , C Y Range 5 |  | 0.002 |  | 4.7 | µF |
| Sensor Resonant Frequency |  |  | 5.5 |  | kHz |
| SELF TEST 6 |  |  |  |  |  |
| Duty Cycle Change | Self test (ST) pin: pulled low (0) to high (1) |  | 10 |  | % |
| DUTY CYCLE OUTPUT STAGE |  |  |  |  |  |
| f SET 7 | R SET = 125 kΩ |  | 1 |  | kHz |
| f SET 7 Tolerance | R SET = 125 kΩ | 0.7 |  | 1.3 | kHz |
| Voltage Levels |  |  |  |  |  |
| High | I = 25 µA | V S - 0.2 |  |  | V |
| Low | I = 25 µA |  |  | 200 | mV |
| t2 Drift vs. Temperature |  |  | ±35 |  | ppm/°C |
| Rise/Fall Time |  |  | 200 |  | ns |
| POWER SUPPLY |  |  |  |  |  |
| Operating Voltage Range |  | 3.0 |  | 5.25 | V |
| Specified Performance |  | 4.75 |  | 5.25 | V |
| Quiescent Supply Current |  |  | 0.7 | 1.1 | mA |
| Turn-On Time 8 |  |  | 19 |  | ms |
| TEMPERATURE RANGE |  |  |  |  |  |
| Specified Performance |  | -40 |  | +85 | °C |

f

=

1

t2

8 Larger values of CX, CY increase turn-on time. Turn-on time is approximately 160 × CX or CY + 3, where CX, CY are in µF, and the resulting turn-on time is in ms.

SET

## ABSOLUTE MAXIMUM RATINGS

## Table 2.

| Parameter | Rating |
| - | - |
| Acceleration (Any Axis, Unpowered) | 1000 g |
| Acceleration (Any Axis, Powered) | 1000 g |
| V S | -0.3V to +7.0V |
| Output Short-Circuit Duration (Any Pin to Common) | Indefinite |
| Operating Temperature Range | -55°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## THERMAL RESISTANCE

θJA is specified for the worst-case conditions, that is, a device soldered in a circuit board for surface-mount packages.

Table 3. Thermal Resistance

| PackageType | θ JA | θ JC | DeviceWeight |
| - | - | - | - |
| 8-Lead Ceramic LCC | 120°C/W | 20°C/W | <1.0 g |

## ESD CAUTION

<!-- image -->

Figure 2. Recommended Soldering Profile

<!-- image -->

Table 4. Soldering Profile

|  | Condition | Condition |
| - | - | - |
| Profile Feature | Sn63/Pb37 | Pb Free |
| Average Ramp Rate (T L to T P ) | 3°C/sec maximum | 3°C/sec maximum |
| Preheat |  |  |
| MinimumTemperature (T SMIN ) | 100°C | 150°C |
| MinimumTemperature (T SMAX ) | 150°C | 200°C |
| Time (T SMIN toT SMAX ) (t S ) | 60 sec to 120 sec | 60 sec to 150 sec |
| T SMAX to T L |  |  |
| Ramp-Up Rate | 3°C/sec maximum | 3°C/sec maximum |
| Time (t L ) Maintained Above Liquidous (T L ) |  |  |
| Liquidous Temperature (T L ) | 183°C | 217°C |
| Time (t L ) | 60 sec to 150 sec | 60 sec to 150 sec |
| Peak Temperature (T P ) | 240°C +0°C/-5°C | 260°C +0°C/-5°C |
| Time Within 5°C of Actual Peak Temperature (t P ) | 10 sec to 30 sec | 20 sec to 40 sec |
| Ramp-Down Rate | 6°C/sec maximum | 6°C/sec maximum |
| Time 25°C to Peak Temperature | 6 minutes maximum | 8 minutes maximum |

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

Table 5. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | ST | Self Test. |
| 2 | T2 | Frequency Set. Connect the R SET resistor to ground. t2 = R SET /125MΩ See the Theory of Operation section for details. |
| 3 | COM | Common. |
| 4 | Y OUT | Y Channel Output. |
| 5 | X OUT | X Channel Output. |
| 6 | Y FILT | Y Channel Filter Pin. |
| 7 | X FILT | X Channel Filter Pin. |
| 8 | V S | Voltage Supply. 3V to 5.25 V. |

## TYPICAL PERFORMANCE CHARACTERISTICS

VS = 5 V , unless otherwise noted.

<!-- image -->

Figure 4. X-Axis Zero g Bias Deviation from Ideal at 25°C

<!-- image -->

<!-- image -->

<!-- image -->

Figure 7. Y-Axis Zero g Bias Deviation from Ideal at 25°C

<!-- image -->

<!-- image -->

Figure 10. Zero g Bias vs. Temperature, Parts Soldered to PCB

<!-- image -->

Figure 12. Self Test Response vs. Temperature

<!-- image -->

<!-- image -->

## ADXL212

Figure 13. Sensitivity vs. Temperature, Parts Soldered to PCB

<!-- image -->

Figure 15. Supply Current vs. Temperature

<!-- image -->

<!-- image -->

Figure 19. Turn-On Time

<!-- image -->

<!-- image -->

<!-- image -->

## THEORY OF OPERATION

<!-- image -->

The ADXL212 is a complete dual axis acceleration measurement system on a single monolithic IC. It contains a polysilicon surface-micromachined sensor and signal conditioning circuitry to implement an open-loop acceleration measurement architecture. The output signals are duty cycle modulated digital signals proportional to the acceleration. The ADXL212 is capable of measuring both positive and negative accelerations to ±2 g . The accelerometer can measure static acceleration forces such as gravity, allowing the ADXL212 to be used as a tilt sensor.

The sensor is a surface-micromachined polysilicon structure built on top of a silicon wafer. Polysilicon springs suspend the structure over the surface of the wafer and provide a resistance against acceleration forces. Deflection of the structure is measured using a differential capacitor that consists of independent fixed plates and plates attached to the moving mass. The fixed plates are driven by 180° out-of-phase square waves. Acceleration deflects the beam and unbalances the differential capacitor, resulting in an output square wave with an amplitude that is proportional to acceleration. Phase sensitive demodulation techniques are used to rectify the signal and determine the direction of the acceleration.

The output of the demodulator is amplified and brought off chip through a 32 kΩ resistor, at which point the user can set the signal bandwidth of the device by adding a capacitor. This filtering improves measurement resolution and helps prevent aliasing.

After being low-pass filtered, the analog signals are converted to duty cycle modulated outputs that can be read by a counter.

A single resistor (RSET) sets the period for a complete cycle (t2) according to the following equation:

<!-- formula-not-decoded -->

A 0 g acceleration produces a 50% nominal duty cycle. The acceleration can be determined by measuring the length of the positive pulse width (t1) and the period (t2). The nominal transfer function of the ADXL212 is

Acceleration = (( t1/t2 ) -Zero g Bias )/ Sensitivity

where:

Zero g Bias = 50% nominal. Sensitivity = 12.5%/ g nominal.

## PERFORMANCE

High performance is built into the device through innovative design techniques rather than by using additional temperature compensation circuitry. As a result, there is essentially no quantization error or nonmonotonic behavior, and temperature hysteresis is very low (typically less than 10 m g over the -40°C to +85°C temperature range).

Figure 10 shows the zero g output performance of eight parts (x-axis and y-axis) over a -40°C to +85°C temperature range.

Figure 13 demonstrates the typical sensitivity shift over temperature for VS = 5 V . Sensitivity stability is optimized for VS = 5 V but remains very good over the specified range; it is typically better than ±2% over temperature at VS = 3 V .

## APPLICATIONS INFORMATION

## POWER SUPPLY DECOUPLING

For most applications, a single 0.1 µF capacitor, CDC, adequately decouples the accelerometer from noise on the power supply. However, in some cases, particularly where noise is present at the 140 kHz internal clock frequency (or any harmonic thereof), noise on the supply may cause interference on the output of the ADXL212. If additional decoupling is needed, insert a 100 Ω (or smaller) resistor or ferrite beads in the supply line of the ADXL212. In addition or as an alternative to adding the resistor or ferrite beads, a larger bulk bypass capacitor (in the range of 1 µF to 22 µF) can be added in parallel to CDC.

## SETTING THE BANDWIDTH USING CX AND CY

The ADXL212 has provisions for band limiting the XOUT and YOUT pins. Capacitors must be added at these pins to implement low-pass filtering for antialiasing and noise reduction. The equation for the 3 dB bandwidth is

<!-- formula-not-decoded -->

The tolerance of the internal resistor (RFILT) can vary typically as much as ±25% of its nominal value (32 kΩ); the bandwidth varies accordingly. A minimum capacitance of 2000 pF for CX and CY is required in all cases.

Table 6. Filter Capacitor Selection, CX and CY

| Bandwidth (Hz) | Capacitor (µF) |
| - | - |
| 1 | 4.7 |
| 10 | 0.47 |
| 50 | 0.10 |
| 100 | 0.05 |
| 200 | 0.027 |
| 500 | 0.01 |

## SELF TEST

The ST pin controls the self test feature. When this pin is set to VS, an electrostatic force is exerted on the beam of the accelerometer. The resulting movement of the beam allows the user to test if the accelerometer is functional. The typical change in output is 750 m g (corresponding to a duty cycle of 10%) and is additive to the accelerometer outputs. The ST pin can remain open circuit, or it can be connected to ground in normal use.

Never expose the ST pin to voltages greater than VS + 0.3 V . If the system design is such that this condition cannot be guaranteed (that is, multiple supply voltages are present), a low VF clamping diode between ST and VS is recommended.

## DESIGN TRADE-OFFS FOR SELECTING FILTER CHARACTERISTICS: NOISE vs. BANDWIDTH

The chosen accelerometer bandwidth ultimately determines the measurement resolution (smallest detectable acceleration). Filtering can be used to lower the noise floor, which improves the resolution of the accelerometer. Resolution is dependent on the analog filter capacitors at XFILT and YFILT.

The ADXL212 has a typical PWM bandwidth of 500 Hz. The user must filter the signal to a bandwidth lower than 500 Hz to limit aliasing errors.

The ADXL212 noise has the characteristics of white Gaussian noise, which contributes equally at all frequencies and is described in terms of µ g /√Hz (that is, the noise is proportional to the square root of the accelerometer bandwidth). To maximize the resolution and dynamic range of the accelerometer, limit bandwidth to the lowest frequency needed by the application.

With the single pole roll-off characteristic, the typical noise of the ADXL212 is determined by

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Often, the peak value of the noise is desired. Peak-to-peak noise can only be estimated by statistical methods. Table 7 is useful for estimating the probabilities of exceeding various peak values, given the rms value.

Table 7. Estimation of Peak-to-Peak Noise

| Peak-to-PeakValue | %ofTimethat Noise Exceeds Nominal Peak-to-PeakValue |
| - | - |
| 2 × rms | 32 |
| 4 × rms | 4.6 |
| 6 × rms | 0.27 |
| 8 × rms | 0.006 |

For example, at 100 Hz bandwidth, peak noise exceeds 25.2 m g 4.6% of the time.

Peak-to-peak noise values provide the best estimate of the uncertainty in a single measurement. Table 8 lists the typical noise output of the ADXL212 for various CX and CY values.

Table 8. Filter Capacitor Selection (CX, CY)

| Bandwidth(Hz) | C X , C Y (µF) | RMSNoise (m g ) | Peak-to-Peak Noise Estimate (m g ) |
| - | - | - | - |
| 10 | 0.47 | 0.64 | 3.8 |
| 50 | 0.1 | 1.4 | 8.6 |
| 100 | 0.047 | 2 | 12 |
| 500 | 0.01 | 4.5 | 27.2 |

## USING THE ADXL212 WITH OPERATING VOLTAGES OTHER THAN 5 V

The ADXL212 is tested and specified at VS = 5 V; however, it can be powered with VS as low as 3 V or as high as 5.25 V . Some performance parameters change as the supply voltage varies.

The ADXL212 sensitivity varies proportionally to supply voltage. At VS = 3 V , the sensitivity is typically 7.5%/ g .

The zero g bias output is ratiometric to supply voltage; therefore, the zero g output is nominally equal to 50% at all supply voltages.

Self test response in g is roughly proportional to the square of the supply voltage. Therefore, at VS = 3 V , the self test response is equivalent to approximately 270 m g (typical), or 6%.

The supply current decreases as the supply voltage decreases. Typical current consumption at VDD = 3 V is 450 µA.

## USING THE ADXL212 AS A DUAL AXIS TILT SENSOR

A common application of the ADXL212 is tilt measurement. An accelerometer uses the force of gravity as an input vector to determine its orientation in space.

An accelerometer is most sensitive to tilt when its sensitive axis is perpendicular to the force of gravity, that is, parallel to the surface of the earth. At this orientation, its response to changes in tilt is highest: its output changes nearly 17.5 m g per degree of tilt. When the accelerometer is oriented on axis to gravity, that is, near its +1 g or -1 g reading, the change in output acceleration per degree of tilt is negligible. At 45°, its output changes by 12.2 m g per degree.

## Dual Axis Tilt Sensor: Converting Acceleration to Tilt

When the accelerometer is oriented with both its x-axis and y-axis parallel to the surface of the earth (reading approximately 0 g ), it can be used as a dual axis tilt sensor with a roll axis and a pitch axis. The output tilt in degrees is calculated as follows:

Pitch = ASIN ( AX /1 g )

Roll = ASIN ( AY /1 g

<!-- formula-not-decoded -->

where AX and AY are accelerations in g , ranging from -1 g to +1 g . Be sure to account for overranges. It is possible for the accelerometers to output a signal greater than ±1 g due to vibration, shock, or other accelerations.

## ADXL212

## OUTLINE DIMENSIONS

<!-- image -->

05-21-2010-D

Figure 21. 8-Terminal Ceramic Leadless Chip Carrier [LCC]

(E-8-1) Dimensions shown in inches

| Model 1 | Number of Axes | Specified Voltage (V) | Temperature Range | Package Description | Package Option |
| - | - | - | - | - | - |
| ADXL212AEZ | 2 | 5 | -40°C to +85°C | 8-Terminal Ceramic Leadless Chip Carrier [LCC] | E-8-1 |
| ADXL212AEZ-RL | 2 | 5 | -40°C to +85°C | 8-Terminal Ceramic Leadless Chip Carrier [LCC] | E-8-1 |
| EVAL-ADXL212Z |  |  |  | Evaluation Board |  |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

<!-- image -->