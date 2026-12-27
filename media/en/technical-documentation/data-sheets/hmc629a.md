<!-- lastmod 2017-06-23 -->
<!-- image -->

## Typical Applications

the HMC629AlP4e is ideal for:

- Cellular/3g infrastructure
- WiBro / WiMAX / 4g
- Microwave radio &amp; VsAt
- test equipment and sensors
- iF &amp; rF Applications

## Functional Diagram

Electrical Specifications,

<!-- image -->

T A = +25°C, 50 Ohm System, with Vdd = +5V &amp; Vctl = 0/+5V (Unless Otherwise Noted)

| Parameter | Frequency (GHz) | Min. | Typ. | Max. | Units |
| - | - | - | - | - | - |
| insertion loss | DC - 6 gHz 6 - 10 gHz |  | 2.25 3.75 |  | dB dB |
| Attenuation range | DC - 10 gHz |  | 45 |  | dB |
| return loss (Attin, Attout, All Atten. states) | DC - 6 gHz 6 - 10 gHz |  | 17 15 |  | dB |
| Attenuation Accuracy: (referenced to insertion loss) All Attenuation states | DC - 6 gHz 6 - 10 gHz | ± (0.4 + 4% of Atten. setting) Max. ± (0.5 + 5% of Atten. setting) Max. | ± (0.4 + 4% of Atten. setting) Max. ± (0.5 + 5% of Atten. setting) Max. | ± (0.4 + 4% of Atten. setting) Max. ± (0.5 + 5% of Atten. setting) Max. | dB dB |
| input Power for 0.1 dB Compression | DC - 10 gHz |  | 30 at Vdd=5V 25 at Vdd=3V |  | dBm |
| input third order intercept Point (two-tone input Power = 20 dBm each tone) | DC - 10 gHz |  | 55 |  | dBm |
| switching speed trise, tFall (10 / 90% rF) ton , toFF (50% le to 10 / 90% rF) | DC - 10 gHz |  | 100 120 |  | ns ns |

information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. specifications subject to change without notice. no license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners.

For  price,  delivery,  and  to  place  orders:  Analog  Devices,  inc., one technology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · order online at www.analog.com Application support: Phone: 1-800-AnAlog-D

v01.0716

## 3 dB LSB GaAs MMIC 4-BIT DIGITAL ATTENUATOR, DC - 10GHz

## Features

3 dB lsB steps to 45 dB

Power-up state selection

low insertion loss: 2.25 dB

ttl/CMos Compatible, serial, Parallel or latched Parallel Control

±0.25 dB typical step error

single +3V or +5V supply

24 lead 4x4mm sMt Package: 16mm 2

## General Description

the  HMC629AlP4e  is  a  broadband  4-bit  gaAs  iC Digital Attenuator in a low cost leadless sMt package. this  versatile  digital  attenuator  incorporates  off-chip AC ground capacitors for near DC operation, making it suitable for a wide variety of rF and iF applications. the dual mode control interface is CMos/ttl compatible, and accepts either a three wire serial input or a 4-bit parallel word. the HMC629AlP4e is housed in a roHs compliant 4x4 mm QFn leadless package, and requires no external matching components.

<!-- image -->

v01.0716

## 3 dB LSB GaAs MMIC 4-BIT DIGITAL ATTENUATOR, DC - 10GHz

## Normalized Attenuation

<!-- image -->

## HMC629ALP4E

<!-- image -->

## Step Error vs. Frequency

(Only Major States are Shown)

<!-- image -->

IIP3 vs. Temperature, IL State

<!-- image -->

v01.0716

## 3 dB LSB GaAs MMIC 4-BIT DIGITAL ATTENUATOR, DC - 10GHz

Normal Relative Phase vs. Frequency

<!-- image -->

P0.1dB vs. Temperature, IL State

<!-- image -->

## HMC629ALP4E

<!-- image -->

## Serial Control Interface

the HMC629AlP4e contains a 3-wire sPi compatible digital interface (serin, ClK, le). the serial control interface is activated when P/s is kept high. the 4-bit serial word must be loaded MsB first. the positive-edge sensitive ClK and le requires clean transitions. if mechanical switches are used, sufficient debouncing should be provided. When le is high, 4-bit data in the serial input register is transferred to the attenuator. When le is high ClK is masked to prevent data transition during output loading.

When P/s is low, 3-wire sPi interface inputs (serin, ClK, le) are disabled and the input register is loaded with parallel digital inputs (D0-D3). When le is high, 4-bit parallel data changes the state of the part per truth table.

For all modes of operations, the state will stay constant while le is kept low.

<!-- image -->

v01.0716

## 3 dB LSB GaAs MMIC 4-BIT DIGITAL ATTENUATOR, DC - 10GHz

## HMC629ALP4E

<!-- image -->

## Outline Drawing

PKG-004926/PKG-004866

v01.0716

## 3 dB LSB GaAs MMIC 4-BIT DIGITAL ATTENUATOR, DC - 10GHz

## Absolute Maximum Ratings

| rF input Power (DC - 6 gHz) | 28 dBm (t = +85 °C , Vdd= 5V) |
| - | - |
| Digital inputs (Data, shift Clock, latch enable & serial input) | -0.5 to Vdd +0.5V |
| Bias Voltage (Vdd) | 5.6V |
| Channel temperature | 150 °C |
| Continuous Pdiss (t = 85 °C) (derate 14 mW/°C above 85 °C) [1] | 0.88W |
| thermal resistance | 75 °C/W |
| storage temperature | -65 to +150 °C |
| operating temperature | -40 to +85 °C |
| esD sensitivity (HBM) | Class 1A |

<!-- image -->

24-Lead Lead Frame Chip Scale Package [LFCSP]

4 x 4 mm Body and 0.85 mm Package Height

(CP-24-16)

Dimensions shown in millimeters

<!-- image -->

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL Rating | Package Marking [2] |
| - | - | - | - | - |
| HMC629AlP4e | roHs-compliant low stress injection Molded Plastic | 100% matte sn | Msl3 [1] | H629A XXXX |

05-25-2016-B

<!-- image -->

v01.0716

## 3 dB LSB GaAs MMIC 4-BIT DIGITAL ATTENUATOR, DC - 10GHz

| Parameter | Typ.(ns) |
| - | - |
| Min. serial period, t sCK | 100 |
| Control set-up time, t Cs | 20 |
| Control hold-time, t CH | 20 |
| le setup-time, t ln | 10 |
| Min. le pulse width, t leW | 10 |
| Min le pulse spacing, t les | 630 |
| serial clock hold-time from le, t CKn | 10 |
| Hold time, t PH. | 0 |
| latch enable Minimum Width, t len | 10 |
| setup time, t Ps | 2 |

## Timing Diagram (Latched Parallel Mode)

<!-- image -->

## Parallel Mode (Direct Parallel Mode &amp; Latched Parallel Mode)

Note: the parallel mode is enabled when P/s is set to low.

Direct Parallel Mode - the attenuation state is changed by the Control Voltage inputs directly. the le (latch enable) must be at a logic high to control the attenuator in this manner.

Latched Parallel Mode - the attenuation state is selected using the Control Voltage inputs and set while the le is in the low state. the attenuator will not change state while le is low. once all Control Voltage inputs are at the desired states the le is pulsed. see timing diagram below for reference.

## Power-Up States

if le is set to logic loW at power-up, the logic state of PuP1 and PuP2 determines the power-up state of the part per PuP truth table. if the le is set to logic HigH at power-up, the logic state of D3-D0 determines the power-up state of the part per truth table. the attenuator  latches  in  the  desired  power-up  state  approximately 200 ms after power-up.

## Power-On Sequence

the ideal power-up sequence is: gnD, VDD, digital inputs,  rF  inputs.  the  relative  order  of  the  digital inputs are not important as long as they are powered after VDD / gnD

## Bias Voltage

| Vdd (Vdc) | Idd (Typ.) (mA) |
| - | - |
| 5 | 1.5 |

## Control Voltage Table

| State | Vdd = +3V | Vdd = +5V |
| - | - | - |
| low | 0 to 0.5V at <1 µA | 0 to 0.8V at <1 µA |
| High | 2 to 3V at <1 µA | 2 to 5V at <1 µA |

## PUP Truth Table

| LE | PUP1 | PUP2 | Attenuation State |
| - | - | - | - |
| 0 | 0 | 0 | 45 dB |
| 0 | 1 | 0 | 45 dB |
| 0 | 0 | 1 | 45 dB |
| 0 | 1 | 1 | insertion loss |
| 1 | X | X | 0 to 45 dB |

note: this truth table is valid only when P/s = 0. Power-up with le= 1 provides direct parallel operation with D0 - D3.

## Truth Table

| Control Voltage Input | Control Voltage Input | Control Voltage Input | Control Voltage Input | Attenuation State |
| - | - | - | - | - |
| D3 | D2 | D1 | D0 | Attenuation State |
| High | High | High | High | reference i.l. |
| High | High | High | low | 3 dB |
| High | High | low | High | 6 dB |
| High | low | High | High | 12 dB |
| low | High | High | High | 24 dB |
| Any combination of the above states will provide an attenuation approximately equal to the sum of the bits selected. | Any combination of the above states will provide an attenuation approximately equal to the sum of the bits selected. | Any combination of the above states will provide an attenuation approximately equal to the sum of the bits selected. | Any combination of the above states will provide an attenuation approximately equal to the sum of the bits selected. | Any combination of the above states will provide an attenuation approximately equal to the sum of the bits selected. |

## HMC629ALP4E

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 24 | P/s | see truth table, control voltage table and timing diagram. |  |
| 1 | ClK | see truth table, control voltage table and timing diagram. |  |
| 2 | serin | see truth table, control voltage table and timing diagram. |  |
| 3 | le | see truth table, control voltage table and timing diagram. |  |
| 4, 15 | gnD | these pins and package bottom must be connected to rF/DC ground. |  |
| 5, 14 | Attin, Attout | these pins are DC coupled and matched to 50 ohms. Blocking capacitors are required. select value based on lowest frequency of operation. |  |
| 6 - 13 | ACg1 - ACg6 | external capacitors to ground are required. select value for lowest frequency of operation. Place capacitor as close to pins as possible. see Application Circuit. |  |
| 16 | serout | serial input data delayed by 4 clock cycles. |  |
| 17, 18 | PuP2, PuP1 | see truth table, control voltage table and timing diagram. |  |
| 20 - 23 | D3, D2, D1, D0 | see truth table, control voltage table and timing diagram. |  |
| 19 | VDD | supply voltage |  |

v01.0716

## 3 dB LSB GaAs MMIC 4-BIT DIGITAL ATTENUATOR, DC - 10GHz

## HMC629ALP4E

<!-- image -->

## Application Circuit

<!-- image -->

v01.0716

## 3 dB LSB GaAs MMIC 4-BIT DIGITAL ATTENUATOR, DC - 10GHz

## HMC629ALP4E

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for Evaluation

## EV1HMC629ALP4E  [1]

| Item | Description |
| - | - |
| J1, J2 | PCB Mount sMA Connector |
| tP1, tP2 | DC Pin |
| J11 | 18 Pin DC Connector |
| C1 - C2 | 100 pF, capacitor 0402 pkg |
| C3 | 1000 pF, capacitor 0402 pkg |
| C4 - C8 | 330 pF, capacitor 0402 pkg |
| r1 - r10 | 100 kohm resistor, 0402 Pkg. |
| sW1 | sPDt 4 Position DiP switch |
| u1 | HMC629AlP4e Digital Attenuator |
| PCB [2] | 01-043623 rev A evaluation PCB |

v01.0716

## 3 dB LSB GaAs MMIC 4-BIT DIGITAL ATTENUATOR, DC - 10GHz

the circuit board used in the application should use rF circuit  design  techniques.  signal  lines  should have 50 ohm impedance while the package ground leads  and  exposed  paddle  should  be  connected directly to the ground plane similar to that shown. A sufficient number of via holes should be used to connect  the  top  and  bottom  ground  planes.  the evaluation circuit board shown is available from Hittite upon request.