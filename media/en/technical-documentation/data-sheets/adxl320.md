<!-- lastmod 2016-03-17 -->
<!-- image -->

## FEATURES

Small and thin

4 mm × 4 mm × 1.45 mm LFCSP package 2 m g resolution at 60 Hz Wide supply voltage range: 2.4 V to 5.25 V Low power: 350 µA at VS = 2.4 V (typ) Good zero g bias stability Good sensitivity accuracy X-axis and Y-axis aligned to within 0.1° (typ) BW adjustment with a single capacitor Single-supply operation 10,000 g shock survival

Compatible with Sn/Pb and Pb-free solder processes

## APPLICATIONS

Cost-sensitive motion- and tilt-sensing applications

Smart hand-held devices Mobile phones Sports and health-related devices PC security and PC peripherals

## GENERAL DESCRIPTION

The ADXL320 is a low cost, low power, complete dual-axis accelerometer with signal conditioned voltage outputs, which is all on a single monolithic IC. The product measures acceleration with a full-scale range of ±5 g (typical). It can also measure both dynamic acceleration (vibration) and static acceleration (gravity).

The ADXL320's typical noise floor is 250 µ g /√Hz, allowing signals below 2 m g to be resolved in tilt-sensing applications using narrow bandwidths (&lt;60 Hz).

The user selects the bandwidth of the accelerometer using capacitors CX and CY at the XOUT and YOUT pins. Bandwidths of 0.5 Hz to 2.5 kHz may be selected to suit the application.

The ADXL320 is available in a very thin 4 mm × 4 mm × 1.45 mm, 16-lead, plastic LFCSP.

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

## Small and Thin ±5 g iMEMS ®  Accelerometer

ADXL320

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable. However,  no  responsibility  is  assumed  by  Analog  Devices  for  its  use,  nor  for  any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

## ADXL320

## TABLE OF CONTENTS

| Specifications..................................................................................... 3 |
| - |
| Absolute Maximum Ratings............................................................ 4 |
| ESD Caution.................................................................................. 4 |
| Pin Configuration and Function Descriptions............................. 5 |
| Typical Performance Characteristics (V S = 3.0 V)....................... 7 |
| Theory of Operation ...................................................................... 11 |
| Performance................................................................................ 11 |
| Applications..................................................................................... 12 |
| Power Supply Decoupling ......................................................... 12 |

## REVISION HISTORY

9/04-Revision 0: Initial Version

| Setting the Bandwidth Using C X and C Y ................................. | 12 |
| - | - |
| Self-Test ....................................................................................... | 12 |
| Design Trade-Offs for Selecting Filter Characteristics: The Noise/BW Trade-Off.................................................................. | 12 |
| Use with Operating Voltages Other than 3 V............................. | 13 |
| Use as a Dual-Axis Tilt Sensor ................................................. | 13 |
| Outline Dimensions....................................................................... | 14 |
| Ordering Guide .......................................................................... | 14 |

## SPECIFICATIONS 1

TA = 25°C, VS = 3 V , CX = CY = 0.1 µF, Acceleration = 0 g , unless otherwise noted.

Table 1.

| Parameter | Conditions | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| SENSOR INPUT | Each axis |  | ±5 |  | g |
| Measurement Range | %of full scale |  | ±0.2 ±1 |  | % |
| Nonlinearity Package Alignment Error Alignment Error |  |  |  |  | Degrees Degrees |
| Cross Axis Sensitivity (RATIOMETRIC) 2 Sensitivity at X OUT , Y OUT | X sensor to Y sensor |  | ±0.1 |  |  |
|  |  |  | ±2 |  |  |
| SENSITIVITY | V S = 3 V |  |  |  | % |
|  | Each axis |  |  |  |  |
|  |  | 156 | 174 | 192 | mV/ g |
| Sensitivity Change due to Temperature | V S = 3 V |  | 0.01 |  | %/°C |
| ZERO g BIAS LEVEL (RATIOMETRIC) | Each axis |  |  |  |  |
| 0 g Voltage at X OUT , Y OUT | V S = 3 V | 1.3 | 1.5 | 1.7 | V |
| 0 g Offset Versus Temperature |  |  | ±0.6 |  | m g /°C |
| NOISE PERFORMANCE |  |  |  |  |  |
| Noise Density | @25°C |  | 250 |  | µ g /√Hz rms |
| FREQUENCY RESPONSE 4 |  |  |  |  |  |
| C X , C Y Range 5 |  | 0.002 |  | 10 | µF |
| R FILT Tolerance |  |  | 32 ± 15% |  | kΩ |
| Sensor Resonant Frequency |  |  | 5.5 |  | kHz |
| SELF-TEST T 6 |  |  |  |  |  |
| Logic Input Low |  |  | 0.6 |  | V |
| Logic Input High |  |  | 2.4 |  | V |
| ST Input Resistance to Ground |  |  | 50 |  | kΩ |
| Output Change at X OUT , Y OUT | Self-test 0 to 1 |  | 55 |  | mV |
| OUTPUT AMPLIFIER |  |  |  |  |  |
| Output Swing Low Output Swing High | No load No load |  | 0.3 2.5 |  | V V |
| POWER SUPPLY |  |  |  |  |  |
| Operating Voltage Range |  | 2.4 |  | 5.25 | V |
| Quiescent Supply Current |  |  | 0.48 |  | mA |
| Turn-On Time 7 |  |  | 20 |  |  |
| TEMPERATURE |  |  |  |  | ms |
| Operating Temperature Range |  | -20 |  | 70 | °C |

## ABSOLUTE MAXIMUM RATINGS

| Parameter | Rating |
| - | - |
| Acceleration (Any Axis, Unpowered) | 10,000 g |
| Acceleration (Any Axis, Powered) | 10,000 g |
| V S | -0.3 V to +7.0 V |
| All Other Pins | (COM - 0.3 V) to (V S + 0.3 V) |
| Output Short-Circuit Duration (Any Pin to Common) | Indefinite |
| Operating Temperature Range | -55°C to +125°C |
| Storage Temperature | -65°C to +150°C |

## ESD CAUTION

ESD (electrostatic discharge) sensitive device. Electrostatic charges as high as 4000 V readily accumulate on the human body and test equipment and can discharge without detection. Although this product features proprietary ESD protection circuitry, permanent damage may occur on devices subjected to high energy electrostatic discharges. Therefore, proper ESD precautions are recommended to avoid performance degradation or loss of functionality.

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

Table 3. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | NC | Do Not Connect |
| 2 | ST | Self-Test |
| 3 | COM | Common |
| 4 | NC | Do Not Connect |
| 5 | COM | Common |
| 6 | COM | Common |
| 7 | COM | Common |
| 8 | NC | Do Not Connect |
| 9 | NC | Do Not Connect |
| 10 | Y OUT | Y Channel Output |
| 11 | NC | Do Not Connect |
| 12 | X OUT | X Channel Output |
| 13 | NC | Do Not Connect |
| 14 | V S | 2.4 V to 5.25 V |
| 15 | V S | 2.4 V to 5.25 V |
| 16 | NC | Do Not Connect |

<!-- image -->

Figure 3. Recommended Soldering Profile

| Profile Feature | Sn63/Pb37 | Pb-Free |
| - | - | - |
| Average Ramp Rate (T L to T P ) | 3°C/second max | 3°C/second max |
| Preheat |  |  |
| Minimum Temperature (T SMIN ) | 100°C | 150°C |
| Maximum Temperature (T SMAX ) | 150°C | 200°C |
| Time (T SMIN to T SMAX ), t S | 60 - 120 seconds | 60 - 150 seconds |
| T SMAX to T L |  |  |
| Ramp-Up Rate | 3°C/second | 3°C/second |
| Time Maintained Above Liquidous (T L ) |  |  |
| Liquidous Temperature (T L ) | 183°C | 217°C |
| Time (t L ) | 60 - 150 seconds | 60 - 150 seconds |
| Peak Temperature (T P ) | 240°C + 0°C/-5°C | 260°C + 0°C/-5°C |
| Time within 5°C of Actual Peak Temperature (t P ) | 10 - 30 seconds | 20 - 40 seconds |
| Ramp-Down Rate | 6°C/second max | 6°C/second max |
| Time 25°C to Peak Temperature | 6 minutes max | 8 minutes max |

## Table 4. Recommended Soldering Profile

## TYPICAL PERFORMANCE CHARACTERISTICS (VS = 3.0 V)

<!-- image -->

Figure 4. X-Axis Zero g Bias Deviation from Ideal at 25°C

<!-- image -->

Figure 5. X-Axis Zero g Bias Temperature Coefficient

<!-- image -->

Figure 6. X-Axis Sensitivity at 25°C

<!-- image -->

Figure 7. Y-Axis Zero g Bias Deviation from Ideal at 25°C

Figure 8. Y-Axis Zero g Bias Temperature Coefficient

<!-- image -->

Figure 9. Y-Axis Sensitivity at 25°C

<!-- image -->

## ADXL320

Figure 11. X-Axis Noise Density at 25°C

<!-- image -->

<!-- image -->

04993-011

<!-- image -->

Figure 12. Z vs. X Cross-Axis Sensitivity

<!-- image -->

Figure 13. Sensitivity vs. Temperature-Parts Soldered to PCB

Figure 14. Y-Axis Noise Density at 25°C

<!-- image -->

Figure 15. Z vs. Y Cross-Axis Sensitivity

<!-- image -->

Figure 16. X-Axis Self-Test Response at 25°C

<!-- image -->

Figure 17. Supply Current at 25°C

<!-- image -->

## ADXL320

Figure 18. Y-Axis Self-Test Response at 25°C

<!-- image -->

Figure 19. Turn-On Time-CX, CY = 0.1 µF, Time Scale = 2 ms/DIV

<!-- image -->

## ADXL320

Figure 20. Output Response vs. Orientation

<!-- image -->

## THEORY OF OPERATION

The ADXL320 is a complete acceleration measurement system on a single monolithic IC. The ADXL320 has a measurement range of ±5 g . It contains a polysilicon surface-micromachined sensor and signal conditioning circuitry to implement an openloop acceleration measurement architecture. The output signals are analog voltages that are proportional to acceleration. The accelerometer measures static acceleration forces, such as gravity, which allows it to be used as a tilt sensor.

The sensor is a polysilicon surface-micromachined structure built on top of a silicon wafer. Polysilicon springs suspend the structure over the surface of the wafer and provide a resistance against acceleration forces. Deflection of the structure is measured using a differential capacitor that consists of independent fixed plates and plates attached to the moving mass. The fixed plates are driven by 180° out-of-phase square waves. Acceleration deflects the beam and unbalances the differential capacitor, resulting in an output square wave whose amplitude is proportional to acceleration. Phase-sensitive demodulation techniques are then used to rectify the signal and determine the direction of the acceleration.

The demodulator's output is amplified and brought off-chip through a 32 kΩ resistor. The user then sets the signal bandwidth of the device by adding a capacitor. This filtering improves measurement resolution and helps prevent aliasing.

## PERFORMANCE

Rather than using additional temperature compensation circuitry, innovative design techniques have been used to ensure high performance is built-in. As a result, there is neither quantization error nor nonmonotonic behavior, and temperature hysteresis is very low (typically less than 3 m g over the -20°C to +70°C temperature range).

Figure 10 shows the zero g output performance of eight parts (X- and Y-axis) over a -20°C to +70°C temperature range.

Figure 13 demonstrates the typical sensitivity shift over temperature for supply voltages of 3 V . This is typically better than ±1% over the -20°C to +70°C temperature range.

## APPLICATIONS

## POWER SUPPLY DECOUPLING

For most applications, a single 0.1 µF capacitor, CDC, adequately decouples the accelerometer from noise on the power supply. However, in some cases, particularly where noise is present at the 140 kHz internal clock frequency (or any harmonic thereof), noise on the supply may cause interference on the ADXL320 output. If additional decoupling is needed, a 100 Ω (or smaller) resistor or ferrite bead may be inserted in the supply line. Additionally, a larger bulk bypass capacitor (in the 1 µF to 4.7 µF range) may be added in parallel to CDC.

## SETTING THE BANDWIDTH USING CX AND CY

The ADXL320 has provisions for band-limiting the XOUT and YOUT pins. Capacitors must be added at these pins to implement low-pass filtering for antialiasing and noise reduction. The equation for the 3 dB bandwidth is

<!-- formula-not-decoded -->

or more simply,

<!-- formula-not-decoded -->

The tolerance of the internal resistor (RFILT) typically varies as much as ±15% of its nominal value (32 kΩ), and the bandwidth varies accordingly. A minimum capacitance of 2000 pF for CX and CY is required in all cases.

Table 5. Filter Capacitor Selection, CX and CY

| Bandwidth (Hz) | Capacitor (µF) |
| - | - |
| 1 | 4.7 |
| 10 | 0.47 |
| 50 | 0.10 |
| 100 | 0.05 |
| 200 | 0.027 |
| 500 | 0.01 |

## SELF-TEST

The ST pin controls the self-test feature. When this pin is set to VS, an electrostatic force is exerted on the accelerometer beam. The resulting movement of the beam allows the user to test if the accelerometer is functional. The typical change in output is 315 m g (corresponding to 55 mV). This pin may be left opencircuit or connected to common (COM) in normal use.

The ST pin should never be exposed to voltages greater than VS + 0.3 V . If this cannot be guaranteed due to the system design (for instance, if there are multiple supply voltages), then a low VF clamping diode between ST and VS is recommended.

## DESIGN TRADE-OFFS FOR SELECTING FILTER CHARACTERISTICS: THE NOISE/BW TRADE-OFF

The accelerometer bandwidth selected ultimately determines the measurement resolution (smallest detectable acceleration). Filtering can be used to lower the noise floor, which improves the resolution of the accelerometer. Resolution is dependent on the analog filter bandwidth at XOUT and YOUT.

The output of the ADXL320 has a typical bandwidth of 2.5 kHz. The user must filter the signal at this point to limit aliasing errors. The analog bandwidth must be no more than half the A/D sampling frequency to minimize aliasing. The analog bandwidth may be further decreased to reduce noise and improve resolution.

The ADXL320 noise has the characteristics of white Gaussian noise, which contributes equally at all frequencies and is described in terms of µ g /√Hz (the noise is proportional to the square root of the accelerometer's bandwidth). The user should limit bandwidth to the lowest frequency needed by the application in order to maximize the resolution and dynamic range of the accelerometer.

With the single-pole, roll-off characteristic, the typical noise of the ADXL320 is determined by

<!-- formula-not-decoded -->

At 100 Hz bandwidth the noise will be

<!-- formula-not-decoded -->

Often, the peak value of the noise is desired. Peak-to-peak noise can only be estimated by statistical methods. Table 6 is useful for estimating the probabilities of exceeding various peak values, given the rms value.

## Table 6. Estimation of Peak-to-Peak Noise

| Peak-to-Peak Value | %ofTimeThat Noise Exceeds Nominal Peak-to-Peak Value |
| - | - |
| 2 × rms | 32 |
| 4 × rms | 4.6 |
| 6 × rms | 0.27 |
| 8 × rms | 0.006 |

Peak-to-peak noise values give the best estimate of the uncertainty in a single measurement. Table 7 gives the typical noise output of the ADXL320 for various CX and CY values.

Table 7. Filter Capacitor Selection (CX, CY)

| Bandwidth (Hz) | C X , C Y (µF) | RMSNoise (m g ) | Peak-to-Peak Noise Estimate ( mg ) |
| - | - | - | - |
| 10 | 0.47 | 1.0 | 6 |
| 50 | 0.1 | 2.25 | 13.5 |
| 100 | 0.047 | 3.2 | 18.9 |
| 500 | 0.01 | 7.1 | 42.8 |

## USE WITH OPERATING VOLTAGES OTHER THAN 3 V

The ADXL320 is tested and specified at VS = 3 V; however, it can be powered with VS as low as 2.4 V or as high as 5.25 V . Note that some performance parameters change as the supply voltage is varied.

The ADXL320 output is ratiometric, so the output sensitivity (or scale factor) varies proportionally to supply voltage. At VS = 5 V, the output sensitivity is typically 312 mV/ g . At VS = 2.4 V , the output sensitivity is typically 135 mV/ g .

The zero g bias output is also ratiometric, so the zero g output is nominally equal to VS/2 at all supply voltages.

The output noise is not ratiometric but is absolute in volts; therefore, the noise density decreases as the supply voltage increases. This is because the scale factor (mV/ g ) increases while the noise voltage remains constant. At VS = 5 V , the noise density is typically 150 µ g /√Hz, while at VS = 2.4 V , the noise density is typically 300 µ g /√Hz,

Self-test response in g is roughly proportional to the square of the supply voltage. However, when ratiometricity of sensitivity is factored in with supply voltage, the self-test response in volts is roughly proportional to the cube of the supply voltage. For example, at VS = 5 V , the self-test response for the ADXL320 is approximately 250 mV. At VS = 2.4 V , the self-test response is approximately 25 mV.

The supply current decreases as the supply voltage decreases. Typical current consumption at VS = 5 V is 750 µA, and typical current consumption at VS = 2.4 V is 350 µA.

## USE AS A DUAL-AXIS TILT SENSOR

Tilt measurement is one of the ADXL320's most popular applications. An accelerometer uses the force of gravity as an input vector to determine the orientation of an object in space.

An accelerometer is most sensitive to tilt when its sensitive axis is perpendicular to the force of gravity (that is, when it is parallel to the earth's surface). At this orientation, its sensitivity to changes in tilt is highest. When the accelerometer is oriented on axis to gravity (near its +1 g or -1 g reading), the change in output acceleration per degree of tilt is negligible. When the accelerometer is perpendicular to gravity, its output changes nearly 17.5 m g per degree of tilt. At 45°, its output changes at only 12.2 m g per degree of tilt, and resolution declines.

## Converting Acceleration to Tilt

When the accelerometer is oriented so both its X-axis and Y-axis are parallel to the earth's surface, it can be used as a 2axis tilt sensor with both a roll axis and pitch axis. Once the output signal from the accelerometer has been converted to an acceleration that varies between -1 g and +1 g , the output tilt in degrees is calculated as

PITCH = ASIN ( AX /1 g )

ROLL = ASIN ( AY /1 g )

Be sure to account for overranges. It is possible for the accelerometers to output a signal greater than ±1 g due to vibration, shock, or other accelerations.

## ADXL320

## OUTLINE DIMENSIONS

<!-- image -->

* STACKED DIE WITH GLASS SEAL.

Figure 21. 16-Lead Lead Frame Chip Scale Package [LFCSP\_LQ] 4 mm × 4 mm Body (CP-16-5a*) Dimensions shown in millimeters

| Model | Measurement Range | Specified Voltage (V) | Temperature Range | Package Description | Package Option |
| - | - | - | - | - | - |
| ADXL320JCP 1 | ±5 g | 3 | -20°C to +70°C | 16-Lead LFCSP_LQ | CP-16-5a |
| ADXL320JCP-REEL 1 | ±5 g | 3 | -20°C to +70°C | 16-Lead LFCSP_LQ | CP-16-5a |
| ADXL320JCP-REEL7 1 | ±5 g | 3 | -20°C to +70°C | 16-Lead LFCSP_LQ | CP-16-5a |
| ADXL320EB |  |  |  | Evaluation Board |  |

## ORDERING GUIDE

1 Lead finish-Matte tin.

072606-A

## NOTES

| ADXL320 |
| - |

## NOTES

<!-- image -->