<!-- lastmod 2018-01-17 -->
<!-- image -->

## FEATURES

44 V Supply Maximum Rating VSS to VDD Analog Signal Range Single-/Dual-Supply Specifications Wide Supply Ranges (10.8 V to 16.5 V) Microprocessor Compatible (100 ns WR Extended Plastic Temperature Range

<!-- image -->

## CMOS Latched

## 4-/8-Channel Analog Multiplexers

## ADG529A

## FUNCTIONAL BLOCK DIAGRAMS

<!-- image -->

Pulse) (-40 ° C to +85 ° C) Low Leakage (20 pA typ) Low Power Dissipation (28 mW max) Available in 18-Lead DIP/SOIC and 20-Lead PLCC Packages Superior Alternative to: DG528 DG529 GENERAL DESCRIPTION The ADG528A and ADG529A are CMOS monolithic analog multiplexers with eight channels and four dual channels, respectively. On-chip latches facilitate microprocessor interfacing. The ADG528A switches one of eight inputs to a common output, depending on the state of three binary addresses and an enable input. The ADG529A switches one of four differential inputs to a common differential output, depending on the state of two binary addresses and an enable input. Both devices have TTL and 5 V CMOS logic-compatible digital inputs. The ADG528A and ADG529A are designed on an enhanced LC 2 MOS process, which gives an increased signal capability of VSS to VDD and enables operation over a wide range of supply voltages. The devices can comfortably operate anywhere in the 10.8 V to 16.5 V single- or dual-supply range. These multiplexers also feature high switching and low RON. PRODUCT HIGHLIGHTS 1. Single-/dual-supply specifications with a wide tolerance. The devices are specified in the 10.8 V to 16.5 V range for both single- and dual-supplies. 2. Easily Interfaced The ADG528A and ADG529A can be easily interfaced with microprocessors. The WR signal latches the state of the address control lines and the enable line. The RS signal clears both the address and enable data in the latches resulting in no output (all switches off). RS can be tied to the microprocessor reset pin. 3. Extended Signal Range The enhanced LC 2 MOS processing results in a high breakdown and an increased analog signal range of VSS to VDD. 4. Break-Before-Make Switching Switches are guaranteed break-before-make so that input signals are protected against momentary shorting. 5. Low Leakage Leakage currents in the range of 20 pA make these multiplexers suitable for high precision circuits. OBSOLETE

## ADG529A-SPECIFICATIONS

## DUAL SUPPLY (V DD = +10.8 V to +16.5 V, V SS = -10.8 V to -16.5 V, unless otherwise noted.)

| Parameter | ADG528A ADG529A K Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A K Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A B Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A B Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A T Version -55 ° C to +25 ° C +125 ° C | ADG528A ADG529A T Version -55 ° C to +25 ° C +125 ° C | Units | Comments |
| - | - | - | - | - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |  |  |  |  |
| Analog Signal Range | V SS V DD 280 | V SS V DD | V SS V DD 280 | V SS V DD | V SS V DD | V SS V DD | V min V max Ω typ | -10 V ≤ V S ≤ +10 V, I DS = 1 mA; Test Circuit 1 |
| R ON |  | 600 | 450 | 600 | 280 | 600 | Ω max |  |
|  | 450 |  |  |  | 450 |  | Ω max | V = 15 V ( ± 10%), V |
|  | 300 | 400 | 300 | 400 |  | 400 | Ω | DD SS = -15 V ( ± 10%) ± |
| R ON Drift |  |  |  |  | 300 0.6 |  | max %/ ° C %typ | V DD = 15 V ( ± 5%), V SS = -15 V ( 5%) -10 V ≤ V ≤ +10 V, I = 1 mA |
| R Match | 0.6 5 |  | 0.6 |  | 5 |  | typ | S DS -10 V ≤ V S ≤ +10 V, I DS = 1 mA |
| ON I S (OFF), Off Input | 0.02 |  | 5 |  |  |  |  |  |
| Leakage |  |  | 0.02 |  | 0.02 |  | nA typ | V1 = ± 10 V, V2 = /H11007 10 V; Test Circuit 2 |
|  | 1 | 50 | 1 | 50 | 1 | 50 | nA max |  |
| I D (OFF), Off Input Leakage | 0.04 |  | 0.04 |  | 0.04 |  | nA typ | V1 = ± 10 V, V2 = /H11007 10 V; Test Circuit 3 |
| ADG528A | 1 | 100 | 1 | 100 | 1 | 100 | nA max |  |
| ADG529A |  | 50 | 1 |  | 1 | 50 | nA max |  |
| Channel | 1 |  |  | 50 |  |  |  |  |
| I D (ON), On Leakage | 0.04 |  | 0.04 |  | 0.04 |  | nA typ | V1 = ± 10 V, V2 = /H11007 10 V; Test Circuit 4 |
| ADG528A | 1 | 100 | 1 | 100 | 1 | 100 | nA max |  |
| ADG529A | 1 | 50 | 1 | 50 | 1 | 50 | nA max |  |
| I DIFF , Differential Off Output Leakage |  |  |  | 25 |  | 25 | nA | OBSOLETE |
| (ADG529A only) |  | 25 |  |  |  |  | max | V1 = ± 10 V, V2 = /H11007 10 V; Test Circuit 5 |
| DIGITAL CONTROL V INH , Input High Voltage |  | 2.4 |  | 2.4 0.8 |  | 2.4 0.8 | V min |  |
| V INL , Input Low Voltage I INL or I INH C IN Digital Input |  | 0.8 1 |  | 1 |  | 1 | V max µ A | V = 0 to V |
| Capacitance |  |  |  |  |  |  | max | IN DD |
|  | 8 |  |  |  |  |  |  |  |
|  |  |  | 8 |  | 8 |  | pF max |  |
| DYNAMIC CHARACTERISTICS t TRANSITION | 200 300 | 1 400 | 200 300 | 400 | 200 | 400 | ns typ | V1 = ± 10 V, V2 = /H11007 10 V; Test Circuit 6 |
| t OPEN | 50 25 | 10 | 50 25 | 10 | 300 50 | 10 | ns max ns typ | Test Circuit 7 |
| t ON (EN, WR ) | 200 | 400 | 200 |  | 25 200 |  | ns min | Test Circuits 8 and 9 |
| t OFF (EN, RS ) | 300 |  | 300 | 400 | 300 | 400 | ns typ ns max |  |
|  | 200 |  |  |  |  |  | ns typ | Test Circuits 8 and 10 |
|  |  |  | 200 |  | 200 |  |  |  |
|  | 300 | 400 | 300 | 400 | 300 | 400 | ns max |  |
| t W Write Pulse Width t S Address, | 100 | 120 | 100 | 120 | 100 | 130 | ns min | See Figure 1 |
| Enable Setup Time t H , Address, |  | 100 |  | 100 |  | 100 | ns min | See Figure 1 |
| Enable Hold Time |  | 10 100 |  | 10 |  | 10 | ns min ns min | See Figure 1 See Figure 2 |
| t RS Reset Pulse Width OFF Isolation | 68 |  | 68 | 100 | 68 | 100 | dB typ | V EN = 0.8 V, R L = 1 = 15 pF, |
|  | 50 |  | 50 |  |  |  |  | k Ω , C L = 100 kHz |
|  | 5 |  |  |  | 50 5 |  | dB min | V S = 7 V rms, f |
| C S (OFF) |  |  | 5 |  |  |  | pF typ | V EN = 0.8 V |
| C D (OFF) ADG528A | 22 11 |  | 22 |  | 22 11 |  | pF typ | V EN = 0.8 V |
| ADG529A Q INJ , Charge Injection | 4 |  | 11 |  |  |  | pF typ | R S = 0 Ω , V S |
|  |  |  | 4 |  | 4 |  | pC typ | = 0 V; Test Circuit 11 |

| Parameter | ADG528A ADG529A K Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A B Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A T Version -55 ° C to +25 ° C +125 ° C | Units | Comments |
| - | - | - | - | - | - |
| POWER SUPPLY I DD | 0.6 1.5 20 0.2 10 | 0.6 1.5 0.2 2.8 | 0.6 1.5 0.2 10 2.8 | mA typ mA max µ A typ mA max mWtyp | V IN = V INL or V INH |
| I SS |  | 20 | 20 |  | V IN = V INL or V INH |
| Power Dissipation | 2.8 | 10 |  | mWmax |  |

| Parameter | ADG528A ADG529A K Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A B Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A T Version -55 ° C to +25 ° C +125 ° C | Units | Comments |  |  |  |  |
| - | - | - | - | - | - | - | - | - | - |
| ANALOG SWITCH Analog Signal Range R ON R ON Drift R ON Match I S (OFF), Off Input Leakage I D (OFF), Off Input Leakage ADG528A ADG529A I D (ON), On Channel Leakage ADG528A ADG529A I DIFF , Differential Off | GND GND V DD V DD 500 700 1000 0.6 5 0.02 1 50 0.04 1 100 1 50 0.04 1 100 1 50 | GND GND V DD V DD 500 700 1000 0.6 5 0.02 1 50 0.04 1 100 1 50 0.04 1 100 1 50 | GND GND V DD V DD 500 700 1000 0.6 5 0.02 50 0.04 100 50 0.04 100 50 | V min V max Ω typ Ω max %/ ° C typ %typ nA typ 1 nA max nA typ 1 nA max 1 nA max nA typ nA max nA max | GND ≤ V S ≤ +10 V, I DS = 0.5 mA; Test Circuit 1 GND ≤ V S ≤ +10 V, I DS = 0.5 mA GND ≤ V S ≤ +10 V, I DS = 0.5 mA V1 = +10 V/GND, V2 = GND/+10 V; Test Circuit 2 V1 = +10 V/GND, V2 = GND/+10 V; Test Circuit 3 V1 = +10 V/GND, V2 = GND/+10 Test Circuit 4 OBSOLETE |  |  |  |  |
| V INH , Input High Voltage V INL , Input Low Voltage I INL or I INH C IN Digital Input Capacitance DYNAMIC CHARACTERISTICS t TRANSITION | 2.4 0.8 1 |  | 300 600 | 8 pF max ns typ ns max ns typ ns min | V1 = +10 V/GND, V2 = GND/+10 V; Test Circuit 6 |  | 8 |  | 1 |
| DIGITAL CONTROL |  | 8 300 | 2.4 0.8 1 |  |  |  |  |  |  |
| Output Leakage (ADG529A only) | 25 | 25 | 25 | 1 1 | V; |  |  |  |  |
|  |  | 2.4 0.8 1 |  | nA max V min V max | V1 = +10 V/GND, V2 = GND/+10 V; Test Circuit 5 |  |  |  |  |
|  |  |  |  | µ A max | V IN = 0 to V DD |  |  |  |  |
|  | 300 450 600 | 450 50 |  |  |  |  |  |  |  |
| t OPEN WR | 10 | 25 | 450 50 25 10 |  | Test Circuit 7 | 600 | 50 25 |  |  |
| t ON (EN, ) t OFF (EN, RS ) | 250 600 | 10 250 450 600 | 250 600 | ns typ ns max | Test Circuits 8 and 9 |  |  |  |  |
|  | 120 | 600 | 450 250 | ns typ ns max | Test Circuits 8 and 10 |  |  |  |  |
| t W Write Pulse Width |  | 120 | 100 130 | ns min | See Figure 1 |  |  |  |  |
|  |  | 100 |  |  |  |  |  |  |  |
|  | 600 |  |  |  |  |  |  |  |  |
|  |  | 450 |  |  |  |  |  |  |  |
|  |  | 250 |  |  |  |  |  |  |  |
|  |  |  | 600 |  |  |  |  |  |  |
|  |  |  | 450 |  |  |  |  |  |  |
|  | 250 450 |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  | 450 |  |  |
|  |  |  |  |  |  |  |  | 100 |  |

## ADG529A

| Parameter | ADG528A ADG529A K Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A B Version -40 ° C to +25 ° C +85 ° C | ADG528A ADG529A T Version -55 ° C to +25 ° C +125 ° C | Units | Comments |
| - | - | - | - | - | - |
| DYNAMIC CHARACTERISTICS 1 (Cont'd) | DYNAMIC CHARACTERISTICS 1 (Cont'd) | DYNAMIC CHARACTERISTICS 1 (Cont'd) | DYNAMIC CHARACTERISTICS 1 (Cont'd) | DYNAMIC CHARACTERISTICS 1 (Cont'd) | DYNAMIC CHARACTERISTICS 1 (Cont'd) |
| t S Address, Enable Setup Time t H Address, Enable Hold Time t RS Reset Pulse Width OFF Isolation C S (OFF) C D (OFF) ADG528A ADG529A Q INJ , Charge Injection POWER SUPPLY I DD Power Dissipation | 100 10 100 68 50 5 22 11 4 0.6 1.5 11 25 | 100 10 100 68 50 5 22 11 4 0.6 1.5 10 25 | 100 10 100 68 50 5 22 11 4 0.6 1.5 10 25 | ns min ns min ns min dB typ dB min pF typ pF typ pF typ pC typ mA typ mA max mWtyp mWmax | See Figure 1 See Figure 1 See Figure 2 V EN = 0.8 V, R L = 1 k Ω , C L = 15 pF, V S = 3.5 V rms, f = 100 kHz V EN = 0.8 V V EN = 0.8 V R S = 0 Ω , V S = 0 V; Test Circuit 11 V IN = V INL or V INH |

## NOTE

1 Sample tested at +25 ° C to ensure compliance.

Specifications subject to change without notice.

## 68 68 68 50 50 50 5 5 5 22 22 22 11 11 11 4 4 4 0.6 0.6 0.6 1.5 1.5 11 10 10 25 25 OBSOLETE

## CAUTION

ESD  (electrostatic  discharge)  sensitive  device.  Electrostatic  charges  as  high  as  4000 V  readily accumulate on the human body and test equipment and can discharge without detection. Although the ADG528A/ADG529A features proprietary ESD protection circuitry, permanent damage may occur on devices subjected to high energy electrostatic discharges. Therefore, proper ESD precautions are recommended to avoid performance degradation or loss of functionality.

## PIN CONFIGURATIONS

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS 1

| (T A = +25 ° C, unless otherwise noted) | (T A = +25 ° C, unless otherwise noted) |
| - | - |
| V DD to V SS . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . .44 V |
| V DD to GND . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . .25 V |
| V SS to GND . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . -25 V |
| Analog Inputs 2 | Analog Inputs 2 |
| Voltage at S, D . . . . . . . . . V SS - | 2 V to V DD + 2 V or 20 mA, whichever Occurs First |
| Continuous Current, S or D . . . . . . | . . . . . . . . . . . . . 20 mA |
| Pulsed Current, S or D 1 ms duration, 10% Duty Cycle . . | . . . . . . . . . . . . . 40 mA |
| Digital Inputs 1 Voltage at A, EN, WR , RS . . . . . . V SS - 4 V to V DD + 4 V or | Digital Inputs 1 Voltage at A, EN, WR , RS . . . . . . V SS - 4 V to V DD + 4 V or |
| Power Dissipation (Any Package) Up to +75 ° C . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | .470mW |
| Derates above +75 ° C . . . . . . . . . . . . | . . . . . . . . . . . 6 mW/ ° C |
| Operating Temperature | Operating Temperature |
| Commercial (K Version) . . . . . . . . . | . . . . . .-40 ° C to +85 ° C |
| Industrial (B Version) . . . . . . . . . . . | . . . . . .-40 ° C to +85 ° C |
| Extended (T Version) . . . . . . . . . . . | . . . . .-55 ° C to +125 ° C |
| Storage Temperature Range . . . . . . . . | . . . . .-65 ° C to +150 ° C |
| Lead Temperature (Soldering, 10 sec) | . . . . . . . . . . . . +300 ° C |

1 Stresses above those listed under 'Absolute Maximum Ratings' may cause permanent damage to the device. This is a stress rating only and functional operation of the device at these or any other conditions above those indicated in the operational sections of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

2 Overvoltage at A, EN, WR , RS , S or D will be clamped by diodes. Current should be limited to the maximum rating above.

| Model | Temperature Range | Package Description | Package Option 1 |
| - | - | - | - |
| ADG528AKN ADG528AKP ADG528AKP-REEL ADG528ABQ ADG528ATQ ADG528ABCHIPS ADG528ATCHIPS | -40 ° C to +85 ° C -40 ° C to +85 ° C -40 ° C to +85 ° C -40 ° C to +85 ° C -55 ° C to +125 ° C | PDIP PLCC PLCC CERDIP CERDIP DIE DIE | N-18 P-20A P-20A Q-18 Q-18 |
| ADG529AKN ADG529AKP ADG529AKRW ADG529AKRW-REEL ADG529AKRW-REEL7 ADG529ABQ ADG529ATQ ADG529ABCHIPS ADG529ATCHIPS | -40 ° C to +85 ° C -40 ° C to +85 ° C -40 ° C to +85 ° C -40 ° C to +85 ° C -40 ° C to +85 ° C -40 ° C to +85 ° C -55 ° C to +125 ° C | PDIP PLCC SOIC SOIC SOIC CERDIP CERDIP DIE DIE | N-18 P-20A RW-18 RW-18 RW-18 Q-18 Q-18 |

ORDERING GUIDE OBSOLETE

NOTES

1 N = Plastic DIP; P = Plastic Leaded Chip Carrier (PLCC); Q = Cerdip; RW = SOIC.

## ADG529A

<!-- image -->

## ADG529A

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

ADG529A Figure 1 shows the timing sequence for latching the switch address and enable inputs. The latches are level sensitive; therefore, while WR is held low, the latches are transparent and the switches respond to the address and enable inputs. This input data is latched on the rising edge of WR . Figure 2 shows the Reset Pulse Width, tRS, and Reset Turn-off Time, tOFF ( RS ). Note: All digital input signals rise and fall times measured from 10% to 90% of 3 V. tR = tF = 20 ns. OBSOLETE

## Typical Performance Characteristics-ADG529A

The multiplexers are guaranteed functional with reduced single or dual supplies down to 4.5 V.

<!-- image -->

<!-- image -->

<!-- image -->

TPC 1. RON as a Function of VD(VS): Dual Supply Voltage, TA = +25 ° C TPC 2. Leakage Current as a Function of Temperature (Note: Leakage Currents Reduce as the Supply Voltages Reduce) TPC 4. Trigger Levels vs. Power Supply Voltage, Dual or Single Supply, TA = +25 ° C TPC 5. tTRANSITION vs. Supply Voltage: Dual and Single Supplies, TA = +25 ° C (Note: For VDD and |VSS| &lt; 10 V; V1 = VDD/VSS, V2 = VSS/VDD. See Test Circuit 6) OBSOLETE

TPC 6. IDD vs. Supply Voltage: Dual or Single Supply, TA = +25 ° C

<!-- image -->

TPC 3. RON as a Function of VD(VS): Single Supply Voltage, TA = +25 ° C

<!-- image -->

<!-- image -->

## ADG529A

## Test Circuits

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

Test Circuit 1. RON Test Circuit 2. IS (OFF) Test Circuit 3. ID (OFF) Test Circuit 4. ID (ON) Test Circuit 5. IDIFF Test Circuit 6. Switching Time of Multiplexer, tTRANSITION OBSOLETE

Test Circuit 7. Break-Before-Make Delay, tOPEN

<!-- image -->

*SIMULARCONNECTIONFORADGS2SA

<!-- image -->

<!-- image -->

<!-- image -->

Test Circuit 8. Enable Delay, tON (EN), tOFF (EN) Test Circuit 9. Write Turn-On Time, tON ( WR ) Test Circuit 10. Reset Turn-Off Time, tOFF ( RS ) OBSOLETE

Test Circuit 11. Charge Injection

## ADG529A

## ADG529A

## TERMINOLOGY

RON

Ohmic resistance between terminals D and S

RON Match

Difference between the RON of any two channels

RON Drift

Change in RON versus temperature

IS (OFF)

Source terminal leakage current when the switch is off.

ID (OFF)

Drain terminal leakage current when the switch is off.

ID (ON)

Leakage current that flows from the closed switch into the body.

VS (VD)

Analog voltage on terminal S or D

CS (OFF)

CD (OFF)

CIN

tON (EN)

tOFF (EN)

Delay time between the 50% and 10% points of the digital input and switch 'OFF' condition

tTRANSITION

Delay time between the 50% and 90% points of the digital inputs and switch 'ON' condition

when switching from one address state to another.

tOPEN

'OFF' time measured between 50% points of

both switches when switching from one address state to another

VINL

Maximum input voltage for Logic '0'

VINH

Minimum input voltage for Logic '1'

<!-- image -->

<!-- image -->

Channel input capacitance for 'OFF' condition Channel output capacitance for 'OFF' condition Digital input capacitance Delay time between the 50% and 90% points of the digital input and switch 'ON' condition. I INL (IINH) Input current of the digital input VDD Most positive voltage supply VSS Most negative voltage supply IDD Positive supply current I SS Negative supply current OUTLINE DIMENSIONS 18-Lead Plastic Dual In-Line Package [PDIP] (N-18) Dimensions shown in inches and (millimeters) CONTROLLING DIMENSIONS ARE IN INCHES; MILLIMETER DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN COMPLIANT TO JEDEC STANDARDS MO-095AD 20-Lead Plastic Leaded Chip Carrier [PLCC] (P-20A) Dimensions shown in inches and (millimeters) OBSOLETE

COMPLIANT TO JEDEC STANDARDS MO-047AA CONTROLLING DIMENSIONS ARE IN INCHES; MILLIMETER DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR

REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN

## OUTLINE DIMENSIONS

<!-- image -->

## ADG529A

## Revision History

| Location | Page |
| - | - |
| 10/04-Data Sheet Changed from Rev. A to Rev. B |  |
| Deleted 20-Lead LCC package . . . . . . . . . . . . . . . . | . .Universal |
| Changes to FEATURES . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . 5 |
| Changes to ORDERING GUIDE . . . . . . . . . . . . . . | . . . . . . . . 6 |
| SOIC added to DIP PIN CONFIGURATION . . . . | . . . . . . . . 5 |
| Updated OUTLINE DIMENSIONS . . . . . . . . . . . | . . . . . . . . 9 |

OBSOLETE