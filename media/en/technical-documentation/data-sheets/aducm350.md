<!-- lastmod 2017-05-24 -->
<!-- image -->

Data Sheet

## FEATURES

## Analog performance

160 kSPS, 16-bit, precision analog-to-digital converter (ADC)

4 dedicated voltage measurement channels

8 current measurement channels

Impedance measurement engine

High precision voltage reference

Supply noise rejection filtering

Ultralow leakage configurable switch matrix

12-bit digital-to-analog converter (DAC)

Precision instrumentation amplifier control loop

6-channel CapTouch controller

Temperature sensor

Analog hardware accelerators

Autonomous analog front-end (AFE) controller

Independent sequencer for AFE functions

Direct digital synthesizer (DDS)/arbitrary waveform generator

Receive filters

Complex impedance measurement (DFT) engine

## Processing

16 MHz ARM Cortex-M3 processor

384 kB of embedded flash memory

32 kB system SRAM

16 kB Flash configured EEPROM

## 16-Bit Precision, Low Power Meter On A Chip with Cortex-M3 and Connectivity

[ADuCM350](http://www.analog.com/ADuCM350?doc=ADuCM350.pdf)

Integrated full-speed USB 2.0 controller and PHY Multilayer advanced microcontroller bus architecture (AMBA) bus matrix

Central direct memory access (DMA) controller

Real-time clock (RTC)

General-purpose, wake-up, and watchdog timers

## Communication

Input/output

I 2 S and beeper interface

LCD display controller (parallel and serial)

LCD segment controller

SPI, I 2 C, and UART peripheral interfaces

Programmable GPIOs

## Power

Coin cell battery compatible

2.5 V to 3.6 V active measurement range

Power management unit (PMU)

Power-on reset (POR) and power supply monitor (PSM)

Packages and temperature range

Operating temperature range: -40°C to +85°C

Package: 120-lead, 8 mm × 8 mm CSP\_BGA

## APPLICATIONS

Point-of-care diagnostics

Body-worn devices for monitoring vital signs Amperometric, voltametric, and impedometric measurements

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

## [Document Feedback](https://form.analog.com/Form_Pages/feedback/documentfeedback.aspx?doc=ADuCM350.pdf&product=ADuCM350&rev=B)

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However ,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

## ADuCM350

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| Revision History ............................................................................... 2 |
| General Description......................................................................... 3 |
| Specifications..................................................................................... 4 |
| Analog Front-End Specifications ............................................... 4 |
| Switch Matrix Specifications....................................................... 5 |
| Transimpedance Amplifier Specifications ................................ 6 |
| ADC Specifications ...................................................................... 6 |
| Temperature Sensor Specifications ............................................ 6 |
| CapTouch....................................................................................... 6 |
| Digital Platform ............................................................................ 7 |
| System Clocks/Timers ...............................................................10 |
| Power Management Specifications ..........................................12 |
| Trickle Charger ...........................................................................12 |
| Timing Characteristics ..............................................................13 |
| Absolute Maximum Ratings..........................................................19 |
| Thermal Resistance ....................................................................19 ESD Caution................................................................................19 |
| Pin Configuration and Function Descriptions........................... 20 |
| REVISION HISTORY 5/2017-Rev. Ato Rev. B |
| Changes to Table 24........................................................................ 12 Changes to Ordering Guide.......................................................... 38 |

5/2014-Revision A: Initial Version

| Typical Performance Characteristics ........................................... | 25 |
| - | - |
| Analog Front End........................................................................... | 30 |
| Excitation Stage .......................................................................... | 30 |
| Measurement Stage .................................................................... | 32 |
| AFE Control................................................................................ | 33 |
| CapTouch Features..................................................................... | 33 |
| MicroSubSystem............................................................................. | 34 |
| Memories..................................................................................... | 34 |
| Debug Capability........................................................................ | 34 |
| Programmable GPIOs ............................................................... | 34 |
| Timers.......................................................................................... | 34 |
| USB............................................................................................... | 34 |
| Power Management and Clocking........................................... | 35 |
| Display Options.......................................................................... | 35 |
| Audio Options ............................................................................ | 36 |
| Development Support.................................................................... | 37 |
| Documentation........................................................................... | 37 |
| Hardware..................................................................................... | 37 |
| Software ....................................................................................... | 37 |
| Packaging and Ordering Information ......................................... | 38 |
| Outline Dimensions................................................................... | 38 |
| Ordering Guide .......................................................................... | 38 |

## GENERAL DESCRIPTION

The ADuCM350 is a complete, coin cell powered, high precision, meter-on-chip for portable device applications for applications such as point-of-care diagnostics and body-worn devices for monitoring vital signs. The ADuCM350 is designed for high precision amperometric, voltametric, and impedometric measurement capabilities.

The ADuCM350 analog front end (AFE) features a 16-bit, precision, 160 kSPS analog-to-digital converter (ADC); 0.17% precision voltage reference; 12-bit, no missing codes digital-toanalog converter (DAC); and a reconfigurable ultralow leakage switch matrix. The ADuCM350 also includes an ARM® CortexM3-based processor, memory, and all I/O connectivity to

## ADuCM350

support portable meters with display, USB communication, and active sensors. The ADuCM350 is available in a 120-lead, 8 mm × 8 mm CSP\_BGA and operates from -40°C to +85°C.

To support extremely low dynamic and hibernate power management, the ADuCM350 provides a collection of power modes and features, such as dynamic and software controlled clock gating and power gating.

The AFE is connected to the ARM Cortex-M3 via an advanced high performance bus (AHB) slave interface on the advanced microcontroller bus architecture (AMBA) matrix, as well as direct memory access (DMA) and interrupt connections.

## SPECIFICATIONS

All characterization is at VCCM = 2.5 V to 3.6 V , specifications below 2.5 V are for functionality only, all minimum and maximum specifications are specified for a temperature range of -40°C to +85°C, unless otherwise noted.

## ANALOG FRONT-END SPECIFICATIONS

## AFE LDO Specifications

## Table 1. AFE LDO Specifications

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| VOLTAGE |  |  |  |  |  |
| Output Voltage | 1.71 | 1.8 | 1.89 | V | Measured with a load capacitance (C LOAD ) = 0.47 µF; measured with1mA load current on AVDD_RX/TX; all AFE blocks powered down |
| Dropout |  | 150 | 200 | mV | 10 mAload applied; no AFE blocks enabled |
| REGULATION |  |  |  |  |  |
| Line |  | 1080 |  | µV/V | 10 mAload applied |
| Load |  | 0.65 |  | mV/mA | 10 mAload applied |
| POWER UP |  |  |  |  |  |
| Power-Up Time |  | 500 |  | µs | Measured with a C LOAD = 0.47 µF; current limit enabled |

## High Precision Internal Reference Specifications

## Table 2. High Precision Internal Reference Specifications

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| ADCV REF |  |  |  |  |  |
| Reference Voltage Initial Accuracy 1 | 1.797 | 1.8 | 1.803 | V | For a temperature range of 0°C to 50°C |
|  | 1.79 | 1.8 | 1.803 | V | For a temperature range of -40°C to +85°C |
| Output Impedance |  |  | 570 | mΩ | LDO and reference enabled; all other AFE blocks disabled; reference loaded with 50 µA onVREF |
| Temperature Coefficient 2 | -52 |  | +90 | ppm/°C | For a temperature range of -40°C to +85°C, maximum value from -40°C to +25°C, and from +25°C to +85°C specified |
|  | -45 |  | +48 | ppm/°C | For a temperature range of 0°C to 50°C, maximum value from -40°C to +25°C, and from 25°C to 85°C specified |
| VREF Thermal Hysteresis |  | 50 |  | ppm |  |
| REF_EXCITE Switching Load | 1.789 | 1.793 | 1.797 | V | I LOAD = 200 µA; internal ADC measurement |
| Line Regulation |  | 50 |  | µV/V | V CCM1 = 2.5 V,V CCM2 = 3.6 V; reference loaded with 300 µA |
| Short-Circuit Current to Ground |  | 10 |  | mA | Current limit off |
| DACV REF |  |  |  |  |  |
| Reference Voltage | 1.77 | 1.8 | 1.83 | V |  |
| VBIAS |  |  |  |  |  |
| VBIAS Voltage | 1.095 | 1.1 | 1.102 | V | Measured with a C LOAD = 0.47 µF; no current load |

## DAC/RCF/PGA Specifications

## Table 3. DAC/PGA/RCF Specifications

| Parameter 1 | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| DAC |  |  |  |  |  |
| Output Range | -600 |  | +600 | mV | As seen by sensor |
| Resolution |  |  | 12 | Bits |  |
| Integral Nonlinearity (INL) |  | ±0.85 |  | LSB | Measured at an output of the excitation loop, using gain = 1 and default DAC clock (16MHz ÷ 49 DAC clock speed) |
| Differential Nonlinearity (DNL) | -1 |  | +1 | LSB | Measured at an output of the excitation loop, using gain = 1 and default DAC clock (16MHz ÷ 49 DAC clock speed) |
| Full-Scale Error |  |  |  |  |  |
| Positive |  | ±0.2 |  | %FSR | PGA (gain = 1), measured at an output of the excitation loop, DAC code = 0xE00 |
|  |  | ±1 |  | %FSR | PGA (gain = 0.025), measured at an output of the excitation loop, DAC code = 0xE00 |
| Negative |  | ±0.2 |  | %FSR | PGA (gain = 1), measured at an output of the excitation loop, DAC code = 0x200 |
|  |  | ±1 |  | %FSR | PGA (gain = 0.025), measured at an output of the excitation loop, DAC code = 0x200 |
| Offset Error, Midscale |  | ±1 |  | mV | PGA (gain = 1 or gain = 0.025), measured at an output of the excitation loop across RCAL |
| Clocking Frequency | 280.7 | 320 | 380.95 | kHz |  |
| PROGRAMMABLE GAIN AMPLIFIER (PGA) |  |  |  |  |  |
| Gain from PGA in State 0 |  | 1 |  |  | Covered by DAC full-scale error measured on an output of the excitation loop |
| Gain from PGA in State 1 |  | 0.025 |  |  | Covered by DAC full-scale error measured on an output of the excitation loop |
| RECONSTRUCTION FILTER (RCF) |  |  |  |  |  |
| 3 dB Corner Frequency |  | 50 |  | kHz |  |

1  There may be some system offsets and gain errors that can be calibrated at the system level to improve dc accuracy. Hence, the voltage swing at the output of the DAC is ±800 mV to guarantee ±600 mV swing on the sensor.

## SWITCH MATRIX SPECIFICATIONS

## Table 4. Switch Matrix Specifications

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| R ON 1 |  |  |  |  |  |
| Current Carrying Switches |  |  |  |  |  |
| Dx, DR1, Tx, andTR2 |  | 40 | 50 | Ω |  |
| IVS |  | 40 | 75 | Ω |  |
| Noncurrent Carrying Switches |  |  |  |  |  |
| Px, Nx, and NR2 | 600 |  | 900 | Ω |  |
| PR1 | 600 |  | 950 | Ω |  |
| NL | 260 |  | 350 | Ω |  |
| PL | 210 |  | 260 | Ω |  |
| DC OFF LEAKAGE 2 |  |  |  |  |  |
| T and NSwitches |  | 370 |  | pA | Sum value of four T switches and four N switches |
| P Switches |  | 340 |  | pA | Sum value of four P switches |
| DSwitches |  | 350 |  | pA | Sum value of four Dswitches |

## ADuCM350

| Parameter | Min Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| DC ONLEAKAGE 2 |  |  |  |  |
| T, N, and P Switches | 530 |  | pA | Sum value for 25 switches, including NL |
| DSwitches | 340 |  | pA | Sum value for eight switches |

## TRANSIMPEDANCE AMPLIFIER SPECIFICATIONS

## Table 5. Transimpedance Amplifier Specifications

| Parameter | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| TRANSIMPEDANCE AMPLIFIER |  |  |  |  |
| Maximum Current Sink/Source | ±5 |  | mA | Ensure an R TIA selection to generate ±750 mVswing for optimal linearity performance |
| Short-Circuit Protection Functionality | 10 |  | mA |  |

## ADC SPECIFICATIONS

## Table 6. ADC Specifications 1

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| ADC |  |  |  |  |  |
| Input Range | 0.35 |  | 1.85 | V | Internal reference |
| No Missing Codes |  | 16 |  | Bits |  |
| DNL |  | ±0.9 |  | LSB |  |
| INL |  | ±0.7 |  | LSB | @160 kSPS with respect to an optimal voltage range of ±750 mV, from 0°C to 50°C |
|  |  | ±1 |  | LSB | @160 kSPS with respect to an optimal voltage range of ±750 mV, from -40°C to +85°C |
| Sample Rate After Decimation |  | 160 |  | kSPS |  |
| 3 dB Bandwidth |  | 54 |  | kHz |  |

## TEMPERATURE SENSOR SPECIFICATIONS

## Table 7. Temperature Sensor Specifications

| Parameter | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| TEMPERATURE SENSOR |  |  |  |  |
| Accuracy | ±1 |  | °C | 0°C to 50°C, trimmed at 25°C |
|  | ±2 |  | °C | -40°C to +85°C, trimmed at +25°C |

## CapTouch

## Table 8. CapTouch Specifications

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| CapTouch™ CHARACTERISTICS |  |  |  |  |  |
| Core Resolution |  | 14 |  | Bits |  |
| Core SNR | 60 |  |  | dB | 1kHztesttone,inputrangeofADC=1.8V |
| CAPT_x |  | ±10 |  | nA | GPIO leakage test |
| Update Rate | 7.5 |  | 1E6 | µs | Programmable, dependent on configuration |
| Update Rate per Sensor | 7.5 |  |  | µs | No filtering enabled, clock=16MHz |
| CAPT_x Input Range |  | ±8 |  | pF | ∆C IN is register programmable from 0.5pFto 9.3 pF |
| CAPT_x Offset (CapDAC) Range |  | 75 |  | pF |  |

## Data Sheet

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| CapDAC Resolution |  | 0.1 |  | pF |  |
| Output Noise |  |  |  |  |  |
| Peak-to-Peak |  | 8 |  | Codes |  |
| RMS |  | 1.3 |  | Codes |  |

## DFT-BASED IMPEDANCE MEASUREMENTS

## Table 9. DFT-Based Impedance Measurements 1

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| IMPEDANCE |  |  |  |  |  |
| Accuracy 2 |  |  |  |  |  |
| Magnitude |  |  | 0.33 | % | Standard deviation as a percent of Z |
| Phase |  |  | 0.17 | Degrees | Standard deviation of Z |
| Precision 3 |  |  |  |  |  |
| Magnitude |  |  | 0.17 | % | Standard deviation as a percent of Z |
| Phase |  |  | 0.08 | Degrees | Standard deviation of Z |

## DIGITAL PLATFORM

## Digital LDO

## Table 10. Digital LDO Specifications

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| OUTPUTVOLTAGE | 1.71 | 1.8 | 1.89 | V | Measured with a C LOAD = 0.47 µF, measured with a 10 mAload current on DVDD |
| DROPOUT |  | 150 | 200 | mV | 10 mAload applied, no AFE blocks enabled |
| REGULATION |  |  |  |  |  |
| Line |  | 1.4 |  | mV/V | 10 mAload current on DVDD |
| Load |  | 0.41 |  | mV/mA | 0mAto10mAload current |
| POWER-UPTIME |  | 42 |  | µs | TimetakenfromLDOenabletowhenLDO voltage is within specification,C LOAD = 0.47 µF, regulator unloaded |

## Low Power LDO

## Table 11. Low Power LDO Specifications

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| OUTPUTVOLTAGE | 1.71 | 1.8 | 1.89 | V |  |
| REGULATION |  |  |  |  |  |
| Line | 0.45 |  |  | mV/V | VCCM = 2.0V to 3.6V |
| Load |  | 28.5 |  | mV/mA | 0 µA to 100 µA load |

## Flash/General-Purpose Flash

Table 12. Flash/General-Purpose Flash Specifications

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| FLASH/GP FLASH |  |  |  |  |  |
| Endurance 1 | 20,000 |  |  | Cycles |  |
| Erase Time |  | 20 |  | ms | @1.8V |
| Program Time |  | 20 |  | µs | @1.8V |
| Data Retention 2 |  | 100 |  | Years | Below room temperature |

## Digital Inputs/Outputs: Specified

Specified pin supply range from 2.5 V to 3.6 V .

Table 13. Digital Inputs and Outputs 1 Specifications

| Parameter | Min | Typ | Max | Unit | TestConditions/Comments |
| - | - | - | - | - | - |
| PIN SUPPLY | 2.5 | 3 | 3.6 | V |  |
| Impedance |  |  |  |  |  |
| Pull-Down |  | 20 |  | kΩ | I SINK < 10 µA |
| Pull-Up |  | 15 |  | kΩ | I SOURCE < 10 µA |
| Internal Pull-Up/Pull-Down Enabled Leakage 2 |  | 200 |  | µA |  |
| Digital I/O Leakage Current |  | .01 | 1 | µA |  |
| Input Capacitance |  | 10 |  | pF |  |
| Input Voltage |  |  |  |  |  |
| Low (V INL ) |  |  | 0.3 × pin supply | V |  |
| High (V INH ) | 0.7 × pin supply |  |  | V |  |
| Output Voltage |  |  |  |  |  |
| Low (V OL ) |  |  | 0.4 | V | I SINK = 1.0mA |
| V OL High Drive |  | 0.4 |  | V | I SINK = 1.6mA |
| High (V OH ) 3 | Pin supply - 0.4 |  |  | V | I SOURCE = 1.0mA |
| V OH High Drive |  | 2.4 |  | V | I SOURCE = 1.6mA |

## Digital Inputs/Outputs: Functional

Functional pin supply range from 1.65 V to 2.5 V.

Table 14. Digital Inputs/Outputs: Functional Specifications

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| PIN SUPPLY Input Voltage | 1.65 |  | 2.5 | V |  |
| Low (V INL ) |  | 0.3 × pin supply |  | V |  |
| High (V INH ) |  | 0.7 × pin supply |  | V |  |
| Output Voltage |  |  |  |  |  |
| Low (V OL ) |  | 0.45 |  | V | I SINK = 1.0mA |
| High (V OH ) 1 |  | Pin supply - 0.5 |  | V | I SOURCE = 1.0mA |

## Universal Serial Bus Regulator Specifications

## Table 15. Universal Serial Bus Regulator Specifications

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| SERIAL BUS REGULATOR Input Voltage Range | 3.6 |  | 5.25 | V |  |
| Regulated OutputVoltage | 3.2 |  | 3.4 | V |  |
| Dropout |  | 440 |  | mV | 40 mAcontinuous current |
| Regulation |  |  |  |  |  |
| Line |  | 0.0043 |  | %/V | 4.5V to 5.5V |
| Load |  | 0.0093 |  | %/mA | @5V, 220 nF ceramic decoupling capacitor |
| Power-Up Time |  | 37 |  | µs |  |

## Universal Serial Bus DC Specifications

## Table 16. Universal Serial Bus DC Specifications

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| RECEIVER |  |  |  |  |  |
| Single-Ended Input Voltage (Driven) |  |  |  |  |  |
| High | 2.0 |  |  | V |  |
| Low |  |  | 0.8 | V |  |
| Differential Receiver Input |  |  |  |  |  |
| Common Mode | 0.8 |  | 2.5 | V |  |
| Sensitivity | 0.2 |  |  | V | V(USB DP) -V(USB DM) |
| TRANSMITTER |  |  |  |  |  |
| Output Voltage |  |  |  |  |  |
| Low (V OL ) | 0 |  | 0.3 | V | Pull-up resistor asserted on the USB pin, USB DP, R PU to AVDD |
| High (V OH ) | 2.8 |  | 3.6 | V | Pull-down resistor asserted on USB DP and USB DM(15 kΩ to GND) |
| Driver Output Impedance | 28 |  | 44 | Ω | R DRIVER + R SERIES |
| Term Series Resistor |  | 40 |  | Ω |  |
| Pull-Up Resistor (D+ High) | 1.425 | 1.5 | 3.095 | kΩ | Termination voltage = USB regulator voltage |
| Pull-Up Resistor (D+ Low) | 0.9 |  | 1.575 | kΩ | Termination voltage = USB regulator voltage |
| Pull-Down Resistors | 14.25 | 15 | 24.8 | kΩ |  |

## Universal Serial Bus AC Specifications

Meeting USB 2.0 compliance electrical tests.

## Table 17. Universal Serial Bus AC Specifications

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| FULL SPEED DRIVERTIMING |  |  |  |  | C LOAD = 50 pF |
| Signaling Rate | 11.988 | 12 |  | MHz |  |
| Output Time |  |  |  |  |  |
| Rise | 4 |  | 20 | ns | V OH -V OL (10% to 90%), C LOAD = 50 pF |
| Fall | 4 |  | 20 | ns | V OH -V OL (10% to 90%), C LOAD = 50 pF |
| Rise and Fall Matching | 90 |  | 111.1 | % | Exclude transition from idle |
| Output Voltage Crossover | 1.3 |  | 2.0 | V | Exclude transition from idle |
| FULL SPEED JITTER |  |  |  |  | C LOAD = 50 pF |
| Driver Jitter Generated | -2 |  | +2 | ns | Next transitions |
|  | -1 |  | +1 | ns | Paired transitions |
| Load Capacitance |  |  | 50 | pF | Testing slew rate |

## LCD, Charge Pump

## Table 18. LCD, Charge Pump Specifications

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| CAPACITANCE |  |  |  |  |  |
| Reservoir Capacitance Between VLCDVDD andVLCD_GND | 0.47 | 1 |  | µF |  |
| Flying Capacitance | 2.2 |  | 4.7 | nF | BetweenVLCD FLY1 andVLCD FLY2 |
| VLCD |  |  |  |  |  |
| Switching Voltage |  |  |  |  |  |
| VLCD FLY1 | -0.7 |  | VLCD + 0.2 | V | Top of flying capacitor |
| VLCD FLY2 | 0 |  | VCCM | V | Bottom of flying capacitor |
| VLCD Charge Pump Switching Frequency |  | 32 |  | kHz |  |
| MinimumVLCD with Respect to VCCM_ANA andVCCM_DIG | 2.1 |  |  | V | When <2.1V after 62.5 ms elapses indicates fault condition |
| VLCDVDD |  |  |  |  |  |
| VLCDVDDVoltage Range | 2.4 |  | 3.65 | V | 5-bit programmable in steps of40mV |
| VLCDVDD Pin Leakage |  | 3 |  | nA | ToVCCM |
|  |  | 0.2 |  | nA | ToGND VLCDVDD = 0V to 3.6 V, reservoir = 1 µF, flying capacitor = 2.2 nF (minimum) and |
| VLCDVDD Start-Up Time |  | 5 |  | ms | 4.7 nF (maximum) |
| VLCDVDD Line Regulation |  | 0.32 |  | % |  |
| V_LCD_xxVOLTAGE RANGE |  |  |  |  |  |
| V_LCD_13Voltage Range | VLCD ÷ 3 - 10 |  | VLCD ÷ 3 + 10 | mV |  |
| V_LCD_23Voltage Range | 2/3VLCD - 13 |  | 2/3VLCD + 13 | mV |  |
| COMx PINS |  |  |  |  |  |
| DCVoltage Across Segment and COMx Pins |  |  | 50 | mV |  |
| PIN OUTPUT IMPEDANCE |  |  |  |  |  |
| Segment | 2000 |  |  | Ω |  |
| Common | 130 |  |  | Ω |  |

## SYSTEM CLOCKS/TIMERS

The following tables document the system clock specifications in the ADuCM350.

## Platform External Crystal Oscillator

## Table 19. Platform External Crystal Oscillator Specifications

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| LOWFREQUENCY |  |  |  |  |  |
| C EXT 1 = C EXT 2 | 12 | 15 | 18 | pF | External capacitor, C1 = C2 (symmetrical load) |
| Frequency |  | 32,768 |  | Hz |  |
| HIGH FREQUENCY |  |  |  |  |  |
| C EXT 1 = C EXT 2 | 10 | 12 | 15 | pF | External capacitor |
| Frequency |  | 8 or 16 |  | MHz |  |

## On-Chip RC Oscillators

## Table 20. On-Chip RC Oscillators Specifications

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| HIGH FREQUENCY RC OSCILLATOR Frequency Accuracy | -5 | 16 | +5 | MHz % µs |  |
| Start-Up Time |  | 35 |  |  |  |
| Frequency Accuracy | -20 | 32,768 | +20 | Hz % |  |
| Start-Up Time |  | 980 |  | µs |  |

## PLLs

## Table 21. PLL Specifications

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| SYSTEM PLL |  |  |  |  |  |
| Input Frequency | 8 | 16 |  | MHz |  |
| Output Frequency |  | 16 | 32 | MHz |  |
| Frequency Error |  |  | 2500 | ppm |  |
| RMS Jitter |  |  | 92 | ps | @32MHz,externalXTAL |
| USB PLL |  |  |  |  |  |
| Input Frequency | 8 | 16 |  | MHz |  |
| Output Frequency | 16 |  | 60 | MHz | 16MHz input |
| Frequency Error |  |  | 2500 | ppm |  |
| Period Jitter |  |  | 68 | ps | @60MHz,externalXTAL |

## Watchdog, Wake-Up, and General-Purpose Timers

## Table 22. Watchdog, Wake-Up, and General-Purpose Timers Specifications

| Parameter 1 | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| WATCHDOGTIMERS |  |  |  |  |  |
| Timeout Period |  |  |  |  |  |
| Shortest |  | 0.03 |  | ms | 32,768 Hz clock, prescaler = 1 |
| Longest |  | 8191 |  | sec | 32,768 Hz clock, prescaler = 4096 |
| WAKE-UPTIMERS |  |  |  |  |  |
| Timeout Period |  |  |  |  |  |
| Shortest |  | 62.5 |  | ns | 16MHz clock, prescaler = 1 |
| Longest |  | 136 |  | Years | 32,768 Hz clock, prescaler = 32,768 |
| GENERAL-PURPOSETIMER × 3 |  |  |  |  |  |
| Timeout Period |  |  |  |  |  |
| Shortest |  | 62.5 |  | ns | 16MHz clock, prescaler = 1 |
| Longest |  | 65,535 |  | sec | 32,768 Hz clock, prescaler = 32,768 |
| Timer Output PWMFrequency | 1 |  | 16 | MHz |  |

## POWER MANAGEMENT SPECIFICATIONS

The following tables cover the specifications for the power management section of the ADuCM350.

## Power Supplies

## Table 23. Power Supplies Specifications

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| SUPPLIES |  |  |  |  |  |
| VCCM_ANA/VCCM_DIG | 2 |  | 3.6 | V | VCCM_x pins connected to the CR2032 battery, main supply for ADuCM350 |
| VCCM_ANA/VCCM_DIG | 2.5 |  | 3.6 | V | Battery operating range |
| VBACK | 1.62 |  | 3.6 | V | Super capacitor pin, back-up mode supply |
| VBUS | 4.75 | 5 | 5.25 | V | USB 5V supply |
| VDD_IO | 1.8 |  | 3.6 | V | Supply for some digital I/O pads; see Table 35, I/O supply column for details |
| VLCDVDD | 1.8 |  | 3.6 | V | Supply for LCD I/O |

## Power Supply Monitoring

## Table 24. Power Supply Monitoring Specifications

| Parameter 1 | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| VCCM PSM |  |  |  |  |  |
| Voltage Detection Range | 1.7 |  | 3.2 | V | 100 mVstep size |
| Hysteresis | ±10 |  | ±100 | mV |  |
| Trip Point Detection Accuracy |  |  | Hysteresis ±70 | mV |  |
| VRTC PSM |  |  |  |  |  |
| Voltage Detection Range | 1.55 |  | 1.7 | V | 100 mVstep size |
| Hysteresis | ±25 |  | ±100 | mV |  |
| Trip Point Detection Accuracy |  |  | Hysteresis ±70 | mV |  |
| VBACK PSM |  |  |  |  |  |
| Voltage Detection Range | 1.7 |  | 3.2 | V | 100 mVstep size |
| Hysteresis |  |  | ±100 | mV |  |
| Trip Point Detection Accuracy |  |  | Hysteresis ±70 | mV |  |

## TRICKLE CHARGER

## Table 25. Trickle Charger Specifications

| Parameter | Min Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| CURRENT |  |  |  |  |
| Charge Current | 0.48 |  | mA | Limits load on button cell at power-up |
| Reverse Current |  | 1 | μA |  |
| VOLTAGE |  |  |  |  |
| ForwardVoltage | 40 | 120 | mV | Where forward current reduces to zero |

## TIMING CHARACTERISTICS

## LCD Segment/Common Timing Specifications

## Table 26. LCD Segment/Common Timing Specifications 1, 2

|  |  |  |  | StaticMux | StaticMux | 4×Mux | 4×Mux |
| - | - | - | - | - | - | - | - |
| FRAMESEL[3] | FRAMESEL[2] | FRAMESEL[1] | FRAMESEL[0] | f LCD (Hz) | Frame Rate (Hz) | f LCD (Hz) | Frame Rate (Hz) |
| 0 | 0 | 0 | 0 | 256 | 128 | 1024 | 128 |
| 0 | 0 | 0 | 1 | 204.8 | 102.4 | 819.2 | 102.4 |
| 0 | 0 | 1 | 0 | 170.7 | 85.3 | 682.7 | 85.3 |
| 0 | 0 | 1 | 1 | 146.3 | 73.1 | 585.1 | 73.1 |
| 0 | 1 | 0 | 0 | 128 | 64 | 512 | 64 |
| 0 | 1 | 0 | 1 | 113.8 | 56.9 | 455.1 | 56.9 |
| 0 | 1 | 1 | 0 | 102.4 | 51.2 | 409.6 | 51.2 |
| 0 | 1 | 1 | 1 | 93.1 | 46.5 | 372.4 | 46.5 |
| 1 | 0 | 0 | 0 | 85.3 | 42.7 | 341.3 | 42.7 |
| 1 | 0 | 0 | 1 | 78.8 | 39.4 | 315.1 | 39.4 |
| 1 | 0 | 1 | 0 | 73.1 | 36.6 | 292.6 | 36.6 |
| 1 | 0 | 1 | 1 | 68.3 | 34.1 | 273.1 | 34.1 |
| 1 | 1 | 0 | 0 | 64 | 32 | 256 | 32 |
| 1 | 1 | 0 | 1 | 60.2 | 30.1 | 240.9 | 30.1 |
| 1 | 1 | 1 | 0 | 56.9 | 28.4 | 227.6 | 28.4 |
| 1 | 1 | 1 | 1 | 53.9 | 26.9 | 215.6 | 26.9 |

1 fLCD = fBCLK/(FRAMESEL + 4). See the UG-587 hardware reference manual for details

2  FRAMESEL[3], FRAMESEL[2], FRAMESEL[1], and FRAMESEL[0] indicate the bit numbers in the LCD\_COM register.

## I 2 C Timing

Capacitive load for each of the I 2 C bus lines (CB) = 400 pF maximum as per I 2 C bus specifications; I 2 C timing is guaranteed by design and not production tested.

Table 27. I 2 C Timing in Fast Mode (400 kHz)

| Parameter | Description | Min | Max | Unit |
| - | - | - | - | - |
| t L | Clock low pulse width | 1300 |  | ns |
| t H | Clock high pulse width | 600 |  | ns |
| t SHD | Start condition hold time | 600 |  | ns |
| t DSU | Data setup time | 100 |  | ns |
| t DHD 1 | Data hold time | 0 |  | ns |
| t RSU | Setup time for repeated start | 600 |  | ns |
| t PSU | Stop condition setup time | 600 |  | ns |
| t BUF | Bus-free time between a stop condition and a start condition | 1.3 |  | μs |
| t R | Rise time for both clock and data | 20 + 0.1 Cb | 300 | ns |
| t F | Fall time for both clock and data | 20 + 0.1 Cb | 300 | ns |
| t SUP | Pulse width of spike suppressed | 0 | 50 | ns |

1 A device must internally provide a hold time of at least 300 ns for the SDA signal (with respect to the VINH (minimum) of the SCL signal) to bridge the undefined region of the falling edge of SCL.

## Table 28. I 2 C Timing in Standard Mode (100 kHz)

| Parameter | Description | Min | Max | Unit |
| - | - | - | - | - |
| t L | Clock low pulse width | 4.7 |  | μs |
| t H | Clock high pulse width | 4.0 |  | ns |
| t SHD | Start condition hold time | 4.7 |  | μs |
| t DSU | Data setup time | 250 |  | ns |
| t DHD 1 | Data hold time | 0 |  | μs |
| t RSU | Setup time for repeated start | 4.0 |  | μs |

## ADuCM350

## Data Sheet

| Parameter | Description | Min | Max | Unit |
| - | - | - | - | - |
| t PSU | Stop condition setup time | 4.0 |  | μs |
| t BUF | Bus-free time between a stop condition and a start condition | 4.7 |  | μs |
| t R | Rise time for both clock and data |  | 1 | μs |
| t F | Fall time for both clock and data |  | 300 | ns |

1 A device must internally provide a hold time of at least 300 ns for the SDA signal (with respect to the VINH (minimum) of the SCL signal) to bridge the undefined region of the falling edge of SCL.

Figure 2. I 2 C-Compatible Interface Timing

<!-- image -->

## Data Sheet

## I 2 S Timing Specifications

I 2 S timing is guaranteed by design and not production tested; timing specifications are given for a standard I 2 S data rate of 2.5 MHz; the I 2 S bus is designed to operate up to 25 MHz.

Table 29. I 2 S Timing: Master Transmitter

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments 1 |
| - | - | - | - | - | - | - |
| I 2 S MASTERTRANSMITTERTIMING |  |  |  |  |  |  |
| SCLK Period | T | 360 | 400 | 440 | ns |  |
| Minimum Clock Period | T TR | 360 |  |  | ns | T TR is the minimum allowed clock period for the transmitter, T > T TR |
| Clock High Period | t HC | 160 |  |  | ns | Minimum > 0.35 ×T=140ns |
| Clock Low Period | t LC | 160 |  |  | ns | Minimum > 0.35 ×T=140ns |
| Delay | t DTR |  |  | 300 | ns | Minimum < 0.80 ×T=320ns |
| Data HoldTime | t HTR | 100 |  |  | ns | Minimum > 0 ns |
| Clock Rise Time | t RC |  |  | 60 | ns | Minimum > 0.15×T TR = 54 ns (slave mode only) |

Table 30. I 2 S Timing: Slave Receiver

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments 1 |
| - | - | - | - | - | - | - |
| I 2 S SLAVE RECEIVERTIMING |  |  |  |  |  |  |
| SCLK Period | T | 360 | 400 | 440 | ns | T TR = 360 ns |
| Clock High Period | t HC | 110 |  |  | ns | Minimum < 0.35 ×T=126ns |
| Clock Low Period | t LC | 160 |  |  | ns | Minimum < 0.35 ×T=126ns |
| Data Setup Time | t SR |  |  | 300 | ns | Minimum < 0.20×T=72ns |
| Data HoldTime | t HTR | 100 |  |  | ns | Minimum < 0 ns |

Figure 3. I 2 S-Compatible Interface Transmitter Timing

<!-- image -->

## SPI Timing

SPIH can be used for high data rate peripherals.

Table 31. SPI Master Mode Timing 1

| Parameter | Description | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| t SL | SCLK low pulse width 2 |  | (SPIXDIV[5:0] + 1) × t UCLK |  | ns |
| t SH | SCLK high pulse width 2 |  | (SPIXDIV[5:0] + 1) × t UCLK |  | ns |
| t DAV | Data output valid after SCLK edge |  | 0 | 35.5 | ns |
| t DOSU | Data output setup before SCLK edge 2 | (SPIDIV + 1) × t UCLK |  |  | ns |
| t DSU | Data input setup time before SCLK edge | 58.7 |  |  | ns |
| t DHD | Data input hold time after SCLK edge | 16 |  |  | ns |
| t DF | Data output fall time |  | 12 | 35.5 | ns |
| t DR | Data output rise time |  | 12 | 35.5 | ns |
| t SR | SCLK rise time |  | 12 | 35.5 | ns |
| t SF | SCLK fall time |  | 12 | 35.5 | ns |

- 2 tUCLK = 62.5 ns. It corresponds to the maximum internal clock frequency before clock dividers.

Figure 5. SPI Master Mode Timing (Phase Mode = 1)

<!-- image -->

Figure 4. I 2 S-Compatible Interface Receiver Timing

<!-- image -->

## Data Sheet

Figure 6. SPI Master Mode Timing (Phase Mode = 0)

<!-- image -->

Table 32. SPI Slave Mode Timing

| Parameter | Description | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| t CS | CS to SCLK edge | 38 |  |  | ns |
| t SL | SCLK low pulse width 1 |  | (SPIXDIV[5:0] + 1) × t UCLK |  | ns |
| t SH | SCLK high pulse width 1 | 62.5 | (SPIDIV[5:0] + 1) × t UCLK |  | ns |
| t DAV | Data output valid after SCLK edge |  |  | 49.1 | ns |
| t DSU | Data input setup time before SCLK edge | 20.2 |  |  | ns |
| t DHD | Data input hold time after SCLK edge | 10.1 |  |  | ns |
| t DF | Data output fall time |  | 12 | 35.5 | ns |
| t DR | Data output rise time |  | 12 | 35.5 | ns |
| t SR | SCLK rise time |  | 12 | 35.5 | ns |
| t SF | SCLK fall time |  | 12 | 35.5 | ns |
| t DOCS | Data output valid after CS edge |  |  | 25 | ns |
| t SFS | CS high after SCLK edge | 0 |  |  | ns |

1 tUCLK = 62.5 ns. It corresponds to the maximum internal clock frequency before clock dividers.

Figure 7. SPI Slave Mode Timing (Phase Mode = 1)

<!-- image -->

Figure 8. SPI Slave Mode Timing (Phase Mode = 0)

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 33.

| Parameter | Rating |
| - | - |
| Supplies VCCM_ANA,VCCM_DIG,VLCDVDD, VDD_IO,VBACK to AGND_x/DGNDx | -0.3V to +3.6V |
| Decoupling DVDD, AVDD_RX/TX, VBIAS, VREF,VUSB | -0.3V to +2.0V |
| Digital Input/Output P0.x, P1.x, P2.x, P3.x, P4.x, BOOT, RESETX | -0.3V to +3.6V |
| TRACEx Switch Matrix (RCAL 1, RCAL 2, AFE | -0.3V to +3.6V |
| x) | -0.3V to +3.6V |
| TIA (TIA_I, TIA_O) | -0.3V to +3.6V |
| Analog Inputs (AN_x) | -0.3V to +3.6V |
| REF_EXCITE | -0.3V to +1.98V |
| VLCD FLY1,VLCD FLY2 | -0.3V to +3.6V |
| V_LCD_13, V_LCD_23 | -0.3V to +3.6V |
| VBUStoDGND | -0.3V to +5.25V |
| USB DM, USB DPtoDGND | -0.3V to +3.6V |
| HF_XTALx, LF_XTALx | -0.3V to +1.98V |
| Analog Ground to Digital Ground AGNDCTOUCH,AGND_RX/TX,AGND_REF to DGND, DGND1, DGND2, DGNDUSB | -0.3 V to +0.3 V |

## ADuCM350

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

θJA is specified for the worst-case conditions, that is, a device soldered in a circuit board for surface-mount packages; assumes use of a JEDEC 4-layer board.

## Table 34. Thermal Resistance

| PackageType | θ JA | Unit |
| - | - | - |
| CSP_BGA | 35 | °C/W |

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 9. Bump Location (Top View Looking Through Device, Bumps Not to Scale)

<!-- image -->

|  | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 14 | 15 |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| A | P2.1/ COM1/ RESX DNC | P2.3/ COM3/ DCX | P2.5/S2/ ECLOCK- WRX | P1.0/S3/ D0/SCL | P1.2/S5/ D2/DIN | P1.4/S7/ D4 | P1.6/S9/ D6 | P1.8/S11/ D8 | P1.10/ S13/D10 | P1.12/ S15/D12 | P1.14/ S17/D14 | P2.10/S23 | P2.9/S22 | P2.15/S28 |
| B V_LCD_23 | P2.0/ COM0 | P2.2/ COM2/ CSX | P2.4/S1/ RWX-RDX | P1.1/S4/ D1/DOUT | P1.3/S6/ D3 | P1.5/S8/ D5 | P1.7/S10/ D7 | P1.9/S12/ D9 | P1.11/ S14/D11 | P1.13/ S16/D13 | P1.15/ S18/D15 | P2.11/S24 | P2.12/S25 | P2.8/S21 |
| C HF_XTAL2 | V_LCD_13 |  |  |  |  |  |  |  |  |  |  |  | P3.10/S31 | P2.7/S20/ TOUTA |
| D HF_XTAL1 | VLCDVDD |  |  |  |  |  |  |  |  |  |  |  | P2.13/S26 | P2.6/ S19/TE |
| E VUSB | VLCD FLY1 |  |  |  |  |  |  |  |  |  |  |  | P3.11/S32 | P2.14/S27 |
| F USB | DM VLCD FLY2 |  |  |  | DGND USB | DGND2/ LCD_GND | P3.8/S29 | P3.9/S30 | P3.3/ SPI0_CS |  |  |  | P3.0/ SPI0_SCLK | P3.2/ SPI0_MOSI |
| G USB | VBUS DP |  |  |  | DGND1 |  |  |  | P3.4/ I2CSCL/ SPI1_SCLK |  |  |  | P3.1/ SPI0_MISO | P3.6/UTX/ TOUTB/ SPI1_MOSI |
| H TMS- SWDIO/ P0.8 | TCK- SWCLK/ P0.9 |  |  |  | VCCM_ DIG |  |  |  | P3.5/ I2CSD/ SPI1_MISO |  |  |  | DGND | VDD_IO |
| J TDO-SWO/ P0.6/UTX | TDI/P0.7/ URX |  |  |  | P3.14/ LRCLK |  |  |  | P3.7/URX/ TOUTC/ SPI1_CS |  |  |  | P0.4/ CAPT_E | P0.1/ CAPT_B |
| K DVDD | P0.11 |  |  |  | P3.12/ BEEP/ BMCLK | P3.13/ BEEPX/ SDATA | RESETX | AGND_RX/ AGND_TX | AGND_REF |  |  |  | P0.3/ CAPT_D | P0.0/ CAPT_A |
| L P4.0/ I2CSCL | P4.1/ I2CSD |  |  |  |  |  |  |  |  |  |  |  | P0.5/ CAPT_F | P0.2/ CAPT_C |
| M VBACK | P0.15/ SPIH_CS |  |  |  |  |  |  |  |  |  |  |  | TRACE0 | TRACECLK |
| N LF_XTAL2 | BOOT |  |  |  |  |  |  |  |  |  |  |  | TRACE2 | TRACE1 |
| P | LF_XTAL1 P0.13/ SPIH_MISO | P0.14/ SPIH_MOSI | VCCM_ ANA | RCAL 1 | AFE 2 | AFE 4 | AFE 6 | AFE 8 | VBIAS | TIA_I | AN_A | AN_B | AGND CTOUCH | TRACE3 |
| R | P0.10/ TOUTC P4.2/ TOUTB | P0.12/ SPIH_SCLK | AVDD_RX/ AVDD_TX | RCAL 2 | AFE 1 | AFE 3 | AFE 5 | AFE 7 | VREF | TIA_O | REF_ EXCITE | AN_C | AN_D | TRST |

Table 35. Pin Function Descriptions

| Pin No. | Mnemonic | I/O 1 | I/O Supply 2 | GPIO Pull-Up/Down 2 | Description |
| - | - | - | - | - | - |
| Power and Ground | Power and Ground | Power and Ground | Power and Ground | Power and Ground | Power and Ground |
| P4 | VCCM_ANA | S | VCCM_ANA | N/A | Battery Connection and Analog Circuit Power. ConnectVCCM_ANA to the CR2032 battery. VCCM_ANA powers the analog circuits. This pin is connected toVCCM_DIG internally. |
| H6 | VCCM_DIG | S | VCCM_DIG | N/A | Battery Connection and Digital Circuit Power. ConnectVCCM_DIG to the CR2032 battery. VCCM_DIG powers the digital circuits. This pin is connected to VCCM_ANAinternally. |
| G2 | VBUS | S | VBUS | N/A | 5V USB Supply Voltage. |
| M1 | VBACK | S | VBACK | N/A | RTC Supply. ConnectVBACK to the super capacitor. |
| H15 | VDD_IO | S | VDD_IO | N/A | VDD_IO Supply. |
| E1 | VUSB | A | VUSB | N/A | Regulated USB 3.6V Supply. |
| R10 | VREF | A | N/A | N/A | 1.8V ReferenceVoltage Decoupling Capacitor Pin. |
| P10 | VBIAS | A | N/A | N/A | 1.1V Bias Voltage Decoupling Capacitor Pin. |

12073-009

## Data Sheet

## ADuCM350

| Pin No. | Mnemonic | I/O 1 | I/O Supply 2 | GPIO Pull-Up/Down 2 | Description |
| - | - | - | - | - | - |
| K1 | DVDD | A | N/A | N/A | 1.8V Digital Regulator Decoupling Capacitor Pin. |
| R4 | AVDD_RX/AVDD_TX | A | AVDDTX/RX | N/A | 1.8V Analog Regulator Decoupling Capacitor Pin for Receiver (Rx)/Transmitter (Tx) Circuits. |
| K9 | AGND_RX/AGND_TX | G | N/A | N/A | Rx/Tx Analog Ground. |
| K10 | AGND_REF | G | N/A | N/A | Reference Ground. |
| H14 | DGND | G | N/A | N/A | Digital Ground. |
| G6 | DGND1 | G | N/A | N/A | Digital Ground. |
| F7 | DGND2/LCD_GND | G | N/A | N/A | Digital Ground/Ground for LCD. |
| F6 | DGNDUSB | G | N/A | N/A | USB Ground. Connect DGNDUSB to the digital ground plane. |
| AFE Pins | AFE Pins | AFE Pins | AFE Pins | AFE Pins | AFE Pins |
| P12 | AN_A | A | VCCM_ANA | N/A | ADC Mux Input. |
| P13 | AN_B | A | VCCM_ANA | N/A | ADC Mux Input. |
| R13 | AN_C | A | VCCM_ANA | N/A | ADC Mux Input. |
| R14 | AN_D | A | VCCM_ANA | N/A | ADC Mux Input. |
| P5 | RCAL 1 | A | VCCM_ANA | N/A | Terminal A of Calibration Resistor. Connect RCAL 1 to the switch matrix. |
| R5 | RCAL 2 | A | VCCM_ANA | N/A | Terminal B of Calibration Resistor. Connect RCAL 2 to the switch matrix. |
| R6 | AFE 1 | A | VCCM_ANA | N/A | Uncommitted AFE Pin 1. |
| P6 | AFE 2 | A | VCCM_ANA | N/A | Uncommitted AFE Pin 2. |
| R7 | AFE 3 | A | VCCM_ANA | N/A | Uncommitted AFE Pin 3. |
| P7 | AFE 4 | A | VCCM_ANA | N/A | Uncommitted AFE Pin 4. |
| R8 | AFE 5 | A | VCCM_ANA | N/A | Uncommitted AFE Pin 5. |
| P8 | AFE 6 | A | VCCM_ANA | N/A | Uncommitted AFE Pin 6. |
| R9 | AFE 7 | A | VCCM_ANA | N/A | Uncommitted AFE Pin 7. |
| P9 | AFE 8 | A | VCCM_ANA | N/A | Uncommitted AFE Pin 8. |
| P11 | TIA_I | A | VCCM_ANA | N/A | Transimpedance Amplifier Input. Connect the IV resistor to this pin. |
| R11 | TIA_O | A | VCCM_ANA | N/A | Transimpedance Amplifier Output. Connect the IV resistor to this pin. |
| R12 | REF_EXCITE | A | VCCM_ANA | N/A | Gated Precision Reference Voltage. |
| Debug Interface | Debug Interface | Debug Interface | Debug Interface | Debug Interface | Debug Interface |
| J1 | TDO-SWO/P0.6/UTX | I/O | VCCM_DIG | Pull-up | JTAG Serial Data Output or Serial Wire Trace Output/GPIO/UART_TX. This is a multifunction pin. |
| J2 | TDI/P0.7/URX | I/O | VCCM_DIG | Pull-up | JTAG Serial Data Input/GPIO/UART_RX. This is a multifunction pin. |
| H1 | TMS-SWDIO/P0.8 | I/O | VCCM_DIG | Pull-up | JTAGTest Mode Select or Serial Wire Data/GPIO. This is a multifunction pin. |
| H2 | TCK-SWCLK/P0.9 | I/O | VCCM_DIG | Pull-down | JTAGTest Clock or Serial Wire Clock/GPIO. This is a multifunction pin. |
| R15 | TRST | I | VCCM | N/A | Trace Reset. |
| M15 | TRACECLK | O | VCCM | N/A | Trace Clock. |
| M14 | TRACE0 | O | VCCM | N/A | Trace Data 0. |
| N15 | TRACE1 | O | VCCM | N/A | Trace Data 1. |
| N14 | TRACE2 | O | VCCM | N/A | Trace Data 2. |
| P15 | TRACE3 | O | VCCM | N/A | Trace Data 3. |

## ADuCM350

| Pin No. | Mnemonic | I/O 1 | I/O Supply 2 | GPIO Pull-Up/Down 2 | Description |
| - | - | - | - | - | - |
| SPIH |  |  |  |  |  |
| R3 | P0.12/SPIH_SCLK | I/O | VCCM_DIG | Pull-up | GPIO/Serial Port HClock. This is a dual function pin. |
| P2 | P0.13/SPIH_MISO | I/O | VCCM_DIG | Pull-up | GPIO/Serial Port HMISO. This is a dual function pin. |
| P3 | P0.14/SPIH_MOSI | I/O | VCCM_DIG | Pull-up | GPIO/Serial Port HMOSI. This is a dual function pin. |
| M2 | P0.15/SPIH_CS | I/O | VCCM_DIG | Pull-up | GPIO/Serial Port HChip Select (Active Low). This is a dual function pin. |
| Other Serial Ports | Other Serial Ports |  |  |  |  |
| F14 | P3.0/SPI0_SCLK | I/O | VDD_IO | Pull-up | GPIO/SPI 0 SCLK. This is a dual function pin. |
| G14 | P3.1/SPI0_MISO | I/O | VDD_IO | Pull-up | GPIO/SPI 0 MISO. This is a dual function pin. |
| F15 | P3.2/SPI0_MOSI | I/O | VDD_IO | Pull-up | GPIO/SPI 0 MOSI. This is a dual function pin. |
| F10 | P3.3/SPI0_CS | I/O | VDD_IO | Pull-up | GPIO/SPI 0 Chip Select (Active Low). This is a |
| G10 | P3.4/I2CSCL/SPI1_SCLK | I/O | VDD_IO | Pull-up | dual function pin. GPIO (External Interrupt 7)/I 2 C Clock/SPI 1 SCLK. This is a multifunction pin. |
| H10 | P3.5/I2CSD/SPI1_MISO | I/O | VDD_IO | Pull-up | GPIO/I2C Data/SPI 1 MISO. This is a multifunction pin. |
| G15 | P3.6/UTX/TOUTB/SPI1_MOSI | I/O | VDD_IO | Pull-up | GPIO/UARTTx/Timer B Output/SPI 1 MOSI. This is a multifunction pin. |
| J10 | P3.7/URX/TOUTC/SPI1_CS | I/O | VDD_IO | Pull-up | GPIO/UART Rx/Timer C Output/SPI 1 Chip Select (Active Low). This is a multifunction pin. |
| USB | USB |  |  |  |  |
| F1 | USBDM | I/O | VCCM_DIG | N/A | USB Data -. |
| G1 | USB DP | I/O | VCCM_DIG | N/A | USB Data +. |
| CapTouch Interface | CapTouch Interface |  |  |  |  |
| K15 | P0.0/CAPT_A | A | VCCM_DIG | Pull-up | GPIO (External Interrupt 1)/CapTouch A. This is a dual function pin. |
| J15 | P0.1/CAPT_B | A | VCCM_DIG | Pull-up | GPIO (External Interrupt 2)/CapTouch B. This is a dual function pin. |
| L15 | P0.2/CAPT_C | A | VCCM_DIG | Pull-up | GPIO (External Interrupt 3)/CapTouch C. This is a dual function pin. |
| K14 | P0.3/CAPT_D | A | VCCM_DIG | Pull-up | GPIO (External Interrupt 4)/CapTouch D. This is a dual function pin. |
| J14 | P0.4/CAPT_E | A | VCCM_DIG | Pull-up | GPIO (External Interrupt 5)/CapTouch E. This is a dual function pin. |
| L14 | P0.5/CAPT_F | A | VCCM_DIG | Pull-up | GPIO (External Interrupt 6)/CapTouch F. This is a dual function pin. |
| P14 | AGND CTOUCH | G | N/A | N/A | Capacitance to Digital Converter AC Shield. |
| System Clocks | System Clocks |  |  |  |  |
| P1 | LF_XTAL1 | A | RTC_VBACK | N/A | 32 kHz XTAL Pin. |
| N1 | LF_XTAL2 | A | RTC_VBACK | N/A | 32 kHz XTAL Pin. |
| D1 | HF_XTAL1 | A | DVDD | N/A | 16MHz XTAL Pin. |
| C1 | HF_XTAL2 | A | DVDD | N/A | 16MHz XTAL Pin. |
| Display | Display |  |  |  |  |
| E2 | VLCD FLY1 | A | VLCDVDD | N/A | LCD Flying Capacitor Top Plate. |
| F2 | VLCD FLY2 | A | VLCDVDD | N/A | LCD Flying Capacitor Bottom Plate. |
| D2 | VLCDVDD | S | N/A | N/A | Full-Scale LCDVoltage Output orVLCDSupply. |
| C2 | V_LCD_13 | A | VLCDVDD | N/A | One-Third (1/3) LCDVoltage. Leave this pin as |
| B1 | V_LCD_23 | A | VLCDVDD | N/A | no connect. Two-Thirds (2/3) LCDVoltage. Leave this pin as no connect. |

## Data Sheet

## ADuCM350

| Pin No. | Mnemonic | I/O 1 | I/O Supply 2 | GPIO Pull-Up/Down 2 | Description |
| - | - | - | - | - | - |
| B2 | P2.0/COM0 | I/O | VLCDVDD | Pull-up | GPIO/Common Output 0 for LCD Back Plane (COM 0). This is a dual function pin. |
| A2 | P2.1/COM1/RESX | I/O | VLCDVDD | Pull-up | GPIO/COM 1/Parallel Display Interface (PDI) Reset. This is a multifunction pin. |
| B3 | P2.2/COM2/CSX | I/O | VLCDVDD | Pull-up | GPIO/COM 2/PDI Chip Select. This is a multifunction pin. |
| A3 | P2.3/COM3/DCX | I/O | VLCDVDD | Pull-up | GPIO/COM 3/PDI Data Select. This is a multifunction pin. |
| B4 | P2.4/S1/RWX-RDX | I/O | VLCDVDD | Pull-up | GPIO/Segment Driver 1 (SEG 1)/PDI R/WX or RDX. This is a multifunction pin. |
| A4 | P2.5/S2/ECLOCK-WRX | I/O | VLCDVDD | Pull-up | GPIO/SEG 2/PDI E Clock Output (Motorola Bus Mode) or PDWrite Select (Intel® Bus Mode). |
| A5 | P1.0/S3/D0/SCL | I/O | VLCDVDD | Pull-down | This is a multifunction pin. GPIO/SEG 3/PDI D0/PDI Serial Port Clock. This is a multifunction pin. |
| B5 | P1.1/S4/D1/DOUT | I/O | VLCDVDD | Pull-down | GPIO/SEG 4/PDI D1/PDI Serial Port Data |
| A6 | P1.2/S5/D2/DIN | I/O | VLCDVDD | Pull-down | Output. This is a multifunction pin. GPIO/SEG 5/PDI D2/PDI Serial Port Data Input. This is a multifunction pin. |
| B6 | P1.3/S6/D3 | I/O | VLCDVDD | Pull-down | GPIO/SEG 6/PDI D3.This is amultifunction pin. |
| A7 | P1.4/S7/D4 | I/O | VLCDVDD | Pull-down | GPIO/SEG 7/PDI D4.This is amultifunction pin. |
| B7 | P1.5/S8/D5 | I/O | VLCDVDD | Pull-down | GPIO/SEG 8/PDI D5.This is amultifunction pin. |
| A8 | P1.6/S9/D6 | I/O | VLCDVDD | Pull-down | GPIO/SEG 9/PDI D6.This is amultifunction pin. |
| B8 | P1.7/S10/D7 | I/O | VLCDVDD | Pull-down | GPIO/SEG 10/PDI D7/System Clock Output. |
| A9 | P1.8/S11/D8 | I/O | VLCDVDD | Pull-down | GPIO/SEG 11/PDI D8.This is amultifunction |
| B9 | P1.9/S12/D9 | I/O | VLCDVDD | Pull-down | pin. GPIO/SEG 12/ PDI D9.This is amultifunction pin. |
| A10 | P1.10/S13/D10 | I/O | VLCDVDD | Pull-down | GPIO/SEG 13/PDI D10. This is a multifunction |
| B10 | P1.11/S14/D11 | I/O | VLCDVDD | Pull-down | GPIO/SEG 14/PDI D11. This is a multifunction pin. |
| A11 | P1.12/S15/D12 | I/O | VLCDVDD | Pull-down | GPIO/SEG 15/PDI D12. This is a multifunction pin. |
| B11 | P1.13/S16/D13 | I/O | VLCDVDD | Pull-down | GPIO/SEG 16/PDI D13. This is a multifunction |
| A12 | P1.14/S17/D14 | I/O | VLCDVDD | Pull-down | GPIO/SEG 17/PDI D14. This is a multifunction |
| B12 | P1.15/S18/D15 | I/O | VLCDVDD | Pull-down | pin. GPIO/SEG 18/PDI D15. This is a multifunction pin. |
| D15 | P2.6/S19/TE | I/O | VLCDVDD | Pull-down | GPIO/SEG 19/TE. This is a multifunction pin. |
| C15 | P2.7/S20/TOUTA | I/O | VLCDVDD | Pull-down | GPIO/SEG 20/Timer A Output. This is a multi- |
| B15 | P2.8/S21 | I/O | VLCDVDD | Pull-down | GPIO/SEG 21. This is a dual function pin. |
| A14 | P2.9/S22 | I/O | VLCDVDD | Pull-down | GPIO/SEG 22. This is a dual function pin. |
| A13 | P2.10/S23 | I/O | VLCDVDD | Pull-down | GPIO/SEG 23. This is a dual function pin. |
| B13 | P2.11/S24 | I/O | VLCDVDD | Pull-down | GPIO/SEG 24. This is a dual function pin. |
| B14 | P2.12/S25 | I/O | VLCDVDD | Pull-up | GPIO/SEG 25. This is a dual function pin. |
| D14 | P2.13/S26 | I/O | VLCDVDD | Pull-up | GPIO/SEG 26. This is a dual function pin. |
| E15 | P2.14/S27 | I/O | VLCDVDD | Pull-up | GPIO/SEG 27. This is a dual function pin. |
| A15 | P2.15/S28 | I/O | VLCDVDD | Pull-up | GPIO/SEG 28. This is a dual function pin. |
| F8 | P3.8/S29 | I/O | VLCDVDD | Pull-up | GPIO/SEG 29. This is a dual function pin. |
| F9 | P3.9/S30 | I/O | VLCDVDD | Pull-up | GPIO/SEG 30. This is a dual function pin. |
| C14 | P3.10/S31 | I/O | VLCDVDD | Pull-up | GPIO/SEG 31. This is a dual function pin. |
| E14 | P3.11/S32 | I/O | VLCDVDD | Pull-up | GPIO/SEG 32. This is a dual function pin. |

## ADuCM350

| Pin No. | Mnemonic | I/O 1 | I/O Supply 2 | GPIO Pull-Up/Down 2 | Description |
| - | - | - | - | - | - |
| Miscellaneous Digital Input/Output | Miscellaneous Digital Input/Output | Miscellaneous Digital Input/Output | Miscellaneous Digital Input/Output | Miscellaneous Digital Input/Output | Miscellaneous Digital Input/Output |
| K8 | RESETX | I | VCCM_DIG | Pull-up | Reset Pin (Active Low). |
| L1 | P4.0/I2CSCL | I/O | VCCM_DIG | Pull-up | GPIO (External Interrupt 0)/I 2 C Clock. This is a dual function pin. |
| L2 | P4.1/I2CSD | I/O | VCCM_DIG | Pull-up | GPIO/I 2 C Data. This is a dual function pin. |
| R1 | P4.2/TOUTB | I/O | VCCM_DIG | Pull-up | GPIO/Timer B Output. This is a dual function pin. |
| R2 | P0.10/TOUTC | I/O | VCCM_DIG | Pull-up | GPIO (External Interrupt 8)/Timer C Output. This is a dual function pin. |
| K2 | P0.11 | I/O | VCCM_DIG | Pull-up | GPIO (External Clock Input Pin). |
| N2 | BOOT | I | VCCM_DIG | Pull-down | The device enters serial download mode if this pin is held high during, and for a short time after, a reset. It executes user code after any reset event or if the pin is low. |
| A1 | DNC |  | N/A | N/A | Do Not Connect. Leave this pin floating. |
| Audio | Audio | Audio | Audio | Audio | Audio |
| K6 | P3.12/BEEP/BMCLK | I/O | VCCM_DIG | Pull-down | GPIO/Beeper Output Positive/I 2 S Bit Clock. This is a multifunction pin. |
| K7 | P3.13/BEEPX/SDATA | I/O | VCCM_DIG | Pull-down | GPIO/Beeper Output Negative/I 2 S Serial Data Output. This is a multifunction pin. |
| J6 | P3.14/LRCLK | I/O | VCCM_DIG | Pull-down | GPIO/I 2 SFrameClock.This is a dual function pin. |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 10. ALDO Line Regulation

<!-- image -->

Figure 11. ALDO Load Regulation

<!-- image -->

<!-- image -->

Figure 13. VREF Load Regulation

Figure 14. REF\_EXCITE Load Regulation

<!-- image -->

Figure 15. VBIAS Line Regulation

<!-- image -->

<!-- image -->

Figure 16. ADC TIA\_O INL (16-Bit) vs. Code (±150 µA)

<!-- image -->

Figure 17. ADC ADC TIA\_O DNL (16-Bit) vs. Code

<!-- image -->

Figure 18. ADC ADC TIA\_O INL (16-Bit) vs. Code (Temperature)

<!-- image -->

Figure 19. ADC TIA\_O DNL (16-Bit) vs. Code (Temperature)

Figure 20. ADC AN\_A INL (16-Bit) vs. Code

<!-- image -->

Figure 21. ADC AN\_A DNL (16-Bit) vs. Code

<!-- image -->

<!-- image -->

Figure 22. ADC AN\_A INL (16-Bit) vs. Code (Temperature)

<!-- image -->

Figure 23. ADC AN\_A DNL (16-Bit) vs. Code (Temperature)

<!-- image -->

Figure 24. Receive Channel Antialias Filter Roll-Off

<!-- image -->

Figure 25. DAC INL (12-Bit) vs. Code

Figure 26. DAC DNL (12-Bit) vs. Code

<!-- image -->

Figure 27. Noise Spectral Density

<!-- image -->

## ADuCM350

<!-- image -->

Figure 28. Settling Time of the DAC at RCAL

<!-- image -->

Figure 29. Impedance Measurement Magnitude Accuracy

<!-- image -->

Figure 30. Impedance Measurement Phase Accuracy

<!-- image -->

Figure 31. Impedance Measurement Magnitude Precision

Figure 32. Impedance Measurement Phase Precision

<!-- image -->

Figure 33. CapTouch Linearity

<!-- image -->

Figure 34. CapTouch SNR

<!-- image -->

12073-035

Figure 35. GPIO VOL vs. IOL

<!-- image -->

Figure 36. GPIO VOH vs. IOH

<!-- image -->

## ANALOG FRONT END

Figure 37. AFE System Block Diagram

<!-- image -->

For full details on the ADuCM350, refer to the UG-587 hardware reference manual.

The ADuCM350 is a high accuracy, configurable, AFE with a low power, peripheral rich, microcontroller subsystem.

## EXCITATION STAGE

A large range of impedances can be measured, depending on the application. Users can optimize the calibration resistor (RCAL), ac amplitude of the excitation waveform, and the current-to-voltage (IV) resistor to tailor fit the system to the application demands. Impedances can be measured from 80 Hz to ~75 kHz.

The excitation/transmit stage consists of a 12-bit DAC with an excitation buffer and an instrumentation amplifier in a feedback path to the DAC, which forces an accurate voltage across the impedance to be measured, thereby removing parasitics from the measurement system.

All measurements are referenced to a precision external resistor, which is used in the internal calibration loop to ensure no dc bias across an unknown impedance.

The switch matrix offers the user full configurability with 34 user selectable switches. The current carrying switches on both excitation buffer output and the transimpedance input are optimally sized for current loads. The switch matrix allows the device to measure and store offset and gain results. The ADuCM350 can self calibrate Rx offset and gain, Tx offset and gain, and switch leakage. This off loads the requirement for an extensive factory calibration routine and removes temperature and aging induced errors from measurements.

12073-037

Figure 38. Switch Matrix

<!-- image -->

12073-038

## ADuCM350

## MEASUREMENT STAGE

The AFE consists of a multiplexed input, 160 kSPS, 16-bit ADC with four dedicated voltage measurement channels and up to eight multiplexed current measurement channels using the onchip transimpedance amplifier. The multiplexed channels are filtered and differentially buffered prior to data conversion.

The ADC data can be interrogated using three methods.

- By raw data at 160 kSPS.
- At the output of a 50 Hz/60 Hz filter at 900 SPS.
- Through a discrete Fourier transform (DFT) engine.

The power line filter is optimized for fast settling, just 36.6 ms settling. Data at 900 SPS can be further decimated by the user without requiring additional filtering.

12073-040

Figure 39. Power Line Rejection Modeling

<!-- image -->

Figure 41. Rx Stage

<!-- image -->

The DFT engine performs a 2048-point single frequency discrete Fourier transform. It takes the 16-bit ADC output and converts it to complex impedance with real and imaginary components. As the ADC samples at 160 kSPS, this allows for a 79.5 Hz signal energy bandwidth, which gives excellent rejection of interferers.

Figure 40. Frequency Response, 2048-Point DFT at 20 kHz

<!-- image -->

## AFE CONTROL

Figure 42. AFE Control

<!-- image -->

The AFE can be controlled by the ARM Cortex-M3 via MMRs. All blocks within the AFE are fully controllable and observable using the MMR registers. Access the MMRs through an AHB bus or indirectly through a programmable sequencer. There are two dedicated DMA channels to remove burden from the ARM Cortex-M3 to manage data and control FIFOs.

The sequencer handles low level AFE operations and allows the AFE to perform its functions independently. It performs cycle accurate precision AFE measurements asynchronously of the core.

The sensor input configuration is very flexible and uses several techniques to ensure that there are no false touches (that is, no registering touches caused by a changing environment) on the external sensors. To minimize noise pickup from the system, the ADuCM350 CapTouch core includes several algorithms, such as median and averaging filtering measurements, as well as configurable excitation frequency and duty cycle. The subsystem includes a self timer and touch-and-release routines to optimize the power consumption and reduce the computing workload in the ARM Cortex-M3.

The sequencer allows the user to create parameterized waveforms using the waveform generator block. The waveforms can be trapezoids or sinusoids. Arbitrary waveforms are possible using the AFE sequencer and DMA transfers.

Figure 43. Waveform Generation

<!-- image -->

## CAPTOUCH FEATURES

The ADuCM350 incorporates a capacitive touch subsystem that interfaces with up to six capacitive touch channels in self capacitance mode and incorporates high performance capacitance sensing circuitry without external components.

Figure 44. CapTouch External Interface

<!-- image -->

## MICROSUBSYSTEM

## MEMORIES

The memory offerings for the ADuCM350 are as follows:

- 384 kB flash.
- 16 kB of flash configured for EEPROM emulation.
- 2 kB user information.
- 32 kB SRAM.
- 2 kB dedicated SRAM for USB endpoint.

## Flash

The ADuCM350 includes 384 kB of embedded flash memory, accessed using the flash controller. The flash controller is connected to the bus matrix as a slave device for core and DMA access, as well as the 32-bit AHB for MMR access.

The flash controller supports 384 kB of user space and 2 kB of information space. Read and write to flash are executed via AHB only. The 384 kB flash memory comprises one 256 kB flash array and one 128 kB flash array. The 256 kB flash memory array and 128 kB flash array are controlled by two separate flash controllers with separate register controls.

With respect to flash integrity, the device supports

- Automatic signature check of information space at reset
- User signature for application code
- Parity checking on a per access basis
- 20,000 cycle endurance with 20 ms erase and 20 μs program
- 100-year data retention at room temperature

## General-Purpose Flash

The device contains 16 kB of embedded flash memory for general purpose, such as EEPROM emulation.

## SRAM

There is 32 kB of SRAM on chip of which 16 kB is retained during hibernate mode and an optional 16 kB can be retained during hibernate for reduced leakage current.

## DEBUG CAPABILITY

The ADuCM350 supports two types of debug host interface: 4-wire JTAG debug (JTAG) interface and a serial 2-wire debug (SWD) interface.

The ADuCM350 incorporates the complete embedded trace of the ARM Cortex-M3 features to maximize code analysis, system profiling, and debugging capabilities.

## PROGRAMMABLE GPIOS

The ADuCM350 has 66 GPIO pins, most of which have multiple, configurable functions defined by user code. They can be configured as an input/output and have programmable pullup or pull-down resistors. All I/O pins are functional over the full supply range (VBAT = 1.8 V to 3.6 V).

In power saving mode, GPIO pins retain state; they tristate on reset to prevent any bus irritation. GPIOs of note are as follows:

- 32 pins multiplexed with LCD segment common pins
- Six pins multiplexed with CapTouch
- Nine pins on a dedicated VDDIO for ease of interfacing to peripherals

## TIMERS

## General-Purpose Timers

ADuCM350 has three identical general-purpose timers, each with a 16-bit count-up/count-down counter. The countup/count-down counter can be clocked from one of four user selectable clock sources. Any selected clock source can be scaled down using a prescaler of 16, 256, or 32,768.

## Watch Dog Timer (WDT)

The watchdog timer is a 16-bit count-down timer with a programmable prescaler. The prescaler source is selectable and can be scaled by a factor of 1, 16, 256, or 4096. The watchdog timer is clocked either by the 32 kHz crystal oscillator (LFXTAL) or by the 32 kHz on-chip oscillator (LFOSC).The watchdog timer (WDT) is used to recover from an illegal software state. After the WUT is enabled by user code, it requires periodic servicing to prevent it from forcing a reset or interrupt of the processor. A WDT timeout can generate a reset or an interrupt.

## Wake-Up Timer

The wake-up timer (WUT) consists of a 32-bit counter clocked from the 32 kHz external crystal (LFXTAL), 32 kHz internal oscillator (LFOSC), or peripheral clock (PCLK). The selected clock source can be scaled

## USB

The USB port on the ADuCM350 is a USB 2.0 full speed compliant port. The module consists of the USB controller, USB PHY, USB RAM, and a 2-channel DMA. An integrated regulator powered by VBUS supplies the USB PHY. A dedicated PLL with 60 MHz clock capability is available for clock generation.

The USB supports bulk, isochronous, interrupt, and control modes. It has seven hardware endpoint and a dedicated 2-channel DMA. It supports suspend and wakeup.

The controller hardware is supplemented by a complete set of USB device class drivers to provide complete USB functionality using a defined Micrium stack. The USB stack has a requirement for an RTOS to be on the system. Analog Devices, Inc., has developed its system using the Micrium μC/OS-II.

## POWER MANAGEMENT AND CLOCKING

## Power Modes

The PMU provides control of the ADuCM350 power modes and allows the ARM Cortex-M3 to control the clocks and power gating to reduce the dynamic power and hibernate power.

There are four power modes available; each mode provides an additional low power benefit with a corresponding reduction in functionality.

- Active mode-all peripherals can be enabled. Active power is managed by optimized clock management.
- Core sleep-the core is clock gated but the remainder of the system is active. No instructions can be executed in this mode, but DMA transfers can continue between peripherals and memory.
- System sleep-in system sleep, most peripherals are clock gated and are no longer user programmable; the interrupt controller remains active and the NVIC processes wake-up events for a limited number of sources.
- Hibernate mode-some limited state retention, limited number of wake-up interrupts, and the RTC is active.

The device also has a backup mode that supplies minimum power to the RTC and associated circuitry from a super capacitor. The RTC can run for &gt;12 hours with an 80 mF capacitor.

## Power Management

The ADuCM350 has an integrated power management system to optimize performance and extend battery life of the device. See the UG-587 hardware reference manual for additional details.

The power management system consists of

- Integrated analog and digital LDOs regulated to 1.8 V.
- Hibernate mode from 2.0 V to 3.6 V.
- High performance AFE measurement from 2.5 V to 3.6 V.
- Integrated power switches for low standby current in hibernate mode.
- Integrated smart diode trickle charger for a super capacitor for use in backup mode.
- Dedicated VDDIO voltage via nine GPIO pins for peripheral interoperability.
- Dedicated regulator for USB transceiver and bus supplied from the VUSB pin.
- Dedicated supervisory circuits for fail safe operation, including power supply monitors of DVDD during flash read/writes, PSM of VCCM to monitor supply during AFE measurements, and PSM on the LFXTAL block to monitor the clock source for RTC.

·

## Clocking

Two on-chip oscillators and driver circuitry for two external crystals are available on the ADuCM350: LFOSC is a 32 kHz internal oscillator, HFOSC is a 16 MHz internal oscillator, and LFXTAL is a 32 kHz external crystal oscillator, and HFXTAL is a 16 MHz external crystal oscillator.

The ADuCM350 supports either 8 MHz or 16 MHz resonant circuits. The HF RC oscillator has an accuracy of ±5%. A low jitter clock source is used for accurate AFE measurements.

The USB has a frequency accuracy requirement of ±200 ppm. The USB control logic must be clocked at &gt;30 MHz. A USBPHYCLK for clocking the USB PHY is also available and must use a 60 MHz clock.

The low frequency clocking is optimized for ultralow power applications. The RTC requires that the 32.768 kHz XTAL be activated to run for 12 hours off a fully charged 0.08 F super capacitor.

## Real Time Clock

The RTC contains a low power crystal oscillation circuit that operates in conjunction with a 32,768 Hz external crystal. It achieves 25 ppm performance in keeping time at 25°C when used with a 10 ppm crystal class load capacitors.

Features of the RTC include

- A 32-bit count register of the time in seconds from a known reference point.
- A prescaler that divides down the 32,768 Hz crystal input to 1 Hz to advance the seconds count.
- RTC alarm and interrupt flags.
- Digital trim capability to allow a positive or negative adjustment to the RTC count at fixed intervals.

## DISPLAY OPTIONS

## LCD Segment Display Driver and Controller

The ADuCM350 contains an on-chip LCD controller capable of directly driving an LCD panel. For LCD functionality, 36 pins are available on the device.

The LCD controller supports driving up to 128 segments, as well as selectable multiplex option. The static option consists of one backplane × 32 frontplanes and the 4× mux option consists of four backplanes × 32 frontplanes. The LCD controller also supports LCD waveform voltages that are generated using internal charge pump circuitry and support levels from 2.4 V up to 3.6 V LCDs, programmable frame rates, interrupt generation at the frame boundary (for updating LCD data), and the LCD frame clock (generated by using the on-board 32 kHz crystal).

## LCD Display Controller Options

The LCD controller also has the ability to drive external LCD display modules. It has 25 pins for the display interface, which support data transfers of up to 16 bits.

## ADuCM350

Display controller supports Type A, Type B, and Type C of the MIPI DBI Specification Version 2.0. Specifically, both Fixed-E mode and Clocked-E mode options of the Type A interface are supported, as well as all bus width options (8-/9-/16-bit data) for Type A and Type B, and 9-bit (Option 1) and 8-bit (Option 3) serial interfaces for Type C.

By using the display controller, the depth on various interfaces is as follows:

- 8-bit interface is 8, 12, or 16 bits per pixel (not 18 or 24).
- 9-bit interface is 18 bits per pixel (not 8, 12, 16, or 24).
- 16-bit interface is 8, 12, or 16 bits per pixel (not 18 or 24).

## AUDIO OPTIONS

The ADuCM350 has an integrated audio driver for beeper and an integrated I 2 S port.

## Beeper

The beeper driver module in the ADuCM350 generates a differential square wave of programmable frequency. It drives an external piezoelectric sound component whose two terminals connect to the differential square wave output.

The beeper driver consists of a module that can deliver frequencies from 8 kHz to ~0.25 kHz. It operates on a fixed independent 32 kHz (32,768 Hz) clock source that is unaffected by changes in system clocks.

A timer allows for programmable tone durations from 4 ms to 1.02 sec in 4 ms increments. Single-tone (pulse) and multitone (sequence) modes provide versatile playback options.

In sequence mode, the beeper can be programmed to play any number of tone pairs from 1 to 254 (2 to 508 tones) or be programmed to play forever (until stopped by the user). Interrupts are available to indicate the start or end of any beep, the end of a sequence, or that the sequence is nearing completion.

## I 2 S

The device supports I 2 S. The purpose of the I 2 S port is to provide audio data to an amplifier, which drives a small speaker. The I 2 S features available on the ADuCM350 include the following:

- Data samples of up to 24 bits.
- Frame clocks from 8 kHz to 192 kHz.
- Master/slave mode.
- 8-deep Tx FIFOs.
- DMA mode with address autoincrement.
- Interrupt mode.
- Downsampling transfers.

## DEVELOPMENT SUPPORT DOCUMENTATION

The ADuCM350  hardware reference manual details the functionality of each block on the ADuCM350. It includes power management, clocking, memories, peripherals, and the AFE.

## HARDWARE

The EVAL-ADuCM350EBZ evaluation kit is available to prototype a user's sensor configuration with the ADuCM350. A selection of daughter cards are available to interrogate peripheral performance, including CapTouch, PDI, LCD segment, beeper, and I 2 S.

## SOFTWARE

The EVAL-ADuCM350EBZ includes a complete development and debug environment for the ADuCM350. The software development kit (SDK) for the ADuCM350 uses the IAR Embedded Workbench for ARM as its development environment.

The SDK consists of full working AFE examples of power-up sequences, calibration sequences, and measurement routines. These AFE example routines are documented in the UG-587 hardware reference manual with supporting timing diagrams.

The SDK also includes operating system (OS) aware drivers and example code for all the peripherals on the device, including SPI, I 2 C, CapTouch, PDI, and so forth.

Also available in the support package is the ADuCM350 AFE development GUI that operates from the National Instruments LabVIEW® environment. This GUI allows the user to rapidly prototype different sensors with the ADuCM350 AFE to evaluate its high precision performance.

## PACKAGING AND ORDERING INFORMATION

## OUTLINE DIMENSIONS

<!-- image -->

TOP VIEW

<!-- image -->

BALL DIAMETER

<!-- image -->

<!-- image -->

* COMPLIANT TO JEDEC STANDARDS MO-275-CCCE-1 WITH EXCEPTION TO PACKAGE HEIGHT.

Figure 45. 120-Ball Chip Scale Package Ball Grid Array [CSP\_BGA]

(BC-120-3)

Dimensions shown in millimeters

## ORDERING GUIDE

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADuCM350BBCZ | -40°C to +85°C | 120-Ball Chip Scale Package Ball Grid Array [CSP_BGA] | BC-120-3 |
| ADuCM350BBCZ-RL | -40°C to +85°C | 120-Ball Chip Scale Package Ball Grid Array [CSP_BGA] | BC-120-3 |
| EVAL-ADuCM350EBZ |  | Evaluation Board |  |

04-02-2013-A

## Data Sheet

## NOTES

ADuCM350

NOTES

I 2 C refers to a communications protocol originally developed by Philips Semiconductors (now NXP Semiconductors).

<!-- image -->

Data Sheet

[www.analog.com/ADuCM350](http://www.analog.com/ADuCM350?doc=ADuCM350.pdf)