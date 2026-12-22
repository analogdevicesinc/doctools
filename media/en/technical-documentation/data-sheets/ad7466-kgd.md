<!-- lastmod 2015-12-01 -->
<!-- image -->

## Known Good Die

## FEATURES

Specified for VDD of 1.6 V to 3.6 V Low power

0.62 mW typical at 100 kSPS with 3 V supplies 0.48 mW typical at 50 kSPS with 3.6 V supplies 0.12 mW typical at 100 kSPS with 1.6 V supplies Fast throughput rate: 200 kSPS Wide input bandwidth: 71 dB SNR at 30 kHz input frequency Flexible power/serial clock speed management No pipeline delays High speed serial interface SPI/QSPI™/MICROWIRE™/DSP compatible

Automatic power-down Power-down mode: 8 nA typical

## APPLICATIONS

Battery-powered systems Medical instruments Remote data acquisition Isolated data acquisition

## GENERAL DESCRIPTION

The AD7466-KGD 1  are 12-bit, high speed, low power, successive approximation analog-to-digital converter (ADC). The part operates from a single 1.6 V to 3.6 V power supply and features throughput rates up to 200 kSPS with low power dissipation. The part contains a low noise, wide bandwidth track-and-hold amplifier, which can handle input frequencies in excess of 3 MHz.

The conversion process and data acquisition are controlled using CS and the serial clock, allowing the device to interface with microprocessors or DSPs. The input signal is sampled on the falling edge of CS, and the conversion is also initiated at this point. There are no pipeline delays associated with the part.

The reference for the part is taken internally from VDD. This allows the widest dynamic input range to the ADC. Thus, the analog input range for the part is 0 V to VDD. The conversion rate is determined by the SCLK.

1 Protected by U.S. Patent No. 6,681,332.

## 1.6 V, Micropower 12-Bit ADC

[AD7466-KGD](http://www.analog.com/AD7466-KGD?doc=AD7466-KGD.pdf)

## FUNCTIONAL BLOCK DIAGRAM

10315-001

<!-- image -->

## PRODUCT HIGHLIGHTS

1. Specified for supply voltages of 1.6 V to 3.6 V .
2. High throughput rate with low power consumption. Power consumption in normal mode of operation at 100 kSPS and 3 V is 0.9 mW maximum.
3. Flexible power/serial clock speed management. The conversion rate is determined by the serial clock, allowing the conversion time to be reduced through increases in the serial clock speed. Automatic power-down after conversion allows the average power consumption to be reduced when in power-down. Current consumption is 0.1 µA maximum and 8 nA typically when in power-down.
4. Reference derived from the power supply.
5. No pipeline delay.
6. The part features a standard successive approximation ADC with accurate control of conversions via a CS input.

## AD7466-KGD

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Product Highlights ........................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Timing Specifications .................................................................. 5 |

## REVISION HISTORY

## 10/14-Rev. 0 to Rev. A

Change to Bond Pad Composition Value, Table 5 ....................... 9

11/11-Revision 0: Initial Version

| Timing Examples...........................................................................6 |
| - |
| Absolute Maximum Ratings ............................................................7 |
| ESD Caution...................................................................................7 |
| Pin Configuration and Function Descriptions..............................8 |
| Outline Dimensions..........................................................................9 |
| Die Specifications and Assembly Recommendations ..............9 |
| Ordering Guide .............................................................................9 |

## SPECIFICATIONS

VDD = 1.6 V to 3.6 V, fSCLK = 3.4 MHz, fSAMPLE = 100 kSPS, unless otherwise noted. TA = TMIN to TMAX, unless otherwise noted. The temperature range for the AD7466-KGD version is -40°C to +85°C.

Table 1.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| DYNAMIC PERFORMANCE |  |  |  |  | f IN = 30 kHz sine wave |
| Signal-to-Noise and Distortion (SINAD) | 69 |  |  | dB | 1.8V≤V DD ≤ 2V |
|  | 70 |  |  | dB | 2.5V≤V DD ≤ 3.6V |
|  | 70 |  |  | dB | 1.8V≤V DD ≤ 2V |
| Signal-to-Noise Ratio (SNR) |  | 71 |  |  | 1.8V≤V DD ≤ 2V |
|  |  |  |  | dB dB | 2.5V≤V DD ≤ 3.6V |
| Total Harmonic Distortion (THD) Peak Harmonic or Spurious Noise (SFDR) Intermodulation Distortion (IMD) | 71 | 70.5 |  | dB | V DD = 1.6V |
| Second-Order Terms Third-Order Terms Aperture Delay Aperture Jitter Full Power Bandwidth |  |  |  | dB ns ps |  |
|  |  | -83 -85 |  |  |  |
|  |  | -84 -86 |  | dB dB dB | fa = 29.1 kHz, fb = 29.9 kHz |
|  |  |  |  | Bits LSB LSB LSB | At 3 dB, 2.5V≤V DD ≤ 3.6V At 3 dB, 1.6V≤V DD ≤ 2.2V |
| Integral Nonlinearity Differential Nonlinearity |  | 10 40 |  | V µA pF | At 0.1 dB, 2.5V≤V DD ≤ 3.6V At 0.1 dB, 1.6V≤V DD ≤ 2.2V Maximum specifications apply as typical whenV DD = 1.6V |
| Offset Error DC Leakage Current |  | 3.2 | ±1.5 ±1 V DD ±1 | V V V µA |  |
|  |  | 1.9 |  | MHz MHz |  |
|  |  | 750 |  | kHz |  |
|  |  | 450 |  | kHz |  |
| Resolution |  |  |  |  | figures |
| DC ACCURACY |  | 12 | -0.9/+1.5 |  | Guaranteed no missed codes to 12 bits |
| Total Unadjusted Error ANALOG INPUT Input Voltage Range Input Capacitance LOGIC INPUTS Input HighVoltage,V INH | 0.7×V DD 2 | 20 | 10 | V V pF | 1.6V≤V DD < 2.7V 2.7V≤V DD ≤ 3.6V 1.8V≤V DD < 2.7V 2.7V≤V DD ≤ 3.6V Typically 20 nA,V IN = 0V orV DD |
| Input Current, I IN , SCLK Pin Input Current, I IN , CS Pin Input Capacitance, C IN LOGIC OUTPUTS Output HighVoltage,V OH |  | ±1 | 0.3×V DD 0.8 ±1 | µA | Sample tested at 25°C to ensure compliance |
| (TUE) Input LowVoltage,V INL | 0 |  | 0.2×V DD |  | 1.6V≤V DD < 1.8V |
| Gain Error |  |  | ±1 ±2 | LSB LSB | SOURCE DD |
|  |  |  |  |  | I = 200 µA,V = 1.6V to 3.6V I SINK = 200 µA |
|  |  |  |  | pF |  |
| Floating-State Output Capacitance Output Coding |  |  | 10 |  |  |
|  |  |  | 0.2 ±1 |  |  |
| OL Floating-State Leakage Current |  |  |  | V µA |  |
| Output LowVoltage,V | V DD -0.2 |  |  | V |  |
|  | Straight |  |  |  |  |
|  |  |  | binary |  |  |
|  |  | (natural) |  |  |  |

## AD7466-KGD

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| CONVERSION RATE |  |  |  |  |  |
| Conversion Time |  |  | 4.70 | µs | 16 SCLK cycles with SCLK at 3.4MHz |
| Throughput Rate |  |  | 200 | kSPS |  |
| POWER REQUIREMENTS |  |  |  |  |  |
| V DD | 1.6 |  | 3.6 | V |  |
| I DD |  |  |  |  | Digital inputs = 0V orV DD |
| Normal Mode (Operational) |  |  | 300 | µA | V DD = 3V, f SAMPLE = 100 kSPS |
|  |  | 110 |  | µA | V DD = 3V, f SAMPLE = 50 kSPS |
|  |  | 20 |  | µA | V DD = 3V, f SAMPLE = 10 kSPS |
|  |  |  | 240 | µA | V DD = 2.5 V, f SAMPLE = 100 kSPS |
|  |  | 80 |  | µA | V DD = 2.5 V, f SAMPLE = 50 kSPS |
|  |  | 16 |  | µA | V DD = 2.5 V, f SAMPLE = 10 kSPS |
|  |  |  | 165 | µA | V DD = 1.8 V, f SAMPLE = 100 kSPS |
|  |  | 50 |  | µA | V DD = 1.8 V, f SAMPLE = 50 kSPS |
|  |  | 10 |  | µA | V DD = 1.8 V, f SAMPLE = 10 kSPS |
| Power-Down Mode |  |  | 0.1 | µA | SCLK on or off, typically 8 nA |
| Power Dissipation |  |  |  |  |  |
| Normal Mode (Operational) |  |  | 0.9 | mW | V DD = 3V, f SAMPLE = 100 kSPS |
|  |  |  | 0.6 | mW | V DD = 2.5 V, f SAMPLE = 100 kSPS |
|  |  |  | 0.3 | mW | V DD = 1.8 V, f SAMPLE = 100 kSPS |
| Power-Down Mode |  |  | 0.3 | µW | V DD = 3V |

## TIMING SPECIFICATIONS

For all devices, VDD = 1.6 V to 3.6 V; TA = TMIN to TMAX, unless otherwise noted. Sample tested at 25°C to ensure compliance. All input signals are specified with tr = tf = 5 ns (10% to 90% of VDD) and timed from a voltage level of 1.4 V .

## Table 2.

Figure 2. Load Circuit for Digital Output Timing Specifications

| Parameter | Limit atT MIN ,T MAX | Unit | Description |
| - | - | - | - |
| f SCLK | 3.4 10 20 | MHz max kHz min kHz min | Mark/space ratio for the SCLK input is 40/60 to 60/40. 1.6V≤V DD ≤ 3V; minimum f SCLK at which specifications are guaranteed. V DD = 3.3 V; minimum f SCLK at which specifications are guaranteed. |
| t CONVERT Acquisition Time | 16 × t SCLK |  | Acquisition time/power-up time from power-down. The acquisition time is the time required for the part to acquire a full-scale step input value within ±1 LSB or a 30 kHz ac input value within ±0.5 LSB. |
|  | 780 | ns max | V DD = 1.6 V. |
|  | 640 | ns max | 1.8V≤V DD ≤ 3.6 V. |
| t QUIET | 10 | ns min | Minimum quiet time required between bus relinquish and the start of the next conversion. |
| t 1 | 10 | ns min | Minimum CS pulse width. |
| t 2 | 55 | ns min | CS to SCLK setup time. IfV DD = 1.6V and f SCLK = 3.4 MHz, t 2 has to be 192 ns minimum in order to meet the maximum figure for the acquisition time. |
| t 3 | 55 | ns max | Delay from CS until SDATA is three-state disabled. Measured with the load circuit in Figure 2 and defined as the time required for the output to cross theV IH orV IL voltage. |
| t 4 | 140 | ns max | Data access time after SCLK falling edge. Measured with the load circuit in Figure 2 and defined as the time required for the output to cross theV IH orV IL voltage. |
| t 5 | 0.4 t SCLK | ns min | SCLK low pulse width. |
| t 6 | 0.4 t SCLK | ns min | SCLK high pulse width. |
| t 7 | 10 | ns min | SCLK to data valid hold time. Measured with the load circuit in Figure 2 and defined as the time required for the output to cross theV IH orV IL voltage. |
| t 8 | 60 | ns max | SCLK falling edge to SDATA three-state. t 8 is derived from the measured time taken by the data outputs to change 0.5V when loaded with the circuit in Figure 2. The measured number is then extrapolated back to remove the effects of charging or discharging the 50 pF capacitor. This means that the time, t 8 , quoted in the timing characteristics, is the true bus relinquish time of the part, and is independent of the bus loading. |
|  | 7 | ns min | SCLK falling edge to SDATA three-state. |

<!-- image -->

## TIMING EXAMPLES

Figure 3 shows some of the timing parameters from Table 2 in the Timing Specifications section.

## Timing Example 1

As shown in Figure 3, fSCLK = 3.4 MHz and a throughput of 100 kSPS gives a cycle time of tCONVERT + t8 + tQUIET = 10 µs. Assuming VDD = 1.8 V, tCONVERT = t2 + 15(1/fSCLK) = 55 ns + 4.41 µs = 4.46 µs, and t8 = 60 ns maximum, then tQUIET = 5.48 µs, which satisfies the requirement of 10 ns for tQUIET. The part is fully powered up and the signal is fully acquired at Point A. This means that the acquisition/power-up time is t2 + 2(1/fSCLK) = 55 ns + 588 ns = 643 ns, satisfying the maximum requirement of 640 ns for the power-up time.

## Timing Example 2

The AD7466-KGD can also operate with slower clock frequencies. As shown in Figure 3, assuming VDD = 1.8 V , fSCLK = 2 MHz, and a throughput of 50 kSPS gives a cycle time of tCONVERT + t8 + tQUIET = 20 µs. With tCONVERT = t2 + 15(1/fSCLK) = 55 ns + 7.5 µs = 7.55 µs, and t8 = 60 ns maximum, this leaves tQUIET to be 12.39 µs, which satisfies the requirement of 10 ns for tQUIET. The part is fully powered up and the signal is fully acquired at Point A, which means the acquisition/power-up time is t2 + 2(1/fSCLK) = 55 ns + 1 µs = 1.05 µs, satisfying the maximum requirement of 640 ns for the power-up time. In this example and with other slower clock values, the part is fully powered up and the signal already acquired before the third SCLK falling edge; however, the trackand-hold does not go into hold mode until that point. In this example, the part can be powered up and the signal can be fully acquired at approximately Point B in Figure 3.

Figure 3. AD7466-KGD Serial Interface Timing Diagram Example

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted. Transient currents of up to 100 mA do not cause SCR latch-up.

## Table 3.

| Parameter | Rating |
| - | - |
| V DD toGND | -0.3V to +7V |
| Analog Input Voltage toGND | -0.3V toV DD + 0.3V |
| Digital Input Voltage toGND | -0.3V to +7V |
| Digital Output Voltage toGND | -0.3V toV DD + 0.3V |
| Input Current to any Pin Except Supplies | ±10mA |
| Operating Temperature Range | -40°C to +85°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature | 150°C |
| Lead Temperature, Soldering |  |
| Vapor Phase (60 sec) | 215°C |
| Infrared (15 sec) | 220°C |
| ESD | 3.5 kV |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

Figure 4. Pad Configuration

| PadNo. | X-Axis(µm) | Y-Axis(µm) | Mnemonic | PadType | Description |
| - | - | - | - | - | - |
| 1 | -173 | +634 | CS | Single | Chip Select. Active low logic input.This input provides the dual function of initiating conversions on the devices and frames the serial data transfer. |
| 2 | -173 | +494 | SDATA | Single | Data Out. Logic output.The conversion result from the AD7466-KGD is provided onthis output as a serial data stream.The bits are clockedouton the falling edge of the SCLK input.The data stream from the AD7466-KGD consists of four leading zeros followed by the 12 bits of conversion data, provided MSB first. |
| 3 | -187 | -600 | SCLK | Single | Serial Clock. Logic input. SCLK provides the serial clock for accessing data from the parts. This clock input is also used as the clock source for the conversion process of the parts. |
| 4 | +187 | -600 | V IN | Single | Analog Input. Single-ended analog input channel. The input range is 0V toV DD . |
| 5A | +173 | +447.6 | GND | Double | Analog Ground. Ground reference point for all circuitry on the devices. All analog input signals should be referred to this GNDvoltage. |
| 5B | +173 | +489.6 | GND | Double | Analog Ground. Ground reference point for all circuitry on the devices. All analog input signals should be referred to this GNDvoltage. |
| 6A | +173 | +637.6 | V DD | Double | Power Supply Input.TheV DD range for the devices is from 1.6V to 3.6 V. |
| 6B | +173 | +679.6 | V DD | Double | Power Supply Input.TheV DD range for the devices is from 1.6V to 3.6 V. |

## Table 4. Pad Function Descriptions

## OUTLINE DIMENSIONS

<!-- image -->

## DIE SPECIFICATIONS AND ASSEMBLY RECOMMENDATIONS

## Table 5. Die Specifications

| Parameter | Value | Unit |
| - | - | - |
| Chip Size | 660 (x) × 2015 (y) | µm |
| Scribe Line Width | 120 (x) × 170 (y) | µm |
| Die Size | 880 (x) × 2185 (y) | µm |
| Thickness | 500 | µm |
| Backside | Silicon | Not applicable |
| Passivation | Nitride | Not applicable |
| Bond Pads (Minimum Size) | 76 × 76 | µm |
| Bond Pad Composition | 99.5% Al, 0.5% Cu | % |
| ESD | 3.5 | kV |

## Table 6. Assembly Recommendations

| Assembly Component | Recommendation |
| - | - |
| Die Attach | Epoxy adhesive |
| Bonding Method | Gold ball or aluminum wedge |
| Bonding Sequence | Five First |

## ORDERING GUIDE

| Model | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| AD7466-KGD-DF | -40°C to +85°C | 6-Pad Bare Die [CHIP] | C-6-4 |

<!-- image -->