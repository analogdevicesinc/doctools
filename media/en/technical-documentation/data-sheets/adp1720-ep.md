<!-- lastmod 2015-12-01 -->
<!-- image -->

Data Sheet

## FEATURES

Wide input voltage range: 4 V to 28 V Maximum output current: 50 mA Low light load current 28 µA at 0 µA load 35 µA at 100 µA load Low shutdown current: 0.7 µA Low dropout voltage: 275 mV @ 50 mA load Initial accuracy: ±0.5% Accuracy over line, load, and temperature: ±2% Stable with small 1 µF ceramic output capacitor Fixed 3.3 V and 5.0 V output voltage options Adjustable output voltage option: 1.225 V to 5.0 V Current limit and thermal overload protection Logic controlled enable Space-saving MSOP package

## ENHANCED PRODUCT FEATURES

Enhanced processing (EP) for -55°C to +125°C operation

## APPLICATIONS

DC-to-dc post regulation PCMCIA regulation Keep-alive power in portable equipment Industrial applications Aeronautic and military operating temperature environment

## GENERAL DESCRIPTION

The ADP1720-EP is a high voltage, micropower, low dropout linear regulator. Operating over a very wide input voltage range of 4 V to 28 V , the ADP1720-EP can provide up to 50 mA of output current. With just 28 µA of quiescent supply current and a micropower shutdown mode, this device is ideal for applications that require low quiescent current.

The ADP1720-EP is available in fixed output voltages of 3.3 V and 5.0 V. An adjustable version is also available, which allows the output to be set anywhere between 1.225 V and 5.0 V. An enable function that allows external circuits to turn on and turn off the ADP1720 output is available. For automatic startup, the enable (EN) pin can be connected directly to the input rail.

## 50 mA, High Voltage,

## Micropower Linear Regulator

ADP1720-EP

## TYPICAL APPLICATION CIRCUITS

Figure 1. ADP1720-EP with Fixed Output Voltage, 5.0 V

<!-- image -->

Figure 2. ADP1720-EP with Adjustable Output Voltage, 1.225 V to 5.0 V

<!-- image -->

The ADP1720-EP is optimized for stable operation with small 1 µF ceramic output capacitors, allowing for good transient performance while occupying minimal board space.

The ADP1720-EP operates from -55°C to +125°C and uses current limit protection and thermal overload protection circuits to prevent damage to the device in adverse conditions.

Available in a small MSOP package, the ADP1720-EP provides a compact solution with low thermal resistance.

Additional application and technical information can be found in the ADP1720 data sheet.

## ADP1720-EP

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Enhanced Product Features ............................................................ 1 |
| Applications....................................................................................... 1 |
| Typical Application Circuits............................................................ 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Absolute Maximum Ratings............................................................ 5 |
| REVISION HISTORY 6 /12-Rev. 0 to Rev.A |
| Changes to Ordering Guide.......................................................... 12 |

2/11-Revision 0: Initial Version

| Thermal Resistance.......................................................................5 |
| - |
| ESD Caution...................................................................................5 |
| Pin Configurations and Function Descriptions............................6 |
| Typical Performance Characteristics ..............................................7 |
| Applications Information.............................................................. 10 |
| Thermal Considerations............................................................ 10 |
| Outline Dimensions....................................................................... 12 |
| Ordering Guide .......................................................................... 12 |

## SPECIFICATIONS

VIN = 12 V, I OUT = 100 µA, C IN = C OUT = 1 µF, T A = 25°C, unless otherwise noted.

Table 1.

| Parameter | Symbol | Conditions | Min | Typ | Max | Unit |  |  |  |  |  |  |  |  |  |  |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| INPUTVOLTAGE RANGE | V IN | T = -55°C to | 4 |  | 28 | V |  |  |  |  |  |  |  |  |  |  |
| OPERATING SUPPLY CURRENT | I GND | J +125°C I OUT = 0 µA I OUT = 0 µA,V IN =V OUT + 0.5V or 4V (whichever is greater), T J = -55°C to +125°C I OUT = 100 µA I OUT =100µA,V IN =V OUT +0.5V or 4V (whichever is greater), T J = -55°C to +125°C I OUT =1mA I OUT = 1 mA,V IN =V OUT + 0.5V or 4V (whichever is greater), T J = -55°C to +125°C I OUT =10mA I OUT =10mA,V IN =V OUT + 0.5V or 4V (whichever is greater), T J = -55°C to +125°C 100 µA < I OUT < 50 mA,V IN =V OUT + 0.5V or 4V (whichever is greater), T J = -55°C to +125°C | 28 35 74 | 300 1185 | 80 120 340 900 2115 | µA µA µA µA µA µA µA µA µA |  |  |  |  |  |  |  |  |  |  |
| SHUTDOWNCURRENT | I GND-SD | EN = GND EN = GND, T J = -55°C to +125°C |  | 0.7 | 1.7 | µA µA |  |  |  |  |  |  |  |  |  |  |
| OUTPUT |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Fixed Output Voltage Accuracy Adjustable Output 1 | V OUT | I OUT = 100 µA 100 µA < I OUT <50mA 100 µA < I OUT < 50 mA,T J = -55°C to +125°C I OUT = 100 µA 100 µA < I OUT <50mA | -0.5 -1 -2 1.2188 | 1.2250 | +0.5 +1 +2 | % % % V V |  | Accuracy |  |  | Voltage | V OUT |  |  |  |  |
| REGULATION Line Regulation | kHz) OUT NOISE | 100 µA < I OUT < 50 mA,T J = -55°C to +125°C V OUT = 1.6 V, C OUT = 1 µF V OUT = 1.6 V, C OUT = 10 µF 28V, T J | 1.2127 1.2005 -0.02 | 146 124 340 266 0.001 | 1.2311 1.2372 C OUT = 1 µF C OUT = 10 µF + 0.5 V) to <50mA | rms rms µV rms µV rms = -55°C to +125°C +0.02 %/V %/mA | to |  |  |  | Noise (10 Hz Regulation | ∆V OUT ∆V | 100 2 | Load | V OUT = 5V, V OUT = 5V, /∆V IN V IN = (V OUT /∆I 1mA<I | 1.2495 V µV µV |
| DROPOUTVOLTAGE 3 | V DROPOUT | 1mA<I OUT < 50 mA,T J = -55°C to +125°C I OUT =10mA I OUT = 10 mA,T J = -55°C to +125°C | 55 275 |  | 0.005 105 | %/mA mV mV mV |  |  |  |  |  |  |  |  |  |  |
|  |  | I OUT =50mA I OUT = 50 mA,T J = -55°C to +125°C |  |  | 480 | mV |  |  |  |  |  |  |  |  |  |  |
| CURRENT LIMITTHRESHOLD | I LIMIT |  | 55 90 | 150 | 140 | ° C | Shutdown |  | 5 |  | THERMALCHARACTERISTICS Thermal | TS SD |  |  | T J rising | mA |
| Threshold Thermal Shutdown Hysteresis | TS |  |  | 15 |  | ° C |  |  |  |  |  |  |  |  |  |  |
|  | SD-HYS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| EN CHARACTERISTICS EN Input | IH | 4V≤V IN ≤ 28V | 1.8 |  | 1 | V V |  |  |  |  |  | V |  |  |  |  |
| Logic High | V IL | 4V≤V IN ≤ 28V EN = GND | 0.1 |  |  | 0.4 µA µA |  |  |  |  | Logic Low |  |  |  |  |  |
| INPUT BIAS CURRENT | V I-LEAKAGE |  |  |  |  |  |  | Current |  |  | Leakage |  |  |  |  |  |
|  | ADJ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| ADJ |  |  | 30 |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | 100 | nA |  |  |  |  |  |  |  |  |  |  |
|  | I-BIAS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  | 0.5 |  |  |  |  |  |  |  |  |  |  |  |  |
| TIME (ADP1720-EP |  |  |  | 200 |  |  |  |  |  | 4 |  | t START-UP |  | START-UP |  | µs |
| ADJUSTABLE) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |
|  |  | EN = IN |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

## ADP1720-EP

| Parameter | Symbol | Conditions | Typ | Unit |
| - | - | - | - | - |
| POWERSUPPLYREJECTIONRATIO | PSRR | f = 120 Hz,V IN = 8V,V OUT = 1.6V | -90 | dB |
|  |  | f = 1 kHz,V IN = 8V,V OUT = 1.6V | -80 | dB |
|  |  | f = 10 kHz,V IN = 8V,V OUT = 1.6V | -60 | dB |
|  |  | f = 120 Hz,V IN = 8V,V OUT = 5V | -83 | dB |
|  |  | f = 1 kHz,V IN = 8V,V OUT =5V | -70 | dB |
|  |  | f = 10 kHz,V IN = 8V,V OUT = 5V | -50 | dB |

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| IN toGND | -0.3V to +30V |
| OUT toGND | -0.3V to IN or +6V (whichever is less) |
| EN toGND | -0.3V to +30V |
| ADJ toGND | -0.3V to +6V |
| Storage Temperature Range | -65°C to +150°C |
| Operating Junction Temperature Range | -55°C to +125°C |
| Soldering Conditions | JEDEC J-STD-020 |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## THERMAL RESISTANCE

θJA is specified for the worst-case conditions, that is, a device soldered in a circuit board for surface-mount packages.

## Table 3. Thermal Resistance

| PackageType | θ JA | θ JC | Unit |
| - | - | - | - |
| 8-Lead MSOP | 246 | 66 | °C/W |

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATIONS AND FUNCTION DESCRIPTIONS

Figure 3. 8-Lead MSOP Pin Configuration-Fixed Output Voltage

<!-- image -->

## Table 4. Pin Function Descriptions

<!-- image -->

Figure 4. 8-Lead MSOP Pin Configuration-Adjustable Output Voltage

| Pin No. | Pin No. |  |  |
| - | - | - | - |
| Fixed | Adjustable | Mnemonic | Description |
| 1 | N/A | GND | This pin is internally connected to ground. |
| N/A | 1 | ADJ | Adjust. A resistor divider from OUT to ADJ sets the output voltage. |
| 2 | 2 | IN | Regulator Input Supply. Bypass IN to GNDwith a 1 µF or greater capacitor. |
| 3 | 3 | OUT | Regulated Output Voltage. Bypass OUTto GNDwith a 1 µF or greater capacitor. |
| 4 | 4 | EN | Enable Input. Drive EN high to turn on the regulator; drive it low to turn off the regulator. For automatic startup, connect EN to IN. |
| 5 | 5 | GND | Ground. |
| 6 | 6 | GND | Ground. |
| 7 | 7 | GND | Ground. |
| 8 | 8 | GND | Ground. |

## TYPICAL PERFORMANCE CHARACTERISTICS

VIN = 12 V, V OUT = 5 V, I OUT = 100 µA, C IN = C OUT = 1 µF, T A = 25°C, unless otherwise noted.

<!-- image -->

Figure 5. Output Voltage vs. Junction Temperature

<!-- image -->

Figure 6. Output Voltage vs. Load Current

Figure 7. Output Voltage vs. Input Voltage

<!-- image -->

Figure 8. Ground Current vs. Junction Temperature

<!-- image -->

09723-009

Figure 9. Ground Current vs. Load Current

<!-- image -->

Figure 10. Ground Current vs. Input Voltage

<!-- image -->

<!-- image -->

Figure 11. Dropout Voltage vs. Load Current

<!-- image -->

Figure 12. Output Voltage vs. Input Voltage (in Dropout)

Figure 13. Ground Current vs. Input Voltage (in Dropout)

<!-- image -->

Figure 14. Power Supply Rejection Ratio vs. Frequency (1.6 V Adjustable Output)

<!-- image -->

<!-- image -->

Figure 15. Power Supply Rejection Ratio vs. Frequency (5.0 V Fixed Output)

Figure 16. Load Transient Response

<!-- image -->

Figure 17. Line Transient Response

<!-- image -->

09723-018

Figure 18. Start-Up Time

<!-- image -->

## APPLICATIONS INFORMATION

## THERMAL CONSIDERATIONS

To guarantee reliable operation, the junction temperature of the ADP1720-EP must not exceed 125°C. To ensure that the junction temperature stays below this maximum value, the user needs to be aware of the parameters that contribute to junction temperature changes. These parameters include ambient temperature, power dissipation in the power device, and thermal resistances between the junction and ambient air (θ JA ). The θ JA number is dependent on the package assembly compounds used and the amount of copper to which the GND pins of the package are soldered on the PCB. Table 5 shows typical θ JA values of the 8-lead MSOP package for various PCB copper sizes.

## Table 5. Typical θ JA Values for ADP1720-EP

| Copper Size(mm 2 ) | θ JA (°C/W) |
| - | - |
| 25 | 246 |
| 50 | 216 |
| 100 | 186 |
| 300 | 178 |
| 500 | 169 |

The junction temperature of the ADP1720-EP can be calculated from the following equation:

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

As shown in Equation 5, for a given ambient temperature, input-to-output voltage differential, and continuous load current, there exists a minimum copper size requirement for the PCB to ensure that the junction temperature does not rise above 125°C. Figure 19 to Figure 24 show junction temperature calculations for different ambient temperatures, load currents, VIN to V OUT differentials, and areas of PCB copper for the ADP1720-EP.

<!-- image -->

Figure 19. 500 mm 2 of PCB Copper, T A = 25°C

Figure 20. 300 mm 2 of PCB Copper, T A = 25°C

<!-- image -->

Figure 21. 100 mm 2 of PCB Copper, T A = 25°C

<!-- image -->

Figure 22. 25 mm 2 of PCB Copper, T A = 25°C

<!-- image -->

09723-026

<!-- image -->

Figure 23. 500 mm 2 of PCB Copper, T A = 50°C

<!-- image -->

Figure 24. 300 mm 2 of PCB Copper, T A = 50°C

Figure 25. 100 mm2 of PCB Copper, TA = 50°C

<!-- image -->

Figure 26. 25 mm2 of PCB Copper, TA = 50°C

<!-- image -->

## OUTLINE DIMENSIONS

## ORDERING GUIDE

<!-- image -->

Figure 27. 8-Lead Mini Small Outline Package [MSOP]

(RM-8)

Dimensions shown in millimeters

| Model 1 | Temperature Range | Output Voltage (V) | Package Description | Package Option | Branding |
| - | - | - | - | - | - |
| ADP1720TRMZ5-EP | -55°C to +125°C | 5 | 8-Lead MSOP | RM-8 | LKU |
| ADP1720TRMZ5-EP-R7 | -55°C to +125°C | 5 | 8-Lead MSOP | RM-8 | LKU |
| ADP1720TRMZ3.3-EP | -55°C to +125°C | 3.3 | 8-Lead MSOP | RM-8 | LKT |
| ADP1720TRMZ3.3-EPR7 | -55°C to +125°C | 3.3 | 8-Lead MSOP | RM-8 | LKT |
| ADP1720TRMZ-EP | -55°C to +125°C | 1.225 to 5 | 8-Lead MSOP | RM-8 | LG2 |
| ADP1720TRMZ-EP-R7 | -55°C to +125°C | 1.225 to 5 | 8-Lead MSOP | RM-8 | LG2 |

<!-- image -->