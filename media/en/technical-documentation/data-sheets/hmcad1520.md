<!-- lastmod 2015-10-26 -->
<!-- image -->

<!-- image -->

## Features

- High speed Modes (12-bit / 8-bit)
- 8-bit Modes Described in HMCAD1511 and HMCAD1510
- ·
- Precision Mode (14-bit) Four channels up to 105 MsPs snr: 74 dB, sFDr: 83 dB @ 70 MHz snr: 72.5 dB, sFDr: 78 dB @ 140 MHz
- Integrated Cross Point switches with instantaneous switching
- Internal low jitter programmable Clock Divider
- Ultra Low Power Dissipation 490 mW including I/o at 12-bit 640 MsPs
- 0.5 µs start-up time from sleep, 15 µs from Power Down
- Internal reference circuitry with no external components required
- Coarse and fine gain control

Quad Channel Mode: F smax = 160 / 250 MsPs

Dual Channel Mode:  F

smax = 320 / 500 MsPs

single Channel Mode: F

smax = 640 / 1000 MsPs

snr: 70 dB, sFDr: 60/75 dB [1] (12-bit 1ch Mode)

v04.1015

## HMCAD1520

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

- Digital fine gain adjustment for each ADC
- Internal offset correction
- 1.8 v supply voltage
- 1.7 - 3.6 v CMos logic on control interface pins
- serial LvDs output 12, 14, 16 and Dual 8-bit modes available
- 7 x 7 mm 48 QFn Package

[1] Including/excluding Interleaving spurs

## typical Applications

- Precision oscilloscopes
- spectrum Analyzers
- Diversity receivers
- Hi-end Ultrasound
- Communication testing
- non Destructive testing

## pin compatible parts

HMCAD1520  is  pin  compatible  and  can  be  configured  to  operate  as  HMCAD1511  and  HMCAD1510, with  functionality  and  performance  as  described  in HMCAD1511 and HMCAD1510 datasheets.

## Functional diagram

<!-- image -->

<!-- image -->

<!-- image -->

## general description

the HMCAD1520 is a versatile high performance low power analog-to-digital converter (ADC), with interleaving High speed Modes to increase sampling rate. Integrated Cross Point switches activate the input selected by the user.

In single Channel Mode, one of the four inputs can be selected as valid input to the single ADC channel. In Dual Channel Mode, any two of the four inputs can be selected to each ADC channel. In Quad Channel Mode and Precision Mode, any input can be  assigned to any ADC channel.

An internal, low jitter and programmable clock divider makes it possible to use a single clock source for all operational modes.

the HMCAD1520 is based on a proprietary structure, and employs internal reference circuitry, a serial control interface and a serial LvDs output data. Data and frame synchronization clocks are supplied for data capture at the receiver. Internal digital fine gain can be set separately for each ADC to calibrate for gain errors.

various modes and configuration settings can be applied to the ADC through the serial control interface (sPI). each channel can be powered down independently and output data format can be selected through this interface. A full chip idle mode can be set by a single external pin. register settings determine the exact function of this pin.

HMCAD1520 is designed to interface easily with Field Programmable Gate Arrays (FPGAs) from several vendors.

## electrical Specifications

## dC Specifications

AvDD = DvDD = ovDD = 1.8v, F s = 160 MsPs, Quad Channel 12-bit High speed  Mode, 50% Clock Duty Cycle, -1 dBFs 70 MHz Input signal, 1x / 0 dB Digital Gain (Fine and Coarse), Unless otherwise noted

| Parameter | Description | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| DC accuracy | DC accuracy | DC accuracy | DC accuracy | DC accuracy | DC accuracy |
| no missing codes |  | Guaranteed |  |  |  |
| offset | offset error after internal digital offset correction |  | 1 |  | LsB |
| G abs | Gain error |  |  | ±6 | %Fs |
| G rel | Gain matching between channels. ±3 sigma value at worst case conditions |  | ±0.5 |  | %Fs |
| DnL | Differential non linearity |  | ±0.2 |  | LsB |
| InL | Integral non linearity |  | ±0.6 |  | LsB |
| v CM,out | Common mode voltage output |  | v AvDD /2 |  |  |
| Analog Input | Analog Input |  |  |  |  |
| v CM,in | Analog input common mode voltage | v CM -0.1 |  | v CM +0.2 | v |
| Fsr | Differential input voltage full scale range |  | 2 |  | vpp |
| C in,Q | Differential input capacitance, Quad channel mode |  | 5 |  | pF |
| C in,D | Differential input capacitance, Dual channel mode |  | 7 |  | pF |
| C in,s | Differential input capacitance, single channel mode |  | 11 |  | pF |
| Power Supply | Power Supply |  |  |  |  |
| v AvDD | Analog supply voltage | 1.7 | 1.8 | 2 | v |
| v DvDD | Digital and output driver supply voltage | 1.7 | 1.8 | 2 | v |
| v ovDD | Digital CMos Input supply voltage | 1.7 | 1.8 | 3.6 | v |
| Temperature | Temperature |  |  |  |  |
| t A | operating free-air temperature | -40 |  | 85 | °C |

For price, delivery, and to place orders: Analog Devices, Inc., One Technology Way, P.O. Box 9106, Norwood, MA 02062-9106 Phone: 781-329-4700 · Order online at www.analog.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  Inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at www.an alog.com Application support: Phone: 1-800-AnALoG-D

v04.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

<!-- image -->

## AC Specifications - High Speed Modes

AvDD = DvDD = ovDD = 1.8v, 50% clock duty cycle, -1 dBFs 70 MHz input signal, Gain = 1X, 12-bit output, rsDs output data levels, unless otherwise noted

| Parameter | Description | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| Performance |  |  |  |  |  |
| snr | signal to noise ratio, excluding interleaving spurs |  |  |  |  |
|  | single Channel Mode , F s = 640 MsPs |  | 70 |  | dBFs |
|  | Dual Channel Mode , F s = 320 MsPs |  | 70 |  | dBFs |
|  | Quad Channel Mode , F s = 160 MsPs |  | 70 |  | dBFs |
| sInAD incl | signal to noise and Distortion ratio, including interleaving spurs |  |  |  |  |
|  | single Channel Mode , F s = 640 MsPs |  | 58 |  | dBFs |
|  | Dual Channel Mode , F s = 320 MsPs |  | 58 |  | dBFs |
|  | Quad Channel Mode , F s = 160 MsPs |  | 58 |  | dBFs |
| sInAD excl | signal to noise and Distortion ratio, excluding interleaving spurs |  |  |  |  |
|  | single Channel Mode , F s = 640 MsPs |  | 67 |  | dBFs |
|  | Dual Channel Mode , F s = 320 MsPs |  | 68 |  | dBFs |
|  | Quad Channel Mode , F s = 160 MsPs |  | 68 |  | dBFs |
| sFDr incl | spurious Free Dynamic range, including interleaving spurs |  |  |  |  |
|  | single Channel Mode , F s = 640 MsPs |  | 60 |  | dBc |
|  | Dual Channel Mode , F s = 320 MsPs |  | 60 |  | dBc |
|  | Quad Channel Mode , F s = 160 MsPs |  | 60 |  | dBc |
| sFDr excl | spurious Free Dynamic range, excluding interleaving spurs |  |  |  |  |
|  | single Channel Mode , F s = 640 MsPs |  | 75 |  | dBc |
|  | Dual Channel Mode , F s = 320 MsPs |  | 77 |  | dBc |
|  | Quad Channel Mode , F s = 160 MsPs |  | 78 |  | dBc |
| HD2/3 | Worst of HD2/HD3 |  |  |  |  |
|  | single Channel Mode , F s = 640 MsPs |  | 75 |  | dBc |
|  | Dual Channel Mode , F s = 320 MsPs |  | 77 |  | dBc |
|  | Quad Channel Mode , F s = 160 MsPs |  | 78 |  | dBc |
| enoB | effective number of Bits |  |  |  |  |
|  | single Channel Mode , F s = 640 MsPs |  | 10.8 |  | bits |
|  | Dual Channel Mode , F s = 320 MsPs |  | 11.0 |  | bits |
|  | Quad Channel Mode , F s = 160 MsPs |  | 11.0 |  | bits |
| X tlk,Hs2 | Crosstalk Dual Ch Mode. signal applied to 1 channel (F In0 ). Measurement taken on one channel with full scale at F In1 . F In1 = 71 MHz, F In0 = 70 MHz |  | 70 |  | dBc |
| X tlk,Hs4 | Crosstalk Quad Ch Mode. signal applied to 1 channel (F In0 ). Measurement taken on one channel with full scale at F In1 . F In1 = 71 MHz, F In0 = 70 MHz |  | 70 |  | dBc |
| Power supply | single Ch: F s = 640 MsPs, Dual Ch: F s = 320 MsPs, Quad Ch: F s = 160 MsPs. |  |  |  |  |
| I AvDD | Analog supply Current |  | 190 |  | mA |
| I DvDD | Digital and output driver supply Current |  | 82 |  | mA |
| P AvDD | Analog Power |  | 342 |  | mW |

For price, delivery, and to place orders: Analog Devices, Inc., One Technology Way, P.O. Box 9106, Norwood, MA 02062-9106 Phone: 781-329-4700 · Order online at www.analog.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  Inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at www.an alog.com Application support: Phone: 1-800-AnALoG-D

v04.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

<!-- image -->

## AC Specifications - High Speed Modes

AvDD = DvDD = ovDD = 1.8v, 50% clock duty cycle, -1 dBFs 70 MHz input signal, Gain = 1X, 12-bit output, rsDs output data levels, unless otherwise noted

| Parameter | Description | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| P DvDD | Digital Power |  | 148 |  | mW |
| P tot | total Power Dissipation |  | 490 |  | mW |
| P PD | Power Down Mode Dissipation |  | 15 |  | µW |
| P sLP | Deep sleep Mode Power Dissipation |  | 66 |  | mW |
| P sLPCH | Power Dissipation with all channels in sleep channel mode (Light sleep) |  | 121 |  | mW |
| P sLPCH_sAv | Power Dissipation savings per channel off |  | 92 |  | mW |
| Analog Input | Analog Input | Analog Input | Analog Input | Analog Input | Analog Input |
| FPBW | Full Power Bandwidth |  | 700 |  | MHz |
| Clock Inputs | Clock Inputs | Clock Inputs | Clock Inputs | Clock Inputs | Clock Inputs |
| F smax | Max. Conversion rate in Modes: single / Dual Quad Channel | 640/320 160 |  |  | MsPs |
| F smin | Min. Conversion rate in Modes: single / Dual Quad Channel |  |  | 120/60 30 | MsPs |

## AC Specifications - precision Mode

AvDD = DvDD = ovDD = 1.8v, Fs = 105 MHz, 50% clock duty cycle, -1 dBFs 70 MHz input signal, Gain = 1X, dual 8-bit output, rsDs output data levels, unless otherwise noted

| Parameter | Description | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| Performance | Performance | Performance | Performance | Performance | Performance |
| snr | signal to noise ratio |  |  |  |  |
|  | F s = 80 MsPs |  | 75 |  | dBFs |
|  | F s = 105 MsPs |  | 74 |  | dBFs |
|  | F s = 105 MsPs, F in = 105 MsPs |  | 72.5 |  | dBFs |
| sInAD | signal to noise and Distortion ratio |  |  |  |  |
|  | F s = 80 MsPs |  | 73 |  | dBFs |
|  | F s = 105 MsPs |  | 72.5 |  | dBFs |
|  | F s = 105 MsPs, F in = 105 MsPs |  | 71 |  | dBFs |
| sFDr | spurious Free Dynamic range |  |  |  |  |
|  | F s = 80 MsPs |  | 85 |  | dBc |
|  | F s = 105 MsPs |  | 83 |  | dBc |
|  | F s = 105 MsPs, F in = 105 MsPs |  | 78 |  | dBc |
| HD2 | second order harmonic spur |  |  |  |  |
|  | F s = 80 MsPs |  | 90 |  | dBc |
|  | F s = 105 MsPs |  | 90 |  | dBc |
|  | F s = 105 MsPs, F in = 105 MsPs |  | 80 |  | dBc |
| HD3 | third order harmonic spur |  |  |  |  |

v04.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

v04.1015

<!-- image -->

## AC Specifications - precision Mode

AvDD = DvDD = ovDD = 1.8v, Fs = 105 MHz, 50% clock duty cycle, -1 dBFs 70 MHz input signal, Gain = 1X, dual 8-bit output, rsDs output data levels, unless otherwise noted

| Parameter | Description | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
|  | F s = 80 MsPs |  | 85 |  | dBc |
|  | F s = 105 MsPs |  | 83 |  | dBc |
|  | F s = 105 MsPs, F in = 105 MsPs |  | 78 |  | dBc |
| enoB | effective number of Bits |  |  |  |  |
|  | F s = 80 MsPs |  | 11.8 |  | bits |
|  | F s = 105 MsPs |  | 11.8 |  | bits |
|  | F s = 105 MsPs, F in = 105 MsPs |  | 11.5 |  | bits |
| X tlk | Crosstalk. signal applied to 1 channel (F In0 ). Measurement taken on one channel with full scale at F In1 . F In1 = 71 MHz, F In0 = 70 MHz |  | 70 |  | dBc |
| Power supply | Power supply | Power supply | Power supply | Power supply | Power supply |
| I AvDD | Analog supply Current |  | 229 |  | mA |
| I DvDD | Digital and output driver supply Current |  | 106 |  | mA |
| P AvDD | Analog Power |  | 412 |  | mW |
| P DvDD | Digital Power |  | 191 |  | mW |
| P tot | total Power Dissipation |  | 603 |  | mW |
| P PD | Power Down Mode Dissipation |  | 15 |  | µW |
| P sLP | Deep sleep Mode Power Dissipation |  | 66 |  | mW |
| P sLPCH | Power Dissipation with all channels in sleep channel mode (Light sleep) |  | 131 |  | mW |
| P sLPCH_sAv | Power Dissipation savings per channel off |  | 118 |  | mW |
| Analog Input | Analog Input | Analog Input | Analog Input | Analog Input | Analog Input |
| FPBW | Full Power Bandwidth |  | 700 |  | MHz |
| Clock Inputs | Clock Inputs | Clock Inputs | Clock Inputs | Clock Inputs | Clock Inputs |
| F smax | Max. Conversion rate | 105 |  |  | MsPs |
| F smin | Min. Conversion rate |  |  | 15 | MsPs |

## digital and Switching Specifications

AvDD = DvDD = ovDD = 1.8v, rsDs output data levels, unless otherwise noted.

| Parameter | Description | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| Clock Inputs | Clock Inputs | Clock Inputs | Clock Inputs | Clock Inputs | Clock Inputs |
| DC | Duty Cycle, High speed modes | 40 |  | 60 | %high |
| DC | Duty Cycle, Precision mode | 30 |  | 70 | %high |
| Compliance | LvDs supported up to 700 Mbps | LvPeCL, sine wave, CMos, LvDs | LvPeCL, sine wave, CMos, LvDs | LvPeCL, sine wave, CMos, LvDs |  |
| v CK,sine | Differential input voltage swing, sine wave clock input | 1500 |  |  | mvpp |
| v CK,CMos | voltage input range CMos (CLKn connected to ground) |  | v ovDD |  |  |
| v CM,CK | Input common mode voltage. Keep voltages within ground and voltage of ovDD | 0.3 |  | v ovDD -0.3 | v |
| C CK | Differential Input capacitance |  | 3 |  | pF |
| Logic inputs (CMOS) | Logic inputs (CMOS) | Logic inputs (CMOS) | Logic inputs (CMOS) | Logic inputs (CMOS) | Logic inputs (CMOS) |

For price, delivery, and to place orders: Analog Devices, Inc., One Technology Way, P.O. Box 9106, Norwood, MA 02062-9106 Phone: 781-329-4700 · Order online at www.analog.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  Inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at www.an alog.com Application support: Phone: 1-800-AnALoG-D

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

v04.1015

<!-- image -->

## digital and Switching Specifications

AvDD = DvDD = ovDD = 1.8v, rsDs output data levels, unless otherwise noted.

| Parameter | Description | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| v HI | High Level Input voltage.v ovDD ≥ 3.0v | 2 |  |  | v |
| v HI | High Level Input voltage.v ovDD = 1.7v - 3.0v | 0.8 ·v ovDD |  |  | v |
| v LI | Low Level Input voltage.v ovDD ≥ 3.0v | 0 |  | 0.8 | v |
| v LI | Low Level Input voltage.v ovDD = 1.7v - 3.0v | 0 |  | 0.2 ·v ovDD | v |
| I HI | High Level Input leakage Current |  |  | +/-10 | µA |
| I LI | Low Level Input leakage Current |  |  | +/-10 | µA |
| C I | Input Capacitance |  | 3 |  | pF |
| Data outputs | Data outputs | Data outputs | Data outputs | Data outputs | Data outputs |
| Compliance |  |  | LvDs / rsDs |  |  |
| v oUt | Differential output voltage, LvDs |  | 350 |  | mv |
| v oUt | Differential output voltage, rsDs |  | 150 |  | mv |
| v CM | output common mode voltage |  | 1.2 |  | v |
| output coding | Default/optional | offset Binary/ 2's complement | offset Binary/ 2's complement | offset Binary/ 2's complement | offset Binary/ 2's complement |
| Timing Characteristics | Timing Characteristics | Timing Characteristics | Timing Characteristics | Timing Characteristics | Timing Characteristics |
| t A,Hs | Aperture delay, High speed modes |  | 1.5 |  | ns |
| t A,PM | Aperture delay, Precision mode |  | 1.4 |  | ns |
| t j,Hs | Aperture jitter, all bits set to '1' in jitter_ctrl<7:0>, High speed modes |  | 120 |  | fsrms |
| t j,Hs | Aperture jitter, one bit set to '1' in jitter_ctrl<7:0>, High speed modes |  | 160 |  | fsrms |
| t j,PM | Aperture jitter, all bits set to '1' in jitter_ctrl<7:0>, Precision modes |  | 75 |  | fsrms |
| t j,PM | Aperture jitter, one bit set to '1' in jitter_ctrl<7:0>, Precision modes |  | 130 |  | fsrms |
| t skew | timing skew betweenADC channels, High speed modes |  | 2.5 |  | psrms |
| t sU | start up time from Power Down Mode and Deep sleep Mode to Active Mode in µs. see section 'Clock Frequency' for details. |  | 15 |  | µs |
| t sLPCH | start up time from sleep Channel Mode to Active Mode |  | 0.5 |  | µs |
| t ovr | out of range recovery time |  | 1 |  | clock cycles |
| t LAtPM | Pipeline delay, Precision speed Mode |  | 15 |  | clock cycles |
| t LAtHsMQ | Pipeline delay, Quad High speed Mode |  | 32 |  | clock cycles |
| t LAtHsMD | Pipeline delay, Dual High speed Mode |  | 64 |  | clock cycles |
| t LAtHsMs | Pipeline delay, single High speed Mode |  | 128 |  | clock cycles |
| LVDS OutputTiming Characteristics | LVDS OutputTiming Characteristics | LVDS OutputTiming Characteristics | LVDS OutputTiming Characteristics | LVDS OutputTiming Characteristics | LVDS OutputTiming Characteristics |
| t data | LCLK to data delay time (excluding programmable phase shift) |  | 50 |  | ps |
| t ProP | Clock propagation delay. | 6*t LvDs +2.2 | 7*t LvDs +3.5 | 7*t LvDs +5.0 | ns |
|  | LvDs bit-clock duty-cycle | 45 |  | 55 | %LCLK cycle |
|  | Frame clock cycle-to-cycle jitter |  |  | 2.5 | %LCLK cycle |
| t eDGe | Data rise- and fall time 20% to 80% |  | 0.7 |  | ns |
| t CLKeDGe | Clock rise- and fall time 20% to 80% |  | 0.7 |  | ns |

For price, delivery, and to place orders: Analog Devices, Inc., One Technology Way, P.O. Box 9106, Norwood, MA 02062-9106 Phone: 781-329-4700 · Order online at www.analog.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  Inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at www.an alog.com Application support: Phone: 1-800-AnALoG-D

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

<!-- image -->

## Absolute Maximum ratings

Applying voltages to the pins beyond those specified in table 1 could cause permanent damage to the circuit.

table 1: Maximum voltage ratings

| Pin | Reference pin | Rating |
| - | - | - |
| AvDD | Avss | -0.3v to +2.3v |
| DvDD | Dvss | -0.3v to +2.3v |
| ovDD | Avss | -0.3v to +3.9v |
| Avss / Dvss | Dvss / Avss | -0.3v to +0.3v |
| Analog inputs and outputs | Avss | -0.3v to +2.3v |
| CLKx | Avss | -0.3v to +3.9v |
| LvDs outputs | Dvss | -0.3v to +2.3v |
| Digital inputs | Dvss | -0.3v to +3.9v |

table 2 shows the maximum external temperature ratings.

table 2: Maximum temperature ratings

| operating temperature | -40 to +85 ºC |
| - | - |
| storage temperature | -60 to +150 ºC |
| Maximum Junction temperature | 110 ºC |
| thermal resistance (rth) | 29 ºC/W |
| soldering Profile Qualification | J-stD-020 |
| esD sensivity HBM | Class 1C |
| esD sensivity CDM | Class III |

<!-- image -->

## eLeCtrostAtIC sensItIve DevICe oBserve HAnDLInG PreCAUtIons

stresses  above  those  listed  under  Absolute  Maximum ratings may cause permanent damage to the device. this is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. exposure  to  absolute  maximum  rating  conditions  for extended periods may affect device reliability.

v 04.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

<!-- image -->

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

Figure 1: Pin Diagram

<!-- image -->

table 3: pin descriptions

| Pin name | Description | Pin Number | # of Pins |
| - | - | - | - |
| AvDD | Analog power supply, 1.8v | 1, 36 | 2 |
| Csn | Chip select enable. Active low | 2 | 1 |
| sDAtA | serial data input | 3 | 1 |
| sCLK | serial clock input | 4 | 1 |
| resetn | reset sPI interface. Active low | 5 | 1 |
| PD | Power-down input. Activate after applying power in order to initialize the ADC correctly. Alternatively use the sPI power down feature | 6 | 1 |
| DvDD | Digital and I/o power supply, 1.8v | 7 , 30 | 2 |
| Dvss | Digital ground | 8, 29 | 2 |
| DP1A | LvDs channel 1A, positive output | 9 | 1 |
| Dn1A | LvDs channel 1A, negative output | 10 | 1 |
| DP1B | LvDs channel 1B, positive output | 11 | 1 |
| Dn1B | LvDs channel 1B, negative output | 12 | 1 |
| DP2A | LvDs channel 2A, positive output | 13 | 1 |
| Dn2A | LvDs channel 2A, negative output | 14 | 1 |
| DP2B | LvDs channel 2B, positive output | 15 | 1 |
| Dn2B | LvDs channel 2B, negative output | 16 | 1 |

For price, delivery, and to place orders: Analog Devices, Inc., One Technology Way, P.O. Box 9106, Norwood, MA 02062-9106 Phone: 781-329-4700 · Order online at www.analog.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  Inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at www.an alog.com Application support: Phone: 1-800-AnALoG-D

v04.1015

<!-- image -->

<!-- image -->

table 3: pin descriptions

| Pin name | Description | Pin Number | # of Pins |
| - | - | - | - |
| LCLKP | LvDs bit clock, positive output | 17 | 1 |
| LCLKn | LvDs bit clock, negative output | 18 | 1 |
| FCLKP | LvDs frame clock (1X), positive output | 19 | 1 |
| FCLKn | LvDs frame clock (1X), negative output | 20 | 1 |
| DP3A | LvDs channel 3A, positive output | 21 | 1 |
| Dn3A | LvDs channel 3A, negative output | 22 | 1 |
| DP3B | LvDs channel 3B, positive output | 23 | 1 |
| Dn3B | LvDs channel 3B, negative output | 24 | 1 |
| DP4A | LvDs channel 4A, positive output | 25 | 1 |
| Dn4A | LvDs channel 4A, negative output | 26 | 1 |
| DP4B | LvDs channel 4B, positive output | 27 | 1 |
| Dn4B | LvDs channel 4B, negative output | 28 | 1 |
| Avss2 | Analog ground domain 2 | 31 | 1 |
| AvDD2 | Analog power supply domain 2, 1.8v | 32 | 1 |
| ovDD | Digital CMos Inputs supply voltage | 33 | 1 |
| CLKn | negative differential input clock. | 34 | 1 |
| CLKP | Positive differential input clock | 35 | 1 |
| In4 | negative differential input signal, channel 4 | 37 | 1 |
| IP4 | Positive differential input signal, channel 4 | 38 | 1 |
| Avss | Analog ground | 39, 42, 45 | 3 |
| In3 | negative differential input signal, channel 3 | 40 | 1 |
| IP3 | Positive differential input signal, channel 3 | 41 | 1 |
| In2 | negative differential input signal, channel 2 | 43 | 1 |
| IP2 | Positive differential input signal, channel 2 | 44 | 1 |
| In1 | negative differential input signal, channel 1 | 46 | 1 |
| IP1 | Positive differential input signal, channel 1 | 47 | 1 |
| vCM | Common mode output pin, 0.5*AvDD | 48 | 1 |

## Start up initialization

As part of the HMCAD1520 power-on sequence both a reset and a power down cycle have to be applied to ensure correct start-up initialization. reset can be done in one of two ways:

1. By applying a low-going pulse (minimum 20 ns) on the resetn pin (asynchronous).
2. By using the serial interface to set the 'rst' bit high. Internal registers are reset to default values when this bit is set. the 'rst' bit is self-reset to zero. When using this method, do not apply any low-going pulse on the resetn pin.

Power down cycling can be done in one of two ways:

1. By applying a high-going pulse (minimum 20 ns) on the PD pin (asynchronous).
2. By cycling the 'pd' bit in register 0Fhex to high (reg value '0200'hex) and then low (reg value '0000'hex).

v04.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

<!-- image -->

## register initialization

to set the HMCAD1520 in Precision Mode, the following registers must be changed from the default value. suggested values are:

| Address | Data | Function |
| - | - | - |
| 0x31 | 0x0008 | sets HMCAD1520 in precision mode, Clock divider to 1 |
| 0x53 | 0x0004 | sets the LvDs output in dual 8 bit mode |

## Serial interface

the HMCAD1520 configuration registers can be accessed through a serial interface formed by the pins sDAtA (serial interface data), sCLK (serial interface clock) and Csn (chip select, active low). the following occurs when Csn is set low:

- serial data are shifted into the chip
- At every rising edge of sCLK, the value present at sDAtA is latched
- sDAtA is loaded into the register every 24th rising edge of sCLK

Multiples of 24-bit words data can be loaded within a single active Csn pulse. If more than 24 bits are loaded into sDAtA during one active Csn pulse, only the first 24 bits are kept. the excess bits are ignored. every 24-bit word is divided into two parts:

- the first eight bits form the register address
- the remaining 16 bits form the register data

Acceptable sCLK frequencies are from 20MHz down to a few hertz. Duty-cycle does not have to be tightly controlled.

## timing diagram

Figure 2 shows the timing of the serial port interface. table 4 explains the timing variables used in figure 2.

Figure 2: serial Port Interface timing

<!-- image -->

table 4: Serial port interface timing definitions

| Parameter | Description | Minimum value | Unit |
| - | - | - | - |
| t cs | setup time between Csn and sCLK | 8 | ns |
| t ch | Hold time between Csn and sCLK | 8 | ns |
| t hi | sCLK high time | 20 | ns |
| t lo | sCLK low time | 20 | ns |
| t ck | sCLK period | 50 | ns |
| t s | Data setup time | 5 | ns |
| t h | Data hold time | 5 | ns |

v04.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

<!-- image -->

## timing diagrams

Figure 3: Quad channel - LvDs timing 12-bit output

<!-- image -->

Figure 4: Dual channel - LvDs timing 12-bit output

<!-- image -->

v04.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

<!-- image -->

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

Figure 5: single channel - LvDs timing 12-bit output

<!-- image -->

Figure 6: Precision - LvDs timing 14-bit output

<!-- image -->

v04.1015

<!-- image -->

<!-- image -->

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

Figure 7: Precision - LvDs timing 16-bit output

Figure 8: Precision - LvDs timing Dual 8-bit output

<!-- image -->

Figure 9: LvDs data timing

<!-- image -->

v04.1015

<!-- image -->

<!-- image -->

table 5: register Map

| Name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 | D8 | D7 D6 | D5 |  | D4 | D3 D2 |  | D1 D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| rst * | self-clearing software reset. | Inactive |  |  |  |  |  |  |  |  |  |  |  |  |  |  | X | 0x00 |
| sleep4_ch <4:1> | Channel-specific sleep mode for a Quad Channel setup. | Inactive |  |  |  |  |  |  |  |  |  |  |  | X X | X |  | X |  |
| sleep2_ch <2:1> | Channel-specific sleep mode for a Dual Channel setup. | Inactive |  |  |  |  |  |  |  |  |  | X | X |  |  |  |  |  |
| sleep1_ch1 | Channel-specific sleep mode for a single Channel setup. | Inactive |  |  |  |  |  |  |  |  | X |  |  |  |  |  |  | 0x0F |
| sleep | Go to sleep-mode. | Inactive |  |  |  |  |  |  |  | X |  |  |  |  |  |  |  |  |
| pd | Go to power-down. | Inactive |  |  |  |  |  | X |  |  |  |  |  |  |  |  |  |  |
| pd_pin_cfg <1:0> | Configures the PD pin function. | PD pin configured for power-down mode |  |  |  |  | X | X |  |  |  |  |  |  |  |  |  |  |
| ilvds_lclk <2:0> | LvDs current drive programmability for LCLKP and LCLKn pins. | 3.5 mA drive |  |  |  |  |  |  |  |  |  |  |  |  | X | X | X |  |
| ilvds_frame <2:0> | LvDs current drive programmability for FCLKP and FCLKn pins. | 3.5 mA drive |  |  |  |  |  |  |  |  | X | X | X |  |  |  |  | 0x11 |
| ilvds_dat <2:0> | LvDs current drive programmability for output data pins. | 3.5 mA drive |  |  |  |  | X | X |  | X |  |  |  |  |  |  |  |  |
| en_lvds_ term | enables internal termination for LvDs buffers. | termination disabled |  | X |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| term_lclk <2:0> | Programmable termination for LCLKn and LCLKP buffers. | termination disabled |  | 1 |  |  |  |  |  |  |  |  |  |  | X | X | X | 0x12 |
| term_frame <2:0> | Programmable termination for FCLKn and FCLKP buffers. | termination disabled |  | 1 |  |  |  |  |  |  | X | X | X |  |  |  |  |  |
| term_dat <2:0> | Programmable termination for output data buffers. | termination disabled |  | 1 |  |  | X |  | X | X |  |  |  |  |  |  |  |  |
| invert4_ch <4:1> | Channel specific swapping of the analog input signal for a Quad Channel setup. | IPx is positive input |  |  |  |  |  |  |  |  |  |  |  | X | X | X | X |  |
| invert2_ch <2:1> | Channel specific swapping of the analog input signal for a Dual Channel setup. IPx is positive | input |  |  |  |  |  |  |  |  |  | X | X |  |  |  |  | 0x24 |
| invert1_ch1 | Channel specific swapping of the analog input signal for a single Channel setup. IPx is | positive input |  |  |  |  |  |  |  |  | X |  |  |  |  |  |  |  |
| en_ramp | enables a repeating full-scale ramp pattern on the outputs. | Inactive |  |  |  |  |  |  |  |  | X | 0 | 0 |  |  |  |  | 0x25 |
| dual_ custom_pat | enable the mode wherein the output toggles between two defined codes. | Inactive |  |  |  |  |  |  |  |  | 0 | X | 0 |  |  |  |  |  |
| single_ custom_pat | enables the mode wherein the output is a constant specified code. | Inactive |  |  |  |  |  |  |  |  | 0 | 0 | X |  |  |  |  |  |
| bits_custom1 <15:0> | Bits for the single custom pattern and for the first code of the dual custom pattern. <0> is the LsB. | 0x0000 | X | X | X | X X |  | X | X | X | X X | X | X | X | X | X | X | 0x26 |

For price, delivery, and to place orders: Analog Devices, Inc., One Technology Way, P.O. Box 9106, Norwood, MA 02062-9106 Phone: 781-329-4700 · Order online at www.analog.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  Inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at www.an alog.com Application support: Phone: 1-800-AnALoG-D

v04.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

<!-- image -->

table 5: register Map

| Name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 | D8 | D7 | D6 | D5 | D4 | D3 | D2 D1 | D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| bits_custom2 <15:0> | Bits for the second code of the dual custom pattern. | 0x0000 | X | X | X | X X | X | X | X | X | X | X | X | X | X | X | X | 0x27 |
| cgain4_ch1 <3:0> | Programmable coarse gain channel 1 in a Quad Channel setup. | 1x gain |  |  |  |  |  |  |  |  |  |  |  | X |  | X X | X |  |
| cgain4_ch2 <3:0> | Programmable coarse gain channel 2 in a Quad Channel setup. | 1x gain |  |  |  |  |  |  |  | X | X | X |  | X |  |  |  |  |
| cgain4_ch3 <3:0> | Programmable coarse gain channel 3 in a Quad Channel setup. | 1x gain |  |  |  |  | X | X | X X |  |  |  |  |  |  |  |  | 0x2A |
| cgain4_ch4 <3:0> | Programmable coarse gain channel 4 in a Quad Channel setup. | 1x gain | X | X | X | X |  |  |  |  |  |  |  |  |  |  |  |  |
| cgain2_ch1 <3:0> | Programmable coarse gain channel 1 in a Dual Channel setup. | 1x gain |  |  |  |  |  |  |  |  |  |  |  | X | X | X | X |  |
| cgain2_ch2 <3:0> | Programmable coarse gain channel 2 in a Dual Channel setup. | 1x gain |  |  |  |  |  |  |  | X | X | X | X |  |  |  |  | 0x2B |
| cgain1_ch1 <3:0> | Programmable coarse gain channel 1 in a single Channel setup. | 1x gain |  |  |  |  | X | X | X X |  |  |  |  |  |  |  |  |  |
| jitter_ctrl <7:0> | Clock jitter adjustment. | 160 fsrms |  |  |  |  |  |  |  | X | X | X | X | X | X | X | X | 0x30 |
| precision_ mode * | enable Quad Channel 14 bits precision mode. | Inactive |  |  |  |  |  |  |  |  |  |  |  | X |  |  |  |  |
| high_speed_ mode * <2:0> | enable high speed mode, single, Dual or Quad channel. | High speed mode Quad Channel |  |  |  |  |  |  |  |  |  |  |  |  | X | X | X | 0x31 |
| clk_divide <1:0> * | Define clock divider factor: 1, 2, 4 or 8 | Divide by 1 |  |  |  |  |  | X | X |  |  |  |  |  |  |  |  |  |
| coarse_ gain_cfg | Configures the coarse gain setting | x-gain enabled |  |  |  |  |  |  |  |  |  |  |  |  |  |  | X | 0x33 |
| fine_gain_en | enable use of fine gain. | Disabled |  |  |  |  |  |  |  |  |  |  |  |  |  | X |  |  |
| fgain_ branch1 <6:0> | Programmable fine gain for branch1. | 1x / 0dB gain |  |  |  |  |  |  |  |  | X | X | X | X | X | X | X | 0x34 |
| fgain_ branch2 <6:0> | Programmable fine gain for branch 2. Programmable fine gain | 1x / 0dB gain 1x / 0dB gain |  | X | X | X | X | X | X | X |  |  |  | X |  | X | X |  |
| fgain_ branch3 <6:0> | for branch 3. Programmable fine gain | 1x / 0dB gain |  |  |  | X | X | X | X | X | X | X |  | X | X |  |  | 0x35 |
| fgain_ branch4 <6:0> | for branch 4. | 1x / 0dB gain |  | X | X |  |  |  |  |  | X | X | X | X |  |  |  |  |
| fgain_ branch5 <6:0> | Programmable fine gain for branch 5. |  |  |  |  |  |  |  |  |  |  |  |  |  | X | X | X | 0x36 |
| fgain_ branch6 <6:0> | Programmable fine gain for branch 6. | 1x / 0dB gain |  | X | X | X | X | X | X | X | X | X | X | X |  |  |  |  |
| fgain_ branch7 <6:0> | Programmable fine gain for branch 7 . | 1x / 0dB gain |  |  |  |  |  |  |  |  |  |  |  |  | X | X | X | 0x37 |
| fgain_ branch8 <6:0> | Programmable fine gain for branch 8. | 1x / 0dB gain |  | X | X | X | X | X | X | X |  |  |  |  |  |  |  |  |
| inp_sel_adc1 <4:0> | Input select for adc 1. | signal input: IP1/ In1 |  |  |  |  |  |  |  |  |  |  | X | X | X | X | X |  |
| inp_sel_adc2 <4:0> | Input select for adc 2. | signal input: IP2/ In2 |  |  |  | X | X | X | X | X |  |  |  |  |  |  |  | 0x3A |

v04.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

<!-- image -->

table 5: register Map

| Name | Description | Default | D15 | D14 | D13 D12 | D11 | D10 | D9 | D8 | D7 | D6 | D5 |  | D4 | D3 | D2 D1 | D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| inp_sel_adc3 <4:0> | Input select for adc 3. | signal input: IP3/ In3 |  |  |  |  |  |  |  |  |  |  | X | X | X | X | X |  |
| inp_sel_adc4 <4:0> | Input select for adc 4. | signal input: IP4/ In4 |  |  | X | X | X | X | X |  |  |  |  |  |  |  |  | 0x3B |
| phase_ddr <1:0> | Controls the phase of the LCLK output relative to data. | 90 degrees |  |  |  |  |  |  |  |  | X | X |  |  |  |  |  | 0x42 |
| pat_deskew | enable deskew pattern mode. | Inactive |  |  |  |  |  |  |  |  |  |  |  |  |  | 0 | X | 0x45 |
| pat_sync | enable sync pattern mode. | Inactive |  |  |  |  |  |  |  |  |  |  |  |  |  | X | 0 |  |
| btc_mode | Binary two's complement format for ADC output data. | straight offset binary |  |  |  |  |  |  |  |  |  |  |  |  | X |  |  | 0x46 |
| msb_first | serializedADC output data comes out with MsB first. | LsB first |  |  |  |  |  |  |  |  |  |  |  | X |  |  |  |  |
| adc_curr <2:0> | ADC current scaling. | nominal |  |  |  |  |  |  |  |  |  |  |  |  | X | X | X | 0x50 |
| ext_vcm_bc <1:0> | vCM buffer driving strength control. | nominal |  |  |  |  |  |  |  |  |  | X | X |  |  |  |  |  |
| lvds_pd_ mode | Controls LvDs power down mode | High z-mode |  |  |  |  |  |  |  |  |  |  |  |  |  |  | X | 0x52 |
| lvds_output_ mode <2:0> * | sets the number of LvDs output bits. | 12 bit |  |  |  |  |  |  |  |  |  |  |  |  | X | X | X |  |
| low_clk_ freq * | Low clock frequency used. | Inactive |  |  |  |  |  |  |  |  |  |  |  | X |  |  |  |  |
| lvds_ advance | Advance LvDs data bits and frame clock by one clock cycle | Inactive |  |  |  |  |  |  |  |  |  | 0 | X |  |  |  |  | 0x53 |
| lvds_delay | Delay LvDs data bits and frame clock by one clock cycle | Inactive |  |  |  |  |  |  |  |  |  | X | 0 |  |  |  |  |  |
| fs_cntrl <5:0> | Fine adjustADC full scale range | 0% change |  |  |  |  |  |  |  |  |  | X | X | X | X | X | X | 0x55 |
| startup_ctrl <2:0> * | Controls start-up time. | '000' |  |  |  |  |  |  |  |  |  |  |  |  | X | X | X | 0x56 |

Undefined register addresses must not be written to; incorrect behavior may be the result.

Unused register bits (blank table cells) must be set to '0' when programming the registers.

All registers can be written to while the chip is in power down.

* these registers requires a power down cycle when written to (see start up Initialization).

v0 4.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

<!-- image -->

## register description

## Software reset

| Name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 | D8 | D7 | D6 | D5 | D4 | D3 | D2 | D1 | D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| rst | self-clearing software reset. | Inactive |  |  |  |  |  |  |  |  |  |  |  |  |  |  | X |  | 0x00 |

setting the rst register bit to '1',  restores the default value of all the internal registers including the rst register bit itself.

## Modes of operation

| Name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 | D8 | D7 | D6 | D4 D3 | D1 | D2 | D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| precision_mode | enable Quad Channel 14 bits precision mode. | Inactive |  |  |  |  |  |  |  |  |  |  | X |  |  |  |  |
| high_speed_ mode <2:0> | enable high speed mode, single, Dual or Quad channel. | High speed mode - Quad Channel |  |  |  |  |  |  |  |  |  |  | X | X | X |  | 0x31 |
| clk_divide<1:0> | Define clock divider factor: 1, 2, 4 or 8 | Divide by 1 |  |  |  |  |  | X | X |  |  |  |  |  |  |  |  |

the HMCAD1520 has four main operating modes controlled by the register bits precision\_mode and high\_speed\_ mode as defined in table 6. Power down mode, as described in section 'startup Initialization', must be activated after or during a change of operating mode to ensure correct operation. the high speed modes all utilize interleaving to achieve  high  sampling  speed.  Quad  channel  mode  interleaves  2  ADC  branches,  dual  channel  mode  interleaves 4 ADC branches, while single channel mode interleave all 8 ADC branches. In precision mode interleaving is not required and each ADC channel uses one ADC branch only.

## table 6: Modes of operation

| precision_ mode | high_speed_mode <2:0> | high_speed_mode <2:0> | high_speed_mode <2:0> | Mode of operation | Description |
| - | - | - | - | - | - |
| 0 | 0 | 0 | 1 | single channel 12-bit high speed mode | single channel by interleaving ADC1to ADC4 |
| 0 | 0 | 1 | 0 | Dual channel 12-bit high speed mode | Dual channel where channel 1 is made by interleaving ADC1 and ADC2, channel 2 by interleaving ADC3 and ADC4 |
| 0 | 1 | 0 | 0 | Quad channel 12-bit high speed mode | Quad channel where channel 1 corresponds to ADC1, chan- nel2 to ADC2, channel3 to ADC3 and channel 4 to ADC4 |
| 1 | 0 | 0 | 0 | Quad channel 14-bit precision mode | Quad channel where channel 1 corresponds to ADC1, chan- nel2 to ADC2, channel3 to ADC3 and channel 4 to ADC4 |

only one of the 4 bits should be activated at the same time.

clk\_divide&lt;1:0&gt; allows the user to apply an input clock frequency higher than the sampling rate. the clock divider will divide the input clock frequency by a factor of 1, 2, 4, or 8, defined by the clk\_divide&lt;1:0&gt; register. By setting the clk\_divide&lt;1:0&gt; value relative to the channel\_num&lt;2:0&gt; value, the same input clock frequency can be used for all settings on number of channels. e.g: When increasing the number of channels from 1 to 4, the maximum sampling rate is reduced by a factor of 4. By letting clk\_divide&lt;1:0&gt; follow the channel\_num&lt;2:0&gt; value, and change it from 1 to 4, the internal clock divider will provide the reduction of the sampling rate without changing the input clock frequency.

v04.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

<!-- image -->

## input Select

| Name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 D8 | D7 | D6 | D5 D4 | D3 | D2 | D1 D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| inp_sel_adc1 <4:0> | Input select for adc 1. | signal input: IP1/In1 |  |  |  |  |  |  |  |  | X | X | X | X | 0 | 0x3A |
| inp_sel_adc2 <4:0> | Input select for adc 2. | signal input: IP2/In2 |  |  | X | X | X | X | 0 |  |  |  |  |  |  |  |
| inp_sel_adc3 <4:0> | Input select for adc 3. | signal input: IP3/In3 |  |  |  |  |  |  |  |  | X | X | X | X | 0 | 0x3B |
| inp_sel_adc4 <4:0> | Input select for adc 4. | signal input: IP4/In4 |  |  | X | X | X | X | 0 |  |  |  |  |  |  | 0x3B |

each ADC is connected to the four input signals via a full flexible cross point switch, set up by inp\_sel\_adcx. In single channel mode, any one of the four inputs can be selected as valid input to the single ADC channel. In dual channel mode, any two of the four inputs can be selected to each ADC channel. In quad channel mode and precision mode, any input can be  assigned to any ADC channel. the switching of inputs can be done during normal operation, and no additional actions are needed. the switching will occur instantaneously at the end of each sPI command.

table 8: AdC input Select

| inp_sel_adcx<4:0> | Selected input |
| - | - |
| 0001 0 | IP1/In1 |
| 0010 0 | IP2/In2 |
| 0100 0 | IP3/In3 |
| 1000 0 | IP4/In4 |
| other | Do not use |

Figure 10: ADC input signals through Cross Point switch

<!-- image -->

v04.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

table 7: Clock divider Factor

| clk_divide<1:0> | Clock Divider Factor | sampling rate (Fs) |
| - | - | - |
| 00 (default) | 1 | Input clock frequency / 1 |
| 01 | 2 | Input clock frequency / 2 |
| 10 | 4 | Input clock frequency / 4 |
| 11 | 8 | Input clock frequency / 8 |

<!-- image -->

<!-- image -->

## Full-Scale Control

| Name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 | D8 | D7 | D6 | D5 | D4 | D3 | D2 | D1 | D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| fs_cntrl <5:0> | Fine adjustADC full scale range | 0% change |  |  |  |  |  |  |  |  |  |  | X | X | X | X | X | X | 0x55 |

the full-scale voltage range of HMCAD1520 can be adjusted using an internal 6-bit DAC controlled by the fs\_cntrl register. Changing the value in the register by one step, adjusts the full-scale range by approximately 0.3%. this leads to a maximum range of ±10% adjustment. table 9 shows how the register settings correspond to the full-scale range. note that the values for full-scale range adjustment are approximate. the DAC is, however, guaranteed to be monotonous.

the full-scale control and the programmable gain features differ in two major ways:

1. the full-scale control function is an analog, whereas the programmable gain is a digital function.
2. the programmable gain function has much coarser gain steps and larger range compared to the full-scale control function.

table 9: register values with Corresponding Change in Full-Scale range

| fs_cntrl<5:0> | Full-scale range adjustment |
| - | - |
| 111111 | 9.7% |
| 111110 | 9.4% |
| 100001 | 0.3% |
| 100000 | 0% |
| 011111 | -0.3% |
| 000001 | -9,7% |
| 000000 | -10,0% |

## Current Control

| Name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 | D8 | D7 | D6 | D5 | D4 | D3 | D2 | D1 | D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| adc_curr <2:0> | ADC current scaling. | nominal |  |  |  |  |  |  |  |  |  |  |  |  |  | X | X | X | 0x50 |
| ext_vcm_bc <1:0> | vCM buffer driving strength control | nominal |  |  |  |  |  |  |  |  |  |  | X | X |  |  |  |  |  |

there are two registers that impact performance and power dissipation.

the adc\_curr register scales the current consumption in the ADC core. the performance is guaranteed at the nominal setting. Lower power consumption can be achieved by reducing the adc\_curr value, see table 10. the impact on performance will depend on the ADC sampling rate.

v04.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

<!-- image -->

v0 4 . 1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

## table 10: AdC Current Control Settings

| adc_curr<2:0> | ADC core current |
| - | - |
| 100 | -40% |
| 101 | -30% |
| 110 | -20% |
| 111 | -10% |
| 000 (default) | nominal |
| 001 | Do not use |
| 010 | Do not use |
| 011 | Do not use |

the ext\_vcm\_bc register controls the driving strength in the buffer supplying the voltage on the vCM pin. If this pin is not in use, the buffer can be switched off. If current is drawn from the vCM pin, the driving strength can be increased to keep the voltage on this pin at the correct level.

table 11: external Common Mode voltage Buffer driving Strength

| ext_vcm_bc<1:0> | VCM buffer driving strength [µA] Max current sinked/sourced fromVCM pin with < 20 mV voltage change. |
| - | - |
| 00 | off (vCM floating) |
| 01 (default) | ±20 |
| 10 | ±400 |
| 11 | ±700 |

## Start-up and Clock Jitter Control

| Name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 | D8 | D7 | D6 | D5 | D4 | D3 | D2 | D1 | D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| startup_ctrl <2:0> | Controls start-up time | '000' |  |  |  |  |  |  |  |  |  |  |  |  |  | X | X | X | 0x56 |
| jitter_ctrl <7:0> | Clock jitter adjustment | 160 fsrms |  |  |  |  |  |  |  |  | X | X | X | X | X | X | X | X | 0x30 |

to optimize start up time, a register is provided where the start-up time in clock cycles can be set. some internal circuitry have start up times that are clock frequency independent. Default counter values are set to accommodate these start up times at the maximum clock frequency (sampling rate). this will lead to increased start up times at low clock frequencies. setting the value of this register to the nearest higher clock frequency will reduce the count values of the internal counters, to better fit the actual start up time, such that the start up time will be reduced. the start up times from power down and sleep modes are changed by this register setting. If the clock divider is used (set to other than 1), the input clock frequency must be divided by the divider factor to find the correct clock frequency range (see table 7).

<!-- image -->

<!-- image -->

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

table 12: Start-up time Control Settings

| Precision mode | Precision mode | Precision mode | Precision mode |
| - | - | - | - |
| startup_ ctrl<2:0> | Clock fre- quency range [MSPS] | Startup delay [clock cycles] | Startup delay [µs] |
| 100 | 80 - 125 | 1536 | 12.3 - 19.2 |
| 000 | 50 - 80 | 992 | 12.4 - 19.8 |
| 001 | 32,5 - 50 | 640 | 12.8 - 19.7 |
| 010 | 20 - 32,5 | 420 | 12.9 - 21 |
| 011 | 15 - 20 | 260 | 13 - 17 .3 |
| other | Do not use | - | - |

| Quad channel - High speed | Quad channel - High speed | Quad channel - High speed | Quad channel - High speed |
| - | - | - | - |
| startup_ ctrl<2:0> | Clock fre- quency range [MSPS] | Startup delay [clock cycles] | Startup delay [µs] |
| 100 | 160 - 250 | 3072 | 12.3 - 19.2 |
| 000 | 100 - 160 | 1984 | 12.4 - 19.8 |
| 001 | 65 - 100 | 1280 | 12.8 - 19.7 |
| 010 | 40 - 65 | 840 | 12.9 - 21 |
| 011 | 30 - 40 | 520 | 13 - 17 .3 |
| other | Do not use | - | - |

| Dual channel - High speed | Dual channel - High speed | Dual channel - High speed | Dual channel - High speed |
| - | - | - | - |
| startup_ ctrl<2:0> | Clock fre- quency range [MSPS] | Startup delay [clock cycles] | Startup delay [µs] |
| 100 | 320 - 500 | 6144 | 12.3 - 19.2 |
| 000 | 200 - 320 | 3968 | 12.4 - 19.8 |
| 001 | 130 - 200 | 2560 | 12.8 - 19.7 |
| 010 | 80 - 130 | 1680 | 12.9 - 21 |
| 011 | 60 - 80 | 1040 | 13 - 17 .3 |
| other | Do not use | - | - |

| Single channel - High speed | Single channel - High speed | Single channel - High speed | Single channel - High speed |
| - | - | - | - |
| startup_ ctrl<2:0> | Clock fre- quency range [MSPS] | Startup delay [clock cycles] | Startup delay [µs] |
| 100 | 640 - 1000 | 12288 | 12.3 - 19.2 |
| 000 | 400 - 640 | 7936 | 12.4 - 19.8 |
| 001 | 260 - 400 | 5120 | 12.8 - 19.7 |
| 010 | 160 - 260 | 3360 | 12.9 - 21 |
| 011 | 120 - 160 | 2080 | 13 - 17 .3 |
| other | Do not use | - | - |

jitter\_ctrl&lt;7:0&gt; allows the user to set a trade-off between power consumption and clock jitter. If all bits in the register is set low, the clock signal is stopped. the clock jitter depends on the number of bits set to '1' in the jitter\_ctrl&lt;7:0&gt; register. which bits are set high does not affect the result.

table 13: Clock Jitter performance

| Number of bits to '1' in jitter_ctrl<7:0> | Clock jitter performance Precision mode [fsrms] | Clock jitter performance High speed modes [fsrms] | Module current consumption [mA] |
| - | - | - | - |
| 1 | 130 | 160 | 1 |
| 2 | 100 | 150 | 2 |
| 3 | 92 | 136 | 3 |
| 4 | 85 | 130 | 4 |
| 5 | 82 | 126 | 5 |
| 6 | 80 | 124 | 6 |
| 7 | 77 | 122 | 7 |
| 8 | 75 | 120 | 8 |
| 0 | Clock stopped | Clock stopped |  |

v04.1015

<!-- image -->

<!-- image -->

## lvdS output Configuration and Control

| Name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 | D8 | D7 | D6 | D5 | D4 | D3 | D2 | D1 | D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| lvds_output_ mode <2:0> | sets the number of LvDs output bits. | 12 bit |  |  |  |  |  |  |  |  |  |  |  |  |  | X | X | X |  |
| low_clk_freq | Low clock frequency used. | Inactive |  |  |  |  |  |  |  |  |  |  |  |  | X |  |  |  | 0x53 |
| lvds_ advance | Advance LvDs data bits and frame clock by one clock cycle | Inactive |  |  |  |  |  |  |  |  |  |  | 0 | X |  |  |  |  |  |
| lvds_delay | Delay LvDs data bits and frame clock by one clock cycle | Inactive |  |  |  |  |  |  |  |  |  |  | X | 0 |  |  |  |  |  |
| phase_ ddr<1:0> | Controls the phase of the LCLK output relative to data. | 90 degrees |  |  |  |  |  |  |  |  |  | X | X |  |  |  |  |  | 0x42 |
| btc_mode | Binary two's comple- ment format forADC output data. | straight offset binary |  |  |  |  |  |  |  |  |  |  |  |  |  | X |  |  | 0x46 |
| msb_first | serializedADC output data comes out with MsB first. | LsB first |  |  |  |  |  |  |  |  |  |  |  |  | X |  |  |  | 0x46 |

the HMCAD1520 serial LvDs output has four different modes selected by the register lvds\_output\_mode as defined in  table  14.  Power down mode, as described in section 'startup Initialization', must be activated after or during a change in the number of output bits to ensure correct behavior.

table 14: number of Bits in lvdS output

| lvds_output_mode <2:0> | Number of Bits | Comment |
| - | - | - |
| 000 | 8 bit | 8 bit mode, up to 1 GsPs (see HMCAD1511 datasheet) |
| 001 | 12 bit | recommended setting for High speed Modes (Default) |
| 101 | 14 bit | recommended setting up to 70 MsPs (Precision mode) |
| 011 | 16 bit |  |
| 100 | Dual 8 bit | recommended setting above 70 MsPs (Precision mode) |
| other | Do not use |  |

12-bit LvDs mode is default for all operational modes. If another LvDs mode is to be used, the lvds\_output\_mode register setting must be changed accordingly.

When 8-bit LvDs mode is used, the LsBs are truncated and the data output will have 8-bit resolution. see HMCAD1511 and HMCAD1510 for detailed description.

When 14 or 16 bit LvDs output mode is selected the output data will be a 13 bit left justified word filled up with '0's on the LsB side. the different high speed modes uses the LvDs outputs as defined by table 15.

v04.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

<!-- image -->

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

table 15: High Speed Modes and use of lvdS outputs

| High speed modes/ channels | LVDS outputs used |
| - | - |
| single channel | D1A, D1B, D2A, D2B, D3A, D3B, D4A, D4B |
| Dual channel, channel 1 | D1A, D1B, D2A, D2B |
| Dual channel, channel 2 | D3A, D3B, D4A, D4B |
| Quad channel, channel 1 | D1A, D1B |
| Quad channel, channel 2 | D2A, D2B |
| Quad channel, channel 3 | D3A, D3B |
| Quad channel, channel 4 | D4A, D4B |

For the 14-bit precision mode 14, 16 or dual 8-bit LvDs mode should be used. If the default 12-bit LvDs mode is used, the data output will be truncated to 12 bit. If the 16-bit LvDs mode is used the data output will be a 14-bit left justified word filled up with '00' on the LsB side. If the dual 8-bit output mode is used the 8 most significant bit of the 14 bit data word will be available on the LvDs 'A' output and the remaining 6 bit will be left justified and filled up with '00' on the LvDs 'B' output, see table 16.

table 16: precision Mode and use of lvdS outputs

| Precision mode | LvDs outputs used |
| - | - |
| Channel 1 - 12, 14, 16-bit output | D1A (D1B will be in power down - high Z) |
| Channel 1 - Dual 8-bit output | D1A, D1B |
| Channel 2 - 12, 14, 16-bit output | D2A (D2B will be in power down - high Z) |
| Channel 2 - Dual 8-bit output | D2A, D2B |
| Channel 3 - 12, 14, 16-bit output | D3A (D3B will be in power down - high Z) |
| Channel 3 - Dual 8-bit output | D3A, D3B |
| Channel 4 - 12, 14, 16-bit output | D4A (D4B will be in power down - high Z) |
| Channel 4 - Dual 8-bit output | D4A, D4B |

Maximum data output bit-rate for the HMCAD1520 is 1 Gb/s. the maximum sampling rate for the different configurations is given by table 17. the sampling rate is set by the frequency of the input clock (Fs). the frame-rate, i.e. the frequency of the FCLK signal on the LvDs outputs, depends on the selected mode and the sampling frequency (Fs) as defined in table 18.

table 17:  Maximum Sampling rate vs number of output Bits for different HMCAd1520 Configurations

| Number of bits | Single Channel High Speed [MSPS] | Dual Channel High Speed [MSPS] | Quad Channel High Speed [MSPS] | Quad Channel Precision [MSPS] |
| - | - | - | - | - |
| 8 | 1000 | 500 | 250 | - |
| 12 | 660 | 330 | 165 | 82.5 |
| 14 | 560 | 280 | 140 | 70 |
| 16 | 500 | 250 | 125 | 62.5 |
| Dual 8 | - | - | - | 125 |

v 04.1015

<!-- image -->

<!-- image -->

v04.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

table 18: output data Frame rate

| Mode of operation | Frame-rate (FCLK frequency) |
| - | - |
| High speed, single channel | F s / 8 |
| High speed, dual channel | F s / 4 |
| High speed, quad channel | F s / 2 |
| Precision mode | F s |

If the HMCAD1520 device is used at a low sampling rate the register bit low\_clk\_freq has to be set to '1'.  see table 19 for when to use this register bit for the different modes of operation.

table 19: use of register Bit low\_clk\_freq

| Mode of operation | Limit when low_clk_freq should be activated |
| - | - |
| High speed, single channel | F s < 240 MHz |
| High speed, dual channel | F s < 120 MHz |
| High speed, quad channel | F s < 60 MHz |
| Precision mode | F s < 30 MHz |

to ease timing in the receiver when using multiple HMCAD1520, the device has the option to adjust the timing of the output data and the frame clock. the propagation delay with respect to the ADC input clock can be moved one LvDs clock cycle forward or backward, by using lvds\_delay and lvds\_advance , respectively. see figure 11 for details. note that LCLK is not affected by lvds\_delay or lvds\_advance settings.

Figure 11: LvDs output timing adjustment

<!-- image -->

<!-- image -->

<!-- image -->

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

the LvDs output interface of HMCAD1520 is a DDr interface. the default setting is with the LCLK rising and falling edge transitions in the middle of alternate data windows. the phase for LCLK can be programmed relative to the output frame clock and data bits using phase\_ddr&lt;1:0&gt;. the LCLK phase modes are shown in figure 12. the default timing is identical to setting p hase\_ddr&lt;1:0&gt;='10'.

Figure 12: Phase programmability modes for LCLK

<!-- image -->

the default data output format is offset binary. two's complement mode can be selected by setting the btc\_mode bit to '1' which inverts the MsB.

the first  bit  of  the  frame  (following  the  rising  edge  of  FCLKP)  is  the  LsB  of  the  ADC  output  for  default  settings. Programming the msb\_first mode results in reverse bit order, and the MsB is output as the first bit following the FCLKP rising edge.

## lvdS drive Strength programmability

| Name | Description | Default | D15 | D14 | D13 D12 | D11 | D10 | D9 | D8 | D7 | D6 | D5 | D4 | D3 | D2 D1 | D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| ilvds_lclk <2:0> | LvDs current drive programmability for LCLKP and LCLKn pins. | 3.5 mA drive |  |  |  |  |  |  |  |  |  |  |  | X | X | X |  |
| ilvds_frame <2:0> | LvDs current drive programmability for FCLKP and FCLKn pins. | 3.5 mA drive |  |  |  |  |  |  |  | X | X |  | X |  |  |  | 0x11 |
| ilvds_dat <2:0> | LvDs current drive program- mability for output data pins. | 3.5 mA drive |  |  |  | X | X | X |  |  |  |  |  |  |  |  |  |

the current delivered by the LvDs output drivers can be configured as shown in table 20. the default current is 3.5mA, which is what the LvDs standard specifies.

the LvDs interface offers good robustness at the rsDs (reduced swing Differential signaling), given a careful LvDs wire layout. Using the 1 .5mA rsDs will reduce the power consumption significantly compared to default 3.5mA LvDs.

setting the ilvds\_lclk&lt;2:0&gt; register controls the current drive strength of the LvDs clock output on the LCLKP and LCLKn pins.

setting the ilvds\_frame&lt;2:0&gt; register controls the current drive strength of the frame clock output on the FCLKP and FCLKn pins.

setting the ilvds\_dat&lt;2:0&gt; register controls the current drive strength of the data outputs on the D[8:1]P and D[8:1]n pins.

v04.1015

<!-- image -->

<!-- image -->

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

## table 20: lvdS output drive Strength for lClK, FClK and data

| ilvds_*<2:0> | LVDS Drive Strength |
| - | - |
| 000 | 3.5 mA (default) |
| 001 | 2.5 mA |
| 101 | 1.5 mA (rsDs) |
| 011 | 0.5 mA |
| 100 | 7 .5 mA |
| 101 | 6.5 mA |
| 110 | 5.5 mA |
| 111 | 4.5 mA |

## lvdS internal termination programmability

| Name | Description | Default | D14 | D13 | D12 | D11 | D10 | D9 | D8 | D7 | D6 | D5 | D4 | D3 | D2 D1 D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| en_lvds_term | enables internal termination for LvDs buffers. | termination disabled | X |  |  |  |  |  |  |  |  |  |  |  |  |  |
| term_lclk <2:0> | Programmable termination for LCLKn and LCLKP buffers. termination disabled |  | 1 |  |  |  |  |  |  |  |  |  |  | X | X X | 0x12 |
| term_frame <2:0> | Programmable termination for FCLKn and FCLKP buffers. termination disabled |  | 1 |  |  |  |  |  |  | X | X | X |  |  |  |  |
| term_dat <2:0> | Programmable termination for output data buffers. termination disabled |  | 1 |  |  | X | X | X |  |  |  |  |  |  |  |  |

the off-chip load on the LvDs buffers may represent a characteristic impedance that is not perfectly matched with the PCB traces. this may result in reflections back to the LvDs outputs and loss of signal integrity. this effect can be mitigated by enabling an internal termination between the positive and negative outputs of each LvDs buffer. Internal termination mode can be selected by setting the en\_lvds\_term bit to '1'. once this bit is set, the internal termination values for the bit clock, frame clock, and data buffers can be independently programmed using sets of three bits. table 21 shows how the internal termination of the LvDs buffers are programmed. the values are typical values and can vary by up to ±20% from device to device and across temperature.

table 21: lvdS output internal termination for lClK, FClK and data

| term_*<2:0> | LVDS Internal Termination |
| - | - |
| 000 | termination disabled |
| 001 | 260Ω |
| 010 | 150Ω |
| 011 | 94Ω |
| 100 | 125Ω |
| 101 | 80Ω |
| 110 | 66Ω |
| 111 | 55Ω |

v04.1015

<!-- image -->

<!-- image -->

## power Mode Control

| Name | Description | Default | D15 | D14 D13 | D12 | D11 | D10 | D9 D8 | D7 | D6 | D5 | D4 | D3 | D2 | D1 D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| sleep4_ch <4:1> | Channel-specific sleep mode for a Quad Channel setup. | Inactive |  |  |  |  |  |  |  |  |  | X | X | X | X |  |
| sleep2_ch <2:1> | Channel-specific sleep mode for a Dual Channel setup. | Inactive |  |  |  |  |  |  |  | X |  | X |  |  |  |  |
| sleep1_ch1 | Channel-specific sleep mode for a single Channel setup. | Inactive |  |  |  |  |  |  | X |  |  |  |  |  |  | 0x0F |
| sleep | Go to sleep-mode. | Inactive |  |  |  |  |  | X |  |  |  |  |  |  |  |  |
| pd | Go to power-down. | Inactive |  |  |  |  |  | X |  |  |  |  |  |  |  |  |
| pd_pin_cfg <1:0> | Configures the PD pin function. | PD pin configured for power-down mode |  |  |  | X | X |  |  |  |  |  |  |  |  |  |
| lvds_pd_ mode | Controls LvDs power down mode | High z-mode |  |  |  |  |  |  |  |  |  |  |  |  | X | 0x52 |

the HMCAD1520 device has several modes for power management, from sleep modes with short start up time to full power down with extremely low power dissipation. there are two sleep modes, both with the LvDs clocks (FCLK, LCLK) running, such that the synchronization with the receiver is maintained. the first is a light sleep mode (sleep*\_ ch) with short start up time, and the second a deep sleep mode (sleep) with the same start up time as full power down.

setting sleep4\_ch&lt;n&gt; = '1' sets channel &lt;n&gt; in a Quad Channel setup in sleep mode, setting sleep2\_ch&lt;n&gt; = '1' sets channel &lt;n&gt; in a Dual Channel setup in sleep mode and at last setting sleep1\_ch1 = '1' sets the ADC channel in a single Channel setup in sleep mode. this is a light sleep mode with short start up time.

setting sleep = '1', puts all channels to sleep, but keeps FCLK and LCLK running to maintain LvDs synchronization. the start up time is the same as for complete power down. Power consumption is significantly lower than for setting all channels to sleep by using the sleep*\_Channel register.

setting pd = '1' completely powers down the chip, including the band-gap reference circuit. start-up time from this mode is significantly longer than from the sleep*\_Channel mode. the synchronization with the LvDs receiver is lost since LCLK and FCLK outputs are put in high-Z mode.

setting pdn\_pin\_cfg&lt;1:0&gt; = 'x1' configures the circuit to enter sleep channel mode (all channels off) when the PD pin is set high. this is equal to setting all channels to sleep by using sleep*\_ch. the channels can not be powered down separately using the PD pin. setting pdn\_pin\_cfg&lt;1:0&gt; = '10' configures the circuit to enter (deep) sleep mode when the PD pin is set high (equal to setting sleep='1'). When pdn\_pin\_cfg &lt;1:0&gt;= '00', which is the default, the circuit enters the power down mode when the PD pin is set high.

the lvds\_pd\_mode register configures whether the LvDs data output drivers are powered down or kept alive in sleep and sleep channel modes. LCLK and FCLK drivers are not affected by this register, and are always on in sleep and sleep channel modes. If lvds\_pd\_mode is set low (default), the LvDs output is put in high Z mode, and the driver is completely powered down. If lvds\_pd\_mode is set high, the LvDs output is set to constant 0, and the driver is still on during sleep and sleep channel modes.

v04.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

<!-- image -->

## programmable gain

| Name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 | D8 | D7 | D6 |  | D5 | D4 D3 D2 | D1 | D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| coarse_gain _cfg | Configures the coarse gain setting | x-gain enabled |  |  |  |  |  |  |  |  |  |  |  |  |  |  | X | 0x33 |
| fine_gain_en | enable use of fine gain. | Disabled |  |  |  |  |  |  |  |  |  |  |  |  |  | X |  |  |
| cgain4_ch1 <3:0> | Programmable coarse gain channel 1 in a Quad Channel setup. | 1x gain |  |  |  |  |  |  |  |  |  |  |  |  | X X | X | X |  |
| cgain4_ch2 <3:0> | Programmable coarse gain channel 2 in a Quad Channel setup. | 1x gain |  |  |  |  |  |  |  |  | X | X | X | X |  |  |  | 0x2A |
| cgain4_ch3 <3:0> | Programmable coarse gain channel 3 in a Quad Channel setup. | 1x gain |  |  |  |  | X | X | X | X |  |  |  |  |  |  |  | 0x2A |
| cgain4_ch4 <3:0> | Programmable coarse gain channel 4 in a Quad Channel setup. | 1x gain | X | X | X | X |  |  |  |  |  |  |  |  |  |  |  |  |
| cgain2_ch1 <3:0> | Programmable coarse gain channel 1 in a Dual Channel setup. | 1x gain |  |  |  |  |  |  |  |  |  |  |  |  | X X | X | X | 0x2B |
| cgain2_ch2 <3:0> | Programmable coarse gain channel 2 in a Dual Channel setup. | 1x gain |  |  |  |  |  |  |  |  | X | X | X | X |  |  |  | 0x2B |
| cgain1_ch1 <3:0> | Programmable coarse gain channel 1 in a single Channel setup. | 1x gain |  |  |  |  | X | X | X | X |  |  |  |  |  |  |  |  |
| fgain_ branch1<6:0> | Programmable fine gain for branch1. | 1x / 0dB gain |  |  |  |  |  |  |  |  | X | X | X |  | X X | X | X |  |
| fgain_ branch2<6:0> | Programmable fine gain for branch 2. | 1x / 0dB gain |  | X | X | X | X | X | X | X |  |  |  |  |  |  |  | 0x34 |
| fgain_ branch3<6:0> | Programmable fine gain for branch 3. | 1x / 0dB gain |  |  |  |  |  |  |  |  |  | X X | X |  | X X | X | X |  |
| fgain_ branch4<6:0> | Programmable fine gain for branch 4. | 1x / 0dB gain |  | X | X | X | X | X | X | X |  |  |  |  |  |  |  | 0x35 |
| fgain_ branch5<6:0> | Programmable fine gain for branch 5. | 1x / 0dB gain |  |  |  |  |  |  |  |  |  | X X | X | X | X | X | X |  |
| fgain_ branch6<6:0> | Programmable fine gain for branch 6. | 1x / 0dB gain |  | X | X | X | X | X | X | X |  |  |  |  |  |  |  | 0x36 |
| fgain_ branch7<6:0> | Programmable fine gain for branch 7 . | 1x / 0dB gain |  |  |  |  |  |  |  |  |  | X X | X | X | X | X | X |  |
| fgain_ branch8<6:0> | Programmable fine gain for branch 8. | 1x / 0dB gain |  | X | X | X | X | X | X | X |  |  |  |  |  |  |  | 0x37 |

the device includes a digital programmable gain in addition to the Full-scale control. the programmable gain of each channel can be individually set using a four bit code, indicated as cgain*&lt;3:0&gt;.  the gain is configured by the register cgain\_cfg, when cgain\_cfg equals '0' a gain in dB steps is enabled as defined in table 22 otherwise if cgain\_cfg equals '1' the gain is defined by table 23.

v04.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

v04.1015

<!-- image -->

table 22: gain Setting - dB step

| cgain_cfg | cgain*<3:0> | Implemented gain [dB] |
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

table 23: gain Setting - x step

| cgain_cfg | cgain*<3:0> | Implemented gain factor [x] |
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

there is a digital fine gain implemented for each ADC branch to adjust the fine gain errors between the branches. the gain is controlled by fgain\_branch* as defined in table 24. For the high speed interleaved modes, there will be no missing codes when using digital fine gain, due to higher resolution internally (1 bit).

to enable the fine gain function the register bit fi ne\_gain\_en has to be activated, set to '1'.

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

<!-- image -->

## table 24: Fine gain Setting

| fgain_branchx<6:0> | fgain_branchx<6:0> | fgain_branchx<6:0> | fgain_branchx<6:0> | fgain_branchx<6:0> | fgain_branchx<6:0> | fgain_branchx<6:0> | Arithmetic Function | Implemented Gain (x) | Gain (dB) |
| - | - | - | - | - | - | - | - | - | - |
| 0 | 1 | 1 | 1 | 1 | 1 | 1 | oUt = (1 + 2 -8 + 2 -9 + 2- 10 + 2 -11 + 2 -12 + 2 -13 ) * In | 1.0077 | 0.0665 |
| 0 | 1 | 1 | 1 | 1 | 1 | 0 | oUt = (1 + 2 -8 + 2 -9 + 2 -10 + 2 -11 + 2 -12 ) * In | 1.0076 | 0.0655 |
| 0 | 1 | 1 | 1 | 1 | 0 | 1 | oUt = (1 + 2 -8 + 2 -9 + 2 -10 + 2 -11 + 2 -13 ) * In | 1.0074 | 0.0644 |
| 0 | 1 | 1 | 1 | 1 | 0 | 0 | oUt = (1 + 2 -8 + 2 -9 + 2 -10 + 2 -11 ) * In | 1.0073 | 0.0634 |
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | oUt = (1 + 2 -12 + 2 -13 ) * In | 1.0004 | 0.0031 |
| 0 | 0 | 0 | 0 | 0 | 1 | 0 | oUt = (1 + 2 -12 ) * In | 1.0002 | 0.0021 |
| 0 | 0 | 0 | 0 | 0 | 0 | 1 | oUt = (1 + 2 -13 ) * In | 1.0001 | 0.0010 |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | oUt = In | 1.0000 | 0.0000 |
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | oUt = In | 1.0000 | 0.0000 |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | oUt = (1 - 2 -13 ) * In | 0.9999 | -0.0011 |
| 1 | 1 | 1 | 1 | 1 | 0 | 1 | oUt = (1 - 2 -12 ) * In | 0.9998 | -0.0021 |
| 1 | 1 | 1 | 1 | 1 | 0 | 0 | oUt = (1 - 2 -12 - 2 -13 ) * In | 0.9996 | -0.0032 |
| 1 | 0 | 0 | 0 | 0 | 1 | 1 | oUt = (1 - 2 -8 - 2 -9 - 2 -10 - 2 -11 ) * In | 0.9927 | -0.0639 |
| 1 | 0 | 0 | 0 | 0 | 1 | 0 | oUt = (1 - 2 -8 - 2 -9 - 2 -10 - 2 -11 - 2 -13 ) * In | 0.9926 | -0.0649 |
| 1 | 0 | 0 | 0 | 0 | 0 | 1 | oUt = (1 - 2 -8 - 2 -9 - 2 -10 - 2 -11 - 2 -12 ) * In | 0.9924 | -0.0660 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | oUt = (1 - 2 -8 - 2 -9 - 2 -10 - 2 -11 - 2 -12 - 2 -13 ) * In | 0.9923 | -0.0670 |

## Analog input invert

| Name | Description | Default | D15 | D14 | D13 D12 | D11 | D10 | D9 | D8 | D7 | D6 | D5 | D4 D3 | D2 | D1 | D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| invert4_ch <4:1> | Channel specific swapping of the analog input signal for a Quad Channel setup. | IPx is positive input |  |  |  |  |  |  |  |  |  | X | X | X | X |  |  |
| invert2_ch <2:1> | Channel specific swapping of the analog input signal for a Dual Channel setup. | IPx is positive input |  |  |  |  |  |  |  |  |  | X | X |  |  |  | 0x24 |
| invert1_ch1 | Channel specific swapping of the analog input signal for a single Channel setup. | IPx is positive input |  |  |  |  |  |  |  | X |  |  |  |  |  |  |  |

the IPx pin represents the positive analog input pin, and Inx represents the negative (complementary) input. setting the bits marked invertx\_ch&lt;n:1&gt; (individual control for each channel) causes the inputs to be swapped. Inx would then represent the positive input, and IPx the negative input.

v04.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

<!-- image -->

## lvdS test patterns

| Name | Description | Default | D15 | D14 | D13 | D12 | D11 | D10 | D9 D8 |  | D7 | D6 | D5 | D4 | D3 | D2 | D1 | D0 | Hex Address |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| en_ramp | enables a repeating full-scale ramp pattern on the outputs. | Inactive |  |  |  |  |  |  |  |  | X | 0 | 0 |  |  |  |  |  | 0x25 |
| dual_ custom_pat | enable the mode wherein the output toggles between two defined codes. Inactive |  |  |  |  |  |  |  |  |  | 0 | X | 0 |  |  |  |  |  | 0x25 |
| single_ custom_pat | enables the mode wherein the output is a constant specified code. | Inactive |  |  |  |  |  |  |  |  | 0 | 0 | X |  |  |  |  |  | 0x25 |
| bits_custom1 <15:0> | Bits for the single custom pattern and for the first code of the dual custom pattern. <0> is the LsB. | 0x0000 | X | X | X | X | X | X X | X | X | X | X | X | X | X | X | X |  | 0x26 |
| bits_custom2 <15:0> | Bits for the second code of the dual custom pattern. | 0x0000 | X | X | X | X | X | X | X X | X | X | X | X | X | X | X | X |  | 0x27 |
| pat_deskew | enable deskew pattern mode. | Inactive |  |  |  |  |  |  |  |  |  |  |  |  |  | 0 | X |  | 0x45 |
| pat_sync | enable sync pattern mode. | Inactive |  |  |  |  |  |  |  |  |  |  |  |  |  | X |  | 0 | 0x45 |

to ease the LvDs synchronization setup of HMCAD1520, several test patterns can be set up on the outputs. normal ADC data are replaced by the test pattern in these modes. setting en\_ramp to '1' sets up a repeating full-scale ramp pattern on all data outputs. the ramp starts at code zero and is increased 1LsB every clock cycle. It returns to zero code and starts the ramp again after reaching the full-scale code.

A constant value can be set up on the outputs by setting single\_custom\_pat to '1', and programming the desired value in bits\_custom1&lt;15:0&gt;. In this mode, bits\_custom1&lt;15:0&gt; replaces the ADC data at the output, and is controlled by LsB-first and MsB-first modes in the same way as normal ADC data are.

the device may also be set up to alternate between two codes by programming dual\_custom\_pat to  '1'.  the two codes are the contents of bits\_custom1&lt;15:0&gt; and bits\_custom2&lt;15:0&gt;.

since bit\_custom*&lt;15:0&gt; is a 16 bit word there will be a truncation at the LsB side when using less than 16 bits in the LvDs output word. If 12-bit output is selected bit &lt;15:4&gt; will be used, if 14-bit output is used bit &lt;15:2&gt; will be used and if dual 8-bit is selected bit&lt;15:8&gt; will be put on the LvDs 'A' output and bit &lt;7:0&gt; will be put on the LvDs 'B' output.

two preset patterns can also be selected:

1. Deskew pattern: set using pat\_deskew, this mode replaces the ADC output with a pattern consisting of alternating zeros and ones - MsB will be a zero. For a 12-bit output the pattern will be: '010101010101'
2. sync pattern:  set using pat\_sync, the normal ADC word is in this mode replaced by a fixed synchronization pattern where the output word is split in two and the upper part of the word is ones and the lower part is zeros. For a 12-bit output the pattern will be:  '111111000000'.

note: only one of the above patterns should be selected at the same time.

v04.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

<!-- image -->

## theory of operation

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

table 25: Quad Channel Mode

HMCAD1520  is  a  Multi-Mode  high-speed,  CMos ADC,  consisting  of  8  ADC  branches,  configured  in different channel modes, using interleaving to achieve high speed sampling. For all practical purposes, the device can be considered to contain 4 ADCs. Fine gain is adjusted for each of the eight branches separately.

HMCAD1520  utilizes  a  LvDs  output,  described  in 'register Description, LvDs output Configuration and Control'.  the  clocks  needed  (FCLK,  LCLK)  for  the LvDs interface are generated by an internal PLL.

the HMCAD1520 operate from one clock input, which can  be  differential  or  single  ended.  the  sampling clocks  for  each  of  the  four  channels  are  generated from the clock input using a carefully matched clock buffer tree. Internal clock dividers are utilized to control the clock for each ADC during interleaving. the clock tree is controlled by the Mode of operations.

HMCAD1520  uses  internally  generated  references. the differential reference value is 1v. this results in a  differential  input  of  -1v  to  correspond  to  the  zero code  of  the  ADC,  and  a  differential  input  of  +1v  to correspond to the maximum code.

the ADC employs a Pipeline converter architecture. each  Pipeline  stage  feeds  its  output  data  into  the digital error correction logic, ensuring excellent differential linearity and no missing codes.

HMCAD1520  operates  from  two  sets  of  supplies and  grounds.  the  analog  supply  and  ground  set  is identified as AvDD and Avss, while the digital set is identified by DvDD and Dvss.

## Interleaving Effects and Sampling Order

Interleaving ADCs will generate interleaving artifacts caused by gain, offset and timing mismatch between the  ADC branches. the design of HMCAD1520 has been  optimized  to  minimize  these  effects.  It  is  not possible,  though,  to  eliminate  mismatch,  such  that additional compensation may be needed. the internal digital fine gain control may be used to compensate for  gain  errors  between  the  ADC  branches.  Due  to the  optimization  of  HMCAD1520  there  is  not  a  oneto-one correspondence between the sampling order, LvDs  output  order  and  the  branch  number.  tables 25, 26 and 27 give an overview of the corresponding branches, LvDs outputs and sampling order for the different high speed modes.

| Channel # | Sampling order | LVDS output | Fine gain branch |
| - | - | - | - |
| 1 | 1 | D1A | 1 |
| 1 | 2 | D1B | 2 |
| 2 | 1 | D2A | 3 |
| 2 | 2 | D2B | 4 |
| 3 | 1 | D3A | 5 |
| 3 | 2 | D3B | 6 |
| 4 | 1 | D4A | 7 |
| 4 | 2 | D4B | 8 |

table 26: dual Channel Mode

| Channel # | Sampling order | LVDS output | Fine gain branch |
| - | - | - | - |
| 1 | 1 | D1A | 1 |
| 1 | 2 | D1B | 3 |
| 1 | 3 | D2A | 2 |
| 1 | 4 | D2B | 4 |
| 2 | 1 | D3A | 5 |
| 2 | 2 | D3B | 7 |
| 2 | 3 | D4A | 6 |
| 2 | 4 | D4B | 8 |

table 27: Single Channel Mode

| Channel # | Sampling order | LVDS output | Fine gain branch |
| - | - | - | - |
| 1 | 1 | D1A | 1 |
| 1 | 2 | D1B | 6 |
| 1 | 3 | D2A | 2 |
| 1 | 4 | D2B | 5 |
| 1 | 5 | D3A | 8 |
| 1 | 6 | D3B | 3 |
| 1 | 7 | D4A | 7 |
| 1 | 8 | D4B | 4 |

## Precision Mode

In precision mode the resolution of each ADC channel is increased from 12 bits to 14 bits. In order to get the additional performance, the LvDs outputs have to be set up in 14, 16 or dual 8-bit configuration.

When digital fine gain (registers 34-37hex) is used in precision mode, the mapping between ADC channel and ADC branch in table 28 should be used.

v04.1015

table 28: overview of Fine

<!-- image -->

<!-- image -->

## gain usage in precision Mode

| Channel # | LVDS output | Fine gain branch |
| - | - | - |
| 1 | D1A, (D1B) | 1 |
| 2 | D2A, (D2B) | 3 |
| 3 | D3A, (D3B) | 5 |
| 4 | D4A, (D4B) | 7 |

## Analog Input

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->

the analog input to HMCAD1520 is a switched capacitor track-and-hold amplifier optimized for differential operation. operation at common mode voltages at mid supply  is  recommended  even  if  performance  will  be good for the ranges specified. the vCM pin provides a voltage suitable as common mode voltage reference. the  internal buffer for  the  vCM  voltage  can  be switched off, and driving capabilities can be changed programming the ext\_vcm\_bc&lt;1:0&gt; register.

Figure 13: Input configuration

<!-- image -->

Figure  13  shows  a  simplified  drawing  of  the  input network. the signal source must have sufficiently low output impedance to charge the sampling capacitors within one clock cycle. A small external resistor (e.g. 22 ohm) in series with each input is recommended as it helps reducing transient currents and dampens ringing behavior. A small differential shunt capacitor at the chip side of the resistors may be used to provide dynamic charging currents and may improve performance. the resistors form a low pass filter with the capacitor, and values must therefore be determined by requirements for the application.

## DC-Coupling

Figure  14  shows  a  recommended  configuration  for DC-coupling.  note  that  the  common  mode  input voltage  must  be  controlled  according  to  specified values.  Preferably,  the  CM\_eXt  output  should  be used as reference to set the common mode voltage.

Figure 14: DC coupled input

the input amplifier could be inside a companion chip or it could be a dedicated amplifier. several suitable single ended to differential driver amplifiers exist in the market.  the  system  designer  should  make  sure  the specifications of the selected amplifier is adequate for the total system, and that driving capabilities comply with HMCAD1520 input specifications.

Detailed configuration and usage instructions must be found in the documentation of the selected driver, and the values given in figure 14 must be varied according to the recommendations for the driver.

## AC-Coupling

Figure 15: transformer coupled input

<!-- image -->

A  signal  transformer  or  series  capacitors  can  be used  to  make  an  AC-coupled  input  network.  Figure 15  shows  a  recommended  configuration  using  a transformer. Make sure that a transformer with sufficient linearity is selected, and that the bandwidth of  the  transformer  is  appropriate.  the  bandwidth should exceed the sampling rate of the ADC with at least  a  factor  of  10.  It  is  also  important  to  minimize phase mismatch between the differential ADC inputs for good HD2 performance. this type of transformer coupled  input  is  the  preferred  configuration  for  high frequency  signals  as  most  differential  amplifiers  do not have adequate performance at high frequencies.

v04.1015

<!-- image -->

<!-- image -->

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

Magnetic coupling between the transformers and PCB traces may impact channel crosstalk, and must hence be taken into account during PCB layout.

If the input signal is traveling a long physical distance from the signal source to the transformer (for example a  long  cable),  kick-backs  from  the  ADC  will  also travel  along  this  distance.  If  these  kick-backs  are not  terminated  properly  at  the  source  side,  they  are reflected and will add to the input signal at the ADC input.  this  could  reduce  the  ADC  performance.  to avoid this effect, the source must effectively terminate the ADC kick-backs, or the traveling distance should be very short.

Figure 16: AC coupled input

<!-- image -->

Figure 16 shows AC-coupling using capacitors. resistors from the CM\_eXt output, rCM, should be used to bias the differential input signals to the correct voltage.  the  series  capacitor,  CI,  form  the  highpass pole with these resistors, and the values must therefore be determined based on the requirement to the high-pass cut-off frequency.

note that start Up time from sleep Mode and Power Down Mode will be affected by this filter as the time required to charge the series capacitors is dependent on the filter cut-off frequency.

## Clock Input and Jitter Considerations

typically high-speed ADCs use both clock edges to generate internal timing signals. In HMCAD1520 only the rising edge of the clock is used. Hence, input clock duty cycles between 30% and 70% are acceptable.

the input clock can be supplied in a variety of formats. the clock pins are AC-coupled internally, hence a wide common mode voltage range is accepted. Differential clock sources such as LvDs, LvPeCL or differential sine wave can be utilized. LvDs/LvPeCL clock signals must be appropriately terminated as close as possible to  the  ADC  clock  input  pins.  For  CMos  inputs,  the CLKn pin  should  be  connected  to  ground,  and  the CMos  clock  signal  should  be  connected  to  CLKP. CMos inputs are not recommended above 200MHz. For  differential  sine  wave  clock  input  the  amplitude must be at least +/- 0.8 vpp. no additional configuration is needed to set up the clock source format.

the quality of the input clock is extremely important for high-speed, high-resolution ADCs. the contribution to snr from clock jitter with a full scale signal at a given frequency is shown in equation 1.

<!-- formula-not-decoded -->

where  f In is  the  signal  frequency,  and ε t  is  the  total rms jitter measured in seconds. the rms jitter is the total of all jitter sources including the clock generation circuitry, clock distribution and internal ADC circuitry.

For applications where jitter may limit the obtainable performance, it is of utmost importance to limit the clock jitter. this can be obtained by using precise and stable clock references (e.g. crystal oscillators with good jitter specifications)  and  make  sure  the  clock  distribution is  well  controlled.  It  might  be  advantageous  to  use analog power and ground planes to ensure low noise on the supplies to all circuitry in the clock distribution. It is of utmost importance to avoid crosstalk between the ADC output bits and the clock and between the analog input signal and the clock since such crosstalk often results in harmonic distortion.

the jitter performance is improved with reduced rise and fall times of the input clock. Hence, optimum jitter performance is obtained with LvDs or LvPeCL clock with fast edges. CMos and sine wave clock inputs will result in slightly degraded jitter performance.

If  the  clock  is  generated  by  other  circuitry,  it  should be re-timed with a low jitter master clock as the last operation before it is applied to the ADC clock input.

## LVDS output frequencies

the relationship between LvDs bitrate and sampling frequency is:

LvDsbitrate = Fs/nb * n\_lvds

Where:

Fs is the sampling frequency.

n\_lvds is number of output bits on the LvDs interface.

nb is given by:

v04.1015

<!-- image -->

v04.1015

<!-- image -->

single channel mode: 8

Dual channel mode: 4

Quad channel mode: 2

If the input clock divider is used Fs is given by:

Fs = F\_clk / clock divide factor

the LCLK frequency is given by:

F\_lclk = LvDsBitrate/2

## Application usage example

this section gives an overview on how HMCAD1520 can be used in an application utilizing all active modes with  a  single  clock  source.  the  example  assumes that  a  low  jitter  500MHz  clock  source  is  applied.  A differential clock should be used, and can be generated from a single ended low jitter crystal oscillator, using a transformer or balun in conjunction with ac-coupling to convert from single ended to differential signal.

since the resolution is 12 bits in the high speed modes and 14 bits in precision mode, it will be an advantage to set the LvDs outputs to 14 or 16 bits to avoid changing the LvDs interface when going from one of the high speed modes to precision mode or vice versa. the extra bits added in the LsB position of the transferred word can simply be removed in the receiver. In this example 14 bit LvDs is chosen.

## Start-up Initialization

the start-up sequence will be as follows:

- Apply power
- Apply reset (resetn low, then high, or sPI command 0x00 0x0001)
- set power down (PD pin high or sPI command 0x0F 0x0200)
- set 14bit LvDs output mode (sPI command 0x53 0x0002)
- set LvDs bit clock phase (phase\_ddr, register 0x42)) if other than default must be used (depends on the receiver).
- select operating mode, for instance dual channel high speed mode, and clock divider factor (sPI command 0x31 0x0102).
- set active mode (PD pin low or sPI command 0x0F 0x0000)
- select analog inputs, for instance input 1 on channel 1 and input 3 on channel 2 (sPI commands 0x3A 0202 and 0x3B 0808)

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

## Change Mode

When changing operational mode, power down must be activated due to internal synchronization routines. A typical mode change will then be like this:

- set power down (PD pin high or sPI command 0x0F 0x0200)
- Change mode to for example single channel mode (sPI command 0x31 0x0001)
- set active mode (PD pin low or sPI command 0x0F 0x0000)
- select analog inputs, for instance Input 1 (sPI commands 0x3A 0202 and 0x3B 0202)

table 29 gives an overview of the operational modes in  this  example  and  the  sPI  commands to apply for each mode.

table 29: overview of operating Modes and Setup Conditions

| Operating mode | Sampling speed [MSPS] | Clock divider factor | SPI command for mode selection and clock divider |
| - | - | - | - |
| single channel | 500 | 1 | 0x31 0x0001 |
| Dual channel | 250 | 2 | 0x31 0x0102 |
| Quad channel | 125 | 4 | 0x31 0x0204 |
| Quad channel Precision | 62.5 | 8 | 0x31 0x0308 |

## Select Analog Input

When  an  operational  mode  is  selected,  the  analog inputs can be changed 'on-the-fly'. to change analog input  one  merely  have  to  apply  the  dedicated  sPI commands. the change will occur instantaneously at the end of each sPI command.

## table 30: example of Some Analog input Selections

| Operating mode | Signal input selection | SPI commands |
| - | - | - |
| single channel | IP4/In4 | 0x3A 1010, 0x3B 1010 |
| Dual channel | Ch1: IP2/In2 Ch2: IP3/In3 | 0x3A 0404, 0x3B 0808 |
| Quad channel | Ch1: IP4/In4 Ch2: IP3/In3 Ch3: IP2/In2 Ch4: IP1/In1 | 0x3A 1008, 0x3B 0402 |
| Quad channel Precision | Ch1: IP1/In1 Ch2: IP2/In2 Ch3: IP3/In3 Ch4: IP4/In4 | 0x3A 0204, 0x3B 0810 |

<!-- image -->

<!-- image -->

## outline drawing

<!-- image -->

table 28: 7x7 mm QFn 48 pin (lp7) dimensions

| symbol | Millimeter | Millimeter | Millimeter | Inch | Inch | Inch |
| - | - | - | - | - | - | - |
| symbol | Min | typ | Max | Min | typ | Max |
| A | 0.8 | 0.9 | 1 | 0.031 | 0.035 | 0.039 |
| A1 | 0 | 0.02 | 0.05 | 0 | 0.0008 | 0.002 |
| A2 | 0.2 | 0.2 | 0.2 | 0.008 | 0.008 | 0.008 |
| b | 0.18 | 0.25 | 0.3 | 0.007 | 0.01 | 0.012 |
| D | 7.00 bsc | 7.00 bsc | 7.00 bsc | 0.276 bsc | 0.276 bsc | 0.276 bsc |
| D2 | 5.15 | 5.3 | 5.4 | 0.203 | 0.209 | 0.213 |
| L | 0.3 | 0.4 | 0.5 | 0.012 | 0.016 | 0.02 |
| e | 0.50 bsc | 0.50 bsc | 0.50 bsc | 0.020 bsc | 0.020 bsc | 0.020 bsc |
| F | 0.2 |  |  | 0.008 |  |  |

## package information

| Part Number | Package Body Material | Lead Finish | MSL [1] | Package Marking [2] |
| - | - | - | - | - |
| HMCAD1520 | roHs-compliant Low stress Injection Molded Plastic | 100% matte sn | Level 2A | HAD1520 XXXX |

v0 4.1015

## HigH Speed Multi-Mode 8/12/14-Bit 1000/640/105 MSpS A/d Converter

<!-- image -->