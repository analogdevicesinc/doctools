<!-- lastmod 2017-08-21 -->
<!-- image -->

## FEATURES

44 V Supply Maximum Rating VSS to VDD Analog Signal Range Single-/Dual-Supply Specifications Wide Supply Ranges (10.8 V to 16.5 V) Microprocessor Compatible (100 ns WR Extended Plastic Temperature Range

Pulse) (-40 ° C to +85 ° C) Low Leakage (20 pA typ) Low Power Dissipation (28 mW max) Available in 18-Lead DIP/SOIC and 20-Lead PLCC Packages Superior Alternative to: DG528 DG529

ADG529A is obsolete

## GENERAL DESCRIPTION

The ADG528A and ADG529A are CMOS monolithic analog multiplexers with eight channels and four dual channels, respectively. On-chip latches facilitate microprocessor interfacing. The ADG528A switches one of eight inputs to a common output, depending on the state of three binary addresses and an enable input. The ADG529A switches one of four differential inputs to a common differential output, depending on the state of two binary addresses and an enable input. Both devices have TTL and 5 V CMOS logic-compatible digital inputs.

The ADG528A and ADG529A are designed on an enhanced LC 2 MOS process, which gives an increased signal capability of VSS to VDD and enables operation over a wide range of supply voltages. The devices can comfortably operate anywhere in the 10.8 V to 16.5 V single- or dual-supply range. These multiplex-ers also feature high switching and low RON.

The ADG529A is no longer available.

## CMOS Latched

## 4-/8-Channel Analog Multiplexers

[ADG528A](http://www.analog.com/ADG528A?doc=ADG528A.pdf)

## FUNCTIONAL BLOCK DIAGRAMS

<!-- image -->

## PRODUCT HIGHLIGHTS

1. Single-/dual-supply specifications with a wide tolerance. The devices are specified in the 10.8 V to 16.5 V range for both single- and dual-supplies.
2. Easily Interfaced

The ADG528A and ADG529A can be easily interfaced with microprocessors. The WR signal latches the state of the address control lines and the enable line. The RS signal clears both the address and enable data in the latches resulting in no output (all switches off). RS can be tied to the microprocessor reset pin.

3. Extended Signal Range The enhanced LC 2 MOS processing results in a high breakdown and an increased analog signal range of VSS to VDD.
4. Break-Before-Make Switching Switches are guaranteed break-before-make so that input signals are protected against momentary shorting.
5. Low Leakage

Leakage currents in the range of 20 pA make these multiplexers suitable for high precision circuits.

## ADG528A-SPECIFICATIONS

## DUAL SUPPLY (V DD = +10.8 V to +16.5 V, V SS = -10.8 V to -16.5 V, unless otherwise noted.)

| Parameter | ADG528A ADG529A K Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A K Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A B Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A B Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A T Version -55 ° C to +25 ° C +125 ° C | ADG528A ADG529A T Version -55 ° C to +25 ° C +125 ° C | Units | Comments |
| - | - | - | - | - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |  |  |  |  |
| Analog Signal Range | V SS | V SS | V SS | V SS | V SS | V SS | V min V max |  |
| R ON | V DD 280 | V DD | V DD 280 | V DD | V DD 280 | V DD | Ω typ | -10 V ≤ V S ≤ +10 V, I DS = 1 mA; Test Circuit 1 |
|  | 450 | 600 | 450 | 600 | 450 | 600 | Ω max |  |
|  | 300 | 400 | 300 | 400 |  |  | Ω max | V DD = 15 V ( ± 10%), V SS = -15 V ( ± 10%) |
| R Drift |  |  | 0.6 |  | 300 0.6 | 400 | Ω max %/ ° C typ | V DD = 15 V ( ± 5%), V SS = -15 V ( ± 5%) ≤ ≤ |
| ON R ON Match | 0.6 5 |  | 5 |  | 5 |  | %typ | -10 V V S +10 V, I DS = 1 mA -10 V ≤ V S ≤ +10 V, I DS = 1 mA |
| I S (OFF), Off Input |  |  |  |  | 0.02 |  | nA typ | V1 = ± 10 V, V2 = /H11007 10 V; Test |
| Leakage | 0.02 |  | 0.02 |  | 1 | 50 |  |  |
| I D (OFF), Off Input | 1 | 50 | 1 | 50 |  |  | nA max | Circuit 2 |
| Leakage ADG528A ADG529A | 0.04 1 | 100 | 0.04 1 | 100 | 0.04 1 | 100 50 | nA typ nA max nA max | V1 = ± 10 V, V2 = /H11007 10 V; Test Circuit 3 |
| I (ON), On Channel | 1 | 50 | 1 | 50 | 1 |  |  |  |
| D Leakage | 0.04 |  | 0.04 1 |  | 0.04 |  | nA typ | V1 = ± 10 V, V2 = /H11007 10 V; Test Circuit 4 |
| ADG528A | 1 1 | 100 50 | 1 | 100 50 | 1 1 | 100 50 | nA max nA max |  |
| ADG529A I DIFF , Differential Off Output Leakage (ADG529A only) |  | 25 |  | 25 |  | 25 | nA max | V1 = ± 10 V, V2 = /H11007 10 V; Test Circuit 5 |
| DIGITAL CONTROL V INH , Input High Voltage |  | 2.4 |  |  |  |  | V min |  |
| V INL , Input Low Voltage I INL or I INH |  | 0.8 1 |  | 2.4 0.8 1 |  | 2.4 0.8 1 | V max µ A max |  |
| C IN Digital Input Capacitance | 8 | 1 | 300 50 | 400 | 300 50 |  | ns max | V IN = 0 to V DD |
| DYNAMIC CHARACTERISTICS t TRANSITION | 50 |  | 8 |  | 8 |  | pF max | 6 |
|  | 200 300 | 400 | 200 |  | 200 | 400 | ns typ | V1 = ± 10 V, V2 = /H11007 10 V; Test Circuit Test Circuit 7 |
| t OPEN | 25 200 | 10 | 25 200 | 10 400 | 25 200 | 10 | ns typ ns min ns typ | Test Circuits 8 and 9 |
| t ON (EN, WR ) t OFF (EN, RS ) | 300 200 300 | 400 400 | 300 200 300 | 400 | 300 200 300 | 400 400 | ns max ns typ ns max | Test Circuits 8 and 10 |
| t W Write Pulse Width t S Address, Enable Setup Time t H , Address, | 100 | 120 100 | 100 | 120 | 100 | 130 | ns min | See Figure 1 |
| Enable Hold Time |  | 10 |  | 100 |  | 100 | ns min | See Figure 1 |
| t RS Reset Pulse Width | 68 | 100 |  | 10 100 |  | 10 | ns min | See Figure 1 See Figure 2 |
| OFF Isolation |  |  | 68 |  |  |  | ns min | V EN = 0.8 V, R L = 1 k Ω , C L = 15 |
|  | 50 |  | 50 |  | 68 | 100 | dB typ | pF, V S = 7 V rms, f = 100 kHz |
|  |  |  |  |  | 50 |  | dB min | V = 0.8 V |
| C S (OFF) C (OFF) | 5 |  | 5 |  | 5 |  | pF typ | EN |
| D ADG528A | 22 |  | 22 |  | 22 |  | pF typ | V = 0.8 V |
| ADG529A | 11 |  | 11 |  | 11 |  | pF typ | EN |
| Q , Charge Injection | 4 |  |  |  | 4 |  |  |  |
| INJ |  |  | 4 |  |  |  | pC typ | R S = 0 Ω , V S = 0 V; |
|  |  |  |  |  |  |  |  | Test Circuit |
|  |  |  |  |  |  |  |  | 11 |

| Parameter | ADG528A ADG529A K Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A B Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A T Version -55 ° C to +25 ° C +125 ° C | Units | Comments |
| - | - | - | - | - | - |
| POWER SUPPLY I DD I SS Power Dissipation | 0.6 1.5 20 0.2 10 2.8 | 0.6 1.5 20 0.2 10 2.8 | 0.6 1.5 20 0.2 10 2.8 | mA typ mA max µ A typ mA max mWtyp mWmax | V IN = V INL or V INH V IN = V INL or V INH |

NOTE

1 Sample tested at +25 ° C to ensure compliance.

Specifications subject to change without notice.

## SINGLE SUPPLY (V DD = +10.8 V to +16.5 V, V SS = GND = 0 V, unless otherwise noted.)

| Parameter | ADG528A ADG529A K Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A K Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A B Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A B Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A T Version -55 ° C to +25 ° C +125 ° C | ADG528A ADG529A T Version -55 ° C to +25 ° C +125 ° C | Units | Comments |
| - | - | - | - | - | - | - | - | - |
| ANALOG SWITCH Analog Signal Range R ON | GND V DD 500 | GND V DD | GND V DD 500 700 | GND V DD | GND V DD 500 | GND V DD | V min V max Ω typ | GND ≤ V S ≤ +10 V, I DS = 0.5 mA; Test Circuit 1 |
| R ON Drift R ON Match I S (OFF), Off Input Leakage | 700 0.6 5 0.02 | 1000 | 0.6 5 0.02 | 1000 | 700 0.6 | 1000 5 | Ω max %/ ° C typ %typ nA typ | GND ≤ V S ≤ +10 V, I DS = 0.5 mA GND ≤ V S ≤ +10 V, I DS = 0.5 mA V1 = +10 V/GND, V2 = GND/+10 V; |
| I D (OFF), Off Input Leakage ADG528A ADG529A | 1 0.04 1 1 | 50 | 1 0.04 1 | 50 | 0.02 1 0.04 | 50 | nA max nA typ nA max | Test Circuit 2 V1 = +10 V/GND, V2 = GND/+10 V; Test Circuit 3 |
| I D (ON), On Channel | 0.04 1 | 100 50 | 1 | 100 50 | 1 1 0.04 | 100 50 | nA max nA typ nA max | V1 = +10 V/GND, V2 = GND/+10 V; |
| Leakage ADG528A ADG529A I DIFF , Differential Off Output Leakage (ADG529A only) | 1 | 100 50 25 | 0.04 1 1 | 100 50 25 | 1 1 | 100 50 25 | nA max nA max | Test Circuit 4 V1 = +10 V/GND, V2 = GND/+10 V; Test Circuit 5 |
| DIGITAL CONTROL V INH , Input High Voltage V INL , Input Low Voltage I INL or I INH C IN Digital Input Capacitance | 8 | 2.4 0.8 1 1 | 8 | 2.4 0.8 1 | 8 | 2.4 0.8 1 | V min V max µ A max pF max | V IN = 0 to V DD |
| CHARACTERISTICS t TRANSITION t OPEN | 300 450 50 25 | 600 | 300 450 50 | 600 | 300 450 50 25 | 600 10 | ns typ ns max ns typ ns min | V1 = +10 V/GND, V2 = GND/+10 V; Test Circuit 6 Test Circuit 7 |
| DYNAMIC t ON (EN, WR ) t OFF (EN, RS ) | 250 450 | 10 | 25 250 | 10 | 250 |  | ns typ ns max | Test Circuits 8 and 9 |
|  | 250 450 | 600 | 450 250 | 600 | 450 250 450 | 600 600 | ns typ ns max | Test Circuits 8 and 10 |
|  |  | 600 | 450 | 600 |  |  |  |  |
| t W Write Pulse Width | 100 | 120 |  | 120 | 100 | 130 |  | See Figure 1 |
|  |  |  | 100 |  |  |  | ns min |  |

## ADG528A

| Parameter | ADG528A ADG529A K Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A B Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A T Version -55 ° C to +25 ° C +125 C | ° | Units | Comments |
| - | - | - | - | - | - | - |
| DYNAMIC CHARACTERISTICS 1 (Cont'd) | DYNAMIC CHARACTERISTICS 1 (Cont'd) | DYNAMIC CHARACTERISTICS 1 (Cont'd) | DYNAMIC CHARACTERISTICS 1 (Cont'd) | DYNAMIC CHARACTERISTICS 1 (Cont'd) | DYNAMIC CHARACTERISTICS 1 (Cont'd) | DYNAMIC CHARACTERISTICS 1 (Cont'd) |
| t S Address, Enable Setup Time t H Address, Enable Hold Time t RS Reset Pulse Width | 100 10 100 | 100 10 100 | 68 50 | 100 10 100 | ns min ns min ns min dB typ dB pF typ | See Figure 1 See Figure 1 See Figure 2 V EN = 0.8 V, R L = 1 k Ω , C L = 15 V S = 3.5 V rms, f = 100 kHz V = 0.8 V |
| OFF Isolation C S (OFF) C D (OFF) ADG528A ADG529A Q INJ , Charge Injection POWER SUPPLY | 68 50 5 11 4 | 68 50 5 | 5 |  | min pF typ pF typ pC typ mA mA mWmax | pF, EN V EN = 0.8 V R S = 0 Ω , V S = 0 V; Test Circuit 11 V IN = V INL or V INH |
|  | 22 | 22 11 4 | 22 11 4 0.6 10 | 25 |  |  |
| I DD | 0.6 25 | 0.6 | 1.5 25 | 1.5 | typ |  |
| Power Dissipation | 1.5 11 | 10 |  |  | max mWtyp |  |

NOTE

1 Sample tested at +25 ° C to ensure compliance.

Specifications subject to change without notice.

## PIN CONFIGURATIONS

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS 1

| (T A = +25 ° C, unless otherwise noted) | (T A = +25 ° C, unless otherwise noted) |
| - | - |
| V DD to V SS . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . .44 V |
| V DD to GND . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . .25 V |
| V SS to GND . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . -25 V |
| Analog Inputs 2 | Analog Inputs 2 |
| Voltage at S, D . . . . . . . . . V | SS - 2 V to V DD + 2 V or 20 mA, whichever Occurs First |
| Continuous Current, S or D . | . . . . . . . . . . . . . . . . . . 20 mA |
| Pulsed Current, S or D 1 ms duration, 10% Duty Cycle | . . . . . . . . . . . . . . . 40 mA |
| Digital Inputs 1 | Digital Inputs 1 |
| Voltage at A, EN, WR , RS . . . | . . . V SS - 4 V to V DD + 4 V or 20 mA, whichever Occurs First |
| Power Dissipation (Any Package) | Power Dissipation (Any Package) |
| Up to +75 ° C . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . .470mW |
| Derates above +75 ° C . . . . . . . | . . . . . . . . . . . . . . . . 6 mW/ ° C |
| Operating Temperature | Operating Temperature |
| Commercial (K Version) . . . . | . . . . . . . . . . .-40 ° C to +85 ° C |
| Industrial (B Version) . . . . . . | . . . . . . . . . . .-40 ° C to +85 ° C |
| Extended (T Version) . . . . . . | . . . . . . . . . .-55 ° C to +125 ° C |
| Storage Temperature Range . . . | . . . . . . . . . .-65 ° C to +150 ° C |
| Lead Temperature (Soldering, 10 sec) | . . . . . . . . . . . . +300 ° C |

1 Stresses above those listed under 'Absolute Maximum Ratings' may cause permanent damage to the device. This is a stress rating only and functional operation of the device at these or any other conditions above those indicated in the operational sections of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

2 Overvoltage at A, EN, WR , RS , S or D will be clamped by diodes. Current should be limited to the maximum rating above.

<!-- image -->

## ADG528A

## TRUTH TABLES

X = Don't Care

| A2 | A1 | A0 | EN | WR | RS | ON SWITCH PAIR |
| - | - | - | - | - | - | - |
| X | X | X | X |  | 1 | Retains Previous Switch Condition |
| X | X | X | X | X | 0 | NONE (Address and Enable Latches Cleared) |
| X | X | X | 0 | 0 | 1 | NONE |
| 0 | 0 | 0 | 1 | 0 | 1 | 1 |
| 0 | 0 | 1 | 1 | 0 | 1 | 2 |
| 0 | 1 | 0 | 1 | 0 | 1 | 3 |
| 0 | 1 | 1 | 1 | 0 | 1 | 4 |
| 1 | 0 | 0 | 1 | 0 | 1 | 5 |
| 1 | 0 | 1 | 1 | 0 | 1 | 6 |
| 1 | 1 | 0 | 1 | 0 | 1 | 7 |
| 1 | 1 | 1 | 1 | 0 | 1 | 8 |

ADG528A

| A1 | A0 | EN | WR | RS | ON SWITCH PAIR |
| - | - | - | - | - | - |
| X | X | X |  | 1 | Retains Previous Switch Condition |
| X | X | X | X | 0 | NONE (Address and Enable Latches Cleared) |
| X | X | 0 | 0 | 1 | NONE |
| 0 | 0 | 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 | 1 | 2 |
| 1 | 0 | 1 | 0 | 1 | 3 |
| 1 | 1 | 1 | 0 | 1 | 4 |
| X = Don't Care | X = Don't Care | X = Don't Care | X = Don't Care | X = Don't Care | ADG529A |

## TIMING DIAGRAMS

<!-- image -->

Figure 1 shows the timing sequence for latching the switch address and enable inputs. The latches are level sensitive; therefore, while WR is held low, the latches are transparent and the switches respond to the address and enable inputs. This input data is latched on the rising edge of WR .

Figure 2 shows the Reset Pulse Width, tRS, and Reset Turn-off Time, tOFF ( RS ).

Note: All digital input signals rise and fall times measured from 10% to 90% of 3 V. tR = tF = 20 ns.

## Typical Performance Characteristics-ADG528A

The multiplexers are guaranteed functional with reduced single or dual supplies down to 4.5 V.

<!-- image -->

TPC 1. RON as a Function of VD(VS): Dual Supply Voltage, TA = +25 ° C

<!-- image -->

TPC 2. Leakage Current as a Function of Temperature (Note: Leakage Currents Reduce as the Supply Voltages Reduce)

<!-- image -->

TPC 3. RON as a Function of VD(VS): Single Supply Voltage, TA = +25 ° C

<!-- image -->

TPC 4. Trigger Levels vs. Power Supply Voltage, Dual or Single Supply, TA = +25 ° C

TPC 5. tTRANSITION vs. Supply Voltage: Dual and Single Supplies, TA = +25 ° C (Note: For VDD and |VSS| &lt; 10 V; V1 = VDD/VSS, V2 = VSS/VDD. See Test Circuit 6)

<!-- image -->

TPC 6. IDD vs. Supply Voltage: Dual or Single Supply, TA = +25 ° C

<!-- image -->

## ADG528A

## Test Circuits

<!-- image -->

Test Circuit 1. RON

<!-- image -->

Test Circuit 2. IS (OFF)

<!-- image -->

Test Circuit 3. ID (OFF)

Test Circuit 4. ID (ON)

<!-- image -->

IDHFF = IDA(OFF)- IDB(OFF}

<!-- image -->

Test Circuit 5. IDIFF

<!-- image -->

Test Circuit 6. Switching Time of Multiplexer, tTRANSITION

Test Circuit 7. Break-Before-Make Delay, tOPEN

<!-- image -->

<!-- image -->

*SIMULARCONNECTIONFORADGS2SA

Test Circuit 8. Enable Delay, tON (EN), tOFF (EN)

<!-- image -->

Test Circuit 9. Write Turn-On Time, tON ( WR )

Test Circuit 10. Reset Turn-Off Time, tOFF ( RS )

<!-- image -->

Test Circuit 11. Charge Injection

<!-- image -->

## ADG528A

## ADG528A

## TERMINOLOGY

| R ON | Ohmic resistance between terminals D and S |
| - | - |
| R ON Match | Difference between the RON of any two channels |
| R ON Drift | Change in RON versus temperature |
| I S (OFF) | Source terminal leakage current when the switch is off. |
| I D (OFF) | Drain terminal leakage current when the switch is off. |
| I D (ON) | Leakage current that flows from the closed switch into the body. |
| V S (V D ) | Analog voltage on terminal S or D |
| C S (OFF) | Channel input capacitance for 'OFF' condition |
| C D (OFF) | Channel output capacitance for 'OFF' condition |
| C IN | Digital input capacitance |
| t ON (EN) | Delay time between the 50% and 90% points of the digital input and switch 'ON' condition. |

| t OFF (EN) | Delay time between the 50% and 10% points of the digital input and switch 'OFF' condition |
| - | - |
| t TRANSITION | Delay time between the 50% and 90% points of the digital inputs and switch 'ON' condition when switching from one address state to another. |
| t OPEN | 'OFF' time measured between 50% points of both switches when switching from one address state to another |
| V INL | Maximum input voltage for Logic '0' |
| V INH | Minimum input voltage for Logic '1' |
| I INL (I INH ) | Input current of the digital input |
| V DD | Most positive voltage supply |
| V SS | Most negative voltage supply |
| I DD | Positive supply current |
| I SS | Negative supply current |

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MS-001

CONTROLLING DIMENSIONSARE IN INCHES; MILLIMETER DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN. CORNER LEADS MAY BE CONFIGURED AS WHOLE OR HALF LEADS.

Figure 1. 18-Lead Plastic Dual In-Line Package [PDIP] Narrow Body (N-18)

Dimensions Shown in inches and (millimeters)

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MO-047-AA

CONTROLLING DIMENSIONS ARE IN INCHES; MILLIMETER DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 2. 20-Lead Plastic Leaded Chip Carrier [PLCC] (P-20)

Dimensions shown in inches and (millimeters)

070706-A

## ORDERING GUIDE

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADG528AKN | -40°C to +85°C | 18-Lead Plastic Dual In-Line Package [PDIP] | N-18 |
| ADG528AKNZ | -40°C to +85°C | 18-Lead Plastic Dual In-Line Package [PDIP] | N-18 |
| ADG528AKP | -40°C to +85°C | 20-Lead Plastic Leaded Chip Carrier [PLCC] | P-20 |
| ADG528AKP-REEL | -40°C to +85°C | 20-Lead Plastic Leaded Chip Carrier [PLCC] | P-20 |
| ADG528AKPZ | -40°C to +85°C | 20-Lead Plastic Leaded Chip Carrier [PLCC] | P-20 |
| ADG528AKPZ-REEL | -40°C to +85°C | 20-Lead Plastic Leaded Chip Carrier [PLCC] | P-20 |
| ADG528ATQ | -55°C to +125°C | 18-Lead Ceramic Dual In-Line Package [CERDIP] | Q-18 |
| ADG528ABCHIPS | -55°C to +125°C | DIE |  |

<!-- image -->

CONTROLLING DIMENSIONS ARE IN INCHES; MILLIMETERS DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 3. 18-Lead Ceramic Dual In-Line Package [CERDIP] (Q-18)

Dimensions shown in inches and (millimeters)

## Data Sheet

## REVISION HISTORY

| 8 /2017-Rev. B to Rev.C |
| - |
| Added ADG52 9 AObsolete Note....................................................1 |
| Updated Outline Dimensions........................................................11 |
| Changes to Ordering Guide`.........................................................12 |
| 10/2004-Rev. Ato Rev. B |
| Changes to Features ..........................................................................5 |
| Changes to Ordering Guide.............................................................6 |
| SOIC added to DIP Pin Configuration ..........................................5 |

<!-- image -->