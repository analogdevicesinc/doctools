<!-- lastmod 2015-01-26 -->
<!-- image -->

## FEATURES

Complete rate gyroscope on a single chip Z-axis (yaw rate) response High vibration rejection over wide frequency 2000 g powered shock survivability Ratiometric to referenced supply 5 V single-supply operation -40°C to +105°C operation Self-test on digital command Ultrasmall and light (&lt;0.15 cc, &lt;0.5 gram) Temperature sensor output RoHS compliant Qualified for automotive applications

## APPLICATIONS

Inertial measurement units Platform stabilization Robotics

## ±150°/Sec Yaw Rate Gyroscope

ADXRS623

## GENERAL DESCRIPTION

The ADXRS623 is a complete angular rate sensor (gyroscope) that uses the Analog Devices, Inc., surface-micromachining process to create a functionally complete and low cost angular rate sensor integrated with all required electronics on one chip. The manufacturing technique for this device is the same high volume BiMOS process used for high reliability automotive airbag accelerometers.

The output signal, RATEOUT (1B, 2A), is a voltage proportional to the angular rate about the axis that is normal to the top surface of the package. The output is ratiometric with respect to a provided reference supply. An external capacitor sets the bandwidth. Other external capacitors are required for operation.

A temperature output is provided for compensation techniques. Two digital self-test inputs electromechanically excite the sensor to test proper operation of both the sensor and the signal conditioning circuits. The ADXRS623 is available in a 7 mm × 7 mm × 3 mm ceramic ball grid array (CBGA) package.

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

08890-001

## ADXRS623

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| Applications....................................................................................... | 1 |
| General Description......................................................................... | 1 |
| Functional Block Diagram .............................................................. | 1 |
| Revision History ............................................................................... | 2 |
| Specifications..................................................................................... | 3 |
| Absolute Maximum Ratings............................................................ | 4 |
| Rate-Sensitive Axis....................................................................... | 4 |
| ESD Caution.................................................................................. | 4 |
| Pin Configuration and Function Descriptions............................. | 5 |
| Typical Performance Characteristics ............................................. | 6 |
| REVISION HISTORY |  |
| 11/10-Rev. 0 to Rev.A |  |
| Change to Features ........................................................................... | 1 |
| Change Operating Temperature Range, Table 2........................... Added Automotive Products Section........................................... | 4 11 |

3/10-Revision 0: Initial Version

| Theory of Operation .........................................................................9 |  |
| - | - |
| Setting Bandwidth.........................................................................9 |  |
| Temperature Output and Calibration.........................................9 |  |
| Calibrated Performance................................................................9 |  |
| ADXRS623 and Supply Ratiometricity ................................... | 10 |
| Null Adjustment......................................................................... | 10 |
| Self-Test Function ...................................................................... | 10 |
| Continuous Self-Test.................................................................. | 10 |
| Outline Dimensions....................................................................... | 11 |
| Ordering Guide .......................................................................... | 11 |

Automotive Products ................................................................. 11

## SPECIFICATIONS

All minimum and maximum specifications are guaranteed. Typical specifications are not guaranteed. T A = -40°C to +105°C, V S = AVCC = VDD = 5 V, V RATIO = AVCC , angular rate = 0°/sec, bandwidth = 80 Hz (C OUT = 0.01 µF), I OUT = 100 µA, ±1 g , unless otherwise noted.

## Table 1.

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| SENSITIVITY (RATIOMETRIC) 1 | Clockwise rotation is positive output |  |  |  |  |
| Measurement Range 2 | Full-scale range over specifications range | ±150 |  |  | °/sec |
| Initial and over Temperature |  | 11.25 | 12.5 | 13.75 | mV/°/sec |
| 3 |  |  |  |  |  |
| Temperature Drift |  |  | ±3 |  | % |
| Nonlinearity | Best fit straight line |  | 0.1 |  | %of FS |
| NULL (RATIOMETRIC) 1 |  |  |  |  |  |
| Null | -40°C to +105°C |  | 2.5 |  | V |
| Null Drift over Temperature | -40°C to +105°C |  |  | ±250 | mV |
| Linear Acceleration Effect | Any axis |  | 0.1 |  | °/sec/ g |
| NOISE PERFORMANCE |  |  |  |  |  |
| Rate Noise Density | T A = 25°C |  | 0.04 |  | °/sec/√Hz |
| FREQUENCY RESPONSE |  |  |  |  |  |
| Bandwidth 4 |  | 1 |  | 3000 | Hz |
| Sensor Resonant Frequency |  |  | 14.5 |  | kHz |
| SELF-TEST (RATIOMETRIC) 1 |  |  |  |  |  |
| ST1 RATEOUT Response | ST1 pin from Logic 0 to Logic 1 | -500 | -1000 |  | mV |
| ST2 RATEOUT Response | ST2 pin from Logic 0 to Logic 1 | 500 | 1000 |  | mV |
| Logic 1 Input Voltage |  |  |  |  | V |
|  |  | 0.8×V RATIO |  | 0.2×V RATIO | V |
| Logic 0 Input Voltage Input Impedance | To common |  | 50 |  | kΩ |
| TEMPERATURE SENSOR (RATIOMETRIC) 1 |  |  |  |  |  |
| V OUT at 25°C | Load = 100MΩ | 2.35 | 2.5 | 2.65 | V |
| Scale Factor 5 | At 25°C,V RATIO = 5V |  | 9.1 |  | mV/°C |
| Load toV S |  |  | 25 |  | kΩ |
| Load toCommon |  |  | 25 |  | kΩ |
| TURN-ONTIME | Power on to ±½°/sec of final |  |  | 50 | ms |
| OUTPUT DRIVE CAPABILITY |  |  |  |  |  |
| Current Drive | For rated specifications |  |  | 200 | µA |
| Capacitive Load Drive |  |  |  | 1000 | pF |
| POWER SUPPLY |  |  |  |  |  |
| Operating Voltage (V S ) |  | 4.75 | 5.00 | 5.25 | V |
| VRATIO Input |  | 3 |  | V S | V |
| Supply Current |  |  | 3.5 | 5.0 | mA |
| TEMPERATURE RANGE |  |  |  |  |  |
| Specified Performance |  | -40 |  | +105 | °C |

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| Acceleration (Any Axis, 0.5 ms) |  |
| Unpowered | 2000 g |
| Powered | 2000 g |
| V DD , AV CC | -0.3V to +6.0V |
| V RATIO | AV CC |
| Output Short-Circuit Duration (Any Pin to Common) | Indefinite |
| Operating Temperature Range | -55°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |

Stresses above those listed under the Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

Drops onto hard surfaces can cause shocks of &gt;2000 g and can exceed the absolute maximum rating of the device. Exercise care during handling to avoid damage.

## RATE-SENSITIVE AXIS

The ADXRS623 is a Z-axis, rate-sensing device (also called a yaw rate-sensing device). It produces a positive-going output voltage for clockwise rotation about the axis normal to the package top, that is, clockwise when looking down at the package lid.

Figure 2. RATEOUT Signal Increases with Clockwise Rotation

<!-- image -->

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 3. Pin Configuration

<!-- image -->

Table 3. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 6D, 7D | CP5 | HV Filter Capacitor (100 nF). |
| 6A, 7B | CP4 | Charge Pump Capacitor (22 nF). |
| 6C, 7C | CP3 | Charge Pump Capacitor (22 nF). |
| 5A, 5B | CP1 | Charge Pump Capacitor (22 nF). |
| 4A, 4B | CP2 | Charge Pump Capacitor (22 nF). |
| 3A, 3B | AV CC | Positive Analog Supply. |
| 1B, 2A | RATEOUT | Rate Signal Output. |
| 1C, 2C | SUMJ | Output Amplifier Summing Junction. |
| 1D, 2D | NC | No Connect. |
| 1E, 2E | V RATIO | Reference Supply for Ratiometric Output. |
| 1F, 2G | AGND | Analog Supply Return. |
| 3F, 3G | TEMP | Temperature Voltage Output. |
| 4F, 4G | ST2 | Self-Test for Sensor 2. |
| 5F, 5G | ST1 | Self-Test for Sensor 1. |
| 6G, 7F | PGND | Charge Pump Supply Return. |
| 6E, 7E | V DD | Positive Charge PumpSupply. |

## TYPICAL PERFORMANCE CHARACTERISTICS

N &gt; 1000 for all typical performance plots, unless otherwise noted.

<!-- image -->

Figure 4. Null Output at 25°C (V RATIO = 5 V)

<!-- image -->

Figure 5. Null Drift over Temperature (V RATIO = 5 V)

<!-- image -->

<!-- image -->

Figure 7. Sensitivity Drift over Temperature

Figure 8. ST1 Output Change at 25°C (V RATIO = 5 V)

<!-- image -->

Figure 9. ST2 Output Change at 25°C (V RATIO = 5 V)

<!-- image -->

<!-- image -->

<!-- image -->

Figure 11. Typical Self-Test Change over Temperature

<!-- image -->

Figure 12. Current Consumption at 25°C (V RATIO = 5 V)

<!-- image -->

Figure 13. V TEMP Output at 25°C (V RATIO = 5 V)

Figure 14. V TEMP Output over Temperature (V RATIO = 5 V)

<!-- image -->

Figure 15. g and g × g Sensitivity for a 50 g , 10 ms Pulse

<!-- image -->

## ADXRS623

<!-- image -->

Figure 16. Typical Response to 10 g Sinusoidal Vibration (Sensor Bandwidth = 2 kHz)

<!-- image -->

Figure 17. Typical High g (2500 g ) Shock Response (Sensor Bandwidth = 40 Hz)

<!-- image -->

Figure 18. Typical Root Allan Deviation at 25°C vs. Averaging Time

<!-- image -->

Figure 19. Typical Shift in 90 Sec Null Averages Accumulated over 140 Hours

Figure 20. Typical Shift in Short-Term Null (Bandwidth = 1 Hz)

<!-- image -->

Figure 21. Typical Noise Spectral Density (Bandwidth = 40 Hz)

<!-- image -->

## THEORY OF OPERATION

The ADXRS623 operates on the principle of a resonator gyroscope. Two polysilicon sensing structures each contain a dither frame that is electrostatically driven to resonance, producing the necessary velocity element to produce a Coriolis force while rotating. At two of the outer extremes of each frame, orthogonal to the dither motion, are movable fingers that are placed between fixed pickoff fingers to form a capacitive pickoff structure that senses Coriolis motion. The resulting signal is fed to a series of gain and demodulation stages that produce the electrical rate signal output. The dual-sensor design rejects external g forces and vibration. Fabricating the sensor with signal conditioning electronics preserves signal integrity in noisy environments.

The electrostatic resonator requires 18 V to 20 V for operation. Because only 5 V are typically available in most applications, a charge pump is included on chip. If an external 18 V to 20 V supply is available, the two capacitors on CP1 through CP4 can be omitted, and this supply can be connected to the CP5 pin (6D, 7D). Note that CP5 should not be grounded when power is applied to the ADXRS623. Although no damage occurs, under certain conditions, the charge pump may fail to start up after the ground is removed without first removing power from the ADXRS623.

## SETTING BANDWIDTH

External Capacitor C OUT is used in combination with the on-chip R OUT resistor to create a low-pass filter to limit the bandwidth of the ADXRS623 rate response. The -3 dB frequency set by R OUT and C OUT is

<!-- formula-not-decoded -->

and can be well controlled because R OUT is trimmed during manufacturing to be 180 kΩ ± 1%. Any external resistor applied between the RATEOUT pin (1B, 2A) and the SUMJ pin (1C, 2C) results in

<!-- formula-not-decoded -->

In general, an additional hardware or software filter is added to attenuate high frequency noise arising from demodulation spikes at the gyroscope's 14 kHz resonant frequency (the noise spikes at 14 kHz can be clearly seen in the power spectral density curve shown in Figure 21). Typically, the corner frequency of this additional filter is set to greater than 5× the required bandwidth to preserve good phase response.

Figure 22 shows the effect of adding a 250 Hz filter to the output of an ADXRS623 set to 40 Hz bandwidth (as shown in Figure 21). High frequency demodulation artifacts are attenuated by approximately 18 dB.

Figure 22. Noise Spectral Density with Additional 250 Hz Filter

<!-- image -->

## TEMPERATURE OUTPUT AND CALIBRATION

It is common practice to temperature-calibrate gyroscopes to improve their overall accuracy. The ADXRS623 has a temperature proportional voltage output that provides input to such a calibration method. The temperature sensor structure is shown in Figure 23. The temperature output is characteristically nonlinear, and any load resistance connected to the TEMP output results in decreasing the TEMP output and temperature coefficient. Therefore, buffering the output is recommended.

The voltage at the TEMP pin (3F, 3G) is nominally 2.5 V at 25°C and V RATIO = 5 V. The temperature coefficient is ~9 mV/°C at 25°C. Although the TEMP output is highly repeatable, it has only modest absolute accuracy.

Figure 23. ADXRS623 Temperature Sensor Structure

<!-- image -->

## CALIBRATED PERFORMANCE

Using a three-point calibration technique, it is possible to calibrate the null and sensitivity drift of the ADXRS623 to an overall accuracy of nearly 200°/hour. An overall accuracy of 40°/hour or better is possible using more points.

Limiting the bandwidth of the device reduces the flat-band noise during the calibration process, improving the measurement accuracy at each calibration point.

## ADXRS623 AND SUPPLY RATIOMETRICITY

The ADXRS623 RATEOUT and TEMP signals are ratiometric to the V RATIO voltage; that is, the null voltage, rate sensitivity, and temperature outputs are proportional to V RATIO . Thus, the ADXRS623 is most easily used with a supply-ratiometric ADC that results in self-cancellation of errors due to minor supply variations. There is some small error due to nonratiometric behavior. Typical ratiometricity error for null, sensitivity, selftest, and temperature output is outlined in Table 4.

Note that V RATIO must never be greater than AV CC .

Table 4. Ratiometricity Error for Various Parameters

| Parameter | V S =V RATIO = 4.85V | V S =V RATIO = 5.15V |
| - | - | - |
| ST1 |  |  |
| Mean | 0.3% | 0.09% |
| Sigma | 0.21% | 0.19% |
| ST2 |  |  |
| Mean | -0.15% | -0.2% |
| Sigma | 0.22% | 0.2% |
| Null |  |  |
| Mean | -0.3% | -0.05% |
| Sigma | 0.2% | 0.08% |
| Sensitivity |  |  |
| Mean | 0.003% | -0.25% |
| Sigma | 0.06% | 0.06% |
| V TEMP |  |  |
| Mean | -0.2% | -0.04% |
| Sigma | 0.05% | 0.06% |

## NULL ADJUSTMENT

The nominal 2.5 V null is for a symmetrical swing range at RATEOUT (1B, 2A). However, a nonsymmetrical output swing may be suitable in some applications. Null adjustment is possible by injecting a suitable current to SUMJ (1C, 2C). Note that supply disturbances may reflect some null instability. Digital supply noise should be avoided, particularly in this case.

## SELF-TEST FUNCTION

The ADXRS623 includes a self-test feature that actuates each of the sensing structures and associated electronics as if subjected to angular rate. It is activated by standard logic high levels applied to Input ST1 (5F, 5G), Input ST2 (4F, 4G), or both. ST1 causes the voltage at RATEOUT to change about -1.0 V, and ST2 causes an opposite change of +1.0 V. The self-test response follows the viscosity temperature dependence of the package atmosphere, approximately 0.25%/°C.

Activating both ST1 and ST2 simultaneously is not damaging. ST1 and ST2 are fairly closely matched (±5%), but actuating both simultaneously may result in a small apparent null bias shift proportional to the degree of self-test mismatch.

ST1 and ST2 are activated by applying a voltage of greater than 0.8 × V RATIO to the ST1 and ST2 pins. ST1 and ST2 are deactivated by applying a voltage of less than 0.2 × V RATIO to the ST1 and ST2 pins. The voltage applied to ST1 and ST2 must never be greater than AV CC .

## CONTINUOUS SELF-TEST

The one-chip integration of the ADXRS623 gives it higher reliability than is obtainable with any other high volume manufacturing method. In addition, it is manufactured under a mature BiMOS process with field-proven reliability. As an additional failure detection measure, a power-on self-test can be performed. However, some applications may warrant continuous self-test while sensing rate. Details about continuous self-test techniques are available in the AN-768 Application Note, Using the ADXRS150/ADXRS300 in Continuous Self-Test Mode , available at www.analog.com.

## OUTLINE DIMENSIONS

<!-- image -->

BALL DIAMETER

* BALL A1 IDENTIFIER IS GOLD PLATED AND CONNECTED TO THE D/A PAD INTERNALLY VIA HOLES.

Figure 24. 32-Lead Ceramic Ball Grid Array [CBGA]

(BG-32-3) Dimensions shown in millimeters

| Model 1, 2 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADXRS623BBGZ ADXRS623BBGZ-RL ADXRS623WBBGZ ADXRS623WBBGZ-RL EVAL-ADXRS623Z | -40°C to +105°C -40°C to +105°C -40°C to +105°C -40°C to +105°C | 32-Lead Ceramic Ball Grid Array (CBGA) 32-Lead Ceramic Ball Grid Array (CBGA) 32-Lead Ceramic Ball Grid Array (CBGA) 32-Lead Ceramic Ball Grid Array (CBGA) Evaluation Board | BG-32-3 BG-32-3 BG-32-3 BG-32-3 |

## ORDERING GUIDE

- 1  Z = RoHS Compliant Part.

2 W = Qualified for Automotive Applications.

## AUTOMOTIVE PRODUCTS

The ADXRS623W models are available with controlled manufacturing to support the quality and reliability requirements of automotive applications. Note that these automotive models may have specifications that differ from the commercial models; therefore, designers should review the Specifications section of this data sheet carefully. Only the automotive grade products shown are available for use in automotive applications. Contact your local Analog Devices account representative for specific product ordering information and to obtain the specific Automotive Reliability reports for these models.

10-26-2009-B

## ADXRS623

NOTES

<!-- image -->