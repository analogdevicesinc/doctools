<!-- lastmod 2015-04-22 -->
<!-- image -->

<!-- image -->

## Typical Applications

the HMC542BlP4e is ideal for:

- Cellular/PCS/3G Infrastructure
- ISM, MMDS, WLAN, WiMAX, &amp; WiBro
- Microwave Radio &amp; VSAT
- Test Equipment and Sensors

## Functional Diagram

v00.1212

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL SERIAL CONTROL ATTENUATOR, DC - 4 GHz

## Features

0.5 dB LSB Steps to 31.5 dB

TTL/CMOS Compatible Serial Data Interface

SPI Compatible Serial Output

± 0.25 dB Typical Step Error

Single +5V Supply

24 Lead 4x4 mm QFN Package: 16 mm²

## General Description

<!-- image -->

The  HMC542BLP4E  is  a  broadband  6-bit  GaAs  IC digital  attenuator  with  a  CMOS  compatible  serial to  parallel  driver  in  low  cost  leadless  surface  mount package. This serial control digital attenuator incorp rates off chip AC ground capacitors for near DC operation,  making it  suitable  for  a  wide  variety  of  RF  and IF  applications.  Covering  DC  to  4  GHz,  the  insertion  loss  is  1.7  dB  and  the  attenuator  bit  values  are 0.5  (LSB),  1,  2,  4,  8,  and  16  dB  for  a  total  attenuation  of  31.5  dB.  Attenuation  accuracy  is  excellent  at ±0.25 dB typical step error with an IIP3 of +50 dBm. Six  bit  serial  control  words  are  used  to  select  each attenuation state. A single Vcc bias of +5V is required.

## Electrical Specifications, T A = +25° C, with Vcc = +5V

| Parameter | Frequency (GHz) | Min. | Typ. | Max. | Units |
| - | - | - | - | - | - |
| Insertion Loss | DC - 1.5 GHz 1.5 - 3.0 GHz 3.0 - 4.0 GHz |  | 1.4 1.7 1.9 | 1.5 1.8 2.3 | dB dB dB |
| Attenuation Range | DC - 4.0 GHz |  | 31.5 |  | dB |
| Return Loss (RF1 & RF2, All Atten. States) | DC - 4.0 GHz |  | 19 |  | dB |
| Attenuation Accuracy: (Referenced to Insertion Loss) All Attenuation States | DC - 1.0 GHz 1.0 - 4.0 GHz | ± (0.20 + 3% of Atten. Setting) Max ± (0.20 + 2.5% of Atten. Setting) Max | ± (0.20 + 3% of Atten. Setting) Max ± (0.20 + 2.5% of Atten. Setting) Max | ± (0.20 + 3% of Atten. Setting) Max ± (0.20 + 2.5% of Atten. Setting) Max | dB dB |
| Input Power for 0.1 dB Compression | 0.1 - 4.0 GHz |  | 30 |  | dBm |
| Input Third Order Intercept Point (Two-Tone Input Power= 0 dBm Each Tone) | 0.1 - 4.0 GHz |  | 50 |  | dBm |
| Switching Characteristics tRISE, tFALL (10/90% RF) tON, tOFF (50% CTL to 10/90% RF) | DC - 4.0 GHz |  | 60 100 |  | ns ns |

## HMC542BLP4E

<!-- image -->

<!-- image -->

## Insertion Loss

Input Return Loss (Only Major States are Shown)

<!-- image -->

Bit Error vs. Frequency

<!-- image -->

(Only Major States are Shown)

<!-- image -->

v00.1212

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL SERIAL CONTROL ATTENUATOR, DC - 4 GHz

Normalized Attenuation

(Only Major States are Shown)

Output Return Loss

<!-- image -->

(Only Major States are Shown)

<!-- image -->

Bit Error vs. Attenuation State

<!-- image -->

## HMC542BLP4E

<!-- image -->

v00.1212

<!-- image -->

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL SERIAL CONTROL ATTENUATOR, DC - 4 GHz

Relative Phase vs. Frequency (Only Major States are Shown)

<!-- image -->

Worst Case Step Error Between Successive Attenuation States

<!-- image -->

<!-- image -->

<!-- image -->

v00.1212

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL SERIAL CONTROL ATTENUATOR, DC - 4 GHz

## Serial Input Truth Table

## Digital Control Voltages

| Latch Enable | Shift Clock | Reset | Function |
| - | - | - | - |
| X | X | l | Shift register cleared |
| X | á | H | Shift register clocked |
| á | X | H | Contents of shift register transferred to Digital Attenuator |

## Timing

| Parameter | Symbol | Vcc = +5V | Vcc = +5V | Units |
| - | - | - | - | - |
|  |  | Min. | Max. |  |
| Serial Input Setup Time | ts | 20 | - | ns |
| Hold time from Serial Input to Shift Clock | th | 0 | - | ns |
| Setup time from Shift Clock to Latch Enable | tlsup | 40 | - | ns |
| Latch Enable Window, Latch Enable to C0.5 through C8 | tpd | - | 30 | ns |
| Setup time from Reset to Shift Clock | - | 20 | - | ns |
| Clock Frequency (1/tclk) | fclk | - | 30 | MHz |

## Timing Diagram

<!-- image -->

For price, delivery and to place orders: Hittite Microwave Corporation, 2 elizabeth Drive, Chelmsford, MA 01824 Phone: 978-250-343     Fax: 978-250-373     order on-line at ww.hittite.com Aplication suport: Phone: 978-250-343  or  aps@hittite.com information  furn ished  by  An alog  Devices  is  believed  to  be  a curate  and reliable.  However,  no responsibility is assumed by An alog Devices for its u se,  nor for any infring ements of pat ents or other rights of third parties that may result from its use. specifications subject to change without notice. no license  is  granted  by  implication  or  otherwise  under  any  patent  or  patent  rights  of  Analog  Devices. trademarks and registered trademarks are the property of their respective owners.

| State | Vcc = +5V |
| - | - |
| Low | 0 to 1.3V |
| High | 3 to 5V |

## Truth Table

| Control Voltage Input | Control Voltage Input | Control Voltage Input | Control Voltage Input | Control Voltage Input | Control Voltage Input | Attenuation State |
| - | - | - | - | - | - | - |
| C16 | C8 | C4 | C2 | C1 | C0.5 | RF1 - RF2 |
| High | High | High | High | High | High | Reference i.l. |
| High | High | High | High | High | Low | 0.5 dB |
| High | High | High | High | Low | High | 1 dB |
| High | High | High | Low | High | High | 2 dB |
| High | High | Low | High | High | High | 4 dB |
| High | Low | High | High | High | High | 8 dB |
| Low | High | High | High | High | High | 16 dB |
| Low | Low | Low | Low | Low | Low | 31.5 dB |
| Any combination of the above states will provide an attenuation approximately equal to the sum of the bits selected. | Any combination of the above states will provide an attenuation approximately equal to the sum of the bits selected. | Any combination of the above states will provide an attenuation approximately equal to the sum of the bits selected. | Any combination of the above states will provide an attenuation approximately equal to the sum of the bits selected. | Any combination of the above states will provide an attenuation approximately equal to the sum of the bits selected. | Any combination of the above states will provide an attenuation approximately equal to the sum of the bits selected. | Any combination of the above states will provide an attenuation approximately equal to the sum of the bits selected. |

## HMC542BLP4E

<!-- image -->

<!-- image -->

Logic / Functional Diagram

<!-- image -->

## Programming Example to Select 16 dB Attenuation State

<!-- image -->

For  price,  delivery,  and  to  place  o rders:  An alog  Devices,  inc., one techn ology Way, P.o. Box 9106, norwood, MA 02062-9106 Phone: 781-329-4700 · o rder online at w.an alog.com Ap lication sup port: P hone: 1-800-AnAlog-D

For price, delivery and to place orders: Hittite Microwave Corporation, 2 elizabeth Drive, Chelmsford, MA 01824 Phone: 978-250-343     Fax: 978-250-373     order on-line at ww.hittite.com Aplication suport: Phone: 978-250-343  or  aps@hittite.com information  furn ished  by  An alog  Devices  is  believed  to  be  a curate  and reliable.  However,  no responsibility is assumed by An alog Devices for its u se,  nor for any infring ements of pat ents or other rights of third parties that may result from its use. specifications subject to change without notice. no license  is  granted  by  implication  or  otherwise  under  any  patent  or  patent  rights  of  Analog  Devices. trademarks and registered trademarks are the property of their respective owners.

v00.1212

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL SERIAL CONTROL ATTENUATOR, DC - 4 GHz

<!-- image -->

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1, 3, 5, 14, 16-18, 23 | N/C | These pins are not connected internally. However, all data shown herein was measured with these pins connected to RF/DC Ground. |  |
| 2 | Vcc | Supply Voltage. |  |
| 4, 15 | RF1, RF2 | This pin is DC coupled and matched to 50 Ohms Blocking capacitors are required. Select value based on lowest frequency of operation. |  |
| 6 - 11, 13 | ACG1 - ACG7 | External capacitor to ground is required. Select value for lowest frequency of operation. Place capacitor as close to pins as possible. |  |
| 12 | N/C | This pin is not connected internally and any connection made to it externally will have no effect on product performance. |  |
| 19 | Serial Output | Serial data output. Serial input data delayed by 8 clock cycles |  |
| 20 | Reset | See truth table, control voltage table and timing diagram. |  |
| 21 | Shift Clock | See truth table, control voltage table and timing diagram. |  |
| 22 | Latch Enable | See truth table, control voltage table and timing diagram. |  |
| 24 | Serial Input | See truth table, control voltage table and timing diagram. |  |
|  | gnD | Package bottom has an exposed metal paddle that must be connected to RF/DC Ground. |  |

For price, delivery and to place orders: Hittite Microwave Corporation, 2 elizabeth Drive, Chelmsford, MA 01824 Phone: 978-250-343     Fax: 978-250-373     order on-line at ww.hittite.com Aplication suport: Phone: 978-250-343  or  aps@hittite.com information  furn ished  by  An alog  Devices  is  believed  to  be  a curate  and reliable.  However,  no responsibility is assumed by An alog Devices for its u se,  nor for any infring ements of pat ents or other rights of third parties that may result from its use. specifications subject to change without notice. no license  is  granted  by  implication  or  otherwise  under  any  patent  or  patent  rights  of  Analog  Devices. trademarks and registered trademarks are the property of their respective owners.

v00.1212

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL SERIAL CONTROL ATTENUATOR, DC - 4 GHz

<!-- image -->

## HMC542BLP4E

<!-- image -->

<!-- image -->

## Application Circuit

<!-- image -->

v00.1212

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL SERIAL CONTROL ATTENUATOR, DC - 4 GHz

<!-- image -->

v00.1212

<!-- image -->

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL SERIAL CONTROL ATTENUATOR, DC - 4 GHz

## Absolute Maximum Ratings

| RF Input Power (DC - 4.0 GHz) | +28 dBm (T = +85 °C) |
| - | - |
| Digital Inputs (Reset, Shift Clock, Latch Enable & Serial Input) | -0.5 to (Vcc +0.5) V |
| Bias Voltage (Vcc) | +5.6 V |
| Channel Temperature | 150 °C |
| Continuous Pdiss (T = 85 °C) (derate 8.6 mW/°C above 85 °C) | 0.56W |
| Thermal Resistance | 116 °C/W |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -40 to +85 °C |
| ESD Sensitivity (HBM) | Class 1A |

## Outline Drawing

<!-- image -->

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL Rating | Package Marking [2] |
| - | - | - | - | - |
| HMC542BlP4e | RoHS-compliant Low Stress Injection Molded Plastic | 100% matte Sn | Msl1 [1] | H542B XXXX |

- [1] Max peak reflow temperature of 260 °C
- [2] 4-Digit lot number XXXX

## Bias Voltage

| Vcc (V) | Idd (Typ.) (mA) |
| - | - |
| +4.5 | 2.7 |
| +5.0 | 2.8 |
| +5.5 | 2.9 |

<!-- image -->

## HMC542BLP4E

<!-- image -->

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for Evaluation PCB 114399 - HMC542BLP4  [1]

| Item | Description |
| - | - |
| J1 - J2 | PCB Mount SMA Connector |
| J3 | 18 Pin DC Connector |
| J4, J5 | DC Pin |
| C1 | 1000 pF Capacitor, 0603 Pkg. |
| C2, C3 | 1000 pF Capacitor, 0402 Pkg. |
| C4 - C7 | 330 pF Capacitor, 0402 Pkg. |
| u1 | HMC542BLP4E Digital Attenuator |
| PCB [2] | 114398 Evaluation PCB |

- [1] Reference this number when ordering complete evaluation PCB

[2] Circuit Board Material: Rogers 4350 or Arlon 25FR

The  circuit  board  used  in  the  application  should use  RF  circuit  design  techniques.  Signal  lines should have 50 Ohm impedance while the package ground  leads  and  exposed  paddle  should  be connected directly to the ground plane similar to that shown. A sufficient number of via holes should be used to connect the top and bottom ground planes. The evaluation circuit board shown is available from Hittite upon request.

v00.1212

## 0.5 dB LSB GaAs MMIC 6-BIT DIGITAL SERIAL CONTROL ATTENUATOR, DC - 4 GHz