<!-- lastmod 2015-12-01 -->
<!-- image -->

Known Good Die

## FEATURES

Four 10-bit DACs Buffered voltage output Guaranteed monotonic by design over all codes 10-bit temperature-to-digital converter 10-bit, 4-channel ADC DC input bandwidth Input range: 0 V to 2.28 V Temperature range: -40°C to +120°C Temperature sensor accuracy: ±3°C typical Supply range: 2.7 V to 5.5 V DAC output range: 0 V to VDD Power-down current: &lt;10 µA Internal 2.28 VREF option Double-buffered input logic Buffered reference input Power-on reset to 0 V DAC output Simultaneous update of outputs (LDAC function) On-chip, rail-to-rail output buffer amplifier Compatible with SPI, I 2 C, QSPI, MICROWIRE, and DSP Support for SMBus packet error checking (PEC) Known good die (KGD): a die that is tested and guaranteed over the full specifications of the data sheet

## APPLICATIONS

Process control Smart battery chargers Portable equipment

## SPI-/I 2 C-Compatible Temperature Sensor with 4-Channel ADC and Quad Voltage Output

[ADT7517-KGD](http://www.analog.com/ADT7517?doc=ADT7517-KGD.pdf)

## GENERAL DESCRIPTION

The ADT7517-KGD combines a 10-bit temperature-to-digital converter, a 10-bit, 4-channel ADC, and a quad 10-bit DAC in die form. The ADT7517-KGD also includes a band gap temperature sensor and a 10-bit ADC to monitor and digitize the temperature reading to a resolution of 0.25°C.

The ADT7517-KGD operates from a single 2.7 V to 5.5 V supply. The input voltage range on the ADC channels is 0 V to 2.28 V , and the input bandwidth is dc. The reference for the ADC channels is derived internally. The output voltage of the DAC ranges from 0 V to VDD, with an output voltage settling time of 7 μs typical.

The ADT7517-KGD provides two serial interface options: a 4-wire serial interface that is compatible with SPI, QSPI™, MICROWIRE®, and DSP interface standards, and a 2-wire SMBus/I 2 C interface. The ADT7517-KGD features a standby mode that is controlled through the serial interface.

The reference for the four DACs is derived either internally or from a reference pad. The outputs of all DACs can be updated simultaneously using the software LDAC function or the external LDAC pad. The ADT7517-KGD incorporates a power-on reset circuit, ensuring that the DAC output powers up to 0 V and remains at 0 V until a valid write takes place.

Additional application and technical information can be found in the ADT7517 data sheet.

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

Rev. A Document Feedback Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However ,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

## ADT7517-KGD

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| DAC AC Characteristics.............................................................. |

## REVISION HISTORY

## 10/14-Rev. 0 to Rev. A

Change to Bond Pad Composition Value, Table 6 ..................... 11

8/13-Revision 0: Initial Version

| Timing Diagrams ..........................................................................7 |
| - |
| Absolute Maximum Ratings ............................................................8 |
| ESD Caution...................................................................................8 |
| Pin Configuration and Function Descriptions..............................9 |
| Outline Dimensions....................................................................... 11 |
| Die Specifications and Assembly Recommendations ........... 11 |
| Ordering Guide .......................................................................... 11 |

## SPECIFICATIONS

Temperature range: -40°C to +120°C, VDD = 2.7 V to 5.5 V , GND = 0 V , REFIN = 2.25 V , unless otherwise noted.

## Table 1.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| DAC DC PERFORMANCE 1, 2 |  |  |  |  |  |
| Resolution |  | 10 |  | Bits |  |
| Relative Accuracy |  | ±0.5 | ±4 | LSB |  |
| Differential Nonlinearity |  | ±0.05 | ±0.5 | LSB | Guaranteed monotonic over all codes |
| Offset Error |  | ±0.4 | ±2 | %of FSR |  |
| Gain Error |  | ±0.3 | ±2 | %of FSR |  |
| Lower Deadband |  | 20 | 65 | mV | Lower deadband exists only if offset error is negative |
| Upper Deadband |  | 60 | 100 | mV | Upper deadband exists ifV REF =V DD and offset error plus gain error is positive |
| Offset Error Drift 3 |  | -12 |  | ppmof FSR/°C |  |
| Gain Error Drift 3 |  | -5 |  | ppmof FSR/°C |  |
| DC Power Supply Rejection Ratio 3 |  | -60 |  | dB | ∆V DD = ±10% |
| DC Crosstalk 3 |  | 200 |  | µV | See Figure 5 |
| ADC DC ACCURACY |  |  |  |  | MaximumV DD =5V |
| Resolution |  |  | 10 | Bits |  |
| Total Unadjusted Error (TUE) |  | 2 | 3 | %of FSR | V DD = 2.7V to 5.5V |
| Offset Error |  |  | 2 | %of FSR | V DD = 3.3V ± 10% |
|  |  |  | ±0.5 | %of FSR |  |
| Gain Error |  |  | ±2 | %of FSR |  |
| ANALOG INPUTS |  |  |  |  |  |
| Input Voltage Range | 0 |  | 2.28 | V | AIN1 to AIN4, C4 = 0 in Control Configuration 3 |
|  | 0 |  | V DD | V | AIN1 to AIN4, C4 = 1 in Control Configuration 3 |
| DC Leakage Current |  |  | ±1.5 | µA |  |
| Input Capacitance |  | 5 | 20 | pF |  |
| Input Resistance |  | 10 |  | MΩ |  |
| THERMAL CHARACTERISTICS |  |  |  |  |  |
| Internal Temperature Sensor |  |  |  |  | Internal reference used, averaging on |
| Accuracy atV DD = 3.3V ± 10% |  | ±3 | ±7 | °C | T A = 0°C to 85°C |
| Accuracy atV DD =5V±5% |  | ±3 | ±7 | °C | T A = 0°C to 85°C |
| Resolution |  |  | 10 | Bits | Equivalent to 0.25°C |
| Long-Term Drift |  | 0.25 |  | °C | Drift over 10 years if part is operated at 55°C |
| External Temperature Sensor |  |  |  |  | External transistor = 2N3906 |
| Accuracy atV DD = 3.3V ± 10% |  | ±3 | ±7 | °C | T A = 0°C to 85°C |
| Accuracy atV DD =5V±5% |  | ±3 | ±7 | °C | T A = 0°C to 85°C |
| Resolution |  |  | 10 | Bits | Equivalent to 0.25°C |
| Output Source Current |  | 180 |  | µA | High level |
|  |  | 11 |  | µA | Low level |
| Thermal Voltage Output |  |  |  |  |  |
| 8-Bit DAC Output |  |  |  |  |  |
| Resolution | 1 |  |  | °C |  |
| Scale Factor |  | 8.97 |  | mV/°C | 0V toV REF output, T A = -40°C to +120°C |
| 10-Bit DAC Output |  |  |  |  |  |
| Resolution | 0.25 |  |  | °C |  |
| Scale Factor |  | 2.2 |  | mV/°C | 0V toV REF output, T A = -40°C to +120°C |
|  |  | 4.39 |  | mV/°C | 0V to 2V REF output, T A = -40°C to +120°C |

## ADT7517-KGD

| Parameter | Min Typ | Max | Unit Test Conditions/Comments |
| - | - | - | - |
| CONVERSIONTIMES |  |  | Single-channel mode |
| Slow ADC |  |  |  |
| V DD /AIN | 11.4 | ms | Averaging (16 samples) on |
|  |  |  | (16 |
| Internal Temperature | 11.4 | ms | Averaging samples) on |
|  | 712 | µs | Averaging off |
| External Temperature | 24.22 | ms | Averaging (16 samples) on |
|  |  | ms | Averaging off |
| Fast ADC | 1.51 |  |  |
| V /AIN Internal Temperature External Temperature | 712 44.5 2.14 134 | µs µs ms µs | Averaging (16 samples) on Averaging off Averaging (16 on |
|  |  | ms | samples) Averaging off |
|  |  | µs | Averaging off |
|  | 14.25 |  | Averaging (16 samples) on |
| ROBIN UPDATE RATE 4 |  |  |  |
|  | 890 |  |  |
| ROUND |  |  | Time to complete one measurement cycle through all channels |
| Slow ADC at 25°C |  |  |  |
| Averaging On | 79.8 | ms | AIN1 and AIN2 are selected on Pad 8 and Pad 9 |
| Averaging Off | 4.99 | ms | AIN1 and AIN2 are selected on Pad 8 and Pad 9 |
| Averaging On | 94.76 | ms | D+ and D- are selected on Pad 8 and Pad 9 |
| Averaging Off | 9.26 | ms | D+ and D- are selected on Pad 8 and Pad 9 |
| Fast ADC at 25°C |  |  |  |
| Averaging On | 6.41 | ms | AIN1 and AIN2 are selected on Pad 8 and Pad 9 |
| Averaging Off | 400.84 | µs | AIN1 and AIN2 are selected on Pad 8 and Pad 9 |
| Averaging On | 21.77 | ms | D+ and D- are selected on Pad 8 and Pad 9 |
| Averaging Off | 3.07 | ms | D+ and D- are selected on Pad 8 and Pad 9 |
| DAC EXTERNAL REFERENCE INPUT 3 |  |  |  |
| V REF Input Range | 1 | V DD V | Buffered reference |
| V REF Input Impedance | >10 | MΩ | Buffered reference and power-down mode |
| Reference Feedthrough | -90 | dB | Frequency = 10 kHz |
| Channel-to-Channel Isolation | -75 | dB | Frequency = 10 kHz |
| ON-CHIP REFERENCE 3 |  |  |  |
| Reference Voltage | 2.2662 2.28 | 2.2938 V |  |
| Temperature Coefficient | 80 |  | ppm/°C |
| OUTPUT CHARACTERISTICS 3 Output Voltage 5 DC Output Impedance | 0.001 0.5 | V DD - 0.1 V Ω | This is a measure of the minimum and maximum drive capability of the output amplifier 5V |
| Short-Circuit Current | 25 | mA | V DD = |
|  | 16 | mA | V DD = 3V |
|  | 2.5 | µs | Coming mode,V DD = 5V |
| Power-Up Time |  |  | out of power-down out of power-down |
| 3 | 5 | µs | Coming mode,V DD = 3.3V |
| DIGITAL INPUTS |  |  |  |
| Input Current |  | ±1 µA | V IN = 0V toV DD |
| Input LowVoltage,V IL |  | 0.8 | V |
| Input High Voltage,V IH Pad Capacitance | 1.89 3 | V 10 | pF All digital inputs |
| SCL, SDA Glitch Rejection |  | 50 ns | Input filtering suppresses noise spikes of less |
| LDAC Pulse Width | 20 | ns | Edge triggered input |

## Known Good Die

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| DIGITAL OUTPUT |  |  |  |  |  |
| Output High Voltage,V OH | 2.4 |  |  | V | I SOURCE = I SINK = 200 µA |
| Output LowVoltage,V OL |  |  | 0.4 | V | I OL =3mA |
| Output High Current, I OH |  |  | 1 | mA | V OH = 5V |
| Output Capacitance, C OUT |  |  | 50 | pF |  |
| INT/INT Output Saturation Voltage |  |  | 0.8 | V | OUT |
|  |  |  |  |  | I =4mA |
| I 2 CTIMING CHARACTERISTICS 6, 7 |  |  |  |  | See Figure 2 |
| Serial Clock Period, t 1 | 2.5 |  |  | µs | Fast mode I 2 C |
| Data In Setup Time to SCL High, t 2 | 50 |  |  | ns |  |
| Data Out Stable After SCL Low, t 3 | 0 |  |  | ns |  |
| SDA Low SetupTime to SCL Low (Start Condition), t 4 | 50 |  |  | ns |  |
| SDAHigh HoldTime After SCL High (Stop Condition), t 5 | 50 |  |  | ns |  |
| SDA and SCL Fall Time, t 6 |  |  | 300 | ns |  |
| SDA and SCL Rise Time, t 7 |  |  | 300 8 | ns |  |
| SPI TIMING CHARACTERISTICS 3, 9 |  |  |  |  | See Figure 3 |
| CS to SCLK Setup Time, t 1 | 0 |  |  | ns |  |
| SCLK High Pulse Width, t 2 | 50 |  |  | ns |  |
| SCLK Low Pulse Width, t 3 | 50 |  |  | ns |  |
| Data Access Time After SCLK Falling Edge, t 4 10 |  |  | 35 | ns |  |
| Data Setup Time Prior to SCLK Rising Edge, t 5 | 20 |  |  | ns |  |
| Data Hold Time After SCLK Rising Edge, t 6 | 0 |  |  | ns |  |
| CS to SCLK Hold Time, t 7 | 0 |  |  | µs |  |
| CS to DOUT High Impedance, t 8 |  |  | 40 | ns |  |
| POWER REQUIREMENTS |  |  |  |  |  |
| V DD | 2.7 |  | 5.5 | V |  |
| V DD Settling Time |  |  | 50 | ms | V DD settles to within 10% of its final voltage level |
| I DD (Normal Mode) 11 |  |  | 3 | mA | V DD = 3.3 V,V IH =V DD , andV IL =GND V DD = 5 V,V IH =V DD , andV IL =GND |
| DD |  | 2.2 | 3 10 | mA µA | V DD = 3.3 V,V IH =V DD , andV IL =GND |
| I (Power-Down Mode) |  |  | 10 | µA | V DD = 5 V,V IH =V DD , andV IL =GND |
| Power Dissipation |  |  | 10 | mW | V DD = 3.3 V, normal mode |
|  |  |  | 33 | µW | V DD = 3.3 V, shutdown mode |

## DAC AC CHARACTERISTICS

VDD = 2.7 V to 5.5 V , RL = 4.7 kΩ to GND, CL = 200 pF to GND, 4.7 kΩ to VDD, all specifications TMIN to TMAX, unless otherwise noted.

## Table 2.

| Parameter 1 | Min | Typ 2 | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| Output Voltage Settling Time |  | 7 | 9 | µs | V REF =V DD =5V, 1/4 scale to 3/4 scale change (0x100 to 0x300) |
| Slew Rate |  | 0.7 |  | V/µs |  |
| Major Code Change Glitch Energy |  | 12 |  | nV-sec | 1 LSB change around major carry |
| Digital Feedthrough |  | 0.5 |  | nV-sec |  |
| Digital Crosstalk |  | 1 |  | nV-sec |  |
| Analog Crosstalk |  | 0.5 |  | nV-sec |  |
| DAC-to-DAC Crosstalk |  | 3 |  | nV-sec |  |
| Multiplying Bandwidth |  | 200 |  | kHz | V REF = 2V ± 0.1V p-p |
| Total Harmonic Distortion |  | -70 |  | dB | V REF = 2.5V ± 0.1V p-p; frequency = 10 kHz |

## TIMING DIAGRAMS

<!-- image -->

Figure 2. I 2 C Bus Timing Diagram

<!-- image -->

Figure 3. SPI Bus Timing Diagram

<!-- image -->

10686-004

Figure 4. Load Circuit for Access Time and Bus Relinquish Time

<!-- image -->

Figure 5. Load Circuit for DAC Outputs

## ABSOLUTE MAXIMUM RATINGS

Table 3.

| Parameter | Rating |
| - | - |
| V DD toGND | -0.3V to +7V |
| Analog Input Voltage toGND | -0.3V toV DD + 0.3V |
| Digital Input Voltage toGND | -0.3V toV DD + 0.3V |
| Digital Output Voltage toGND | -0.3V toV DD + 0.3V |
| Reference Input Voltage toGND | -0.3V toV DD + 0.3V |
| Operating Temperature Range | -40°C to +120°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature | 150°C |
| IR Reflow Soldering |  |
| Peak Temperature | 220°C (0°C/5°C) |
| Time at Peak Temperature | 10 sec to 20 sec |
| Ramp-Up Rate | 3°C/sec maximum |
| Ramp-Down Rate | -6°C/sec maximum |
| Time 25°C to Peak Temperature | 6 minutes maximum |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## Table 4. I 2 C Address Selection

| ADDPad | I 2 C Address |
| - | - |
| Low | 1001 000 |
| Floating | 1001 010 |
| High | 1001 011 |

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

10686-006

Figure 6. Pad Configuration

Table 5. Pad Function Descriptions

| Pad No. | X-Axis (µm) | Y-Axis (µm) | Mnemonic | Description |
| - | - | - | - | - |
| 1 | -764 | +763 | V REF -IN | Reference Input Pad for All Four DACs. This input is buffered and has an input range from |
| 2 | -764 | +608 | CS | 1V toV DD . SPI Active Low Control Input. CS is the frame synchronization signal for the input data.When CS goes low, it enables the input register, and data is transferred in on the rising edges and out on the falling edges of the subsequent serial clocks. It is recommended that this pad be tied high toV DD when operating the serial interface in I 2 C mode. |
| 3 | -764 | +305 | GND | Analog Ground. |
| 4 | -764 | +155 | GND | Analog Ground. |
| 5 | -764 | +1 | GND | Analog Ground. |
| 6 | -764 | -152 | V DD | Positive Supply Voltage, 2.7V to 5.5 V.The supply should be decoupled to ground. |
| 7 | -764 | -306 | V DD | Positive Supply Voltage, 2.7V to 5.5 V.The supply should be decoupled to ground. |
| 8 | -764 | -502 | D+/AIN1 | Positive Connection to External Temperature Sensor (D+). Analog Input (AIN1). Single-ended analog input channel. Input range is 0V to 2.28V or 0V toV DD . |
| 9 | -764 | -1045 | D-/AIN2 | Negative Connection to External Temperature Sensor (D-). Analog Input (AIN2). Single-ended analog input channel. Input range is 0V to 2.28V or 0V toV DD . |
| 10 | +764 | -1045 | LDAC/AIN3 | Active Low Control Input (LDAC). Transfers the contents of the input registers to their respective DAC registers. A falling edge on this pad forces any or all DAC registers to be updated if the input registers have new data. A minimum pulse width of 20 ns must be applied to the LDAC pad to ensure proper loading of a DAC register. LDAC allows the simultaneous updating of all DAC outputs. Bit C3 of the Control Configuration 3 register enables the LDAC pad. By default, the LDAC pad controls the loading of the DAC registers. Analog Input (AIN3). Single-ended analog input channel. Input range is 0V to 2.28V or |
| 11 | +764 | -579 | INT/INT | Over Limit Interrupt. The output polarity of this pad can be set to provide an active low or active high interrupt when temperature,V DD , or AIN limits are exceeded. The default is active low. This open-drain output requires a pull-up resistor. |
| 12 | +764 | -425 | DOUT/ADD | SPI Serial Data Output (DOUT). Logic output. Data is clocked out of any register at this pad on the falling edge of SCLK. This open-drain output requires a pull-up resistor. I 2 CSerial Bus Address Selection Pad (ADD). Logic input.Whenthis pad is low, the I 2 Caddress is set to 1001 000; when the pad is left floating, the I 2 C address is set to 1001 010; when the pad is high, the I 2 C address is set to 1001 011.The I 2 C address set by the ADDpad is not latched by the device until after the address is sent twice. On the eighth SCL cycle of the second valid communication, the serial bus address is latched in. Any subsequent change on this pad has no effect on the I 2 C serial bus address. |

## ADT7517-KGD

## Known Good Die

| Pad No. | X-Axis (µm) | Y-Axis (µm) | Mnemonic | Description |
| - | - | - | - | - |
| 13 | +764 | -271 | SDA/DIN | I 2 C Serial Data Input/Output (SDA). I 2 C serial data to be loaded into the registers of the part and read from these registers is provided on this pad.This open-drain configuration requires a pull-up resistor. SPI Serial Data Input (DIN). Serial data to be loaded into the registers of the part is provided on this pad. Data is clocked into a register on the rising edge of SCLK. This open-drain configuration requires a pull-up resistor. |
| 14 | +764 | -117 | SCL/SCLK | I 2 C Serial Clock Input (SCL)/SPI Serial Clock Input (SCLK). This pad is the clock input for the serial port. The serial clock is used to clock data out of any register of the ADT7517-KGD and also to clock data into any register that can be written to. This open-drain configuration requires a pull-up resistor. |
| 15 | +764 | +1043 | AIN4 | Analog Input. Single-ended analog input channel. Input range is 0V to 2.28V or0V toV DD . |
| 16 | +338 | +1092 | V OUT -D | Buffered Analog Output Voltage from DAC D. The output amplifier has rail-to-rail operation. |
| 17 | -83 | +1092 | V OUT -C | Buffered Analog Output Voltage from DAC C. The output amplifier has rail-to-rail operation. |
| 18 | -285 | +1092 | V OUT -B | Buffered Analog Output Voltage from DAC B. The output amplifier has rail-to-rail operation. |
| 19 | -503 | +1092 | V OUT -A | Buffered Analog Output Voltage from DAC A. The output amplifier has rail-to-rail operation. |

## OUTLINE DIMENSIONS

Figure 7. 19-Pad Bare Die [CHIP] (C-19-1) Dimensions shown in millimeters

<!-- image -->

## DIE SPECIFICATIONS AND ASSEMBLY RECOMMENDATIONS

## Table 6. Die Specifications

| Parameter | Value | Unit |
| - | - | - |
| Chip Size | 1707 × 2362 | µm |
| Scribe Line Width | 118 × 168 | µm |
| Die Size | 1825 × 2530 | µm |
| Thickness | 356 | µm |
| Bond Pad | 76 | µm(minimum) |
| Bond Pad Composition | 99.5% Al, 0.5% Cu | % |
| Backside | Not applicable | Not applicable |
| Passivation | Nitride | Not applicable |

## Table 7. Assembly Recommendations

| Assembly Component | Recommendation |
| - | - |
| Die Attach | No special requirements |
| Bonding Method | Gold ball or aluminum wedge |
| Bonding Sequence | Pad 3, Pad 4, and Pad 5 first |

## ORDERING GUIDE

| Model | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADT7517-KGD-DF | -40°C to +120°C | 19-Pad Bare Die [CHIP] | C-19-1 |

I 2 C refers to a communications protocol originally developed by Philips Semiconductors (now NXP Semiconductors).

<!-- image -->