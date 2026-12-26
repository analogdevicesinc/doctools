<!-- lastmod 2016-12-06 -->
<!-- image -->

## Enhanced  Product

## FEATURES

Wideband switch: -3 dB at 4.5 GHz Absorptive switch High off isolation:  38 dB at 1 GHz Low insertion  loss: 0.8 dB at 1 GHz Single  1.65 V to 2.75 V power supply CMOS/LVTTL control logic Tiny 3 mm  × 3 mm  LFCSP package Low power consumption  (&lt;2.5 µA)

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications (AQEC standard) Military temperature range: -55°C to +125°C Controlled manufacturing  baseline 1 assembly/test site 1 fabrication site Enhanced product change notification

Qualification  data available on request

## APPLICATIONS

Wireless communications General-purpose radio frequency (RF) switching Dual-band applications High speed filter selection Digital transceiver front-end switch IF switching Tuner  modules Antenna  diversity switching  list

## GENERAL DESCRIPTION

The ADG901-EP is a wideband switch that uses a CMOS process to provide high isolation and low insertion loss to 1 GHz. The ADG901-EP is an absorptive (matched) switch with 50 Ω terminated shunt legs. This switch is designed such that the isolation is high over the dc to 1 GHz frequency range. The ADG901-EP has on-board CMOS control logic, thus eliminating the need for external controlling circuitry. The control inputs are both CMOS and LVTTL compatible. The low power consumption of this CMOS device makes it ideally suited to wireless applications and general-purpose  high frequency switching.

Additional application and technical information can be found in the ADG901 data sheet.

[Document  Feedback](https://form.analog.com/Form_Pages/feedback/documentfeedback.aspx?doc=ADG901-EP.pdf&product=ADG901-EP&rev=A)

I n f o r m a t i o n fur ni s h e d by Anal og Devi ce s i s bel i e v e d to be accura t e and r e l i abl e . However , no r e s p o n s i b i l i t y i s as s u m e d by  A na l og Devi ce s for i t s us e , nor  for any  i nfr i n g e m e n t s of  pa t e nt s   or   ot h e r r i g h t s of  t hi r d parti e s tha t may  re s ul t fr om  i t s us e . Speci fi ca t i o n s   s u b j e c t   t o   c h a n g e   w i t h o u t   n o t i c e .   N o l i ce ns e i s gra nt e d by i m p l i c a t i o n or  ot he r w i s e under  a ny   pa t e nt or  pa t e nt r i g h t s of  A na l og Devi ce s . Tr a d e m a r ks and re gi s t e re d tr a d e m a r ks ar e   t h e   p r o p e r t y of t he i r r e s p e c t i v e owners .

## Wideband, 38 dB Isolation at 1 GHz, CMOS 1.65 V to 2.75 V, SPST Switch

[ADG901-EP](http://www.analog.com/ADG901?doc=ADG901-EP.pdf)

## FUNCTIONAL BLOCK DIAGRAM

14327-001

<!-- image -->

## PRODUCT HIGHLIGHTS

1. -38 dB Off Isolation at 1 GHz
2. 0.8 dB Insertion Loss at 1 GHz
3. Tiny 8-Lead LFCSP Package

<!-- image -->

14327-002

Figure 2. Off Isolation  vs. Frequency

14327-003

Figure 3. Insertion Loss vs. Frequency

<!-- image -->

## ADG901-EP

## TABLE OF CONTENTS

| Features .............................................................................................. |
| - |
| Enhanced Product Features ............................................................ |
| Applications....................................................................................... |
| General Description......................................................................... |
| Functional Block Diagram .............................................................. |
| Product Highlights ........................................................................... |
| Revision History ............................................................................... |
| Specifications..................................................................................... |
| Continous Current Per Channel ................................................ |
| REVISION HISTORY |
| 1 2 /2016-Rev. 0 to Rev.A Change to Product Title................................................................... |

9/2016-Revision 0: Initial Version Enhanced Product

| Absolute Maximum Ratings ............................................................5 |
| - |
| Thermal Resistance.......................................................................5 |
| ESD Caution...................................................................................5 |
| Pin Configurations and Function Descriptions............................6 |
| Typical Performance Characteristics ..............................................7 |
| Terminology.......................................................................................9 |
| Test Circuits..................................................................................... 10 |
| Outline Dimensions....................................................................... 11 |
| Ordering Guide .......................................................................... 11 |

## SPECIFICATIONS

VDD = 1.65 V to 2.75 V , GND = 0 V , input power = 0 dBm, temperature range = -55°C to +125°C, unless otherwise noted.

Table 1.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ 1 | Max | Unit |
| - | - | - | - | - | - | - |
| AC ELECTRICAL CHARACTERISTICS |  |  |  |  |  |  |
| -3 dB Frequency 2 |  |  |  | 4.5 |  | GHz |
| Insertion Loss | S 21 ,S 12 | DC to 100 MHz;V DD = 2.5V± 10%, see Figure 19 |  | 0.4 | 0.7 | dB |
|  |  | 500 MHz;V DD = 2.5 V ± 10% |  | 0.6 | 1 | dB |
|  |  | 1000 MHz;V DD = 2.5 V ± 10% |  | 0.8 | 1.25 | dB |
| Isolation-RF1 to RF2 | S 21 ,S 12 | 100 MHz | 55 | 61 |  | dB |
|  |  | 500 MHz | 40 | 45 |  | dB |
|  |  | 1000 MHz | 31 | 38 |  | dB |
| Return Loss (On Channel) 2 | S 11 ,S 22 | DC to 100 MHz | 18 | 28 |  | dB |
|  |  | 500 MHz |  | 25 |  | dB |
|  |  | 1000 MHz |  | 20 |  | dB |
| Return Loss (Off Channel) 2 | S 11 ,S 22 | DC to 100 MHz | 15 | 23 |  | dB |
|  |  | 500 MHz |  | 21 |  | dB |
|  |  | 1000 MHz |  | 19 |  | dB |
| OnSwitching Time 2 | t ON | 50% CTRL to90% RF, see Figure 16 |  | 4 | 6.5 | ns |
| Off SwitchingTime 2 | t OFF | 50% CTRL to10% RF, see Figure 16 |  | 6.5 | 10.5 | ns |
| Rise Time 2 | t RISE | 10% to90% RF, see Figure 17 |  | 3.1 | 5.5 | ns |
| Fall Time 2 | t F ALL | 90% to10% RF, see Figure 17 |  | 6.0 | 9.5 | ns |
| Third-Order Intermodulation Intercept | IP3 | 900 MHz/901MHz,4 dBm,seeFigure21 | 28.5 | 36 |  | dBm |
| Video Feedthrough 3 |  | See Figure 20 |  | 2.5 |  | mV p-p |
| INPUT POWER |  |  |  |  |  |  |
| 1 dB Input Compression 4 | P1dB | 1000 MHz; see Figure 22 |  | 17 |  | dBm |
| DC ELECTRICAL CHARACTERISTICS |  |  |  |  |  |  |
| Input High Voltage | V INH | V DD = 2.25 Vto2.75 V | 1.7 |  |  | V |
|  | V INH | V DD = 1.65 Vto1.95 V | 0.65 V DD |  |  | V |
| Input LowVoltage | V INL | V DD = 2.25 Vto2.75 V |  |  | 0.7 | V |
|  | V INL | V DD = 1.65 Vto1.95 V |  |  | 0.35 V | V |
| Input Leakage Current | I I | 0 ≤ V IN ≤ 2.75 V |  | ±0.1 | ±1 | µA |
| CAPACITANCE 2 |  |  |  |  |  |  |
| RF1/RF2, RF Port OnCapacitance | C RF on | f = 1 MHz |  | 1.2 |  | pF |
| CTRL Input Capacitance | C CTRL | f = 1 MHz |  | 2.1 |  | pF |
| POWER REQUIREMENTS |  |  |  |  |  |  |
| V DD |  |  | 1.65 |  | 2.75 | V |
| Quiescent Power Supply Current | I DD | Digital inputs = 0 V or V DD |  | 0.1 | 2.5 | µA |

1  Typical  values are at VDD = 2.5 V and 25°C, unless otherwise specified.

2  Guaranteed by design, not subject to production  test.

3  Video feedthrough is the dc transience at the output of any port of the switch when the control voltage  is switched from high to low or low to high in a 50 Ω test setup, measured with 1 ns rise time pulses and 500 MHz bandwidth.

4  For  less than 100 MHz, refer to the AN-952 Application Note for more information about power handling.

## CONTINOUS CURRENT PER CHANNEL

Table 2.

| Parameter | 25°C | 85°C | 105°C | 125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| CONTINUOUS CURRENT PER CHANNEL 1 V DD = 2.75 V,V SS = 0 V | 70 | 7 | 3.85 | 2.8 | mAmaximum | 8-lead LFCSP , θ JA = 48°C/W, dc bias = 0.5 V |
| V DD = 1.65 V,V SS = 0 V | 56 | 7 | 3.85 | 2.8 | mAmaximum |  |

1  Guaranteed by design, not subject to production  test.

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise  specified.

## Table 3.

| Parameter | Rating |
| - | - |
| V DD toGND 1 | -0.5 Vto+4 V |
| Inputs toGND 1, 2 | -0.5 VtoV DD + 0.3 V |
| Continuous Current | Data 3 + 15% |
| Input Power 4 | 18 dBm |
| Operating Temperature Range (Industrial) | -55°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature | 150°C |
| LeadTemperature, Soldering (10 sec) | 300°C |
| IR Reflow,Peak Temperature (<20 sec) | 235°C |
| ESD | 1 kV |

- 4  The switch is tested in both the open and closed positions. In the closed condition,  power is applied to RF1, and RF2 is terminated to a 50 Ω resistor to GND. In the open condition,  power is applied  to RF1 and RF2.

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods  may affect product reliability.

## THERMAL RESISTANCE

Thermal performance is directly linked to printed circuit board (PCB) design and operating environment. Careful attention to PCB thermal design is required.

## Table 4. Thermal Resistance

| Package Type | θ JA | θ JC | Unit |
| - | - | - | - |
| CP-8-13 1 | 48 | 1 | °C/W |

- 1  Test condition:  thermal impedance simulated values are based on JEDEC  2S2P thermal test board with four thermal vias. See JEDEC  JESD51.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATIONS AND FUNCTION DESCRIPTIONS

Figure 4. 8-Lead LFCSP Pin Configuration

<!-- image -->

Table 5. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | V DD | Power Supply Input. These devices can be operated from 1.65V to 2.75 V; decoupleV DD to GND. |
| 2 | CTRL | CMOS or LVTTL Logic Level. CTRL input must not exceedV DD . |
| 3, 5, 6, 7 | GND | Ground Reference Point for All Circuitry on the Device. RF1 Port. RF2 Port. |
| 4 | RF1 |  |
| 8 | RF2 |  |
|  | EPAD | Exposed Pad. The LFCSP package has an exposed pad. The exposed pad must be tied to the substrate, GND. |

## Table 6. Truth Table

|  | Signal Path |
| - | - |
| 0 | RF1 isolated from RF2 |
| 1 | RF1 to RF2 |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 5. Insertion Loss vs. Frequency over Supplies (S12 and S21)

<!-- image -->

Figure 6. Insertion Loss vs. Frequency over Supplies (S12 and S21) (Zoomed Figure 5 Plot)

<!-- image -->

Figure 7. Insertion Loss vs. Frequency over Supplies (S12 and S21)

<!-- image -->

Figure 8. Insertion Loss vs. Frequency over Temperature (S12 and S21)

Figure 9. Off Isolation vs. Frequency over Supplies (S12 and S21)

<!-- image -->

Figure 10. Off Isolation vs. Frequency over Temperature (S12 and S21)

<!-- image -->

<!-- image -->

Figure 11. Return Loss vs. Frequency (S11)

Figure 12. Switch Timing

<!-- image -->

Figure 14. IP3 vs. Frequency

<!-- image -->

<!-- image -->

14327-015

Figure 15. P1dB vs. Frequency (DC Bias Not Used)

<!-- image -->

## TERMINOLOGY

## VDD

Most positive power supply potential.

## IDD

Positive supply current.

## GND

Ground (0 V) reference.

## CTRL

Logic control input.

## VINL

Maximum input voltage for Logic 0.

## VINH

Minimum input voltage for Logic 1.

## IINL (IINH)

Input current of the digital input.

## CIN

Digital input capacitance.

## t ON

Delay between applying the digital control input and the output switching on.

## t OFF

Delay between applying the digital control input and the output switching off.

## t RISE

Rise time. Time for the RF signal to rise from 10% to 90% of the on level.

## t FALL

Fall time. Time for the RF signal to fall from 90% to 10% of the on level.

## Off Isolation

The attenuation between input and output ports of the switch when the switch control voltage is in the off condition.

## Insertion Loss

The attenuation between input and output ports of the switch when the switch control voltage is in the on condition.

## P1dB

1 dB compression point. The RF input power level at which the switch insertion loss increases by 1 dB over its low level value. It is a measure of how much power the on switch can handle before the insertion loss increases by 1 dB.

## IP3

Third-order  intermodulation intercept. This is a measure of the power in false tones that occur when closely spaced tones are passed through a switch, whereby the nonlinearity of the switch causes these false tones to be generated.

## Return Loss

The amount of reflected power relative to the incident power at a port. Large return loss indicates good matching. By measuring return loss the VSWR can be calculated from conversion charts. voltage standing wave ratio (VSWR) indicates the degree of matching present at a switch RF port.

## Video Feedthrough

The spurious  signals present at the RF ports of the switch when the control voltage is switched from high to low or low to high without an RF signal present.

## TEST CIRCUITS

VDD

0.1µF

RF1

CTRL

0.1µF

VS

VS

RF1

CTRL

VCTRL

RF1

CTRL

VCTRL

CTRL

VDD

GND

RF2

RF2

VOUT

RL

50Ω

VOUT

RL

50Ω

RF2

50Ω

OFF ISOLATION = 20 LOG

VOUT

VS

Figure 18. Off Isolation

RF2

50Ω

INSERTION LOSS = 20 LOG

Figure 19. Insertion Loss

VCTRL

VOUT

VCTRL

VOUT

10%

50%

tON

Figure 16. Switching Timing: tON, tOFF

VDD

VDD

RF1

GND

t

RISE

Figure 17. Switch Timing: tRISE ,  t FALL

VDD

0.1µF

VDD

ADG901-EP

50Ω

GND

VDD

0.1µF

VDD

ADG901-EP

50Ω

GND

50%

90%

90%

50%

10%

tOFF

50%

90%

tFALL

RL

50Ω

50Ω

VS

NETWORK

ANALYZER

RL

VOUT

50Ω

50Ω

VS

NETWORK

ANALYZER

VOUT

VS

VOUT

10%

14327-016

14327-017

14327-018

14327-019

OSCILLOSCOPE

SPECTRUM

ANALYZER

RF1

CTRL

VCTRL

RF1

CTRL

50Ω

VDD

0.1µF

VDD

ADG901-EP

50Ω

GND

VCTRL

Figure 20. Video Feedthrough

VDD

0.1µF

VDD

ADG901-EP

50Ω

GND

Figure 21. IP3

<!-- image -->

Figure 22. P1dB

RF2

50Ω

COMBINER

RF2

NC

RF

SOURCE

RF

SOURCE

14327-020

14327-021

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TOJEDEC STANDARDS MO-229-WEED-4

05-11-2016-A

Figure 23. 8-Lead Lead Frame Chip Scale Package [LFCSP] 3 mm × 3 mm Body and 0.75 mm Package Height (CP-8-13)

Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option | Branding |
| - | - | - | - | - |
| ADG901SCPZ-EP | -55°C to +125°C | 8-Lead Lead Frame Chip Scale Package [LFCSP] | CP-8-13 | S4K |
| ADG901SCPZ-EP-RL7 | -55°C to +125°C | 8-Lead Lead Frame Chip Scale Package [LFCSP] | CP-8-13 | S4K |

## ORDERING GUIDE

1  Z =  RoHS Compliant  Part.

<!-- image -->