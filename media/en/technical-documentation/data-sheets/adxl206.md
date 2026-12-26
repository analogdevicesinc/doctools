<!-- lastmod 2015-04-15 -->
<!-- image -->

Data Sheet

## FEATURES

High performance, dual-axis accelerometer on a single IC

-40°C to +175°C ambient temperature range

Long life: guaranteed 1000 hours at TA = 175°C 13 mm × 8 mm × 2 mm side-brazed ceramic dual in-line

- package

1 m g resolution at 60 Hz Low power: 700 µA at VS = 5 V (typical) High zero g bias repeatability High sensitivity accuracy Bandwidth adjustment with a single capacitor Single-supply operation RoHS-compliant Compatible with Sn/Pb and Pb-free solder processes

## APPLICATIONS

Geological exploration tilt and vibration measurement Extreme high temperature industrial products

## High Temperature i

## GENERAL DESCRIPTION

The ADXL206 is a precision, low power, complete dual-axis i MEMS® accelerometer for use in high temperature environments. The accelerometer integrates the sensor with signal conditioned voltage outputs on a single, monolithic IC.

The ADXL206 measures acceleration with a full-scale range of ±5 g . The ADXL206 can measure both dynamic acceleration (for example, vibration) and static acceleration (for example, gravity).

The typical noise floor is 110 μ g /√Hz, allowing signals below 1 m g (0.06° of inclination) to be resolved in tilt sensing applications using narrow bandwidths (&lt;60 Hz).

The user selects the bandwidth of the accelerometer using Capacitors CX and CY at the XOUT and YOUT pins, respectively. Bandwidths of 0.5 Hz to 2.5 kHz can be selected to suit the application.

The ADXL206 is available in a 13 mm × 8 mm × 2 mm, 8-lead, side-brazed ceramic dual in-line package (SBDIP).

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

## Precision, ±5 g , Dual-Axis, MEMS Accelerometer

[ADXL206](http://www.analog.com/ADXL206?doc=ADXL206.pdf)

## ADXL206

| TABLE OF CONTENTS |
| - |
| Features .............................................................................................. 1 |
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
| REVISION HISTORY |
| Changes to Note 3, Table 1.............................................................. 3 |
| 1/14-Rev. 0 to Rev.A Changes to Figure 3.......................................................................... 5 |

4/11-Revision 0: Initial Version Performance ...................................................................................9

Applications Information .............................................................. 10

Power Supply Decoupling ......................................................... 10

Setting the Bandwidth Using CX and CY ................................. 10

Self-Test ....................................................................................... 10

Design Trade-Offs for Selecting Filter Characteristics:

Noise/Bandwidth Trade-Off ........................................................ 10

Using the ADXL206 with Operating Voltages Other Than

5 V ................................................................................................ 11

Using the ADXL206 As a Dual-Axis Tilt Sensor ................... 11

Outline Dimensions ....................................................................... 12

Ordering Guide .......................................................................... 12

## SPECIFICATIONS

TA = -40°C to +175°C, VS = 5 V, CX = 0.1 μF, acceleration = 0 g , unless otherwise noted. 1

Table 1.

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| SENSOR INPUT | Each axis |  |  |  |  |
| Measurement Range 2 |  | ±5 |  |  | g |
| Nonlinearity |  |  | ±0.2 |  | %FS |
| Package Alignment Error |  |  | ±1 |  | Degrees |
| Alignment Error | X sensor toY sensor |  | ±0.1 |  | Degrees |
| Cross-Axis Sensitivity |  |  | ±1.5 |  | % |
| SENSITIVITY (RATIOMETRIC) 3 |  |  |  |  |  |
| Sensitivity at X OUT ,Y OUT | V S = 5V | 296 | 312 | 328 | mV/ g |
| Sensitivity Change Due to Temperature 4 | V S = 5V |  | ±0.3 |  | % |
| ZERO g BIAS LEVEL (RATIOMETRIC) |  |  |  |  |  |
| 0 g Voltage at X OUT ,Y OUT | V S = 5V, T A = 25°C |  | 2.5 ± 0.025 |  | V |
| 0 g Bias Repeatability | -40°C ≤T A ≤ +175°C |  | ±10 |  | m g |
| NOISE PERFORMANCE |  |  |  |  |  |
| Noise Density | V S = 5V, T A = 25°C |  | 110 |  | µ g /√Hz rms |
| FREQUENCY RESPONSE 5 |  |  |  |  |  |
| C X , C Y Range 6 |  | 0.002 |  | 10 | µF |
| R FILT Tolerance |  | 24 | 32 | 40 | kΩ |
| Sensor Resonant Frequency |  |  | 5.5 |  | kHz |
| SELF-TEST 7 |  |  |  |  |  |
| Logic Input Low |  |  |  | 1 | V |
| Logic Input High |  | 4 |  |  | V |
| ST Input Resistance to Ground |  | 30 | 50 |  | kΩ |
| Output Change at X OUT ,Y OUT | ST pin Logic 0 to Logic 1 | 150 | 250 | 350 | mV |
| OUTPUT AMPLIFIER | No load |  |  |  |  |
| Output Swing Low |  | 0.05 | 0.2 |  | V |
| Output Swing High |  |  | 4.5 |  | V |
| LIFESPAN |  |  |  |  |  |
| Usable Life Expectancy | T A = 175°C | 1000 |  |  | Hours |
| POWER SUPPLY |  |  |  |  |  |
| Operating Voltage Range |  | 4.75 |  | 5.25 | V |
| Supply Current |  |  | 0.7 | 1.5 | mA |
| Turn-On Time 8 |  |  | 20 |  | ms |

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| Acceleration (Any Axis) Unpowered | 500 g |
| Powered | 500 g |
| V S | -0.3V to +7.0V |
| All Other Pins | (COM - 0.3 V) to (V S + 0.3 V) |
| Output Short-Circuit Duration (Any Pin to Common) | Indefinite |
| Ambient Operating Temperature Range (T A ) | -55°C to +175°C |
| Storage Temperature Range | -65°C to +200°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

θJA is specified for the worst-case conditions, that is, for a device soldered in a printed circuit board (PCB) for surface-mount packages.

## Table 3. Thermal Resistance

| PackageType | θ JA | θ JC | Unit |
| - | - | - | - |
| 8-Lead SBDIP | 120 | 20 | °C/W |

## ESD CAUTION

<!-- image -->

Figure 2. Recommended Soldering Profile

<!-- image -->

## Table 4. Recommended Soldering Profile Limits

| Profile Feature | Sn63/Pb37 | Pb-Free |
| - | - | - |
| Average Ramp Rate (T L to T P ) | 3°C/sec max | 3°C/sec max |
| Preheat |  |  |
| MinimumTemperature (T SMIN ) | 100°C | 150°C |
| MaximumTemperature (T SMAX ) | 150°C | 200°C |
| Time (T SMIN toT SMAX ), t S | 60 sec to 120 sec | 60 sec to 150 sec |
| Ramp-Up Rate (T SMAX to T L ) | 3°C/sec max | 3°C/sec max |
| Time Maintained Above Liquidous (t L ) | 60 sec to 150 sec | 60 sec to 150 sec |
| Liquidous Temperature (T L ) | 183°C | 217°C |
| Peak Temperature (T P ) | 240°C + 0°C/-5°C | 260°C + 0°C/-5°C |
| Time Within 5°C of Actual Peak Temperature (t P ) | 10 sec to 30 sec | 20 sec to 40 sec |
| Ramp-Down Rate (T P to T L ) | 6°C/sec max | 6°C/sec max |
| Time 25°C to Peak Temperature | 6 minutes max | 8 minutes max |

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

09600-003

<!-- image -->

Figure 3. Pin Configuration

Table 5. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 3 | COM | Common. |
| 2 | NC | No Connect. Do not connect to this pin. |
| 4 | Y OUT | Y Channel Output. |
| 5 | X OUT | X Channel Output. |
| 6 | V S | Supply. |
| 7 | V S 2 | Supply. Must be connected toV S . |
| 8 | ST | Self-Test. |

## TYPICAL PERFORMANCE CHARACTERISTICS

VS = 5 V, unless otherwise noted.

<!-- image -->

Figure 4. X-Axis Zero g Bias at TA = 25°C

<!-- image -->

Figure 5. X-Axis Zero g Bias Temperature Coefficient

<!-- image -->

Figure 6. X-Axis Sensitivity at TA = 25°C

<!-- image -->

Figure 7. Y-Axis Zero g Bias at TA = 25°C

Figure 8. Y-Axis Zero g Bias Temperature Coefficient

<!-- image -->

Figure 9. Y-Axis Sensitivity at TA = 25°C

<!-- image -->

<!-- image -->

Figure 10. Cross-Axis Response, Z-Axis vs. X-Axis

<!-- image -->

Figure 11. X-Axis Sensitivity over Temperature, Nine Devices

<!-- image -->

Figure 12. Zero g Output Bias Drift over Temperature, Eight Devices

<!-- image -->

Figure 13. Cross-Axis Response, Z-Axis vs. Y-Axis

Figure 14. Y-Axis Sensitivity over Temperature, Nine Devices

<!-- image -->

Figure 15. Turn-On Time, CX, CY = 0.1 µF, Time Scale = 2 ms/div

<!-- image -->

<!-- image -->

Figure 16. X-Axis Zero g Output Bias Drift over 1000 Hours at TA = 175°C, Powered

<!-- image -->

Figure 17. Supply Current at TA = 25°C

Figure 18. Y-Axis Zero g Output Bias Drift over 1000 Hours at TA = 175°C, Powered

<!-- image -->

Figure 19. Supply Current vs. Temperature

<!-- image -->

## THEORY OF OPERATION

The ADXL206 is a complete acceleration measurement system on a single, monolithic IC. The part contains a polysilicon, surfacemicromachined sensor and signal conditioning circuitry to implement an open-loop acceleration measurement architecture. The output signals are analog voltages proportional to acceleration. The ADXL206 is capable of measuring both positive and negative accelerations to at least ±5 g . The accelerometer can measure static acceleration forces such as gravity, allowing it to be used as a tilt sensor.

The sensor is a surface-micromachined, polysilicon structure built on top of the silicon wafer. Polysilicon springs suspend the structure over the surface of the wafer and provide resistance against acceleration forces. Deflection of the structure is measured using a differential capacitor that consists of independent fixed plates and plates attached to the moving mass. The fixed plates are driven by 180° out-of-phase square waves. Acceleration deflects the beam and unbalances the differential capacitor, resulting in an output square wave whose amplitude is proportional to acceleration. Phase-sensitive demodulation techniques are then used to rectify the signal and determine the direction of the acceleration.

The output of the demodulator is amplified and brought off chip through a 32 kΩ resistor. At this point, the user can set the signal bandwidth of the device by adding a capacitor. This filtering improves measurement resolution and helps prevent aliasing.

## PERFORMANCE

Rather than using additional temperature compensation circuitry, innovative design techniques have been used to ensure that high performance is built in. As a result, there is essentially no quantization error or nonmonotonic behavior, and temperature hysteresis is very low (typically less than 2 m g over the -40°C to +175°C temperature range).

Figure 12 shows the 0 g output performance of eight parts over the -40°C to +175°C temperature range.

Figure 11 and Figure 14 show the typical sensitivity shift over temperature for VS = 5 V. Sensitivity stability is optimized for VS = 5 V, but it is very good over the full supply voltage range.

## APPLICATIONS INFORMATION

## POWER SUPPLY DECOUPLING

For most applications, a single 0.1 µF capacitor, CDC, adequately decouples the accelerometer from noise on the power supply. In some cases, however, particularly where noise is present at the 140 kHz internal clock frequency (or any harmonic thereof), noise on the supply can cause interference on the ADXL206 output. If additional decoupling is needed, a 100 Ω (or smaller) resistor or ferrite bead can be inserted in the supply line of the ADXL206. Additionally, a larger bulk bypass capacitor (in the 1 µF to 22 µF range) can be added in parallel to CDC.

## SETTING THE BANDWIDTH USING CX AND CY

The ADXL206 has provisions for band-limiting the XOUT and YOUT pins. A capacitor must be added to the pin to implement low-pass filtering for antialiasing and noise reduction. The equation for the 3 dB bandwidth is

<!-- formula-not-decoded -->

or more simply,

<!-- formula-not-decoded -->

The tolerance of the internal resistor (RFILT) can vary typically as much as ±25% of its nominal value (32 kΩ); thus, the bandwidth varies accordingly. A minimum capacitance of 2000 pF for CX and CY is required in all cases.

Table 6. Filter Capacitor Selection, CX and CY

| Bandwidth (Hz) | Capacitor (µF) |
| - | - |
| 1 | 4.7 |
| 10 | 0.47 |
| 50 | 0.10 |
| 100 | 0.05 |
| 200 | 0.027 |
| 500 | 0.01 |

## SELF-TEST

The ST pin controls the self-test feature. When this pin is set to VS, an electrostatic force is exerted on the beam of the accelerometer. The resulting movement of the beam allows the user to test whether the accelerometer is functional. The typical change in output is 800 m g (corresponding to 250 mV). This pin can be left open-circuit or connected to common in normal use.

The ST pin should never be exposed to voltage greater than VS + 0.3 V. If the system design is such that this condition cannot be guaranteed (that is, multiple supply voltages are present), it is recommended that a clamping diode with low forward voltage be connected between ST and VS.

## DESIGN TRADE-OFFS FOR SELECTING FILTER CHARACTERISTICS: NOISE/BANDWIDTH TRADE-OFF

The accelerometer bandwidth selected ultimately determines the measurement resolution (smallest detectable acceleration). Filtering can be used to lower the noise floor, improving the resolution of the accelerometer. Resolution is dependent on the analog filter bandwidth at XOUT.

The output of the ADXL206 has a typical bandwidth of 2.5 kHz. The user must filter the signal at this point to limit aliasing errors. The analog bandwidth must be no more than half the analog-to-digital sampling frequency to minimize aliasing. The analog bandwidth can be further decreased to reduce noise and improve resolution.

The ADXL206 noise has the characteristics of white Gaussian noise, which contributes equally at all frequencies and is described in terms of µ g /√Hz (that is, the noise is proportional to the square root of the accelerometer bandwidth). The user should limit bandwidth to the lowest frequency needed by the application to maximize the resolution and dynamic range of the accelerometer.

With the single-pole roll-off characteristic, the typical noise of the ADXL206 is determined by

<!-- formula-not-decoded -->

At 100 Hz, the noise is

<!-- formula-not-decoded -->

Often, the peak value of the noise is desired. Peak-to-peak noise can only be estimated by statistical methods. Table 7 is useful for estimating the probability of exceeding various peak values, given the rms value.

Table 7. Estimation of Peak-to-Peak Noise

| Peak-to-PeakValue | %ofTimeThat Noise Exceeds Nominal Peak-to-PeakValue |
| - | - |
| 2 × rms | 32 |
| 4 × rms | 4.6 |
| 6 × rms | 0.27 |
| 8 × rms | 0.006 |

Peak-to-peak noise values give the best estimate of the uncertainty in a single measurement; peak-to-peak noise is estimated by 6 × rms. Table 8 gives the typical noise output of the ADXL206 for various CX and CY values.

Table 8. Typical Noise Output for Various Capacitor Values

| Bandwidth (Hz) | C X , C Y (µF) | RMSNoise (m g ) | Peak-to-Peak Noise Estimate (m g ) |
| - | - | - | - |
| 10 | 0.47 | 0.4 | 2.6 |
| 50 | 0.1 | 1.0 | 6 |
| 100 | 0.047 | 1.4 | 8.4 |
| 500 | 0.01 | 3.1 | 18.7 |

## USING THE ADXL206 WITH OPERATING VOLTAGES OTHER THAN 5 V

The ADXL206 is tested and specified at VS = 5 V; however, it can be powered with VS as low as 3 V or as high as 6 V . Some performance parameters change as the supply voltage is varied.

The ADXL206 output is ratiometric; therefore, the output sensitivity (or scale factor) varies proportionally to the supply voltage. The zero g bias output is also ratiometric; therefore, the zero g output is nominally equal to VS/2 at all supply voltages.

The output noise is not ratiometric but is absolute in volts; therefore, the noise density decreases as the supply voltage increases.

Self-test response in g is roughly proportional to the square of the supply voltage. However, when ratiometricity of sensitivity is factored in with supply voltage, self-test response in volts is roughly proportional to the cube of the supply voltage. Therefore, at VS = 3 V , the typical self-test response is approximately 50 mV or about 160 m g .

## USING THE ADXL206 AS A DUAL-AXIS TILT SENSOR

One of the most popular applications of the ADXL206 is tilt measurement. An accelerometer uses the force of gravity as an input vector to determine the orientation of an object in space.

An accelerometer is most sensitive to tilt when its sensitive axis is perpendicular to the force of gravity, that is, parallel to the earth's surface. At this orientation, the sensitivity of the accelerometer to changes in tilt is highest. When the axis of sensitivity is parallel to gravity, that is, near its +1 g or -1 g reading, the change in output acceleration per degree of tilt is negligible. When the accelerometer is perpendicular to gravity, its output changes nearly 17.5 m g per degree of tilt. At 45°, its output changes at only 12.2 m g per degree and resolution declines.

## Dual-Axis Tilt Sensor: Converting Acceleration to Tilt

When the accelerometer is oriented so that both its x-axis and y-axis are parallel to the earth's surface, it can be used as a 2-axis tilt sensor with a roll axis and a pitch axis. After the output signal from the accelerometer is converted to an acceleration that varies between -1 g and +1 g , the output tilt in degrees is calculated as follows:

PITCH = arcsin(AX /1 g) ROLL = arcsin(AY /1 g)

Make sure to account for overranges. It is possible for the accelerometer to output a signal greater than ±1 g due to vibration, shock, or other accelerations.

## OUTLINE DIMENSIONS

<!-- image -->

Figure 20. 8-Lead Side-Brazed Ceramic Dual In-Line Package [SBDIP] (D-8-1) Dimensions shown in inches

| Model 1, 2 | Numberof Axes | SpecifiedVoltage (V) | Temperature Range | Package Description | Package Option |
| - | - | - | - | - | - |
| ADXL206HDZ | 2 | 5 | -40°C to +175°C | 8-Lead SBDIP | D-8-1 |

## ORDERING GUIDE

1 Lead finish. Gold over nickel over tungsten.

2  Z = RoHS Compliant Part.

<!-- image -->

07-08-2010-B