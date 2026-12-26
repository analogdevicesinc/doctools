<!-- lastmod 2015-12-01 -->
<!-- image -->

## FEATURES

1.8 V to 5.5 V single supply 4 Ω (max) on resistance -3 dB bandwidth &gt; 200 MHz Rail-to-rail operation 6-lead SOT-23 package Fast switching times: tON = 12 ns tOFF = 6 ns Typical power consumption: (&lt; 0.01 µW) TTL/CMOS compatible Military temperature range: -55°C to +125°C

## APPLICATIONS

Battery-powered systems Communication systems Sample-and-hold systems Audio signal routing Video switching

Mechanical reed relay replacement

## GENERAL DESCRIPTION

The ADG719-EP is a monolithic CMOS SPDT switch. This switch is designed on a submicron process that provides low power dissipation yet gives high switching speed, low on resistance, and low leakage currents.

The ADG719-EP can operate from a single-supply range of 1.8 V to 5.5 V , making it ideal for use in battery-powered instruments and with the new generation of DACs and ADCs from Analog Devices, Inc.

Each switch of the ADG719-EP conducts equally well in both directions when on. The ADG719-EP exhibits break-beforemake switching action.

Because of the advanced submicron process, -3 dB bandwidths of greater than 200 MHz can be achieved.

The ADG719-EP is available in a 6-lead SOT-23 package.

Full details about this enhanced product are available in the ADG719 data sheet, which should be consulted in conjunction with this data sheet.

## CMOS 1.8 V to 5.5 V, 2.5 Ω 2:1 Mux/SPDT Switch in SOT-23

ADG719-EP

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

## PRODUCT HIGHLIGHTS

1. Supports defense and aerospace applications (AQEC standard).
2. Military temperature range: -55°C to +125°C.
3. Controlled manufacturing baseline.
4. One assembly and test site.
5. One fabrication site.
6. Enhanced product change notification.
7. Qualification data available on request.

## ADG719-EP

## TABLE OF CONTENTS

| Features .............................................................................................. |
| - |
| Applications....................................................................................... |
| Functional Block Diagram .............................................................. |
| General Description......................................................................... |
| Product Highlights ........................................................................... |
| Revision History ............................................................................... |
| Specifications..................................................................................... |

## REVISION HISTORY

4/10-Revision 0: Initial Version

| Absolute Maximum Ratings ............................................................5 |
| - |
| ESD Caution...................................................................................5 |
| Pin Configuration and Function Descriptions..............................6 |
| Typical Performance Characteristics ..............................................7 |
| Test Circuits........................................................................................9 |
| Outline Dimensions....................................................................... 11 |
| Ordering Guide .......................................................................... 11 |

## SPECIFICATIONS

VDD = 5 V ± 10%, GND = 0 V.

## Table 1.

| Parameter | +25°C | -55°Cto+125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |
| Analog Signal Range |  | 0V toV DD | V |  |
| On Resistance (R ON ) | 2.5 |  |  |  |
|  |  |  | Ωtyp | V S = 0VtoV DD , I S = -10 mA; |
|  | 4 | 7 | Ωmax | see Figure 13 |
| On Resistance Match Between Channels (∆R ON ) | 0.1 | 0.4 | Ωtyp | V S = 0VtoV DD , I S =-10mA |
| On Resistance Flatness (R FLAT(ON) ) | 0.75 |  | Ωmax |  |
|  |  | 1.5 | Ωtyp | V S = 0VtoV DD , I S =-10mA |
|  |  |  | Ωmax |  |
| LEAKAGE CURRENTS I S (Off) |  |  |  | V DD = 5.5V |
| Source Off Leakage | ±0.01 |  | nA typ | V S = 4.5 V/1 V,V D = 1 V/4.5 V; |
|  | ±0.25 | 1 | nA max | see Figure 14 |
| Channel On Leakage I D , I S (On) | ±0.01 |  | nA typ | V S =V D = 1V orV S =V D = 4.5 V; |
|  | ±0.25 | 5 | nA max | see Figure 15 |
| DIGITAL INPUTS |  |  |  |  |
| Input High Voltage,V INH |  | 2.4 | V min |  |
| LowVoltage,V |  | 0.8 | V max |  |
| Input INL |  |  |  |  |
| I INL or I INH | 0.005 |  | μA typ | V IN =V INL orV INH |
| Input Current |  |  |  |  |
|  |  | ±0.1 | μA max |  |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |
| t ON | 7 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  |  | 12 | ns max | V S = 3 V; see Figure 16 |
| t OFF | 3 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  |  | 6 | ns max | V S = 3 V; see Figure 16 |
| Break-Before-MakeTime Delay, t D | 8 |  | ns typ | R L = 300 Ω, C L = 35 pF, |
|  |  | 1 | ns min | V S1 =V S2 = 3 V; see Figure 17 |
| Off Isolation | -67 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 10 MHz |
|  | -87 | dB | typ | R L = 50 Ω, C L = 5 pF, f = 1 MHz; see Figure 18 |
| Channel-to-Channel Crosstalk | -62 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 10 MHz |
|  | -82 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 1 MHz; |
|  |  |  | MHztyp | see Figure 19 |
| Bandwidth -3 dB | 200 7 |  | pF typ | R L = 50 Ω, C L = 5 pF; see Figure |
| C S (Off) |  |  |  |  |
|  | 27 |  | pF typ |  |
| C D , C S (On) POWER REQUIREMENTS |  |  |  | V DD = 5.5V |
|  |  |  |  | Digital inputs = 0V or 5.5V |
| I DD | 0.001 |  | μA typ |  |
|  |  | 1.0 | μA max |  |

## ADG719-EP

VDD = 3 V ± 10%, GND = 0 V.

## Table 2.

| Parameter | +25°C | -55°Cto+125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| ANALOG SWITCH |  | 0V toV DD | V |  |
| Analog Signal Range |  |  |  |  |
| On Resistance (R ON ) | 6 |  | Ωtyp | V S = 0VtoV DD , I S = -10 mA; |
|  |  | 12 | Ωmax | see Figure 13 |
| On Resistance Match Between Channels (∆R ON ) | 0.1 |  | Ωtyp | V S = 0VtoV DD , I S =-10mA |
|  |  | 0.4 | Ωmax |  |
| On Resistance Flatness (R FLAT(ON) ) |  | 2.5 | Ωtyp | V S = 0VtoV DD , I S =-10mA |
| LEAKAGE CURRENTS |  |  |  | V DD = 3.3V |
| Source Off Leakage I S (Off) | ±0.01 |  | nA typ | V S = 3 V/1 V,V D = 1 V/3 V; |
|  | ±0.25 | 1 | nA max | see Figure 14 |
| Channel On Leakage I D , I S (On) | ±0.01 |  | nA typ | V S =V D = 1V orV S =V D = 3 V; |
| Channel On Leakage I D , I S (On) | ±0.25 | 5 | nA max | see Figure 15 |
| DIGITAL INPUTS |  |  |  |  |
| Input High Voltage,V INH |  | 2.0 | V min |  |
| Input LowVoltage,V INL |  | 0.8 | V max |  |
| Input Current |  |  |  |  |
| I INL or I INH | 0.005 |  | μA typ | V IN =V INL orV INH |
|  |  | ±0.1 | μA max |  |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |
| t ON | 10 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  |  | 15 | ns max | V S = 2 V; see Figure 16 |
| t OFF | 4 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  |  | 8 | ns max | V S = 2 V; see Figure 16 |
| Break-Before-MakeTime Delay, t D | 8 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  |  | 1 | ns min | V S1 =V S2 = 2 V; see Figure 17 |
| Off Isolation | -67 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 10 MHz |
| Channel-to-Channel Crosstalk | -87 -62 |  | dB typ dB typ | R L = 50 Ω, C L = 5 pF, f = 1 MHz; see Figure 18 R L = 50 Ω, C L = 5 pF, f = 10 MHz |
|  | -82 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 1 MHz; |
|  |  |  |  | see Figure 19 |
| Bandwidth -3 dB | 200 |  | MHztyp | R L = 50 Ω, C L = 5 pF; see Figure 20 |
| C S (Off) | 7 |  | pF typ |  |
| C D , C S (On) | 27 |  | pF typ |  |
| POWER REQUIREMENTS |  |  |  | V DD = 3.3V |
| I DD | 0.001 |  | μA typ |  |
|  | 1.0 |  | μA max |  |

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 3.

| Parameter | Rating |
| - | - |
| V DD toGND | -0.3V to +7V |
| Analog, Digital Inputs 1 | -0.3V toV DD + 0.3V or 30 mA, whichever occurs first |
| Peak Current, S orD | 100mA (Pulsed at 1 ms, 10% duty cycle max) |
| Continuous Current, S orD | 30mA |
| Operating Temperature Range | -55°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature | 150°C |
| SOT-23 Package θ JA Thermal Impedance 2 | 186.45°C/W |
| Reflow, Peak Temperature | 260(+0/-5)°C |
| Time at Peak Temperature ESD | 20 sec to 40 sec 1 kV |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

Only one maximum rating may be applied at any one time.

## ESD CAUTION

<!-- image -->

## ADG719-EP

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. 6-Lead SOT-23 Pin Configuration

<!-- image -->

Table 4. Pin description

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | IN | Digital Switch Control Pin. |
| 2 | VDD | Most Positive Power Supply Pin. |
| 3 | GND | Ground (0 V) Reference Pin. |
| 4 | S1 | Source Terminal. Can be used as an input or output. |
| 5 | D | Drain Terminal. Can be used as an input or output. |
| 6 | S2 | Source Terminal. Can be used as an input or output. |

## Table 5. Truth Table

| ADG719-EP IN | Switch S1 | Switch S2 |
| - | - | - |
| 0 | On | Off |
| 1 | Off | On |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 3. On Resistance vs. VD (VS), Single Supplies

<!-- image -->

Figure 4. On Resistance vs. VD (VS) for Different Temperatures, VDD = 3 V

<!-- image -->

Figure 5. On Resistance vs. VD (VS) for Different Temperatures, VDD = 5 V

<!-- image -->

Figure 6. Leakage Currents vs. Temperature

Figure 7. Leakage Currents vs. Temperature

<!-- image -->

Figure 8. Supply Current vs. Input Switching Frequency

<!-- image -->

## ADG719-EP

<!-- image -->

Figure 9. Off Isolation vs. Frequency

Figure 11. On Response vs. Frequency

<!-- image -->

<!-- image -->

Figure 12. Charge Injection vs. Source Voltage

<!-- image -->

## TEST CIRCUITS

<!-- image -->

Figure 13. On Resistance

<!-- image -->

Figure 14. Off Leakage

Figure 16. Switching Times

<!-- image -->

<!-- image -->

<!-- image -->

Figure 17. Break-Before-Make Time Delay, tD

<!-- image -->

<!-- image -->

<!-- image -->

Figure 18. Off Isolation

Figure 19. Channel-to-Channel Crosstalk

<!-- image -->

Figure 20. Bandwidth

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MO-178-AB

Figure 21. 6-Lead Small Outline Transistor Package [SOT-23] (RJ-6) Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option | Branding |
| - | - | - | - | - |
| ADG719SRJZ-EP-RL7 | -55°C to +125°C | 6-Lead SOT-23 | RJ-6 | S3T |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

121608-A

ADG719-EP

NOTES

<!-- image -->