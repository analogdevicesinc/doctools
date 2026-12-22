<!-- lastmod 2016-04-22 -->
<!-- image -->

## FEATURES

2-Axis Acceleration Sensor on a Single IC Chip 5 mm × 5 mm × 2 mm Ultrasmall Chip Scale Package 2 mg Resolution at 60 Hz Low-Power &lt; 0.6 mA Direct Interface to Low-Cost Microcontrollers via Duty Cycle Output BW Adjustment with a Single Capacitor 3 V to 5.25 V Single Supply Operation 1000 g Shock Survival APPLICATIONS 2-Axis Tilt Sensing with Faster Response than Electrolytic, Mercury, or Thermal Sensors Computer Peripherals Information Appliances Alarms and Motion Detectors Disk Drives

Vehicle Security

## GENERAL DESCRIPTION

The ADXL202E is a low-cost, low-power, complete 2-axis accelerometer with a digital output, all on a single monolithic IC. It is an improved version of the ADXL202AQC/JQC. The ADXL202E will measure accelerations with a full-scale range of ± 2 g . The ADXL202E can measure both dynamic acceleration (e.g., vibration) and static acceleration (e.g., gravity).

The outputs are analog voltage or digital signals whose duty cycles (ratio of pulsewidth to period) are proportional to acceleration. The duty cycle outputs can be directly measured by a microprocessor counter, without an A/D converter or glue logic. The duty cycle period is adjustable from 0.5 ms to 10 ms via a single resistor (RSET).

* Patents Pending

## Low-Cost ± 2 g Dual-Axis Accelerometer with Duty Cycle Output

## ADXL202E *

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

The typical noise floor is 200 𝛍 g √ Hz , allowing signals below 2 m g (at 60 Hz bandwidth) to be resolved.

The bandwidth of the accelerometer is set with capacitors CX and CY at the XFILT and YFILT pins. An analog output can be reconstructed by filtering the duty cycle output.

The ADXL202E is available in 5 mm × 5 mm × 2 mm 8-lead hermetic LCC package.

## ADXL202E-SPECIFICATIONS (T A = T MIN to T MAX , T A = 25 ° C for J Grade only, V DD = 5 V, R SET = 125 k 𝛀 , Acceleration = 0 g, unless otherwise noted.)

|  |  | TPC 1 | ADXL202JE | ADXL202JE |  | ADXL202AE | ADXL202AE | ADXL202AE |  |
| - | - | - | - | - | - | - | - | - | - |
| Parameter | Conditions | Graph | Min | Typ | Max | Min | Typ | Max | Unit |
| SENSOR INPUT | Each Axis |  |  |  |  |  |  |  |  |
| Measurement Range 2 |  |  | ± 2 |  |  | ± 2 |  |  | g |
| Nonlinearity | Best Fit Straight Line |  |  | 0.2 |  |  | 0.2 |  | % of FS |
| Alignment Error 3 |  | X |  | ± 1 |  |  | ± 1 |  | Degrees |
| Alignment Error | X Sensor to Y Sensor |  |  | 0.01 |  |  | 0.01 |  | Degrees |
| Cross-Axis Sensitivity 4 |  | X |  | ± 2 |  |  | ± 2 |  | % |
| SENSITIVITY | Each Axis |  |  |  |  |  |  |  |  |
| Duty Cycle per g | T1/T2, V DD = 5 | X | 10.5 | 12.5 | 14.5 | 10 | 12.5 | 15 | %/ g |
| Duty Cycle per g | V T1/T2, V DD = 3 V | X | 9.0 | 11 | 13.0 | 8.5 | 11 | 13.5 | %/ g |
| Sensitivity X FILT , Y FILT | V DD = 5 V | X | 265 | 312 | 360 | 250 | 312 | 375 | mV/ g |
| Sensitivity X FILT , Y FILT | V DD = 3 V | X | 140 | 167 | 195 | 140 | 167 | 200 | mV/ g |
| Temperature Drift 5 | Delta from 25 ° C | X |  | ± 0.5 |  |  | ± 0.5 |  | % |
| ZERO g BIAS LEVEL | Each Axis |  |  |  |  |  |  |  |  |
| 0 g Duty Cycle | T1/T2, V DD = 5 V | X | 34 | 50 | 66 | 30 | 50 | 70 | % |
| 0 g Duty Cycle | T1/T2, V DD = 3 V | X | 31 | 50 | 69 | 31 | 50 | 69 | % |
| 0 g Voltage X FILT , Y FILT | V DD = 5 V | X | 2.1 | 2.5 | 2.9 | 2.0 | 2.5 | 3.0 | V |
| 0 g Voltage X FILT , Y FILT | V DD = 3 V | X | 1.2 | 1.5 | 1.8 | 1.2 | 1.5 | 1.8 | V |
| 0 g Duty Cycle vs. Supply |  | X |  | 1.0 | 4.0 |  | 1.0 | 4.0 | %/V |
| 0 g Offset vs. Temperature 5 | Delta from 25 ° C | X |  | 2.0 |  |  | 2.0 |  | m g / ° C |
| NOISE PERFORMANCE |  |  |  |  |  |  |  |  |  |
| Noise Density | @ 25 ° C | X |  | 200 |  |  | 200 | 1000 | µ g √ Hz rms |
| FREQUENCY RESPONSE |  |  |  |  |  |  |  |  |  |
| 3 dB Bandwidth | At Pins X FILT , Y FILT |  |  | 6 |  |  | 6 |  | kHz |
| Sensor Resonant Frequency |  |  |  | 10 |  |  | 10 |  | kHz |
| FILTER |  |  |  |  |  |  |  |  |  |
| R FILT Tolerance | 32 k Ω Nominal |  |  | ± 15 |  |  | ± 15 |  | % |
| Minimum Capacitance | At Pins X FILT , Y FILT |  | 1000 |  |  | 1000 |  |  | pF |
| SELF-TEST |  |  |  |  |  |  |  |  |  |
| Duty Cycle Change | Self-Test '0' to '1' |  |  | 10 |  |  | 10 |  | % |
| Voltage | R SET = 125 k Ω |  |  |  |  |  |  |  |  |
| F SET |  |  | 0.7 |  | 1.3 | 0.7 |  | 1.3 | kHz |
| Output High | I = 25 µ A |  | V S - 200mV |  |  | V S - 200mV |  |  | V |
| Output Low Voltage | I = 25 µ A |  |  | 50 | 200 |  | 50 | 200 | mV |
| T2 Drift vs. Temperature |  |  |  |  |  |  |  |  | ppm/ ° C |
| Rise/Fall Time |  |  |  | 200 |  |  |  |  | ns |
|  |  |  |  |  |  |  | 200 |  |  |
| POWER SUPPLY |  |  |  |  |  |  |  |  |  |
| Operating Voltage Range |  |  | 3 |  | 5.25 | 3.0 |  | 5.25 | V |
| Quiescent Supply Current |  |  |  | 0.6 | 1.0 |  | 0.6 | 1.0 | mA |
| Turn-On Time | C FILT in µ F |  | 160 × | C FILT + 0.3 |  | 160 × | C FILT + | 0.3 | ms |
| Specified Performance AE |  |  |  |  |  | -40 |  | +85 | ° C |
| Operating Range |  |  | 0 |  | 70 | -40 |  | +85 | ° C |

## NOTES

1 Typical Performance Characteristics.

2 Guaranteed by measurement of initial offset and sensitivity.

3 Alignment error is specified as the angle between the true and indicated axis of sensitivity (see TPC 15).

4 Cross-axis sensitivity is the algebraic sum of the alignment and the inherent sensitivity errors.

5 Defined as the output change from ambient to maximum temperature or ambient to minimum temperature.

Specifications subject to change without notice.

## ABSOLUTE MAXIMUM RATINGS *

| Acceleration (Any Axis, Unpowered for 0.5 ms) | . . . . . . 1000 g |
| - | - |
| Acceleration (Any Axis, Powered for 0.5 ms) . | . . . . . . . . . 500 g |
| +V S . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | -0.3 V to +6.0 V |
| Output Short Circuit Duration, (Any Pin to Common) | Output Short Circuit Duration, (Any Pin to Common) |
| . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . Indefinite |
| Operating Temperature . . . . . . . . . . . . . . . . | -55 ° C to +125 ° C |
| Storage Temperature . . . . . . . . . . . . . . . . . . | -65 ° C to +150 ° C |

Drops onto hard surfaces can cause shocks of greater than 1000 g and exceed the absolute maximum rating of the device. Care should be exercised in handling to avoid damage.

## Package Characteristics

| Package Weight | 𝛉 JA | 𝛉 JC | Device |
| - | - | - | - |
| 8-Lead LCC | 120 ° C/W | tbd ° C/W | <1.0 grams |

## ADXL202E

## PIN CONFIGURATION

<!-- image -->

BOTTOM VIEW

## PIN FUNCTION DESCRIPTIONS

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 2 3 4 5 6 7 8 | ST T2 COM Y OUT X OUT Y FILT X FILT V DD | Self-Test Connect R SET to Set T2 Period Common Y-Channel Duty Cycle Output X-Channel Duty Cycle Output Y-Channel Filter Pin X-Channel Filter Pin 3 V to 5.25 V |

## ORDERING GUIDE

| Model | No. of Axes | Specified Voltage | Temperature Range | Package Description | Package Option |
| - | - | - | - | - | - |
| ADXL202JE | 2 | 3 V to 5 V | 0 to 70 ° C | 8-Lead LCC | E-8 |
| ADXL202AE | 2 | 3 V to 5 V | -40 ° C to +85 ° C | 8-Lead LCC | E-8 |

## CAUTION

ESD (electrostatic  discharge)  sensitive  device.  Electrostatic  charges  as  high  as  4000 V  readily accumulate on the human body and test equipment and can discharge without detection. Although the ADXL202E features proprietary ESD protection circuitry, permanent damage may occur on devices subjected to high-energy electrostatic discharges. Therefore, proper ESD precautions are recommended to avoid performance degradation or loss of functionality.

<!-- image -->

## ADXL202E -Typical Performance Characteristics *

VDD = 3 V

<!-- image -->

TPC 1. X-Axis Zero g Bias Distribution at XFILT, VDD = 3 V

TPC 2. Y-Axis Zero g Bias Distribution at YFILT, VDD = 3 V

<!-- image -->

TPC 3. X-Axis Sensitivity Distribution at XFILT, VDD = 3 V

<!-- image -->

VDD = 5 V

<!-- image -->

TPC 4. X-Axis Zero g Bias Distribution at XFILT, VDD = 5 V

TPC 5. Y-Axis Zero g Bias Distribution at YFILT, VDD = 5 V

<!-- image -->

TPC 6. X-Axis Sensitivity Distribution at XFILT, VDD = 5 V

<!-- image -->

VDD = 3 V

<!-- image -->

TPC 7. Y-Axis Sensitivity Distribution at YFILT, VDD = 3 V

TPC 8. X-Axis Sensitivity at XOUT, VDD = 3 V

<!-- image -->

TPC 9. Y-Axis Sensitivity at YOUT, VDD = 3 V

<!-- image -->

## ADXL202E

VDD = 5 V

<!-- image -->

TPC 10. Y-Axis Sensitivity Distribution at YFILT, VDD = 5 V

TPC 11. X-Axis Sensitivity at XOUT, VDD = 5 V

<!-- image -->

TPC 12. Y-Axis Sensitivity at YOUT, VDD = 5 V

<!-- image -->

## ADXL202E

<!-- image -->

TPC 13. Noise Density Distribution, VDD = 3 V

<!-- image -->

TPC 14. Typical Supply Current vs. Temperature

<!-- image -->

TPC 15. Rotational Die Alignment

<!-- image -->

TPC 16. Noise Density Distribution, VDD = 5 V

TPC 17. Cross-Axis Sensitivity Distribution

<!-- image -->

TPC 18. Typical Turn-On Time

<!-- image -->

<!-- image -->

TPC 19. X-Axis Zero g Drift Due to Temperature Distribution, -40 ° C to +85 ° C

TPC 20. X-Axis Sensitivity Drift at XFILT Due to Temperature Distribution, -40 ° C to +85 ° C

<!-- image -->

TPC 21. Typical X-Axis Zero g vs. Output for 16 Parts

<!-- image -->

## ADXL202E

<!-- image -->

TPC 22. Y-Axis Zero g Drift Due to Temperature Distribution, -40 ° C to +85 ° C

TPC 23. Y-Axis Sensitivity Drift at YFILT Due to Temperature Distribution, -40 ° C to +85 ° C

<!-- image -->

TPC 24. Typical Y-Axis Zero g vs. Output for 16 Parts

<!-- image -->

## ADXL202E

## DEFINITIONS

| T1 | Length of the 'on' portion of the cycle. |
| - | - |
| T2 | Length of the total cycle. |
| Duty Cycle | Ratio of the 'on' time (T1) of the cycle to the total cycle (T2). Defined as T1/T2 for the ADXL202E/ ADXL210. |
| Pulsewidth | Time period of the 'on' pulse. Defined as T1 for the ADXL202E/ADXL210. |

## THEORY OF OPERATION

The ADXL202E is a complete, dual-axis acceleration measurement system on a single monolithic IC. It contains a polysilicon surfacemicromachined sensor and signal conditioning circuitry to implement an open loop acceleration measurement architecture. For each axis, an output circuit converts the analog signal to a duty cycle modulated (DCM) digital signal that can be decoded with a counter/timer port on a microprocessor. The ADXL202E is capable of measuring both positive and negative accelerations to at least ± 2 g . The accelerometer can measure static acceleration forces such as gravity, allowing it to be used as a tilt sensor.

The sensor is a surface micromachined polysilicon structure built on top of the silicon wafer. Polysilicon springs suspend the structure over the surface of the wafer and provide a resistance against acceleration forces. Deflection of the structure is measured using a differential capacitor that consists of independent fixed plates and central plates attached to the moving mass. The fixed plates are driven by 180 ° out of phase square waves. An acceleration will deflect the beam and unbalance the differential capacitor, resulting in an output square wave whose amplitude is proportional to acceleration. Phase sensitive demodulation techniques are then used to rectify the signal and determine the direction of the acceleration.

The output of the demodulator drives a duty cycle modulator (DCM) stage through a 32 k Ω resistor. At this point a pin is available on each channel to allow the user to set the signal bandwidth of the device by adding a capacitor. This filtering improves measurement resolution and helps prevent aliasing.

After being low-pass filtered, the analog signal is converted to a duty cycle modulated signal by the DCM stage. A single resistor sets the period for a complete cycle (T2), which can be set between 0.5 ms and 10 ms (see Figure 12). A 0 g acceleration produces a nominally 50% duty cycle. The acceleration signal can be determined by measuring the length of the T1 and T2 pulses with a counter/timer or with a polling loop using a low cost microcontroller.

TPC 25. Normalized DCM Period (T2) vs. Temperature

<!-- image -->

An analog output voltage can be obtained either by buffering the signal from the XFILT and YFILT pin, or by passing the duty cycle signal through an RC filter to reconstruct the dc value.

The ADXL202E will operate with supply voltages as low as 3.0 V or as high as 5.25 V.

Figure 1. Typical Output Duty Cycle

<!-- image -->

## APPLICATIONS

## POWER SUPPLY DECOUPLING

For most applications a single 0.1 µ F capacitor, CDC, will adequately decouple the accelerometer from signal and noise on the power supply. However, in some cases, especially where digital devices such as microcontrollers share the same power supply, digital noise on the supply may cause interference on the ADXL202E output. This may be observed as a slowly undulating fluctuation of voltage at X FILT and YFILT. If additional decoupling is needed, a 100 Ω (or smaller) resistor or ferrite beads, may be inserted in the supply line of the ADXL202E.

Figure 2.

<!-- image -->

## DESIGN PROCEDURE FOR THE ADXL202E

The design procedure for using the ADXL202E with a duty cycle output involves selecting a duty cycle period and a filter capacitor. A proper design will take into account the application requirements for bandwidth, signal resolution and acquisition time, as discussed in the following sections.

## Decoupling Capacitor CDC

A 0.1 µ F capacitor is recommended from VDD to COM for power supply decoupling.

## ST

The ST pin controls the self-test feature. When this pin is set to VDD, an electrostatic force is exerted on the beam of the accelerometer. The resulting movement of the beam allows the user to test if the accelerometer is functional. The typical change in output will be 10% at the duty cycle outputs (corresponding to 800 m g ). This pin may be left open circuit or connected to common in normal use.

## Duty Cycle Decoding

The ADXL202E's digital output is a duty cycle modulator. Acceleration is proportional to the ratio T1/T2. The nominal output of the ADXL202E is:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

These nominal values are affected by the initial tolerance of the device including zero g offset error and sensitivity error.

T2 does not have to be measured for every measurement cycle. It need only be updated to account for changes due to temperature, (a relatively slow process). Since the T2 time period is shared by both X and Y channels, it is necessary only to measure it on one channel of the ADXL202E. Decoding algorithms for various microcontrollers have been developed. Consult the appropriate Application Note.

Figure 3. Block Diagram

<!-- image -->

## Setting the Bandwidth Using CX and CY

The ADXL202E has provisions for bandlimiting the XFILT and YFILT pins. Capacitors must be added at these pins to implement low-pass filtering for antialiasing and noise reduction. The equation for the 3 dB bandwidth is:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The tolerance of the internal resistor (R FILT ), can vary typically as much as ± 15% of its nominal value of 32 k Ω ; so the bandwidth will vary accordingly. A minimum capacitance of 1000 pF for C(X, Y) is required in all cases.

Table I. Filter Capacitor Selection, CX and CY

| Bandwidth | Capacitor Value |
| - | - |
| 10 Hz | 0.47 µ F |
| 50 Hz | 0.10 µ F |
| 100 Hz | 0.05 µ F |
| 200 Hz | 0.027 µ F |
| 500 Hz | 0.01 µ F |
| 5 kHz | 0.001 µ F |

## Setting the DCM Period with RSET

The period of the DCM output is set for both channels by a single resistor from RSET to ground. The equation for the period is:

<!-- formula-not-decoded -->

A 125 k Ω resistor will set the duty cycle repetition rate to approximately 1 kHz, or 1 ms. The device is designed to operate at duty cycle periods between 0.5 ms and 10 ms.

Table II. Resistor Values to Set T2

| T2 | R SET |
| - | - |
| 1 ms | 125 k Ω |
| 2 ms | 250 k Ω |
| 5 ms | 625 k Ω |
| 10 ms | 1.25M Ω |

Note that the RSET should always be included, even if only an analog output is desired. Use an RSET value between 500 k Ω and 2 M Ω when taking the output from XFILT or YFILT. The RSET resistor should be place close to the T2 Pin to minimize parasitic capacitance at this node.

## Selecting the Right Accelerometer

For most tilt sensing applications the ADXL202E is the most appropriate accelerometer. Its higher sensitivity (12.5%/ g) allows the user to use a lower speed counter for PWM decoding while maintaining high resolution. The ADXL210 should be used in applications where accelerations of greater than ± 2 g are expected.

## ADXL202E

## MICROCOMPUTER INTERFACES

The ADXL202E is specifically designed to work with low-cost microcontrollers. Specific code sets, reference designs, and application notes are available from the factory. This section will outline a general design procedure and discuss the various trade-offs that need to be considered.

The designer should have some idea of the required performance of the system in terms of:

Resolution : the smallest signal change that needs to be detected. Bandwidth : the highest frequency that needs to be detected. Acquisition Time : the time that will be available to acquire the signal on each axis.

These requirements will help to determine the accelerometer bandwidth, the speed of the microcontroller clock and the length of the T2 period.

When selecting a microcontroller it is helpful to have a counter timer port available. The microcontroller should have provisions for software calibration. While the ADXL202E is a highly accurate accelerometer, it has a wide tolerance for initial offset. The easiest way to null this offset is with a calibration factor saved on the microcontroller or by a user calibration for zero g . In the case where the offset is calibrated during manufacture, there are several options, including external EEPROM and microcontrollers with 'one-time programmable' features.

## DESIGN TRADE-OFFS FOR SELECTING FILTER CHARACTERISTICS: THE NOISE/BW TRADE-OFF

The accelerometer bandwidth selected will determine the measurement resolution (smallest detectable acceleration). Filtering can be used to lower the noise floor and improve the resolution of the accelerometer. Resolution is dependent on both the analog filter bandwidth at XFILT and YFILT and on the speed of the microcontroller counter.

The analog output of the ADXL202E has a typical bandwidth of 5 kHz, while the duty cycle modulators' bandwidth is 500 Hz. The user must filter the signal at this point to limit aliasing errors. To minimize DCM errors the analog bandwidth should be less than 1/10 the DCM frequency. Analog bandwidth may be increased to up to 1/2 the DCM frequency in many applications. This will result in greater dynamic error generated at the DCM.

The analog bandwidth may be further decreased to reduce noise and improve resolution. The ADXL202E noise has the characteristics of white Gaussian noise that contributes equally at all frequencies and is described in terms of µ g per root Hz; i.e., the noise is proportional to the square root of the bandwidth of the accelerometer. It is recommended that the user limit bandwidth to the lowest frequency needed by the application, to maximize the resolution and dynamic range of the accelerometer.

With the single pole roll-off characteristic, the typical noise of the ADXL202E is determined by the following equation:

<!-- formula-not-decoded -->

At 100 Hz the noise will be:

<!-- formula-not-decoded -->

Often the peak value of the noise is desired. Peak-to-peak noise can only be estimated by statistical methods. Table III is useful for estimating the probabilities of exceeding various peak values, given the rms value.

Table III. Estimation of Peak-to-Peak Noise

| Nominal Peak-to-Peak Value | %of Time that Noise Will Exceed Nominal Peak-to-Peak Value |
| - | - |
| 2.0 × rms | 32% |
| 4.0 × rms | 4.6% |
| 6.0 × rms | 0.27% |
| 8.0 × rms | 0.006% |

The peak-to-peak noise value will give the best estimate of the uncertainty in a single measurement.

Table IV gives typical noise output of the ADXL202E for various CX and CY values.

Table IV. Filter Capacitor Selection, CX and CY

| Bandwidth | C X , C Y | rms Noise | Peak-to-Peak Noise Estimate 95% Probability (rms × 4) |
| - | - | - | - |
| 10 Hz | 0.47 µ F | 0.8 m g | 3.2 m g |
| 50 Hz | 0.10 µ F | 1.8 m g | 7.2 m g |
| 100 Hz | 0.05 µ F | 2.5 m g | 10.1 m g |
| 200 Hz | 0.027 µ F | 3.6 m g | 14.3 m g |
| 500 Hz | 0.01 µ F | 5.7 m g | 22.6 m g |

## CHOOSING T2 AND COUNTER FREQUENCY: DESIGN TRADE-OFFS

The noise level is one determinant of accelerometer resolution. The second relates to the measurement resolution of the counter when decoding the duty cycle output.

The ADXL202E's duty cycle converter has a resolution of approximately 14 bits; better resolution than the accelerometer itself. The actual resolution of the acceleration signal is, however, limited by the time resolution of the counting devices used to decode the duty cycle. The faster the counter clock, the higher the resolution of the duty cycle and the shorter the T2 period can be for a given resolution. The following table shows some of the trade-offs. It is important to note that this is the resolution due to the microprocessors' counter. It is probable that the accelerometer's noise floor may set the lower limit on the resolution, as discussed in the previous section.

Table V. Trade-Offs Between Microcontroller Counter Rate, T2 Period, and Resolution of Duty Cycle Modulator

| T2 (ms) | R SET (k 𝛀 ) | ADXL202E Sample Rate | Counter- Clock Rate (MHz) | Counts per T2 Cycle | Counts per g | Resolution (m g ) |
| - | - | - | - | - | - | - |
| 1.0 | 124 | 1000 | 2.0 | 2000 | 250 | 4.0 |
| 1.0 | 124 | 1000 | 1.0 | 1000 | 125 | 8.0 |
| 1.0 | 124 | 1000 | 0.5 | 500 | 62.5 | 16.0 |
| 5.0 | 625 | 200 | 2.0 | 10000 | 1250 | 0.8 |
| 5.0 | 625 | 200 | 1.0 | 5000 | 625 | 1.6 |
| 5.0 | 625 | 200 | 0.5 | 2500 | 312.5 | 3.2 |
| 10.0 | 1250 | 100 | 2.0 | 20000 | 2500 | 0.4 |
| 10.0 | 1250 | 100 | 1.0 | 10000 | 1250 | 0.8 |
| 10.0 | 1250 | 100 | 0.5 | 5000 | 625 | 1.6 |

## STRATEGIES FOR USING THE DUTY CYCLE OUTPUT WITH MICROCONTROLLERS

Application notes outlining various strategies for using the duty cycle output with low cost microcontrollers are available from the factory.

## USING THE ADXL202E AS A DUAL-AXIS TILT SENSOR

One of the most popular applications of the ADXL202E is tilt measurement. An accelerometer uses the force of gravity as an input vector to determine orientation of an object in space.

An accelerometer is most sensitive to tilt when its sensitive axis is perpendicular to the force of gravity, i.e., parallel to the earth's surface. At this orientation its sensitivity to changes in tilt is highest. When the accelerometer is oriented on axis to gravity, i.e., near its +1 g or -1 g reading, the change in output acceleration per degree of tilt is negligible. When the accelerometer is perpendicular to gravity, its output will change nearly 17.5 m g per degree of tilt, but at 45 ° degrees it is changing only at 12.2 m g per degree and resolution declines. The following table illustrates the changes in the X and Y axes as the device is tilted ± 90 ° through gravity.

Figure 4. How the X and Y Axes Respond to Changes in Tilt

<!-- image -->

|  | X Output | X Output | Y Output ( g ) | Y Output ( g ) |
| - | - | - | - | - |
| X Axis Orientation to Horizon ( ° ) | X Output ( g ) | 𝚫 per Degree of Tilt (m g ) | Output ( g ) | 𝚫 per Degree of Tilt (m g ) |
| -90 | -1.000 | -0.2 | 0.000 | 17.5 |
| -75 | -0.966 | 4.4 | 0.259 | 16.9 |
| -60 | -0.866 | 8.6 | 0.500 | 15.2 |
| -45 | -0.707 | 12.2 | 0.707 | 12.4 |
| -30 | -0.500 | 15.0 | 0.866 | 8.9 |
| -15 | -0.259 | 16.8 | 0.966 | 4.7 |
| 0 | 0.000 | 17.5 | 1.000 | 0.2 |
| 15 | 0.259 | 16.9 | 0.966 | -4.4 |
| 30 | 0.500 | 15.2 | 0.866 | -8.6 |
| 45 | 0.707 | 12.4 | 0.707 | -12.2 |
| 60 | 0.866 | 8.9 | 0.500 | -15.0 |
| 75 | 0.966 | 4.7 | 0.259 | -16.8 |
| 90 | 1.000 | 0.2 | 0.000 | -17.5 |

## A DUAL AXIS TILT SENSOR: CONVERTING ACCELERATION TO TILT

When the accelerometer is oriented so both its X and Y axes are parallel to the earth's surface it can be used as a two axis tilt sensor with a roll and a pitch axis. Once the output signal from the accelerometer has been converted to an acceleration that varies between -1 g and +1 g, the output tilt in degrees is calculated as follows:

<!-- formula-not-decoded -->

Be sure to account for overranges. It is possible for the accelerometers to output a signal greater than ± 1 g due to vibration, shock or other accelerations.

## MEASURING 360 ° OF TILT

It is possible to measure a full 360 ° of orientation through gravity by using two accelerometers oriented perpendicular to one another (see Figure 5). When one sensor is reading a maximum change in output per degree, the other is at its minimum.

Figure 5. Using a Two-Axis Accelerometer to Measure 360 ° of Tilt

<!-- image -->

## USING THE ANALOG OUTPUT

The ADXL202E was specifically designed for use with its digital outputs, but has provisions to provide analog outputs as well.

## Duty Cycle Filtering

An analog output can be reconstructed by filtering the duty cycle output. This technique requires only passive components. The duty cycle period (T2) should be set to &lt;1 ms. An RC filter with a 3 dB point at least a factor of &gt;10 less than the duty cycle frequency is connected to the duty cycle output. The filter resistor should be no less than 100 k Ω to prevent loading of the output stage. The analog output signal will be ratiometric to the supply voltage. The advantage of this method is an output scale factor of approximately double the analog output. Its disadvantage is that the frequency response will be lower than when using the XFILT, YFILT output.

## XFILT, YFILT Output

The second method is to use the analog output present at the XFILT and YFILT pin. Unfortunately, these pins have a 32 k Ω output impedance and are not designed to drive a load directly. An op amp follower may be required to buffer this pin. The advantage of this method is that the full 5 kHz bandwidth of the accelerometer is available to the user. A capacitor still must be added at this point for filtering. The duty cycle converter should be kept running by using RSET &lt;10 M Ω . Note that the accelerometer offset and sensitivity are ratiometric to the supply voltage. The offset and sensitivity are nominally:

0 g Offset = VDD/2

ADXL202E Sensitivity = (60 mV × VS)/ g

## ADXL202E

## USING THE ADXL202E IN VERY LOW POWER APPLICATIONS

An application note outlining low power strategies for the ADXL202E is available. Some key points are presented here. It is possible to reduce the ADXL202E's average current from 0.6 mA to less than 20 µ A by using the following techniques:

1. Power Cycle the accelerometer.
2. Run the accelerometer at a Lower Voltage, (Down to 3 V).

## Power Cycling with an External A/D

Depending on the value of the XFILT capacitor, the ADXL202E is capable of turning on and giving a good reading in 1.6 ms. Most microcontroller based A/Ds can acquire a reading in another 25 µ s. Thus it is possible to turn on the ADXL202E and take a reading in &lt;2 ms. If we assume that a 20 Hz sample rate is sufficient, the total current required to take 20 samples is 2 ms × 20 samples/s × 0.6 mA = 24 µ A average current. Running the part at 3 V will reduce the supply current from 0.6 mA to 0.4 mA, bringing the average current down to 16 µ A.

The A/D should read the analog output of the ADXL202E at the XFILT and YFILT pins. A buffer amplifier is recommended, and may be required in any case to amplify the analog output to give enough resolution with an 8-bit to 10-bit converter.

## Power Cycling When Using the Digital Output

An alternative is to run the microcontroller at a higher clock rate and put it into shutdown between readings, allowing the use of the digital output. In this approach the ADXL202E should be set at its fastest sample rate (T2 = 0.5 ms), with a 500 Hz filter at XFILT and YFILT. The concept is to acquire a reading as quickly as possible and then shut down the ADXL202E and the microcontroller until the next sample is needed.

## CALIBRATING THE ADXL202E/ADXL210

The initial value of the offset and scale factor for the ADXL202E will require calibration for applications such as tilt measurement. The ADXL202E architecture has been designed so that these calibrations take place in the software of the microcontroller used to decode the duty cycle signal. Calibration factors can be stored in EEPROM or determined at turn-on and saved in dynamic memory.

For low g applications, the force of gravity is the most stable, accurate and convenient acceleration reference available. A reading of the 0 g point can be determined by orientating the device parallel to the earth's surface and then reading the output.

A more accurate calibration method is to make measurements at +1 g and -1 g . The sensitivity can be determined by the two measurements.

To calibrate, the accelerometer's measurement axis is pointed directly at the earth. The 1 g reading is saved and the sensor is turned 180 ° to measure -1 g . Using the two readings, the sensitivity is:

<!-- formula-not-decoded -->

For example, if the +1 g reading (A) is 55% duty cycle and the -1 g reading (B) is 32% duty cycle, then:

<!-- formula-not-decoded -->

These equations apply whether the output is analog or duty cycle.

Application notes outlining algorithms for calculating acceleration from duty cycle and automated calibration routines are available from the factory.

In either of the above approaches, the ADXL202E can be turned on and off directly using a digital port pin on the microcontroller to power the accelerometer without additional components.

## OUTLINE DIMENSIONS

Dimensions shown in inches and (mm).

## 8-Terminal Ceramic Leadless Chip Carrier (E-8)

<!-- image -->