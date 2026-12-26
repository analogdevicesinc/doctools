<!-- lastmod 2018-03-19 -->
<!-- image -->

## DICE/DWF SPECIFICATION DICE/DWF SPECIFICATION

## Radiation Hardened High Voltage Synchronous Step-Down Regulator Kit

## RHK3845MKDICE with Power NMOS FETs

## DIE CROSS REFERENCE

| LTC ® Finished Part Number | Order Part Number |
| - | - |
| RHK3845MK RHK3845MK | RHK3845MK DICE RHK3845MK DWF* |

Please refer to LTC standard product data sheet for other applicable product information. Each kit contains one RH3845MK die and two RH411MK dice.

*DWF = DICE in wafer form.

L , L T , L TC, L TM, Linear Technology, the Linear logo and Burst Mode are registered trademarks of Linear Technology Corporation. All other trademarks are the property of their respective owners.

## Description

The RHK3845MKDICE is a radiation hardened dice kit that includes one RH3845MK high voltage synchronous stepdown controller and two RH411MK power NMOS FETs. In its final hybrid configuration, the RHK3845MK is a wide input voltage range, step-down, synchronous switching regulator .  Input  voltage  range  is  7.5V  to  60V .  With  an external V CC  supply, minimum input can be reduced to 4.0V . The final hybrid supports output voltages up to 36V , and a switching frequency range of 100kHz to 500kHz. The bulk input and output capacitors, inductor , diodes and other passive elements are needed to finish the design. Note that Burst Mode ®  operation which is available in the LT3845 is not available in the RH3845 version.

## typical application

<!-- image -->

<!-- image -->

## RH3845MKDICE High Voltage Synchronous Step-Down Controller

## Description

The RH3845MK is a high voltage, synchronous, current mode controller for medium to high power , high efficiency supplies. It offers a wide 7.5V to 60V input range. With an external V CC  supply, minimum input is 4V . An onboard regulator simplifies the biasing requirements by providing IC power directly from V IN .

Additional features include an adjustable fixed operating frequency synchronizable to an external clock for noise sensitive  applications,  gate  drivers  capable  of  driving  large N-channel MOSFETs, a precision undervoltage lockout, low  shutdown  current,  short-circuit  protection,  and  a programmable soft-start. Note that Burst Mode operation which is available in the L T3845 is not available in the RH3845 version.

## Dice pinout

<!-- image -->

Backside metal: Alloyed Gold Layer

113mils × 124mils, Backside potential: GND

## absolute MaxiMuM ratings

| (Note 1) | ............................................................................65V |
| - | - |
| V IN BOOST......................................................................80V |  |
| BOOST to | SW............................................................24V |
| V CC , MODE................................................................24V |  |
| SENSE + , SENSE - | .......................................................40V |
| SENSE + TO SENSE - | ..................................................±1V |
| SYNC, V FB , AND C SS | ...................................................5V |
| SHDN Pin Current | ....................................................1mA |
| Operating Junction Temperature Range...-55°C to | 125°C |
| Storage Temperature Range................... -65°C | to 150°C |

See page 1 for ordering information

## PAD FUNCTION

| 1.V IN | 11.GND |
| - | - |
| 2. SHDN | 12.SENSEN |
| 3.CSS | 13. SENSEP |
| 4.MODE | 14.PGND |
| 5.V FB | 15.BG |
| 6.VC | 16.V CC |
| 7.SYNC | 17.SW |
| 8. FSET | 18.TG |
| 9.GND | 19.BOOST |
| 10.GND | 20.GND |

<!-- image -->

## RH3845MKDICE

## table 1: Dice/DWF electrical test liMits Specifications are at T A  = 25°C, V IN  = 20V ,

VCC  = BOOST = 10V , SHDN = 2V , R SET  = 49.9k, SENSE = SENSE +  = 10V , SGND = PGND = SW = 0V .

| PARAMETER | CONDITIONS | MIN | MAX | UNITS |
| - | - | - | - | - |
| V IN Minimum Start Voltage (Note 2) |  |  | 7.5 | V |
| V IN UVLO Threshold (Falling) |  | 3.6 | 4.0 | V |
| V IN Supply Current | V CC > 9V |  | 200 | μA |
| V IN Shutdown Current | V SHDN = 0.3V |  | 100 | μA |
| BOOST Supply Current (Note 3) |  |  | 2 | mA |
| V CC Supply Current |  |  | 4.5 | mA |
| SHDN Enable Threshold (Rising) |  | 1.30 | 1.40 | V |
| Reference Voltage |  | 1.214 | 1.250 | V |
| V FB Input Bias Current |  |  | ±100 | nA |
| V FB Error Amp Transconductance |  | 350 |  | µS |
| Error Amp Sink/Source Current |  | 35 |  | µA |
| MODE Pin Current (Note 4) |  |  | 2 | µA |
| Peak Current Limit Sense Voltage |  | 90 | 120 | mV |
| Soft-Start Charge Current |  | 8 | 14 | µA |
| Sense Pins Common-Mode Range |  | 0 | 36 | V |
| Sense Pins Input Current | V SENSE(CM) > 4V |  | 400 | µA |
| Reverse Protect Sense Voltage | V MODE = 7.5V |  | 120 | mV |
| Reverse Current Sense Voltage Offset | V MODE = V FB |  | 20 | mV |
| Switching Frequency | R T = 49.9k | 270 | 360 | kHz |
| Programmable Frequency Range |  | 100 | 500 | kHz |

<!-- image -->

## DICE/DWF SPECIFICATION

## RH3845MKDICE

## table 2: electrical characteristics

Specifications are at T A  = 25°C, V IN  = 20V , V CC  = BOOST =

10V , SHDN = 2V , R SET  = 49.9k, SENSE = SENSE +  = 10V , SGND = PGND = SW = 0V . (Pre-Irradiation)

| PARAMETER | CONDITIONS | SUB- GROUP | MIN | T A = 25°C TYP | MAX | SUB- GROUP | -55°C MIN | ≤ T A ≥ TYP | 125°C MAX | UNITS |
| - | - | - | - | - | - | - | - | - | - | - |
| V IN Minimum Start Voltage (Note 2) |  | 1 |  |  | 7.5 | 2, 3 |  |  | 7.5 | V |
| V IN UVLO Threshold (Falling) |  | 1 | 3.6 | 3.8 | 4.0 | 2, 3 | 3.6 | 3.8 | 4.0 | V |
| V IN Supply Current | V CC > 9V | 1 |  | 130 | 200 | 2, 3 |  |  | 800 | μA |
| V IN Shutdown Current | V SHDN = 0.3V | 1 |  | 65 | 100 | 2, 3 |  |  | 200 | μA |
| BOOST Supply Current (Note 3) |  | 1 |  | 1.4 | 2 | 2, 3 |  |  | 3.5 | mA |
| V CC Supply Current |  | 1 |  | 3.8 | 4.5 | 2, 3 |  |  | 5.5 | mA |
| V CC Current Limit |  | 1 | -40 | -150 |  | 2, 3 | -40 |  |  | mA |
| SHDN Enable Threshold (Rising) |  | 1 | 1.30 | 1.35 | 1.4 | 2, 3 | 1.30 |  | 1.5 | V |
| SHDN Hysteresis |  | 1 |  | 140 |  | 2, 3 | 100 |  | 200 | mV |
| Reference Voltage |  | 1 | 1.214 | 1.232 | 1.250 | 2, 3 | 1.214 |  | 1.250 | V |
| V FB Input Bias Current |  | 1 |  | ±20 | ±100 | 2, 3 |  | ±20 |  | nA |
| V FB Error Amp Transconductance |  | 1 | 350 | 450 |  | 2, 3 | 340 |  | 540 | µS |
| Error Amp Sink/Source Current |  | 1 | 35 | 50 |  | 2, 3 | 20 |  |  | µA |
| Peak Current Limit Sense Voltage |  | 1 | 90 | 105 | 120 | 2, 3 | 85 |  | 125 | mV |
| Soft-Start Charge Current |  | 1 | 8 | 12 | 14 | 2, 3 | 8 |  | 16 | µA |
| Sense Pins Common-Mode Range |  | 1 | 0 |  | 36 | 2, 3 | 0 |  | 36 | V |
| Sense Pins Input Current | V SENSE(CM) > 4V | 1 |  | 320 | 400 | 2, 3 |  |  | 500 | µA |
| Reverse Protect Sense Voltage | V MODE = 7.5V | 1 |  | 108 | 120 | 2, 3 |  |  | 140 | mV |
| Reverse Current Sense Voltage Offset | V MODE = V FB | 1 |  | 15 | 20 | 2, 3 |  |  | 25 | mV |
| Switching Frequency | R T = 49.9k | 1 | 270 | 300 | 360 | 2, 3 | 240 |  | 390 | kHz |
| Programmable Frequency Range |  | 1 | 100 |  | 500 | 2, 3 | 100 |  | 500 | kHz |
| External Sync Frequency Range |  | 1 | 100 |  | 600 | 2, 3 | 100 |  | 600 | kHz |
| Non-Overlap Time TG to BG |  | 1 |  | 250 |  | 2, 3 |  |  |  | ns |
| Non-Overlap Time BG to TG |  | 1 |  | 250 |  | 2, 3 |  |  |  | ns |
| TG Minimum On-Time |  | 1 |  | 400 |  | 2, 3 |  |  |  | ns |
| TG Minimum Off-Time |  | 1 |  | 300 |  | 2, 3 |  |  |  | ns |
| TG, BG Drive On Voltage | V CC = 10V | 1 | 8 | 8.75 |  | 2, 3 | 8 |  |  | V |
| TG, BG Drive Off Voltage |  | 1 |  |  | 0.1 | 2, 3 |  |  | 0.1 | V |
| TG, BG Drive Rise Time | C TG = C BG = 3300pF | 1 |  | 45 |  | 2, 3 |  |  |  | ns |
| TG, BG Drive Fall Time | C TG = C BG = 3300pF | 1 |  | 45 |  | 2, 3 |  |  |  | ns |

<!-- image -->

## RH3845MKDICE

## table 3: electrical characteristics

## DICE/DWF SPECIFICATION

Specifications are at T A  = 25°C, V IN  = 20V , V CC  = BOOST =

10V , SHDN = 2V , R SET  = 49.9k, SENSE = SENSE +  = 10V , SGND = PGND = SW = 0V . (Post-Irradiation)

| PARAMETER | CONDITIONS | 10KRADS MIN | (Si) MAX | 20KRADS MIN | (Si) MAX | 50KRADS (Si) MIN MAX | 100KRADS MIN | (Si) MAX | 200KRADS MIN MAX | (Si) | UNITS |
| - | - | - | - | - | - | - | - | - | - | - | - |
| V IN Minimum Start Voltage (Note 2) |  |  | 7.5 |  | 7.5 | 7.5 |  | 7.5 | 7.5 |  | V |
| V IN UVLO Threshold (Falling) |  |  | 4 | 4 |  | 4 |  | 4 | 4 |  | V |
| V IN Supply Current | V CC > 9V |  | 200 | 200 |  | 200 |  | 200 |  | 200 | μA |
| V IN Shutdown Current | V SHDN = 0.3V |  | 100 |  | 100 | 100 |  | 100 |  | 100 | μA |
| BOOST Supply Current (Note 3) |  |  | 2 | 2 |  | 2 |  | 2 |  | 2 | mA |
| V CC Supply Current |  |  | 4.5 |  | 4.5 | 4.5 |  | 4.5 |  | 4.5 | mA |
| V CC Current Limit |  | -40 |  | -40 | -40 |  | -40 |  | -40 |  | mA |
| SHDN Enable Threshold (Rising) |  | 1.30 | 1.5 | 1.30 | 1.5 | 1.30 1.5 | 1.30 | 1.5 | 1.30 | 1.5 | V |
| SHDN Hysteresis |  | 100 | 180 | 100 | 180 | 100 180 | 100 | 180 | 80 | 180 | mV |
| Reference Voltage |  | 1.214 | 1.250 | 1.210 | 1.246 | 1.208 1.244 | 1.204 | 1.240 | 1.187 | 1.223 | V |
| V FB Input Bias Current |  |  | ±100 |  | ±150 | ±170 |  | ±300 |  | ±400 | nA |
| V FB Error Amp Transconductance |  | 350 |  | 330 |  | 300 | 280 |  | 250 |  | µS |
| Error Amp Sink/Source Current |  | 35 |  | 35 |  | 35 | 35 |  | 30 |  | µA |
| Peak Current Limit Sense Voltage |  | 90 | 120 | 85 | 120 | 85 120 | 80 | 120 | 75 | 120 | mV |
| Soft-Start Charge Current |  | 8 | 16 | 8 | 16 | 6 16 | 5 | 16 | 4 | 16 | µA |
| Sense Pins Common-Mode Range |  |  | 36 |  | 36 | 36 |  | 36 |  | 36 | V |
| Sense Pins Input Current | V SENSE(CM) > 4V |  | 400 |  | 400 | 400 |  | 400 |  | 400 | µA |
| Reverse Protect Sense Voltage | V MODE = 7.5V |  | 120 |  | 120 | 120 |  | 120 |  | 120 | mV |
| Reverse Current Sense Voltage Offset | V MODE = V FB |  | 20 |  | 20 | 20 |  | 20 |  | 20 | mV |
| Switching Frequency | R T = 49.9k | 270 | 370 | 270 | 370 | 270 370 | 270 | 370 | 270 | 370 | kHz |
| Programmable Frequency Range |  | 100 | 500 | 100 | 500 | 100 500 | 100 | 500 | 100 | 500 | kHz |
| Non-Overlap Time TG to BG |  |  | 350 |  | 350 | 350 |  | 350 |  | 350 | ns |
| Non-Overlap Time BG to TG |  |  | 350 |  | 350 | 350 |  | 350 |  | 350 | ns |
| TG Minimum On-Time |  |  | 500 |  | 500 | 500 |  | 500 |  | 500 | ns |
| TG Minimum Off-Time |  |  | 350 |  | 350 | 350 |  | 360 |  | 360 | ns |
| TG, BG Drive On Voltage | V CC = 10V | 8 |  | 8 |  | 8 | 8 |  | 8 |  | V |
| TG, BG Drive Off Voltage |  |  | 0.1 |  | 0.1 | 0.1 |  | 0.1 |  | 0.1 | V |
| TG, BG Drive Rise Time | C TG = C BG = 3300pF |  | 60 |  | 60 | 60 |  | 60 |  | 60 | ns |
| TG, BG Drive Fall Time | C TG = C BG = 3300pF |  | 60 |  | 60 | 60 | 60 |  |  | 60 | ns |

Note 1: Stresses beyond those listed under Absolute Maximum Ratings may cause permanent damage to the device. Exposure to any Absolute Maximum Rating condition for extended periods may affect device reliability.

Note 3: Supply current specification does not include switch drive currents. Actual supply currents will be higher .

Note 2: V IN  voltages below the start-up threshold (7.5V) are only supported when the V CC  is externally driven above 6.5V .

Note 4: Connect the MODE pin to V FB  for pulse-skipping mode or V CC for forced continuous mode. Burst Mode operation is not available in the RH3845 version of this part.

## table 4: electrical test requireMents

| MIL-STD-883 TEST REQUIREMENTS | SUBGROUP |
| - | - |
| Final Electrical Test Requirements (Method 5004) | 1*, 2, 3 |
| Group A Test Requirements (Method 5005) | 1, 2, 3 |
| Group B and D for Class S, End Point Electrical Parameters (Method 5005) | 1, 2, 3 |

<!-- image -->

## PDA Test Notes

The PDA is specified as 5% based on failures from Group A, Subgroup 1, tests after cooldown as the final electrical test in accordance with method 5004 of MIL-STD-883. The verified failures of Group A, Subgroup 1, after burn-in divided by the total number of devices submitted for burn-in in that lot shall be used to determine the percent for the lot.

Linear  Technology Corporation reserves the right to test to tighter limits than those given.

## DICE/DWF SPECIFICATION

## RH3845MKDICE

## total Dose bias circuit - run MoDe

<!-- image -->

## total Dose bias circuit - shutDoWn MoDe

<!-- image -->

## burn-in circuit - run MoDe

<!-- image -->

<!-- image -->

## RH3845MKDICE

## typical perForMance characteristics

<!-- image -->

<!-- image -->

Rad Hard die require special handling as compared to standard IC chips.

Rad Hard die are susceptible to surface damage because there is no silicon nitride passivation as on standard die. Silicon nitride protects the die surface from scratches by its hard and dense properties. The passivation on Rad Hard die is silicon dioxide that is much 'softer' than silicon nitride.

LTC recommends that die handling be performed with extreme care so as to protect the die surface from scratches. If the need arises to move the die around from the chip tray, use a Teflon-tipped vacuum wand.

<!-- image -->

This wand can be made by pushing a small diameter Teflon tubing onto the tip of a steel-tipped wand. The inside diameter of the Teflon tip should match the die size for efficient pickup. The tip of the Teflon should be cut square and flat to ensure good vacuum to die surface. Ensure the Teflon tip remains clean from debris by inspecting under stereoscope.

During die attach, care must be exercised to ensure no tweezers touch the top of the die.

Wafer level testing is performed per the indicated specifications for dice. Considerable differences in performance can often be observed for dice versus packaged units due to the influences of packaging and assembly on certain devices and/or parameters. Please consult factory for more information on dice performance and lot qualifications via lot sampling test procedures.

Dice data sheet subject to change. Please consult factory for current revision in production.

<!-- image -->

<!-- image -->

## Description

## DICE/DWF SPECIFICATION

## RH411MKDICE 80V, 28m Ω Radiation Hardened Power NMOS FET

## absolute MaxiMuM ratings

The RH411MK is a high performance power N-MOSFET for use only in combination with an L TC synchronous current mode controller . This device has been characterized for Total Ionizing Dose (TID) up to 200KRad(Si). The low 28mΩ RDS(ON) , low 23nC gate  charge  and  80V  FET  enhance switching regulator  efficiency.  The  integrated  source-drain high current Schottky diode fulfills the need for a 'Catch' diode across the bottom switch of a Buck regulator and reduces  power  dissipation  during  the  regulator  switch non-overlap time.

(Note 1)

| V GS ..........................................................................±15V |
| - |
| Operating Junction Temperature............ -55°C to 125°C |

The RH411MKDICE are available for ordering only as part of the RHK3845MKDICE (kit) under specific terms and conditions. Contact L TC sales or marketing for additional details.

157mils × 102mils 2 , Backside metal: Alloyed Gold Layer Backside potential: NMOS Drain

<!-- image -->

## PAD FUNCTION

1. Gate

2. Gate

3. Source

Substrate. Drain

<!-- image -->

## RH411MKDICE

## table 1 Dice/DWF electrical test liMits T A  = 25°C (Notes 2, 3, 4)

| PARAMETER | TEST CONDITION | MIN | MAX | UNITS |
| - | - | - | - | - |
| Drain-to-Source Breakdown Voltage | V GS = 0V; ID = 3mA | 100 |  | V |
| Static Drain-to-Source On State Resistance | V GS = 8V , I D = 0.2A |  | 45 | mΩ |
| Gate Threshold Voltage | V DS = V GS , I D = 9.8mA | 3.95 | 4.75 | V |
| Zero Gate Voltage Drain Current | V DS = 60V , V GS = 0V |  | 1 | µA |
| Gate-to-Source Leakage | V GS = ±15V , V DS = 0V | -20 | 20 | nA |
| Total Gate Charge | V GS = 8V , V DS = 30V , I D = 200mA |  | 30 | nC |
| Schottky Diode Forward Voltage | V GS = 0V , I D = -0.18A |  | 0.6 | V |

## table 2 electrical characteristics (Pre-Irradiation) (Notes 2, 4,5)

|  |  | T A = 25°C | T A = 25°C | SUB- | -55°C < T A < 125°C | -55°C < T A < 125°C | SUB- |  |
| - | - | - | - | - | - | - | - | - |
| PARAMETER | TEST CONDITION | MIN | MAX | GROUP | MIN | MAX | GROUP | UNITS |
| Drain-to-Source Breakdown Voltage | V GS = 0V , I D =3mA | 100 |  | 1 | 85 |  | 2, 3 | V |
| Static Drain-to-Source On State Resistance | V GS = 8V , I D = 5A |  | 45 | 1 |  | 95 | 2, 3 | mΩ |
| Gate Threshold Voltage | V DS = V GS , I D = 9.8mA | 3.95 | 4.75 | 1 | 2.25 | 5.8 | 2, 3 | V |
| Zero Gate Voltage Drain Current | V DS = 60V , V GS = 0V |  | 1 | 1 |  | 200 | 2, 3 | µA |
| Gate-to-Source Leakage | V GS = ±15V , V DS = 0V | -20 | 20 | 1 | -1000 | 1000 | 2, 3 | nA |
| Total Gate Charge | V GS = 8V , V DS = 30V , I D = 200mA |  | 30 | 1 |  | 50 | 2, 3 | nC |
| Schottky Diode Forward Voltage | V GS = 0V , I D = -0.2A V GS = 0V , I D = -5A |  | 0.6 0.75 | 1 1 |  | 0.75 0.85 | 2, 3 2, 3 | V V |

## table 3 electrical characteristics (Post-Irradiation, T A  = 25°C) (Notes 2, 4,5)

| PARAMETER | TEST CONDITION | 50KRad(Si) | 50KRad(Si) | 100KRad(Si) | 100KRad(Si) | 150KRad(Si) | 150KRad(Si) | 200KRad(Si) | 200KRad(Si) | UNITS |
| - | - | - | - | - | - | - | - | - | - | - |
| PARAMETER | TEST CONDITION | MIN | MAX | MIN | MAX | MIN | MAX | MIN | MAX | UNITS |
| Drain-to-Source Breakdown Voltage | V GS = 0V; I D = 3mA | 80 |  | 80 |  | 80 |  | 80 |  | V |
| Static Drain-to-Source On State Resistance | V GS = 8V; I D = 5A |  | 50 |  | 50 |  | 50 |  | 50 | mΩ |
| Gate Threshold Voltage | V DS = V GS ; I D = 9.8mA | 3.0 | 4.75 | 2.25 | 4.75 | 1.75 | 4.75 | 1.25 | 4.75 | V |
| Zero Gate Voltage Drain Current | V DS = 60V; V GS = 0V |  | 10 |  | 10 |  | 10 |  | 10 | µA |
| Gate-to-Source Leakage | V GS = ±15V; V DS = 0V | -100 | 100 | -100 | 100 | -100 | 100 | -100 | 100 | nA |
| Total Gate Charge | V GS = 8V , V DS = 30V , I D = 200mA |  | 40 |  | 40 |  | 40 |  | 40 | nC |
| Schottky Diode Forward Voltage | V GS = 0V , I D = -0.2A V GS = 0V , I D = -5A |  | 0.65 0.8 |  | 0.65 0.8 |  | 0.65 0.8 |  | 0.65 0.8 | V V |

Note 1: Stress beyond those listed under Absolute Maximum Ratings may cause damage to the device. Exposure to any Absolute Maximum Rating condition for extended periods may affect device reliability and lifetime.

Note 2: The RH411MK is tested under pulse current conditions such that T J ≈ T A .

Note 3: Dice are probe tested at 25°C to the limits shown in Table 1. Dice are tested under low current conditions which assure full high current specifications when assembled in packaging systems approved by Linear Technology.

<!-- image -->

Note 4: Dice that are not qualified by Linear Technology with a can sample are guaranteed to meet specifications in Table 1 only. Dice qualified by Linear Technology with a can sample meet specifications in all tables.

Note 5: Can sample are tested in a 4-Lead TO-3 package.

## DICE/DWF SPECIFICATION

## RH411MKDICE

Rad Hard die require special handling as compared to standard IC chips.

Rad Hard die are susceptible to surface damage because there is no silicon nitride passivation as on standard die. Silicon nitride protects the die surface from scratches by its hard and dense properties. The passivation on Rad Hard die is silicon dioxide that is much 'softer' than silicon nitride.

LTC recommends that die handling be performed with extreme care so as to protect the die surface from scratches. If the need arises to move the die around from the chip tray, use a Teflon-tipped vacuum wand.

This wand can be made by pushing a small diameter Teflon tubing onto the tip of a steel-tipped wand. The inside diameter of the Teflon tip should match the die size for efficient pickup. The tip of the Teflon should be cut square and flat to ensure good vacuum to die surface. Ensure the Teflon tip remains clean from debris by inspecting under stereoscope.

During die attach, care must be exercised to ensure no tweezers touch the top of the die.

Wafer level testing is performed per the indicated specifications for dice. Considerable differences in performance can often be observed for dice versus packaged units due to the influences of packaging and assembly on certain devices and/or parameters. Please consult factory for more information on dice performance and lot qualifications via lot sampling test procedures.

Dice data sheet is subject to change. Please consult factory for current revision in production.

## table 5. electrical test requireMents

| MIL-STD-883 TEST REQUIREMENTS | SUBGROUP |
| - | - |
| Final Electrical Test Requirements (Method 5004) | 1*, 2, 3 |
| Group A Test Requirements (Method 5005) | 1, 2, 3 |
| Group B and D for Class S, End Point Electrical Parameters (Method 5005) | 1, 2, 3 |

*PDA applies to subgroup 1. See PDA Test Notes.

## PDA Test Notes

The PDA is specified as 5% based on failures from Group A, Subgroup 1, tests after cooldown as the final electrical test in accordance with method 5004 of MIL-STD-883. The verified failures of Group A, Subgroup 1, after burn-in divided by the total number of devices submitted for burn-in in that lot shall be used to determine the percent for the lot.

Linear  Technology Corporation reserves the right to test to tighter limits than those given.

<!-- image -->

## RH411MKDICE

## total Dose bias circuit

<!-- image -->

## burn-in circuit

<!-- image -->

BOTTOM VIEW

<!-- image -->

## DICE/DWF SPECIFICATION

## RH411MKDICE

## typical perForMance characteristics preirraDiation

(4-Lead TO-3 Package)

<!-- image -->

G01

<!-- image -->

<!-- image -->

G02

Schottky Diode Forward Drop

<!-- image -->

<!-- image -->

G04

<!-- image -->

G03

## RH411MKDICE

## typical perForMance characteristics post-irraDiation

(4-Lead TO-3 Package)

<!-- image -->

I DSS  vs TID, Gate Biased

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## DICE/DWF SPECIFICATION

## RHK384MKDICE

## revision history

| REV | DATE | DESCRIPTION | PAGE NUMBER |
| - | - | - | - |
| A | 11/15 | Removed V CC Current Limit. Corrected Reverse Current Sense Voltage Offset from 10mV to 20mV. Clarified Description text. | 3, 5, 8 |
| B | 09/16 | Corrected FB Bias Current from maximum 50nA to ±100nA Corrected temperature range from 150°C to 125°C for FET | 3, 4, 5 8 |

Wafer level testing is performed per the indicated specifications for dice. Considerable differences in performance can often be observed for dice versus packaged units due to the influences of packaging and assembly on certain devices and/or parameters. Please consult factory for more information on dice performance and lot qualifications via lot sampling test procedures.

Dice data sheet subject to change. Please consult factory for current revision in production.

<!-- image -->

14

1630  McCarthy  Blvd.,  Milpitas,  CA  95035-7417

I.D.No. 66-13-3845

<!-- image -->