<!-- lastmod 2017-03-07 -->
<!-- image -->

## Enhanced Product

## FEATURES

Wideband switch: -3 dB frequency at 2.5 GHz Absorptive 4:1 mux/single-pole, four-throw (SP4T) High off isolation (37 dB at 1 GHz) Low insertion loss (1.1 dB dc to 1 GHz) Single 1.65 V to 2.75 V power supply (VDD) CMOS/LVTTL control logic 20-lead, 4 mm × 4 mm LFCSP package Low power consumption (2.5 µA maximum)

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications (AQEC standard)

Military temperature range: -55°C to +125°C Controlled manufacturing baseline 1 assembly/test site 1 fabrication site Enhanced product change notification Qualification data available on request

## APPLICATIONS

Wireless communications General-purpose radio frequency (RF) switching Dual-band applications High speed filter selection Digital transceiver front-end switches IF switching Tuner modules Antenna diversity switching

## GENERAL DESCRIPTION

The ADG904-EP is a wideband analog 4:1 multiplexer that uses a CMOS process to provide high isolation and low insertion loss to 1 GHz. The ADG904-EP is an absorptive/matched mux with 50 Ω terminated shunt legs. This device is designed such that the isolation is high over the dc to 1 GHz frequency range.

The ADG904-EP switches one of four inputs to a common output, RFC, as determined by the 3-bit binary address lines A0, A1, and EN. A Logic 1 on the EN pin disables the device.

## Wideband 2.5 GHz, 37 dB Isolation at 1 GHz, CMOS, 1.65 V to 2.75 V, 4:1 Mux/SP4T

[ADG904-EP](http://www.analog.com/adg904?doc=adg904-ep.pdf)

## FUNCTIONAL BLOCK DIAGRAM

ADG904-EP

Figure 1.

<!-- image -->

The device has on-board CMOS control logic, which eliminates the need for external control circuitry. The control inputs are both CMOS and LVTTL compatible. The low power consumption of this device makes it ideally suited for wireless applications and general-purpose high frequency switching.

Additional application and technical information can be found in the ADG904 data sheet.

## PRODUCT HIGHLIGHTS

1. 37 dB off isolation at 1 GHz.
2. 1.1 dB insertion loss at 1 GHz.
3. 20-lead LFCSP package.

## ADG904-EP

| TABLE OF CONTENTS Features .............................................................................................. 1 | Absolute Maximum Ratings ............................................................5 |
| - | - |
| Enhanced Product Features ............................................................ 1 | Thermal Resistance.......................................................................5 |
| Applications....................................................................................... 1 | ESD Caution...................................................................................5 |
| Functional Block Diagram .............................................................. 1 | Pin Configuration and Function Descriptions..............................6 |
| General Description......................................................................... 1 | Typical Performance Characteristics ..............................................7 |
| Product Highlights ........................................................................... 1 | Test Circuits........................................................................................9 |
| Revision History ............................................................................... 2 | Outline Dimensions....................................................................... 11 |
| Specifications..................................................................................... 3 | Ordering Guide .......................................................................... 11 |
| Continous Current Per Channel ................................................ 4 |  |
| 5/2017-Rev. B to Rev.C Change to Endnote 1, Table 3 ......................................................... 3 Updated Outline Dimensions....................................................... 11 3/2017-Rev. Ato Rev. B Changes to Endnote 4, Table 1........................................................ 3 Added Endnote 1, Table 2................................................................ 4 |  |
| 11/2016-Rev. 0 to Rev.A Changes to Figure 15........................................................................ 9 |  |

## 6/2016-Revision 0: Initial Version

## SPECIFICATIONS

VDD = 1.65 V to 2.75 V , GND = 0 V , input power = 0 dBm, temperature range = -55°C to +125°C, unless otherwise noted.

## Table 1.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ 1 | Max | Unit |
| - | - | - | - | - | - | - |
| AC ELECTRICAL CHARACTERISTICS |  |  |  |  |  |  |
| -3 dB Frequency 2 |  |  |  | 2.5 |  | GHz |
| Insertion Loss | S12, S21 | DC to 100 MHz;V DD = 2.5V ± 10%; see Figure 18 |  | 0.5 | 1 | dB |
|  |  | 500 MHz;V DD = 2.5V ± 10% |  | 0.7 | 1.2 | dB |
|  |  | 1000 MHz;V DD = 2.5V ± 10% |  | 1.1 | 1.8 | dB |
| Isolation-RFC to RF1x | S12, S21 | 100 MHz; see Figure 17 | 51 | 60 |  | dB |
|  |  | 500 MHz; see Figure 17 | 35 | 45 |  | dB |
|  |  | 1000 MHz; see Figure 17 | 30 | 37 |  | dB |
| Crosstalk | S12, S21 | 100 MHz; see Figure 19 | 50 | 58 |  | dB |
|  |  | 500 MHz; see Figure 19 | 32 | 35 |  | dB |
|  |  | 1000 MHz; see Figure 19 | 30 | 35 |  | dB |
| Return Loss 2 | S11, S22 |  |  |  |  |  |
| On Channel |  | DC to 100MHz | 19 | 27 |  | dB |
|  |  | 500 MHz |  | 26 |  | dB |
|  |  | 1000MHz |  | 18 |  | dB |
| Off Channel |  | DC to 100MHz | 14 | 22 |  | dB |
|  |  | 500 MHz |  | 19 |  | dB |
|  |  | 1000MHz |  | 18 |  | dB |
| Timing |  |  |  |  |  |  |
| On Switching Time 2 | t ON(EN) | 50% EN to 90% RF; see Figure 15 |  | 8.5 | 10 | ns |
| Off Switching Time 2 | t OFF (EN) | 50% EN to 10% RF; see Figure 15 |  | 13 | 16 | ns |
| Transition Time | t TRANS | 50% A0/A1 to 10% RF |  | 12 | 15 | ns |
| Rise Time 2 | t RISE | 10% to 90% RF; see Figure 16 |  | 3 | 5 | ns |
| Fall Time 2 | t FALL | 90% to 10% RF; see Figure 16 |  | 7.5 | 11 | ns |
| Third-Order Intermodulation Intercept | IP3 | 900 MHz/901 MHz, 4 dBm; see Figure 21 | 25 | 31 |  | dBm |
| Video Feedthrough 3 |  | See Figure 20 |  | 3 |  | mVp-p |
| INPUT POWER |  |  |  |  |  |  |
| 1 dB Input Compression | P1dB | 1000MHz 4 ; see Figure 22 |  | 16 |  | dBm |
| DC ELECTRICAL CHARACTERISTICS |  |  |  |  |  |  |
| Input HighVoltage | V INH | V DD = 2.25V to 2.75V | 1.7 |  |  | V |
|  |  | V DD = 1.65V to 1.95V | 0.65V DD |  |  | V |
| Input LowVoltage | V INL | V DD = 2.25V to 2.75V |  |  | 0.7 | V |
|  |  | V DD = 1.65V to 1.95V |  |  | 0.35V DD | V |
| Input Leakage Current | I I | 0V≤V IN ≤ 2.75V |  | ±0.1 | ±1 | µA |
| CAPACITANCE 2 |  | f = 1MHz |  |  |  |  |
| RF Port On Capacitance | C RF ON |  |  | 3 |  | pF |
| Digital Input Capacitance | C |  |  | 2 |  | pF |
| POWER REQUIREMENTS |  |  |  |  |  |  |
| V DD |  |  | 1.65 |  | 2.75 | V |
| Quiescent Power Supply Current | I DD | Digital inputs = 0V orV DD |  | 0.1 | 2.5 | µA |

1 Typical values are at VDD = 2.5 V and 25°C, unless otherwise stated.

2  Guaranteed by design, not subject to production test.

3 Video feedthrough is the dc transience at the output of any port of the switch when the control voltage is switched from high to low or low to high in a 50 Ω test setup, measured with 1 ns rise time pulses and 500 MHz bandwidth.

4  Less than 100 MHz, refer to the AN-952 Application Note for more information about power handling.

## CONTINOUS CURRENT PER CHANNEL

Table 2.

| Parameter | 25°C | 85°C | 105°C | 125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| CONTINUOUS CURRENT PER CHANNEL 1 |  |  |  |  |  | 20-lead LFCSP, θ JA = 30.4°C/W, dc bias = 0.5V |
| V DD = 2.75 V,V SS = 0V | 93.1 | 10.8 | 5.9 | 3.3 | mAmaximum |  |
| V DD = 1.65 V,V SS = 0V | 82.6 | 10.8 | 5.9 | 3.3 | mAmaximum |  |

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 3.

| Parameter | Rating |
| - | - |
| V DD toGND 1 | -0.5V to +4V |
| Inputs toGND 1 | -0.5V toV DD +0.3V 2 |
| Continuous Current | Data 3 + 15% |
| Input Power 4 | 18dBm |
| Operating Temperature Range(Industrial) | -55°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature | 150°C |
| Lead Temperature, Soldering (10 sec) | 300°C |
| IR Reflow, Peak Temperature (<20 sec) | 235°C |
| Electrostatic Discharge (ESD) | 1 kV |

- 1 Tested at +125°C.
- 2 RFx off port inputs to ground = -0.5 V to VDD - 0.5 V.

3 See Table 2.

4 Input power is tested with switch in both open and close position. Power is applied on RFx, while RFC is terminated to a 50 Ω resistor to GND.

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

Thermal performance is directly linked to printed circuit board (PCB) design and operating environment. Careful attention to PCB thermal design is required.

## Table 4. Thermal Resistance

| PackageType | θ JA | θ JC | Unit |
| - | - | - | - |
| CP-20-6 1 | 30.4 | 2.83 | °C/W |

- 1  Test condition: thermal impedance simulated values are based on JEDEC 2S2P thermal test board with four thermal vias. See JEDEC JESD51.

## Table 5. Truth Table

| A1 | A0 | EN | OnSwitch 1 |
| - | - | - | - |
| X 2 | X 2 | 1 | None |
| 0 | 0 | 0 | RF1 |
| 0 | 1 | 0 | RF2 |
| 1 | 0 | 0 | RF3 |
| 1 | 1 | 0 | RF4 |

- 1  Off switches have 50 Ω termination to GND.
- 2 X means don't care.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

Table 6. Pin Function Descriptions

| Pin No. | Mnemonic | Function |
| - | - | - |
| 0 | EPAD | Exposed Pad. The exposed pad is tied to the substrate, GND. |
| 1, 3, 4, 6, 7, 9, 10, 12, 13, 15, 20 | GND | Ground Reference Points for All Circuitry on the Device. |
| 2 | RF1 | RF 1 Port. |
| 5 | RF3 | RF 3 Port. |
| 8 | RFC | Common RF Port for Switch. |
| 11 | RF4 | RF 4 Port. |
| 14 | RF2 | RF 2 Port. |
| 16 | A1 | Logic Control Input 1. |
| 17 | A0 | Logic Control Input 0. |
| 18 | EN | Active Low Digital Input.When high, the device is disabled and all switches are off.When low, Ax logic inputs determine on switches. |
| 19 | V DD | Power Supply Input. This device operates from 1.65V to 2.75 V.V DD must bedecoupledtoGND. |

## TYPICAL PERFORMANCE CHARACTERISTICS

Figure 3. Insertion Loss vs. Frequency for VDD &gt; 2.2 V (RFx to RFC)

<!-- image -->

14326-014

<!-- image -->

Figure 4. Insertion Loss vs. Frequency for VDD &gt; 2.2 V (RFx to RFC) Zoomed View of Figure 3

<!-- image -->

Figure 5. Insertion Loss vs. Frequency for VDD &lt; 2 V (RFx to RFC)

<!-- image -->

Figure 6. Insertion Loss vs. Frequency over Various Temperature (RFx to RFC)

Figure 7. Isolation vs. Frequency over Supplies (RFx to RFC)

<!-- image -->

Figure 8. Isolation vs. Frequency over Various Temperature (RFx to RFC)

<!-- image -->

<!-- image -->

Figure 9. Return Loss vs. Frequency (RFx to RFC)

<!-- image -->

Figure 10. Crosstalk vs. Frequency

<!-- image -->

Figure 11. Switch Timing

<!-- image -->

Figure 12. Video Feedthrough

Figure 13. Third-Order Intermodulation Intercept (IP3) vs. Frequency

<!-- image -->

Figure 14. 1 dB Input Compression vs. Frequency (DC Bias Not Used)

<!-- image -->

## TEST CIRCUITS

<!-- image -->

Figure 15. Switch Timing, tON (EN) and tOFF (EN)

<!-- image -->

Figure 16. Switch Timing, tRISE and tFALL

<!-- image -->

Figure 17. Off Isolation

Figure 18. Insertion Loss

<!-- image -->

Figure 19. Crosstalk

<!-- image -->

14326-109

Figure 20. Video Feedthrough

<!-- image -->

Figure 21. Third-Order Intermodulation Intercept (IP3)

<!-- image -->

Figure 22. 1 dB Input Compression (P1dB)

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TOJEDEC STANDARDS MO-220-WGGD-1

Figure 23. 20-Lead Lead Frame Chip Scale Package [LFCSP]

4 mm × 4 mm Body and 0.75 mm Package Height (CP-20-6)

Dimensions shown in millimeters

## ORDERING GUIDE

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADG904SCPZ-EP | -55°C to +125°C | 20-Lead Lead Frame Chip Scale Package [LFCSP] | CP-20-6 |
| ADG904SCPZ-EP-RL7 | -55°C to +125°C | 20-Lead Lead Frame Chip Scale Package [LFCSP] | CP-20-6 |

<!-- image -->

02-13-2017-B