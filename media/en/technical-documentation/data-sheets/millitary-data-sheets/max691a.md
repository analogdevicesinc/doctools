<!-- lastmod 2023-09-11 -->
## SCOPE: MICROPROCESSOR SUPERVISORY CIRCUIT

| Device Type | Generic Number | Generic Number | Generic Number |
| - | - | - | - |
| 01 | MAX691AMJE/883B | MAX691AMJE/883B | MAX691AMJE/883B |
| 02 | MAX693AMJE/883B | MAX693AMJE/883B | MAX693AMJE/883B |
| Case Outline(s). The case outlines shall be designated in Mil-Std-1835 and as follows: | Case Outline(s). The case outlines shall be designated in Mil-Std-1835 and as follows: | Case Outline(s). The case outlines shall be designated in Mil-Std-1835 and as follows: | Case Outline(s). The case outlines shall be designated in Mil-Std-1835 and as follows: |
| Outline Letter | Mil-Std-1835 | Case Outline | Package Code |
| JE | GDIP1-T16 or CDIP2-T16 | 16 LEAD CERDIP | J16 |
| Absolute Maximum Ratings | Absolute Maximum Ratings | Absolute Maximum Ratings | Absolute Maximum Ratings |
| Terminal Voltages (with respect to GND) | Terminal Voltages (with respect to GND) | Terminal Voltages (with respect to GND) | Terminal Voltages (with respect to GND) |
| V CC ................…..........................................................................................…. | V CC ................…..........................................................................................…. | V CC ................…..........................................................................................…. | -0.3V to +6V |
| VBATT ....................................................................................................…. | VBATT ....................................................................................................…. | VBATT ....................................................................................................…. | -0.3V to +6V |
| All other Inputs.............................................................................…. -0.3V to (V OUT | All other Inputs.............................................................................…. -0.3V to (V OUT | All other Inputs.............................................................................…. -0.3V to (V OUT | +0.3V) |
| Input Current | Input Current | Input Current | Input Current |
| V CC Peak ........................................................................................................................ | V CC Peak ........................................................................................................................ | V CC Peak ........................................................................................................................ | 1.0A |
| V CC Continuous ................…............................…..................................................... | V CC Continuous ................…............................…..................................................... | V CC Continuous ................…............................…..................................................... | 250mA |
| VBATT Peak ....................…............................…..................................................... | VBATT Peak ....................…............................…..................................................... | VBATT Peak ....................…............................…..................................................... | 250mA |
| VBATT Continuous..................................................................................................... | VBATT Continuous..................................................................................................... | VBATT Continuous..................................................................................................... | 25mA |
| GND, BATT ON ........................................................................................................ | GND, BATT ON ........................................................................................................ | GND, BATT ON ........................................................................................................ | 100mA |
| All other Outputs .......................................................................................................... | All other Outputs .......................................................................................................... | All other Outputs .......................................................................................................... | 25mA |
| Continuous Power Dissipation ................................................................................... | Continuous Power Dissipation ................................................................................... | Continuous Power Dissipation ................................................................................... | T A =70 ° C |
| Lead Temperature (soldering, 10 seconds) ................................................................ | Lead Temperature (soldering, 10 seconds) ................................................................ | Lead Temperature (soldering, 10 seconds) ................................................................ | +300 ° C |
| Storage Temperature .....................................................................….......... -65 ° C | Storage Temperature .....................................................................….......... -65 ° C | Storage Temperature .....................................................................….......... -65 ° C | to +150 ° C |
| 16 lead CERDIP(derate 10.00mW/ ° C above +70 ° C) ................................................ | 16 lead CERDIP(derate 10.00mW/ ° C above +70 ° C) ................................................ | 16 lead CERDIP(derate 10.00mW/ ° C above +70 ° C) ................................................ | 800mW |
| Junction Temperature T J .......................................................................................... | Junction Temperature T J .......................................................................................... | Junction Temperature T J .......................................................................................... | +150 ° C |
| Thermal Resistance, Junction to Case, Θ JC: Case Outline | lead | Thermal Resistance, Junction to Case, Θ JC: Case Outline | CERDIP.................................................................... 50 ° C/W |
| Thermal Resistance, Junction to Ambient, Θ JA: Case Outline 16 lead CERDIP.................................................................. | Thermal Resistance, Junction to Ambient, Θ JA: Case Outline 16 lead CERDIP.................................................................. | Thermal Resistance, Junction to Ambient, Θ JA: Case Outline 16 lead CERDIP.................................................................. | 100 ° C/W |
| Recommended Operating Conditions. Ambient Operating Range (T ) ................................................................... | A | Recommended Operating Conditions. Ambient Operating Range (T ) ................................................................... | -55 ° C to 125 ° C |

Stresses above the absolute maximum rating may cause permanent damage to the device. These are stress ratings only, and functional operation of the device at these or any other conditions beyond those indicated in the operational sections of the specifications is not implied.  Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

----------------------------

19-0002

9

## TABLE 1   ELECTRICAL TESTS

| TEST | Symbol | CONDITIONS -55 C <=T A <= +125 ° C VBATT=+2.8V V CC =4.75V to 5.5V for -01, V CC =4.5V to 5.5V for -02, Unless otherwise specified | Group A Subgroup | Device type | Limits Min | Limits Max | Unit |
| - | - | - | - | - | - | - | - |
| Operating Voltage Range V CC , VBATT |  | Note 1 | 1,2,3 | All | 0 | 5.5 | V |
| Output Voltage | V OUT | V CC =4.5V I OUT =250mA I OUT =25mA | 1,2,3 | All |  | V CC -.40 V CC -.05 | V |
| V CC - to -V OUT ON Resistance |  | V CC =4.5V | 1,2,3 | All |  | 1.6 | Ohm |
| V OUT in Battery-Backup Mode |  | VBATT=4.5V, I OUT =20mA VBATT=2.8V, I OUT =10mA VBATT=2.0V, I OUT =5mA | 1,2,3 | All | VBATT- 0.3 VBATT- .25 VBATT- .15 |  | V |
| VBATT-to-V OUT ON Resistance |  | VBATT=4.5V VBATT=2.8V VBATT=2.0V | 1,2,3 | All |  | 15 25 30 | Ohm |
| Supply Current in Normal Operating Mode (Excludes I OUT ) |  | V CC >VBATT-1V | 1,2,3 | All |  | 100 | µ A |
| Supply Current in Battery- Backup Mode (Excludes I OUT ) |  | V CC <VBATT-1.2V, VBATT =2.8V NOTE 2 | 1 2,3 | All |  | 1 5 | µ A |
| VBATT Standby Current |  | VBATT +0.2V<=V CC NOTE 3 | 1 2,3 | All | -0.1 -1.0 | 0.02 0.02 | µ A |
| BATT ON Output Low Voltage |  | I SINK =3.2mA | 1,2,3 | All |  | 0.4 | V |
| BATT ON Output Short- Circuit Current |  | Source Current | 1,2,3 | All | 1.0 | 100 | µ A |
| RESETANDWATCHDOG TIMER |  |  |  |  |  |  |  |
| Reset Threshold Voltage |  |  | 1,2,3 | 01 02 | 4.50 4.25 | 4.75 4.50 | V |
| Reset Active Timeout Period, Internal Oscillator |  | Power up | 9,10,11 | All | 140 | 280 | ms |
| Watchdog Timeout Period Internal Oscillator |  | Long Period Short Period | 9,10,11 | All | 1.0 70 | 2.25 140 | sec ms |
| Minimum Watchdog Input Pulse Width |  | V IL =0.8V, V IH =0.75 x V CC | 9,10,11 | All | 100 |  | ns |
| ______ RESET Output Voltage |  | I SINK =50 µ A, V CC =1V, VBATT =0V,V CC Falling I SINK =3.2mA,V CC =4.25V I SOURCE =1.6mA, V CC =5V | 1,2,3 | All | 3.5 | 0.3 0.4 | V |
| ______ RESET Output Short- Circuit Current |  | Output Source Current | 1,2,3 | All |  | 20 | mA |
| RESET Output Voltage Low |  | I SINK =3.2mA NOTE 4 | 1,2,3 | All |  | 0.4 | V |

| Electrical Characteristics of MAX691A/883B and | 19-0002 | Rev. A |
| - | - | - |

## TABLE 1    ELECTRICAL TESTS

| TEST | Symbol | CONDITIONS -55 C <=T A <= +125 ° C VBATT=+2.8V V CC =4.75V to 5.5V for -01, V CC =4.5V to 5.5V for -02, Unless otherwise specified | Group A Subgroup | Device type | Limits Min | Limits Max | Units |
| - | - | - | - | - | - | - | - |
| _______ Low Line Output Voltage |  | I SINK =3.2mA, V CC =4.25V I SOURCE =1 µ A, V CC =5V | 1,2,3 | All | 3.5 | 0.4 | V |
| _______ Low Line Output Short-Circuit Current |  | Output Source Current | 1,2,3 | All | +1.0 | 100 | µ A |
| ____ WDOOutput Voltage |  | I SINK =3.2mA I SOURCE =500 µ A, V CC =5V | 1,2,3 | All | 3.5 | 0.4 | V |
| ____ WDOOutput Short- Circuit Current |  | Output Source current | 1,2,3 | All |  | 10 | mA |
| WDI Threshold Voltage |  | V IH NOTE 5 V IL | 1,2,3 | All | .75xV CC | 0.8 | V |
| WDI Input Current |  | WDI=0V WDI=V OUT | 1,2,3 | All | -50 | 50 | µ A |
| POWER-FAIL COMPARATOR |  |  |  |  |  |  |  |
| PFI Input Threshold |  | V CC =5V | 1,2,3 | All | 1.2 | 1.3 | V |
| PFI Leakage Current |  |  | 1,2,3 | All |  | ± 25 | nA |
| ___ PFO Output Voltage |  | I SINK =3.2mA I SOURCE =1 µ A, V CC =5V | 1,2,3 | All | 3.5 | 0.4 | V |
| ___ PFO Output Short- circuit Current |  | Output Source Current | 1,2,3 | All | 1.0 | 100 | µ A |
| CHIP-ENABLING GATING |  |  |  |  |  |  |  |
| __ CE IN Leakage Current |  | Disable Mode | 1,2,3 | All |  | ± 1.0 | µ A |
| __ __ CE IN to CE OUT Resistance |  | Enable Mode NOTE 6 | 1,2,3 | All |  | 150 | Ohm |
| __ CE OUT Short- Circuit Current (Reset Active) |  | __ Disable Mode, CE OUT=0V | 1,2,3 | All | 0.1 | 2.0 | mA |
| __ __ CE IN to CE OUT Propagation Delay |  | 50 Ohm source impedance driver, CLOAD=50pF NOTE 7 | 9,10,11 | All |  | 10 | ns |
| __ CE OUT Output Voltage High (Reset Active) |  | V CC =5V, I OUT =-100 µ A V CC =0V,VBATT=2.8V, I OUT =1 µ A | 1,2,3 | All | 3.5 2.7 |  | V |

| Electrical Characteristics of MAX691A/883B and MAX693A/883B | 19-0002 Page 4 of | Rev. A 9 |
| - | - | - |

## TABLE 1    ELECTRICAL TESTS

| TEST | Symbol | CONDITIONS -55 C <=T A <= +125 ° C VBATT=+2.8V V CC =4.75V to 5.5V for -01, V CC =4.5V to 5.5V for -02, Unless otherwise specified | Group A Subgroup | Device type | Limits Min | Limits Max | Units |
| - | - | - | - | - | - | - | - |
| INTERNAL OSCILLATOR |  |  |  |  |  |  |  |
| OSC IN Leakage Current |  | OSC SEL=0V | 1,2,3 | All |  | ± 5.0 | µ A |
| OSC IN Input Pullup Current |  | OSC SEL=V OUT or floating, OSC IN=0V | 1,2,3 | All |  | 100 | µ A |
| OSC SEL Input Pullup Current |  | OSC IN=0V | 1,2,3 | All |  | 100 | µ A |

NOTE 1:  Either V CC or VBATT can go to 0V, if the other is greater than 2.0V.

NOTE 3:   '+' = battery-discharging current.  '-' = battery-charging current.

NOTE 2:  The supply current drawn by the device from the battery excluding I OUT typically goes to 10 µ A when (VBATT -1V)&lt;V CC &lt;VBATT.  In most applications, this is a brief period as V CC falls through this region.

NOTE 4:   RESET is an open-drain output and sinks current only.

NOTE 5:   WDI is internally connected to a voltage divider between V OUT and GND.  If unconnected, WDI is driven to 1.6V typical, disabling the watchdog function.

NOTE 6:   The chip-enable resistance is tested with VCC=4.75V for MAX691A and VCC=4.5V for MAX693A \_\_\_\_\_\_      \_\_\_\_\_\_\_

V

IN  =  V

OUT = VCC/2                                                                \_\_                                     \_\_

NOTE 7:   The chip-enable propagation delay is measured from the 50% point at CE IN to the 50% point at CE out.

CE

CE

|  | MAX691A | MAX693A |
| - | - | - |
| Nominal Reset Threshold | 4.65V | 4.4V |
| Minimum Reset Pulse Width | 140/adj. | 140/adj. |
| Nominal Watchdog Timeout Period | 1.6/adj. | 1.6/adj |
| Backup-Battery Switch | x | x |
| CE Write Protect | x | x |
| Power-Fail Comparator | x | x |
| Watchdog Output | x | x |
| Low-Line Output | x | x |
| Active High Reset | x | x |
| BATT On Output | x | x |

| ------------------------------ | Electrical Characteristics of MX691A/883B and | 19-0002 | Rev. A |
| - | - | - | - |
| ------------------------------ | MAX693A/883B | Page 5 of | 9 |

| CASE OUTLINES | J16 |  |
| - | - | - |
| TERMINAL NUMBER | TERMINAL FUNCTION | TERMINAL SYMBOL |
| 1 | Battery-backup Input. Connect to external battery or capacitor and charging circuit. If backup battery is not used, connect to GND. | VBATT |
| 2 | Output Supply Voltage. When V CC is greater than VBATT and above the reset threshold, V OUT connects to V CC . When V CC falls below VBATT and is below the reset threshold, V OUT connects to VBATT. Connect a 0.1 µ F capacitor fromV OUT to GND. Connect V OUT to V CC if no backup battery is used. | V OUT |
| 3 | Input Supply Voltage, 5V input. | V CC |
| 4 | Ground. 0V reference for all signals. | GND |
| 5 | BatteryON Output. When V OUT switches to VBATT, BATT ON goes high. When VOUT switches to VCC, BATT ON goes low. Connect the base of a PNP through a current-limiting resistor to BATT ON for V OUT current requirements greater than 250mA. | BATT ON |
| 6 | _________ LOW LINE output goes low when V CC falls below the reset threshold. It returns high as soon as V CC rises above the reset threshold. | _________ LOW LINE |
| 7 | External Oscillator Input. When OSC SEL is unconnected or driven high, a 10 µ A pull-up connects from V OUT to OSC IN, the internal oscillator sets the reset and watchdog timeout periods, and OSC IN selects between fast and slow watchdog timeout periods. When OSC SEL is driven low, the reset and watchdog timeout periods may be set either by a capacitor from OSC IN to ground or by an external clock at OSC IN. | OSC IN |
| 8 | Oscillator Select. When OSC SEL is unconnected or driven high, the internal oscillator sets the reset delay and watchdog timeout period. When OSC SEL is low, the external oscillator input (OSC IN) is enabled. OSC SEL has a 10 µ A internal pull-up. | OSC SEL |
| 9 | Power-Fail Input. This is the noninverting input to the power-fail comparator. When PFI is ___ less than 1.25V, PFO goes low. When PFI is not used, connect PFI to GND or V OUT . | PFI |
| 10 | ____ Power-Fail Output. This is the output of the power-fail comparator. PFO goes low when PFI is less than 1.25V. This is an uncommitted comparator, and has no effect on any other internal circuitry. | ___ PFO |
| 11 | Watchdog Input. WDI is a three-level input. If WDI remains either high or low for longer than the _____ _____ watchdog time-out period, WDOgoes low and reset is asserted for the reset timeout period. WDOremains low until the next transition at WDI. Leaving WDI unconnected disables the watchdog function. WDI connects to an internal voltage divider between V OUT and GND, which sets it to mid-supply when left unconnected. | WDI |
| 12 | __ __ Chip-Enable Output. CE OUT goes low only when CE IN is low and V CC is above the reset threshold. If __ __ __ CE IN is low when reset is asserted, CE OUT will stay low for 15 µ s or until CE IN goes high, whichever occurs first. | __ CE OUT |
| 13 | __ __ Chip-Enable Input. The input to chip-enable gating circuit. If CE IN is not used, connect CE IN to GND or V OUT . | __ CE IN |
| 14 | Watchdog Output. If WDI remains high or low longer than the watchdog timeout _____ ____ period, WDOgoes low and reset is asserted for the reset timeout period. WDOreturns high on the next _____ transition at WDI. WDOremains high if WDI is unconnected. | ____ WDO |
| 15 | ______ ______ RESET Output goes low whenever V CC falls below the reset threshold. RESET will remain low typically for 200ms after V CC crosses the reset threshold on power up. | ______ RESET |
| 16 | ______ RESET is an active-high output. It is open drain, and the inverse of RESET. | RESET |

| ------------------------------ | Electrical Characteristics of MX691A/883B and MAX693A/883B | 19-0002 Page 6 of | Rev. A 9 |
| - | - | - | - |

## QUALITY ASSURANCE

Sampling and inspection procedures shall be in accordance with  MIL-Prf-38535, Appendix A as specified in Mil-Std-883.

Screening shall be in accordance with Method 5004 of Mil-Std-883.  Burn-in test Method 1015:

1.   Test Condition, A, B, C, or D.
2.   TA = +125C minimum.
3.   Interim and final electrical test requirements shall be specified in Table 2.

Quality conformance inspection shall be in accordance with Method 5005 of Mil-Std-883, including Groups A, B, C,  and D inspection.

## Group A inspection:

1.   Tests as specified in Table 2.
2.   Selected subgroups in Table 1, Method 5005 of Mil-Std-883 shall be omitted.

## Group C and D inspections:

- a.  End-point electrical parameters shall be specified in Table 1.
- b.  Steady-state life test, Method 1005 of Mil-Std-883:
1.   Test condition A, B, C, D.
2.   TA = +125C, minimum
3.   Test duration, 1000 hours, except as permitted by Method 1005 of Mil-Std-883.

## TABLE 2.                             ELECTRICAL TEST REQUIREMENTS

| Mil-Std-883 Test Requirements | Subgroups per Method 5005, Table 1 |
| - | - |
| Interim Electric Parameters Method 5004 | 1 |
| Final Electrical Parameters Method 5005 | 1*, 2, 3, 9, 10, 11 |
| Group A Test Requirements Method 5005 | 1, 2, 3, 9, 10, 11 |
| Group C and D End-Point Electrical Parameters Method 5005 | 1 |

*     PDA applies to Subgroup 1 only.

| ------------------------------ | Electrical Characteristics of MX691A/883B and MAX693A/883B | 19-0002 Page 8 of | Rev. A 9 |
| - | - | - | - |