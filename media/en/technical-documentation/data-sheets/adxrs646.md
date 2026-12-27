<!-- lastmod 2017-01-18 -->
<!-- image -->

Data Sheet

## FEATURES

12°/hr bias stability Z-axis (yaw rate) response 0.01°/√sec angle random walk High vibration rejection over wide frequency Measurement range extendable to a maximum of ±450°/sec 10,000 g powered shock survivability Ratiometric to referenced supply 6 V single-supply operation -40°C to +105°C operation Self-test on digital command Ultrasmall and light (&lt;0.15 cc, &lt;0.5 gram) Temperature sensor output Complete rate gyroscope on a single chip RoHS compliant

## APPLICATIONS

Industrial applications Severe mechanical environments Platform stabilization

## High Stability, Low Noise

## Vibration Rejecting Yaw Rate Gyroscope

[ADXRS646](http://www.analog.com/ADXRS646?doc=ADXRS646.pdf)

## GENERAL DESCRIPTION

The ADXRS646 is a high performance angular rate sensor (gyroscope) that offers excellent vibration immunity. Bias stability is a widely-recognized figure of merit for high performance gyroscopes, but in real-world applications, vibration sensitivity is often a more significant performance limitation and should be considered in gyroscope selection. The ADXRS646 offers superior vibration immunity and acceleration rejection as well as a low bias drift of 12°/hr (typical), enabling it to offer rate sensing in harsh environments where shock and vibration are present.

The ADXRS646 is manufactured using the Analog Devices, Inc., patented high volume BiMOS surface-micromachining process. An advanced, differential, quad sensor design provides the improved acceleration and vibration rejection. The output signal, RATEOUT, is a voltage proportional to angular rate about the axis normal to the top surface of the package. The measurement range is a minimum of ±250°/sec. The output is ratiometric with respect to a provided reference supply. Other external capacitors are required for operation.

A temperature output is provided for compensation techniques. Two digital self-test inputs electromechanically excite the sensor to test proper operation of both the sensor and the signal conditioning circuits.

The ADXRS646 is available in a 7 mm × 7 mm × 3 mm CBGA chip-scale package.

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

## [Document Feedback](https://form.analog.com/Form_Pages/feedback/documentfeedback.aspx?doc=ADXRS646.pdf&product=ADXRS646&rev=C)

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However ,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

## ADXRS646

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Absolute Maximum Ratings............................................................ 4 |
| Rate Sensitive Axis ....................................................................... 4 |
| ESD Caution.................................................................................. 4 |
| Pin Configuration and Function Descriptions............................. 5 |
| Typical Performance Characteristics ............................................. 6 |
| REVISION HISTORY |
| Changes to Initial Parameter, Table 1 ............................................ 3 |
| 1/2014-Rev. Ato Rev. B Changes to Table 1............................................................................ 3 Changes to Figure Captions, Typical Performance |
| Characteristics Section..................................................................... 6 |
| Replaced Figure 8 ............................................................................. 6 |
| Changes to Continuous Self-Test Section ................................... 10 |

Theory of Operation .........................................................................9

Setting Bandwidth  .........................................................................9

Temperature Output and Calibration  .........................................9

Supply Ratiometricity ................................................................ 10

Null Adjustment ......................................................................... 10

Self-Test Function ...................................................................... 10

Continuous Self-Test  .................................................................. 10

Modifying the Measurement Range ........................................ 10

Immunity to Vibration .............................................................. 11

Outline Dimensions ....................................................................... 12

Ordering Guide .......................................................................... 12

9/2012-Rev. 0 to Rev. A

Changes to Figure 1  ...........................................................................  1

Changes to Figure 9  ...........................................................................  6

9/2011-Revision 0: Initial Version

## SPECIFICATIONS

All minimum and maximum specifications are guaranteed. Typical specifications are not guaranteed.

TA = 25°C, VS = AVCC = VDD = 6 V, VRATIO = AVCC, angular rate = 0°/sec, bandwidth = 80 Hz (COUT = 0.01 µF), IOUT = 100 µA, ±1 g , unless otherwise noted.

Table 1.

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| SENSITIVITY 1 | Clockwise rotation is positive output |  |  |  |  |
| Measurement Range 2 | Full-scale range over specifications range | ±250 | ±300 |  | °/sec |
| Initial |  | 7.5 | 9 | 10.5 | mV/°/sec |
| Temperature Drift 3 |  |  | ±6.5 |  | % |
| Nonlinearity | Best fit straight line |  | 0.01 |  | %of FS |
| NULL 1 |  |  |  |  |  |
| Null | -40°C to +105°C | 2.7 | 3.0 | 3.3 | V |
| Temperature Drift 3 |  |  | ±3 |  | °/sec |
| Linear Acceleration Effect | Any axis |  | 0.015 |  | °/sec/ g |
| Vibration Rectification | 25 g rms, 50 Hz to 5 kHz |  | 0.0001 |  | °/sec/ g 2 |
| NOISE PERFORMANCE |  |  |  |  |  |
| Rate Noise Density | T A ≤ 25°C |  | 0.01 |  | °/sec/√Hz |
| Rate Noise Density | T A ≤ 105°C |  | 0.015 |  | °/sec/√Hz |
| Resolution Floor | T A = 25 ° C, 1 minute to 1 hour in-run |  | 12 |  | °/hr |
| FREQUENCY RESPONSE |  |  |  |  |  |
| Bandwidth 4 | ±3 dB user adjustable up to specification |  | 1000 |  | Hz |
| Sensor Resonant Frequency |  | 15.5 | 17.5 | 20 | kHz |
| SELF-TEST 1 |  |  |  |  |  |
| ST1 RATEOUT Response | ST1pin from Logic 0to Logic1 |  | -50 |  | °/sec |
| ST2 RATEOUT Response | ST2pin from Logic 0to Logic1 |  | 50 |  | °/sec |
| ST1 to ST2 Mismatch 5 |  | -5 | ±0.5 | +5 | % |
| Logic 1 Input Voltage | ST1 pin or ST2 pin | 4 |  |  | V |
| Logic 0 Input Voltage |  |  |  | 2 | V |
| Input Impedance | ST1 pin or ST2 pin tocommon | 40 | 50 | 100 | kΩ |
| TEMPERATURE SENSOR 1 |  |  |  |  |  |
| V OUT at 25°C | Load=10MΩ | 2.8 | 2.9 | 3.0 | V |
| Scale Factor 6 | 25°C,V RATIO = 6 V |  | 10 |  | mV/°C |
| Load toV S |  |  | 25 |  | kΩ |
| Load toCommon |  |  | 25 |  | kΩ |
| TURN-ONTIME 6 | Power on to ±0.5°/sec of final with CP5 = 100 nF |  |  | 50 | ms |
| OUTPUT DRIVE CAPABILITY |  |  |  |  |  |
| Current Drive | For rated specifications |  |  | 200 | µA |
| Capacitive Load Drive |  |  |  | 1000 | pF |
| POWER SUPPLY |  |  |  |  |  |
| Operating Voltage (V S ) |  | 5.75 | 6.00 | 6.25 | V |
| Quiescent Supply Current |  |  | 4 |  | mA |
| TEMPERATURE RANGE |  |  |  |  |  |
| Specified Performance |  | -40 |  | +105 | °C |

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| Acceleration (Any Axis, 0.5 ms) Unpowered | 10,000 g |
| Powered | 10,000 g |
| V DD , AV CC | -0.3V to +6.6V |
| V RATIO | AV CC |
| ST1, ST2 | AV CC |
| Output Short-Circuit Duration (Any Pin to Common) | Indefinite |
| Operating Temperature Range | -55°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

Drops onto hard surfaces can cause shocks of greater than 10,000 g and can exceed the absolute maximum rating of the device. Care should be exercised in handling to avoid damage.

## RATE SENSITIVE AXIS

This is a Z-axis rate-sensing device (also called a yaw ratesensing device). It produces a positive going output voltage for clockwise rotation about the axis normal to the package top, that is, clockwise when looking down at the package lid.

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
| 6D, 7D | CP5 | HV Filter Capacitor, 100nF (±5%). |
| 6A, 7B | CP4 | Charge Pump Capacitor, 22 nF (±5%). |
| 6C, 7C | CP3 | Charge Pump Capacitor, 22 nF (±5%). |
| 5A, 5B | CP1 | Charge Pump Capacitor, 22 nF (±5%). |
| 4A, 4B | CP2 | Charge Pump Capacitor, 22 nF (±5%). |
| 3A, 3B | AV CC | Positive Analog Supply. |
| 1B, 2A | RATEOUT | Rate Signal Output. |
| 1C, 2C | SUMJ | Output AmpSumming Junction. |
| 1D, 2D | DNC | Do Not Connect to this Pin. |
| 1E, 2E | V RATIO | Reference Supply for Ratiometric Output. |
| 1F, 2G | AGND | Analog Supply Return. |
| 3F, 3G | TEMP | Temperature Voltage Output. |
| 4F, 4G | ST2 | Self-Test for Sensor 2. |
| 5F, 5G | ST1 | Self-Test for Sensor 1. |
| 6G, 7F | PGND | Charge Pump Supply Return. |
| 6E, 7E | V DD | Positive Charge Pump Supply. |

## TYPICAL PERFORMANCE CHARACTERISTICS

N &gt; 1000 for all typical performance plots, unless otherwise noted.

<!-- image -->

Figure 4. Null Bias at 25°C

<!-- image -->

Figure 5. Null Drift over Temperature

<!-- image -->

Figure 6. Null Output over Temperature, 16 Parts in Sockets

<!-- image -->

Figure 7. Sensitivity at 25°C

Figure 8. Sensitivity over Temperature, 16 Parts in Sockets

<!-- image -->

Figure 9. Typical Root Allan Deviation at 25°C vs. Averaging Time

<!-- image -->

<!-- image -->

Figure 11. ST1 Output Change vs. Temperature, 16 Parts in Sockets

<!-- image -->

Figure 12. Self-Test Mismatch at 25°C

Figure 14. ST2 Output Change vs. Temperature, 16 Parts in Sockets

<!-- image -->

Figure 15. ADXRS646 Frequency Response with a 2.2 kHz Output Filter

<!-- image -->

<!-- image -->

Figure 16. VTEMP Output at 25°C

Figure 17. VTEMP Output vs. Temperature

<!-- image -->

Figure 18. Current Consumption at 25°C

<!-- image -->

## THEORY OF OPERATION

The ADXRS646 operates on the principle of a resonator gyroscope. Figure 19 shows a simplified version of one of four polysilicon sensing structures. Each sensing structure contains a dither frame that is electrostatically driven to resonance. This produces the necessary velocity element to produce a Coriolis force when experiencing angular rate. The ADXRS646 is designed to sense a Z-axis (yaw) angular rate.

When the sensing structure is exposed to angular rate, the resulting Coriolis force couples into an outer sense frame, which contains movable fingers that are placed between fixed pickoff fingers. This forms a capacitive pickoff structure that senses Coriolis motion. The resulting signal is fed to a series of gain and demodulation stages that produce the electrical rate signal output. The quad sensor design rejects linear and angular acceleration, including external g -forces, shock, and vibration. The rejection is achieved by mechanically coupling the four sensing structures such that external g -forces appear as common-mode signals that can be removed by the fully differential architecture implemented in the ADXRS646.

<!-- image -->

09771-015

Figure 19. Simplified Gyroscope Sensing Structure-One Corner

The electrostatic resonator requires 21 V for operation. Because only 6 V are typically available in most applications, a charge pump is included on chip. If an external 21 V supply is available, the two capacitors on CP1 to CP4 can be omitted, and this supply can be connected to CP5 (Pin 6D, Pin 7D). CP5 should not be grounded when power is applied to the ADXRS646. No damage occurs, but under certain conditions, the charge pump may fail to start up after the ground is removed without first removing power from the ADXRS646.

## SETTING BANDWIDTH

The combination of an external capacitor (COUT) and the on-chip resistor (ROUT) creates a low-pass filter that limits the bandwidth of the ADXRS646 rate response. The -3 dB frequency set by ROUT and COUT is

<!-- formula-not-decoded -->

and can be well controlled because ROUT is trimmed during manufacturing to 180 kΩ ± 1%. Any external resistor applied between the RATEOUT pin (1B, 2A) and SUMJ pin (1C, 2C) results in

<!-- formula-not-decoded -->

An additional external filter is often added (in either hardware or software) to attenuate high frequency noise arising from demodulation spikes at the 18 kHz resonant frequency of the gyroscope. An RC output filter consisting of a 3.3 kΩ series resistor and 22 nF shunt capacitor (2.2 kHz pole) is recommended.

## TEMPERATURE OUTPUT AND CALIBRATION

It is common practice to temperature-calibrate gyroscopes to improve their overall accuracy. The ADXRS646 has a temperaturedependent voltage output that provides input to such a calibration method. The temperature sensor structure is shown in Figure 20. The temperature output is characteristically nonlinear, and any load resistance connected to the TEMP output results in decreasing the TEMP output and its temperature coefficient. Therefore, buffering the output is recommended.

The voltage at TEMP (3F, 3G) is nominally 2.9 V at 25°C, and VRATIO = 6 V . The temperature coefficient is 10 mV/°C (typical) at 25°C; the output response over the full temperature range is shown in Figure 17. Although the TEMP output is highly repeatable, it has only modest absolute accuracy.

Figure 20. Temperature Sensor Structure

<!-- image -->

## SUPPLY RATIOMETRICITY

The null output voltage (RATEOUT), sensitivity, self-test responses (ST1 and ST2), and temperature output (TEMP) of the ADXRS646 are ratiometric to VRATIO. Therefore, using the ADXRS646 with a supply-ratiometric ADC results in selfcancellation of errors resulting from minor supply variations. There remains a small, usually negligible, error due to nonratiometric behavior. Note that, to guarantee full measurement range, VRATIO should not be greater than AVCC.

## NULL ADJUSTMENT

The nominal 3.0 V null output voltage is true for a symmetrical swing range at RATEOUT (1B, 2A). However, an asymmetric output swing may be suitable in some applications. Null adjustment is possible by injecting a suitable current to SUMJ (1C, 2C). Note that supply disturbances may cause some null instability. Digital supply noise should be avoided, particularly in this case.

## SELF-TEST FUNCTION

The ADXRS646 includes a self-test feature that actuates each of the sensing structures and associated electronics in the same manner as if the gyroscope were subjected to angular rate.

Self-test is activated by applying the standard logic high level ST1 pin (5F, 5G), the ST2 pin (4F, 4G), or both. Applying a logic high to Pin ST1 causes the voltage at RATEOUT to change by -450 mV (typical), and applying a logic high to Pin ST2 causes an opposite change of +450 mV (typical). The voltage applied to the ST1 and ST2 pins must never be greater than AVCC. The self-test response follows the temperature dependence of the viscosity of the package atmosphere, approximately 0.25%/°C.

Activating both ST1 and ST2 simultaneously is not damaging. The output responses generated by ST1 and ST2 are closely matched (±2%), but actuating both simultaneously may result in a small apparent null bias shift proportional to the degree of self-test mismatch.

## CONTINUOUS SELF-TEST

The on-chip integration of the ADXRS646, as well as the mature process with which it is manufactured, have provided the gyroscope with field-proven reliability.

As an additional failure detection measure, self-test can be performed at power-up or occasionally during operation. However, some applications may require continuous self-test while sensing rotation rate.

## MODIFYING THE MEASUREMENT RANGE

The ADXRS646 scale factor can be reduced to extend the measurement range to as much as ±450°/sec by adding a single 225 kΩ resistor between RATEOUT and SUMJ. If an external resistor is added between RATEOUT and SUMJ, COUT must be proportionally increased to maintain correct bandwidth.

## IMMUNITY TO VIBRATION

Gyroscopes are designed to respond only to rotation. However, all gyroscopes respond to linear motion as well, to varying degrees. While bias stability is often used as the primary figure of merit for evaluating high performance gyroscopes, many additional error sources are present in real-world applications. Especially in applications that require motion sensors, vibration and acceleration are present, and the resulting errors often overwhelm bias drift.

Its differential, quad-sensor design makes the ADXRS646 inherently resistant to vibration, without the need for compensation. The excellent vibration immunity of the ADXRS646 is demonstrated in Figure 21 and Figure 22. Figure 21 shows the ADXRS646 output response with and without random 15 g rms vibration applied at 20 Hz to 2 kHz. Performance is similar regardless of the direction of input vibration.

Figure 21. ADXRS646 Output Response With and Without Random Vibration (15 g RMS, 20 Hz to 2 kHz); Gyroscope Bandwidth Set to 1600 Hz

<!-- image -->

To further improve immunity to vibration and acceleration, some g -sensitivity compensation can be performed using an accelerometer. This technique is most successful when the response to vibration is constant regardless of vibration frequency. Figure 22 demonstrates the ADXRS646 dc bias response to a 5 g sinusoidal vibration over the 20 Hz to 5 kHz range. This figure shows that there are no sensitive frequencies present and that vibration rectification is vanishingly small. Accordingly, g -sensitivity compensation using an accelerometer is possible where needed, but the inherent device performance is sufficient for many applications.

Figure 22. ADXRS646 Sine Vibration Output Response (5 g , 20 Hz to 5 kHz); Gyroscope Bandwidth Set to 1600 Hz

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

* BALL A1 IDENTIFIER IS GOLD PLATED AND CONNECTED TO THE D/A PAD INTERNALLY VIA HOLES.

Figure 23. 32-Lead Ceramic Ball Grid Array [CBGA] (BG-32-3)

Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADXRS646BBGZ | -40°C to +105°C | 32-Lead Ceramic Ball Grid Array [CBGA] 32-Lead Ceramic Ball Grid Array [CBGA] | BG-32-3 |
| ADXRS646BBGZ-RL | -40°C to +105°C |  | BG-32-3 |
| EVAL-ADXRS646Z |  | Evaluation Board |  |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

<!-- image -->

07-11-2012-B