<!-- lastmod 2017-06-27 -->
<!-- image -->

## Typical Applications

The HMC625BLP5E is ideal for:

- Cellular/3G Infrastructure
- WiBro / WiMAX / 4G
- Microwave Radio &amp; VSAT
- Test Equipment and Sensors
- IF &amp; RF Applications

## Functional Diagram

<!-- image -->

## HMC625BLP5E

v02.0616

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL VARIABLE GAIN AMPLIFIER, DC - 5 GHz

## Features

- -13.5 to +18 Gain Control in 0.5 dB Steps

Power-up State Selection

High Output IP3: +32 dBm

TTL/CMOS Compatible

Serial, Parallel, or latched Parallel Control

±0.25 dB Typical Gain Step Error

Single +5V Supply

32 Lead 5x5 mm SMT Package: 25 mm 2

## General Description

The HMC625BLP5E is a digitally controlled variable gain amplifier which operates from DC to 5 GHz, and can be programmed to provide anywhere from 13.5 dB attenuation, to 18 dB of gain, in 0.5 dB steps.  The HMC625BLP5E  delivers  noise  figure  of  6  dB  in  its maximum gain state, with output IP3 of up to +32 dBm in any state.  The dual mode control interface is CMOS/ TTL compatible, and accepts either a three wire serial input or a 6 bit parallel word.  The HMC625BLP5E also features a user selectable power up state and a serial output port for cascading other Hittite serial controlled components.  The  HMC625BLP5E  is  housed  in  a RoHS compliant 5x5 mm QFN leadless package, and requires no external matching components.

## Electrical Specifications, T A = +25° C, 50 Ohm System, Vdd= +5V, Vs= +5V

| Parameter | Frequency | Min. | Typ. | Max. | Units |
| - | - | - | - | - | - |
| Gain (Maximum Gain State) | DC - 3.0 GHz 3.0 - 5.0 GHz | 13 5 | 18 13 |  | dB dB |
| Gain Control Range |  |  | 31.5 |  | dB |
| Input Return Loss | DC - 5.0 GHz |  | 15 |  | dB |
| Output Return Loss | DC - 5.0 GHz |  | 10 |  | dB |
| Gain Accuracy: (Referenced to Maximum Gain State) All Gain States | DC - 0.8 GHz 0.8 - 5.0 GHz | ± (0.10 + 5% of Gain Setting) Max. ± (0.30 + 3% of Gain Setting) Max. | ± (0.10 + 5% of Gain Setting) Max. ± (0.30 + 3% of Gain Setting) Max. | ± (0.10 + 5% of Gain Setting) Max. ± (0.30 + 3% of Gain Setting) Max. | dB dB |
| Output Power for 1dB Compression | DC - 3.0 GHz 3.0 - 5.0 GHz | 16 13 | 19 16 |  | dBm dBm |
| Output Third Order Intercept Point (Two-Tone Output Power= 0 dBm Each Tone, 1 MHz Spacing) | DC - 5.0 GHz |  | 32 |  | dBm |
| Noise Figure | 900 MHz |  | 6 |  | dB |
| Total Supply Current (Idd + Is) | DC - 5.0 GHz | 60 | 87.5 | 100 | mA |

<!-- image -->

## Maximum Gain vs. Frequency

<!-- image -->

Input Return Loss (Only Major States are Shown)

<!-- image -->

## HMC625BLP5E

v02.0616

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL VARIABLE GAIN AMPLIFIER, DC - 5 GHz

Normalized Attenuation

(Only Major States are Shown)

<!-- image -->

Output Return Loss (Only Major States are Shown)

<!-- image -->

<!-- image -->

Bit Error vs. Frequency (Only Major States are Shown)

<!-- image -->

Normal Relative Phase vs. Frequency (Only Major States are Shown)

<!-- image -->

Output IP3 vs. Attenuation Settings (Only Major States are Shown)

<!-- image -->

## HMC625BLP5E

v02.0616

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL VARIABLE GAIN AMPLIFIER, DC - 5 GHz

Bit Error vs. Attenuation State

<!-- image -->

Step Error vs. Frequency (Only Major States are Shown)

<!-- image -->

<!-- image -->

## Serial Control Interface

The HMC625BLP5E contains a 3-wire SPI compatible digital interface (SERIN, CLK, LE). It is activated when P/S is  kept  high.  The  6-bit  serial  word  must  be  loaded  MSB  first.  The  positive-edge  sensitive  CLK  and  LE  requires clean transitions. If mechanical switches were used, sufficient debouncing should be provided. When LE is high, 6-bit data in the serial input register is transferred to the attenuator. When LE is high CLK is masked to prevent data transition during output loading.

When P/S is  low,  3-wire  SPI  interface  inputs  (SERIN,  CLK,  LE)  are  disabled  and  serial  input  register  is  loaded asynchronously with parallel digital inputs (D0-D5). When LE is high, 6-bit parallel data is transferred to the attenuator.

For all modes of operations, the DVGA state will stay constant while LE is kept low.

<!-- image -->

<!-- image -->

| Parameter | Typ. |
| - | - |
| Min. serial period, t SCK | 100 ns |
| Control set-up time, t CS | 20 ns |
| Control hold-time, t CH | 20 ns |
| LE setup-time, t LN | 10 ns |
| Min. LE pulse width, t LEW | 10 ns |
| Min LE pulse spacing, t LES | 630 ns |
| Serial clock hold-time from LE, t CKN | 10 ns |
| Hold Time t PH | 0 ns |
| Latch Enable Minimum width, t LEN | 10 ns |
| Setup Time, t PS | 2 ns |

## Timing Diagram (Latched Parallel Mode)

<!-- image -->

## Parallel Mode (Direct Parallel Mode &amp; Latched Parallel Mode)

Note: The parallel mode is enabled when P/S is set to low.

Direct Parallel Mode - The attenuation state is changed by the Control Voltage Inputs directly. The LE (Latch Enable) must be at a logic high to control the attenuator in this manner.

Latched Parallel Mode - The attenuation state is selected using the Control Voltage Inputs and set while the LE is in the Low state. The attenuator will not change state while LE is Low. Once all Control Voltage Inputs are at the desired states the LE is pulsed. See timing diagram above for reference.

## HMC625BLP5E

v02.0616

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL VARIABLE GAIN AMPLIFIER, DC - 5 GHz

<!-- image -->

## Power-Up States

If LE is set to logic LOW at power-up, the logic state of PUP1 and PUP2 determines the power-up state of the part per PUP truth table. If the LE is set to logic HIGH at power-up, the logic state of D0-D5 determines the power-up state of the part per truth table. The DVGA latches  in  the  desired  power-up  state  approximately 200 ms after power-up.

## Power-On Sequence

The  ideal  power-up  sequence  is:  GND,  Vdd,  digital inputs,  RF  inputs.  The  relative  order  of  the  digital inputs are not important as long as they are powered after Vdd / GND

## Absolute Maximum Ratings

| RF Input Power [1] | 11.5 dBm (T = +85 °C) |
| - | - |
| Digital Inputs (Reset, Shift Clock, Latch Enable & Serial Input) | -0.5 to Vdd +0.5V |
| Bias Voltage (Vdd) | 5.6V |
| Collector Bias Voltage (Vcc) | 5.5V |
| Channel Temperature | 150 °C |
| Continuous Pdiss (T = 85 °C) (derate 8.4 mW/°C above 85 °C) [2] | 0.546W |
| Thermal Resistance [3] | 119 °C/W |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -40 to +85 °C |
| ESD Sensitivity (HBM) | Class 1A |

## Bias Voltage

| Vdd (V) | Idd (Typ.) (mA) |
| - | - |
| 5V | 2.5 |
| Vs (V) | Is (Typ.) (mA) |
| 5V | 85 |

## HMC625BLP5E

v02.0616

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL VARIABLE GAIN AMPLIFIER, DC - 5 GHz

## PUP Truth Table

| LE | PUP1 | PUP2 | Gain Relative to Maximum Gain |
| - | - | - | - |
| 0 | 0 | 0 | -31.5 |
| 0 | 1 | 0 | -24 |
| 0 | 0 | 1 | -16 |
| 0 | 1 | 1 | Insertion Loss |
| 1 | X | X | 0 to -31.5 dB |

Note:  The  logic  state  of  D0  -  D5  determines  the power-up state per truth table shown below when LE is high at power-up.

## Truth Table

| Control Voltage Input | Control Voltage Input | Control Voltage Input | Control Voltage Input | Control Voltage Input | Control Voltage Input | Gain |
| - | - | - | - | - | - | - |
| D5 | D4 | D3 | D2 | D1 | D0 | Relative to Maximum Gain |
| High | High | High | High | High | High | 0 dB |
| High | High | High | High | High | Low | -0.5 dB |
| High | High | High | High | Low | High | -1 dB |
| High | High | High | Low | High | High | -2 dB |
| High | High | Low | High | High | High | -4 dB |
| High | Low | High | High | High | High | -8 dB |
| Low | High | High | High | High | High | -16 dB |
| Low | Low | Low | Low | Low | Low | -31.5 dB |

Any combination of the above states will provide a reduction in gain approximately equal to  the sum of the bits selected.

## Control Voltage Table

| State | Vdd = +3V | Vdd = +5V |
| - | - | - |
| Low | 0 to 0.5V @<1 µA | 0 to 0.8V @<1 µA |
| High | 2 to 3V @<1 µA | 2 to 5V @<1 µA |

<!-- image -->

ELECTROSTATIC SENSITIVE DEVICE OBSERVE HANDLING PRECAUTIONS

<!-- image -->

## Outline Drawing

<!-- image -->

## HMC625BLP5E

v02.0616

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL VARIABLE GAIN AMPLIFIER, DC - 5 GHz

3.  LEAD SPACING TOLERANCE IS NON-CUMULATIVE.
4.  PAD BURR LENGTH SHALL BE 0.15mm MAXIMUM. PAD BURR HEIGHT SHALL BE 0.05mm MAXIMUM.
5.  PACKAGE WARP SHALL NOT EXCEED 0.05mm.
6.  ALL GROUND LEADS AND GROUND PADDLE MUST BE SOLDERED TO PCB RF GROUND.
7.  REFER TO HITTITE APPLICATION NOTE FOR SUGGESTED LAND PATTERN.

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL Rating | Package Marking [2] |
| - | - | - | - | - |
| HMC625BLP5E | RoHS-compliant Low Stress Injection Molded Plastic | 100% matte Sn | MSL3 [1] | H625B XXXX |

- [1] Max peak reflow temperature of 260 °C
- [2] 4-Digit lot number XXXX

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1 | AMPIN | This pin is DC coupled. An off chip DC blocking capacitor is required. |  |
| 29 | AMPOUT | RF output and DC bias (Vcc) for the output stage of the amplifier. |  |
| 2, 3, 13, 28, 30 - 32 | GND | These pins and package bottom must be connected to RF/DC ground. |  |
| 4, 12 | ATTIN, ATTOUT | These pins are DC coupled and matched to 50 Ohms. Blocking capacitors are required. Select value based on lowest frequency of operation. |  |
| 5 - 10 | ACG1 - ACG6 | External capacitors to ground is required. Select value for lowest frequency of operation. Place capacitor as close to pins as possible. |  |
| 11 | N/C | The pins are not connected internally; however, all data shown herein was measured with these pins connected to RF/DC ground externally. |  |
| 14 | SEROUT | Serial input data delayed by 6 clock cycles. |  |
| 15, 16 | PUP2, PUP1 |  |  |
| 18 - 23 | D5, D4, D3, D2, D1, D0 |  |  |
| 24 | P/S |  |  |
| 25 | CLK |  |  |
| 26 | SERIN |  |  |
| 27 | LE |  |  |
| 17 | Vdd | Supply Voltage |  |

## HMC625BLP5E

v02.0616

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL VARIABLE GAIN AMPLIFIER, DC - 5 GHz

<!-- image -->

## Application Circuit

<!-- image -->

## HMC625BLP5E

v02.0616

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL VARIABLE GAIN AMPLIFIER, DC - 5 GHz

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for Evaluation PCB 116960 - HMC625BLP5  [1]

| Item | Description |
| - | - |
| J1 - J2 | PCB Mount SMA Connector |
| J3 | 18 Pin DC Connector |
| J4 - J6 | DC Pin |
| C1 - C9 | 100 pF Capacitor, 0402 Pkg. |
| C11 - C12 | 1000 pF Capacitor, 0402 Pkg. |
| C14 | 2.2 µF Capacitor, CASE A Pkg. |
| R1 - R14 | 100 kOhm Resistor, 0402 Pkg. |
| R15 | 1.8 Ohm Resistor, 1206 Pkg. |
| SW1, SW2 | SPDT 4 Position DIP Switch |
| L1 | 24 nH Inductor, 0603 Pkg. |
| U1 | HMC625BLP5E Variable Gain Amplifier |
| PCB [2] | 116958 Evaluation PCB |

The  circuit  board  used  in  the  application  should use  RF  circuit  design  techniques.  Signal  lines should have 50 Ohm impedance while the package ground  leads  and  exposed  paddle  should  be connected directly to the ground plane similar to that shown. A sufficient number of via holes should be used to connect the top and bottom ground planes. The evaluation circuit board shown is available from Hittite upon request.

v02.0616

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL VARIABLE GAIN AMPLIFIER, DC - 5 GHz