<!-- lastmod 2015-10-26 -->
<!-- image -->

## Enhanced Product

## FEATURES

Ultralow noise: 9 µV rms Input voltage range: 2.2 V to 5.5 V Low quiescent current I GND = 10 µA with 0 load I GND = 265 μA with 200 mA load Low shutdown current: &lt;1 µA Low dropout voltage: 150 mV at 200 mA load Accuracy over line, load, and temperature: -2.5%/+3% PSRR performance of 70 dB at 10 kHz Current-limit and thermal overload protection Internal pull-down resistor on EN input 5-lead TSOT package Enhanced processing (EP) for -55°C to +125°C operation

## APPLICATIONS

RF, VCO, and PLL power supplies Portable and battery-powered equipment Post dc-to-dc regulation Portable medical devices

Aeronautic and military operating temperature environment

## GENERAL DESCRIPTION

The ADP151-EP is an ultralow noise, low dropout linear regulator that operates from 2.2 V to 5.5 V and provides up to 200 mA of output current. The low 150 mV dropout voltage at 200 mA load improves efficiency and allows operation over a wide input voltage range.

Using an innovative circuit topology, the ADP151-EP achieves ultralow noise performance without the necessity of a bypass capacitor, making it ideal for noise-sensitive analog and RF applications. The ADP151-EP also achieves ultralow noise performance without compromising PSRR or transient line and load performance. The low 265 μA of quiescent current at 200 mA load makes the ADP151-EP suitable for batteryoperated portable equipment.

The ADP151-EP also includes an internal pull-down resistor on the EN input.

## Ultralow Noise, 200 mA,

## CMOS Linear Regulator

[ADP151-EP](http://www.analog.com/ADP151)

Figure 1. TSOT ADP151-EP with Fixed Output Voltage, 3.3 V

<!-- image -->

The ADP151-EP is specifically designed for stable operation with tiny 1 µF, ±30% ceramic input and output capacitors to meet the requirements of high performance, space constrained applications.

The ADP151-EP is capable of 16 fixed output voltage options, ranging from 1.1 V to 3.3 V.

Short-circuit and thermal overload protection circuits prevent damage in adverse conditions. The ADP151-EP is available in a tiny 5-lead TSOT package.

Additional application and technical information can be found in the ADP151 data sheet.

## ADP151-EP

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Typical Application Circuit ............................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Input and Output Capacitor, Recommended Specifications.. 4 |
| Absolute Maximum Ratings............................................................ 5 |
| Thermal Data................................................................................ 5 |

## REVISION HISTORY

7/12-Revision 0: Initial Version

| Thermal Resistance.......................................................................5 |
| - |
| ESD Caution...................................................................................5 |
| Pin Configurations and Function Descriptions............................6 |
| Typical Performance Characteristics ..............................................7 |
| Applications Information.............................................................. 11 |
| Thermal Considerations............................................................ 11 |
| Printed Circuit Board Layout Considerations............................ 13 |
| Outline Dimensions....................................................................... 14 |
| Ordering Guide .......................................................................... 14 |

## SPECIFICATIONS

VIN = (V OUT + 0.4 V) or 2.2 V , whichever is greater; EN = V IN , I OUT = 10 mA, C IN = C OUT = 1 µF, T A = 25°C, unless otherwise noted.

Table 1.

| Parameter | Symbol | Conditions | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| INPUTVOLTAGE RANGE | V IN | T J = -55°C to +125°C | 2.2 |  | 5.5 | V |
| OPERATING SUPPLY CURRENT | I GND | I OUT = 0 µA I OUT = 0 µA, T J = -55°C to +125°C I OUT = 100 µA I OUT = 100 µA, T J = -55°C to +125°C I OUT =10mA I OUT = 10 mA,T J = -55°C to +125°C I OUT =200mA |  | 10 20 |  | µA |
|  |  |  |  |  | 20 | µA |
|  |  |  |  |  | 40 | µA µA |
|  |  |  |  | 60 |  | µA |
|  |  |  |  |  | 90 | µA |
|  |  |  |  | 265 |  |  |
|  |  |  |  |  |  | μA |
|  |  | I OUT = 200 mA,T J = -55°C to +125°C |  |  | 350 | μA |
| SHUTDOWNCURRENT | I GND-SD | EN = GND |  | 0.2 |  | µA |
|  |  | -55°C to +125°C |  |  | 1.0 | µA |
| OUTPUTVOLTAGE ACCURACY |  | EN = GND, T J = |  |  |  |  |
|  | V OUT | I OUT =10mA T = -55°C to | -1 |  | +1 | % |
|  | V OUT | J +125°C |  |  |  |  |
|  |  | OUT < 1.8V |  |  |  |  |
|  |  | V 100 µA < I OUT < 200 mA,V IN = (V OUT + 0.4 V) to 5.5V | -3 |  | +3 | % |
|  |  | V OUT ≥ 1.8V |  |  |  | % |
|  |  | 5.5V |  |  | +3 |  |
|  |  | 100 µA < I OUT < 200 mA,V IN = (V OUT + 0.4 V) to | -2.5 |  |  |  |
| REGULATION |  |  |  |  |  |  |
| Line Regulation | ∆V OUT /∆V IN | V IN = (V OUT + 0.4 V) to 5.5 V, T J = -55°C to +125°C | -0.05 |  | +0.05 | %/V |
| Load Regulation 1 | ∆V OUT /∆I OUT | V OUT < 1.8V |  |  |  | %/mA |
|  |  | I OUT = 100 µA to200mA |  | 0.006 |  | %/mA |
|  |  | I OUT = 100 µA to 200 mA,T J = -55°C to +125°C |  |  | 0.012 | %/mA |
|  |  | V ≥ 1.8V |  | 0.003 |  |  |
|  |  | OUT I OUT = 100 µA to200mA |  |  |  | %/mA |
|  |  | I OUT = 100 µA to 200 mA,T J = -55°C to +125°C |  |  | 0.008 | %/mA |
| DROPOUTVOLTAGE 2 | V DROPOUT | I OUT =10mA I OUT = 10 mA,T J = -55°C to +125°C I =200mA |  | 10 150 | 30 | mV mV |
|  |  | OUT |  |  |  | mV |
|  |  | I = 200 mA,T = -55°C to |  |  |  |  |
|  |  | +125°C |  |  | 230 |  |
|  |  |  |  |  |  | mV |
| 3 |  | OUT J |  |  |  | mA |
| START-UP TIME | t START-UP | VOUT = 3.3V |  | 180 |  | µs |
| CURRENT-LIMITTHRESHOLD 4 | I LIMIT | T J = 0°C to +125°C | 220 | 300 | 400 |  |
| UNDERVOLTAGE |  |  |  |  | 1.96 |  |
| LOCKOUT InputVoltage Rising InputVoltage Falling | UVLO RISE UVLO | T J = -55°C to +125°C | 1.28 | 120 |  | V V |
| Hysteresis | FALL UVLO HYS |  |  |  |  | mV |
| THERMALSHUTDOWN |  |  |  |  |  |  |
| Thermal Shutdown Threshold | TS SD | T J rising |  | 150 |  | ° C |
| Thermal Shutdown Hysteresis EN INPUT EN Input Logic High | TS SD-HYS V | 2.2V≤V ≤ 5.5V | 1.2 | 15 |  | ° C V |
| EN Input Logic Low | IH V IL | IN 2.2V≤V IN ≤ 5.5V |  |  | 0.4 | V |
| EN Input Pull-Down Resistance | R EN | V IN =V EN = 5.5V |  | 2.6 |  | MΩ |
| OUTPUT NOISE | OUT NOISE | 10 Hz to 100 kHz,V IN = 5V,V OUT = 3.3V |  | 9 |  | µV rms |
|  |  | Hz to 100 kHz,V = 5V,V = 2.5V |  | 9 |  | µV |
|  |  | 10 IN OUT |  |  |  | rms |
|  |  |  |  | 9 |  | µV rms |
|  |  | 10 Hz to 100 kHz,V IN = 5V,V OUT = 1.1V |  |  |  |  |

| Parameter | Symbol | Conditions | Typ | Max | Unit |
| - | - | - | - | - | - |
| POWER SUPPLY REJECTION RATIO | PSRR |  |  |  |  |
| V IN =V OUT +0.5V |  | 10 kHz,V IN = 3.8 V,V OUT = 3.3 V, I OUT =10mA | 70 |  | dB |
|  |  | 100 kHz,V IN = 3.8 V,V OUT = 3.3 V, I OUT =10mA | 55 |  | dB |
| V IN =V OUT +1V |  | 10 kHz,V IN = 4.3 V,V OUT = 3.3 V, I OUT =10mA | 70 |  | dB |
|  |  | 100 kHz,V IN = 4.3 V,V OUT = 3.3 V, I OUT =10mA | 55 |  | dB |
|  |  | 10 kHz,V IN = 2.2 V,V OUT = 1.1 V, I OUT =10mA | 70 |  | dB |
|  |  | 100 kHz,V IN = 2.2 V,V OUT = 1.1 V, I OUT =10mA | 55 |  | dB |

- 2 Dropout voltage is defined as the input-to-output voltage differential when the input voltage is set to the nominal output voltage. This applies only for output voltages above 2.2 V.
- 3 Start-up time is defined as the time between the rising edge of EN and V OUT being at 90% of its nominal value.

4 Current-limit threshold is defined as the current at which the output voltage drops to 90% of the specified typical value. For example, the current limit for a 3.0 V output voltage is defined as the current that causes the output voltage to drop to 90% of 3.0 V (that is, 2.7 V).

## INPUT AND OUTPUT CAPACITOR, RECOMMENDED SPECIFICATIONS

## Table 2.

| Parameter | Symbol | Conditions | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| Minimum Input and Output Capacitance | C MIN | T A = -55°C to +125°C | 0.7 |  |  | µF |
| Capacitor ESR | R ESR | T A = -55°C to +125°C | 0.001 |  | 0.2 | Ω |

## ABSOLUTE MAXIMUM RATINGS

| Table 3. |  |
| - | - |
| Parameter | Rating |
| VIN toGND | -0.3V to +6.5V |
| VOUT toGND | -0.3V to VIN |
| EN toGND | -0.3V to +6.5V |
| Storage Temperature Range | -65°C to +150°C |
| Operating Junction Temperature Range | -55°C to +125°C |
| Operating Ambient Temperature Range | -55°C to +125°C |
| Soldering Conditions | JEDEC J-STD-020 |

Stresses above those listed under absolute maximum ratings may cause permanent damage to the device. This is a stress rating only and functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## THERMAL DATA

Absolute maximum ratings apply individually only, not in combination. The ADP151-EP can be damaged when the junction temperature limits are exceeded. Monitoring ambient temperature does not guarantee that T J is within the specified temperature limits. In applications with high power dissipation and poor thermal resistance, the maximum ambient temperature may have to be derated.

In applications with moderate power dissipation and low PCB thermal resistance, the maximum ambient temperature can exceed the maximum limit as long as the junction temperature is within specification limits. The junction temperature (T J ) of the device is dependent on the ambient temperature (T A ), the power dissipation of the device (P D ), and the junction-to-ambient thermal resistance of the package (θ JA ).

The maximum junction temperature (T J ) is calculated from the ambient temperature (T A ) and power dissipation (P D ) using the formula

<!-- formula-not-decoded -->

The junction-to-ambient thermal resistance (θ JA ) of the package is based on modeling and calculation using a 4-layer board. The junction-to-ambient thermal resistance is highly dependent on the application and board layout. In applications where high maximum power dissipation exists, close attention to thermal board design is required. The value of θ JA may vary, depending on PCB material, layout, and environmental conditions. The specified values of θ JA are based on a 4-layer, 4 in. × 3 in. circuit board. See JESD51-7 for detailed information on the board construction.

ΨJB is the junction-to-board thermal characterization parameter with units of °C/W. Ψ JB of the package is based on modeling and calculation using a 4-layer board. The JESD51-12, Guidelines for Reporting and Using Electronic Package Thermal Information , states that thermal characterization parameters are not the same as thermal resistances. Ψ JB measures the component power flowing through multiple thermal paths rather than a single path as in thermal resistance, θ JB . Therefore, Ψ JB thermal paths include convection from the top of the package as well as radiation from the package, factors that make Ψ JB more useful in real-world applications. Maximum junction temperature (T J ) is calculated from the board temperature (T B ) and power dissipation (P D ) using the formula

<!-- formula-not-decoded -->

See JESD51-8 and JESD51-12 for more detailed information about Ψ JB .

## THERMAL RESISTANCE

θJA and Ψ JB are specified for the worst-case conditions, that is, a device soldered in a circuit board for surface-mount packages.

## Table 4. Thermal Resistance

| PackageType | θ JA | Ψ JB | Unit |
| - | - | - | - |
| 5-LeadTSOT | 174 | 43 | °C/W |

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATIONS AND FUNCTION DESCRIPTIONS

Figure 2. 5-Lead TSOT Pin Configuration

<!-- image -->

## Table 5. Pin Function Descriptions

| Pin Number | Mnemonic | Description |
| - | - | - |
| 1 | VIN | Regulator Input Supply. Bypass VIN to GNDwith a 1 µF or greater capacitor. |
| 2 | GND | Ground. |
| 3 | EN | Enable Input. Drive EN high to turn on the regulator; drive EN low to turn off the regulator. For automatic startup, connect EN to VIN. |
| 4 | NC | No Connect. Not connected internally. |
| 5 | VOUT | Regulated Output Voltage. BypassVOUTto GNDwith a 1 µF or greater capacitor. |

## TYPICAL PERFORMANCE CHARACTERISTICS

VIN = 5 V, V OUT = 3.3 V , I OUT = 1 mA, C IN = C OUT = 1 µF, T A = 25°C, unless otherwise noted.

<!-- image -->

Figure 3. Output Voltage vs. Junction Temperature

<!-- image -->

Figure 4. Output Voltage vs. Load Current

Figure 5. Output Voltage vs. Input Voltage

<!-- image -->

Figure 6. Ground Current vs. Junction Temperature

<!-- image -->

10681-007

Figure 7. Ground Current vs. Load Current

<!-- image -->

Figure 8. Ground Current vs. Input Voltage

<!-- image -->

<!-- image -->

Figure 9. Shutdown Current vs. Temperature at Various Input Voltages

<!-- image -->

Figure 10. Dropout Voltage vs. Load Current

<!-- image -->

Figure 11. Output Voltage vs. Input Voltage (in Dropout)

<!-- image -->

Figure 12. Ground Current vs. Input Voltage (in Dropout)

Figure 13. Power Supply Rejection Ratio vs. Frequency, V OUT = 1.2 V, V IN = 2.2 V

<!-- image -->

Figure 14. Power Supply Rejection Ratio vs. Frequency, V OUT = 2.8 V, V IN = 3.3 V

<!-- image -->

<!-- image -->

Figure 15. Power Supply Rejection Ratio vs. Frequency, V OUT = 3.3 V, V IN = 3.8 V

<!-- image -->

Figure 16. Power Supply Rejection Ratio vs. Frequency at Various Output Voltages and Load Currents, V OUT - V IN = 0.5 V, except for V OUT = 1.1 V, V IN = 2.2 V

<!-- image -->

Figure 17. Power Supply Rejection Ratio vs. Frequency at Various Voltages and Load Currents, V OUT = 2.8 V

<!-- image -->

Figure 18. Output Noise vs. Load Current and Output Voltage, VIN = 5 V, C OUT = 1 μF

Figure 19. Output Noise Spectral Density vs. Frequency, VIN = 5 V, I LOAD = 10 mA, C OUT = 1 μF

<!-- image -->

Figure 20. Load Transient Response, C IN , C OUT = 1 μF, I LOAD = 1 mA to 200 mA

<!-- image -->

Figure 21. Line Transient Response, C IN , C OUT = 1 μF, I LOAD = 200 mA

<!-- image -->

Figure 22. Line Transient Response, C IN , C OUT = 1 μF, I LOAD = 1 mA

<!-- image -->

## APPLICATIONS INFORMATION

## THERMAL CONSIDERATIONS

In most applications, the ADP151-EP does not dissipate much heat due to its high efficiency. However, in applications with a high ambient temperature and a high supply voltage to output voltage differential, the heat dissipated in the package can cause the junction temperature of the die to exceed the maximum junction temperature of 125°C.

When the junction temperature exceeds 150°C, the converter enters thermal shutdown. It recovers only after the junction temperature has decreased below 135°C to prevent any permanent damage. Therefore, thermal analysis for the chosen application is very important to guarantee reliable performance over all conditions. The junction temperature of the die is the sum of the ambient temperature of the environment and the temperature rise of the package due to the power dissipation, as shown in Equation 1.

To guarantee reliable operation, the junction temperature of the ADP151-EP must not exceed 125°C. To ensure that the junction temperature stays below this maximum value, the user must be aware of the parameters that contribute to junction temperature changes. These parameters include ambient temperature, power dissipation in the power device, and thermal resistances between the junction and ambient air (θ JA ). The θ JA number is dependent on the package assembly compounds that are used and the amount of copper used to solder the package GND pins to the PCB.

Table 6 shows typical θ JA values of the 5-lead TSOT for various PCB copper sizes. Table 7 shows the typical Ψ JB values of the 5lead TSOT.

## Table 6. Typical θ JA Values

| Copper Size(mm 2 ) | θ JA (°C/W) |
| - | - |
| 0 1 | 174 |
| 50 | 156 |
| 100 | 150 |
| 300 | 138 |
| 500 | 135 |

1 Device soldered to minimum size pin traces.

| Table 7. TypicalΨ JB Values | Table 7. TypicalΨ JB Values |
| - | - |
| Model | Ψ JB (°C/W) |
| TSOT | 43 |

The junction temperature of the ADP151-EP can be calculated from the following equation:

<!-- formula-not-decoded -->

where:

TA is the ambient temperature.

PD is the power dissipation in the die, given by

<!-- formula-not-decoded -->

where:

I LOAD is the load current.

I GND is the ground current.

VIN and VOUT are input and output voltages, respectively.

Power dissipation due to ground current is quite small and can be ignored. Therefore, the junction temperature equation simplifies to the following:

<!-- formula-not-decoded -->

As shown in Equation 3, for a given ambient temperature, input-tooutput voltage differential and continuous load current, there exists a minimum copper size requirement for the PCB to ensure that the junction temperature does not rise above 125°C. Figure 23 through Figure 28 shows junction temperature calculations for various ambient temperatures, load currents, V IN -to-V OUT differentials, and areas of PCB copper.

Figure 23. TSOT 500 mm 2 of PCB Copper, T A = 25°C

<!-- image -->

10681-024

Figure 24. TSOT 100 mm 2 of PCB Copper, T A = 25°C

<!-- image -->

10681-025

<!-- image -->

Figure 25. TSOT 50 mm 2 of PCB Copper, T A = 25°C

<!-- image -->

Figure 26. TSOT 500 mm 2 of PCB Copper, T A = 50°C

Figure 27. TSOT 100 mm 2 of PCB Copper, T A = 50°C

<!-- image -->

Figure 28. TSOT 50 mm 2 of PCB Copper, T A = 50°C

<!-- image -->

In the case where the board temperature is known, use the thermal characterization parameter, Ψ JB , to estimate the junction temperature rise (see Figure 29). Maximum junction temperature (T J ) is calculated from the board temperature (T B ) and power dissipation (P D ) using the following formula:

<!-- formula-not-decoded -->

The typical value of Ψ JB is 43°C/W for the 5-lead TSOT package.

Figure 29. TSOT, T A = 85°C

<!-- image -->

## PRINTED CIRCUIT BOARD LAYOUT CONSIDERATIONS

Heat dissipation from the package can be improved by increasing the amount of copper attached to the pins of the ADP151-EP . However, as listed in Table 6, a point of diminishing returns is eventually reached, beyond which an increase in the copper size does not yield significant heat dissipation benefits.

Place the input capacitor as close as possible to the VIN and GND pins. Place the output capacitor as close as possible to the VOUT and GND pins. Use of 0402 or 0603 size capacitors and resistors achieves the smallest possible footprint solution on boards where area is limited.

Figure 30. Example TSOT PCB Layout

<!-- image -->

## OUTLINE DIMENSIONS

## ORDERING GUIDE

<!-- image -->

* COMPLIANT TO JEDEC STANDARDS MO-193-AB WITH

THE EXCEPTION OF PACKAGE HEIGHT AND THICKNESS.

Figure 31. 5-Lead Thin Small Outline Transistor Package [TSOT] (UJ-5) Dimensions show in millimeters

| Model 1 | Temperature Range | OutputVoltage (V) 2 | Package Description | Package Option | Branding |
| - | - | - | - | - | - |
| ADP151TUJZ3.3-EPR2 | -55°C to +125°C | 3.3 | 5-LeadTSOT | UJ-5 | LJ2 |

100708-A

## Enhanced Product

## NOTES

ADP151-EP

NOTES

<!-- image -->