<!-- lastmod 2018-07-23 -->
<!-- image -->

## FEATURES

High performance accelerometer ±70 g , ±250 g , and ±500 g wideband ranges available 22 kHz resonant frequency structure High linearity: 0.2% of full scale Low noise: 4 m g /√Hz Sensitive axis in the plane of the chip Frequency response down to dc Full differential signal processing High resistance to EMI/RFI Complete electromechanical self-test Output ratiometric to supply Velocity preservation during acceleration input overload Low power consumption: 2.5 mA typical 8-terminal, hermetic ceramic, LCC package

## APPLICATIONS

Vibration monitoring Shock detection Sports diagnostic equipment Medical instrumentation Industrial monitoring

## GENERAL DESCRIPTION

The ADXL001 is a major advance over previous generations of accelerometers providing high performance and wide bandwidth. This part is ideal for industrial, medical, and military applications where wide bandwidth, small size, low power, and robust performance are essential.

## High Performance, Wide Bandwidth Accelerometer

## ADXL001

Using the Analog Devices, Inc. proprietary fifth-generation i MEMs® process enables the ADXL001 to provide the desired dynamic range that extends from ±70 g to ±500 g in combination with 22 kHz of bandwidth. The accelerometer output channel passes through a wide bandwidth differential-to-singleended converter, which allows access to the full mechanical performance of the sensor.

<!-- image -->

<!-- image -->

The part can operate on voltage supplies from 3.3 V to 5 V . The ADXL001 also has a self-test (ST) pin that can be asserted to verify the full electromechanical signal chain for the accelerometer channel. The ADXL001 is available in the industry-standard 8-terminal LCC and is rated to work over the extended industrial temperature range (-40°C to +125°C). Figure 1. Sensor Frequency Response FUNCTIONAL BLOCK DIAGRAM OBSOLETE

Figure 2.

Rev. A Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However ,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

## ADXL001

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Specifications for 3.3 VOperation............................................. 3 |
| Specifications for 5 VOperation................................................ 4 |
| Recommended Soldering Profile ............................................... 5 |
| Absolute Maximum Ratings............................................................ 6 |
| ESD Caution.................................................................................. 6 |
| Pin Configuration and Function Descriptions............................. 7 |
| Typical Performance Characteristics ............................................. 8 |
| Theory of Operation ...................................................................... 11 |

## REVISION HISTORY

## 2/10-Rev. 0 to Rev. A

Added -250 and -500 models ............................................  Universal

Changes to Table 1  ............................................................................ 3

Changes to Table 2  ............................................................................ 4

Added Figure 9 through Figure 18 ................................................. 8

Changes to Ordering Guide .......................................................... 14

1/09-Revision 0: Initial Version

OBSOLETE

| Design Principles........................................................................ | 11 |
| - | - |
| Mechanical Sensor ..................................................................... | 11 |
| Applications Information.............................................................. | 12 |
| Application Circuit..................................................................... | 12 |
| Self-Test ....................................................................................... | 12 |
| Acceleration Sensitive Axis....................................................... | 12 |
| Operating Voltages Other Than 5 V........................................ | 12 |
| Layout, Grounding, and Bypassing Considerations.................. | 13 |
| Clock Frequency Supply Response.......................................... | 13 |
| Power Supply Decoupling......................................................... | 13 |
| Electromagnetic Interference ................................................... | 13 |
| Outline Dimensions....................................................................... | 14 |
| Ordering Guide .......................................................................... | 14 |

## SPECIFICATIONS SPECIFICATIONS FOR 3.3 V OPERATION

TA = -40°C to +125°C, VS = 3.3 V ± 5% dc, acceleration = 0 g , unless otherwise noted.

Table 1.

|  |  | ADXL001-70 | ADXL001-70 | ADXL001-70 | ADXL001-250 | ADXL001-250 | ADXL001-250 | ADXL001-500 | ADXL001-500 | ADXL001-500 |  |
| - | - | - | - | - | - | - | - | - | - | - | - |
| Parameter | Conditions | Min | Typ | Max | Min | Typ | Max | Min | Typ | Max | Unit |
| SENSOR |  |  |  |  |  |  |  |  |  |  |  |
| Nonlinearity Cross-Axis Sensitivity | Includes package alignment |  | 0.2 2 | 2 |  | 0.2 2 | 2 |  | 0.2 2 | 2 | % % |
| Resonant Frequency Quality Factor | OBSOLETE |  | 22 |  |  | 22 |  |  | 22 |  | kHz |
| SENSITIVITY Full-Scale Range |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | 2.5 |  |  | 2.5 |  |  | 2.5 |  |  |
|  | I OUT ≤ ±100 µA | -70 |  | +70 | -250 |  | +250 | -500 |  | +500 | g |
| Sensitivity | 100 Hz |  | 16.0 |  |  | 4.4 |  |  | 2.2 |  | mV/ g |
| OFFSET | Ratiometric |  |  |  |  |  |  | 1.35 | 1.65 |  | V |
| Zero- g Output |  | 1.35 | 1.65 | 1.95 | 1.35 | 1.65 | 1.95 |  |  | 1.95 |  |
| NOISE Noise | 10 Hz to 400 Hz |  | 85 |  |  | 95 |  |  | 105 |  | m g rms |
| Noise Density | 10 Hz to 400 Hz |  | 3.3 |  |  | 3.65 |  |  | 4.25 |  | m g /√Hz kHz |
| FREQUENCY RESPONSE -3 dB Frequency -3 dB Frequency |  |  | 32 2 |  |  | 32 2 |  |  | 32 |  |  |
| Drift Over Temperature |  |  |  |  |  |  |  |  | 2 |  | % |
| SELF-TEST Output Voltage Change Logic Input High | To ground | 2.1 30 | 400 | 0.66 | 2.1 | 125 50 | 0.66 | 2.1 | 62 | 0.66 | mV V V |
| Logic Input Low Input Resistance OUTPUT AMPLIFIER |  | 0.2 | 50 | V - | 0.2 |  | V S - 0.2 | 30 | 50 |  | kΩ |
| Output Swing | I OUT = ±100 µA | 1000 |  |  |  |  |  |  |  |  |  |
| Load |  |  |  | S 0.2 | 30 |  |  | 0.2 |  | V S - 0.2 | V |
| Capacitive POWER SUPPLY (V S ) |  |  |  |  | 1000 | 0.9 2.5 |  | 1000 | 0.9 2.5 |  | pF V/V |
| Turn-On Time | DC to 1 MHz | 10 | 0.9 |  |  |  |  |  | 10 |  | V mA |
| PSRR (CFSR) Functional Range I SUPPLY |  | 3.135 | 2.5 | 6 5 | 3.135 | 10 | 6 5 | 3.135 |  | 6 5 | ms |

## ADXL001

## SPECIFICATIONS FOR 5 V OPERATION

TA = -40°C to +125°C, VS = 5 V ± 5% dc, acceleration = 0 g , unless otherwise noted.

Table 2.

|  |  | ADXL001-70 | ADXL001-70 | ADXL001-70 | ADXL001-70 | ADXL001-250 | ADXL001-250 | ADXL001-250 | ADXL001-500 | ADXL001-500 | ADXL001-500 |  |
| - | - | - | - | - | - | - | - | - | - | - | - | - |
| Parameter | Conditions | Min | Typ | Max |  | Min | Typ | Max | Min | Typ | Max | Unit |
| SENSOR |  |  |  |  |  |  |  |  |  |  |  |  |
| Nonlinearity |  |  | 0.2 | 2 |  | 0.2 | 2 |  |  | 0.2 | 2 | % |
| Cross-Axis Sensitivity | Includes package alignment |  | 2 |  |  | 2 |  |  | 2 |  |  | % |
| Resonant Frequency |  |  | 22 |  |  | 22 |  |  | 22 |  |  | kHz |
| Quality Factor |  |  | 2.5 |  |  | 2.5 |  |  | 2.5 |  |  |  |
| SENSITIVITY |  |  |  |  |  |  |  |  |  |  |  |  |
| Full-Scale Range | I OUT ≤ ±100 µA | -70 |  | +70 | -250 |  | +250 |  | -500 |  | +500 | g |
| Sensitivity | 100 Hz |  | 24.2 |  |  | 6.7 |  |  | 3.3 |  |  | mV/ g |
| OFFSET Zero- g Output | Ratiometric | 2.00 | 2.5 | 3.00 |  | 2.00 2.5 |  | 3.00 | 2.00 | 2.5 | 3.00 | V |
| NOISE |  |  |  |  |  |  |  |  |  |  |  |  |
| Noise | 10 Hz to 400 Hz |  | 55 |  |  | 60 |  |  | 70 |  |  | m g rms |
| Noise Density | 10 Hz to 400 Hz |  | 2.15 |  |  | 2.35 |  |  | 2.76 |  |  | m g /√Hz |
| FREQUENCY RESPONSE |  |  |  |  |  |  |  |  |  |  |  |  |
| -3 dB Frequency |  |  | 32 |  |  | 32 |  |  | 32 |  |  | kHz |
| -3 dB Frequency Drift Over Temperature | OBSOLETE |  | 2 |  |  | 2 |  |  | 2 |  |  | % |
| SELF-TEST |  |  |  |  |  |  |  |  |  |  |  |  |
| OutputVoltage Change |  |  | 1435 |  |  | 445 |  |  |  | 217 |  | mV |
| Logic Input High |  | 3.3 |  |  | 3.3 |  |  |  | 3.3 |  |  | V |
| Logic Input Low |  |  |  | 0.66 |  |  | 0.66 |  | 30 | 0.66 |  | V |
| Input Resistance | To ground | 30 | 50 |  | 30 | 50 |  |  | 50 |  |  | kΩ |
| OUTPUT AMPLIFIER |  |  |  |  |  |  |  |  |  |  |  |  |
| Output Swing | I OUT = ±100 µA | 0.2 |  | V S - 0.2 | 0.2 |  | V S - 0.2 | 0.2 |  | V S - | 0.2 | V |
| Capacitive Load |  | 1000 |  |  | 1000 |  |  |  | 1000 |  |  | pF |
| PSRR (CFSR) | DC to 1 MHz |  | 0.9 |  |  | 0.9 |  |  | 0.9 |  |  | V/V |
| POWER SUPPLY (V S ) |  |  |  |  |  |  |  |  |  |  |  |  |
| Functional Range |  | 3.135 |  | 6 | 3.135 |  | 6 | 3.135 |  |  | 6 | V |
| I SUPPLY |  |  | 4.5 | 9 |  | 4.5 | 9 |  | 4.5 | 9 |  | mA |
| Turn-On Time |  |  | 10 |  |  | 10 |  |  | 10 |  |  | ms |

## RECOMMENDED SOLDERING PROFILE

## Table 3. Soldering Profile Parameters

| Profile Feature | Sn63/Pb37 | Pb-Free |
| - | - | - |
| Average Ramp Rate (T L to T P ) | 3°C/sec maximum | 3°C/sec maximum |
| Preheat |  |  |
| MinimumTemperature (T SMIN ) | 100°C | 150°C |
| MaximumTemperature (T SMAX ) | 150°C | 200°C |
| Time (T SMIN toT SMAX ), t s | 60 sec to 120 sec | 60 sec to 150 sec |
| T SMAX to T L |  |  |
| Ramp-Up Rate | 3°C/sec | 3°C/sec |
| Time Maintained Above Liquidous (t L ) |  |  |
| Liquidous Temperature (T L ) | 183°C | 217°C |
| Liquidous Time (t L ) | 60 sec to 150 sec | 60 sec to 150 sec |
| Peak Temperature (T P ) | 240°C + 0°C/-5°C | 260°C + 0°C/-5°C |
| Time Within 5°C of Actual Peak Temperature (t P ) | 10 sec to 30 sec | 20 sec to 40 sec |
| Ramp-Down Rate | 6°C/sec maximum | 6°C/sec maximum |
| Time 25°C to Peak Temperature (t PEAK ) | 6 minute maximum | 8 minute maximum |

## Soldering Profile Diagram

<!-- image -->

Figure 3. Soldering Profile Diagram OBSOLETE

## ABSOLUTE MAXIMUM RATINGS

## Table 4.

| Parameter | Rating |
| - | - |
| Acceleration (Any Axis, Unpowered and Powered) | 4000 g |
| Supply Voltage,V S | -0.3V to +7.0V |
| Output Short-Circuit Duration (V OUT to GND) | Indefinite |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature Range | -55°C to +125°C |
| Soldering Temperature (Soldering, 10 sec) | 245°C |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

Drops onto hard surfaces can cause shocks of greater than 4000 g and can exceed the absolute maximum rating of the device. Exercise care during handling to avoid damage.

## ESD CAUTION

<!-- image -->

OBSOLETE

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 2, 5 | DNC | Do Not Connect. |
| 3 | COM | Common. |
| 4 | ST | Self-Test Control (Logic Input). |
| 6 | X OUT | X-Axis Acceleration Output. |
| 7 | V DD | 3.135V to 6 V. Connect toV DD2 . |
| 8 | V DD2 | 3.135V to 6 V. Connect toV DD . |

Figure 4. Pin Configuration OBSOLETE

Table 5. Pin Function Descriptions

## TYPICAL PERFORMANCE CHARACTERISTICS

VS = 3.3 V , TA = 25°C, unless otherwise noted.

<!-- image -->

<!-- image -->

<!-- image -->

Figure 5. Zero-g Bias Deviation from Ideal Figure 6. Zero-g Bias Deviation from Ideal (TA = 125°C) Figure 8. ADXL001-70, Sensitivity Distribution (TA = 125°C) Figure 9: ADXL001-250, Sensitivity Distribution OBSOLETE

Figure 7. ADXL001-70, Sensitivity Distribution

<!-- image -->

Figure 10: ADXL001-250, Sensitivity Distribution (TA = 125°C)

<!-- image -->

<!-- image -->

<!-- image -->

07510-027

<!-- image -->

<!-- image -->

## ADXL001

<!-- image -->

<!-- image -->

<!-- image -->

Figure 11. ADXL001-500, Sensitivity Distribution Figure 12. ADXL001-500, Sensitivity Distribution (TA = 125°C) Figure 14. ADXL001-250, Self-Test Delta Figure 15. ADXL001-500, Self-Test Delta OBSOLETE

Figure 13. ADXL001-70, Self-Test Delta

## ADXL001

<!-- image -->

<!-- image -->

Figure 18. Turn-On Characteristic (10 µs per DIV)

OBSOLETE

## THEORY OF OPERATION

## DESIGN PRINCIPLES

The ADXL001 accelerometer provides a fully differential sensor structure and circuit path for excellent resistance to EMI/RFI interference.

This latest generation SOI MEMS device takes advantage of mechanically coupled but electrically isolated differential sensing cells. This improves sensor performance and size because a single proof mass generates the fully differential signal. The sensor signal conditioning also uses electrical feedback with zero-force feedback for improved accuracy and stability. This force feedback cancels out the electrostatic forces contributed by the sensor circuitry.

Figure 19 is a simplified view of one of the differential sensor cell blocks. Each sensor block includes several differential capacitor unit cells. Each cell is composed of fixed plates attached to the device layer and movable plates attached to the sensor frame. Displacement of the sensor frame changes the differential capacitance. On-chip circuitry measures the capacitive change.

## MECHANICAL SENSOR

The ADXL001 is built using the Analog Devices SOI MEMS sensor process. The sensor device is micromachined in-plane in the SOI device layer. Trench isolation is used to electrically isolate, but mechanically couple, the differential sensing elements. Single-crystal silicon springs suspend the structure over the handle wafer and provide resistance against acceleration forces.

<!-- image -->

Figure 19. Simplified View of Sensor Under Acceleration OBSOLETE

## APPLICATIONS INFORMATION

## APPLICATION CIRCUIT

Figure 20 shows the standard application circuit for the ADXL001. Note that VDD and VDD2 should always be connected together. The output is shown connected to a 1000 pF output capacitor for improved EMI performance and can be connected directly to an ADC input. Use standard best practices for interfacing with an ADC and do not omit an appropriate antialiasing filter.

<!-- image -->

## SELF-TEST

The fixed fingers in the forcing cells are normally kept at the same potential as that of the movable frame. When the digital self-test input is activated, the ADXL001 changes the voltage on the fixed fingers in these forcing cells on one side of the moving plate. This potential creates an attractive electrostatic force, causing the sensor to move toward those fixed fingers. The entire signal channel is active; therefore, the sensor displacement causes a change in XOUT. The ADXL001 self-test function verifies proper operation of the sensor, interface electronics, and accelerometer channel electronics.

Do not expose the ST pin to voltages greater than VS + 0.3 V . If this cannot be guaranteed due to the system design (for instance, if there are multiple supply voltages), then a low VF clamping diode between ST and VS is recommended.

## ACCELERATION SENSITIVE AXIS

The ADXL001 is an x-axis acceleration and vibration-sensing device. It produces a positive-going output voltage for vibration toward its Pin 8 marking.

<!-- image -->

<!-- image -->

Figure 20. Application Circuit Figure 21. XOUT Increases with Acceleration in the Positive X-Axis Direction OPERATING VOLTAGES OTHER THAN 5 V The ADXL001 is specified at VS = 3.3 V and VS = 5 V . Note that some performance parameters change as the voltage is varied. In particular, the XOUT output exhibits ratiometric offset and sensitivity with supply. The output sensitivity (or scale factor) scales proportionally to the supply voltage. At VS = 3.3 V , the output sensitivity is typically 16 mV/ g . At VS = 5 V , the output sensitivity is nominally 24.2 mV/ g . XOUT zerog bias is nominally equal to VS/2 at all supply voltages. Figure 22. Typical Zero-g Bias Levels Across Varying Supply Voltages Self-test response in gravity is roughly proportional to the cube of the supply voltage. For example, the self-test response for the ADXL001-70 at VS = 5 V is approximately 1.4 V. At VS = 3.3 V , the self-test response for the ADXL001-70 is approximately 400 mV. To calculate the self-test value at any operating voltage other than 3.3 V or 5 V , the following formula can be applied: OBSOLETE

<!-- formula-not-decoded -->

where:

VX is the desired supply voltage.

VS is 3.3 V or 5 V .

## LAYOUT, GROUNDING, AND BYPASSING CONSIDERATIONS

## CLOCK FREQUENCY SUPPLY RESPONSE

In any clocked system, power supply noise near the clock frequency may have consequences at other frequencies. An internal clock typically controls the sensor excitation and the signal demodulator for micromachined accelerometers.

If the power supply contains high frequency spikes, they may be demodulated and interpreted as acceleration signals. A signal appears at the difference between the noise frequency and the demodulator frequency. If the power supply noise is 100 Hz away from the demodulator clock, there is an output term at 100 Hz. If the power supply clock is at exactly the same frequency as the accelerometer clock, the term appears as an offset. If the difference frequency is outside the signal bandwidth, the output filter attenuates it. However, both the power supply clock and the accelerometer clock may vary with time or temperature, which can cause the interference signal to appear in the output filter bandwidth.

The ADXL001 addresses this issue in two ways. First, the high clock frequency, 125 kHz for the output stage, eases the task of choosing a power supply clock frequency such that the difference between it and the accelerometer clock remains well outside the filter bandwidth. Second, the ADXL001 has a fully differential signal path, including a pair of electrically isolated, mechanically coupled sensors. The differential sensors eliminate most of the power supply noise before it reaches the demodulator. Good high frequency supply bypassing, such as a ceramic capacitor close to the supply pins, also minimizes the amount of interference.

<!-- image -->

The clock frequency supply response (CFSR) is the ratio of the response at the output to the noise on the power supply near the accelerometer clock frequency or its harmonics. A CFSR of 0.9 V/V means that the signal at the output is half the amplitude of the supply noise. This is analogous to the power supply rejection ratio (PSRR), except that the stimulus and the response are at different frequencies.

## POWER SUPPLY DECOUPLING

For most applications, a single 0.1 µF capacitor, CDC, adequately decouples the accelerometer from noise on the power supply. However, in some cases, particularly where noise is present at the 1 MHz internal clock frequency (or any harmonic thereof), noise on the supply can cause interference on the ADXL001 output. If additional decoupling is needed, a 50 Ω (or smaller) resistor or ferrite bead can be inserted in the supply line. Additionally, a larger bulk bypass capacitor (in the 1 µF to 4.7 µF range) can be added in parallel to CDC.

The ADXL001 can be used in areas and applications with high amounts of EMI or with components susceptible to EMI emissions. The fully differential circuitry of the ADXL001 is designed to be robust to such interference. For improved EMI performance, especially in automotive applications, a 1000 pF output capacitor is recommended on the XOUT output.

ELECTROMAGNETIC INTERFERENCE OBSOLETE

## ADXL001

## OUTLINE DIMENSIONS

<!-- image -->

111808-C

| Model 1 | Temperature Range | g Range | Package Description | Package Option |
| - | - | - | - | - |
| ADXL001-70BEZ ADXL001-70BEZ-R7 ADXL001-250BEZ ADXL001-250BEZ-R7 ADXL001-500BEZ ADXL001-500BEZ-R7 EVAL-ADXL001-250Z EVAL-ADXL001-500Z EVAL-ADXL001-70Z | -40°C to +125°C -40°C to +125°C -40°C to +125°C -40°C to +125°C -40°C to +125°C -40°C to +125°C | ±70 g ±70 g ±250 g ±250 g ±500 g ±500 g | 8-Terminal LCC 8-Terminal LCC 8-Terminal LCC 8-Terminal LCC 8-Terminal LCC 8-Terminal LCC Evaluation Board Evaluation Board Evaluation Board | E-8-1 E-8-1 E-8-1 E-8-1 E-8-1 E-8-1 |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

Figure 23. 8-Terminal Ceramic Leadless Chip Carrier [LCC] (E-8-1) Dimensions shown in inches OBSOLETE

## NOTES

ADXL001

OBSOLETE

ADXL001

## NOTES

OBSOLETE

©2010  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and

registered  trademarks  are  the  property  of  their  respective  owners.

D07510-0-2/10(A)

<!-- image -->