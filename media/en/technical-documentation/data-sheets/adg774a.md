<!-- lastmod 2016-04-07 -->
<!-- image -->

Data Sheet

## FEATURES

Bandwidth: &gt;400 MHz Low insertion loss and on resistance: 2.2 Ω typical On resistance flatness: 0.3 Ω typical Single 3 V/5 V supply operation Very low distortion: &lt;0.3% Low quiescent supply current: 1 nA typical Fast switching times tON = 6 ns tOFF = 3 ns TTL-/CMOS-compatible Pb-free packages 16-lead QSSOP 16-lead 3 mm × 3 mm body LFCSP

## GENERAL DESCRIPTION

The ADG774A is a monolithic CMOS device comprising four 2:1 multiplexer/demultiplexers with high impedance outputs. The CMOS process provides low power dissipation yet offers high switching speed and low on resistance. The on resistance variation is typically less than 0.5 Ω over the input signal range.

The bandwidth of the ADG774A is typically 400 MHz and this, coupled with low distortion (typically 0.3%), makes the part suitable for switching of high speed data signals.

The on resistance profile is very flat over the full analog input range ensuring excellent linearity and low distortion. CMOS construction ensures ultralow power dissipation.

The ADG774A operates from a single 3.3 V/5 V supply and is TTL logic-compatible. The control logic for each switch is shown in the truth table (see Table 5).

## Low Voltage, 400 MHz, Quad 2:1 Mux with 3 ns Switching Time

[ADG774A](http://www.analog.com/ADG774A?doc=ADG774A.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

These switches conduct equally well in both directions when on. In the off condition, signal levels up to the supplies are blocked. The ADG774A switches exhibit break-before-make switching action.

## PRODUCT HIGHLIGHTS

1. Wide bandwidth data rates of &gt;400 MHz.
2. Ultralow power dissipation.
3. Low leakage over temperature.
4. Break-before-make switching prevents channel shorting when the switches are configured as a multiplexer.
5. Crosstalk is typically -70 dB @ 10 MHz.
6. Off isolation is typically -65 dB @ 10 MHz.
7. Available in compact 3 mm × 3 mm LFCSP.

## ADG774A

| TABLE OF CONTENTS |  |
| - | - |
| Features .............................................................................................. 1 | ESD Caution...................................................................................5 |
| Functional Block Diagram .............................................................. 1 | Pin Configurations and Function Descriptions............................6 |
| General Description......................................................................... 1 | Typical Performance Characteristics ..............................................7 |
| Product Highlights ........................................................................... 1 | Test Circuits........................................................................................9 |
| Revision History ............................................................................... 2 | Terminology.................................................................................... 11 |
| Specifications..................................................................................... 3 | Application Circuits ....................................................................... 12 |
| Single Supply................................................................................. 3 | Outline Dimensions....................................................................... 13 |
| Absolute Maximum Ratings............................................................ 5 | Ordering Guide .......................................................................... 13 |
| REVISION HISTORY 4/16-Rev. B to Rev.C Changed CP-16-3 to CP-16-27....................................Throughout Changes to Figure 3 and Table 4..................................................... 6 Updated Outline Dimensions....................................................... 13 |  |
| Changes to Ordering Guide.......................................................... 13 8/06-Rev. Ato Rev. B Updated Format..................................................................Universal Added LFCSP Model..........................................................Universal Added Lead-Free Models ..................................................Universal |  |
| Changes to Table 3............................................................................ 5 Updated Outline Dimensions....................................................... 13 Changes to Ordering Guide.......................................................... 13 4/03-Rev. 0 to Rev.A |  |
| Changes to TPCs 9-11..................................................................... 5 Updated Outline Dimensions......................................................... 8 |  |

## 7/01-Revision 0: Initial Version

## SPECIFICATIONS

## SINGLE SUPPLY

VDD = 5 V ± 10%, GND = 0 V, all specifications TMIN to TMAX, unless otherwise noted. 1

## Table 1.

|  | BVersion | BVersion |  |  |
| - | - | - | - | - |
| Parameter | 25°C | T MIN toT MAX | Unit | Test Conditions/Comments |
| ANALOG SWITCH |  |  |  |  |
| Analog Signal Range |  | 0 to 2.5 |  |  |
| On Resistance, R ON | 2.2 |  | V |  |
|  |  |  | Ωtyp | V D = 0V to 1 V, I S =-10mA |
|  | 3.5 0.15 | 4 | Ωmax Ωtyp | V D = 0V to 1 V, I S =-10mA |
| On Resistance Match Between Channels, ∆R |  |  | Ωmax |  |
| On Resistance Flatness, R FLAT(ON) | 0.3 | 0.5 | Ωtyp | V D = 0V to 1 V, I S =-10mA |
|  |  | 0.6 | Ωmax |  |
| LEAKAGE CURRENTS |  |  |  |  |
| Source Off Leakage, I S (OFF) | ±0.001 |  | nA typ | V D = 3 V/1 V,V S = 1 V/3 V, see Figure 17 |
|  | ±0.1 | ±0.25 | nA max |  |
| Drain Off Leakage, I D (OFF) | ±0.001 | ±0.25 | nA typ | V D = 3 V/1 V,V S = 1 V/3 V, see Figure 17 |
|  | ±0.1 |  | nA max |  |
| Channel On Leakage, I D , I S (ON) | ±0.001 |  | nA typ | V D =V S = 3 V/1 V, see Figure 18 |
|  |  |  | nA max |  |
|  | ±0.1 | ±0.25 |  |  |
| DIGITAL INPUTS |  |  |  |  |
| Input High Voltage,V INH |  | 2.4 | V min |  |
| Input LowVoltage,V INL |  | 0.8 | V max |  |
| I INL or I INH | 0.001 |  | µA typ | V IN =V INL orV INH |
| Input Current |  | ±0.1 |  |  |
| Digital Input Capacitance, C IN DYNAMIC CHARACTERISTICS 2 | 3 6 |  | pF typ ns typ | C L = 35 pF, R L = 50 Ω,V S = 2 V, see Figure 22 |
| t ON , t ON (EN) |  | 12 | ns max |  |
| t OFF , t OFF (EN) |  | 3 | ns typ | C L = 35 pF, R L = 50 Ω,V S = 2 V, see Figure 22 |
|  |  | 6 | ns max |  |
| Break-Before-Make Time Delay, t |  | 3 | ns typ | C L = 35 pF, R L = 50 Ω,V S1 =V S2 = 2 V, see Figure |
| D |  |  |  | 23 |
|  |  |  | dB typ | f = 10 MHz, R L = 50 Ω, see Figure 20 |
|  | 1 | -70 | ns min |  |
| Off Isolation |  | -65 |  |  |
| Bandwidth -3 dB |  | 400 | MHz typ |  |
| Distortion |  | 0.3 |  | R L = 50 Ω, see Figure 19 |
|  |  | 5 |  |  |
| Charge Injection |  | 6 | %typ pC typ | R L = 100Ω |
| C S (OFF) |  |  | pF typ |  |
|  |  |  | pF typ | C L = 1 nF, see Figure 24,V S = 0V |
| C D (OFF) |  | 7.5 12 | pF typ |  |
| C D , C S (ON) |  |  |  | V DD = 5.5V Digital inputs = 0V orV |
| POWER REQUIREMENTS I DD | 1 0.001 |  | µA max µA typ | DD |

## ADG774A

VDD = 3 V ± 10%, GND = 0 V, all specifications TMIN to TMAX, unless otherwise noted. 1

## Table 2.

|  | BVersion | BVersion |  |  |
| - | - | - | - | - |
| Parameter | 25°C | T MIN toT MAX | Unit | Test Conditions/Comments |
| ANALOG SWITCH |  |  |  |  |
| Analog Signal Range |  | 0 to 1.5 |  |  |
| On Resistance, R ON | 4 |  | V |  |
|  | 6 |  | Ωtyp | V D = 0V to 1 V; I S =-10mA |
|  |  | 7 | Ωmax |  |
| On Resistance Match Between | Channels, ∆ R ON 0.15 | 0.5 | Ωtyp | V D = 0V to 1 V, I S =-10mA |
| On Resistance Flatness, R |  |  | Ωmax |  |
| FLAT(ON) | 1.5 |  | Ωtyp | V D = 0V to 1 V, I S =-10mA |
|  |  | 3 | Ωmax |  |
| LEAKAGE CURRENTS |  |  |  |  |
| Source Off Leakage, I S (OFF) | ±0.001 |  | nA typ | V D = 2 V/1 V,V S = 1 V/2 V, see Figure 17 |
|  | ±0.1 | ±0.25 | nA max |  |
| Drain Off Leakage, I D (OFF) | ±0.001 ±0.1 | ±0.25 | nA typ nA max | V D = 2 V/1 V,V S = 1 V/2 V, see Figure 17 |
|  |  | ±0.25 |  | 18 |
| Channel On Leakage, I D , I S (ON) | ±0.001 |  | nA typ | V D =V S = 2 V/1 V, see Figure |
|  | ±0.1 |  | nA max |  |
| DIGITAL INPUTS Input High Voltage,V INH Input LowVoltage,V INL |  |  |  |  |
| Input Current |  | 2.0 | V min |  |
| I INL or I INH | 0.001 | ±0.1 | µA typ µA max | V IN =V INL orV INH 22 |
| DYNAMIC CHARACTERISTICS t ON , t ON (EN) |  | 7 | ns typ | C L = 35 pF, R L = 50 Ω,V S = 1.5 V, see Figure |
| t , t (EN) |  | 14 | ns max | C = 35 pF, R = 50 Ω,V = 1.5 V, see Figure 22 |
| OFF OFF Break-Before-Make Time Delay, t D |  | 4 | ns typ ns max | L L S C L = 35 pF, R L = 50 Ω,V S1 =V S2 = 1.5 V, see Figure |
|  |  | 8 3 | ns typ | 23 |
|  |  | 1 | dB typ |  |
|  |  |  | min |  |
| Off Isolation |  | -65 | dB typ | f = 10 MHz, R L =50Ω 21 |
|  |  |  | ns |  |
| Channel-to-Channel Crosstalk Distortion |  | -70 |  | f = 10 MHz, R L = 50 Ω, see Figure |
|  |  | 400 | MHz typ |  |
|  |  | 1.5 | %typ | R L = 50 Ω, see Figure 19 |
| Bandwidth -3 dB Charge Injection |  | 4 5 | pC typ | R L = 100Ω |
| C S (OFF) |  | 7.5 | pF typ | C L = 1 nF, see Figure 24,V S = 0V |
|  |  | 12 | pF typ |  |
| C D (OFF) C D , C S (ON) |  | 1 | pF typ | V DD = 3.3V |
| REQUIREMENTS | 0.001 |  |  |  |
| POWER I DD |  |  | µA max µA typ | Digital inputs = 0V orV DD |

## ABSOLUTE MAXIMUM RATINGS

TA = 25 ° C, unless otherwise noted.

## Table 3.

| Parameters | Rating |
| - | - |
| V DD toGND | -0.3V to +6V |
| Analog, Digital Inputs 1 | -0.3VtoV DD +0.3Vor30mA, whichever occurs first |
| Continuous Current, S orD | 100mA |
| Peak Current, S orD | 300 mA(pulsed at 1 ms, 10% duty cycle max) |
| Operating Temperature Range Industrial (B Version) | -40°C to +85°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature | 150°C |
| Thermal Impedance, θ JA 16-Lead QSSOP | 105.44°C/W 2 |
| 16-LeadLFCSP(3mm×3mm) | 48.7°C/W 2 |
| Lead Temperature Soldering Vapor Phase (60 sec) | 215°C |
| Infrared (15 sec) | 220°C |
| Reflow Soldering (Pb-free) Peak Temperature | 260°C (+0°C/-5°C) |
| Time at Peak Temperature | 10 sec to 40 sec |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATIONS AND FUNCTION DESCRIPTIONS

Figure 2. QSOP Pin Configuration

<!-- image -->

Table 4. Pin Function Descriptions

| Pin No. | Pin No. |  |  |
| - | - | - | - |
| QSOP | LFCSP | Mnemonic | Function |
| 1 | 15 | IN | Logic Control Input. |
| 2 | 16 | S1A | Source Terminal 1A. May be an input or output. |
| 3 | 1 | S1B | Source Terminal 1B May be an input or output. |
| 4 | 2 | D1 | Drain Terminal D1. May be an input or output. |
| 5 | 3 | S2A | Source Terminal 2A. May be an input or output. |
| 6 | 4 | S2B | Source Terminal 2B. May be an input or output. |
| 7 | 5 | D2 | Drain Terminal D2. May be an input or output. |
| 8 | 6 | GND | Ground (0 V) Reference. |
| 9 | 7 | D3 | Drain Terminal D3. May be an input or output. |
| 10 | 8 | S3B | Source Terminal 3B. May be an input or output. |
| 11 | 9 | S3A | Source Terminal 3A. May be an input or output. |
| 12 | 10 | D4 | Drain Terminal D4. May be an input or output. |
| 13 | 11 | S4B | Source Terminal 4B. May be an input or output. |
| 14 | 12 | S4A | Source Terminal 4A. May be an input or output. |
| 15 | 13 | EN | Logic Control Input.When high, all switches are disabled. |
| 16 | 14 | V DD | Most Positive Power Supply Potential. |
| Not applicable | 17 | EPAD | Exposed Pad. The exposed pad must be tied to GND. |

| Table 5. Truth Table | Table 5. Truth Table | Table 5. Truth Table | Table 5. Truth Table | Table 5. Truth Table | Table 5. Truth Table | Table 5. Truth Table |
| - | - | - | - | - | - | - |
| EN | IN | D1 | D2 | D3 | D4 | Function |
| 1 | X | Hi-Z | Hi-Z | Hi-Z | Hi-Z | DISABLE |
| 0 | 0 | S1A | S2A | S3A | S4A | IN = 0 |
| 0 | 1 | S1B | S2B | S3B | S4B | IN = 1 |

Figure 3. LFCSP Pin Configuration

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 4. On Resistance as a Function of Drain (VD) or Source (VS) Voltage for VDD = 5 V ± 10%

<!-- image -->

Figure 5. On Resistance as a Function of Drain (VD) or Source (VS) Voltage for VDD = 3 V ± 10%

<!-- image -->

Figure 6. On Resistance as a Function of Drain (VD) or Source (VS) Voltage for Different Temperatures with 5 V Single Supplies

<!-- image -->

Figure 7. On Resistance as a Function of Drain (VD) or Source (VS) Voltage for Different Temperatures with 3 V Single Supplies

Figure 8. Leakage Current as a Function of Drain (VD) or Source (VS) Voltage for VDD = 5 V

<!-- image -->

Figure 9. Leakage Current as a Function of Drain (VD) or Source (VS) Voltage for VDD = 3 V

<!-- image -->

<!-- image -->

Figure 10. Leakage Current as a Function of Temperature, VDD = 5 V

Figure 11. Leakage Current as a Function of Temperature, VDD = 3 V

<!-- image -->

Figure 15. Charge Injection vs. Source Voltage

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## TEST CIRCUITS

<!-- image -->

Figure 16. On Resistance

<!-- image -->

Figure 17. Off Leakage

<!-- image -->

Figure 18. On Leakage

<!-- image -->

Figure 19. Bandwidth

Figure 20. Off Isolation

<!-- image -->

Figure 21. Channel-to-Channel Crosstalk

<!-- image -->

VS

VS

IN

S1A

S1B

VS

EN

0.1µF

S

EN

0.1µF

VDD

DECODER

GND

5V

VDD

D

GND

5V

D1

VOUT

RL

100

Ω

CL

35pF

VOUT

Figure 22. Switching Times

3V

VOUT

0V

CL

RL

100

Ω

35pF

VOUT

VS

Figure 23. Break-Before-Make Time Delay

<!-- image -->

Figure 24. Charge Injection

3V

VIN

VIN

3V

VIN

VOUT

50%

90%

t ON

50%

tD

80%

50%

90%

t OFF

50%

80%

tD

QINJ = C L  ×

∆

02373-022

02373-023

∆

VOUT

VOUT

02373-027

## TERMINOLOGY

## VDD

Most positive power supply potential.

## GND

Ground (0 V) reference.

## S

Source terminal. May be an input or output.

## D

Drain terminal. May be an input or output.

## IN

Logic control input.

## EN

Logic control input.

## RON

Ohmic resistance between D and S.

## ∆ RON

On resistance match between any two channels, that is, RON max - RON min.

## RFLAT(ON)

Flatness is defined as the difference between the maximum and minimum value of on resistance as measured over the specified analog signal range.

## IS (OFF)

Source leakage current with the switch off.

## ID (OFF)

Drain leakage current with the switch off.

## ID, IS (ON)

Channel leakage current with the switch on.

## VD (VS)

Analog voltage on the D and S terminals.

## CS (OFF)

Off switch source capacitance.

## CD (OFF)

Off switch drain capacitance.

## CD, CS (ON)

On switch capacitance.

## tON

Delay between applying the digital control input and the output switching on. See Figure 22.

## tOFF

Delay between applying the digital control input and the output switching off.

## tD

Off time or on time measured between the 80% points of both switches when switching from one address state to another. See Figure 23.

## Crosstalk

A measure of unwanted signal that is coupled through from one channel to another because of parasitic capacitance.

## Off Isolation

A measure of unwanted signal coupling through an off switch.

## Bandwidth

Frequency response of the switch in the on state measured at 3 dB down.

## Distortion

RFLAT(ON)/RL

## APPLICATION CIRCUITS

<!-- image -->

02373-015

Figure 25. Full Duplex Transceiver

<!-- image -->

Figure 26. Loop Back

<!-- image -->

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MO-137-AB

CONTROLLING DIMENSIONSARE IN INCHES; MILLIMETER DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 29. 16-Lead Shrink Small Outline Package [QSOP] (RQ-16)

Dimensions shown in inches and (millimeters)

<!-- image -->

COMPLIANT TOJEDEC STANDARDS MO-220-WEED-6.

Figure 30. 16-Lead Lead Frame Chip Scale Package [LFCSP] 3 mm × 3 mm Body and 0.75 mm Package Height (CP-16-27) Dimensions shown in millimeters

01-26-2012-A

## ORDERING GUIDE

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADG774ABRQ-REEL7 | - 40°C to +85°C | 16-Lead Shrink Small Outline Package [QSOP] | RQ-16 |
| ADG774ABRQZ | - 40°C to +85°C | 16-Lead Shrink Small Outline Package [QSOP] | RQ-16 |
| ADG774ABRQZ-REEL | - 40°C to +85°C | 16-Lead Shrink Small Outline Package [QSOP] | RQ-16 |
| ADG774ABRQZ-REEL7 | - 40°C to +85°C | 16-Lead Shrink Small Outline Package [QSOP] | RQ-16 |
| ADG774ABCPZ-REEL | - 40°C to +85°C | 16-Lead Lead Frame Chip Scale Package [LFCSP] | CP-16-27 |
| ADG774ABCPZ-R2 | - 40°C to +85°C | 16-Lead Lead Frame Chip Scale Package [LFCSP] | CP-16-27 |

09-12-2014-A

ADG774A

NOTES

<!-- image -->

Data Sheet