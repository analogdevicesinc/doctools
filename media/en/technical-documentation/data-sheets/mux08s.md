<!-- lastmod 2016-07-05 -->
<!-- image -->

## 1.0 SCOPE

This specification documents the detail requirements for space qualified product manufactured on Analog Devices, Inc.'s QML certified line per MIL-PRF-38535 Level V except as modified herein.

The manufacturing flow described in the STANDARD SPACE LEVEL PRODUCTS PROGRAM brochure is to be considered a part of this specification. http://www.analog.com/aerospace

Q

GDIP1-T16

| Positive supply voltage ..............................................................................................................+18V |
| - |
| Negative supply voltage .............................................................................................................-18V |
| Logic input voltage................................................................................................(-4V or V EE ) to V CC |
| Analog input voltage .....................................................................................V EE - 20V to V CC + 20V |
| Maximum current through any pin............................................................................................25mA |
| Operating Temperature Range.................. …………………………………………… -55°C to +125°C |
| Storage temperature range .....................................................................................-65°C to +150°C |
| Power dissipation (P D ) ...........................................................................................................500mW |
| Lead temperature (soldering, 60 seconds)............................................................................ +300°C |
| Junction temperature (T J ) ...................................................................................................... +150°C |
| Thermal resistance, junction to case ( 4 JC ) ......................................................... See MIL-STD-1835 |
| Thermal resistance, Junction to ambient ( 4 JA ) Case Q......................................................................................................................91°C/W Case RC.................................................................................................................110°C/W |

This data sheet specifically details the space grade version of this product. A more detailed operational description and a complete data sheet for commercial product grades can be found at www.analog.com/MUX08 The complete part number(s) of this specification follow: Part Number Description MUX08-913Q Radiation Tested, 8-channel JFET analog multiplexer (see figure 1 for terminal connections) Letter Descriptive designator Case Outline (Lead Finish per MIL-PRF-38535) 16-Lead ceramic dual-in-line package (CERDIP) (TA = 25°C, unless otherwise noted) OBSOLETE 2.0 3.0

## 8-CHANNEL JFET ANALOG MULTIPLEXER

MUX08

| MUX08 |
| - |

<!-- image -->

|  | Package |
| - | - |
|  | Q |
| 1 | Ao |
| 2 | ENABLE |
| 3 | VEE |
| 4 | S1 |

Figure 1 - Terminal connections. Figure 2 - Truth Table OBSOLETE

## 4.0 Electrical Table:

|  |  | P |
| - | - | - |
|  | P | : |
| ' | P | : |
| ' | P OBSOLETE |  |
| ' | P OBSOLETE | P |
|  | : | P |
|  | : | P |
|  |  | P |
|  |  | P |
|  |  | P |

## TABLE I NOTES:

- 1/ Guaranteed, if not tested, to the specified limits
- 2/ Verified by leakage tests
- 3/ Conditions applied to leakage tests insure worst case leakages.
- 4/ RON MATCH specified as a percentage of RAVERAGE where:

<!-- formula-not-decoded -->

with N = number of channels, Ri = each channel's "ON" resistance.

## MUX08

## 4.1 ElectricalTestRequirements:

| Tablell | Tablell |
| - | - |
| TestRequirements | Subgroups(inaccordancewith MIL-PRF-38535,TableIII) |
| InterimElectricalParameters |  |
| FinalElectricalParameters | 1, 2,3, 9 1/ 2/ |

1/ PDA applies to Subgroup 1 only. Delta limits are excluded from PDA 2/ See table III for delta limits. 5.1 HTRB is not applicable for this drawing. 5.2 Burn-in is per MIL-STD-883 Method 1015 test condition B. 5.3 Steady state life test is per MIL-STD-883 Method 1005. OBSOLETE

<!-- image -->

<!-- image -->

Figure 4 - Transition time test circuit OBSOLETE

Figure 5 - Switching time waveforms

<!-- image -->

<!-- image -->

Figure 6 - Enable delay time test circuit Figure 7 - Break-before-make test circuit OBSOLETE

| MUX08 |
| - |

| Rev | DescriptionofChange Description of Change | Date |
| - | - | - |
| A | Initiate | 06-30-2000 |
| B | Updatewebaddress | 02-18-2002 |
| C | Updatewebaddress.RemoveBurn-Inandradbiascircuits. | 05-15-2003 |
| D | Updateheader/footer&addto1.0Scopedescription | 02-22-2008 |
| E | AddOperatingTemperatureRange-55Cto+125Cto3.0AbsoluteMaxRatings | 03-31-2008 |
| F | RemoveobsoletepartnumbersandupdateASDtoADlStandard | 11-08-2011 |

OBSOLETE

<!-- image -->