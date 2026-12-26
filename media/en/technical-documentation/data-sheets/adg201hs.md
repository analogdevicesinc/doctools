<!-- lastmod 2015-01-26 -->
<!-- image -->

FEATURES 50nsmaxSwitchingTimeOverFull Temperature Range Low Ron (30Ω typ) Single Supply Specifications for + 10.8V to +16.5VOperation ExtendedPlasticTemperatureRange (-40℃ to +85°℃) Break-Before-MakeSwitching Low Leakage (100pA typ) 44VSupply max Rating Availablein16-LeadDIP/SOlC and 20-Lead LCCC/PLCCPackages ADG201HS (K,B,T)Replaces HI-201HS ADG201HS (J,A,S) Replaces DG271

## GENERALDESCRIPTION

TheADG201HSis a monolithic CMOSdevice comprisingfour independently selectable SPST switches.It is designed on an enhanced LC²MOS process which gives very fast switching speeds and low RoN.

The switches alsofeaturebreak-before-make switching action for use inmultiplexer applications and low charge injectionfor minimum transients on the output when switching the digital inputs.

## ORDERINGGUIDE

| Modell | Temperature Range | Package Option² |
| - | - | - |
| ADG201HSJN ADG201HSKN ADG201HSKR ADG201HSAQ ADG201HSBQ ADG201HSJP ADG201HSKP ADG201HSSQ ADG201HSTQ ADG201HSTE3 | - 40°C to + 85℃ -40°℃t0 + 85°℃ - 40°℃to + 85°C - 40°℃ to + 85℃ - 40°℃ to + 85°℃ -40℃t0+85°℃ - 40°℃ to + 85°℃ - 55Cto +125°℃ -55°℃to +125°℃ -55°℃to +125°℃ | N-16 N-16 R-16 Q-16 Q-16 P-20A P-20A Q-16 Q-16 E-20A |

## NOTES

'To order MIL-STD-883, Class B processed parts, add /883B to T grade part numbers. See the Analog Devices MilitaryProducts Databook (1994)for military data sheet. 2E=Leadless Ceramic Chip Carrier;N=NarrowPlastic DIP;P=Plastic Leaded Chip Carrier;Q = Cerdip; R = 0.15" Small Outline IC (SOIC). 3Standard Military Drawing (SMD) approved by DESC. SMD numbers are 5962-86716012X(ADG201HSTE/883B) 5962-8671601EX(ADG201HSTQ/883B)

## LC?MOS High Speed, Quad SPST Switch

## ADG201HS

## FUNCTIONALBLOCKDIAGRAM

<!-- image -->

## PRODUCTHIGHLIGHTS

1. 50ns max ton and toFr:

The ADG201HS top grades (K,B,T)have guaranteed 50ns max turn-on and turn-off times over the full operating temperature range. The lower grades (J,A,S) have guaranteed 75ns switching times over thefull operating temperature range.

2. Single Supply Specifications:

The ADG201HS is fully specified for applications which require a single positive power supply in the + 10.8V to +16.5V range.

3. Low Leakage:

Leakage currents in the range of 10opA make these switches suitable for high precision circuits.The added feature of break-before-make allows for multiple outputs to be tied togetherformultiplexer applications whilekeepingleakage errors to a minimum.

TruthTable

| IN | Switch Condition |
| - | - |
| 0 | ON |
| 1 | OFF |

## ADG201HS — SPECIFICATI0NS

(Voo = +13.5V to +16.5V, = -13.5V to -16.5V, GND = OV, DUAL SUPPLY Y Vin 3V [Logic High Level] or 0.8 V [Llogic Low Level] unless otherwise noted)

| Parameter | Version | +25℃ | Tmin -Tmax | Units | Comments |
| - | - | - | - | - | - |
| ANALOGSWITCH |  |  |  |  |  |
| Analog Signal Range | All All | Vss VDD | Vss VDD | Vmin Vmax |  |
| RoN | All All | 30 50 | 75 | Ωtyp | -10V≤Vs≤+10V,Ips=lmA;TestCircuit 1 |
| RoN Drift | All | 0.5 |  | %/Ctyp | - 10V≤Vs≤ + 10V,IDs= 1mA - 10V≤Vs≤ +10V,IDs= 1mA |
| RoN Match | All | 3 0.1 |  | d1% | VD=±14V;Vs=+14V;Test Circuit2 |
| Is(OFF),Off Input Leakage2 ID(OFF),OffOutput Leakage² | All J,K,A,B S,T All J,K,A,B | 1 1 0.1 1 | 20 60 20 60 | nA typ nA max nA max nA typ nA max nA max | VD=±14V;Vs=+14V;TestCircuit2 |
| DIGITAL CONTROL |  |  |  |  |  |
| VINH,InputHighVoltage | All | 2.4 |  | Vmin |  |
| VINL, Input Low Voltage IINL Or IINH | All All | 0.8 1 | 2.4 0.8 1 | Vmax μAmax |  |
| CIN tON | All K,B,T J,A,S | 8 50 | 8 50 | pFmax ns max ns max | Test Circuit 4 |
| DYNAMICCHARACTERISTICS |  | 75 | 75 | ns max |  |
|  | K,B,T J,A,S All | 50 75 | 50 | ns max | Test Circuit 4 |
|  |  | 150 | 75 | nstyp | Test Circuit4 |
| tOFF2 LOPEN Output Settling Time to 0.1% | All All | 5 180 72 | 5 | ns typ nstyp dBtyp | tON-toFF1; Test Circuit4 VIN =3Vto0V;TestCircuit4 |
| OFFIsolation | All All | 86 |  | dBtyp | Vs=3Vrms,f=100kHz,R.=1kΩ; CL =10pF;Test Circuit 5 Vs=3Vrms,f=100kHz,RL=1kΩ; |
| Channel-to-Channel Crosstalk QINJ, Charge Injection Cs (OFF) | All All All All | 10 10 10 30 |  | pC typ pF typ pF typ pF typ | CL = 10pF; Test Circuit6 Rs=0Ω,Vs=0V;TestCircuit 7 |
| CDs(OFF) |  |  |  |  |  |
| CD(OFF) CD, Cs(ON) |  |  |  |  |  |
|  |  |  |  | pF typ |  |
|  | All |  |  |  |  |
|  |  |  | 10 |  |  |
|  |  | 10 |  |  |  |
|  | All |  | 6 240 | mA max mA max |  |
|  |  | 6 |  |  |  |
|  |  | 0.5 |  |  |  |
| Power Dissipation | All | 240 |  |  | VDD = + 15V,Vss = -15V |
| POWERSUPPLY | All |  |  |  |  |
| IDD Iss |  |  |  | mWmax |  |

## NOTES

'Temperatureranges areas follows:ADG201HSJ,K;-40°C to+85°℃

ADG201HSS,T;-55°Cto+125°℃

ADG201HSA,B;-40°Cto+85°C

²Leakage specifications apply with aV,(Vs)of ±14V or witha VD(Vs)of0.5V within the supply voltages(VpD,Vss), whichever is the minimum.

Specifications subject tochangewithout notice.

## ADG201HS

SINGLE SUPPLY (V = +10.8V to +16.5, Vs = GND = OV, Vn = 3V [LogicHigh Levello 0.8V [Logic Low Level unlessothewise noted)

| Parameter | Version | +25℃ | Tmin-Tmax | Units | Comments |
| - | - | - | - | - | - |
| ANALOGSWITCH |  |  |  |  |  |
| Analog Signal Range | All All | Vss VDD | Vss VDD | Vmin |  |
| RON | All | 65 90 | 120 | Ωtyp | 0V≤Vs≤ + 10V, Ips = 1mA; Test Circuit 1 |
| RoN Drift | All All | 0.5 |  | %Ctyp | OV≤Vs≤ + 10V, IDs = 1mA |
| RoN Match | All | 3 |  | d1% | 0V≤Vs≤+10V,IDs= 1mA |
| Is(OFF),Off Input Leakage | All J,K,A,B | 0.1 1 1 | 20 60 | nAtyp nA max nA max nA typ | VD=+10V/+0.5V;Vs=+0.5V/+10V;TestCircuit2 |
| ID(OFF), Off Output Leakage ID(ON), On Channel Leakage | S,T All J,K,A,B S,T All | 0.1 1 1 0.1 | 20 60 | nA max nA max nAtyp | VD=+10V/+0.5V;Vs=+0.5V/+10V;TestCircuit2 |
| DIGITALCONTROL VINH,Input HighVoltage VINL,Input Low Voltage | J,K,A,B S,T All All All | 1 1 2.4 0.8 1 | 20 60 2.4 0.8 | x yu nA max Vmin V max μAmax | VD=Vs=+10V/+0.5V;TestCircuit3 |
| IINL Or IINH CIN DYNAMICCHARACTERISTICS | All K,B,T | 8 | 1 8 | pFmax |  |
|  |  | 50 | 70 | ns max ns max |  |
| tON | J,A,S K,B,T | 75 | 90 | ns max ns max | Test Circuit4 |
|  | J,A,S | 50 75 | 70 90 |  |  |
| tOFF1 tOFF2 | All | 150 | 5 | ns typ | Test Circuit4 Test Circuit4 |
| tOPEN Output Settling Time to 0.1% | All All | 5 180 72 |  | nstyp ns typ dBtyp | tON-toFF1; Test Circuit 4 VIN =3V to0V;Test Circuit4 Vs=3Vrms,f=100kHz,RL=1kΩ; CL = 10pF; Test Circuit 5 |
| OFF Isolation Channel-to-Channel Crosstalk QINJ, Charge Injection | All All All All | 86 10 10 10 30 |  | dBtyp pCtyp pF typ | Vs=3Vrms,f=100kHz,RL=1kΩ; C=10pF;Test Circuit6 Rs =0f2,Vs=0V;Test Circuit 7 |
| Cs(OFF) CD(OFF) CD, Cs(ON) CDs(OFF) | All All All | 0.5 |  | pFtyp pFtyp pFtyp |  |
|  |  | 10 |  |  |  |
| IDD |  |  |  |  |  |
| Power Dissipation |  |  |  |  | VDD = +15V |
|  | All |  | 150 | mW max |  |
| POWERSUPPLY |  |  |  |  |  |
|  | All |  |  |  |  |
|  |  | 150 | 10 | mA max |  |

NOTE

The leakage specifications degrade marginally (typically1nA at 25°C)withVp(Vs)=Vss

Specifications subject tochangewithout notice.

## ADG201HS

## ABSOLUTEMAXIMUMRATINGS*

(TA=25Cunlessotherwisenoted)

VDD to Vss

44V

Vpn to GND

-0.3V,25V

Vss to GND'

+0.3V，-25V

Analog Inputs2

Voltage at S, D

Vss -2V to

VDD +2Vor

20mA,Whichever Occurs First

Continuous Current,S or D

20mA

Pulsed Current Sor D

1ms Duration, 10% Duty Cycle

70mA

Digital Inputs2

Voltage at IN

Vss -4V to

Vpn+4Vor

20mA,Whichever Occurs First

| Power Dissipation (Any Package) | Power Dissipation (Any Package) |
| - | - |
| Up to+75C.. | 470mW |
| Derates above + 75°C by .. | 6mW/°C |
| OperatingTemperature |  |
| Commerical (J, K Version) | -40℃ to + 85°℃ |
| Industrial (A,B Version) | -40°C to + 85°℃ |
| Extended (S, T Version) | -55°℃ to + 125℃ |
| Storage Temperature Range .. | 65°Cto+150℃ |
| Lead Temperature (Soldering 10sec) | +300℃ |

## NOTES

shouldbelimited tothemaximumratingabove.

'If Vss is open circuited withVpn and GND applicd,the Vss pin willbe pulled positive,exceeding the Absolute MaximumRatings.If this possibilityexists, a Schottky diodefromVsstoGND(cathodeend to GND)ensuresthat the AbsoluteMaximumRatingswill be observed. 2Overvoltageat IN, S or D, willbe clamped by diodes.Current

*COMMENT: Stresses above those listed under "Absolute Maximum Ratings"" may cause permanent damage to the device. This is a strecss rating only and functional operation of the devicc at thcsc or any other conditions above those indicatcd in the operational sections of this specification is not implied.Exposure toabsolutemaximumratingconditionsforextendedperiodsmay affect devicereliability.

## CAUTION:

ESD (electrostatic discharge) sensitive device. The digital control inputs are diode protected; however, permanent damage may occur on unconnected devices subject to high energy electrostatic fields.Unused devices must be stored in conductive foam or shunts.The protective foam should be dischargedtothedestination socketbefore devices areinserted.

## PINCONFIGURATIONS

## LCCC

<!-- image -->

<!-- image -->

## PLCC

<!-- image -->

## DIP, SOIC

<!-- image -->

## Typical Performance Characteristics -- ADG201HS

The switches are guaranteed functional with reduced single or dual supplies down to 4.5V.

<!-- image -->

Ronas aFunctionofVp(Vs):DualSupplyVoltage

<!-- image -->

Ron as a Function of Vp (Vs): Single Supply Voltage, TA =+25℃

<!-- image -->

TriggerLevelsvs.PowerSupplyVoltage,Dual orSingle Supply, TA = + 25°℃

<!-- image -->

Ron as a Function of Vp (Vs): Dual Supply Voltage, TA = +25℃

LeakageCurrentasaFunctionofTemperatureDual SupplyVoltage.(Note:LeakageCurrentsReduceas theSupplyVoltagesReduce)

<!-- image -->

OffIsolationvs.SignalFrequency;DualorSingle15V Supplies, TA = +25℃

<!-- image -->

## ADG201HS— Typical Performance Characteristics (Continued)

<!-- image -->

SwitchingTimevs.SupplyVoltage(Dual Supply): TA=+25C.(Note:See Test Circuit 4. For VDD&lt;10V,Vs=VDDl

<!-- image -->

SwitchingTimevs.Temperature:Dual SupplyVoltage

<!-- image -->

ChargeInjectionvs.SourceVoltage(Vs)forDualand Single 10.8V Supplies:TA=+25℃

<!-- image -->

SwitchingTimevs.SupplyVoltage(SingleSupply): TA-+25°C.(Note:See Test Circuit 4. ForVDD&lt;10V,Vs=VDD)

SwitchingTimevs.Temperature:SingleSupplyVoltage

<!-- image -->

ChargeInjectionvs.SourceVoltage(Vs)forDual and Single15VSupplies:TA=+25°℃

<!-- image -->

<!-- image -->

TESTCIRCUIT7 CHARGEINJECTION

<!-- image -->

## Test Circuits-ADG201HS

Note: All digital input signal rise and fall times measured from 10% to 90% of 3V. tr = tF = 5ns. Decoupling capacitors (0.01μF min) from Vpn and Vss to GND are recommended to achieve specified performance.

TESTCIRCUIT2 Is(OFF), ID(OFF)

<!-- image -->

TEST CIRCUIT3 ID(ON)

<!-- image -->

TESTCIRCUIT4 tON,tOFF,tOPEN,SETTLINGTIME

<!-- image -->

TESTCIRCUIT5 OFFISOLATION

<!-- image -->

TESTCIRCUIT6 CHANNEL-TO-CHANNELCROSSTALK

<!-- image -->

CHANNEL ISOLATION =

<!-- image -->

20 X LOG |Vs/Vl

## ADG201HS

## SINGLESUPPLYDISKDRIVEAPPLICATION

The excellent performance of the ADG201HSwith single supply operation makes it suitable in applications such as disk drives where only positive power supply voltages are normally available. The accompanying circuit shows a typical application for the ADG201HSin theread/writeheadswitchingsectionofadisk drive. The circuit allows data (Os and 1s) to be written to and read from a disk. The principal advantage offered by the ADG201HSis thatit retains veryfastswitching speedwith single supply operation (see Single Supply Specifications). This allows disk drives to run at higher data rates.

ADG201HSintheRead/WriteHeadSwitchingCircuitofa DiskDrive

<!-- image -->

| NUMBER SWITCH | WRITE | WRITE | READ |
| - | - | - | - |
| NUMBER SWITCH | "0" | "1" | READ |
| 1 | OFF | ON | OFF |
| 2 | NO | OFF | OFF |
| 3 |  | OFF | NO |
| 4 | OFF | OFF | NO |
| 5 | NO | ON |  |

## OUTLINEDIMENSIONS

Dimensions shown ininches and(mm).

20-Terminal Plastic Leaded Chip Carrier (P-20A)

<!-- image -->

## 16-Pin Plastic DIP (N-16)

<!-- image -->

。

LEAD NO.1IDENTIFIED BY DOT OR NOTCH

LEADS ARE SOLDER OR TIN-PLATED KOVAR OR ALLOY 42

16-Pin Cerdip (Q-16)

<!-- image -->

LEAD NO.1IDENTIFIED BY DOT OR NOTCH LEADS ARE SOLDER OR TIN-PLATED KOVAR OR ALLOY 42

16-Lead Narrow Body SOIC (R-16A)

<!-- image -->

BSC

20-Terminal Leadless Ceramic ChipCarrier (E-20A)

<!-- image -->