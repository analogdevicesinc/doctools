<!-- lastmod 2015-01-26 -->
<!-- image -->

Data Sheet

## FEATURES

High vibration rejection over wide frequency Ultrafast startup: 3 ms Measurement range extendable to ±50,000°/sec 10,000 g powered shock survivability Ratiometric to referenced supply 5 V single-supply operation Z-axis (yaw rate) response -40°C to +105°C operation Self-test on digital command Ultrasmall and light (&lt;0.15 cc, &lt;0.5 gram) Temperature sensor output RoHS compliant

## APPLICATIONS

Sports equipment Industrial applications Platform stabilization High speed tachometry

## Fast Starting, ±20,000°/sec Vibration Rejecting Rate Gyro

[ADXRS649](http://www.analog.com/ADXRS649)

## GENERAL DESCRIPTION

The ADXRS649 is a complete angular rate sensor (gyroscope) that uses the Analog Devices, Inc., patented high volume BiMOS surface-micromachining process to make a complete gyro on one chip. An advanced, differential, quad sensor design rejects the influence of linear acceleration, enabling the ADXRS649 to offer rate sensing in harsh environments where shock and vibration are present.

The output signal, RATEOUT (B1, A2), is a voltage proportional to the angular rate about the axis normal to the top surface of the package. The output is ratiometric with respect to a provided reference supply. An external capacitor is used to set the bandwidth. The measurement range is extendable to ±50,000°/sec by adding an external resistor.

Low power consumption (3.5 mA) enables very low power consumption, and ultrafast startup (3 ms) allows for quick power cycling of the gyro. At 10 samples per second, a pair of CR2032 coin cells can power the ADXRS649 for three months.

A temperature output is provided for compensation techniques. Two digital self-test inputs electromechanically excite the sensor to test proper operation of both the sensor and the signal conditioning circuits. The ADXRS649 is available in a 7 mm × 7 mm × 3 mm CBGA chip scale package.

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

## [Document Feedback](https://form.analog.com/Form_Pages/feedback/documentfeedback.aspx?doc=ADXRS649.pdf&page=%201&product=ADXRS649&rev=B)

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However ,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No lic ense is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

## ADXRS649

| TABLE OF CONTENTS |
| - |
| Features .............................................................................................. 1 |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Absolute Maximum Ratings............................................................ 4 |
| Rate Sensitive Axis ....................................................................... 4 |
| ESD Caution.................................................................................. 4 |
| Pin Configuration and Function Descriptions............................. 5 |
| REVISION HISTORY 10/12-Rev. Ato Rev. B |
| Changes to Figure 1.......................................................................... 1 Changed Sensor Resonant Frequency Minimum Parameter from 16 kHz to 15.5 kHz ................................................................. 1 Changed Sensor Resonant Frequency Typical Parameter from 18 kHz to 17.5 kHz........................................................................... 3 |
| 3/11-Rev. 0 to Rev.A |
| Changes to Ordering Guide.......................................................... 11 |
| 12/10-Revision 0: Initial Version |

| Typical Performance Characteristics ..............................................6 |
| - |
| Theory of Operation .........................................................................9 |
| Setting the Bandwidth ..................................................................9 |
| Temperature Output and Calibration...................................... 10 |
| Modifying the Measurement Range ........................................ 10 |
| Null Bias Adjustment................................................................. 10 |
| Self-Test Function ...................................................................... 10 |
| Continuous Self-Test.................................................................. 10 |
| Outline Dimensions....................................................................... 11 |
| Ordering Guide .......................................................................... 11 |

## SPECIFICATIONS

All minimum and maximum specifications are guaranteed. Typical specifications are not guaranteed.

TA = -40°C to +105°C, V S = AV CC = V DD = V RATIO = 5 V, angular rate = 0°/sec, bandwidth = 80 Hz (C OUT = 0.01 µF), I OUT = 100 µA, ±1 g , unless otherwise noted.

Table 1.

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| SENSITIVITY 1 | Clockwise rotation is positive output |  |  |  |  |
| Measurement Range 2 | Full-scale range over specifications range |  | ±20,000 |  | °/sec |
| Initial and over Temperature | -40°C to +105°C | 0.08 | 0.1 | 0.12 | mV/°/sec |
| Drift 3 |  |  | ±2 |  | % |
| Temperature Nonlinearity | Best fit straight line |  | 0.1 |  | %of FS |
| NULL BIAS 1 |  |  |  |  |  |
| Null Bias | -40°C to +105°C | 2.4 | 2.5 | 2.6 | V |
| Linear Acceleration Effect | Any axis |  | 0.1 |  | °/sec/ g |
| Vibration Rectification | 40 g rms, 50 Hz to 27 kHz |  | 0.0006 |  | °/sec/ g 2 |
| NOISE PERFORMANCE |  |  |  |  |  |
| Rate Noise Density | T A = 25°C |  | 0.25 |  | °/sec/√Hz |
|  | T A = 105°C |  | 0.4 |  | °/sec/√Hz |
| Resolution Floor | T A = 25°C, 1 minute to 1 hour in-run |  | 200 |  | °/hr |
| FREQUENCY RESPONSE |  |  |  |  |  |
| Bandwidth 4 | ±3 dB user adjustable up to specification |  | 2000 |  | Hz |
| Sensor Resonant Frequency |  | 15.5 | 17.5 | 20 | kHz |
| SELF-TEST 1 |  |  |  |  |  |
| ST1 RATEOUT Response | ST1pin from Logic 0to Logic1 |  | -1300 |  | °/sec |
| ST2 RATEOUT Response | ST2pin from Logic 0to Logic1 |  | 1300 |  | °/sec |
| ST1 to ST2 Mismatch 5 |  |  | ±2 |  | % |
| Logic 1 Input Voltage |  | 3.3 |  |  | V |
| Logic 0 Input Voltage |  |  |  | 1.7 | V |
| Input Impedance | To common | 40 | 50 | 100 | kΩ |
| TEMPERATURE SENSOR 1 |  |  |  |  |  |
| V OUT at 25°C | Load=10MΩ | 2.3 | 2.4 | 2.5 | V |
| Scale Factor 6 | T A = 25°C,V RATIO = 5V |  | 9 |  | mV/°C |
| Load toV S |  |  | 25 |  | kΩ |
| Load toCommon |  |  | 25 |  | kΩ |
| TURN-ONTIME 7 |  |  |  |  |  |
|  | Power on to ±90% of final output, CP5 = 2.2 |  | 3 |  | ms |
| OUTPUT DRIVE CAPABILITY |  |  |  |  |  |
| Current Drive | For rated specifications |  |  | 200 | µA |
| Capacitive Load Drive |  |  |  | 1000 | pF |
| POWER SUPPLY |  |  |  |  |  |
| Operating Voltage (V S ) |  | 4.75 | 5.00 | 5.25 | V |
| Quiescent Supply Current |  |  | 3.5 |  | mA |
| TEMPERATURE RANGE |  |  |  |  |  |
| Specified Performance |  | -40 |  | +105 | °C |

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| Acceleration (Any Axis, 0.5 ms) Unpowered | 10,000 g |
| Powered | 10,000 g |
| V DD , AV CC | -0.3V to +6.0V |
| V RATIO | AV CC |
| ST1, ST2 | AV CC |
| Output Short-Circuit Duration (AnyPintoCommon) | Indefinite |
| Operating Temperature Range | -55°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |

Stresses above those listed under the Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

Drops onto hard surfaces can cause shocks of greater than 10,000 g and can exceed the absolute maximum rating of the device. Care should be exercised in handling to avoid damage.

## RATE SENSITIVE AXIS

The ADXRS649 is a z-axis rate-sensing device (also called a yaw rate-sensing device). It produces a positive going output voltage for clockwise rotation about the axis normal to the package top, that is, clockwise when looking down at the package lid.

Figure 2. RATEOUT Signal Increases with Clockwise Rotation

<!-- image -->

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

Figure 3. Pin Configuration

Table 3. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| D6, D7 | CP5 | HighVoltage Filter Capacitor, 2.2 nF. |
| A6, B7 | CP4 | Charge Pump Capacitor, 22 nF. |
| C6, C7 | CP3 | Charge Pump Capacitor, 22 nF. |
| A5, B5 | CP1 | Charge Pump Capacitor, 22 nF. |
| A4, B4 | CP2 | Charge Pump Capacitor, 22 nF. |
| A3, B3 | AV CC | Positive Analog Supply. |
| B1, A2 | RATEOUT | Rate Signal Output. |
| C1, C2 | SUMJ | Output Amplifier Summing Junction. |
| D1, D2 | NC | Do not connect to these pins. |
| E1, E2 | V RATIO | Reference Supply for Ratiometric Output. |
| F1, G2 | AGND | Analog Supply Return. |
| F3, G3 | TEMP | Temperature Voltage Output. |
| F4, G4 | ST2 | Self-Test for Sensor 2. |
| F5, G5 | ST1 | Self-Test for Sensor 1. |
| G6, F7 | PGND | Charge Pump Supply Return. |
| E6, E7 | V DD | Positive Charge PumpSupply. |

## TYPICAL PERFORMANCE CHARACTERISTICS

N &gt; 1000 for all histograms, unless otherwise noted.

Figure 6. Typical Root Allan Deviation at 25°C vs. Averaging Time

<!-- image -->

Figure 9. ST1 Output Change at 25°C (V RATIO = 5 V)

<!-- image -->

Figure 10. ST2 Output Change at 25°C (V RATIO = 5 V)

<!-- image -->

09573-011

<!-- image -->

Figure 11. Self-Test Mismatch at 25°C (V RATIO = 5 V)

Figure 12. Current Consumption at 25°C (V RATIO = 5 V)

<!-- image -->

Figure 13. V TEMP Output at 25°C (V RATIO = 5 V)

<!-- image -->

09573-014

Figure 14. V TEMP Output over Temperature, 256 Parts (V RATIO = 5 V)

<!-- image -->

Figure 15. Typical Response to 25 g RMS Random Vibration, 50 Hz to 5 kHz (Sensor Bandwidth = 1 kHz)

<!-- image -->

Figure 16. Typical Response to 10 g RMS Sinusoidal Vibration (Sensor Bandwidth = 1 kHz)

<!-- image -->

09573-017

Figure 17. Typical Nonlinearity (Four Typical Devices)

<!-- image -->

## THEORY OF OPERATION

The ADXRS649 operates on the principle of a resonator gyro. Figure 18 shows a simplified version of one of four polysilicon sensing structures. Each sensing structure contains a dither frame that is electrostatically driven to resonance. This produces the necessary velocity element to produce a Coriolis force when experiencing angular rate. The ADXRS649 is designed to sense a z-axis (yaw) angular rate.

When the sensing structure is exposed to angular rate, the resulting Coriolis force couples into an outer sense frame, which contains movable fingers that are placed between fixed pickoff fingers. This forms a capacitive pickoff structure that senses Coriolis motion. The resulting signal is fed to a series of gain and demodulation stages that produce the electrical rate signal output. The quad sensor design rejects linear and angular acceleration, including external g -forces and vibration. This is achieved by mechanically coupling the four sensing structures such that external g -forces appear as common-mode signals that can be removed by the fully differential architecture implemented in the ADXRS649.

The electrostatic resonator requires 13 V to 15 V for operation. Because only 5 V are typically available in most applications, a charge pump is included on chip. If an external 13 V to 15 V supply is available, the two capacitors on CP1 to CP4 can be omitted, and this supply can be connected to CP5 (Pin D6, Pin D7). CP5 should not be grounded when power is applied to the ADXRS649. No damage occurs, but under certain conditions, the charge pump may fail to start up after the ground is removed without first removing power from the ADXRS649.

## SETTING THE BANDWIDTH

External Capacitor C OUT is used in combination with the onchip R OUT resistor to create a low-pass filter to limit the bandwidth of the ADXRS649 rate response. The -3 dB frequency set by ROUT and C OUT is

<!-- formula-not-decoded -->

f OUT can be well controlled because R OUT has been trimmed during manufacturing to be 180 kΩ ± 1%. Any external resistor applied between the RATEOUT pin (B1, A2) and the SUMJ pin (C1, C2) results in

<!-- formula-not-decoded -->

In general, an additional filter (in either hardware or software) is added to attenuate high frequency noise arising from demodulation spikes at the 18 kHz resonant frequency of the gyro. An RC output filter consisting of a 3.3 kΩ series resistor and 22 nF shunt capacitor (2.2 kHz pole) is recommended.

<!-- image -->

09573-018

Figure 18. Simplified Gyro Sensing Structure-One Corner

## TEMPERATURE OUTPUT AND CALIBRATION

It is common practice to temperature-calibrate gyros to improve their overall accuracy. The ADXRS649 has a temperature proportional voltage output that provides input to such a calibration method. The temperature sensor structure is shown in Figure 19. The temperature output is characteristically nonlinear, and any load resistance connected to the TEMP output results in decreasing the TEMP output and its temperature coefficient. Therefore, buffering the output is recommended.

The voltage at TEMP (F3, G3) is nominally 2.5 V at 25°C, and VRATIO = 5 V. The temperature coefficient is ~9 mV/°C at 25°C. Although the TEMP output is highly repeatable, it has only modest absolute accuracy.

Figure 19. Temperature Sensor Structure

<!-- image -->

## MODIFYING THE MEASUREMENT RANGE

The ADXRS649 scale factor can be reduced to extend the measurement range to as much as ±50,000°/sec by adding a single 120 kΩ resistor between the RATEOUT and SUMJ pins. If an external resistor is added between RATEOUT and SUMJ, COUT must be proportionally increased to maintain correct bandwidth.

## NULL BIAS ADJUSTMENT

The nominal 2.5 V null bias is for a symmetrical swing range at RATEOUT (B1, A2). However, a nonsymmetric output swing may be suitable in some applications. Null bias adjustment is possible by injecting a suitable current to SUMJ (C1, C2). Note that supply disturbances may reflect some null bias instability. Digital supply noise should be avoided, particularly in this case.

## SELF-TEST FUNCTION

The ADXRS649 includes a self-test feature that actuates each of the sensing structures and associated electronics in the same manner, as if subjected to angular rate. The self-test is activated by standard logic high levels applied to Input ST1 (F5, G5), Input ST2 (F4, G4), or both. ST1 causes the voltage at RATEOUT to change by approximately -0.15 V, and ST2 causes an opposite change of +0.15 V . The self-test response follows the viscosity temperature dependence of the package atmosphere, approximately 0.25%/°C.

Activating ST1 and ST2 simultaneously does not damage the part. ST1 and ST2 are fairly closely matched (±2%), but actuating both simultaneously may result in a small apparent null bias shift proportional to the degree of self-test mismatch.

ST1 and ST2 are activated by applying a voltage equal to V RATIO to the ST1 pin and the ST2 pin. The voltage applied to ST1 and ST2 must never be greater than AV CC .

## CONTINUOUS SELF-TEST

The on-chip integration of the ADXRS649 gives it higher reliability than is obtainable with any other high volume manufacturing method. In addition, it is manufactured under a mature BiMOS process that has field-proven reliability. As an additional failure detection measure, a power-on self-test can be performed. However, some applications may warrant continuous self-test while sensing rate. Information about continuous self-test techniques is also available in the AN-768 Application Note, Using the ADXRS150/ADXRS300 in Continuous Self-Test Mode .

## OUTLINE DIMENSIONS

<!-- image -->

Figure 20. 32-Lead Ceramic Ball Grid Array [CBGA]

(BG-32-3) Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADXRS649BBGZ-RL ADXRS649BBGZ EVAL-ADXRS649Z | -40°C to +105°C | 32-Lead Ceramic Ball Grid Array [CBGA] 32-Lead Ceramic Ball Grid Array [CBGA] | BG-32-3 |
|  | -40°C to +105°C |  | BG-32-3 |
|  |  | Evaluation Board |  |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

10-26-2009-B

ADXRS649

NOTES

<!-- image -->

Data Sheet