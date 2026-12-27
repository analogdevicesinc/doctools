<!-- lastmod 2015-04-22 -->
<!-- image -->

<!-- image -->

## Features

-  65 MsPs Maximum sampling rate
-  Ultra Low Power Dissipation 12 mW/Channel at 20MsPs 20 mW/Channel at 40MsPs 25 mW/Channel at 50MsPs 30 mW/Channel at 65MsPs
-  61.6 dB snr at 8 MHz FIn
-  0.5 µs startup from sleep, 15 µs from Power Down
-  reduced Power Dissipation Modes Available
-  Internal reference Circuitry with no external Components required
-  Coarse and Fine Gain Control
-  Internal offset Correction
-  1.8v supply voltage
-  serial LvDs output
-  64 Lead 9 x 9 mm sMt Package

v00.1111

## HMCAD1104

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

## typical applications

-  Medical Imaging
-  Wireless Infrastructure
-  test and Measurement
-  Instrumentation

## Pin compatible Parts

-  HMCAD1100
-  HMCAD1101
-  HMCAD1102

## Functional Diagram

Figure 1. Functional Block Diagram

<!-- image -->

<!-- image -->

<!-- image -->

## General Description

HMCAD1104 is a high  performance  low  power  octal  analog-to-digital  converter  (ADC).  the  ADC  is  based  on  a proprietary structure and employs internal reference circuitry, a serial control interface and serial LvDs output data. Data and frame synchronization output clocks are supplied for data capture at the receiver.

various modes and configuration settings can be applied to the ADC through the serial control interface (sPI). each channel can be powered down independently and data format can be selected through this interface. A full chip idle mode can be set by a single external pin. register settings determine the exact function of this external pin.

the HMCAD1104 is designed to easily interface with field-programmable gate arrays (FPGAs) from several vendors.

the very low start up times for the HMCAD1104 allows significant power reduction in duty-cycled systems, by utilizing the sleep Modes or Power Down Mode when the receive path is idle.

## electrical Specifications

## Dc electrical Specifications,

AvDD = 1.8v, DvDD = 1.8v, ovDD = 1.8v, 50 MsPs clock, 50% clock duty cycle,

-1 dBFs 8 MHz input signal, 12 bit output format, unless otherwise noted

| Parameter | Description | Min | typ | Max | Unit |
| - | - | - | - | - | - |
| DC accuracy | DC accuracy | DC accuracy | DC accuracy | DC accuracy | DC accuracy |
| no Missing Codes |  | Guaranteed |  |  |  |
| offset error | offset error after internal digital offset correction |  | 1 |  | LsB |
| Gain error |  |  |  | ±6 | %Fs |
| Gain Matching | Gain matching between channels. ±3sigma value at worst case conditions |  | ±0.5 |  | %Fs |
| DnL | Differential nonlinearity (10-bit level) |  | ±0.15 |  | LsB |
| InL | Integral nonlinearity (10-bit level) |  | ±0.2 |  | LsB |
| v CM | Common mode voltage output |  | v AvDD /2 |  |  |
| Analog Input | Analog Input | Analog Input | Analog Input | Analog Input | Analog Input |
| Input Common Mode | Analog input common mode voltage | v CM -0.1 |  | v CM +0.2 | v |
| Full scale range | Differential input voltage range |  | 2 |  | vpp |
| Input Capacitance | Differential input capacitance |  | 2 |  | pF |
| Bandwidth | Input Bandwidth | 500 |  |  | MHz |
| Power Supply | Power Supply | Power Supply | Power Supply | Power Supply | Power Supply |
| Analog supply voltage |  | 1.7 | 1.8 | 2 | v |
| Digital supply voltage | Digital and output driver supply voltage | 1.7 | 1.8 | 2 | v |
| ovDD supply voltage | Digital CMos Input supply voltage | 1.7 | 1.8 | 3.6 | v |
| temperature |  |  |  |  |  |
| operating temperature | operating free-air temperature | -40 |  | 85 | °C |

v00.1111

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

<!-- image -->

<!-- image -->

## ac electrical Specifications - 20 MSPS

AvDD = 1.8v, DvDD = 1.8v, ovDD = 1.8v, 20 MsPs clock, 50% clock duty cycle,

-1 dBFs 8 MHz input signal, 12 bit output format, ilvds*=010, perfm\_cntrl=100, unless otherwise noted

| Parameter | Description | Min | typ | Max | Unit |
| - | - | - | - | - | - |
| Performance |  |  |  |  |  |
| snr | signal to noise ratio |  |  |  |  |
|  | F In = 8 MHz | 60 | 61.6 |  | dBFs |
|  | F In = 30 MHz |  | 61.4 |  | dBFs |
| sInAD | signal to noise and Distortion ratio |  |  |  |  |
|  | F In = 8 MHz | 60 | 61.6 |  | dBFs |
|  | F In = 30 MHz |  | 61 |  | dBFs |
| sFDr | spurious Free Dynamic range |  |  |  |  |
|  | F In = 8 MHz | 70 | 81 |  | dBc |
|  | F In = 30 MHz |  | 77 |  | dBc |
| HD2 | second order Harmonic Distortion |  |  |  |  |
|  | F In = 8 MHz | 80 | 90 |  | dBc |
|  | F In = 30 MHz |  | 90 |  | dBc |
| HD3 | third order Harmonic Distortion |  |  |  |  |
|  | F In = 8 MHz | 70 | 81 |  | dBc |
|  | F In = 30 MHz |  | 77 |  | dBc |
| enoB | effective number of Bits |  |  |  |  |
|  | F In = 8 MHz |  | 9.9 |  | bits |
|  | F In = 30 MHz |  | 9.8 |  | bits |
| Crosstalk | signal applied to 7 channels (F In0 ). Measurement taken on one channel with full scale at F In1 . F In1 = 8 MHz, F In0 = 9.9 MHz |  | 95 |  | dBc |
| Power Supply |  |  |  |  |  |
| Analog supply Current |  |  | 28.2 |  | mA |
| Digital supply Current | Digital and output driver supply |  | 23.5 |  | mA |
| Analog Power Dissipation |  |  | 50.7 |  | mW |
| Digital Power Dissipation |  |  | 42.3 |  | mW |
| total Power Dissipation |  |  | 93 |  | mW |
| Power Down Dissipation | Power down mode dissipation |  | 10 |  | µW |
| sleep Mode Dissipation | Deep sleep mode power dissipation |  | 30 |  | mW |
| sleep Channel Mode Dissipation | Power dissipation with all channels in sleep channel mode (Light sleep) |  | 46 |  | mW |
| Clock Inputs |  |  |  |  |  |
| Max. Conversion rate |  | 20 |  |  | MsPs |
| Min. Conversion rate |  |  |  | 15 | MsPs |

v00.1111

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

<!-- image -->

<!-- image -->

## ac electrical Specifications - 40 MSPS

AvDD = 1.8v, DvDD = 1.8v, ovDD = 1.8v, 40 MsPs clock, 50% clock duty cycle,

-1 dBFs 8 MHz input signal, 12 bit output format, ilvds*=010, perfm\_cntrl=100, unless otherwise noted

| Parameter | Description | Min | typ | Max | Unit |
| - | - | - | - | - | - |
| Performance |  |  |  |  |  |
| snr | signal to noise ratio |  |  |  |  |
|  | F In = 8 MHz | 60 | 61.6 |  | dBFs |
|  | F In = 30 MHz |  | 61.6 |  | dBFs |
| sInAD | signal to noise and Distortion ratio |  |  |  |  |
|  | F In = 8 MHz | 60 | 61.6 |  | dBFs |
|  | F In = 30 MHz |  | 61.4 |  | dBFs |
| sFDr | spurious Free Dynamic range |  |  |  |  |
|  | F In = 8 MHz | 70 | 81 |  | dBc |
|  | F In = 30 MHz |  | 77 |  | dBc |
| HD2 | second order Harmonic Distortion |  |  |  |  |
|  | F In = 8 MHz | 80 | 90 |  | dBc |
|  | F In = 30 MHz |  | 90 |  | dBc |
| HD3 | third order Harmonic Distortion |  |  |  |  |
|  | F In = 8 MHz | 70 | 81 |  | dBc |
|  | F In = 30 MHz |  | 77 |  | dBc |
| enoB | effective number of Bits |  |  |  |  |
|  | F In = 8 MHz |  | 9.9 |  | bits |
|  | F In = 30 MHz |  | 9.9 |  | bits |
| Crosstalk | signal applied to 7 channels (F In0 ). Measurement taken on one channel with full scale at F In1 . F In1 = 8 MHz, F In0 = 9.9 MHz |  | 95 |  | dBc |
| Power Supply |  |  |  |  |  |
| Analog supply Current |  |  | 54 |  | mA |
| Digital supply Current | Digital and output driver supply |  | 35.2 |  | mA |
| Analog Power Dissipation |  |  | 97 |  | mW |
| Digital Power Dissipation |  |  | 63 |  | mW |
| total Power Dissipation |  |  | 161 |  | mW |
| Power Down Dissipation | Power down mode dissipation |  | 10 |  | µW |
| sleep Mode Dissipation | Deep sleep mode power dissipation |  | 41 |  | mW |
| sleep Channel Mode Dissipation | Power dissipation with all channels in sleep channel mode (Light sleep) |  | 71 |  | mW |
| Clock Inputs |  |  |  |  |  |
| Max. Conversion rate |  | 40 |  |  | MsPs |
| Min. Conversion rate |  |  |  | 20 | MsPs |

v00.1111

## HMCAD1104

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

<!-- image -->

<!-- image -->

## ac electrical Specifications - 50 MSPS

AvDD = 1.8v, DvDD = 1.8v, ovDD = 1.8v, 50 MsPs clock, 50% clock duty cycle,

-1 dBFs 8 MHz input signal, 12 bit output format, ilvds*=010, perfm\_cntrl=100, unless otherwise noted

| Parameter | Description | Min | typ | Max | Unit |
| - | - | - | - | - | - |
| Performance |  |  |  |  |  |
| snr | signal to noise ratio |  |  |  |  |
|  | F In = 8 MHz | 60 | 61.6 |  | dBFs |
|  | F In = 30 MHz |  | 61.6 |  | dBFs |
| sInAD | signal to noise and Distortion ratio |  |  |  |  |
|  | F In = 8 MHz | 60 | 61.6 |  | dBFs |
|  | F In = 30 MHz |  | 61.4 |  | dBFs |
| sFDr | spurious Free Dynamic range |  |  |  |  |
|  | F In = 8 MHz | 70 | 81 |  | dBc |
|  | F In = 30 MHz |  | 77 |  | dBc |
| HD2 | second order Harmonic Distortion |  |  |  |  |
|  | F In = 8 MHz | 80 | 90 |  | dBc |
|  | F In = 30 MHz |  | 85 |  | dBc |
| HD3 | third order Harmonic Distortion |  |  |  |  |
|  | F In = 8 MHz | 70 | 81 |  | dBc |
|  | F In = 30 MHz |  | 77 |  | dBc |
| enoB | effective number of Bits |  |  |  |  |
|  | F In = 8 MHz |  | 9.9 |  | bits |
|  | F In = 30 MHz |  | 9.9 |  | bits |
| Crosstalk | signal applied to 7 channels (F In0 ). Measurement taken on one channel with full scale at F In1 . F In1 = 8 MHz, F In0 = 9.9 MHz |  | 95 |  | dBc |
| Power Supply |  |  |  |  |  |
| Analog supply Current |  |  | 67 |  | mA |
| Digital supply Current | Digital and output driver supply |  | 43 |  | mA |
| Analog Power Dissipation |  |  | 120 |  | mW |
| Digital Power Dissipation |  |  | 77 |  | mW |
| total Power Dissipation |  |  | 197 |  | mW |
| Power Down Dissipation | Power down mode dissipation |  | 10 |  | µW |
| sleep Mode Dissipation | Deep sleep mode power dissipation |  | 46 |  | mW |
| sleep Channel Mode Dissipation | Power dissipation with all channels in sleep channel mode (Light sleep) |  | 83 |  | mW |
| Clock Inputs |  |  |  |  |  |
| Max. Conversion rate |  | 50 |  |  | MsPs |
| Min. Conversion rate |  |  |  | 20 | MsPs |

v00.1111

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

<!-- image -->

<!-- image -->

## ac electrical Specifications - 65 MSPS

AvDD = 1.8v, DvDD = 1.8v, ovDD = 1.8v, 65 MsPs clock, 50% clock duty cycle,

-1 dBFs 8 MHz input signal, 12 bit output format, ilvds*=010, perfm\_cntrl=100, unless otherwise noted

| Parameter | Description | Min | typ | Max | Unit |
| - | - | - | - | - | - |
| Performance |  |  |  |  |  |
| snr | signal to noise ratio |  |  |  |  |
|  | F In = 8 MHz | 60 | 61.6 |  | dBFs |
|  | F In = 30 MHz |  | 61.6 |  | dBFs |
| sInAD | signal to noise and Distortion ratio |  |  |  |  |
|  | F In = 8 MHz | 60 | 61.6 |  | dBFs |
|  | F In = 30 MHz |  | 61.4 |  | dBFs |
| sFDr | spurious Free Dynamic range |  |  |  |  |
|  | F In = 8 MHz | 70 | 81 |  | dBc |
|  | F In = 30 MHz |  | 77 |  | dBc |
| HD2 | second order Harmonic Distortion |  |  |  |  |
|  | F In = 8 MHz | 80 | 90 |  | dBc |
|  | F In = 30 MHz |  | 85 |  | dBc |
| HD3 | third order Harmonic Distortion |  |  |  |  |
|  | F In = 8 MHz | 70 | 77 |  | dBc |
|  | F In = 30 MHz |  | 77 |  | dBc |
| enoB | effective number of Bits |  |  |  |  |
|  | F In = 8 MHz |  | 9.9 |  | bits |
|  | F In = 30 MHz |  | 9.9 |  | bits |
| Crosstalk | signal applied to 7 channels (F In0 ). Measurement taken on one channel with full scale at F In1 . F In1 = 8 MHz, F In0 = 9.9 MHz |  | 95 |  | dBc |
| Power Supply |  |  |  |  |  |
| Analog supply Current |  |  | 87 |  | mA |
| Digital supply Current | Digital and output driver supply |  | 50 |  | mA |
| Analog Power Dissipation |  |  | 155 |  | mW |
| Digital Power Dissipation |  |  | 90 |  | mW |
| total Power Dissipation |  |  | 245 |  | mW |
| Power Down Dissipation | Power down mode dissipation |  | 10 |  | µW |
| sleep Mode Dissipation | Deep sleep mode power dissipation |  | 54 |  | mW |
| sleep Channel Mode Dissipation | Power dissipation with all channels in sleep channel mode (Light sleep) |  | 103 |  | mW |
| Clock Inputs |  |  |  |  |  |
| Max. Conversion rate |  | 50 |  |  | MsPs |
| Min. Conversion rate |  |  |  | 20 | MsPs |

v00.1111

## HMCAD1104

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

<!-- image -->

v00.1111

<!-- image -->

## Digital and Switching Specifications

AvDD = 1.8v, DvDD = 1.8v,  ovDD = 1.8v, unless otherwise noted

| Parameter | Description | Min | typ | Max | Unit |
| - | - | - | - | - | - |
| Clock Inputs |  |  |  |  |  |
| Duty Cycle |  | 20 |  | 80 | %high |
| Compliance |  |  | CMos, LvDs, LvPeCL | CMos, LvDs, LvPeCL |  |
| Input range, diff | Differential input swing | ±200 |  |  | mvpp |
| Input range, sine | Differential input swing, sine wave clock input | ±800 |  |  | mvpp |
| Input range, CMos | voltage input range CMos (CLKn connected to ground) |  | v ovDD |  |  |
| Input common mode voltage | Keep voltages within ground and voltage of ovDD | 0.3 |  | v ovDD -0.3 | v |
| Input capacitance | Differential |  | 2 |  | pF |
| Logic inputs (CMOS) |  |  |  |  |  |
| v HI | High Level Input voltage. v ovDD ≥ 3.0v | 2 |  |  | v |
| v HI | High Level Input voltage. v ovDD = 1.7v - 3.0v | 0.8 ·v ovDD |  |  | v |
| v LI | Low Level Input voltage. v ovDD ≥ 3.0v | 0 |  | 0.8 | v |
| v LI | Low Level Input voltage. v ovDD = 1.7v - 3.0v | 0 |  | 0.2·v ovDD | v |
| I HI | High Level Input leakage Current |  |  | ±10 | µA |
| I LI | Low Level Input leakage Current |  |  | ±10 | µA |
| C I | Input Capacitance |  | 3 |  | pF |
| Data outputs (LVDS) |  |  |  |  |  |
| Compliance |  |  | LvDs |  |  |
| v oUt | Differential output voltage |  | 350 |  | mv |
| v CM | output common mode voltage |  | 1.2 |  | v |
| output coding | Default/optional | offset | Binary/ 2's | complement |  |
| Timing Characteristics |  |  |  |  |  |
| Aperture delay |  |  | 0.8 |  | ns |
| Aperture jitter |  |  | <0.5 |  | ps |
| t sU | start up time from Power Down Mode and Deep sleep Mode to Active Mode. references have reached 99% of final value. see section 'Clock Frequency' | 260 |  | 992 | clock cycles |
| t sU | start up time from Power Down Mode and Deep sleep Mode to Active Mode in µs. |  | 15 |  | µs |
| t sLPCH | start up time from sleep Channel Mode to Active Mode |  | 0.5 |  | µs |
| t ovr | out of range recovery time |  | 1 |  | clock cycles |
| t LAt | Pipeline delay |  | 14 |  | clock cycles |
| LVDS Output Timing Characteristics | LVDS Output Timing Characteristics |  |  |  |  |
| t data | LCLK to data delay time (excluding programmable phase shift) |  | 250 |  | ps |
| t ProP | Clock propagation delay. | 7*t LvDs + 2.6 | 7*t LvDs + 3.5 | 7*t LvDs + 4.2 | ns |
|  | LvDs bit-clock duty-cycle | 45 |  | 55 | %LCLK cycle |
|  | Frame clock cycle-to-cycle jitter |  |  | 2.5 | %LCLK cycle |
| t eDGe | Data rise- and fall time 20% to 80% |  | 0.4 |  | ns |
| t CLKeDGe | Clock rise- and fall time 20% to 80% |  | 0.4 |  | ns |

For price, delivery and to place orders: Hittite Microwave Corporation, 2 elizabeth Drive, Chelmsford, MA 01824 Phone: 978-250-3343     Fax: 978-250-3373     order on-line at www.hittite.com Application support: Phone: 978-250-3343  or  apps@hittite.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  Inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at www.an alog.com Application support: Phone: 1-800-AnALoG-D

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

<!-- image -->

<!-- image -->

## absolute Maximum ratings

Applying voltages to the pins beyond those specified in  table  1  could  cause  permanent  damage  to  the circuit.

table 1: absolute Maximum ratings

| Pin | reference pin | rating |
| - | - | - |
| AvDD | Avss | -0.3v to +2.3v |
| DvDD | Dvss | -0.3v to +2.3v |
| ovDD | Avss | -0.3v to +3.9v |
| Avss / Dvss | Dvss / Avss | -0.3v to +0.3v |
| Analog inputs and outputs | Avss | -0.3v to +2.3v |
| CLKx | Avss | -0.3v to +3.9v |
| LvDs outputs | Dvss | -0.3v to +2.3v |
| Digital inputs | Dvss | -0.3v to +3.9v |

table 2: Maximum temperature ratings

| operating temperature | -40 to +85 °C |
| - | - |
| storage temperature | -60 to +150 °C |
| Maximum Junction temperature | 110 °C |
| thermal resistance (rth) | 25 °C/W |
| soldering Profile Qualification | J-stD-020 |
| esD sensivity HBM | Class 1C |
| esD sensivity CDM | Class III |

v00.1111

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

<!-- image -->

## eLeCtrostAtIC sensItIve DevICe oBserve HAnDLInG PreCAUtIons

stresses  above  those  listed  under  Absolute  Maximum ratings may cause permanent damage to the device. this is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. exposure  to  absolute  maximum  rating  conditions  for extended periods may affect device reliability.

<!-- image -->

## table 3: Pin Descriptions

| Pin number | Function | Description |
| - | - | - |
| 49, 50, 57 | AvDD | Analog power supply, 1.8v |
| 60 | ovDD | Digital CMos Inputs supply voltage |
| 3, 6, 9, 37, 40, 43, 46 | Avss | Analog ground |
| 1 | IP1 | Positive differential input signal, channel 1 |
| 2 | In1 | negative differential input signal, channel 1 |
| 4 | IP2 | Positive differential input signal, channel 2 |
| 5 | In2 | negative differential input signal, channel 2 |
| 7 | IP3 | Positive differential input signal, channel 3 |
| 8 | In3 | negative differential input signal, channel 3 |
| 10 | IP4 | Positive differential input signal, channel 4 |
| 11 | In4 | negative differential input signal, channel 4 |
| 38 | IP5 | Positive differential input signal, channel 5 |
| 39 | In5 | negative differential input signal, channel 5 |
| 41 | IP6 | Positive differential input signal, channel 6 |
| 42 | In6 | negative differential input signal, channel 6 |

For price, delivery and to place orders: Hittite Microwave Corporation, 2 elizabeth Drive, Chelmsford, MA 01824 Phone: 978-250-3343     Fax: 978-250-3373     order on-line at www.hittite.com Application support: Phone: 978-250-3343  or  apps@hittite.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  Inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at www.an alog.com Application support: Phone: 1-800-AnALoG-D

v00.1111

<!-- image -->

## Pin configuration and Description

Figure 2. Package Diagram

<!-- image -->

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

<!-- image -->

<!-- image -->

table 3: Pin Descriptions

| Pin number | Function | Description |
| - | - | - |
| 44 | IP7 | Positive differential input signal, channel 7 |
| 45 | In7 | negative differential input signal, channel 7 |
| 47 | IP8 | Positive differential input signal, channel 8 |
| 48 | In8 | negative differential input signal, channel 8 |
| 0, 12, 14, 36 | Dvss | Digital ground |
| 35 | DvDD | Digital and I/o power supply, 1.8v |
| 13 | PD | Power-down input. Activate after applying power in order to initialize the ADC correctly. Alternatively use the sPI power down feature |
| 15 | D1P | LvDs channel 1, positive output |
| 16 | D1n | LvDs channel 1, negative output |
| 17 | D2P | LvDs channel 2, positive output |
| 18 | D2n | LvDs channel 2, negative output |
| 19 | D3P | LvDs channel 3, positive output |
| 20 | D3n | LvDs channel 3, negative output |
| 21 | D4P | LvDs channel 4, positive output |
| 22 | D4n | LvDs channel 4, negative output |
| 27 | D5P | LvDs channel 5, positive output |
| 28 | D5n | LvDs channel 5, negative output |
| 29 | D6P | LvDs channel 6, positive output |
| 30 | D6n | LvDs channel 6, negative output |
| 31 | D7P | LvDs channel 7, positive output |
| 32 | D7n | LvDs channel 7, negative output |
| 33 | D8P | LvDs channel 8, positive output |
| 34 | D8n | LvDs channel 8, negative output |
| 23 | FCLKP | LvDs frame clock (1X), positive output |
| 24 | FCLKn | LvDs frame clock (1X), negative output |
| 25 | LCKP | LvDs bit clock, positive output |
| 26 | LCKn | LvDs bit clock, negative output |
| 51 | nC | not connected |
| 52 | tP | test pin, leave unconnected or connect to ground |
| 53 | vCM | Common mode output pin, 0.5*AvDD |
| 54 | nC | not connected |
| 55 | nC | not connected |
| 56 | nC | not connected |
| 58 | CLKP | Positive differential input clock |
| 59 | CLKn | negative differential input clock. |
| 61 | Csn | Chip select enable. Active low |
| 62 | sDAtA | serial data input |
| 63 | sCLK | serial clock input |
| 64 | resetn | reset sPI interface. Active low |

v00.1111

## HMCAD1104

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

<!-- image -->

<!-- image -->

## Serial interface

the HMCAD1104 configuration registers can be accessed through a serial interface formed by the pins sDAtA (serial interface data), sCLK (serial interface clock) and Csn (chip select, active low). the following occurs when Csn is set low:

- serial data are shifted into the chip
- At every rising edge of sCLK, the value present at sDAtA is latched
- sDAtA is loaded into the register every 24th rising edge of sCLK

Multiples of 24-bit words data can be loaded within a single active Csn pulse. If more than 24 bits are loaded into sDAtA during one active Csn pulse, only the first 24 bits are kept. the excess bits are ignored. every 24-bit word is divided into two parts:

- the first eight bits form the register address
- the remaining 16 bits form the register data

Acceptable sCLK frequencies are from 20 MHz down to a few hertz. Duty-cycle does not have to be tightly controlled.

## timing Diagram

Figure 4 shows the timing of the serial port interface. table 5 explains the timing variables used in figure 4.

Figure 3. serial Port Interface timing

<!-- image -->

table 4: Serial Port interface timing definitions

| Parameter | Description | Minimum value | Unit |
| - | - | - | - |
| t cs | setup time between Csn and sCLK | 8 | ns |
| t ch | Hold time between Csn and sCLK | 8 | ns |
| t hi | sCLK high time | 20 | ns |
| t lo | sCLK low time | 20 | ns |
| t ck | sCLK period | 50 | ns |
| t s | Data setup time | 5 | ns |
| t h | Data hold time | 5 | ns |

## Start up initialization

As part of the HMCAD1104 power-on sequence both a reset and a power down cycle have to be applied to ensure correct start-up initialization. Make sure that the supply voltages are properly settled before the start up initialization is being performed. reset can be done in one of two ways:

1. By applying a low-going pulse (minimum 20 ns) on the resetn pin (asynchronous).
2. By using the serial interface to set the 'rst' bit high. Internal registers are reset to default values when this bit is set. the 'rst' bit is self-reset to zero. When using this method, do not apply any low-going pulse on the resetn pin.

Power down cycling can be done in one of two ways:

1. By applying a high-going pulse (minimum 20 ns) on the PD pin (asynchronous).

v00.1111

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

<!-- image -->

<!-- image -->

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

2. By cycling the sPI register 0Fhex 'pd' bit to high (reg value '0200'hex) and then low (reg value '0000'hex).

## timing Diagrams

Figure 4. LvDs timing 12 bit output, DDr mode

<!-- image -->

Figure 5. LvDs timing 14 bit output, DDr mode

<!-- image -->

v00.1111

<!-- image -->

<!-- image -->

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

Figure 6. LvDs timing 12 bit output, sDr mode

<!-- image -->

Figure 7. LvDs data timing, DDr mode

<!-- image -->

## Serial register Map

table 5: Summary of functions supported by the serial interface

| name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 | D8 | D7 | D6 | D5 | D4 D3 | D2 | D1 | D0 | In Hex | Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| rst | self-clearing software reset Inactive |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | X |  | 00 |
| pd_ch <8:1> | Channel-specific power- down | Inactive |  |  |  |  |  |  |  | X |  | X | X X | X |  | X | X | X |  |
| sleep | Go to sleep-mode | Inactive |  |  |  |  |  |  |  | X |  |  |  |  |  |  |  |  | 0F |
| pd | Go to power-down | Inactive |  |  |  |  |  |  | X |  |  |  |  |  |  |  |  |  |  |
| pd_pin_cfg <1:0> | Configures the PD pin for sleep-modes | PD pin configured for power-down mode |  |  |  |  | X | X |  |  |  |  |  |  |  |  |  |  |  |
| ilvds_lclk <2:0> | LvDs current drive programmability for LCLKP and LCLKn pins | 3.5 mA drive |  |  |  |  |  |  |  |  |  |  |  |  | X |  | X | X |  |
| ilvds_ frame<2:0> | LvDs current drive programmability for FCLKP and FCLKn pins | 3.5 mA drive |  |  |  |  |  |  |  |  |  | X | X | X |  |  |  |  | 11 |
| ilvds_dat <2:0> | LvDs current drive programmability for output data pins | 3.5 mA drive |  |  |  |  |  | X | X | X |  |  |  |  |  |  |  |  |  |

For price, delivery and to place orders: Hittite Microwave Corporation, 2 elizabeth Drive, Chelmsford, MA 01824 Phone: 978-250-3343     Fax: 978-250-3373     order on-line at www.hittite.com Application support: Phone: 978-250-3343  or  apps@hittite.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  Inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at www.an alog.com Application support: Phone: 1-800-AnALoG-D

v00.1111

<!-- image -->

<!-- image -->

## HMCAD1104

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

table 5: Summary of functions supported by the serial interface

| name | Description | Default | D15 | D14 |  | D13 | D12 | D11 | D10 D9 | D8 | D7 | D6 D5 | D4 | D3 | D2 | D1 | D0 In | Address Hex |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| en_lvds_term | enables internal termination for LvDs termination disabled |  |  | X |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| term_lclk <2:0> | Programmable termination for LCLKn and LCLKP buffers termination disabled |  |  | 1 |  |  |  |  |  |  |  |  |  |  | X | X | X | 12 |
| term_frame <2:0> | Programmable termination for FCLKn and FCLKP buffers termination disabled |  |  | 1 |  |  |  |  |  |  | X | X X |  |  |  |  |  |  |
| term_dat <2:0> | Programmable termination for output data buffers termination disabled |  |  | 1 |  |  |  | X | X | X |  |  |  |  |  |  |  |  |
| invert_ch <8:1> | swaps the polarity of the analog input pins IPx is positive input |  |  |  |  |  |  |  |  |  | X X | X | X | X | X | X | X | 24 |
| en_ramp | enables a repeating full- scale ramp pattern on the outputs enables | Inactive |  |  |  |  |  |  |  |  | X | 0 0 |  |  |  |  |  |  |
| dual_custom_ pat | the mode wherein the output toggles between two defined codes | Inactive |  |  |  |  |  |  |  |  | 0 | X 0 |  |  |  |  |  | 25 |
| single_custom_ pat | enables the mode wherein the output is a constant specified code | Inactive |  |  |  |  |  |  |  |  | 0 | 0 X |  |  |  |  |  |  |
| bits_custom1 <13:0> | Bits for the single custom pattern and for the first code of the dual custom pattern. <0> is the LsB | Inactive | X | X | X | X |  | X | X X | X | X X | X X |  | X | X |  |  | 26 |
| bits_custom2 <13:0> | Bits for the second code of the dual custom pattern | Inactive | X | X | X |  | X | X X | X | X | X X | X X |  | X | X |  |  | 27 |
| gain_ch1 <3:0> | Programmable gain for channel 1 | 0dB gain |  |  |  |  |  |  |  |  |  |  |  | X | X | X | X |  |
| gain_ch2 <3:0> | Programmable gain for channel 2 | 0dB gain |  |  |  |  |  |  |  |  | X X | X X |  |  |  |  |  | 2A |
| gain_ch3 <3:0> | Programmable gain for channel 3 | 0dB gain |  |  |  |  |  | X | X X | X |  |  |  |  |  |  |  |  |
| gain_ch4 <3:0> | Programmable gain for channel 4 | 0dB gain | X | X | X |  | X |  |  |  |  |  |  |  |  |  |  |  |
| gain_ch5 <3:0> | Programmable gain for channel 5 | 0dB gain | X | X | X |  | X |  |  |  |  |  |  |  |  |  |  |  |
| gain_ch6 <3:0> | Programmable gain for channel 6 | 0dB gain |  |  |  |  |  | X X | X | X |  |  |  |  |  |  |  |  |
| gain_ch7 <3:0> | Programmable gain for channel 7 | 0dB gain |  |  |  |  |  |  |  |  | X X | X | X |  |  |  |  | 2B |
| gain_ch8 <3:0> | Programmable gain for channel 8 | 0dB gain |  |  |  |  |  |  |  |  |  |  |  | X | X | X | X |  |
| phase_ddr <1:0> | Controls the phase of LCLK output relative to data | 90 degrees |  |  |  |  |  |  |  |  | X | X |  |  |  |  |  | 42 |
| pat_deskew | enables deskew pattern mode | Inactive |  |  |  |  |  |  |  |  |  |  |  |  |  | 0 | X | 45 |
| pat_sync | enables sync pattern mode | Inactive |  |  |  |  |  |  |  |  |  |  |  |  |  | X | 0 |  |

v00.1111

<!-- image -->

<!-- image -->

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

table 5: Summary of functions supported by the serial interface

| name | Description Default | D15 | D14 D13 | D12 | D11 | D10 | D9 D8 | D7 | D6 | D5 D4 | D3 |  | D2 | D1 D0 | Address In Hex |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| btc_mode format for ADC | output straight offset binary |  |  |  |  |  |  |  |  |  |  | X |  |  |  |
| msb_first data comes out first enable sDr output | with MsB LsB-first output mode. |  |  |  |  |  |  |  |  |  | X |  |  |  | 46 |
| en_sdr LCLK becomes | a 12X/14X DDr output mode |  |  |  |  |  |  |  | X |  |  |  |  |  |  |
| fall_sdr rising edge of LCLK comes in the middle of the | rising edge |  | X |  |  |  |  |  | 1 |  |  |  |  |  |  |
| perfm_cntrl <2:0> ADC performance control | nominal |  |  |  |  |  |  |  |  |  |  | X | X | X | 50 |
| ext_vcm_bc <1:0> vCM buffer strength | driving control nominal |  |  |  |  |  |  | X | X |  |  |  |  |  |  |
| lvds_pd_mode Controls LvDs down mode | power High z mode |  |  |  |  |  |  |  |  |  |  |  |  | X | 52 |
| lvds_advance Advance LvDs and frame clock | data bits by one Inactive |  |  |  |  |  |  |  | 0 | X |  |  |  |  |  |
| lvds_delay frame clock by | one clock Inactive |  |  |  |  |  |  | X | 0 |  |  |  |  |  |  |
| fs_cntrl <5:0> Fine adjust ADC range | full scale 0% change |  |  |  |  |  |  |  | X X | X |  | X | X | X | 55 |
| clk_freq <1:0> Input clock | frequency 65 MHz |  |  |  |  |  |  |  |  |  |  |  | X | X | 56 |

## Description of Serial registers

## Software reset

| name | Description | Default | D15 | D14 | D13 | D12 | D10 | D9 | D8 | D7 | D6 | D5 | D4 | D3 | D2 | D1 | D0 | Address In Hex |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| rst | self-clearing software reset | Inactive |  |  |  |  |  |  |  |  |  |  |  |  |  | X |  | 00 |

setting the rst register bit to '1',  resets all internal registers including the rst register bit itself.

## Power-Down Modes

| name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 | D8 D7 | D6 |  | D5 | D4 | D3 | D2 D1 | D0 | Address In Hex |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| pd_ch <8:1> | Channel-specific power-down. | Inactive |  |  |  |  |  |  |  | X | X | X | X |  | X | X X | X |  |
| sleep | Go to sleep-mode. | Inactive |  |  |  |  |  |  | X |  |  |  |  |  |  |  |  | 0F |
| pd | Go to power-down. | Inactive |  |  |  |  |  | X |  |  |  |  |  |  |  |  |  |  |
| pd_pin_cfg <1:0> | Configures the PD pin for sleep-modes. | PD pin configured for power-down mode |  |  |  |  | X | X |  |  |  |  |  |  |  |  |  |  |
| lvds_pd_mode | Controls LvDs power down mode | High z mode |  |  |  |  |  |  |  |  |  |  |  |  |  |  | X | 52 |

v00.1111

<!-- image -->

<!-- image -->

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

there are several ways to power down HMCAD1104, from sleep modes with short start up time to full power down with extremely low power dissipation. there are two sleep modes, both with the LvDs clocks (FCLK, LCLK) running, such that the synchronization with the receiver is maintained. the first is a light sleep mode ( pd\_ch&lt;8:1&gt; ) with short start up time, and the second a deep sleep mode (sleep) with the same start up time as full power down.

setting pd\_ch&lt;n&gt; = '1', sets channel &lt;n&gt; of the ADC in sleep mode. this is a light sleep mode with short start up time.

setting sleep = '1', powers down all channels, but keeps FCLK and LCLK running to maintain LvDs synchronization. the start up time is the same as for complete power down. Power consumption is significantly lower than for setting pd\_ch &lt;8:1&gt;='FFhex'.

setting pd = '1' completely powers down the chip, including the band-gap reference circuit. start-up time from this mode is significantly longer than from the pd\_ch&lt;n&gt; mode. the synchronization with the LvDs receiver is lost since LCLK and FCLK outputs are put in high-Z mode.

setting pdn\_pin\_cfg &lt;1:0&gt; = 'x1' configures the circuit to enter sleep channel mode (all channels off) when the PD pin is set high. this is equal to setting pd\_ch&lt;8:1&gt; ='FFhex'. the channels can not be powered down separately using the PD pin. setting pdn\_pin\_cfg &lt;1:0&gt; = '10' configures the circuit to enter (deep) sleep mode when PD pin is set high (equal to setting sleep='1'. When pdn\_pin\_cfg &lt;1:0&gt;= '00', which is the default, the circuit enters power down mode when the PD pin is set high.

the lvds\_pd\_mode register configures whether the LvDs data output drivers are powered down or kept alive in sleep and sleep channel modes. LCLK and FCLK drivers are not affected by this register, and are always on in sleep and sleep channel modes. If lvds\_pd\_mode is set low (default), the LvDs output is put in high Z mode, and the driver is completely powered down. If lvds\_pd\_mode is set high, the LvDs output is set to constant 0, and the driver is still on during sleep and sleep channel modes.

## lvDS Drive Strength Programmability

| name | Description | Default | D15 | D14 | D13 D12 | D11 | D10 | D9 | D8 | D7 | D6 | D5 | D4 | D3 | D2 D1 | D0 | Address In Hex |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| ilvds_lclk <2:0> | LvDs current drive programmability for LCLKP and LCLKn pins. | 3.5 mA drive |  |  |  |  |  |  |  |  |  |  |  | X X |  | X |  |
| ilvds_frame <2:0> | LvDs current drive programmability for FCLKP and FCLKnpins. | 3.5 mA drive |  |  |  |  |  |  |  | X | X | X |  |  |  |  | 11 |
| ilvds_dat <2:0> | LvDs current drive programmability for output data pins. | 3.5 mA drive |  |  |  | X | X | X |  |  |  |  |  |  |  |  |  |

the current delivered by the LvDs output drivers can be configured as shown in table 6.

setting the ilvds\_lclk &lt;2:0&gt; register controls the current drive strength of the LvDs clock output on the LCLKP and LCLKn pins.

setting the ilvds\_frame &lt;2:0&gt; register controls the current drive strength of the frame clock output on the FCLKP and FCLKn pins.

setting the ilvds\_dat &lt;2:0&gt; register controls the current drive strength of the data outputs on the D[8:1]P and D[8:1]n pins.

v00.1111

<!-- image -->

v00.1111

<!-- image -->

table 6: lvDS Output Drive Strength for lclK, FclK and Data

| ilvds_*<2:0> | LvDs drive strength |
| - | - |
| 000 | 3.5 mA (default) |
| 001 | 2.5 mA |
| 010 | 1.5 mA |
| 011 | 0.5 mA |
| 100 | 7.5 mA |
| 101 | 6.5 mA |
| 110 | 5.5 mA |
| 111 | 4.5 mA |

## lvDS internal termination Programmability

| name | Description | Default | D15 | D14 D13 | D12 | D11 |  | D10 | D9 | D8 | D7 | D6 | D5 | D4 | D3 D2 | D1 D0 | Address In Hex |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| en_lvds_ term | enables internal termination for LvDs buffers | termination disabled |  | X |  |  |  |  |  |  |  |  |  |  |  |  |  |
| term_lclk <2:0> | Programmable termination for LCLKn and LCLKP buffers | termination disabled |  | 1 |  |  |  |  |  |  |  |  |  |  | X X | X | 12 |
| term_frame <2:0> | Programmable termination for FCLKn and FCLKP buffers | termination disabled |  | 1 |  |  |  |  |  |  | X | X | X |  |  |  |  |
| term_dat <2:0> | Programmable termination for DxP and Dxn buffers | termination disabled |  | 1 |  |  | X | X | X |  |  |  |  |  |  |  |  |

the off-chip load on the LvDs buffers may represent a characteristic impedance that is not perfectly matched with the PCB traces. this may result in reflections back to the LvDs outputs and loss of signal integrity. this effect can be mitigated by enabling an internal termination between the positive and negative outputs of each LvDs buffer. Internal termination mode can be selected by setting the en\_lvds\_term bit to '1'. once this bit is set, the internal termination values for the bit clock, frame clock, and data buffers can be independently programmed using sets of three bits. table 7 shows how the internal termination of the LvDs buffers are programmed. the values are typical values and can vary by up to ±20% from device to device and across temperature.

table 7: lvDS Output internal termination for lclK, FclK and Data

| term_*<2:0> | LvDs Internal termination |
| - | - |
| 000 | termination disabled |
| 001 | 280Ω |
| 010 | 165Ω |
| 011 | 100Ω |
| 100 | 125Ω |
| 101 | 82Ω |
| 110 | 67Ω |
| 111 | 56Ω |

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

<!-- image -->

<!-- image -->

## analog input invert

| name | Description | Default | D15 | D14 | D13 | D12 D11 | D10 | D9 | D8 | D7 | D6 | D5 | D4 | D3 | D2 | D1 | D0 | Address In Hex |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| invert_ch <8:1> | swaps the polarity of the analog input pins | IPx is positive input |  |  |  |  |  |  |  | X | X | X | X | X | X | X | X | 24 |

the IPx pin represents the positive analog input pin, and Inx represents the negative (complementary) input. setting the bits marked invert\_ch &lt;8:1&gt; (individual control for each channel) causes the inputs to be swapped. Inx would then represent the positive input, and IPx the negative input.

## lvDS test Patterns

| name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 | D8 | D7 | D6 | D5 |  | D4 | D3 D2 | D1 | D0 | Address In Hex |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| en_ramp | scale ramp pattern on the Inactive |  |  |  |  |  |  |  |  |  |  | X | 0 | 0 |  |  |  |  |  |
| dual_custom_ pat | enables the mode wherein the output toggles between two defined codes | Inactive |  |  |  |  |  |  |  |  |  | 0 | X | 0 |  |  |  |  | 25 |
| single_ custom_pat | enables the mode wherein the output is a constant specified code Inactive |  |  |  |  |  |  |  |  |  |  | 0 | 0 | X |  |  |  |  |  |
| bits_custom1 <13:0> | pattern and for the first code of the dual custom Inactive | X | X |  | X | X | X | X | X | X | X | X | X | X | X | X |  |  | 26 |
| bits_custom2 <13:0> | Bits for the second code of the dual custom pattern | Inactive | X | X | X | X | X | X | X | X | X | X | X | X | X | X |  |  | 27 |
| pat_deskew | enables deskew pattern mode | Inactive |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0 | X | 45 |
| pat_sync | enables sync pattern mode | Inactive |  |  |  |  |  |  |  |  |  |  |  |  |  |  | X | 0 |  |

to  ease  the  LvDs  synchronization  setup  of  HMCAD1104,  several  test  patterns  can  be  set  up  on  the  outputs. normal ADC data are replaced by the test pattern in these modes. setting en\_ramp to '1' sets up a repeating full-scale ramp pattern on all data outputs. the ramp starts at code zero and is increased 1LsB every clock cycle. It returns to zero code and starts the ramp again after reaching the full-scale code.

A constant value can be set up on the outputs by setting single\_custom\_pat to '1', and programming the desired value in bits\_custom1 &lt;13:0&gt;. In this mode, bits\_custom1 &lt;13:0&gt; replaces the ADC data at the output, and is controlled by LsB-first and MsB-first modes in the same way as normal ADC data are.

the device may also be made to alternate between two codes by programming dual\_custom\_pat to '1'. the two codes are the contents of bits\_custom1 &lt;13:0&gt; and bits\_custom2 &lt;13:0&gt;. two preset patterns can also be selected:

1. Deskew pattern: set using pat\_deskew , this mode replaces the ADC output with '010101010101'.
2. sync pattern: set using pat\_sync , the normal ADC word is replaced by a fixed '111111000000' word.

note: only one of the above patterns should be selected at the same time.

v00.1111

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

<!-- image -->

<!-- image -->

## Programmable Gain

| name | Description | Default | D15 D14 | D13 | D12 | D11 | D10 | D9 | D8 | D7 | D6 | D5 | D4 | D3 | D1 | D0 | Address In Hex |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| gain_ch1 <3:0> | Programmable gain for channel 1 0 | dB gain |  |  |  |  |  |  |  |  |  |  |  | X | X | X |  |
| gain_ch2 <3:0> | Programmable gain for channel 2 0 | dB gain |  |  |  |  |  |  |  | X | X | X | X |  |  |  | 2A |
| gain_ch3 <3:0> | Programmable gain for channel 3 0 dB gain |  |  |  |  | X | X | X | X |  |  |  |  |  |  |  | 2A |
| gain_ch4 <3:0> | Programmable gain for channel 4 0 dB gain | X | X | X | X |  |  |  |  |  |  |  |  |  |  |  | 2A |
| gain_ch5 <3:0> | Programmable gain for channel 5 0 dB | gain X | X | X | X |  |  |  |  |  |  |  |  |  |  |  | 2B |
| gain_ch6 <3:0> | Programmable gain for channel 6 0 | dB gain |  |  |  | X | X | X | X |  |  |  |  |  |  |  | 2B |
| gain_ch7 <3:0> | Programmable gain for channel 7 0 | dB gain |  |  |  |  |  |  |  | X | X | X | X |  |  |  | 2B |
| gain_ch8 <3:0> | Programmable gain for channel 8 0 dB gain |  |  |  |  |  |  |  |  |  |  |  |  | X | X | X | 2B |

HMCAD1104 includes a purely digital programmable gain option in addition to the Full-scale Control. the programmable gain of each channel can be individually set using four bits, indicated as gain\_chx &lt;3:0&gt; for Channel x. the gain setting is coded in binary from 0 dB to 12 dB, as shown in table 8.

table 8: Gain setting for channels 1-8

| gain_chx <3:0> | Channel x Gain setting |
| - | - |
| 0000 | 0 dB |
| 0001 | 1 dB |
| 0010 | 2 dB |
| 0011 | 3 dB |
| 0100 | 4 dB |
| 0101 | 5 dB |
| 0110 | 6 dB |
| 0111 | 7 dB |
| 1000 | 8 dB |
| 1001 | 9 dB |
| 1010 | 10 dB |
| 1011 | 11 dB |
| 1100 | 12 dB |
| 1101 | Do not use |
| 1110 | Do not use |
| 1111 | Do not use |

v00.1111

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

<!-- image -->

<!-- image -->

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

## lvDS clock Programmability and Data Output Modes

| name | Description | Default | D15 | D14 | D13 | D12 | D11 D10 | D9 | D8 | D6 D5 | D4 | D3 D2 | D1 | D0 | Address In Hex |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| phase_ddr <1:0> | Controls the phase of LCLK output relative to data. | 90 degrees. |  |  |  |  |  |  |  | X X |  |  |  |  | 42 |
| btc_mode | Binary two's complement format for ADC output data. | straight offset binary. |  |  |  |  |  |  |  |  |  | X |  |  |  |
| msb_first | serialized ADC output data comes out with MsB first. | LsB-first output. |  |  |  |  |  |  |  |  |  | X |  |  |  |
| en_sdr | enable sDr output mode. LCLK becomes a 12X input clock. | DDr output mode. |  |  |  |  |  |  |  |  | X |  |  |  | 46 |
| fall_sdr | Controls whether the LCLK rising or falling edge comes in the middle of the data window when operating in sDr mode. | rising edge of LCLK comes in the middle of the data window. |  |  | X |  |  |  |  |  | 1 |  |  |  |  |

the output interface of HMCAD1104 is normally a DDr interface, with the LCLK rising and falling edge transitions in the middle of alternate data windows. the phase for LCLK can be programmed relative to the output frame clock and data bits using phase\_ddr &lt;1:0&gt;. the LCLK phase modes are shown in figure 8. the default timing is identical to setting phase\_ddr &lt;1:0&gt;='10'.

Figure 8. Phase programmability modes for LCLK

<!-- image -->

the device can also be made to operate in sDr mode by setting the en\_sdr bit to '1'. the bit clock (LCLK) is output at 12x times the input clock in this mode, two times the rate in DDr mode. Depending on the state of fall\_sdr , LCLK may be output in either of the two manners shown in Figure 10. As can be seen in Figure 10, only the LCLK rising (or falling) edge is used to capture the output data in sDr mode. the sDr mode is not recommended beyond 40 MsPs because the LCLK frequency becomes very high.

v00.1111

<!-- image -->

<!-- image -->

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

Figure 9. SDR interface modes

<!-- image -->

the default data output format is offset binary. two's complement mode can be selected by setting the btc\_mode bit to '1' which inverts the MsB.

the first  bit  of  the  frame  (following  the  rising  edge  of  FCLKP)  is  the  LsB  of  the  ADC  output  for  default  settings. Programming the msb\_first mode results in reverse bit order, and the MsB is output as the first bit following the FCLKP rising edge.

## number of Serial Output Bits and lvDS output timing

| name | Description | Default | D14 | D13 | D12 D11 | D10 | D9 | D8 | D6 | D5 D4 | D3 D2 | D1 | D0 | Address In Hex |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| lvds_advance | Advance LvDs data bits and frame clock by one clock cycle | Inactive |  |  |  |  |  |  | 0 | X |  |  |  | 53 |
| lvds_delay | Delay LvDs data bits and frame clock by one clock cycle | Inactive |  |  |  |  |  |  | X | 0 |  |  |  |  |

to ease timing in the receiver when using multiple ADC chips, HMCAD1104 has the option to adjust the timing of the output data and the frame clock. the propagation delay with respect to the ADC input clock can be moved one LvDs clock cycle forward or backward, by using lvds\_delay and lvds\_advance, respectively. see figure 10 for details. note that LCLK is not affected by lvds\_delay or lvds\_advance settings.

v00.1111

<!-- image -->

<!-- image -->

## HMCAD1104

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

Figure 10. LVDS output timing adjustment

<!-- image -->

## Full-Scale control

| name | Description | Default | D15 | D14 | D13 | D12 | D10 | D9 | D8 | D7 | D6 | D5 | D4 | D3 | D2 | D1 | D0 | Address In Hex |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| fs_cntrl <5:0> | Fine adjust ADC full scale range | 0% change |  |  |  |  |  |  |  |  |  | X | X | X | X | X | X | 55 |

the full-scale voltage range of HMCAD1104 can be adjusted using an internal 6-bit DAC controlled by the fs\_cntrl register. Changing the value in the register by one step, adjusts the full-scale range by approximately 0.3%. this leads to a maximum range of ±10% adjustment. table 9 shows how the register settings correspond to the full-scale range. note that the values for full-scale range adjustment are approximate. the DAC is, however, guaranteed to be monotonous.

the full-scale control and the programmable gain features differ in two major ways:

1. the full-scale control feature controls the full-scale voltage range in an analog fashion, whereas the programmable gain is a digital feature.
2. the programmable gain feature has much coarser gain steps and larger range than the full-scale control.

table 10: register values with corresponding change in full-scale range

v00.1111

<!-- image -->

<!-- image -->

table 9: register values with corresponding change in Full-Scale range

| fs_cntrl<5:0> | Full-scale range adjustment |
| - | - |
| 111111 | 9.70% |
| 111110 | 9.40% |
| 100001 | 0.30% |
| 100000 | 0% |
| 011111 | -0.3% |
| 000001 | -9.7% |
| 000000 | -10% |

to optimize start up time, a register is provided where the input clock frequency can be set. some internal circuitry have start up times that are clock frequency independent. Default counter values are set to accommodate these start up times at the maximum clock frequency. this will lead to increased start up times at low clock frequency. setting the value of this register to the nearest higher clock frequency will reduce the count values of the internal counters, to better fit the actual start up time, such that the start up time will be reduced. the start up times from Power Down mode and Deep sleep mode are changed by this register setting.

table 10: clock frequency settings

| clk_freq <1:0> | clk_freq <1:0> | Clock frequency range | startup delay (clock cycles) | startup delay (µs) |
| - | - | - | - | - |
| 0 | 0 | 50 - 80 MHz | 992 | 12.4 - 19.8 |
| 0 | 1 | 32.5 - 50 MHz | 640 | 12.8 - 19.7 |
| 1 | 0 | 20 - 32.5 MHz | 420 | 12.9 - 21 |
| 1 | 1 | 15 - 20 MHz | 260 | 13 - 17.3 |

## Performance control

| name | Description | Default | D15 | D14 | D13 | D12 D11 | D10 | D9 | D8 D7 | D6 | D5 |  | D4 | D3 D2 | D1 | D0 | Address In Hex |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| perfm_cntrl <2:0> | ADC performance control | nominal |  |  |  |  |  |  |  |  |  |  |  | X | X | X | 50 |
| ext_vcm_bc <1:0> | vCM buffer driving strength control | nominal |  |  |  |  |  |  |  |  | X | X |  |  |  |  | 50 |

there are two registers that impact performance and power dissipation.

the perfm\_cntrl register adjusts the performance level of the ADC core. to achieve the power consumption given in 'AC electrical specifications' perfm\_cntrl&lt;2:0&gt; should be set to 100. the power dissipation savings shown in table 11 are only approximate numbers for the ADC current alone.

table 11: Performance control Settings

| perfm_cntrl <2:0> | Analog power dissipation |
| - | - |
| 100 | -40% |
| 101 | -30% |
| 110 | -20% |
| 111 | -10% |
| 000 (default) | nominal |

v00.1111

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

<!-- image -->

<!-- image -->

table 11: Performance control Settings

| perfm_cntrl <2:0> | Analog power dissipation |
| - | - |
| 001 | Do not use |
| 010 | Do not use |
| 011 | Do not use |

the ext\_vcm\_bc register controls the driving strength in the buffer supplying the voltage on the vCM pin. If this pin is not in use, the buffer can be switched off. If current is drawn from the vCM pin, the driving strength can be increased to keep the voltage on this pin at the correct level.

table 12: external common Mode voltage Buffer Driving Strength

| ext_vcm_bc <1:0> | VCM buffer driving strength [µA] Max current sinked/sourced from vCM pin with < 50 mv voltage change. |
| - | - |
| 00 | off (vCM floating) |
| 01 (default) | ±6.5 |
| 10 | ±70 |
| 11 | ±140 |

## theory of Operation

HMCAD1104  is  an  8-channel,  high-speed,  CMos ADC.  the  10  bits  given  out  by  each  channel  are serialized to 12 bits and sent out on a single pair of pins in LvDs format. All eight channels of HMCAD1104 operate from one clock input, which can be differential or single ended. the sampling clocks for each of the eight  channels  are  generated  from  the  clock  input using a carefully matched clock buffer tree. the 12x clock required for the serializer is generated internally from FCLK using a phase-locked loop (PLL). A 6x and 1x  clock  are  also  output  in  LvDs  format,  along  with the  data  to  enable  easy  data  capture.  HMCAD1104 uses internally generated references. the differential reference value is 1v. this results in a differential input of -1v to correspond to the zero code of the ADC, and a  differential  input  of  +1v  to  correspond  to  the  fullscale code (code 8191).

the ADC employs a pipelined converter architecture. each stage feeds its output data into the digital error correction logic, ensuring excellent differential linearity and no missing codes at 13-bit level.

HMCAD1104  operates  from  two  sets  of  supplies and  grounds.  the  analog  supply  and  ground  set  is identified as AvDD and Avss, while the digital set is identified by DvDD and Dvss.

v00.1111

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

## recommended Usage

## Analog Input

the  analog  input  to  HMCAD1104  is  a  switched capacitor track-and-hold amplifier optimized for differential  operation.  operation  at  common  mode voltages  at  mid  supply  is  recommended  even  if performance  will  be  good  for  the  ranges  specified. the vCM pin provides a voltage suitable as common mode  voltage reference. the internal buffer for the  vCM  voltage  can  be  switched  off,  and  driving capabilities  can  be  changed  programming  the ext\_ vcm\_bc &lt;1:0&gt; register.

Figure 11. Input configuration

<!-- image -->

Figure  12  shows  a  simplified  drawing  of  the  input network. the signal source must have sufficiently low output impedance to charge the sampling capacitors within one clock cycle. A small external resistor (e.g. 22 ohm) in series with each input is recommended as it helps reducing transient currents and dampens ringing  behavior.  A  small  differential  shunt  capacitor at  the  chip  side  of  the  resistors  may  be  used  to provide dynamic charging currents and may improve performance.  the  resistors  form  a  low  pass  filter with  the  capacitor,  and  values  must  therefore  be determined by requirements for the application.

<!-- image -->

<!-- image -->

## DC-Coupling

Figure  13  shows  a  recommended  configuration  for DC-coupling.  note  that  the  common  mode  input voltage  must  be  controlled  according  to  specified values.  Preferably,  the CM\_EXT output  should  be used as reference to set the common mode voltage.

Figure 12. DC coupled input

<!-- image -->

the input amplifier could be inside a companion chip or it could be a dedicated amplifier. several suitable single ended to differential driver amplifiers exist in the market.  the  system  designer  should  make  sure  the specifications of the selected amplifier is adequate for the total system, and that driving capabilities comply with HMCAD1104 input specifications.

Detailed configuration and usage instructions must be found in the documentation of the selected driver, and the values given in figure 13 must be varied according to the recommendations for the driver.

## AC-Coupling

A  signal  transformer  or  series  capacitors  can  be used  to  make  an  AC-coupled  input  network.  Figure 14  shows  a  recommended  configuration  using  a transformer. Make sure that a transformer with sufficient linearity is selected, and that the bandwidth of  the  transformer  is  appropriate.  the  bandwidth should exceed the sampling rate of the ADC with at least  a  factor  of  10.  It  is  also  important  to  minimize phase mismatch between the differential ADC inputs for good HD2 performance. this type of transformer coupled  input  is  the  preferred  configuration  for  high frequency  signals  as  most  differential  amplifiers  do not have adequate performance at high frequencies.

v00.1111

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

Magnetic coupling between the transformers and PCB traces may impact channel crosstalk, and must hence be taken into account during PCB layout.

Figure 13. Transformer coupled input

<!-- image -->

If the input signal is traveling a long physical distance from the signal source to the transformer (for example a  long  cable),  kick-backs  from  the  ADC  will  also travel  along  this  distance.  If  these  kick-backs  are not  terminated  properly  at  the  source  side,  they  are reflected and will add to the input signal at the ADC input.  this  could  reduce  the  ADC  performance.  to avoid this effect, the source must effectively terminate the ADC kick-backs, or the traveling distance should be very short. If this problem could not be avoided, the circuit in figure 16 can be used.

Figure 14. AC coupled input

<!-- image -->

Figure 15 shows AC-coupling using capacitors. resistors from the CM\_EXT output, rCM, should be used to bias the differential input signals to the correct voltage.  the  series  capacitor,  CI,  form  the  highpass pole with these resistors, and the values must therefore be determined based on the requirement to the high-pass cut-off frequency.

note that start Up time from sleep Mode and Power Down Mode will be affected by this filter as the time required to charge the series capacitors is dependent on the filter cut-off frequency.

If the input signal has a long traveling distance, and the kick-backs from the ADC are not effectively terminated at the signal source, the input network of figure 16 can be used. the configuration in figure 16 is designed to attenuate the kickback from the ADC and to provide an input impedance that looks as resistive as possible for frequencies below nyquist.

<!-- image -->

<!-- image -->

Figure 15. Alternative input network

<!-- image -->

values of the series inductor will however depend on board design and conversion rate. In some instances a  shunt  capacitor  in  parallel  with  the  termination resistor  (e.g.  33pF)  may  improve  ADC  performance further.  this  capacitor  attenuate  the  ADC  kick-back even more, and minimize the kicks traveling towards the source. However, the impedance match seen into the transformer becomes worse.

## Clock Input and Jitter Considerations

typically high-speed ADCs use both clock edges to generate internal timing signals. In HMCAD1104 only the rising edge of the clock is used. Hence, input clock duty cycles between 20% and 80% are acceptable.

the input clock can be supplied in a variety of formats. the clock pins are AC-coupled internally, hence a wide common mode voltage range is accepted. Differential clock sources such as LvDs, LvPeCL or differential sine wave can be connected directly to the input pins. For CMos inputs, the CLKn pin should be connected to  ground,  and  the  CMos  clock  signal  should  be connected to CLKP. For differential sine wave clock input  the  amplitude  must  be  at  least  ±  0.8  vpp.  no additional configuration is needed to set up the clock

v00.1111

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter

source format.

the quality of the input clock is extremely important for high-speed, high-resolution ADCs. the contribution to snr from clock jitter with a full scale signal at a given frequency is shown in equation 1.

<!-- formula-not-decoded -->

where f IN is  the  signal  frequency, and εt is  the  total rms jitter measured in seconds. the rms jitter is the total of all jitter sources including the clock generation circuitry, clock distribution and internal ADC circuitry.

For applications where jitter may limit the obtainable performance, it is of utmost importance to limit the clock jitter. this can be obtained by using precise and stable clock references (e.g. crystal oscillators with good jitter specifications)  and  make  sure  the  clock  distribution is  well  controlled.  It  might  be  advantageous  to  use analog power and ground planes to ensure low noise on the supplies to all circuitry in the clock distribution. It is of utmost importance to avoid crosstalk between the ADC output bits and the clock and between the analog input signal and the clock since such crosstalk often results in harmonic distortion.

the jitter performance is improved with reduced rise and fall times of the input clock. Hence, optimum jitter performance is obtained with LvDs or LvPeCL clock with fast edges. CMos and sine wave clock inputs will result in slightly degraded jitter performance.

If  the  clock  is  generated  by  other  circuitry,  it  should be re-timed with a low jitter master clock as the last operation before it is applied to the ADC clock input.

<!-- image -->

<!-- image -->

## Outline Drawing

<!-- image -->

table 13: Dimensions

| symbol | Millimeter | Millimeter | Millimeter | Inch | Inch | Inch |
| - | - | - | - | - | - | - |
| symbol | Min | typ | Max | Min | typ | Max |
| A |  |  | 0.9 |  |  | 0.035 |
| A1 | 0 | 0.01 | 0.05 | 0 | 0.0004 | 0.002 |
| A2 |  | 0.65 | 0.7 |  | 0.026 | 0.028 |
| A3 | 0.2 reF. | 0.2 reF. | 0.2 reF. | 0.008 reF. | 0.008 reF. | 0.008 reF. |
| b | 0.2 | 0.25 | 0.3 | 0.008 | 0.01 | 0.012 |
| D | 9.00 bsc | 9.00 bsc | 9.00 bsc | 0.354 bsc | 0.354 bsc | 0.354 bsc |
| D1 | 8.75 bsc | 8.75 bsc | 8.75 bsc | 0.344 bsc | 0.344 bsc | 0.344 bsc |
| D2 | 5 | 5.2 | 5.4 | 0.197 | 0.205 | 0.213 |
| L | 0.3 | 0.4 | 0.5 | 0.012 | 0.016 | 0.02 |
| e | 0.50 bsc | 0.50 bsc | 0.50 bsc | 0.020 bsc | 0.020 bsc | 0.020 bsc |
| Θ 1 | 0° |  | 12° | 0° |  | 12° |
| F | 1.3 |  |  | 0.05 |  |  |
| G | 0.24 | 0.42 | 0.6 | 0.0096 | 0.0168 | 0.024 |

## Package information

| Part Number | Package Body Material | Lead Finish | MSL [1] | Package Marking [2] |
| - | - | - | - | - |
| HMCAD1104 | roHs-compliant Low stress Injection Molded Plastic | 100% matte sn | Level 2A | HAD1104 XXXX |

[1] MsL, Peak temp: the moisture sensitivity level rating classified according to the JeDeC industry standard and to peak solder temperature. [2] Proprietary marking XXXX, 4-Digit lot number XXXX

v00.1111

## Octal 10-Bit 20/40/ 50/65 MSPS a/D cOnverter