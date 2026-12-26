<!-- lastmod 2015-01-26 -->
<!-- image -->

## FEATURES

Precision 1.200 V voltage reference Ultracompact 3-lead SOT-23 package No external capacitor required Low output noise: 4 µV p-p (0.1 Hz to 10 Hz) Initial accuracy: ±0.67% maximum Temperature coefficient: 60 ppm/°C maximum Operating current range: 100 µA to 10 mA Output impedance: 0.3 Ω maximum Temperature range: -40°C to +85°C Qualified for automotive applications

## APPLICATIONS

Automotive systems Precision data acquisition systems Microcontroller reference voltage

## GENERAL DESCRIPTION

Designed for space critical applications, the ADR512W is a low -mode voltage reference in the ultracompact SOT-23 package. The ADR512W features low temperature drift (60 ppm/°C), high accuracy (±0.67%), and ultralow noise (4 µV p-p) performance.

The ADR512W's advanced design eliminates the need for an external capacitor, yet it is stable with any capacitive load. The

## 1.2 V Precision Low Noise

## Shunt Voltage Reference

## ADR512W

## PIN CONFIGURATION

<!-- image -->

minimum operating current increases from a scant 100 µA to a maximum of 10 mA.

A TRIM terminal is available on the ADR512W to provide adjustment of the output voltage over ±0.5% without affecting the temperature coefficient of the device. This feature provides users with the flexibility to trim out any system errors.

Figure 2. Typical Operating Circuit

<!-- image -->

## ADR512W

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Pin Configuration............................................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Electrical Characteristics............................................................. 3 |
| Absolute Maximum Ratings............................................................ 4 |
| Thermal Resistance ...................................................................... 4 |
| ESD Caution.................................................................................. 4 |

## REVISION HISTORY

5/11-Revision 0: Initial Version

| Typical Performance Characteristics ..............................................5 |
| - |
| Terminology.......................................................................................7 |
| Applications Information.................................................................8 |
| Adjustable Precision Voltage Source ..........................................8 |
| Output Voltage Trim.....................................................................8 |
| Using the ADR512W with Precision Data Converters............8 |
| Precise Negative Voltage Reference ............................................8 |
| Outline Dimensions....................................................................... 10 |
| Ordering Guide .......................................................................... 10 |
| Automotive Products................................................................. 10 |

## SPECIFICATIONS

## ELECTRICAL CHARACTERISTICS

IIN = 100 µA to 10 mA at TA = 25°C, unless otherwise noted.

## Table 1.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| Output Voltage 1 | V O |  | 1.192 | 1.2 | 1.208 | V |
| Initial Accuracy | V OERR |  | -8.0 |  | +8.0 | mV |
| Temperature Coefficient A Grade | TCV O | -40°C <T A < +85°C |  |  | 60 | ppm/°C |
| Output Voltage Change vs. I IN | ∆V R | I IN = 0.1mAto10mA |  |  | 3 | mV |
| Dynamic Output Impedence | (∆V R /∆I R ) | I IN =1mA±100µA |  |  | 0.3 | Ω |
| Minimum Operating Current | I IN | -40°C <T A < +85°C | 100 |  |  | µA |
| Voltage Noise | e N p-p | f = 0.1 Hz to 10 Hz |  | 4 |  | µV p-p |
| Turn-On Settling Time 2 | t R | To within 0.1% of output |  | 10 |  | µs |
| Output Voltage Hysteresis | V O_HYS |  |  | 50 |  | ppm |

1 The forward diode voltage characteristic at  -1 mA is typically 0.65 V.

2  Measured without a load capacitor.

## ABSOLUTE MAXIMUM RATINGS

## Table 2.

| Parameter | Rating |
| - | - |
| Reverse Current | 25mA |
| Forward Current | 20mA |
| Storage Temperature Range RT Package | -65°C to +150°C |
| Operating Temperature Range | -40°C to +85°C |
| Junction Temperature Range RT Package | -65°C to +150°C |
| Lead Temperature Range (Soldering, 60 Sec) | 300°C |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## THERMAL RESISTANCE

θJA is specified for the worst-case conditions, that is, a device soldered in a circuit board for surface-mount packages.

## Table 3. Thermal Resistance

| PackageType 1 | θ JA 2 | θ JC | Unit |
| - | - | - | - |
| 3-SOT-23 (RT) | 230 | 146 | °C/W |

1 Package power dissipation = (TJMAX - TA)/θJA.

2 θJA is specified for worst-case conditions; that is., θJA is specified for the device soldered.

## ESD CAUTION

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 3. Typical VOUT vs. Temperature

<!-- image -->

Figure 4. Turn-On Time

Figure 5. Turn-On Time with a 1 μF Input Capacitor

<!-- image -->

Figure 6. Turn-Off Time

<!-- image -->

09938-007

Figure 7. Turn-Off Time with a 1 μF Input Capacitor

<!-- image -->

Figure 8. Output Response to a 100 μA Input Current Change

<!-- image -->

## ADR512W

Figure 9. Output Response to a 100 μA Input Current Change with a 1 μF Capacitor

<!-- image -->

Figure 10. 0.1 Hz to 10 Hz Noise

<!-- image -->

## TERMINOLOGY

## Temperature Coefficient

Temperature coefficient is the change in output voltage with respect to operating temperature changes, normalized by the output voltage at 25°C. This parameter is expressed in ppm/°C and can be determined with the following equation:

<!-- formula-not-decoded -->

where:

VO ( 25°C ) = VO at 25°C.

VO ( T1 ) = VO at Temperature 1.

VO ( T2 ) = VO at Temperature 2.

## Thermal Hysteresis

Thermal hysteresis is defined as the change in output voltage after the device is cycled through temperature from +25°C to -40°C to +85°C and back to +25°C. This is a typical value from a sample of parts put through such a cycle.

<!-- formula-not-decoded -->

where:

VO(25°C) = VO at 25°C.

VO\_TC = VO at 25°C after temperature cycles from +25°C to -40°C to +85°C and back to +25°C.

## APPLICATIONS INFORMATION

The ADR512W is a 1.2 V precision shunt voltage reference. It is designed to operate without an external output capacitor between the positive and negative terminals for stability. An external capacitor can be used for additional filtering of the supply.

As with all shunt voltage references, an external bias resistor (RBIAS) is required between the supply voltage and the ADR512W (see Figure 2). RBIAS sets the current that is required to pass through the load (IL) and the ADR512W (IQ). The load and the supply voltage can vary, thus RBIAS is chosen as follows:

- RBIAS must be small enough to supply the minimum IQ current to the ADR512W even when the supply voltage is at its minimum and the load current is at its maximum value.
- RBIAS also must be large enough so that IQ does not exceed 10 mA when the supply voltage is at its maximum and the load current is at its minimum.

Given these conditions, RBIAS is determined by the supply voltage (VS), the load and operating current (IL and IQ) of the ADR512W, and the ADR512W's output voltage.

<!-- formula-not-decoded -->

## ADJUSTABLE PRECISION VOLTAGE SOURCE

The ADR512W, combined with a precision low input bias op amp such as the AD8610, can be used to output a precise adjustable voltage. Figure 11 illustrates the implementation of this application using the ADR512W.

The output of the op amp, VOUT, is determined by the gain of the circuit, which is completely dependent on resistors R2 and R1.

<!-- formula-not-decoded -->

An additional capacitor in parallel with R2 can be added to filter out high frequency noise. The value of C2 is dependent on the value of R2.

Figure 11. Adjustable Precision Voltage Source

<!-- image -->

## OUTPUT VOLTAGE TRIM

Using a mechanical or digital potentiometer, the output voltage of the ADR512W can be trimmed ± 0.5%. The circuit in Figure 12 illustrates how the output voltage can be trimmed using a 10 k Ω potentiometer.

<!-- image -->

## USING THE ADR512W WITH PRECISION DATA CONVERTERS

The compact ADR512W package and the device's low minimum operating current requirement make it ideal for use in battery powered portable instruments, such as the AD7533 CMOS multiplying DAC, that use precision data converters.

Figure 13 shows the ADR512W serving as an external reference to the AD7533, a CMOS multiplying DAC. Such a DAC requires a negative voltage input to provide a positive output range. In this application, the ADR512W supplies a -1.2 V reference to the REF input of the AD7533.

Figure 13. The ADR512W as a Reference for a 10-Bit CMOS DAC (AD7533)

<!-- image -->

## PRECISE NEGATIVE VOLTAGE REFERENCE

The ADR512W is suitable for use in applications where a precise negative voltage reference is desired, including the application detailed in Figure 13.

Figure 14 shows the ADR512W configured to provide a -1.2 V output.

09938-014

Figure 14. Precise -1.2 V Reference Configuration

<!-- image -->

Because the ADR512W characteristics resemble those of a Zener diode, the cathode shown in Figure 14 is 1.2 V higher with respect to the anode (V+ with respect to V- on the ADR512W package). Because the cathode of the ADR512W is tied to ground, the anode must be -1.2 V.

R1 in Figure 14 should be chosen so that 100 μA to 10 mA is provided to properly bias the ADR512W.

<!-- formula-not-decoded -->

The resistor, R1, should be chosen so that power dissipation is at a minimum. An ideal resistor value can be determined through manipulation of Equation 5.

## ADR512W

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TO JEDEC STANDARDS TO-236-AB Figure 15. 3-Lead Small Outline Transistor Package [SOT-23-3] (RT-3) Dimensions shown in millimeters

|  |  | Initial Accuracy | Initial Accuracy |  |  |  |  |  |  |
| - | - | - | - | - | - | - | - | - | - |
| Model 1,2 | Output Voltage (V O ) | (mV) | (%) | Temperature Coefficient (ppm/°C) | Package Description | Package Option | Branding | Number of Parts per Reel | Temperature Range |
| ADR512WARTZ-R7 | 1.2 | ±8.0 | ±0.7 | 60 | 3-Lead SOT-23-3 | RT-3 | R1R | 3,000 | -40°C to +85°C |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

2  W = Qualified for Automotive Applications.

## AUTOMOTIVE PRODUCTS

The ADR512W model is available with controlled manufacturing to support the quality and reliability requirements of automotive applications. Note that this automotive model may have specifications that differ from the commercial models; therefore, designers should review the Specifications section of this data sheet carefully. Only the automotive grade product shown is available for use in automotive applications. Contact your local Analog Devices account representative for specific product ordering information and to obtain the specific Automotive Reliability reports for this model.

## NOTES

ADR512W

NOTES

<!-- image -->