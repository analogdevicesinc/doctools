<!-- lastmod 2017-05-23 -->
<!-- image -->

## Typical Applications

the hMc240A is ideal for:

- Telecom Infrastructure

<!-- image -->

| parameter | Frequency | Min. | typ. | Max. | Units |
| - | - | - | - | - | - |
| insertion Loss | Dc - 1.0 Ghz Dc - 2.0 Ghz Dc - 3.0 Ghz Dc - 4.0 Ghz |  | 0.4 0.5 0.6 0.9 | 0.7 0.8 0.9 1.4 | dB dB dB dB |
| isolation | Dc - 4.0 Ghz | 24 | 28 |  | dB |
| Return Loss | Dc - 1.0 Ghz Dc - 2.0 Ghz Dc - 3.0 Ghz Dc - 4.0 Ghz |  | 22 16 14 11 |  | dB dB dB dB |
| input power for 1 dB compression | 0.5 - 1.0 Ghz 0.5 - 4.0 Ghz | 25 23 | 30 29 |  | dBm dBm |
| input third Order intercept (two-tone input power= +7 dBm each tone) | 0.5 - 1.0 Ghz 0.5 - 4.0 Ghz | 43 40 | 48 45 |  | dBm dBm |
| Switching characteristics tRiSe, tFALL (10/90% RF) tON, tOFF (50% ctL to 10/90% RF) | Dc - 4.0 Ghz |  | 3 10 |  | ns ns |

## GaAs MMIC SPDT SWITCH DC - 4 GHz

## Features

Broadband performance: Dc - 4 Ghz

Low insertion Loss:  0.5 dB @ 2 Ghz

General Description Functional Diagram the  hMc240A  is  a  low  cost  GaAs  MeSFet  SpDt switch chip. covering Dc to 4 Ghz, this switch offers high  isolation  and  low  insertion  loss.  RF1  and  RF2 are reflective shorts when 'off'.  the switch can operate  using  either  two  negative  control  logic  inputs  of -5/0V  or  two  positive  control  voltage  logic  inputs  of 0/+5V.  All data is tested with the chip in a 50 Ohm test fixture connected via 0.025 mm (1 mil) diameter wire bonds of 0.31 mm (12 mils) length. high iip3: +48 dBm Small Size:  0.66 x 0.60 x 0.18 mm Electrical Specifications, T A = +25° C, With 0/-5V Control or +5/0V Control, 50 Ohm System · Microwave Radio &amp; VSAT · Military &amp; Space · Test Instrumentation Pads 3 &amp; 7 are alternate A &amp; B Control Inputs. OBSOLETE

For price, delivery and to place orders: Hittite Microwave Corporation, 20 Alpha Road, Chelmsford, MA 01824 Phone: 978-250-3343     Fax: 978-250-3373     Order On-line at www.hittite.com Application Support: Phone: 978-250-3343  or  apps@hittite.com information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  however,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  inc., One technology way, p.O. Box 9106, Norwood, MA 02062-9106 phone: 781-329-4700 · O rder online at www.an alog.com Application Support: phone: 1-800-ANALOG-D

v00.0211

<!-- image -->

v00.0211

Insertion Loss vs. Temperature

<!-- image -->

## Return Loss

<!-- image -->

FREQUENCY (GHz)

Isolation

<!-- image -->

<!-- image -->

<!-- image -->

Input Third Order Intercept Point 0.1 and 1 dB Input Compression Point OBSOLETE

## GaAs MMIC SPDT SWITCH

DC - 4 GHz

<!-- image -->

## Positive Control Voltage

| State | Bias condition |
| - | - |
| Low | 0 Vdc @5uA |
| high | +3 Vdc @3uA to +8 Vdc @32 uA |
| control input voltage tolerences are ±0.2 Vdc. | control input voltage tolerences are ±0.2 Vdc. |

| control input | control input | control current | control current | Signal path State | Signal path State |
| - | - | - | - | - | - |
| A (Vdc) | B (Vdc) | ia (uA) | ib (uA) | RFc to RF1 | RFc to RF2 |
| 0 | +5 | -5 | 5 | ON | OFF |
| +5 | 0 | 5 | -5 | OFF | ON |

| RF input power V ctrl = 0/+5 (-5)V | < 0.5 Ghz 0.5 - 4 Ghz | +27 dBm +34 dBm |
| - | - | - |
| Control Voltage Range (A & B= 0/+5V) | Control Voltage Range (A & B= 0/+5V) | -0.2 to +10 Vdc |
| Control Voltage Range (A & B= -5/0V) | Control Voltage Range (A & B= -5/0V) | -10 to +0.2 Vdc |
| Storage temperature | Storage temperature | -65 to +150 deg c |
| Operating temperature | Operating temperature | -55 to +85 deg c |
| eSD Sensitivity (hBM) | eSD Sensitivity (hBM) | class 1A |

## Negative Control Voltage

| State | Bias condition |
| - | - |
| Low | -3 Vdc @3uA to -8 Vdc @32 uA |
| high | 0 Vdc @5uA |
| control input voltage tolerences are ±0.2 Vdc. | control input voltage tolerences are ±0.2 Vdc. |

| control input | control input | control current | control current | Signal path State | Signal path State |
| - | - | - | - | - | - |
| A (Vdc) | B (Vdc) | ia (uA) | ib (uA) | RFc to RF1 | RFc to RF2 |
| -5 | 0 | -5 | 5 | ON | OFF |
| 0 | -5 | 5 | -5 | OFF | ON |

<!-- image -->

Truth Table: Positive Control Voltage Absolute Maximum Ratings control input voltage tolerences are ±0.2 Vdc. Note: This part can be controlled with either positive or negative voltages  per  the  above  table.  DC  blocks  are  required  at ports RFC, RF1 and RF2 if positive control voltage is used. Truth Table: Negative Control Voltage control input voltage tolerences are ±0.2 Vdc. eLectROStAtic SeNSitiVe DeVice OBSeRVe hANDLiNG pRecAUtiONS OBSOLETE

v00.0211

## GaAs MMIC SPDT SWITCH

DC - 4 GHz

<!-- image -->

## Outline Drawing

NOteS: 1.  DiMeNSiONS iN iNcheS [MiLLiMeteRS]. 2.  Die thicKNeSS iS 0.005'. 3.  tYpicAL BOND pAD iS 0.004' SQUARe. 4.  tYpicAL BOND pAD SpAciNG iS 0.006' ceNteR tO ceNteR. 5.  BOND pAD MetALLiZAtiON: GOLD. 6.  pADS 4 AND 6 MUSt Be cONNecteD tO RF/Dc GROUND. Pad Descriptions Die Packaging Information [1] [1] Refer to the 'Packaging Information' section for die packaging dimensions. [2] For alternate packaging information contact Hittite Microwave Corporation. OBSOLETE

## HMC240A

## GaAs MMIC SPDT SWITCH

DC - 4 GHz

<!-- image -->

| Standard | Alternate |
| - | - |
| Gp-5 (Gel-pak®) | [2] |

| pad Number | Function | Description | interface Schematic |
| - | - | - | - |
| 1, 7 | A, A (alt.) | See truth table and control voltage table. connect either pad 1 or pad 7 to control logic input. |  |
| 2, 5, 8 | RF1, RFc, RF2 | these pads are Dc coupled and matched to 50 Ohms. Blocking capacitors are required. |  |
| 3, 9 | B, B (alt.) | See truth table and control voltage table. connect either pad 3 or pad 9 to control logic input. |  |
| 4, 6 | Ac GND | Must be connected to RF/Dc ground. |  |

For price, delivery and to place orders: Hittite Microwave Corporation, 20 Alpha Road, Chelmsford, MA 01824 Phone: 978-250-3343     Fax: 978-250-3373     Order On-line at www.hittite.com Application Support: Phone: 978-250-3343  or  apps@hittite.com information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  however,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners. For  price,  delivery,  and  to  place  o rders:  Analog  Devices,  inc., One technology way, p.O. Box 9106, Norwood, MA 02062-9106 phone: 781-329-4700 · O rder online at www.an alog.com Application Support: phone: 1-800-ANALOG-D

v00.0211

<!-- image -->

## Assembly Diagram

<!-- image -->

v00.0211

## GaAs MMIC SPDT SWITCH DC - 4 GHz

<!-- image -->

v00.0211

## Handling Precautions

Follow these precautions to avoid permanent damage.

Storage: All bare die are placed in either waffle or Gel based eSD protective containers, and then sealed in an eSD protective bag for shipment. Once the sealed eSD protective bag has been opened, all die should be stored in a dry nitrogen environment.

<!-- image -->

Cleanliness: handle the chips in a clean environment. DO NOt attempt to clean the chip using liquid cleaning systems. Static Sensitivity: Follow eSD precautions to protect against eSD strikes. Transients: Suppress instrument and bias supply transients while bias is applied. Use shielded signal and bias cables to minimize inductive pick-up. General Handling: handle the chip along the edges with a vacuum collet or with a sharp pair of bent tweezers. the surface of the chip has fragile air bridges and should not be touched with vacuum collet, tweezers, or fingers. Mounting The chip is back-metallized and can be die mounted with electrically conductive epoxy.  The mounting surface should be clean and flat. Epoxy Die Attach: Apply a minimum amount of epoxy to the mounting surface so that a thin epoxy fillet is observed around the perimeter of the chip once it is placed into position.  cure epoxy per the manufacturer's schedule. Wire Bonding Ball or wedge bond with 0.025mm (1 mil) diameter pure gold wire.  thermosonic wirebonding with a nominal stage temperature of 150 deg. c and a ball bonding force of 40 to 50 grams or wedge bonding force of 18 to 22 grams is recommended.  Use the minimum level of ultrasonic energy to achieve reliable wirebonds. wirebonds should be started on the chip and terminated on the package or substrate.  All bonds should be as short as possible &lt;0.31mm (12 mils). OBSOLETE

## GaAs MMIC SPDT SWITCH

DC - 4 GHz