<!-- lastmod 2018-02-02 -->
<!-- image -->

## Known Good Die

## FEATURES

8-channel, configurable ADC/DAC/GPIO Configurable as any combination of

8 × 12-bit DAC channels

8 × 12-bit ADC channels

8 × general-purpose digital input/output pins

Integrated temperature sensor SPI interface

## APPLICATIONS

Control and monitoring General-purpose analog and digital inputs/outputs

## GENERAL DESCRIPTION

The AD5592R-1-KGD has eight I/Ox pins (I/O0 to I/O7) that can be independently configured as digital-to-analog converter (DAC) outputs, analog-to-digital converter (ADC) inputs, digital outputs, or digital inputs. When an I/Ox pin is

## 8-Channel, 12-Bit, Configurable ADC/DAC with On-Chip Reference, SPI Interface

[AD5592R-1-KGD](http://analog.com/AD5592R?doc=AD5592R-1-kgd.pdf)

configured as an analog output, it is driven by a 12-bit DAC. The output range of the DAC is 0 V to VREF or 0 V to 2 × VREF. When an I/Ox pin is configured as an analog input, it is connected to a 12-bit ADC via an analog multiplexer. The input range of the ADC is 0 V to VREF or 0 V to 2 × VREF. The ADC has a total throughput rate of 400 kSPS. The I/Ox pins can also be configured as digital, general-purpose input or output (GPIO) pins. The state of the GPIO pins can be set or read back by accessing the GPIO write data register or the GPIO read configuration register, respectively, via a serial peripheral interface (SPI) write or read operation.

Additional application and technical information can be found in the AD5592R data sheet.

Known good die (KGD): these die are fully guaranteed to data sheet specifications.

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

## [AD5592R-1-KGD](http://analog.com/AD5592R?doc=AD5592R-1-kgd.pdf)

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Functional Block Diagram.......................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Timing Characteristics ................................................................ 6 |

## REVISION HISTORY

2/2018-Revision 0: Initial Version

| Absolute Maximum Ratings ............................................................7 |  |
| - | - |
| ESD Caution...................................................................................7 |  |
| Pin Configuration and Function Descriptions..............................8 |  |
| Outline Dimensions....................................................................... | 10 |
| Die Specifications and Assembly Recommendations ........... | 10 |
| Ordering Guide .......................................................................... | 10 |

## SPECIFICATIONS

VDD = 2.7 V to 5.5 V , VREF = 2.5 V (external), RL = 2 kΩ to GND, CL = 200 pF to GND, TA = TMIN to TMAX, temperature range = -40°C to +105°C, unless otherwise noted.

Table 1.

| Parameter | Min | Typ | Max | Unit 1 | Test Conditions/Comments |
| - | - | - | - | - | - |
| ADC PERFORMANCE |  |  |  |  | f IN = 10 kHz sine wave |
| Resolution |  | 12 |  | Bits |  |
| Input Range | 0 |  | V REF | V | When using the internal ADC buffer, there is a dead band of 0V to5mV |
|  | 0 |  | 2×V REF | V |  |
| Integral Nonlinearity (INL) | -2 |  | +2 | LSB |  |
| Differential Nonlinearity (DNL) | -1 |  | +1 | LSB |  |
| Offset Error |  |  | ±5 | mV |  |
| Gain Error |  |  | 0.3 | %FSR |  |
| Throughput Rate |  |  | 400 | kSPS |  |
| Track Time (t TRACK ) | 500 |  |  | ns |  |
| Conversion Time (t CONV ) |  |  | 2 | µs dB |  |
| Signal-to-Noise Ratio (SNR) |  | 69 |  |  | V DD = 2.7 V, input range = 0V toV REF |
|  |  | 67 |  | dB | V DD = 3.3 V, input range = 0V toV REF |
|  |  | 61 |  | dB | V DD = 5.5 V, input range = 0V to2×V REF |
| Signal-to-Noise-and-Distortion (SINAD) Ratio |  | 69 |  | dB | V DD = 2.7 V, input range = 0V toV REF |
|  |  | 67 60 |  | dB dB | V DD = 3.3 V, input range = 0V toV REF V DD = 5.5 V, input range = 0V to2×V REF |
| Total Harmonic Distortion (THD) |  | -91 |  | dB | V DD = 2.7 V, input range = 0V toV REF |
|  |  | -89 |  | dB | V DD = 3.3 V, input range = 0V toV REF |
|  |  | -72 |  | dB | V DD = 5.5 V, input range = 0V to2×V REF |
| Peak Harmonic or Spurious Noise (SFDR) |  | 91 |  | dB | V DD = 2.7 V, input range = 0V toV REF |
|  |  | 91 |  | dB | V DD = 3.3 V, input range = 0V toV REF |
| Aperture Delay |  | 15 |  | ns | V DD = 3V |
|  |  | 12 |  | ns | V DD = 5V |
| Aperture Jitter |  | 50 |  | ps |  |
| Isolation |  |  |  |  | f IN = 5 kHz |
| Channel-to-Channel |  | -95 |  | dB |  |
|  |  |  |  |  | At 3 dB |
| Full Power Bandwidth |  | 8.2 |  | MHz |  |
|  |  | 1.6 |  | MHz | At 0.1 dB |
| DAC PERFORMANCE 2 |  |  |  |  |  |
| Resolution |  | 12 |  | Bits |  |
| Output Range | 0 |  | V REF | V |  |
| Integral Nonlinearity (INL) | 0 -1 |  | 2×V REF +1 | V LSB |  |
| Differential Nonlinearity (DNL) | -1 |  | +1 | LSB |  |
| Offset Error | -3 |  | +3 | mV |  |
| Offset Error Drift |  | 8 |  | µV/°C |  |
| Gain Error |  |  | ±0.2 | %FSR | Output range = 0V toV REF |
| Zero Code Error |  | 0.65 | ±0.1 2 | %FSR mV | Output range = 0V to2×V REF |
| Total Unadjusted Error |  | ±0.03 | ±0.25 | %FSR | Output range = 0V toV REF |
|  |  | ±0.015 | ±0.1 |  | Output range = 0V to2×V REF |
| Capacitive Load Stability |  |  | 2 | nF | R LOAD =∞ R LOAD = 1 |
|  |  |  | 10 | nF | kΩ |

## [AD5592R-1-KGD](http://analog.com/AD5592R?doc=AD5592R-1-kgd.pdf)

| Parameter | Min | Typ | Max | Unit 1 | Test Conditions/Comments |
| - | - | - | - | - | - |
| Resistive Load | 1 |  |  | kΩ |  |
| Short-Circuit Current |  | 25 |  | mA |  |
| DC Crosstalk | -4 |  | +4 | µV | Duetosingle channel, full-scale output change |
| DC Output Impedance |  | 0.2 |  | Ω |  |
| DCPowerSupplyRejection Ratio (PSRR) |  | 0.15 |  | mV/V | DAC code = midscale,V DD = 3V ± 10% or 5V ± 10% |
| Load Impedance at Rails 3 |  | 25 |  | Ω |  |
| Load Regulation |  | 200 |  | µV/mA | V DD = 5V ± 10%, DAC code = midscale, -10mA≤I OUT ≤+10mA |
|  |  | 200 |  | µV/mA | V DD = 3V ± 10%, DAC code = midscale, -10mA≤I OUT ≤+10mA |
| Power-Up Time |  | 7 |  | µs | Comingout ofpower-downmode,V DD =5V |
| AC SPECIFICATIONS |  |  |  |  |  |
| Slew Rate |  | 1.25 |  | V/µs | Measured from 10% to 90% of full scale |
| Settling Time |  | 6 |  | µs | ¼scale to ¾scale settlingto1LSB |
| DAC Glitch Impulse |  | 2 |  | nV-sec | Measured from 10% to 90% of full scale |
| DAC to DAC Crosstalk |  | 1 |  | nV-sec |  |
| Digital Crosstalk |  | 0.1 |  | nV-sec |  |
| Analog Crosstalk |  | 1 |  | nV-sec |  |
| Digital Feedthrough |  | 0.1 |  | nV-sec |  |
| Multiplying Bandwidth |  | 240 |  | kHz | DACcode=fullscale,outputrange=0VtoV REF |
| OutputVoltage Noise Spectral Density |  | 200 |  | nV/√Hz | DAC code = midscale, output range = 0V to 2×V REF , measured at 10 kHz |
| Signal-to-Noise Ratio (SNR) |  | 81 |  | dB |  |
| Peak Harmonic or Spurious Noise (SFDR) |  | 77 |  | dB |  |
| Signal-to-Noise-and-Distortion (SINAD) Ratio |  | 74 |  | dB |  |
| Total Harmonic Distortion (THD) |  | -76 |  | dB |  |
| REFERENCE INPUT |  |  |  |  |  |
| V REF Input Voltage | 1 |  | V DD | V |  |
| DC Leakage Current | -1 |  | +1 | µA | No I/Ox pins configured as DACs |
| Reference Input Impedance |  | 12 |  | kΩ | DAC output range = 0V to2×V REF |
|  |  | 24 |  | kΩ | DAC output range = 0V toV REF |
| REFERENCE OUTPUT |  |  |  |  |  |
| V REF Output Voltage | 2.495 | 2.5 | 2.505 | V | At ambient |
| V REF Temperature Coefficient |  | 20 |  | ppm/°C |  |
| Capacitive Load Stability |  | 5 |  | μF | R L = 2 kΩ |
| Output Impedance |  | 0.15 |  | Ω | V DD = 2.7V |
|  |  | 0.7 |  | Ω | V DD = 5V |
| Output Voltage Noise Density |  | 240 |  | nV/√Hz | At ambient, f = 10 kHz, C |
|  |  |  |  | µV/V | L = 10 nF At ambient, sweepingV DD from 2.7V to 5.5V |
| Line Regulation |  | 20 10 |  | µV/V | At ambient, sweepingV DD from 2.7V to 3.3V |
| Load Regulation |  |  |  |  |  |
| Sourcing |  | 210 |  | µV/mA | At ambient, -5 mA≤load current≤+5mA |
| Sinking |  | 120 |  | µV/mA | At ambient, -5 mA≤load current≤+5mA |
| Output Current Load Capability |  | ±5 |  | mA | V DD ≥ 3V |
| GPIO OUTPUT |  |  |  |  |  |
| I SOURCE , I SINK |  | 1.6 |  | mA |  |
| Output Voltage |  |  |  |  |  |
| High (V OH ) Low (V OL ) | V DD -0.2 |  | 0.4 | V V | I SOURCE =1mA I SOURCE =1mA |

## Known Good Die

## [AD5592R-1-KGD](http://analog.com/AD5592R?doc=AD5592R-1-kgd.pdf)

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| GPIO INPUT |  |  |  |  |  |
| Input Voltage |  |  |  |  |  |
| High (V IH ) | 0.7×V DD |  | 0.3×V | V |  |
| Low (V IL ) |  |  | DD | V |  |
| Input Capacitance |  | 20 |  | pF |  |
| Hysteresis |  | 0.2 |  | V |  |
| Input Current |  | ±1 |  | µA |  |
| LOGIC INPUTS |  |  |  |  |  |
| Input Voltage |  |  |  |  |  |
| High (V INH ) | 0.7×V LOGIC |  |  | V |  |
| Low (V INL ) |  |  | 0.3×V LOGIC | V |  |
| Input Current (I IN ) | -1 |  | +1 | µA | Typically 10 nA |
| Input Capacitance (C IN ) |  |  | 10 | pF |  |
| LOGIC OUTPUT (SDO) |  |  |  |  |  |
| Output High Voltage ) |  |  |  | V |  |
| (V OH | V LOGIC -0.2 |  |  |  | I SOURCE = 200 µA,V DD = 2.7V to 5. 5V |
| Output LowVoltage (V OL ) |  |  | 0.4 | V | I SINK = 200 µA |
| Floating-State Output Capacitance |  | 10 |  | pF |  |
| TEMPERATURE SENSOR |  |  |  |  |  |
| Resolution |  | 12 |  | Bits |  |
| Operating Range | -40 |  | +105 | °C |  |
| Accuracy |  | ±3 |  | °C | 5 sample averaging |
|  |  |  | 5 | µs | ADC buffer enabled |
| Track Time |  |  | 20 | µs | ADC buffer disabled |
| POWER REQUIREMENTS |  |  |  |  |  |
| V DD | 2.7 |  | 5.5 | V |  |
| I DD |  |  | 2.7 | mA | Digital inputs = 0V orV DD , I/O0 to I/O7 |
|  |  |  |  |  | configured as DACs and ADCs, internal reference on,ADCbufferon,DACcode=0xFFF, rangeis0Vto2×V forDACsandADCs |
| Power-Down Mode |  |  | 3.5 | µA |  |
| V DD = 5V (Normal Mode) |  | 1.6 |  | mA | I/O0 to I/O7 are DACs, internal reference, |
|  |  | 1 |  | mA | gain = 2 I/O0 to I/O7 are DACs, external reference, gain = 2 |
|  |  | 2.4 |  | mA | I/O0 to I/O7 are DACs and sampled by the ADC, internal reference, gain = 2 |
|  |  | 1.1 |  | mA | I/O0 to I/O7 are DACs and sampled by the ADC, external reference, gain = 2 |
|  |  | 1 |  | mA | I/O0 to I/O7 are ADCs, internal reference, gain = 2 |
|  |  | 0.75 |  | mA | I/O0 to I/O7 are ADCs, external reference, gain = 2 |
|  |  | 0.5 |  | mA | I/O0 to I/O7 are general-purpose outputs |
|  |  | 0.5 |  | mA |  |
|  |  |  |  |  | I/O0 to I/O7 are general-purpose inputs |
| V DD = 3V (Normal Mode) |  | 1.1 |  | mA | I/O0 to I/O7 are DACs, internal reference, |
|  |  | 1 |  | mA | gain = 1 I/O0 to I/O7 are DACs, external |
|  |  | 1.1 |  |  | gain = 1 I/O0 to I/O7 are DACs and sampled by the |
|  |  | 0.78 |  | mA mA | ADC, internal reference, gain = 1 |
|  |  |  |  |  | I/O0 to I/O7 are DACs and sampled by the ADC, external reference, gain = 1 |
|  |  | 0.75 |  | mA | I/O0 to I/O7 are ADCs, internal reference, gain = 1 |

## [AD5592R-1-KGD](http://analog.com/AD5592R?doc=AD5592R-1-kgd.pdf)

| Parameter | Min | Typ | Max | Unit 1 | Test Conditions/Comments |
| - | - | - | - | - | - |
|  |  | 0.5 |  | mA | I/O0 to I/O7 are ADCs, external reference, gain = 1 |
|  |  | 0.45 |  | mA | I/O0 to I/O7 are general-purpose outputs |
|  |  | 0.45 |  | mA | I/O0 to I/O7 are general-purpose inputs |
| V LOGIC | 1.62 |  | V DD | V |  |
| I LOGIC |  |  | 3 | µA |  |

- 1 All specifications expressed in decibels are referred to full-scale input (FSR) and tested with an input signal at 0.5 dB below full scale, unless otherwise noted.

2  DC specifications tested with the outputs unloaded, unless otherwise noted. Linearity calculated using a code range of 8 to 4095. There is an upper dead band of 10 mV when VREF = VDD.

- 3 When drawing a load current at either rail, the output voltage headroom with respect to that rail is limited by the 25 Ω typical channel resistance of the output devices. For example, when sinking 1 mA, the minimum output voltage = 25 Ω × 1 mA = 25 mV.

## TIMING CHARACTERISTICS

All input signals are specified with tR = tF = 5 ns (10% to 90% of VDD) and timed from a voltage level of (VIL + VIH)/2; TA = TMIN to TMAX, unless otherwise noted.

## Table 2.

| Parameter | 1.62V≤V LOGIC <3V | 3V≤V LOGIC ≤ 5.5V | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| t 1 | 33 | 20 | ns min | SCLK cycle time, write operation |
|  | 65 | 50 | ns min | SCLK cycle time, read operation |
| t 2 | 16 | 10 | ns min | SCLK high time |
| t 3 | 16 | 10 | ns min | SCLK low time |
| t 4 | 15 | 10 | ns min | SYNC to SCLK falling edge setup time |
|  | 2 | 2 | µs max | SYNC to SCLK falling edge setup time |
| t 5 | 7 | 7 | ns min | Data setup time |
| t 6 | 5 | 5 | ns min | Data hold time |
| t 7 | 15 | 10 | ns min | SCLK falling edge to SYNC rising edge |
| t 8 | 30 | 30 | ns min | Minimum SYNC high time for write operations |
|  | 60 | 60 | ns min | Minimum SYNC high time for register read operations |
| t 9 | 0 | 0 | ns min | SYNC rising edge to next SCLK falling edge |
| t 10 | 56 | 25 | ns max | SCLK rising edge to SDO valid |

15688-003

Figure 2. Load Circuit for Logic Output (SDO) Timing Specifications

<!-- image -->

Figure 3. Timing Diagram

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted. Transient currents of up to 100 mA do not cause SCR latch-up.

## Table 3.

| Parameter | Rating |
| - | - |
| V DD toGND | -0.3V to + 7V |
| V LOGIC toGND | -0.3V to + 7V |
| Analog Input Voltage toGND | -0.3V toV DD + 0.3V |
| Digital Input Voltage toGND | -0.3V toV LOGIC + 0.3V |
| Digital Output Voltage toGND | -0.3V toV LOGIC + 0.3V |
| V REF toGND | -0.3V toV DD + 0.3V |
| Operating Temperature Range | -40°C to +105°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature (T J max) | 150°C |
| Lead Temperature | JEDEC industry standard |
| Soldering | J-STD-020 |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

15688-005

Table 4. Pad Function Descriptions

<!-- image -->

| Pad No. | X-Axis (µm) | Y-Axis (µm) | Mnemonic | Description |
| - | - | - | - | - |
| 1 | -43.545 | 882 | DNC | Do Not Connect. |
| 2 | -457.925 | 882 | V LOGIC | Interface Power Supply. |
| 3 | -542.925 | 882 | DNC | Do Not Connect. |
| 4 | -882 | 585.115 | SYNC | Synchronization. Active low control input. SYNC is the frame synchronization signal for the input data.When SYNC goes low, data is transferred in on the falling edges of the next 16 clocks. |
| 5 | -882 | 500.115 | DNC | Do Not Connect. |
| 6 | -882 | 415.115 | V DD | Power Supply Input. The AD5592R-1-KGD operates from 2.7V to 5.5 V. |
| 7 | -882 | 84.685 | V DD | Power Supply Input. The AD5592R-1-KGD operates from 2.7V to 5.5 V. |
| 8 | -882 | -0.315 | I/O0 | Input/Output 0. This pin can be independently configured as a DAC, ADC, or general-purpose digital input or output. |
| 9 | -882 | -85.355 | I/O1 | Input/Output 1. This pin can be independently configured as a DAC, ADC, or general-purpose digital input or output. |
| 10 | -882 | -456.09 | I/O2 | Input/Output 2. This pin can be independently configured as a DAC, ADC, or general-purpose digital input or output. |
| 11 | -882 | -541.13 | I/O3 | Input/Output 3. This pin can be independently configured as a DAC, ADC, or general-purpose digital input or output. |
| 12 | -542.925 | -882 | V REF | Reference Input/Output. |
| 13 | -457.925 | -882 | V REF | Reference Input/Output. |
| 14 | -43.545 | -882 | V REF | Reference Input/Output. |
| 15 | 41.455 | -882 | SDO | Data Out. Logic output. |
| 16 | 542.65 | -882 | DNC | Do Not Connect. |
| 17 | 882 | -541.09 | I/O4 | Input/Output 4. This pin can be independently configured as a DAC, ADC, or general-purpose digital input or output. |
| 18 | 882 | -456.09 | I/O5 | Input/Output 5. This pin can be independently configured as a DAC, ADC, or general-purpose digital input or output. |
| 19 | 882 | -85.355 | I/O6 | Input/Output 6. This pin can be independently configured as a DAC, ADC, or general-purpose digital input or output. |
| 20 | 882 | -0.315 | I/O7 | Input/Output 7. This pin can be configured as a DAC, ADC, or general-purpose digital input or output. I/O7 can also be configured as a BUSY signal to indicate when an ADC conversion is taking place. |
| 21 | 882 | 84.685 | GND | Ground Reference. |
| 22 | 882 | 450.105 | GND | Ground Reference. |
| 23 | 882 | 535.105 | GND | Ground Reference. |

## Known Good Die

| Pad No. | X-Axis (µm) | Y-Axis (µm) | Mnemonic | Description |
| - | - | - | - | - |
| 24 | 585.145 | 882 | SDI | Data Input. Logic input. |
| 25 | 500.145 | 882 | SDI | Data Input. Logic input. |
| 26 | 415.105 | 882 | SCLK | Serial Clock Input. |
| 27 | 41.455 | 882 | SCLK | Serial Clock Input. |

## OUTLINE DIMENSIONS

<!-- image -->

03-06-2017-A

Figure 5. 27-Pad Bare Die [CHIP] (C-27-1)

Dimensions shown in millimeters

## DIE SPECIFICATIONS AND ASSEMBLY RECOMMENDATIONS

## Table 5. Die Specifications

| Parameter | Value | Unit |
| - | - | - |
| Die Size (Maximum) | 2000 × 2000 | µm |
| Bond Pad (Minimum) | 70 × 70 | µm |
| Thickness | 250 | µm |
| Scribe Line Width | 80 | µm |
| Bond Pad Composition | AlCu (0.5%) | % |
| Passivation Type | Polyimide | Not applicable |
| Backside Bias | GND | Not applicable |

## Table 6. Assembly Recommendations

| Assembly Component | Recommendation |
| - | - |
| Die Attach | Epoxy Adhesive |
| Bonding Method | 1.0 mil, 2N gold wire 1 |

## ORDERING GUIDE

| Model | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| AD5592R-1-KGD-PT | -40°C to +105°C | 27-Pad Bare Die [CHIP] | C-27-1 |

<!-- image -->