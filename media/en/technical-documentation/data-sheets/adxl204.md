<!-- lastmod 2018-06-22 -->
<!-- image -->

## FEATURES

High performance, dual-axis accelerometer on a single IC chip Specified at VS = 3.3 V 5 mm × 5 mm × 2 mm LCC package Better than 2 m g resolution at 60 Hz Low power: 500 µA at VS = 3.3 V (typical) High zero g bias stability High sensitivity accuracy -40°C to +125°C temperature range X-axis and Y-axis aligned to within 0.1° (typical) BW adjustment with a single capacitor Single-supply operation 3500 g shock survival RoHS compliant Compatible with Sn/Pb- and Pb-free solder processes

## APPLICATIONS

Vehicle dynamic control (VDC)/electronic stability program (ESP) systems Electronic chassis controls Electronic braking Platform stabilization/leveling Navigation Alarms and motion detectors High accuracy, 2-axis tilt sensing

## Precision ±1.7 g

## GENERAL DESCRIPTION

The ADXL204 is a high precision, low power, complete dualaxis accelerometer with signal-conditioned voltage outputs, all on a single monolithic IC. Like the ADXL203, it measures acceleration with a full-scale range of ±1.7 g ; however, the ADXL204 is tested and specified for 3.3 V supply voltage, whereas the ADXL203 is tested and specified at 5 V . Both parts function well over a wide 3 V to 6 V operating voltage range. The ADXL204 can measure both dynamic acceleration (for example, vibration) and static acceleration (for example, gravity).

The typical noise floor is 170 µ g /√Hz, allowing signals below 2 m g (0.1° of inclination) to be resolved in tilt sensing applications using narrow bandwidths (&lt;60 Hz).

The user selects the bandwidth of the accelerometer using Capacitor CX and Capacitor CY at the XOUT and YOUT pins. Bandwidths of 0.5 Hz to 2.5 kHz can be selected to suit the application.

The ADXL204 is available in a 5 mm × 5 mm × 2 mm, 8-terminal hermetic LCC package.

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

## Single-/Dual-Axis i MEMS ®  Accelerometer

ADXL204

## ADXL204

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
| Theory of Operation ........................................................................ 9 |
| Performance.................................................................................. 9 |

## REVISION HISTORY

## 3/06-Rev. 0 to Rev. A

Changes to Format .............................................................Universal

Changes to Product Title, Features, and General Description... 1

Changes to Table 1............................................................................ 3

Changes to Table 2............................................................................ 4

Added Figure 2 and Table 4............................................................. 4

Changes to Figure 3.......................................................................... 5

Changes to Figure 11 and Figure 14............................................... 7

Changes to Table 7.......................................................................... 10

## 4/05-Revision 0: Initial Version

| Applications..................................................................................... | 10 |
| - | - |
| Power Supply Decoupling......................................................... | 10 |
| Setting the Bandwidth Using C X and C Y ................................. | 10 |
| Self Test........................................................................................ | 10 |
| Design Trade-Offs for Selecting Filter Characteristics: The Noise/BW Trade-Off.................................................................. | 10 |
| Using the ADXL204 with Operating Voltages Other than 3.3 V.......................................................................... | 11 |
| Using the ADXL204 as a Dual-Axis Tilt Sensor ........................ | 11 |
| Outline Dimensions....................................................................... | 12 |
| Ordering Guide .......................................................................... | 12 |

## SPECIFICATIONS

All minimum and maximum specifications are guaranteed. Typical specifications are not guaranteed.

TA = -40°C to +125°C; VS = 3.3 V; CX = CY = 0.1 µF; acceleration = 0 g , unless otherwise noted.

Table 1.

| Parameter | Conditions | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| SENSOR INPUT | Each axis |  |  |  |  |
| Measurement Range 1 |  | ±1.7 |  |  | g |
| Nonlinearity | %of full scale |  | ±0.2 | ±1.25 | % |
| Package Alignment Error |  |  | ±1 |  | Degrees |
| Alignment Error | X sensor toY sensor |  | ±0.1 |  | Degrees |
| Cross Axis Sensitivity |  |  | ±1.5 | ±3 | % |
| SENSITIVITY (RATIOMETRIC) 2 | Each axis |  |  |  |  |
| Sensitivity at X OUT ,Y OUT | V S = 3.3V | 595 | 620 | 645 | mV/ g |
| Sensitivity Change due to Temperature 3 | V S = 3.3V |  | ±0.3 |  | % |
| ZERO g BIAS LEVEL (RATIOMETRIC) | Each axis |  |  |  |  |
| 0 g Voltage at X OUT ,Y OUT | V S = 3.3V | 1.55 | 1.65 | 1.75 | V |
| Initial 0 g Output Deviation from Ideal | V S = 3.3 V, 25°C |  | ±50 |  | m g |
| 0 g Offset vs. Temperature |  |  | ±0.15 | ±0.8 | m g /°C |
| NOISE PERFORMANCE |  |  |  |  |  |
| Output Noise | <4 kHz,V S = 3.3V |  | 1 | 3 | mVrms |
| Noise Density |  |  | 170 |  | µ g /√Hz rms |
| FREQUENCY RESPONSE 4 |  |  |  |  |  |
| C X , C Y Range 5 |  | 0.002 |  | 10 | µF |
| R FILT Tolerance |  | 24 | 32 | 40 | kΩ |
| Sensor Resonant Frequency |  |  | 5.5 |  | kHz |
| SELF TEST T 6 |  |  |  |  |  |
| Logic Input Low |  |  |  | 0.66 | V |
| Logic Input High |  | 2.64 |  |  | V |
| ST Input Resistance to Ground |  | 30 | 50 |  | kΩ |
| Output Change at X OUT ,Y OUT | Self test 0 to 1 | 100 | 200 | 300 | mV |
| OUTPUT AMPLIFIER |  |  |  |  |  |
| Output Swing Low | No load | 0.05 | 0.2 |  | V |
| Output Swing High | No load |  | 2.9 | 3.1 | V |
| POWER SUPPLY |  |  |  |  |  |
| Operating Voltage Range |  | 3 |  | 6 | V |
| Quiescent Supply Current |  |  | 0.5 | 0.9 | mA |
| Turn-On Time 7 |  |  | 20 |  | ms |

## ABSOLUTE MAXIMUM RATINGS

## Table 2.

Table 4.

|  | Condition | Condition |
| - | - | - |
| Profile Feature | Sn63/Pb37 | Pb-Free |
| AVERAGE RAMP RATE (T L TOT P ) | 3°C/sec maximum | 3°C/sec maximum |
| PREHEAT |  |  |
| MinimumTemperature (T SMIN ) | 100°C | 150°C |
| MinimumTemperature (T SMAX ) | 150°C | 200°C |
| Time (T SMIN to T SMAX ) (t S ) | 60 sec to 120 sec | 60 sec to 150 sec |
| T SMAX TOT L |  |  |
| Ramp-Up Rate | 3°C/sec | 3°C/sec |
| TIME MAINTAINED ABOVE LIQUIDOUS (T L ) |  |  |
| Liquidous Temperature (T L ) | 183°C | 217°C |
| Time (t L ) | 60 sec to 150 sec | 60 sec to 150 sec |
| PEAKTEMPERATURE (T P ) | 240°C +0°C/-5°C | 260°C +0°C/-5°C |
| TIME WITHIN 5°C OF ACTUAL PEAKTEMPERATURE (t P ) | 10 sec to 30 sec | 20 sec to 40 sec |
| RAMP-DOWN RATE | 6°C/sec maximum | 6°C/sec maximum |
| TIME 25°CTO PEAKTEMPERATURE | 6 minutes maximum | 8 minutes maximum |

## ESD CAUTION

ESD (electrostatic discharge) sensitive device. Electrostatic charges as high as 4000 V readily accumulate on the human  body  and  test  equipment  and  can  discharge  without  detection.  Although  this  product  features proprietary  ESD  protection  circuitry,  permanent  damage  may  occur  on  devices  subjected  to  high  energy electrostatic discharges. Therefore, proper ESD precautions are recommended  to  avoid performance degradation or loss of functionality.

| Parameter | Rating |
| - | - |
| Acceleration (Any Axis, Unpowered) | 3500 g |
| Acceleration (Any Axis, Powered) | 3500 g |
| DropTest (Concrete Surface) | 1.2m |
| V S | -0.3V to +7.0V |
| All Other Pins | (COM - 0.3 V) to (V S + 0.3 V) |
| Output Short-Circuit Duration (Any Pin to Common) | Indefinite |
| Temperature Range (Powered) | -55°C to +125°C |
| Temperature Range (Storage) | -65°C to +150°C |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

Table 3. Package Characteristics

| PackageType | θ JA | θ JC | DeviceWeight |
| - | - | - | - |
| 8-Terminal LCC | 120°C/W | 20°C/W | <1.0 gram |

<!-- image -->

Figure 2. Recommended Soldering Profile

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 3. Pin Configuration

<!-- image -->

Table 5. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | ST | Self Test |
| 2 | DNC | Do Not Connect |
| 3 | COM | Common |
| 4 | DNC | Do Not Connect |
| 5 | DNC | Do Not Connect |
| 6 | Y OUT | Y Channel Output |
| 7 | X OUT | X Channel Output |
| 8 | V S | 3V to 6V |

## TYPICAL PERFORMANCE CHARACTERISTICS

VS = 3.3 V for all graphs, unless otherwise noted.

<!-- image -->

Figure 4. X-Axis Zero g Bias Output at 25°C

<!-- image -->

Figure 5. X-Axis Zero g Bias Temperature Coefficient

<!-- image -->

Figure 6. X-Axis Sensitivity at 25°C

<!-- image -->

Figure 7. Y-Axis Zero g Bias Output at 25°C

Figure 8. Y-Axis Zero g Bias Temperature Coefficient

<!-- image -->

Figure 9. Y-Axis Sensitivity at 25°C

<!-- image -->

<!-- image -->

Figure 10. Zero g Bias vs. Temperature-Parts Soldered to PCB

<!-- image -->

Figure 11. X-Axis Noise Density at 25°C

<!-- image -->

Figure 12. Z vs. X Cross-Axis Sensitivity

<!-- image -->

Figure 13. Sensitivity vs. Temperature-Parts Soldered to PCB

Figure 14. Y-Axis Noise Density at 25°C

<!-- image -->

Figure 15. Z vs. Y Cross-Axis Sensitivity

<!-- image -->

## ADXL204

<!-- image -->

Figure 16. Supply Current vs. Temperature

<!-- image -->

Figure 17. X-Axis Self-Test Response at 25°C

<!-- image -->

Figure 18. Self-Test Response vs. Temperature

<!-- image -->

Figure 19. Supply Current at 25°C

Figure 20. Y-Axis Self-Test Response at 25°C

<!-- image -->

Figure 21. Turn-On Time-CX, CY = 0.1 µF, Time Scale = 2 ms/DIV

<!-- image -->

## THEORY OF OPERATION

<!-- image -->

The ADXL204 is a complete acceleration measurement system on a single monolithic IC. The ADXL204 is a dual-axis accelerometer. It contains a polysilicon surface-micromachined sensor and signal conditioning circuitry to implement an open-loop acceleration measurement architecture. The output signals are analog voltages proportional to acceleration. The ADXL204 is capable of measuring both positive and negative accelerations to at least ±1.7 g . The accelerometer can measure static acceleration forces, such as gravity, allowing it to be used as a tilt sensor.

The sensor is a surface-micromachined polysilicon structure built on top of the silicon wafer. Polysilicon springs suspend the structure over the surface of the wafer and provide a resistance against acceleration forces. Deflection of the structure is measured using a differential capacitor that consists of independent fixed plates and plates attached to the moving mass. The fixed plates are driven by 180° out-of-phase square waves. Acceleration deflects the beam and unbalances the differential capacitor, resulting in an output square wave whose amplitude is proportional to acceleration. Phase-sensitive demodulation techniques are then used to rectify the signal and determine the direction of the acceleration.

The output of the demodulator is amplified and brought offchip through a 32 kΩ resistor. At this point, the user can set the signal bandwidth of the device by adding a capacitor. This filtering improves measurement resolution and helps prevent aliasing.

## PERFORMANCE

Rather than using additional temperature compensation circuitry, innovative design techniques have been used to ensure high performance is built in. As a result, there is essentially no quantization error or nonmonotonic behavior, and temperature hysteresis is very low, typically less than 10 m g over the -40°C to +125°C temperature range.

Figure 10 shows the zero g output performance of eight parts (X-axis and Y-axis) over a -40°C to +125°C temperature range.

Figure 13 demonstrates the typical sensitivity shift over temperature for VS = 3.3 V . Sensitivity stability is typically better than ±1% over temperature.

## APPLICATIONS

## POWER SUPPLY DECOUPLING

For most applications, a single 0.1 µF capacitor, CDC, adequately decouples the accelerometer from noise on the power supply. However in some cases, particularly where noise is present at the 140 kHz internal clock frequency (or any harmonic thereof), noise on the supply can cause interference on the ADXL204 output. If additional decoupling is needed, a 100 Ω, or smaller, resistor or ferrite bead can be inserted in the supply line of the ADXL204. Additionally, a larger bulk bypass capacitor, in the 1 µF to 22 µF range, can be added in parallel to CDC.

## SETTING THE BANDWIDTH USING CX AND CY

The ADXL204 has provisions for bandlimiting the XOUT and YOUT pins. Capacitors must be added at these pins to implement low-pass filtering for antialiasing and noise reduction. The equation for the 3 dB bandwidth is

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

## SELF TEST

The ST pin controls the self-test feature. When this pin is set to VS, an electrostatic force is exerted on the beam of the accelerometer. The resulting movement of the beam allows the user to test if the accelerometer is functional. The typical change in output is 325 m g (corresponding to 200 mV). This pin can be left open-circuit or connected to common in normal use.

The ST pin should never be exposed to voltage greater than VS + 0.3 V . If the system design is such that this condition cannot be guaranteed (that is, multiple supply voltages present), a low VF clamping diode between ST and VS is recommended.

## DESIGN TRADE-OFFS FOR SELECTING FILTER CHARACTERISTICS: THE NOISE/BW TRADE-OFF

The accelerometer bandwidth selected ultimately determines the measurement resolution (smallest detectable acceleration). Filtering can be used to lower the noise floor, which improves the resolution of the accelerometer. Resolution is dependent on the analog filter bandwidth at XOUT and YOUT.

The output of the ADXL204 has a typical bandwidth of 2.5 kHz. The user must filter the signal at this point to limit aliasing errors. The analog bandwidth must be no more than half the A/D sampling frequency to minimize aliasing. The analog bandwidth can be further decreased to reduce noise and improve resolution.

The ADXL204 noise has the characteristics of white Gaussian noise, which contributes equally at all frequencies and is described in terms of µ g /√Hz (that is, the noise is proportional to the square root of the accelerometer's bandwidth). The user should limit bandwidth to the lowest frequency needed by the application to maximize the resolution and dynamic range of the accelerometer.

With the single-pole, roll-off characteristic, the typical noise of the ADXL204 is determined by

<!-- formula-not-decoded -->

At 100 Hz the noise is

rmsNoise = (170 µ g /√Hz) × (√BW×1.6) = 2.15 m g

Often, the peak value of the noise is desired. Peak-to-peak noise can only be estimated by statistical methods. Table 7 is useful for estimating the probabilities of exceeding various peak values, given the rms value.

Table 7. Estimation of Peak-to-Peak Noise

| Peak-to-PeakValue | %ofTimeNoise Exceeds Nominal Peak-to-PeakValue |
| - | - |
| 2 × rms | 32 |
| 4 × rms | 4.6 |
| 6 × rms | 0.27 |
| 8 × rms | 0.006 |

Peak-to-peak noise values give the best estimate of the uncertainty in a single measurement and is estimated by 6 × rms. Table 8 gives the typical noise output of the ADXL204 for various CX and CY values.

Table 8. Filter Capacitor Selection (CX, CY)

| Bandwidth(Hz) | C X , C Y (µF) | RMSNoise (m g ) | Peak-to-Peak Noise Estimate (m g ) |
| - | - | - | - |
| 10 | 0.47 | 0.7 | 4.1 |
| 50 | 0.1 | 1.5 | 9.1 |
| 100 | 0.047 | 2.2 | 12.9 |
| 500 | 0.01 | 4.8 | 28.8 |

## USING THE ADXL204 WITH OPERATING VOLTAGES OTHER THAN 3.3 V

The ADXL204 is tested and specified at VS = 3.3 V; however, it can be powered with VS as low as 3 V or as high as 6 V . Some performance parameters change as the supply voltage is varied.

The ADXL204 output is ratiometric, so the output sensitivity, or scale factor, varies proportionally to supply voltage. At VS = 3 V , the output sensitivity is typically 560 mV/ g . At VS = 5 V , the output sensitivity is typically 1000 mV/ g .

The zero g bias output is also ratiometric, so the zero g output is nominally equal to VS/2 at all supply voltages.

The output noise is not ratiometric but is absolute in volts; therefore, the noise density decreases as the supply voltage increases. This is because the scale factor (mV/ g ) increases while the noise voltage remains constant. At VS = 3 V , the noise density is typically 190 µ g /√Hz. At VS = 5 V , the noise density is typically 110 µ g /√Hz.

Self-test response in g is roughly proportional to the square of the supply voltage. However, when ratiometricity of sensitivity is factored in with supply voltage, self-test response in volts is roughly proportional to the cube of the supply voltage. This means at VS = 3 V , the self-test response is approximately equivalent to 150 mV , or equivalent to 270 m g (typical). At VS = 5 V , the self-test response is approximately equivalent to 750 mV, or equivalent to 750 m g (typical).

The supply current decreases as the supply voltage decreases. Typical current consumption at VDD = 5 V is 750 µA.

## USING THE ADXL204 AS A DUAL-AXIS TILT SENSOR

One of the most popular applications of the ADXL204 is tilt measurement. An accelerometer uses the force of gravity as an input vector to determine the orientation of an object in space.

An accelerometer is most sensitive to tilt when its sensitive axis is perpendicular to the force of gravity, that is, parallel to the earth's surface. At this orientation, its sensitivity to changes in tilt is highest. When the accelerometer is oriented on axis to gravity, that is, near its +1 g or -1 g reading, the change in output acceleration per degree of tilt is negligible. When the accelerometer is perpendicular to gravity, its output changes nearly 17.5 m g per degree of tilt. At 45°, its output changes at only 12.2 m g per degree and resolution declines.

## Dual-Axis Tilt Sensor: Converting Acceleration to Tilt

When the accelerometer is oriented, so both its x-axis and y-axis are parallel to the earth's surface, it can be used as a 2-axis tilt sensor with a roll axis and a pitch axis. Once the output signal from the accelerometer is converted to an acceleration that varies between -1 g and +1 g , the output tilt in degrees is calculated as:

PITCH = ASIN ( AX /1 g )

ROLL = ASIN ( AY /1 g )

Be sure to account for overranges. It is possible for the accelerometers to output a signal greater than ±1 g due to vibration, shock, or other accelerations.

## ADXL204

## OUTLINE DIMENSIONS

## ORDERING GUIDE

Figure 23. 8-Terminal Ceramic Leadless Chip Carrier [LCC]

<!-- image -->

(E-8)

Dimensions shown in millimeters TTT

| Model | Numberof Axes | Specified Voltage (V) | Temperature Range | Package Description | Package Option |
| - | - | - | - | - | - |
| ADXL204CE | 2 | 3.3 | -40°C to +125°C | 8-Terminal Ceramic Leadless Chip Carrier (LCC) | E-8 |
| ADXL204CE-REEL | 2 | 3.3 | -40°C to +125°C | 8-Terminal Ceramic Leadless Chip Carrier (LCC) | E-8 |
| ADXL204EB |  |  |  | Evaluation Board |  |

<!-- image -->