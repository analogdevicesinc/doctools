<!-- lastmod 2015-01-26 -->
<!-- image -->

- SCOPE

This specification documents the detail requirements for space qualified product manufactured on Analog Devices, Inc.'s QML certified line per MIL -PRF-38535 Level V except as modified herein.  The manufacturing flow described in the STANDARD SPACE LEVEL PRODUCTS PROGRAM brochure is to be considered a part of this specification http://www.analog.com/aerospace .  This data sheet specifically details the space grade version of this product. A more detailed operational description and a complete data sheet for commercial product grades can be found at www.analog.com/SMP11.

- The complete part number(s) of this specification follow:

- [ ] 1 N.C.

- [ ] 2 INPUT

- [ ] 3 NULL

- [ ] 4 NULL

Top View

- [ ] 8 N.C

- [ ] 7 OUTPUT

- [ ] 6 N.C.

- [ ] 5 V-

- [ ] 9 V+

- [ ] 10 N.C

- [ ] 14 S/H

- [ ] 11 C H

- [ ] 13 V LC

- [ ] 12 N.C.

Part Number SMP11-803Y

Description

Low Droop Rate/Accurate Sample and Hold

- . 2.1

Letter

Descriptive designer

Case Outline (Lead Finish per MIL-PRF-38535) 14-Lead ceramic dual-in-line package (CERDIP)

Y

GDIP1-T14

Figure 1 - Terminal connections.

- (TA = 25°C, unless otherwise noted)

Supply Voltage.............................................................................................................. ±36V

Power Dissipation  .....................................................................................................  500mW

Input Voltage  ................................................................................................. Supply Voltage

Logic and Logic Reference Voltage ............................................................. Supply Voltage

Output Short-Circuit Duration .................................................................................  Indefinite

Hold Capacitor Short-Circuit Duration .......................................................................  60 sec.

Operating Temperature Range  ...................................................................  -55°C to +125°C

Storage Temperature Range  ......................................................................  -65°C to +150°C

DICE Junction Temperature Range (TJ) .................................................................  +150°C

Lead Temperature (Soldering, 60 sec.)  ...................................................................  +300°C

Rev.G

InformationfurnishedbyAnalogDevicesisbelievedtobeaccurateandreliable. However,noresponsibilityisassumedbyAnalogDevicesforitsuse,norforany infringementsofpatentsorotherrightsofthirdpartiesthatmayresultfromitsuse. Specificationssubjecttochangewithoutnotice.Nolicenseisgrantedbyimplication orotherwiseunderanypatentorpatentrightsofAnalogDevices.Trademarksand registeredtrademarksarethepropertyoftheirrespectivecompanies.

## Low Droop Rate/Accurate

SMP11

## SMP11

## 3.1 ThermalCharacteristics:

Thermal Resistance, CERDIP (Y) Package Junction-to-Case ( 4 JC) = 29°C/W Max Junction-to-Ambient ( 4 JA) = 100 °C/W Max

## Electrical Table:

|  | P |  |
| - | - | - |
|  | : |  |
|  |  | P |
|  |  | P |
| ' ' |  | P |
|  | : |  |
|  | : |  |
|  | : | P |
|  |  | P |

TABLE I NOTES:

1 VS = ±15V, CH = 5000pF, VLC connected to ground, unless otherwise specified.

2 Subgroup 9 is sample tested.

## 4.1 Electrical Test Requirements:

| Table ll | Table ll |
| - | - |
| TestRequirements | Subgroups(inaccordancewithMIL- PRF-38535,TableIl) |
| InterimElectricalParameters | 1 |
| FinalElectricalParameters | 1,2,3,4,5,61/ 2/ |
| GroupATestRequirements | 1,2,3,4,5,6,9 |
| GroupCend-pointelectricalparameters | 1 2/ |
| GroupDend-pointelectricalparameters | 1 |
| GroupEend-pointelectricalparameters | 1 |

TABLE II NOTES:

- 1/ PDA applies to Subgroup 1 only. No other subgroups are included in PDA.
- 2/ See table III for delta paramet ers. Exclude Delta's from PDA.

| Table IlI | Table IlI | Table IlI | Table IlI | Table IlI |
| - | - | - | - | - |
| TEST TITLE | BURN-IN ENDPOINT | LIFETEST ENDPOINT | DELTA LIMIT | UNITS |
| Vzs | ±3 | ±5 | ±2 | mV |
| LB | 120 | 132 | ±12 | nA |
| Isy | 7 | 7.7 | ±0.7 | mA |

## Life Test/Burn-In Circuit:

- 5.1 HTRB is not applicable for this drawing.
- 5.2 Burn-in is per MIL-STD-883 Method 1015 test condition B.
- 5.3 Steady state life test is per MIL-STD-883 Method 1005.

| Rev | DescriptionofChange | Date |
| - | - | - |
| A | Initiate | 4/28/2008 |
| B | TablellIBfrom90nAto120nA.DeltaIBfrom6.5to12nA.AddDeltaISY.Changesubgroup 11to9.DeleteFigs.2&3.UpdateTablelll. | 8/1/2001 |
| C | Updatewebaddress.CorrecttypoonTableI,VtHminattempis0.6,not.06.Tablell,add excludedelta'sfromPDA"tonote2. | 3/6/2002 |
| D | Updatewebaddress. | 6/20/2003 |
| E | Updateheader/footerandaddto1.oScopedescription | 2/15/2008 |
| F | RemoverangefromDiCEJunctionTemperature（T) | 4/4/2008 |
| G | RemoveobsoletepartnumberandupdateASDtoADlstandard | 12/1/2011 |

<!-- image -->