<!-- lastmod 2016-05-11 -->
<!-- image -->

<!-- image -->

## Typical Applications

<!-- image -->

| Parameter | Frequency | Min. | Typ. | Max. | Units |
| - | - | - | - | - | - |
| Gain (Maximum Gain State) | DC - 3.0 GHz 3.0 - 6.0 GHz | 13 5 | 18 13 |  | dB dB |
| Gain Control Range |  |  | 31.5 |  | dB |
| Input Return Loss | DC - 6.0 GHz |  | 15 |  | dB |
| Output Return Loss | DC - 6.0 GHz |  | 13 |  | dB |
| Gain Accuracy: (Referenced to Maximum Gain State) All Gain States | DC - 0.8 GHz 0.8 - 6.0 GHz | ± (0.10 + 5% of Gain Setting) Max. ± (0.30 + 3% of Gain Setting) Max. | ± (0.10 + 5% of Gain Setting) Max. ± (0.30 + 3% of Gain Setting) Max. | ± (0.10 + 5% of Gain Setting) Max. ± (0.30 + 3% of Gain Setting) Max. | dB dB |
| Output Power for 1dB Compression | DC - 3.0 GHz 3.0 - 6.0 GHz | 16 13 | 19 16 |  | dBm dBm |
| Output Third Order Intercept Point (Two-Tone Output Power= 0 dBm Each Tone, 1 MHz Spacing) | DC - 6.0 GHz |  | 33 |  | dBm |
| Noise Figure | 900 MHz |  | 6 |  | dB |
| Total Supply Current (Idd + Is) | DC - 6.0 GHz | 60 | 87.5 | 100 | mA |

## HMC625ALP5E

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL VARIABLE GAIN AMPLIFIER, DC - 6 GHz

## Features

Functional Diagram Electrical Specifications, T A = +25° C, 50 Ohm System, Vdd= +5V, Vs= +5V The HMC625ALP5E is ideal for: · Cellular/3G Infrastructure · WiBro / WiMAX / 4G · Microwave Radio &amp; VSAT · Test Equipment and Sensors · IF &amp; RF Applications -13.5 to +18 Gain Control in 0.5 dB Steps Power-up State Selection High Output IP3: +33 dBm TTL/CMOS Compatible Serial, Parallel, or latched Parallel Control ±0.25 dB Typical Gain Step Error Single +5V Supply 32 Lead 5x5 mm SMT Package: 25 mm 2 The HMC625ALP5E is a digitally controlled variable gain amplifier which operates from DC to 6 GHz, and can be programmed to provide anywhere from 13.5 dB attenuation, to 18 dB of gain, in 0.5 dB steps.  The HMC625ALP5E  delivers  noise  figure  of  6  dB  in  its maximum gain state, with output IP3 of up to +33 dBm in any state.  The dual mode control interface is CMOS/ TTL compatible, and accepts either a three wire serial input or a 6 bit parallel word.  The HMC625ALP5E also features a user selectable power up state and a serial output port for cascading other Hittite serial controlled components.  The  HMC625ALP5E  is  housed  in  a RoHS compliant 5x5 mm QFN leadless package, and requires no external matching components. Frequency DC - 3.0 GHz 3.0 - 6.0 GHz DC - 6.0 GHz General Description OBSOLETE

For price, delivery and to place orders: Hittite Microwave Corporation, 2 Elizabeth Drive, Chelmsford, MA 01824 Phone: 978-250-3343     Fax: 978-250-3373     Order On-line at ww.hittite.com Aplication Suport: Phone: 978-250-3343  or  aps@hittite.com

v01.0314

<!-- image -->

<!-- image -->

## Maximum Gain vs. Frequency

<!-- image -->

Input Return Loss  [1] (Only Major States are Shown)

<!-- image -->

Input Return Loss  [2] (Only Major States are Shown)

<!-- image -->

## HMC625ALP5E

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL VARIABLE GAIN AMPLIFIER, DC - 6 GHz

Normalized Attenuation  [2] (Only Major States are Shown)

<!-- image -->

<!-- image -->

<!-- image -->

Output Return Loss  [1] (Only Major States are Shown) Output Return Loss  [2] (Only Major States are Shown) OBSOLETE

- [1] Tested with broadband bias tee on RF ports and C1 = 10,000 pF
- [2] Tested with broadband bias tee on RF ports and C1 = 100 pF

v01.0314

<!-- image -->

<!-- image -->

Bit Error vs. Frequency  [2] (Only Major States are Shown)

<!-- image -->

<!-- image -->

<!-- image -->

## HMC625ALP5E

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL VARIABLE GAIN AMPLIFIER, DC - 6 GHz

<!-- image -->

Bit Error vs. Attenuation State  [2]

<!-- image -->

Step Error vs. Frequency  [2] (Only Major States are Shown) Normal Relative Phase vs. Frequency  [2] (Only Major States are Shown) Output IP3 vs. Attenuation Settings [2] (Only Major States are Shown) OBSOLETE

- [1] Tested with broadband bias tee on RF ports and C1 = 10,000 pF

[2] Tested with broadband bias tee on RF ports and C1 = 100 pF

v01.0314

<!-- image -->

<!-- image -->

## Serial Control Interface

The HMC625ALP5E contains a 3-wire SPI compatible digital interface (SERIN, CLK, LE). It is activated when P/S is  kept  high.  The  6-bit  serial  word  must  be  loaded  MSB  first.  The  positive-edge  sensitive  CLK  and  LE  requires clean transitions. If mechanical switches were used, sufficient debouncing should be provided. When LE is high, 6-bit data in the serial input register is transferred to the attenuator. When LE is high CLK is masked to prevent data transition during output loading.

<!-- image -->

When P/S is  low,  3-wire  SPI  interface  inputs  (SERIN,  CLK,  LE)  are  disabled  and  serial  input  register  is  loaded asynchronously with parallel digital inputs (D0-D5). When LE is high, 6-bit parallel data is transferred to the attenuator. For all modes of operations, the DVGA state will stay constant while LE is kept low. Timing Diagram (Latched Parallel Mode) OBSOLETE

## Parallel Mode (Direct Parallel Mode &amp; Latched Parallel Mode)

Note: The parallel mode is enabled when P/S is set to low.

Direct Parallel Mode - The attenuation state is changed by the Control Voltage Inputs directly. The LE (Latch Enable) must be at a logic high to control the attenuator in this manner.

Latched Parallel Mode - The attenuation state is selected using the Control Voltage Inputs and set while the LE is in the Low state. The attenuator will not change state while LE is Low. Once all Control Voltage Inputs are at the desired states the LE is pulsed. See timing diagram above for reference.

v01.0314

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL VARIABLE GAIN AMPLIFIER, DC - 6 GHz

<!-- image -->

<!-- image -->

## Power-Up States

If LE is set to logic LOW at power-up, the logic state of PUP1 and PUP2 determines the power-up state of the part per PUP truth table. If the LE is set to logic HIGH at power-up, the logic state of D0-D5 determines the power-up state of the part per truth table. The DVGA latches  in  the  desired  power-up  state  approximately 200 ms after power-up.

| RF Input Power [1] | 11.5 dBm (T = +85 ° C) |
| - | - |
| Digital Inputs (Reset, Shift Clock, Latch Enable & Serial Input) | -0.5 to Vdd +0.5V |
| Bias Voltage (Vdd) | 5.6V |
| Collector Bias Voltage (Vcc) | 5.5V |
| Channel Temperature | 150 °C |
| Continuous Pdiss (T = 85 ° C) (derate 8.4 mW/ ° C above 85 ° C) [2] | 0.546W |
| Thermal Resistance [3] | 119 ° C/W |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -40 to +85 °C |
| ESD Sensitivity (HBM) | Class 1A |

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL VARIABLE GAIN AMPLIFIER, DC - 6 GHz

## PUP Truth Table

| LE | PUP1 | PUP2 | Gain Relative to Maximum Gain |
| - | - | - | - |
| 0 | 0 | 0 | -31.5 |
| 0 | 1 | 0 | -24 |
| 0 | 0 | 1 | -16 |
| 0 | 1 | 1 | Insertion Loss |
| 1 | X | X | 0 to -31.5 dB |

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

| State | Vdd = +3V | Vdd = +5V |
| - | - | - |
| Low | 0 to 0.5V @<1 µA | 0 to 0.8V @<1 µA |
| High | 2 to 3V @<1 µA | 2 to 5V @<1 µA |

Absolute Maximum Ratings [1]  The maximum RF input power increases by the same amount the gain is reduced. The maximum input power at any state is no more than 28 dBm. [2] This value is the total power dissipation in the amplifier. [3] This is the thermal resistance for the amplifier. Any combination of the above states will provide a reduction in gain approximately equal to  the sum of the bits selected. Truth Table Control Voltage Table Power-On Sequence The  ideal  power-up  sequence  is:  GND,  Vdd,  digital inputs,  RF  inputs.  The  relative  order  of  the  digital inputs are not important as long as they are powered after Vdd / GND Note:  The  logic  state  of  D0  -  D5  determines  the power-up state per truth table shown below when LE is high at power-up. OBSOLETE

## Bias Voltage

| Vdd (V) | Idd (Typ.) (mA) |
| - | - |
| 5V | 2.5 |
| Vs (V) | Is (Typ.) (mA) |
| 5V | 85 |

<!-- image -->

ELECTROSTATIC SENSITIVE DEVICE OBSERVE HANDLING PRECAUTIONS

v01.0314

<!-- image -->

<!-- image -->

## Outline Drawing

<!-- image -->

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL Rating | Package Marking [2] |
| - | - | - | - | - |
| HMC625ALP5E | RoHS-compliant Low Stress Injection Molded Plastic | 100% matte Sn | MSL1 [1] | H625A XXXX |

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1 | AMPIN | This pin is DC coupled. An off chip DC blocking capacitor is required. |  |
| 29 | AMPOUT | RF output and DC bias (Vcc) for the output stage of the amplifier. |  |
| 2, 3, 13, 28, 30 - 32 | GND | These pins and package bottom must be connected to RF/DC ground. |  |
| 4, 12 | ATTIN, ATTOUT | These pins are DC coupled and matched to 50 Ohms. Blocking capacitors are required. Select value based on lowest frequency of operation. |  |
| 5 - 10 | ACG1 - ACG6 | External capacitors to ground is required. Select value for lowest frequency of operation. Place capacitor as close to pins as possible. |  |

2.  DIMENSIONS ARE IN INCHES [MILLIMETERS] 6.  ALL GROUND LEADS AND GROUND PADDLE MUST BE SOLDERED TO PCB RF GROUND. 7.  REFER TO HITTITE APPLICATION NOTE FOR SUGGESTED LAND PATTERN. OBSOLETE

For price, delivery and to place orders: Hittite Microwave Corporation, 2 Elizabeth Drive, Chelmsford, MA 01824 Phone: 978-250-3343     Fax: 978-250-3373     Order On-line at ww.hittite.com Aplication Suport: Phone: 978-250-3343  or  aps@hittite.com

v01.0314

## HMC625ALP5E

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL VARIABLE GAIN AMPLIFIER, DC - 6 GHz

<!-- image -->

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 11 | N/C | The pins are not connected internally; however, all data shown herein was measured with these pins connected to RF/DC ground externally. |  |
| 14 | SEROUT | Serial input data delayed by 6 clock cycles. |  |
| 15, 16 | PUP2, PUP1 |  |  |
| 18 - 23 | D5, D4, D3, D2, D1, D0 |  |  |
| 24 | P/S |  |  |
| 25 | CLK |  |  |
| 26 | SERIN |  |  |
| 27 | LE |  |  |
| 17 | Vdd | Supply Voltage |  |

<!-- image -->

OBSOLETE

For price, delivery and to place orders: Hittite Microwave Corporation, 2 Elizabeth Drive, Chelmsford, MA 01824 Phone: 978-250-3343     Fax: 978-250-3373     Order On-line at ww.hittite.com Aplication Suport: Phone: 978-250-3343  or  aps@hittite.com

v01.0314

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL VARIABLE GAIN AMPLIFIER, DC - 6 GHz

<!-- image -->

<!-- image -->

## Evaluation PCB

<!-- image -->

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
| U1 | HMC625ALP5E Variable Gain Amplifier |
| PCB [2] | 116958 Evaluation PCB |

List of Materials for Evaluation PCB 116960 - HMC625ALP5  [1] OBSOLETE

- [1] Reference this number when ordering complete evaluation PCB

[2] Circuit Board Material: Arlon 25FR

The  circuit  board  used  in  the  application  should use  RF  circuit  design  techniques.  Signal  lines should have 50 Ohm impedance while the package ground  leads  and  exposed  paddle  should  be connected directly to the ground plane similar to that shown. A sufficient number of via holes should be used to connect the top and bottom ground planes. The evaluation circuit board shown is available from Hittite upon request.

v01.0314

## HMC625ALP5E

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL VARIABLE GAIN AMPLIFIER, DC - 6 GHz