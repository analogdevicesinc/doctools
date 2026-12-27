<!-- lastmod 2015-04-22 -->
<!-- image -->

<!-- image -->

## Features

- 8-bit High speed Dual / Quad ADC Dual Channel Mode:  Fsmax = 500 MsPs Quad Channel Mode: Fsmax = 250 MsPs
- Integrated Cross Point switches (Mux Array)
- 1X to 50X Digital Gain no Missing Codes up to 32X
- 2X Gain: 49.8 dB snr. 10X Gain: 48 dB snr
- Internal Low Jitter Programmable Clock Divider
- Ultra Low Power Dissipation 710 mW including I/o at 500 MsPs
- 0.5 µs start-up time from sleep, 15 µs from Power Down
- Internal reference Circuitry with no external Components required
- Coarse and Fine Gain Control
- Digital Fine Gain Adjustment for each ADC
- Internal offset Correction
- 1.8 v supply voltage
- 1.7 - 3.6 v CMos Logic on Control Interface Pins
- serial LvDs/rsDs output
- 7x7 mm QFn 48 (LP7D) Package

## Functional Diagram

<!-- image -->

For price, delivery and to place orders: Hittite Microwave Corporation, 2 elizabeth Drive, Chelmsford, MA 01824 Phone: +1 978-250-3343     Fax: +1 978-250-3373     order on-line at www.hittite.com Application support:   adcsupport@hittite.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  Inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at www.an alog.com Application support: Phone: 1-800-AnALoG-D

v00.0414

## HMCAD1513

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

## Typical Applications

- Microwave backhaul
- satellite receivers

## Pin Compatible Parts

| Device | Channels | Resolution (bits) | Sample Rate (MSPS) | ECCN |
| - | - | - | - | - |
| HMCAD1062 | 4 | 14 | 80/105/125 | 3A991.c.3 |
| HMCAD1068 | 2 | 14 | 80/105/125 | 3A991.c.3 |
| HMCAD1052 | 4 | 12 | 160 | 3A001.a.5.a.3 |
| HMCAD1054 | 2 | 12 | 320 | 3A001.a.5.a.3 |
| HMCAD1056 | 1 | 12 | 640 | 3A001.a.5.a.3 |
| HMCAD1510 | 4 / 2 / 1 | 8 | 125/250/500 | 3A991.c.1 |
| HMCAD1511 | 4 / 2 / 1 | 8 | 250/500/1000 | 3A001.a.5.a.1 |
| HMCAD1512 | 2 / 1 | 8 | 450 / 900 | 3A001.a.5.a.1 |
| HMCAD1513 | 4 / 2 | 8 | 250 / 500 | 3A991.c.1 |
| HMCAD1520 | 4 4 / 2 / 1 | 14 12 | 80/105 160/320/640 | 3A001.a.5.a.4 |

<!-- image -->

<!-- image -->

## Contents

| General Description  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . | . | .  . 3 |
| - | - | - |
| Electrical Specifications  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . | Electrical Specifications  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . | 4 |
| Operating Conditions. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . 4 |  |
| Absolute Maximum Ratings . . . . . . . . . . . . . . . . . . . . . . . . . | . 4 |  |
| Thermal Information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . 5 |  |
| DC Electrical Specifications. . . . . . . . . . . . . . . . . . . . . . . . . | . 5 |  |
| AC Specifications. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . 6 |  |
| Digital and Switching Specifications . . . . . . . . . . . . . . . . . . | . 7 |  |
| Pins and Interfaces  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . | Pins and Interfaces  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . | . 8 |
| Pin Configuration and Description. . . . . . . . . . . . . . . . . . . . | . 8 |  |
| Serial Interface . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 10 |  |
| SPI Timing Diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 10 |  |
| Digital Output Interface . . . . . . . . . . . . . . . . . . . . . . . . . . . . | .11 |  |
| Timing Diagrams . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 12 |  |
| Typical Performance Plots .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . | Typical Performance Plots .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . | .14 |
| Register Map Summary  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . | Register Map Summary  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . | 18 |
| Register Description .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . 0x00 - Software Reset. . . . . . . . . . . . . . . . . . . . . . . . . . . . . | .  .  . 21 | . 21 |
| 0x31 - Modes of Operation and Clock Divide Factor . . . . . | 21 |  |
| 0x3A, 0x3B - Input Select . . . . . . . . . . . . . . . . . . . . . . . . . . | 22 |  |
| 0x55 - Full-Scale Control. . . . . . . . . . . . . . . . . . . . . . . . . . . | 23 |  |
| 0x50 - Current Control . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 24 |  |
| 0x30, 0x56 - Start-up and Clock Jitter Control . . . . . . . . . . | 25 |  |
| 0x42, 0x46, 0x53 - LVDS Output Configuration and Control. | 26 |  |
| 0x11 - LVDS Drive Strength Programmability . . . . . . . . . . . | 28 |  |
| 0x0F, 0x52 - Power Mode Control . . . . . . . . . . . . . . . . . . . . | 29 |  |
| 0x33, 0x2A, 0x2B, 0x34-0x37 - Programmable Gain. . . . . | 30 |  |
| 0x24 - Analog Input Invert. . . . . . . . . . . . . . . . . . . . . . . . . . | 31 |  |
| 0x25 to 0x27, 0x45 - LVDS Test Patterns. . . . . . . . . . . . . . . |  |  |
|  | 32 |  |
| Theory of Operation  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . | Theory of Operation  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . | 33 |
| Recommended Usage  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . | .  .  .  .  .  . | . 34 |
| Definition of Terms  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . Document Changes  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . | .  .  .  .  .  .  .  .  . | . 36  . 36 |
| Outline Drawing .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . | .  .  .  .  .  .  . | . 37 |
| Package Information .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  . | .  .  .  .  .  .  . | . 37 |

v00.0414

## HMCAD1513

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

<!-- image -->

<!-- image -->

## General Description

the HMCAD1513 is a versatile high performance low power analog-to-digital converter (ADC), utilizing time-interleaving to increase sampling rate. Integrated Cross Point switches activate the input selected by the user.

In dual channel mode, any two of the four inputs can be selected to each ADC channel. In quad channel mode, any input can be assigned to any ADC channel.

An internal, low jitter and programmable clock divider makes it possible to use a single clock source for all operational modes.

the  HMCAD1513  is  based  on  a  proprietary  structure,  and  employs  internal  reference  circuitry,  a  serial  control interface and serial LvDs/rsDs output data. Data and frame synchronization clocks are supplied for data capture at the receiver. Internal 1 to 50X digital coarse gain with enoB &gt; 7.5 up to 16X gain, allows digital implementation of oscilloscope gain settings. Internal digital fine gain can be set separately for each ADC to calibrate for gain errors.

various modes and configuration settings can be applied to the ADC through the serial control interface (sPI). each channel can be powered down independently and data format can be selected through this interface. A full chip idle mode can be set by a single external pin. register settings determine the exact function of this pin.

HMCAD1513 is designed to easily interface with Field Programmable Gate Arrays (FPGAs) from several vendors.

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

<!-- image -->

<!-- image -->

## Electrical Specifications

## Operating Conditions

| Parameter | Description | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| vAvDD | Analog supply voltage range | 1.7 | 1.8 | 2.0 | v |
| vDvDD | Digital and output driver voltage range | 1.7 | 1.8 | 2.0 | v |
| vovDD | Digital CMos Inputs supply voltage range | 1.7 | 1.8 | 3.6 | v |
| t A | Ambient temperature | -40 |  | +85 | °C |

note: the conditions listed in this table must be observed for the device to be functional as specified in this document. these conditions do not guarantee specific performance levels - which are listed in the DC electrical specifications, AC specifications, and Digital and switching specifications, and apply under the test conditions specified therein.

## Absolute Maximum Ratings

| Parameter | Description | Min | Max | Unit |
| - | - | - | - | - |
| t j | Junction temperature |  | +110 | °C |
| t storage | storage temperature | -65 | +150 | °C |
| AvDD | Analog supply voltage in reference to Avss | -0.3 | +2.3 | v |
| DvDD | Digital supply voltage in reference to Dvss | -0.3 | +2.3 | v |
| ovDD | Digital CMos Inputs supply voltage in reference to Avss | -0.3 | +3.9 | v |
| Avss-Dvss | supply difference - Avss and Dvss are connected internally |  | 0.0 | v |
| vanalog | Analog inputs and outputs in reference to Avss | -0.3 | AvDD+0.3 or +2.3 | v |
| vclock | Clock input pins voltage in reference to Avss | -0.3 | ovDD+0.3 or 3.9 | v |
| vLvDs | LvDs output pins voltage in reference to Dvss | -0.3 | DvDD+0.2 or +2.3 | v |
| vdigital-in | Digital input pins voltage in reference to Dvss | -0.3 | ovDD+0.3 or 3.9 | v |
| esD rating | Human body model | 2000 | 2000 | v |
| esD rating | Charged device model | 1000 | 1000 | v |
| - | soldering profile characteristics | J-stD-020 | J-stD-020 | J-stD-020 |

note: operating the device beyond the limits specified in this table may cause immediate damage to the device. Functional operation of the device is further limited by the operating Conditions. Device functionality is not implied by the Absolute Maximum ratings.

<!-- image -->

## eLeCtrostAtIC sensItIve DevICe oBserve HAnDLInG PreCAUtIons

stresses above those listed under Absolute Maximum ratings may cause permanent damage to the device. this is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. exposure to absolute maximum rating conditions for extended periods may affect device reliability.

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

<!-- image -->

<!-- image -->

## Thermal Information

| Parameter | Description | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| θ JA | thermal resistance - junction-to-ambient |  |  | 21 | °C/W |
| θ JCb | thermal resistance - junction-to-case bottom pad |  |  | 3.2 | °C/W |

note: the thermal pad at the bottom of the device package must be attached to the PCB ground plane. It is also recommended that the thermal pad should be connected to a metal pad on the underside of the PCB through multiple vias for heat conduction purposes as this is the most optimal path for heat dissipation of this device.

## DC Electrical Specifications

AvDD = 1.8 v, DvDD = 1.8 v, ovDD = 1.8 v, Fs = 125 MsPs, Quad Channel Mode, 50% clock duty cycle, -1 dBFs 70 MHz input signal, 1x/0 dB digital gain (fine and coarse), unless otherwise noted.

| Parameter | Description | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| DC accuracy | DC accuracy | DC accuracy | DC accuracy | DC accuracy | DC accuracy |
| no missing codes |  |  | Guaranteed |  |  |
| offset | offset error after internal digital offset correction |  | 0.05 |  | LsB |
| Gabs | Gain error |  |  | ±6 | %Fs |
| Grel | Gain matching between channels. ±3 σ value at worst case conditions |  | ±0.5 |  | %Fs |
| Gain flatness | DC to 300 MHz DC to 425 MHz |  | ±0.5 ±1.0 |  | dB |
| InL | Integral non linearity |  | ±0.5 |  | LsB |
| DnL | Differential non linearity |  | ±0.5 |  | LsB |
| vCM,out | Common mode voltage output |  | vAvDD /2 |  |  |
| Analog Input | Analog Input | Analog Input | Analog Input | Analog Input | Analog Input |
| vCM,in | Analog input common mode voltage | vCM - 0.1 |  | vCM +0.2 | v |
| Fsr | Differential input voltage full scale range |  | 2 |  | vpp-diff |
| Fsr2X | Differential input voltage full scale range, gain = 2X |  | 1 |  | vpp-diff |
| Cin | Differential Input capacitance Dual/Quad channel mode |  | 7/5 |  | pF |
| rin | Differential input resistance 250/500 MsPs |  | 1.8/0.9 |  | kΩ |

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

<!-- image -->

<!-- image -->

## AC Specifications

AvDD = 1.8 v, DvDD = 1.8 v, ovDD = 1.8 v, 50% clock duty cycle, -1 dBFs 71 MHz input signal, Gain = 1X, rsDs output data levels, unless otherwise noted. Minimum/maximum specifications are valid for full condition range.

| Parameter | Description | Description | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| Performance |  |  |  |  |  |  |
| snr | signal to noise ratio |  |  |  |  |  |
|  |  | Gain=2X (Fsr = 1 vpp-diff) |  | 49.8 |  | dBFs |
|  | Dual Ch Mode, F s = 500 MsPs | Gain=1X (Fsr = 2 vpp-diff) | 48.5 | 49.8 |  | dBFs |
|  |  | Gain=2X (Fsr = 1 vpp-diff) |  | 49.9 |  | dBFs |
|  | Quad Ch Mode, F s = 250 MsPs | Gain=1X (Fsr = 2 vpp-diff) | 48.5 | 49.9 |  | dBFs |
| snDr | signal to noise and Distortion ratio |  |  |  |  |  |
|  |  | Gain=2X (Fsr = 1 vpp-diff) |  | 48.5 |  | dBFs |
|  | Dual Ch Mode, F s = 500 MsPs | Gain=1X (Fsr = 2 vpp-diff) | 43 | 48.5 |  | dBFs |
|  |  | Gain=2X (Fsr = 1 vpp-diff) |  | 49.5 |  | dBFs |
|  | Quad Ch Mode, F s = 250 MsPs | Gain=1X (Fsr = 2 vpp-diff) | 47 | 49.6 |  | dBFs |
| sFDr | spurious Free Dynamic range |  |  |  |  |  |
|  |  | Gain=2X (Fsr = 1 vpp-diff) |  | 56 |  | dBc |
|  | Dual Ch Mode, F s = 500 MsPs | Gain=1X (Fsr = 2 vpp-diff) | 43.5 | 56 |  | dBc |
|  |  | Gain=2X (Fsr = 1 vpp-diff) |  | 59 |  | dBc |
|  | Quad Ch Mode, F s = 250 MsPs | Gain=1X (Fsr = 2 vpp-diff) | 49 | 59 |  | dBc |
| HD2/3 | Worst of HD2/HD3 |  |  |  |  |  |
|  |  | Gain=2X (Fsr = 1 vpp-diff) |  | 72 |  | dBc |
|  | Dual Ch Mode, F s = 500 MsPs | Gain=1X (Fsr = 2 vpp-diff) | 60 | 69 |  | dBc |
|  |  | Gain=2X (Fsr = 1 vpp-diff) |  | 82 |  | dBc |
|  | Quad Ch Mode, F s = 250 MsPs | Gain=1X (Fsr = 2 vpp-diff) | 55 | 75 |  | dBc |
| enoB | effective number of Bits |  |  |  |  |  |
|  |  | Gain=2X (Fsr = 1 vpp-diff) |  | 7.8 |  | bits |
|  | Dual Ch Mode, F s = 500 MsPs | Gain=1X (Fsr = 2 vpp-diff) | 6.9 | 7.8 |  | bits |
|  |  | Gain=2X (Fsr = 1 vpp-diff) |  | 7.9 |  | bits |
|  | Quad Ch Mode, F s = 250 MsPs | Gain=1X (Fsr = 2 vpp-diff) | 7.5 | 7.9 |  | bits |
| Xtlk,2 | Crosstalk Dual Ch Mode. -1 dBFs 70 MHz -1 dBFs 71 MHz signal applied to alternate input. valid for input 1 and 2, | signal applied to input 1 or 4, 4. |  | -90 |  | dBc |
| Xtlk,4 | Crosstalk Quad Ch Mode. -1 dBFs 70 MHz signal applied to input 1, or 4, -1 dBFs 71 MHz signal applied to alternate input. valid for all combinations. | 3 input |  | -73 |  | dBc |
| Power Supply | Dual Ch: F s = 500 MsPs, Quad Ch: F s = 250 | MsPs. |  |  |  |  |
| I AvDD | Analog supply current |  |  | 270 |  | mA |
| I DvDD | Digital and output driver supply current |  |  | 125 |  | mA |
| PAvDD | Analog Power |  |  | 486 |  | mW |
| PDvDD | Digital Power |  |  | 224 |  | mW |
| Ptot | total Power Dissipation |  |  | 710 | 850 | mW |
| PPD | Power Down Mode dissipation |  |  | 15 |  | µW |
| PsLP | Deep sleep Mode power dissipation |  |  | 72 |  | mW |
| PsLPCH | Power dissipation with all channels in sleep channel mode (Light | sleep) |  | 153 |  | mW |
| PsLPCH_sAv | Power dissipation savings per channel off (Quad Channel mode) |  |  | 139 |  | mW |
| Analog Input |  |  |  |  |  |  |
| FPBW | Full Power Bandwidth |  |  | 650 |  | MHz |
| Clock Inputs |  |  |  |  |  |  |
| F smax | Max. conversion rate in modes: Dual Ch / Quad | Ch | 500 / 250 |  |  | MsPs |
| F smin | Min. conversion rate in modes: Dual Ch / Quad Ch |  |  |  | 60 / 30 | MsPs |

For price, delivery and to place orders: Hittite Microwave Corporation, 2 elizabeth Drive, Chelmsford, MA 01824 Phone: +1 978-250-3343     Fax: +1 978-250-3373     order on-line at www.hittite.com Application support:   adcsupport@hittite.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  Inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at www.an alog.com Application support: Phone: 1-800-AnALoG-D

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

<!-- image -->

v00.0414

<!-- image -->

## Digital and Switching Specifications

AvDD = 1.8v, DvDD = 1.8v, ovDD = 1.8v, rsDs output data levels, unless otherwise noted.

| Parameter | Description | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| Clock Inputs |  |  |  |  |  |
| DC | Duty Cycle | 45 |  | 55 | %high |
| Compliance | LvDs supported up to 700 MHz | LvPeCL, sine wave, CMos, LvDs | LvPeCL, sine wave, CMos, LvDs | LvPeCL, sine wave, CMos, LvDs |  |
| vCK,diff | Differential input voltage swing, LvDs, LvPeCL | 450 |  |  | mvpp |
| vCK,sine | Differential input voltage swing, sine wave clock input | 1500 |  |  | mvpp |
| vCK,CMos | voltage input range CMos (CLKn connected to ground) |  | vovDD |  |  |
| vCM,CK | Input common mode voltage. Keep voltages within ground and voltage of ovDD | 0.3 |  | vovDD - 0.3 | v |
| CCK | Differential Input capacitance |  | 3 |  | pF |
| F CKmax | Maximum input frequency on CLK pins |  | 1000 |  | MHz |
| Logic inputs | (CMOS) |  |  |  |  |
| vHI | High Level Input voltage.vovDD ≥ 3.0 v | 2 |  |  | v |
| vHI | High Level Input voltage.vovDD = 1.7 v - 3.0 v | 0.8 ·v ovDD |  |  | v |
| vLI | Low Level Input voltage.vovDD ≥ 3.0 v | 0 |  | 0.8 | v |
| vLI | Low Level Input voltage.vovDD = 1.7 v - 3.0 v | 0 |  | 0.2 · vovDD | v |
| I HI | High Level Input leakage Current |  |  | ±10 | µA |
| I LI | Low Level Input leakage Current |  |  | ±10 | µA |
| CI | Input Capacitance |  | 3 |  | pF |
| Data Outputs |  |  |  |  |  |
| Compliance |  |  | LvDs / rsDs |  |  |
| voUt | Differential output voltage, LvDs |  | 350 |  | mv |
| voUt | Differential output voltage, rsDs |  | 150 |  | mv |
| vCM | output common mode voltage |  | 1.2 |  | v |
| output | Default/optional | offset Binary/ 2's complement | offset Binary/ 2's complement | offset Binary/ 2's complement |  |
| coding |  |  |  |  |  |
| Timing Characteristics |  |  |  |  |  |
| t A | Aperture delay |  | 1.5 |  | ns |
| t jrms | Aperture jitter, one bit set to '1' in jitter_ctrl<7:0> |  | 300 |  | fsrms |
| t skew | timing skew betweenADC channels |  | 2.5 |  | psrms |
| t sU | start up time from Power Down Mode and Deep sleep Mode to Active Mode. see section 'Clock Frequency' for details. |  | 15 |  | µs |
| t sLPCH | start up time from sleep Channel Mode to Active Mode |  | 0.5 |  | µs |
| t ovr | out of range recovery time |  | 1 |  | clock cycles |
| t LAtQ | Pipeline delay, Quad Channel Mode |  | 32 |  | clock cycles |
| t LAtD | Pipeline delay, Dual Channel Mode |  | 64 |  | clock cycles |
| LVDS OutputTiming | Characteristics |  |  |  |  |
| t sK | Data skew with respect to LCLK |  | ±100 | ±200 | ps |
| t ProP | Clock propagation delay | 6∙t LvDs +2.2 | 7∙t LvDs +3.5 | 7∙t LvDs +5.0 | ns |
|  | LvDs bit-clock duty-cycle | 45 |  | 55 | %LCLK cycle |
|  | Frame clock cycle-to-cycle jitter |  |  | 2.5 | %LCLK cycle |
| t eDGe | Data rise- and fall time 20% to 80% |  | 0.28 | 0.35 | ns |
| t | Clock rise- and fall time 20% to 80% |  | 0.28 | 0.35 | ns |
| CLKeDGe |  |  |  |  |  |

## HMCAD1513

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

<!-- image -->

<!-- image -->

## Pins and Interfaces

## Pin Configuration and Description

Figure 1. Package Diagram (Top View)

<!-- image -->

## Table 1. Pin Descriptions

| Pin Name | Description | Pin Number | # Of Pins | Interface Schematics |
| - | - | - | - | - |
| GnD | thermal pad and main ground connection | 0 | 1 | - |
| AvDD | Analog power supply, 1.8 v | 1, 36 | 2 | - |
| AvDD2 | Analog power supply domain 2, 1.8 v | 32 | 1 | - |
| DvDD | Digital and I/o power supply, 1.8v | 7, 30 | 2 | - |
| Dvss | Digital ground | 8, 29 | 2 | - |
| ovDD | Digital CMos Inputs supply voltage | 33 | 1 | - |
| Avss | Analog ground | 39, 42, 45 | 3 | - |
| Avss2 | Analog ground domain 2 | 31 | 1 | - |
| Csn | Chip select enable. Active low | 2 | 1 1 |  |
| sDAtA | serial data input | 3 |  |  |
| sCLK | serial clock input | 4 | 1 |  |
| resetn | reset sPI interface. Active low | 5 | 1 |  |
| PD | Power-down input. Activate after applying power in order to initialize the ADC correctly. Alternatively use the sPI power down feature | 6 | 1 |  |

For price, delivery and to place orders: Hittite Microwave Corporation, 2 elizabeth Drive, Chelmsford, MA 01824 Phone: +1 978-250-3343     Fax: +1 978-250-3373     order on-line at www.hittite.com Application support:   adcsupport@hittite.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  Inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at www.an alog.com Application support: Phone: 1-800-AnALoG-D

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

<!-- image -->

<!-- image -->

## HMCAD1513

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

| Pin Name | Description | Pin Number | # Of Pins | Interface Schematics |
| - | - | - | - | - |
| DP1A | LvDs channel 1A, positive output | 9 | 1 1 |  |
| Dn1A | LvDs channel 1A, negative output | 10 | 1 |  |
| DP1B | LvDs channel 1B, positive output | 11 | 1 |  |
| Dn1B | LvDs channel 1B, negative output | 12 | 1 |  |
| DP2A | LvDs channel 2A, positive output | 13 | 1 |  |
| Dn2A | LvDs channel 2A, negative output | 14 | 1 |  |
| DP2B | LvDs channel 2B, positive output | 15 | 1 |  |
| Dn2B | LvDs channel 2B, negative output | 16 | 1 |  |
| LCLKP | LvDs bit clock, positive output | 17 | 1 |  |
| LCLKn | LvDs bit clock, negative output | 18 |  |  |
| FCLKP | LvDs frame clock (1X), positive output | 19 | 1 |  |
| FCLKn | LvDs frame clock (1X), negative output | 20 | 1 |  |
| DP3A | LvDs channel 3A, positive output | 21 | 1 |  |
| Dn3A | LvDs channel 3A, negative output | 22 | 1 |  |
| DP3B | LvDs channel 3B, positive output | 23 | 1 |  |
| Dn3B | LvDs channel 3B, negative output | 24 | 1 |  |
| DP4A | LvDs channel 4A, positive output | 25 | 1 |  |
| Dn4A | LvDs channel 4A, negative output | 26 | 1 |  |
| DP4B | LvDs channel 4B, positive output | 27 | 1 |  |
| Dn4B | LvDs channel 4B, negative output | 28 | 1 |  |
| CLKn | negative differential input clock. | 34 | 1 |  |
| CLKP | Positive differential input clock | 35 | 1 |  |
| In4 | negative differential input signal, channel 4 | 37 | 1 1 |  |
| IP4 | Positive differential input signal, channel 4 | 38 | 1 |  |
| In3 | negative differential input signal, channel 3 | 40 | 1 |  |
| IP3 | Positive differential input signal, channel 3 | 41 | 1 |  |
| In2 | negative differential input signal, channel 2 | 43 |  |  |
| IP2 | Positive differential input signal, channel 2 | 44 | 1 |  |
| In1 | negative differential input signal, channel 1 | 46 | 1 |  |
| IP1 | Positive differential input signal, channel 1 | 47 | 1 |  |
| vCM | Common mode output pin, 0.5 ∙ AvDD | 48 | 1 |  |

v00.0414

<!-- image -->

<!-- image -->

## Serial Interface

the HMCAD1513 configuration registers can be accessed through a serial interface formed by the pins sDAtA (serial interface data), sCLK (serial interface clock) and Csn (chip select, active low). the following occurs when Csn is set low:

- Serial	data	are	shifted	into	the	chip
- At	every	rising	edge	of	SCLK,	the	value	present	at	SDATA	is	latched
- SDATA	is	loaded	into	the	register	every	24th	rising	edge	of	SCLK

Multiples of 24-bit words data can be loaded within a single active Csn pulse. If more than 24 bits are loaded into sDAtA during one active Csn pulse, only the first 24 bits are kept. the excess bits are ignored. every 24-bit word is divided into two parts:

- The	first	eight	bits	form	the	register	address
- The	remaining	16	bits	form	the	register	data

Acceptable sCLK frequencies are from 20 MHz down to a few Hertz. Duty-cycle does not have to be tightly controlled.

## SPI Timing Diagram

Figure 2 shows the timing of the serial port interface. table 2 explains the timing variables used in Figure 2.

Figure 2. Serial Port Interface Timing

<!-- image -->

## Table 2. Serial Port Interface Timing Definitions

| Parameter | Description | Minimum value | Unit |
| - | - | - | - |
| t cs | setup time between Csn and sCLK | 8 | ns |
| t ch | Hold time between sCLK and Csn | 8 | ns |
| t hi | sCLK high time | 20 | ns |
| t lo | sCLK low time | 20 | ns |
| t ck | sCLK period | 50 | ns |
| t s | Data setup time | 5 | ns |
| t h | Data hold time | 5 | ns |

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

<!-- image -->

<!-- image -->

## Digital Output Interface

By default, the HMCAD1513 digital outputs conform to the AnsI-644 LvDs (Low-voltage differential signaling) standard, i.e. the ilvds* register fields in register 0x11 are set to '000'. In this mode the LvDs driver current is set to 3.5 mA. A 100 Ω differential termination resistor placed at the LvDs receiver inputs results in a 350 mv swing at the receiver. the LvDs driver current level is recommended in the cases where the LvDs receiver does not accept a reduced signal swing

the generally recommended LvDs driving current is the rsDs (reduced strength differential signaling) which is used by setting the ilvds* registers to '010'. In this mode the LvDs driver current is set to 1.5 mA. A 100 Ω differential termination resistor placed at the LvDs receiver inputs results in a 150 mv swing at the receiver. the reduced driver current gives a power consumption advantage over the LvDs driver current level, while preserving full robustness with most LvDs receivers. LVDS output at 500MSPS. 200ps/, 110mV/

to achieve full robustness for the HMCAD1513 LvDs outputs it is highly recommended to utilize a single point-to-point topology terminated with 100 Ω as close to the LvDs receiver as possible. the routing traces should be fully differential traces with impedance matched to the load and matched on length.

When these guidelines are followed, a PCB trace length up to 12 inches can be recommended. Figure 3 and Figure 4 show the LvDs eye diagrams for LvDs and rsDs driving currents respectively, measured over the termination resistor, at a distance of 12 inches from the ADC.

the LvDs output signals are differential outputs with 1.2 v common mode voltage. When a '1' is set the DPxx will be 350/150mv higher than Dnxx for LvDs/rsDs respectively. When a '0' is set the DPxx will be 350/150 mv lower than Dnxx for LvDs/rsDs respectively. this means that the total differential output signal is 700/300 mvp-p for LvDs/ rsDs respectively. LVDS output at 250MSPS. 500ps/, 120mV/ LVDS output at 450MSPS. 200ps/, 110mV/ RSDS output at 250MSPS. 500ps/, 54mV/

Figure 3. Eye Diagram for LVDS current level ( ilvds = '1'), acquired 10' from ADC. Dual Channel Mode at 500 MSPS. Scale: 110 mV/ over 200 ps/ LVDS output at 500MSPS. 200ps/, 110mV/

<!-- image -->

RSDS output at 250MSPS. 500ps/, 54mV/

Figure 4. Eye Diagram for RSDS current level ( ilvds = '0'), acquired 10' from ADC. LVDS output at 500MSPS. 200ps/, 54mV/

<!-- image -->

Dual Channel Mode at 500 MSPS.

Scale: 54 mV/ over 200 ps/

RSDS output at 450MSPS. 200ps/, 54mV/

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS LVDS output at 250MSPS. 500ps/, 120mV/

LVDS outpu

<!-- image -->

<!-- image -->

## Timing Diagrams

Figure 5. Quad channel - LVDS timing 8-bit output

<!-- image -->

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

<!-- image -->

<!-- image -->

## Timing Diagrams, continued

Figure 6. Dual channel - LVDS timing 8-bit output

<!-- image -->

Figure 7. LVDS data timing

<!-- image -->

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

Typical Performance Plots Figure 1. Performance vs. Input Frequency

<!-- image -->

<!-- image -->

Dual Mode, 500 MsPs, Ain = -1 dBFs, Gain 1x

<!-- image -->

Figure 3. Performance vs. Input Frequency Quad Mode, 250 MsPs, Ain = -1 dBFs, Gain 1x

<!-- image -->

Figure 5. Performance vs. Temperature Dual Mode, 500 MsPs, Fin = 70 MHz, Ain = -1 dBFs, Gain 1x

<!-- image -->

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

Figure 2. Performance vs. Input Frequency Dual Mode, 500 MsPs, Ain = -1 dBFs, Gain 2x

<!-- image -->

Figure 4. Performance vs. Input Frequency Quad Mode, 250 MsPs, Ain = -1 dBFs, Gain 2x

<!-- image -->

Figure 6. Performance vs. Temperature Quad Mode, 250 MsPs, Fin = 70 MHz, Ain = -1 dBFs, Gain 1x

<!-- image -->

Figure 7. Performance vs. Supply Voltage

<!-- image -->

<!-- image -->

Dual Mode, 500 MsPs, Fin = 70 MHz, Ain = -1 dBFs, Gain 1x

Figure 9. Performance vs. Input Amplitude

<!-- image -->

Dual Mode, 500 MsPs, Fin = 70 MHz, Gain 1x

Figure 11. Performance vs. Full Scale Range

<!-- image -->

Dual Mode, 500 MsPs, Fin = 70 MHz, Ain = -1 dBFs, Gain 1x

## HMCAD1513

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

Figure 8. Performance vs. Supply Voltage Quad Mode, 250 MsPs, Fin = 70 MHz, Ain = -1 dBFs, Gain 1x

Figure 10. Performance vs. Input Amplitude

<!-- image -->

Quad Mode, 250 MsPs, Fin = 70 MHz, Gain 1x

Figure 12. Performance vs. Full Scale Range

<!-- image -->

Quad Mode, 250 MsPs, Fin = 70 MHz, Ain = -1 dBFs, Gain 1x

<!-- image -->

<!-- image -->

For price, delivery and to place orders: Hittite Microwave Corporation, 2 elizabeth Drive, Chelmsford, MA 01824 Phone: +1 978-250-3343     Fax: +1 978-250-3373     order on-line at www.hittite.com Application support:   adcsupport@hittite.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  Inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at www.an alog.com Application support: Phone: 1-800-AnALoG-D

v00.0414

Figure 13. Differential Nonlinearity - DNL

<!-- image -->

<!-- image -->

Dual Mode, 500 MsPs, Fin = 71 MHz, Ain = -1 dBFs, Gain 1x

Figure 15. Integral Nonlinearity - INL Dual Mode, 500 MsPs, Fin = 71 MHz, Ain = -1 dBFs, Gain 1x

<!-- image -->

Figure 17. Fourier Transform - FFT

<!-- image -->

Dual Mode, 500 MsPs, Fin = 71 MHz, Ain = -1 dBFs, Gain 1x

<!-- image -->

## HMCAD1513

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

Figure 14. Differential Nonlinearity - DNL

Quad Mode, 250 MsPs, Fin = 71 MHz, Ain = -1 dBFs, Gain 1x

Figure 16. Integral Nonlinearity - INL

<!-- image -->

Quad Mode, 250 MsPs, Fin = 71 MHz, Ain = -1 dBFs, Gain 1x

<!-- image -->

Figure 18. Fourier Transform - FFT Quad Mode, 250 MsPs, Fin = 71 MHz, Ain = -1 dBFs, Gain 1x

<!-- image -->

For price, delivery and to place orders: Hittite Microwave Corporation, 2 elizabeth Drive, Chelmsford, MA 01824 Phone: +1 978-250-3343     Fax: +1 978-250-3373     order on-line at www.hittite.com Application support:   adcsupport@hittite.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  Inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at www.an alog.com Application support: Phone: 1-800-AnALoG-D

v00.0414

Figure 19. Performance vs. Sampling Rate Dual Mode, Fin = 71 MHz, Ain = -1 dBFs, Gain 1x

<!-- image -->

<!-- image -->

Figure 21. Power Dissipation vs. Sampling Rate

<!-- image -->

Quad Mode, Fin = 70 MHz, Ain = -1 dBFs, Gain 1x

<!-- image -->

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

Figure 20. Performance vs. Sampling Rate Quad Mode, Fin = 71 MHz, Ain = -1 dBFs, Gain 1x

<!-- image -->

<!-- image -->

<!-- image -->

## Register Map Summary

## Table 3. Register Map

| Name | Description | Default | D15 | D14 | D13 D12 | D11 | D10 | D9 |  | D8 | D7 | D6 D5 | D4 | D3 | D2 D1 | D0 Address | Hex |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| rst * | self-clearing software reset* | '0' - Inactive |  |  |  |  |  |  |  |  |  |  |  |  |  | X | 0x00 |
| sleep4_ch<3:0> | Channel-specific sleep mode for a Quad Channel setup | '0000' Inactive |  |  |  |  |  |  |  |  |  |  | X |  | X X | X |  |
| sleep2_ch<1:0> | Channel-specific sleep mode for a Dual Channel setup | '00' Inactive |  |  |  |  |  |  |  |  |  | X | X |  |  |  |  |
| sleep | Go to sleep-mode | '0' - Inactive |  |  |  |  |  |  | X |  |  |  |  |  |  |  | 0x0F |
| pd | Go to power-down | '0' - Inactive |  |  |  |  |  | X |  |  |  |  |  |  |  |  |  |
| pd_pin_cfg <1:0> | Configures the PD pin function | '00' PD pin invokes power-down mode |  |  |  | X | X |  |  |  |  |  |  |  |  |  |  |
| ilvds_lclk<2:0> | LvDs current drive programmability for LCLKP and LCLKn pins | '000' 3.5 mA drive |  |  |  |  |  |  |  |  |  |  |  | X | X | X |  |
| ilvds_fclk<2:0> | LvDs current drive programmability for FCLKP and FCLKn pins | '000' 3.5 mA drive |  |  |  |  |  |  |  |  | X | X X |  |  |  |  | 0x11 |
| ilvds_dat<2:0> | LvDs current drive programmability for output data pins | '000' 3.5 mA drive |  |  |  |  | X | X | X |  |  |  |  |  |  |  |  |
| en_lvds_term | enables internal termination for LvDs buffers | '0' termination disabled |  | X |  |  |  |  |  |  |  |  |  |  |  |  |  |
| term_lclk<2:0> | Programmable termination for LCLKn and LCLKP buffers | '000' termination disabled |  | 1 |  |  |  |  |  |  |  |  |  | X | X | X |  |
| term_fclk<2:0> | Programmable termination for FCLKn and FCLKP buffers | '000' termination disabled |  | 1 |  |  |  |  |  |  | X X | X |  |  |  |  | 0x12 |
| term_dat<2:0> | Programmable termination for output data buffers | '000' - termination disabled |  | 1 |  |  | X | X | X |  |  |  |  |  |  |  |  |
| invert4_ch<3:0> | Channel specific swapping of the analog input signal for a Quad Channel setup | '0000' IPx is positive input |  |  |  |  |  |  |  |  |  |  | X | X | X | X | 0x24 |
| invert2_ch<1:0> | Channel specific swapping of the analog input signal for a Dual Channel setup | '00' IPx is positive input |  |  |  |  |  |  |  |  | X | X |  |  |  |  |  |
| en_ramp | enables a repeating full-scale ramp pattern on the outputs | '000' Inactive |  |  |  |  |  |  |  | X | 0 | 0 |  |  |  |  |  |
| dual_custom_ pat | enable the mode wherein the output toggles between two defined codes | '000' Inactive |  |  |  |  |  |  |  |  | 0 X | 0 |  |  |  |  | 0x25 |
| single_custom_ pat | enables the mode wherein the output is a constant specified code | '000' Inactive |  |  |  |  |  |  |  |  | 0 0 | X |  |  |  |  |  |
| bits_custom1 <7:0> | Bits for the single custom pattern and for the first code of the dual custom pattern | 0x00 | X | X | X | X X | X |  | X X |  |  |  |  |  |  |  | 0x26 |
| bits_custom2 <7:0> | Bits for the second code of the dual custom pattern | 0x00 | X | X | X | X X | X | X | X |  |  |  |  |  |  |  | 0x27 |
| cgain4_ch1 <3:0> | Programmable coarse gain channel 1 in a Quad Channel setup | '0000' 1x gain |  |  |  |  |  |  |  |  |  |  | X | X | X | X |  |
| cgain4_ch2 <3:0> | Programmable coarse gain channel 2 in a Quad Channel setup | '0000' 1x gain |  |  |  |  |  |  |  | X | X X | X |  |  |  |  |  |
| cgain4_ch3 <3:0> | Programmable coarse gain channel 3 in a Quad Channel setup | '0000' 1x gain |  |  |  | X | X | X | X |  |  |  |  |  |  |  | 0x2A |
| cgain4_ch4 <3:0> | Programmable coarse gain channel 4 in a Quad Channel setup | '0000' 1x gain | X | X | X | X |  |  |  |  |  |  |  |  |  |  |  |
| cgain2_ch1 <3:0> | Programmable coarse gain | '0000' 1x gain |  |  |  |  |  |  |  |  |  |  | X | X | X | X |  |
| cgain2_ch2 | channel 1 in a Dual Channel setup Programmable coarse gain | '0000' |  |  |  |  |  |  |  | X | X X | X |  |  |  |  | 0x2B |
| <3:0> | channel 2 in a Dual Channel setup | 1x gain 0x01 (one bit minimal power |  |  |  |  |  |  |  |  |  | X | X |  | X | X | 0x30 |
| jitter_ctrl<7:0> | Clock jitter adjustment | set) |  |  |  |  |  |  |  | X | X X |  |  |  | X |  |  |
| channel_num <1:0>* | set number of channels: Dual or Quad Channel Mode* | '01' Dual Channel Mode |  |  |  |  |  |  |  |  |  |  |  | X | X |  | 0x31 |
| clk_divide <1:0>* | Define clock divider factor: 1, 2, 4 or 8* | '00' Divide by 1 |  |  |  |  |  | X | X |  |  |  |  |  |  |  |  |

For price, delivery and to place orders: Hittite Microwave Corporation, 2 elizabeth Drive, Chelmsford, MA 01824 Phone: +1 978-250-3343     Fax: +1 978-250-3373     order on-line at www.hittite.com Application support:   adcsupport@hittite.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  Inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at www.an alog.com Application support: Phone: 1-800-AnALoG-D

v00.0414

## HMCAD1513

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

<!-- image -->

v00.0414

<!-- image -->

Table 3: Register Map, continued

| Name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 | D8 | D6 | D5 | D4 D3 | D2 | D1 D0 | Hex | Address | Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| cgain_cfg Configures the | coarse gain setting '1' - x-gain selected |  |  |  |  |  |  |  |  |  |  |  |  |  |  | X |  |  |
| fine_gain_en | enable use of fine gain | '0' - disabled |  |  |  |  |  |  |  |  |  |  |  |  | X |  | 0x33 | 0x33 |
| fgain_branch1 <6:0> | Programmable fine gain for branch 1 | '000 0000' 0dB gain |  |  |  |  |  |  |  |  | X X | X | X | X | X | X |  |  |
| fgain_branch2 <6:0> | Programmable fine gain for branch 2 | '000 0000' 0dB gain |  | X | X | X | X | X | X | X |  |  |  |  |  |  | 0x34 | 0x34 |
| fgain_branch3 <6:0> | Programmable fine gain for branch 3 | '000 0000' 0dB gain |  |  |  |  |  |  |  |  | X X | X | X | X | X | X |  |  |
| fgain_branch4 <6:0> | Programmable fine gain for branch 4 | '000 0000' 0dB gain |  | X | X | X | X | X | X | X |  |  |  |  |  |  | 0x35 | 0x35 |
| fgain_branch5 <6:0> | Programmable fine gain for branch 5 | '000 0000' 0dB gain |  |  |  |  |  |  |  |  | X X | X | X | X | X |  | X | X |
| fgain_branch6 <6:0> | Programmable fine gain for branch 6 | '000 0000' 0dB gain |  | X | X | X | X | X | X | X |  |  |  |  |  |  | 0x36 | 0x36 |
| fgain_branch7 <6:0> | Programmable fine gain for branch 7 | '000 0000' 0dB gain |  |  |  |  |  |  |  |  | X X | X | X | X | X | X |  |  |
| fgain_branch8 <6:0> | Programmable fine gain for branch 8 | '000 0000' 0dB gain |  | X | X | X | X | X | X | X |  |  |  |  |  |  | 0x37 | 0x37 |
| inp_sel_adc1 <4:0> | Input select for ADC 1 | '00010' signal input: IP1/In1 |  |  |  |  |  |  |  |  | X |  | X | X | X | 0 | 0x3A | 0x3A |
| inp_sel_adc2 <4:0> | Input select for ADC 2 | '00100' signal input: IP2/In2 |  |  |  | X | X | X | X | 0 |  |  |  |  |  |  |  |  |
| inp_sel_adc3 <4:0> | Input select for ADC 3 | '01000' signal input: IP3/In3 |  |  |  |  |  |  |  |  |  | X | X | X | X |  | 0 0x3B | 0 0x3B |
| inp_sel_adc4 <4:0> | Input select for ADC 4 | '10000' signal input: IP4/In4 |  |  |  | X | X | X | X | 0 |  |  |  |  |  |  |  |  |
| phase_ddr<1:0> | Controls the phase of the LCLK output relative to data '10' | - 90 degrees |  |  |  |  |  |  |  |  | X X |  |  |  |  |  | 0x42 | 0x42 |
| pat_deskew | enable deskew pattern mode | '00' - Inactive |  |  |  |  |  |  |  |  |  |  |  |  | 0 | X |  |  |
| pat_sync | enable sync pattern mode | '00' - Inactive |  |  |  |  |  |  |  |  |  |  |  |  | X |  | 0x45 0 | 0x45 0 |
| btc_mode | Binary two's complement format for ADC output data '0' - | straight offset binary |  |  |  |  |  |  |  |  |  |  |  | X |  |  |  |  |
| msb_first | serialized ADC output data comes out with MsB first | '0' - LsB first |  |  |  |  |  |  |  |  |  |  | X |  |  |  | 0x46 | 0x46 |
| adc_curr<2:0> ADC current | scaling '000' - nominal |  |  |  |  |  |  |  |  |  |  |  |  | X | X | X |  |  |
| ext_vcm_bc <1:0> | vCM buffer driving strength control | '01' - ±20 μA |  |  |  |  |  |  |  |  | X X |  |  |  |  |  | 0x50 | 0x50 |
| lvds_pd_mode | Controls LvDs power down mode '0' - | High z-mode |  |  |  |  |  |  |  |  |  |  |  |  |  | X | 0x52 | 0x52 |
| low_clk_freq * | Low clock frequency used* | '0' - Inactive |  |  |  |  |  |  |  |  |  |  | X | 0 | 0 |  | 0 | 0 |
| lvds_advance | Advance LvDs data bits and frame clock by one clock cycle | '00' - Inactive |  |  |  |  |  |  |  |  | 0 | X |  | 0 | 0 |  | 0 | 0x53 |
| lvds_delay | Delay LvDs data bits and frame clock by one clock cycle | '00' - Inactive |  |  |  |  |  |  |  |  | X | 0 |  | 0 | 0 | 0 |  |  |
| fs_cntrl<5:0> | Fine adjust ADC full scale range | '10 0000' 0% change |  |  |  |  |  |  |  |  | X | X | X | X | X |  | X 0x55 | X 0x55 |
| startup_ctrl <2:0> * | Controls start-up time * | '000' |  |  |  |  |  |  |  |  |  |  | X | X | X |  | 0x56 | 0x56 |

Undefined register addresses must not be written to; incorrect behaviour may be the result.

Unused register bits (blank table cells) must be set to '0' when programming the registers.

All registers can be written to while the chip is in power down mode.

* these registers require a Power Down Mode Cycle when written to (see start up Initialization on next page).

## HMCAD1513

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

<!-- image -->

<!-- image -->

## Start Up Initialization

For proper operation and performance of the HMCAD1513, the following procedure must be followed:

| Step # | Address | Data | Description |
| - | - | - | - |
| 1. Apply power | - | - | ensure supply voltages are settled properly before proceeding. |
| 2. reset ADC | 0x00 | 0x0001 | A reset can be invoked by one of two ways: a) By applying a low-going pulse (minimum 20 ns) on the resetn pin (asynchronous). b) By using the sPI to set the rst bit high. When this bit is set, internal registers are reset to default values, the rst bit is self-reset to zero. When using this method, do not apply any low-going pulse on the resetn pin. |
| 3. If desired: select clock divider and/or change to Quad Channel Mode | 0x31 |  | see also '0x31 - Modes of operation and Clock Divide Factor' on page 21 |
| 4. If desired: Adjust jitter_ctrl for high per- formance at high F CK (above 800 MHz) | 0x30 | 0x00FF | see also 'Clock Jitter Performance' on page 25 |
| 5. If desired: reduce LvDs driving current | 0x11 | 0x0222 | the recommended setting is 0x0222, giving rsDs (1.5 mA) driving currents. the default (0x0000) LvDs driving currents (3.5 mA) should be used for LvDs receivers not supporting rsDs. |
| 6. If desired: Increase driving current on vCM pin | 0x50 | 0x0030 | the recommended setting is 0x0030 (max. driving current). When full strength is not required, the driving strength can be decreased to save power consumption. If the vCM pin is not in use, the buffer can be switched off, 0x0000. |
| 7. If desired: Write additional register settings |  |  | Any changes to any other registers/bits marked with an asterisk (*) in table 3 must be written now. |
| 8. set ADC in Power Down Mode | 0x0F | 0x0200 | Power down can be set by one of two ways: a) By setting the PD pin high (asynchronous). b) By writing the pd bit in register 0x0F to '1'. |
| 9. Wake ADC from Power Down Mode | 0x0F | 0x0000 | Depending on the method chosen in step 8: a) set PD pin low again b) set register bit pd in register 0x0F to '0' |
| 10. Wait for start-Up | - | - | see 'table 10. start-Up time Control settings' on page 25 |

During normal operation, the register values marked with an asterisk (*) in table 3 are set by first writing the desired register value and then performing a Power Down Cycle, i.e. by executing steps 7 to 10.

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

<!-- image -->

<!-- image -->

## Register Description

## 0x00 - Software Reset

| name | Description | Default | D15 | D14 | D12 | D11 | D10 | D9 | D8 D7 | D6 | D5 | D4 | D3 D2 | D1 D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| rst* | self-clearing software reset | '0' - Inactive |  |  |  |  |  |  |  |  |  |  |  | X | 0x00 |

setting the rst register bit to '1' restores the default value of all the internal registers including the rst register bit itself.

## 0x31 - Modes of Operation and Clock Divide Factor

| Name | Description | Default | D15 | D14 | D13 | D12 | D11 D10 | D9 | D8 | D7 | D6 | D5 D4 | D3 D2 | D1 D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| channel_num<1:0>* | set number of channels: Dual or Quad Channel Mode | '01' 2 channels |  |  |  |  |  |  |  |  |  |  | X | X |  |
| clk_divide<1:0>* | Define clock divider factor: 1, 2, 4 or 8 | '00' Divide by 1 |  |  |  |  | X |  | X |  |  |  |  |  | 0x31 |

the HMCAD1513 has two main operating modes controlled by the register bits channel\_num&lt;1:0&gt; as  defined  in table 4. Power down mode, as described in section 'startup Initialization', must be activated after or during a change of operating mode to ensure correct operation. All active operating modes utilize interleaving of eight internal ADC branches (two per ADC channel) to achieve high sampling speed. Quad Channel Mode interleaves two ADC branches per channel, while Dual Channel Mode interleaves four ADC branches per channel.

## Table 4. Modes of Operation

| channel_num <1:0> | Mode of operation | Description |
| - | - | - |
| 01 (default) | Dual Channel | Dual channel where channel 1 is made by inter- leaving ADC1 and ADC2, channel 2 by interleaving ADC3 and ADC4 |
| 10 | Quad Channel | Quad channel where channel 1 corresponds to ADC1, channel 2 to ADC2, channel 3 to ADC3 and channel 4 to ADC4 |

only one of the two bits should be activated at the same time.

clk\_divide&lt;1:0&gt; allows the user to apply an input clock frequency FCK higher than the sampling rate Fs. the clock divider will divide the input clock frequency by a factor of 1, 2, 4, or 8, defined by the clk\_divide&lt;1:0&gt; register. By setting the clk\_divide&lt;1:0&gt; value relative to the channel\_num&lt;1:0&gt; value, the same input clock frequency can be used for all settings on number of channels. e.g: When increasing the number of channels from 2 to 4, the maximum sampling rate is reduced by a factor of two. By letting clk\_divide&lt;1:0&gt; follow the channel\_num&lt;1:0&gt; value, and change it from 1 to 2, the internal clock divider will provide the reduction of the sampling rate without changing the input clock frequency.

## Table 5. Clock Divider Factor

| clk_divide<1:0> | Clock Divider Factor | Sampling rate (FS) |
| - | - | - |
| 00 (default) | 1 | Input clock frequency F CK / 1 |
| 01 | 2 | Input clock frequency F CK / 2 |
| 10 | 4 | Input clock frequency F CK / 4 |
| 11 | 8 | Input clock frequency F CK / 8 |

For price, delivery and to place orders: Hittite Microwave Corporation, 2 elizabeth Drive, Chelmsford, MA 01824 Phone: +1 978-250-3343     Fax: +1 978-250-3373     order on-line at www.hittite.com Application support:   adcsupport@hittite.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  Inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at www.an alog.com Application support: Phone: 1-800-AnALoG-D

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

<!-- image -->

<!-- image -->

## 0x3A, 0x3B - Input Select

| Name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 | D8 | D7 | D6 | D5 | D4 | D3 D2 | D1 D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| inp_sel_adc1 <4:0> | Input select for ADC 1 | '00010' signal input: IP1/In1 |  |  |  |  |  |  |  |  |  |  | X | X | X | X 0 | 0x3A |
| inp_sel_adc2 <4:0> | Input select for ADC 2 | '00100' signal input: IP2/In2 |  |  |  | X | X | X | X | 0 |  |  |  |  |  |  | 0x3A |
| inp_sel_adc3 <4:0> | Input select for ADC 3 | '01000' signal input: IP3/In3 |  |  |  |  |  |  |  |  |  |  | X | X X | X | 0 | 0x3B |
| inp_sel_adc4 <4:0> | Input select for ADC 4 | '10000' signal input: IP4/In4 |  |  |  | X | X | X | X | 0 |  |  |  |  |  |  | 0x3B |

each ADC is connected to the four input signals via a fully flexible cross point switch, set up by inp\_sel\_adcx .

In Dual Channel mode, a channel consists of two ADC cores which are interleaved according to table 4 on page 21. the two cores per channel require identical inputs. Any two of the four inputs can be selected to each ADC channel. However, Input 1 and 4 should be used to for full Crosstalk performance. If input 2 or 3 is utilized in Dual Channel Mode, please refer to Quad Channel Crosstalk.

In Quad Channel mode any input can be assigned to any ADC channel. the switching of inputs can be done during normal operation, and no additional actions are needed. the switching will occur instantaneously at the end of each sPI command.

Table 6. Input Select

| inp_sel_adcx<4:0> | Selected Input |
| - | - |
| 0 0010 | IP1/In1 |
| 0 0100 | IP2/In2 |
| 0 1000 | IP3/In3 |
| 1 0000 | IP4/In4 |
| other | Do not use |

Figure 8. ADC input signals through Cross Point Switch

<!-- image -->

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

<!-- image -->

<!-- image -->

## 0x55 - Full-Scale Control

| Name | Description | Default | D15 D14 | D13 | D12 | D11 | D10 D9 | D8 | D7 | D6 | D5 | D4 | D3 | D2 D1 | D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| fs_cntrl <5:0> | Fine adjust ADC full scale range | '10 0000' 0% change |  |  |  |  |  |  |  | X | X |  | X X | X | X | 0x55 |

the full-scale voltage range of HMCAD1513 can be adjusted using an internal 6-bit DAC controlled by the fs\_cntrl register. Changing the value in the register by one step, adjusts the full-scale range by approximately 0.3%. this leads to a maximum range of ±10% adjustment. table 9 shows how the register settings correspond to the full-scale range. note that the values for full-scale range adjustment are approximate. the DAC is, however, guaranteed to be monotonous.

the full-scale control and the programmable gain features differ in two major ways:

1.  the full-scale control feature controls the full-scale voltage range in an analog fashion, whereas the programmable gain is a digital feature.
2.  the programmable gain feature has much coarser gain steps and larger range than the full-scale control.

Table 7. Register Values with Corresponding Change in Full-Scale Range

| fs_cntrl<5:0> | Full-Scale Range Adjustment |
| - | - |
| 111111 | 9.70% |
| 111110 | 9.40% |
| … | … |
| 100001 | 0.30% |
| 100000 | 0% |
| 011111 | -0.3% |
| … | … |
| 000001 | -9.7% |
| 000000 | -10% |

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

<!-- image -->

<!-- image -->

## 0x50 - Current Control

| Name | Description | Default | D15 D14 D13 D12 D11 | D10 | D9 D8 | D7 | D6 | D5 | D4 | D3 D2 | D1 D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - |
| adc_curr<2:0> | ADC current scaling. | '000' - nominal |  |  |  |  |  |  |  | X X | X | 0x50 |
| ext_vcm_bc<1:0> | vCM buffer driving strength control | '01' - ±20 μA |  |  |  |  |  | X | X |  |  | 0x50 |

there are two registers that impact performance and power dissipation.

the adc\_curr register scales the current consumption in the ADC core. the performance is guaranteed at the nominal setting. Lower power consumption can be achieved by reducing the adc\_curr value, see table 8. the impact on performance is low for settings down to minimum, but will depend on the ADC sampling rate.

Table 8. ADC Current Control Settings

| adc_curr<2:0> | ADC Core Current |
| - | - |
| 100 | -40% |
| 101 | -30% |
| 110 | -20% |
| 111 | -10% |
| 000 (default) | nominal |
| 001 | Do not use |
| 010 | Do not use |
| 011 | Do not use |

Table 9. External Common Mode Voltage Buffer Driving Strength

| ext_vcm_bc<1:0> | VCM buffer driving strength (µA) Max current sinked/sourced from vCM pin with < 20 mv voltage change. |
| - | - |
| 00 | off (vCM floating) |
| 01 (default) | ±20 |
| 10 | ±400 |
| 11 (recommended) | ±700 |

the ext\_vcm\_bc register controls the driving strength in the buffer supplying the voltage on the vCM pin. If this pin is not in use, the buffer can be switched off ( ext\_vcm\_bc = '00'). the vCM pin driving strength can be decreased to save power consumption when full strength is not required.

the maximum driving strength (ext\_vcm\_bc = '11') is recommended if power dissipation is not extremely im portant as it results in the most accurate vCM output voltage.

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

<!-- image -->

<!-- image -->

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

## 0x30, 0x56 - Start-up and Clock Jitter Control

| Name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 | D8 D7 | D6 |  | D5 | D4 | D3 | D2 D1 | D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| startup_ctrl<2:0> | Controls start-up time | '000' |  |  |  |  |  |  |  |  |  |  |  |  | X X | X |  | 0x56 |
| jitter_ctrl<7:0> | Clock jitter adjustment | '0000 0001' one bit set |  |  |  |  |  |  |  | X | X | X | X | X | X X | X |  | 0x30 |

to optimize start up time, register startup\_ctrl is provided where the start-up time in number of clock cycles can be set. some internal circuitry have start up times that are clock frequency independent. Default counter values are set to accommodate these start up times at the maximum clock frequency (sampling rate). this will lead to increased start up times at low clock frequencies. setting the value of this register to the nearest higher clock frequency will reduce the count values of the internal counters, to better fit the actual start up time, such that the start up time will be reduced. the start up times from power down and sleep modes are changed by this register setting. If the clock divider is used (set to other than 1), the input clock frequency must be divided by the divider factor to find the correct clock frequency range (see table 5).

Table 10. Start-Up Time Control Settings

| Quad Channel Mode | Quad Channel Mode | Quad Channel Mode | Quad Channel Mode |
| - | - | - | - |
| startup_ctrl <2:0> | Sampling Rate Range (MSPS) | Startup Delay (clock cycles) | Startup Delay (µs) |
| 100 | 160 - 250 | 3072 | 12.3 - 19.2 |
| 000 | 100 - 160 | 1984 | 12.4 - 19.8 |
| 001 | 65 - 100 | 1280 | 12.8 - 19.7 |
| 010 | 40 - 65 | 840 | 12.9 - 21 |
| 011 | 30 - 40 | 520 | 13 - 17.3 |
| other | Do not use | - | - |

| Dual Channel Mode | Dual Channel Mode | Dual Channel Mode | Dual Channel Mode |
| - | - | - | - |
| startup_ctrl <2:0> | Sampling Rate Range (MSPS) | Startup Delay (clock cycles) | Startup Delay (µs) |
| 100 | 320 - 500 | 6144 | 12.3 - 19.2 |
| 000 | 200 - 320 | 3968 | 12.4 - 19.8 |
| 001 | 130 - 200 | 2560 | 12.8 - 19.7 |
| 010 | 80 - 130 | 1680 | 12.9 - 21 |
| 011 | 60 - 80 | 1040 | 13 - 17.3 |
| other | Do not use | - | - |

When the clock division factor is 2 or higher, Clock Input Frequencies FCK ≤ 1000 MHz are applicable. to maintain high performance for high Clock Input Frequencies FCK ≥ 800 MHz it is recommended to set two or more bits in jitter\_ctrl .

jitter\_ctrl&lt;7:0&gt; allows the user to set a trade-off between power consumption and clock jitter. If all bits in the register are set low, the clock signal is stopped. the clock jitter depends on the number of bits set to '1' in the jitter\_ctrl&lt;7:0&gt; register. Which bits are set high does not affect the result.

Table 11. Clock Jitter Performance

| Number of bits to '1' in jitter_ctrl<7:0> | Clock jitter performance [fsrms] | Module current consumption [mA] |
| - | - | - |
| 0 | Clock stopped |  |
| 1 (default) | lowest power | 1 |
| 2 (recommended for F CK > 800 MHz) | : | 2 |
| 3 | : | 3 |
| 4 | : | 4 |
| 5 | : | 5 |
| 6 | : | 6 |
| 7 | : | 7 |
| 8 | lowest jitter | 8 |

v00.0414

<!-- image -->

<!-- image -->

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

## 0x42, 0x46, 0x53 - LVDS Output Configuration and Control

| Name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 D8 | D7 | D6 | D5 | D4 D3 | D2 D1 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| low_clk_freq | Low clock frequency used | '0' - Inactive |  |  |  |  |  |  |  |  |  |  | X |  |  |
| lvds_advance | Advance LvDs data bits and frame clock by one clock cycle | '00' - Inactive |  |  |  |  |  |  |  |  | 0 |  | X |  | 0x53 |
| lvds_delay | Delay LvDs data bits and frame clock by one clock cycle | '00' - Inactive |  |  |  |  |  |  |  |  | X |  | 0 |  |  |
| phase_ddr<1:0> | Controls the phase of the LCLK output relative to data | '10' - 90 degrees |  |  |  |  |  |  |  | X | X |  |  |  | 0x42 |
| btc_mode | Binary two's complement format for ADC output data | '0' straight offset binary |  |  |  |  |  |  |  |  |  |  |  | X | 0x46 |
| msb_first | serialized ADC output data comes out with MsB first | '0' - LsB first |  |  |  |  |  |  |  |  |  |  | X |  | 0x46 |

the HMCAD1513 uses an 8-bit serial LvDs output interface as shown in the timing Diagrams section. the different selection of number of channels ( channel\_num &lt;1:0&gt; in register 0x31) uses the LvDs outputs as defined by table 12.

Table 12. Use of LVDS Outputs

| channel_num<1:0> in register 0x31 | Channel Number | LVDS Outputs Used |
| - | - | - |
| '01' - Dual channel mode | Channel 1 | D1A, D1B, D2A, D2B |
| '01' - Dual channel mode | Channel 2 | D3A, D3B, D4A, D4B |
| '10' - Quad channel mode | Channel 1 | D1A, D1B |
| '10' - Quad channel mode | Channel 2 | D2A, D2B |
| '10' - Quad channel mode | Channel 3 | D3A, D3B |
| '10' - Quad channel mode | Channel 4 | D4A, D4B |

Maximum data output bit-rate for HMCAD1513 is 1 Gb/s. the maximum sampling rate for the different configurations is given by table 13. the sampling rate Fs is set by the frequency of the input clock FCK and the clock divider, Fs = FCK / clk\_div. the frame-rate, i.e. the frequency of the FCLK signal on the LvDs outputs, depends on the selected mode and the sampling frequency (Fs) as defined in table 13.

If the HMCAD1513 device is used at a low sampling rate the register bit low\_clk\_freq has to be set to '1'. see table 13 for when to use this register bit for the different modes of operation.

Table 13. Sampling and Frame Rate Properties in Dual and Quad Channel Mode

| Mode of Operation | Maximum Sampling Rate F Smax (MSPS) | Frame Rate (FCLK Frequency ) | Limit When low_clk_freq Should Be Activated |
| - | - | - | - |
| Dual Channel | 500 | F s / 4 | F s < 120 MHz |
| Quad Channel | 250 | F s / 2 | F s < 60 MHz |

to ease timing in the receiver when using multiple HMCAD1513, the device has the option to adjust the timing of the output data and the frame clock. the propagation delay with respect to the ADC input clock can be moved one LvDs clock cycle forward or backward, by using lvds\_delay and lvds\_advance , respectively. see Figure 9 for details. note that LCLK is not affected by lvds\_delay or lvds\_advance settings.

v00.0414

<!-- image -->

<!-- image -->

## HMCAD1513

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

Figure 9.LVDS output timing adjustment

<!-- image -->

the LvDs output interface of HMCAD1513 is a DDr interface. the default setting is with the LCLK rising and falling edge transitions in the middle of alternate data windows. the phase for LCLK can be programmed relative to the output frame clock and data bits using phase\_ddr&lt;1:0&gt; . the LCLK phase modes are shown in Figure 10. the default timing is identical to setting phase\_ddr&lt;1:0&gt; ='10'.

<!-- image -->

the default data output format is offset binary. two's complement mode can be selected by setting the btc\_mode bit to '1' which inverts the MsB.

the first bit of the frame (following the rising edge of FCLKP) is the LsB of the ADC output for default settings. Programming the msb\_first mode results in reverse bit order, and the MsB is output as the first bit following the FCLKP rising edge.

v00.0414

<!-- image -->

<!-- image -->

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

## 0x11 - LVDS Drive Strength Programmability

| Name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 D8 | D7 | D6 | D5 | D4 | D3 | D2 D1 | D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| ilvds_lclk <2:0> | LvDs current drive programmability for LCLKP and LCLKn pins. | '000' 3.5 mA drive |  |  |  |  |  |  |  |  |  |  |  | X | X | X |  |
| ilvds_fclk <2:0> | LvDs current drive programmability for FCLKP and FCLKn pins. | '000' 3.5 mA drive |  |  |  |  |  |  |  | X | X |  | X |  |  |  | 0x11 |
| ilvds_dat <2:0> | LvDs current drive programmability for output data pins. | '000' 3.5 mA drive |  |  |  |  | X | X | X |  |  |  |  |  |  |  |  |

the current delivered by the LvDs output drivers can be configured as shown in table 14. the default current is 3.5 mA, according to the LvDs standard.

to reduce power consumption in the HMCAD1513, reduced swing Data signaling (rsDs), is recommended. the output current drive setting should then be 1.5 mA.

setting the ilvds\_lclk&lt;2:0&gt; register controls the current drive strength of the LvDs clock output on the LCLKP and LCLKn pins.

setting the ilvds\_fclk&lt;2:0&gt; register controls the current drive strength of the frame clock output on the FCLKP and FCLKn pins.

setting the ilvds\_dat&lt;2:0&gt; register controls the current drive strength of the data outputs on the D[8:1]P and D[8:1]n pins.

Table 14. LVDS Output Drive Strength for LCLK, FCLK &amp; Data

| ilvds_*<2:0> | LVDS Drive Strength |
| - | - |
| 000 | 3.5 mA (default) |
| 001 | 2.5 mA |
| 010 | 1.5 mA (rsDs) |
| 011 | 0.5 mA |
| 100 | 7.5 mA |
| 101 | 6.5 mA |
| 110 | 5.5 mA |
| 111 | 4.5 mA |

## Table 15. LVDS Output Internal Termination for LCLK, FCLK and Data

| term_*<2:0> | LVDS Internal Termination |
| - | - |
| 000 | termination disabled |
| 001 | 260 Ω |
| 010 | 150 Ω |
| 011 | 94 Ω |
| 100 | 125 Ω |
| 101 | 80 Ω |
| 110 | 66 Ω |
| 111 | 55 Ω |

## 0x12 - LVDS Internal Termination Programmability

| Name | Description | Default | D15 D14 | D13 | D12 | D11 | D10 | D9 D8 | D7 | D6 |  | D5 | D4 | D3 | D2 | D1 D0 | Hex | Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| en_lvds_term | enables internal termination for LvDs buffers | '0' termination disabled | X |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| term_lclk <2:0> | Programmable termination for LCLKn and LCLKP buffers | '000' termination disabled | 1 |  |  |  |  |  |  |  |  |  |  |  | X | X | X | 0x12 |
| term_fclk<2:0> | Programmable termination for FCLKn and FCLKP buffers | '000' termination disabled | 1 |  |  |  |  |  |  | X | X |  | X |  |  |  |  |  |
| term_dat <2:0> | Programmable termination for output data buffers | '000' termination disabled | 1 |  |  |  | X | X | X |  |  |  |  |  |  |  |  |  |

the off-chip load on the LvDs buffers may represent a characteristic impedance that is not perfectly matched with the PCB traces. this may result in reflections back to the LvDs outputs and loss of signal integrity. this effect can be mitigated by enabling an internal termination between the positive and negative outputs of each LvDs buffer. Internal termination mode can be selected by setting the en\_lvds\_term bit to '1'. once this bit is set, the internal termination values for the bit clock, frame clock, and data buffers can be independently programmed using sets of three bits. table 15 shows how the internal termination of the LvDs buffers are programmed. the values are typical values and can vary by up to ±20% from device to device and across temperature.

v00.0414

<!-- image -->

v00.0414

<!-- image -->

## 0x0F, 0x52 - Power Mode Control

| Name | Description | Default | D15 | D14 D13 | D12 | D11 | D10 | D9 | D8 | D7 D6 |  | D5 | D4 | D3 | D2 | D1 | D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| sleep4_ch<4:1> | Channel-specific sleep mode for a Quad Channel setup | '0000' Inactive |  |  |  |  |  |  |  |  |  |  |  | X | X | X | X |  |
| sleep2_ch<2:1> | Channel-specific sleep mode for a Dual Channel setup | '00' Inactive |  |  |  |  |  |  |  |  | X | X |  |  |  |  |  |  |
| sleep | Go to sleep-mode | '0' - Inactive |  |  |  |  |  |  | X |  |  |  |  |  |  |  |  | 0x0F |
| pd | Go to power-down | '0' - Inactive |  |  |  |  |  | X |  |  |  |  |  |  |  |  |  |  |
| pd_pin_cfg <1:0> | Configures the PD pin function | '00' - PD pin invokes power-down mode |  |  |  | X | X |  |  |  |  |  |  |  |  |  |  |  |
| lvds_pd_mode | Controls LvDs power down mode | '0' - High z-mode |  |  |  |  |  |  |  |  |  |  |  |  |  |  | X | 0x52 |

the HMCAD1513 device has several modes for power management, from sleep modes with short start up time to full power down with extremely low power dissipation. there are two sleep modes, both with the LvDs clocks (FCLK, LCLK) running, such that the synchronization with the receiver is maintained. the first is a light sleep mode ( sleep*\_ ch ) with short start up time, and the second a deep sleep mode (sleep) with the same start up time as full power down.

setting sleep4\_ch&lt;n&gt; = '1' sets channel &lt; n &gt; in a Quad Channel setup in sleep mode. setting sleep2\_ch&lt;n&gt; = '1' sets channel &lt;n&gt; in a Dual Channel setup in sleep mode. this is a light sleep mode with short start up time.

setting sleep = '1', puts all channels to sleep, but keeps FCLK and LCLK running to maintain LvDs synchronization. the start up time is the same as for complete power down. Power consumption is significantly lower than for setting all channels to sleep by using the sleep*\_ch register.

setting pd = '1' completely powers down the chip, including the band-gap reference circuit. start-up time from this mode is significantly longer than from the sleep*\_ch mode. the synchronization with the LvDs receiver is lost since LCLK and FCLK outputs are put in high-Z mode.

setting pdn\_pin\_cfg&lt;1:0&gt; = 'x1' configures the circuit to enter sleep channel mode (all channels off) when the PD pin is set high. this is equal to setting all channels to sleep by using sleep*\_ch . the channels can not be powered down separately using the PD pin. setting pdn\_pin\_cfg&lt;1:0&gt; = '10' configures the circuit to enter (deep) sleep mode when the PD pin is set high (equal to setting sleep = '1'). When pdn\_pin\_cfg &lt;1:0&gt; = '00', which is the default, the circuit enters the power down mode when the PD pin is set high.

## Table 16. PD Pin Function

| pdn_pin_cfg<1:0> | effect when setting PD pin high |
| - | - |
| 00 (default) | invoke power down |
| 01 or 11 | invoke light sleep mode, like sleepx_ch = '1111' |
| 10 | invoke sleep mode, like sleep = '1' |

the lvds\_pd\_mode register configures whether the LvDs data output drivers are powered down or kept alive in sleep and sleep channel modes. LCLK and FCLK drivers are not affected by this register, and are always on in sleep and sleep channel modes. If lvds\_pd\_mode is set low (default), the LvDs output is put in high Z mode, and the driver is completely powered down. If lvds\_pd\_mode is set high, the LvDs output is set to constant 0, and the driver is still on during sleep and sleep channel modes.

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

<!-- image -->

<!-- image -->

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

## 0x33, 0x2A, 0x2B, 0x34-0x37 - Programmable Gain

| Name | Description | Default | D15 | D14 | D13 | D12 |  | D11 | D10 | D9 | D8 | D7 | D6 | D5 D4 | D3 | D2 | D1 D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| cgain_cfg | Configures the coarse gain setting | '1' - x-gain enabled |  |  |  |  |  |  |  |  |  |  |  |  |  |  | X | 0x33 |
| fine_gain_en | enable use of fine gain | '0' - Disabled |  |  |  |  |  |  |  |  |  |  |  |  |  | X |  |  |
| cgain4_ch1 <3:0> | Programmable coarse gain channel 1 in a Quad Channel setup | '0000' 1x gain |  |  |  |  |  |  |  |  |  |  |  | X | X | X | X |  |
| cgain4_ch2 <3:0> | Programmable coarse gain channel 2 in a Quad Channel setup | '0000' 1x gain |  |  |  |  |  |  |  |  | X | X | X | X |  |  |  | 0x2A |
| cgain4_ch3 <3:0> | Programmable coarse gain channel 3 in a Quad Channel setup | '0000' 1x gain |  |  |  |  | X | X | X | X |  |  |  |  |  |  |  |  |
| cgain4_ch4 <3:0> | Programmable coarse gain channel 4 in a Quad Channel setup | '0000' 1x gain | X | X | X | X |  |  |  |  |  |  |  |  |  |  |  |  |
| cgain2_ch1 <3:0> | Programmable coarse gain channel 1 in a Dual Channel setup | '0000' 1x gain |  |  |  |  |  |  |  |  |  |  |  | X | X | X | X |  |
| cgain2_ch2 <3:0> | Programmable coarse gain channel 2 in a Dual Channel setup. | '0000' 1x gain |  |  |  |  |  |  |  |  | X | X | X | X |  |  |  | 0x2B |
| fgain_branch1<6:0> | Programmable fine gain for branch1 | '000 0000' 0dB gain |  |  |  |  |  |  |  |  |  | X | X | X X | X | X | X |  |
| fgain_branch2<6:0> | Programmable fine gain for branch 2 | '000 0000' 0dB gain |  | X | X | X |  | X | X X | X |  |  |  |  |  |  |  | 0x34 |
| fgain_branch3<6:0> | Programmable fine gain for branch 3 | '000 0000' 0dB gain |  |  |  |  |  |  |  |  |  | X | X X | X | X | X | X | 0x35 |
| fgain_branch4<6:0> | Programmable fine gain for branch 4 | '000 0000' 0dB gain |  | X | X | X |  | X | X X | X |  |  |  |  |  |  |  |  |
| fgain_branch5<6:0> | Programmable fine gain for branch 5 | '000 0000' 0dB gain |  |  |  |  |  |  |  |  |  | X | X X | X | X | X | X |  |
| fgain_branch6<6:0> | Programmable fine gain for branch 6 | '000 0000' 0dB gain |  | X | X | X | X |  | X X | X |  |  |  |  |  |  |  | 0x36 |
| fgain_branch7<6:0> | Programmable fine gain for branch 7 | '000 0000' 0dB gain |  |  |  |  |  |  |  |  |  | X | X | X | X X | X | X |  |
| fgain_branch8<6:0> | Programmable fine gain for branch 8 | '000 0000' 0dB gain |  | X | X | X |  | X | X X | X |  |  |  |  |  |  |  | 0x37 |

the device includes a digital programmable gain in addition to the Full-scale control. the programmable gain of each channel can be individually set using a four bit code, indicated as cgain*&lt;3:0&gt; . the gain is configured by the register cgain\_cfg : when cgain\_cfg equals '0' a gain in dB steps is enabled as defined in table 17, otherwise if cgain\_cfg equals '1' the gain is defined by table 18. there will be no missing codes for gain settings of 32x (30dB) or lower, due to higher than 8 bit resolution internally.

Table 17. Gain setting - dB Step

| cgain_cfg | cgain*<3:0> | Implemented Gain (dB) |
| - | - | - |
| 0 | 0000 | 0 |
| 0 | 0001 | 1 |
| 0 | 0010 | 2 |
| 0 | 0011 | 3 |
| 0 | 0100 | 4 |
| 0 | 0101 | 5 |
| 0 | 0110 | 6 |
| 0 | 0111 | 7 |
| 0 | 1000 | 8 |
| 0 | 1001 | 9 |
| 0 | 1010 | 10 |
| 0 | 1011 | 11 |
| 0 | 1100 | 12 |
| 0 | 1101 | not used |
| 0 | 1110 | not used |
| 0 | 1111 | not used |

Table 18. Gain Setting - x Step

| cgain_cfg | cgain*<3:0> | Implemented Gain Factor (x) |
| - | - | - |
| 1 | 0000 | 1 |
| 1 | 0001 | 1.25 |
| 1 | 0010 | 2 |
| 1 | 0011 | 2.5 |
| 1 | 0100 | 4 |
| 1 | 0101 | 5 |
| 1 | 0110 | 8 |
| 1 | 0111 | 10 |
| 1 | 1000 | 12.5 |
| 1 | 1001 | 16 |
| 1 | 1010 | 20 |
| 1 | 1011 | 25 |
| 1 | 1100 | 32 |
| 1 | 1101 | 50 |
| 1 | 1110 | not used |
| 1 | 1111 | not used |

For price, delivery and to place orders: Hittite Microwave Corporation, 2 elizabeth Drive, Chelmsford, MA 01824 Phone: +1 978-250-3343     Fax: +1 978-250-3373     order on-line at www.hittite.com Application support:   adcsupport@hittite.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  Inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at www.an alog.com Application support: Phone: 1-800-AnALoG-D

v00.0414

<!-- image -->

<!-- image -->

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

there is a digital fine gain implemented for each ADC to adjust the fine gain errors between the ADCs. the gain is controlled by fgain\_branch* as defined in table 19. there will be no missing codes when using digital fine gain, due to higher resolution internally.

to enable the fine gain function the register bit fi ne\_gain\_en has to be activated, set to '1'.

see also section 'Interleaving effects and sampling order' on page 33.

Table 19. Fine Gain Setting

| fgain_branchx<6:0> | fgain_branchx<6:0> | fgain_branchx<6:0> | fgain_branchx<6:0> | fgain_branchx<6:0> | fgain_branchx<6:0> | fgain_branchx<6:0> | Arithmetic Function | Implemented Gain (x) | Gain (dB) |
| - | - | - | - | - | - | - | - | - | - |
| 0 | 1 | 1 | 1 | 1 | 1 | 1 | oUt = (1 + 2 -8 + 2 -9 + 2- 10 + 2 -11 + 2 -12 + 2 -13 ) * In | 1.0077 | 0.0665 |
| 0 | 1 | 1 | 1 | 1 | 1 | 0 | oUt = (1 + 2 -8 + 2 -9 + 2 -10 + 2 -11 + 2 -12 ) * In | 1.0076 | 0.0655 |
| 0 | 1 | 1 | 1 | 1 | 0 | 1 | oUt = (1 + 2 -8 + 2 -9 + 2 -10 + 2 -11 + 2 -13 ) * In | 1.0074 | 0.0644 |
| 0 | 1 | 1 | 1 | 1 | 0 | 0 | oUt = (1 + 2 -8 + 2 -9 + 2 -10 + 2 -11 ) * In | 1.0073 | 0.0634 |
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | oUt = (1 + 2 -12 + 2 -13 ) * In | 1.0004 | 0.0031 |
| 0 | 0 | 0 | 0 | 0 | 1 | 0 | oUt = (1 + 2 -12 ) * In | 1.0002 | 0.0021 |
| 0 | 0 | 0 | 0 | 0 | 0 | 1 | oUt = (1 + 2 -13 ) * In | 1.0001 | 0.001 |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | oUt = In | 1.0000 | 0.0000 |
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | oUt = In | 1.0000 | 0.0000 |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | oUt = (1 - 2 -13 ) * In | 0.9999 | -0.0011 |
| 1 | 1 | 1 | 1 | 1 | 0 | 1 | oUt = (1 - 2 -12 ) * In | 0.9998 | -0.0021 |
| 1 | 1 | 1 | 1 | 1 | 0 | 0 | oUt = (1 - 2 -12 - 2 -13 ) * In | 0.9996 | -0.0032 |
| 1 | 0 | 0 | 0 | 0 | 1 | 1 | oUt = (1 - 2 -8 - 2 -9 - 2 -10 - 2 -11 ) * In | 0.9927 | -0.0639 |
| 1 | 0 | 0 | 0 | 0 | 1 | 0 | oUt = (1 - 2 -8 - 2 -9 - 2 -10 - 2 -11 - 2 -13 ) * In | 0.9926 | -0.0649 |
| 1 | 0 | 0 | 0 | 0 | 0 | 1 | oUt = (1 - 2 -8 - 2 -9 - 2 -10 - 2 -11 - 2 -12 ) * In | 0.9924 | -0.0660 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | oUt = (1 - 2 -8 - 2 -9 - 2 -10 - 2 -11 - 2 -12 - 2 -13 ) * In | 0.9923 | -0.0670 |

## 0x24 - Analog Input Invert

| Name | Description | Default | D15 | D14 | D13 | D12 | D11 D10 | D9 | D8 | D7 | D6 | D5 D4 | D3 D2 | D1 D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| invert4_ch <3:0> | Channel specific swapping of the analog input signal for a Quad Channel setup | '0000' - IPx is positive input |  |  |  |  |  |  |  |  |  |  | X X | X X | 0x24 |
| invert2_ch <1:0> | Channel specific swapping of the analog input signal for a Dual Channel setup | '00' - IPx is positive input |  |  |  |  |  |  |  |  | X | X |  |  |  |

the IPx pin represents the positive analog input pin, and Inx represents the negative (complementary) input. setting the bits marked invertx\_ch&lt;n&gt; (individual control for each channel) causes the inputs to be swapped. Inx would then represent the positive input, and IPx the negative input.

v00.0414

<!-- image -->

<!-- image -->

## 0x25 to 0x27, 0x45 - LVDS Test Patterns

| Name | Description | Default | D15 |  | D14 | D13 | D12 D11 | D10 | D9 | D8 | D7 D6 | D5 D4 | D3 | D2 | D1 | D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| en_ramp | enables a repeating full-scale ramp pattern on the outputs | '000' Inactive |  |  |  |  |  |  |  |  | X | 0 0 |  |  |  |  |  |
| dual_custom_pat | enable the mode wherein the output toggles between two defined codes | '000' Inactive |  |  |  |  |  |  |  |  | 0 | X 0 |  |  |  |  | 0x25 |
| single_custom_pat | enables the mode wherein the output is a constant specified code | '000' Inactive |  |  |  |  |  |  |  |  | 0 | 0 X |  |  |  |  |  |
| bits_custom1 <7:0> | Bits for the single custom pattern and for the first code of the dual custom pattern. <0> is the LsB | 0x00 | X |  | X | X X | X | X | X | X |  |  |  |  |  |  | 0x26 |
| bits_custom2 <7:0> | Bits for the second code of the dual custom pattern | 0x00 |  | X | X | X X | X | X | X | X |  |  |  |  |  |  | 0x27 |
| pat_deskew | enable deskew pattern mode | '00' - Inactive |  |  |  |  |  |  |  |  |  |  |  |  | 0 | X | 0x45 |
| pat_sync | enable sync pattern mode | '00' - Inactive |  |  |  |  |  |  |  |  |  |  |  |  | X | 0 |  |

to ease the LvDs synchronization setup of HMCAD1513, several test patterns can be set up on the outputs. normal ADC data are replaced by the test pattern in these modes:

setting en\_ramp to '1' sets up a repeating full-scale ramp pattern on all data outputs. the ramp starts at code zero and is increased 1 LsB every clock cycle, see Figure 12. It returns to zero code and starts the ramp again after reaching the full-scale code.

A constant value can be set up on the outputs by setting single\_custom\_pat to '1', and programming the desired value in bits\_custom1&lt;7:0&gt;. In this mode, bits\_custom1&lt;7:0&gt; replaces the ADC data at the output, and is controlled by LsB-first and MsB-first modes ( msb\_first in register 0x46) in the same way as normal ADC data are.

the device may also be set up to alternate between two codes by programming dual\_custom\_pat to '1'. the two codes are the contents of bits\_custom1&lt;7:0&gt; and bits\_custom2&lt;7:0&gt; , see Figure 13.

two preset patterns can also be selected:

en\_ramp  = 1

Deskew pattern : set using pat\_deskew , this mode replaces the ADC output with a pattern consisting of alternating zeros and ones - MsB will be a zero. FCLKP

FCLKN

Sync pattern :  set using pat\_sync , the normal ADC word is in this mode replaced by a fixed synchronization pattern where the output word is split in two and the upper part of the word is ones and the lower part is zeros. Dx1A N N + 1 Dx1B N N + 1

Dx2A

Dx2B

note: only one of the above patterns should be selected at the same time.

Dx4B

dual\_custom\_pat = 1

Figure 13. LVDS test pattern dual\_custom\_pat (two subsequent FCLK frames)

<!-- image -->

en\_ramp  = 1

Figure 12. LVDS test pattern en\_ramp (two subsequent FCLK frames) dual\_custom\_pat = 1

<!-- image -->

FCLKP

FCLKN

DxnA

DxnB

bits\_custom1

bits\_custom2

v00.0414

bits\_custom2

bits\_custom1

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

N

N + 1

<!-- image -->

<!-- image -->

## Theory of Operation

HMCAD1513 is a multi Mode high-speed, CMos ADC, consisting of eight ADC branches, configured in different channel modes, using interleaving to achieve high speed sampling. For all practical purposes, the device can be considered to contain four ADCs. Fine gain is adjusted for each of the eight branches separately.

HMCAD1513  utilizes  a  LvDs  output,  described  in 'register  Description  -  LvDs  output  Configuration and Control'. the clocks needed (FCLK, LCLK) for the LvDs interface are generated by an internal PLL.

the  HMCAD1513  operates  from  one  clock  input, which can be differential or single ended. the sampling clocks for each of the four channels are generated  from  the  clock  input  using  a  carefully  matched clock  buffer  tree.  Internal  clock  dividers  are  utilized to con  trol the clock for each ADC during interleaving. the clock tree is controlled by the Mode of operations.

HMCAD1513  uses  internally  generated  references. the differential reference value is 1.0 v. this results in a differential input of -1.0 v to correspond to the zero code of the ADC, and a differential input of +1.0 v to cor  respond to the full-scale code (code 255).

the ADC employs a Pipeline converter architecture. each Pipeline stage feeds its output data into the digital error correction logic, ensuring excellent differential linearity and no missing codes.

HMCAD1513 operates from two sets of supplies and grounds. the analog supply and ground set is identified as AvDD and Avss, while the digital set is identified by DvDD and Dvss. Avss and Dvss are electrically  connected on-chip. Avss and Dvss are internally connected.

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

## Interleaving Effects and Sampling Order

Interleaving ADCs will generate interleaving artifacts caused by gain, offset and timing mismatch between the  ADC  branches.  the  design  of  HMCAD1513  has been  optimized  to  minimize  these  effects.  It  is  not possible,  though,  to  eliminate  mismatch  completely, such  that  additional  compensation  may  be  needed, especially when using high digital gain settings. the internal digital fine gain control may be used to compensate for gain errors between the ADC branches. Due to the optimization  of  HMCAD1513  there  is  not a one-to-one correspondence between the sampling order, LvDs output order and the branch number. table 20 and 24 give an overview of the corresponding branches, LvDs outputs and sampling order for the different high speed modes.

## Table 20. Quad Channel Mode

| Channel # | Sampling Order | LVDS Output | Fine Gain Branch |
| - | - | - | - |
| 1 | 1 | D1A | 1 |
| 1 | 2 | D1B | 2 |
| 2 | 1 | D2A | 3 |
| 2 | 2 | D2B | 4 |
| 3 | 1 | D3A | 5 |
| 3 | 2 | D3B | 6 |
| 4 | 1 | D4A | 7 |
| 4 | 2 | D4B | 8 |

## Table 21. Dual Channel Mode

| Channel # | Sampling Order | LVDS Output | Fine Gain Branch |
| - | - | - | - |
| 1 | 1 | D1A | 1 |
| 1 | 2 | D1B | 3 |
| 1 | 3 | D2A | 2 |
| 1 | 4 | D2B | 4 |
| 2 | 1 | D3A | 5 |
| 2 | 2 | D3B | 7 |
| 2 | 3 | D4A | 6 |
| 2 | 4 | D4B | 8 |

IN

C1

<!-- image -->

<!-- image -->

## Recommended Usage

## Analog Input

the analog input to HMCAD1513 ADC is a switched capacitor sample-and-hold amplifier optimized for differential operation.

operation at common mode voltages at mid supply is recommended even if  performance  will  be  good  for the ranges specified. the vCM pin provides a voltage suitable as common mode voltage reference. the internal buffer for the vCM voltage can be switched off, and driving capabilities can be changed programming the ext\_vcm\_bc&lt;1:0&gt; register.

<!-- image -->

IN

Figure 14. Input configuration

Figure 14 shows a simplified drawing of the input network.  the  signal  source  must  have  sufficiently  low output impedance to charge the sampling capacitors within one clock cycle. R2 C2 C3 R1 VCM Cin Rin ADC

In Dual channel mode, Input 1 and 4 should be used for full Crosstalk performance. If input 2 or 3 is utilized in Dual channel mode, please refer to Quad Channel Crosstalk. C2 R2 R1

## DC-Coupling

For DC coupling the common mode input voltage from the ADC driver must match the vCM,In specification given  in  the  electrical  specifications  on  page  4.  Preferably, the ADC common mode output voltage (vCM pin) should be used as reference to set the common mode input voltage. the input amplifier (e.g. HMC1023LP5e) could be inside a companion chip or it could be a dedicated amplifier.

For ADC drivers not optimized to drive the 0.9 v vCM in the ADC from a common ground, vCM alignment with ADC can be achieved by using a negative voltage for vss in the ADC driver.

Figure  15  shows  a  recommended  configuration  for DC-coupling. note that the common mode input voltage must be controlled according to specified values.

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

Preferably, the vCM output should be used as reference to set the common mode voltage.

Figure 15. DC coupled input

<!-- image -->

An rC shunt to ground (r3 and C3) is inserted to optimize the direct sampling input of the ADC. For wide band applications the recommended values are 20 Ω for r3 and 10 pF for C3. For applications optimized for frequencies lower than 150 MHz, C3 can be increased to reduce the ADC driver noise bandwidth.

A  series  resistor,  r2  is  inserted  to  ensure  the  pass band flatness for the ADC input. the recommended value for r2 is 10 Ω. the value for r2 depends on the distance between ADC driver and ADC. For wide band applications it is highly recommended to minimize the distance between the ADC driver and the ADC input pins, and to keep the value of r2 low.

the ADC vCM output voltage is decoupled to ground through C4. the recommended value for C4 is 10 nF per channel.

## AC-Coupling

Figure 16. Transformer coupled input

<!-- image -->

A balun configuration is recommended for high performance AC-coupled input networks. Figure 16 shows a recommended configuration utilizing this configuration. the balun termination resistors (r1) define the impedance of the input network. the recommendations for r2, r3, C3 and C4 are as for DC coupling.

Make sure that a transformer with sufficient linearity is selected, and that the bandwidth of the transformer is appropriate.  It  is  important  to  minimize  second  order distortion. this type of transformer coupled input is the preferred configuration to optimize signal to noise ratio. A  differential  amplifier  or  differential variable  Gain Amplifier may result in higher linearity since they most often are less dependent on a pure resistive load. Magnetic coupling between the transformers and PCB traces may impact channel crosstalk, and must hence be taken into account during PCB layout.

<!-- image -->

<!-- image -->

Due  to  the  switched  nature  of  the  ADC  input  stage, there will be some kick-back going from the ADC input and back into the driver. If these kick-backs are not terminated properly at the source side, they are reflected and will add to the input signal at the ADC input. this could reduce the ADC performance. to avoid this effect,  the  source  must  effectively  terminate  the  ADC kick-backs,  or  the  traveling  distance  should  be  very short.

Differential amplifiers are often suited to terminate the kick-back efficiently. It is of utmost importance that the amplifier is placed close to the ADC input to minimize any transmission line effects on the trace from the amplifier  to  the  ADC  input.  the  bandwidth  in  this  node should  also  be  maximized  to  allow  the  kick-back  to settle within the available time.

In  Figure  16  the  ADC  common  mode  setup  for  ACCoupling is shown. By connecting the termination resistors (r1) to the ADC vCM output, the ADC Common mode voltage will be set up correctly given an AC-coupling capacitor (C1) to control the lower passband frequency.

the value of C1 must be defined based on the requirement to the high-pass cut-off frequency.

note that start Up time from sleep Mode and Power Down Mode will be affected by this filter as the time required to charge the series capacitors is dependent on the filter cut-off frequency.

## Clock Input and Jitter Considerations

typically high-speed ADCs use both clock edges to generate internal timing signals. In HMCAD1513 only the rising edge of the clock is used.

the  input  clock  can  be  supplied  in  a  variety  of  formats. the clock pins are AC-coupled internally, hence a  wide  common  mode  voltage  range  is  accepted. Differential clock sources such as LvDs, LvPeCL or differential sine wave can be utilized. LvDs/LvPeCL clock  signals  must  be  appropriately  terminated  as

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

close to the ADC clock pins as possible. For CMos inputs, the CLKn pin should be connected to ground, and the CMos clock signal should be connected to CLKP. CMos input clock is not recommended above 200 MHz clock frequency. For differential sine wave clock input the amplitude must be at least ±0.8 vpp. no  additional  configuration  is  needed  to  set  up  the clock source format.

the  quality  of  the  input  clock  is  important  for  highspeed ADCs. the contribution to snr from clock jitter with a full scale signal at a given frequency is shown in equation 1.

<!-- formula-not-decoded -->

where fIN is the signal frequency, and Tjrms is the rootmean-square (rms) ADC aperture jitter measured in seconds. the rms jitter is the total of all jitter sources including the clock generation circuitry, clock distribution and internal ADC circuitry.

For applications where jitter may limit the obtainable performance,  it  is  of  utmost  importance  to  limit  the clock jitter. this can be obtained by using precise and stable  clock  references  (e.g.  Hittite  PLL/vCo  solutions, such as HMC1035LP6Ge) and make sure the clock  distribution  is  well  controlled.  It  might  be  advantageous to use analog power and ground planes to ensure low noise on the supplies to all circuitry in the  clock  distribution.  It  is  of  utmost  importance  to avoid crosstalk between the ADC output bits and the clock  and  between  the  analog  input  signal  and  the clock since such crosstalk often results in harmonic distortion.

the jitter performance is improved with reduced rise and fall times of the input clock. Hence, optimum jitter performance is obtained with LvDs or LvPeCL clock with fast edges. CMos and sine wave clock inputs will result in slightly degraded jitter performance.

If  the  clock  is  generated  by  other  circuitry,  it  should be re-timed with a low jitter master clock as the last operation before it is applied to the ADC clock input.

## Using PLL/VCO as Clock Source

When the direct ADC clock generation is not available, a high performance PLL/vCo should be utilized to generate a low jitter master clock. this should be applied to the ADC either directly or through a fan out buffer.

the recommended  PLL/vCo  for HMCAD1513  is HMC1035LP6Ge. the recommended fan out buffer is HMC987LP5e.

For price, delivery and to place orders: Hittite Microwave Corporation, 2 elizabeth Drive, Chelmsford, MA 01824 Phone: +1 978-250-3343     Fax: +1 978-250-3373     order on-line at www.hittite.com Application support:   adcsupport@hittite.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  Inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at www.an alog.com Application support: Phone: 1-800-AnALoG-D

v00.0414

<!-- image -->

<!-- image -->

## Definition of Terms

Aperture  delay  (tAD) the  delay  difference  between Analog and Clock inputs to sampling.

<!-- formula-not-decoded -->

Tsd delay from Clock input to sampling, and Tid delay from Analog input to sampling.

Aperture jitter (tjrms) the sample-to-sample variation in Aperture delay.

Cross Talk (Xtlk) Crosstalk is the signal coupling between the ADC channels, and is measured by applying full scale signals to both an adjacent channel and to the channel of interest. the crosstalk is the ratio of power in between the signal applied to the adjacent channel and the signal power at the channel of interest that origin from the adjacent channel.

Decibel - carrier (dBc) A unit where the parameter is measured by comparing to the applied fundamental (or carrier) power in the given test.

Decibel - Full Scale (dBFS) A unit where the parameter is measured by comparing to the theoretical maximum fundamental power based on Full scale range.

Differential Non-Linearity (DNL) the DnL is the deviation from the ideal voltage that causes a change of one single code (1 LsB). the DnL plot is a diagram showing this deviation for all the codes in the ADC. the DnL parameter is the worst case value on this diagram.

Effective Number of Bits (ENOB) Measures the  converter performance in terms of number of bit resolution, based on a perfect ADC with quantization noise. enoB = (snDr - 1.76)/6.02.

Full  Power  Bandwidth  (FPBW) the  analog  input frequency where the power of the fundamental is reduced by 3 dB compared to the low-frequency value.

## Document Changes

| Version | Comment |
| - | - |
| v00.0414 | Initial release |

v00.0414

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS

Full Scale Range (FSR) the voltage difference at the analog input of the ADC between the voltage that will generate the maximum digital output code ,  and  the voltage that will generate the minimum digital output code .

When referring to deviation in Full scale range this means that the analog voltages giving max/min output code are different from the theoretical values. A Full scale range fundamental is a sine wave where the lowest value gives minimum output code and the highest value gives maximum output code.

Noise Power Bandwidth (NoiseBW) the analog input frequency where the power of the fundamental is reduced by 3 dB compared to the low-frequency value.

Gain error (Gabs) the deviation from ideal Full scale range. this parameter is independent from Grel.

Gain flatness the input frequency range where the Gain variation is within the specified number of dB.

Gain  matching  (Grel) the  mismatch  in  Full  scale range between the ADC channels. this parameter is independent from Gabs.

Integral Non-Linearity (INL) the InL is the deviation of the ADC transfer function from an ideal straight line. the InL plot is this deviation generated with the best fit method for the ADC Full scale range. the InL parameter is the worst case value on this line.

Signal to Noise Ratio (SNR) the ratio of the power of the fundamental to the power of the noise measured in dB. snr excludes DC, harmonics and interleaving spurs.

Signal to Noise and Distortion Ratio (SNDR) the ratio of the power of the fundamental to the power of the noise and distortion measured in dB. snDr excludes DC.

Spurious Free Dynamic Range (SFDR) the ratio of the power of the fundamental to the power of the highest harmonic or spurious component.

<!-- image -->

<!-- image -->

## Outline Drawing

<!-- image -->

## notes:

1.  LeADFrAMe MAterIAL: CoPPer ALLoY
2.  DIMensIons Are In InCHes [MILLIMeters].
3.  LeAD sPACInG toLerAnCe Is non-CUMULAtIve
4.  PAD BUrr LenGtH sHALL Be 0.15mm MAXIMUM. PAD BUrr HeIGHt sHALL Be 0.05mm MAXIMUM.
5.  PACKAGe WArP sHALL not eXCeeD 0.05mm.
6.  ALL GroUnD LeADs AnD GroUnD PADDLe MUst Be soLDereD to PCB rF GroUnD.
7.  reFer to HIttIte APPLICAtIon note For sUGGesteD PCB LAnD PAttern.

Table 22. 7x7 mm QFN 48 Pin (LP7) Dimensions

| Symbol | Millimeter | Millimeter | Millimeter | Inch | Inch | Inch |
| - | - | - | - | - | - | - |
| Symbol | Min | Typ | Max | Min | Typ | Max |
| A | 0.8 | 0.9 | 1 | 0.031 | 0.035 | 0.039 |
| A1 | 0 | 0.02 | 0.05 | 0 | 0.001 | 0.002 |
| A2 |  | 0.2 |  |  | 0.008 |  |
| b | 0.19 | 0.25 | 0.31 | 0.007 | 0.01 | 0.012 |
| D, D1 | 6.9 | 7 | 7.1 | 0.272 | 0.276 | 0.280 |
| D2 | 5.15 | 5.3 | 5.41 | 0.203 | 0.209 | 0.213 |
| L |  | 0.4 |  |  | 0.016 |  |
| e | 0.44 | 0.50 | 0.46 | 0.017 | 0.020 | 0.022 |
| F | 0.20 |  |  | 0.008 |  |  |

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL [1] | Package Marking [2] |
| - | - | - | - | - |
| HMCAD1513 | roHs-compliant Low stress Injection Molded Plastic | 100% matte sn | Level 2A | HAD1513 XXXXX |

[1] MsL, Peak temp: the moisture sensitivity level rating classified according to the JeDeC industry standard and to peak solder temperature. [2] Lot number XXXXX

v00.0414

## HMCAD1513

## 8-BIT A-TO-D CONVERTER (ADC) DUAL 500 MSPS / QUAD 250 MSPS