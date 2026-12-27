<!-- lastmod 2016-04-22 -->
<!-- image -->

## FEATURES

| +2.5 Volt Output | ±0.10% Max |
| - | - |
| Low Temperature Coefficient | 25ppm/CMax |
| Excellent Regulation |  |
| Load Regulation | 20ppm/mAMax |
| Line Regulation. | 2ppm/V Max |
| Supply Current. | 450μA Max |
| Temperature Voltage Output | +1.9mV/°C |
| Operating Voltage Range | +4.5V to +40V |
| Extended Industrial Temp Range. | -40°Cto+85°C |

- AvailableinDieForm

## GENERAL DESCRIPTION

The REF43 is a low power precision reference providing a stable 2.5 V output independent of variations in supply voltage, load conditions or ambient temperature. It is suitable as a reference level for 8-, 10- and 12-bit data acquisition systems, or wherever a stable, known voltage is required.

## +2.5 V Low Power Precision Voltage Reference

REF43

## PIN CONFIGURATION

<!-- image -->

Tight output tolerances and low thermal drift are assured by zener-zap trimming of both output voltage and its temperature coefficient. A unique curvature correction circuit reduces the thermal curvature which is characteristic of many previous bandgap references.

## ORDERING GUIDE

| Model | Initial Accuracy | Temperature Coefficient | Package Description | Package Option | Number of Part per Reel/Tray | Temperature Range |
| - | - | - | - | - | - | - |
| REF43FZ REF43GZ REF43GP REF43GS REF43GS-REEL REF43GS-REEL7 REF43GSZ * REF43GSZ-REEL7 * REF43NBC | 0.06% 0.10% 0.10% 0.10% 0.10% 0.10% 0.10% 0.10% 0.20% | 10ppm/ ∞ C 25ppm/ ∞ C 25ppm/ ∞ C 25ppm/ ∞ C 25ppm/ ∞ C 25ppm/ ∞ C 25ppm/ ∞ C 25ppm/ ∞ C | 8-Pin Hermetic DIP 8-Pin Hermetic DIP 8-Pin Plastic DIP 8-Pin SOIC 8-Pin SOIC 8-Pin SOIC 8-Pin SOIC 8-Pin SOIC Die | Q-8 Q-8 N-8 R-8 R-8 R-8 R-8 R-8 | 48 48 50 98 2,500 1,000 98 1,000 221 | -40 ∞ C to +85 ∞ C -40 ∞ C to +85 ∞ C -40 ∞ C to +85 ∞ C -40 ∞ C to +85 ∞ C -40 ∞ C to +85 ∞ C -40 ∞ C to +85 ∞ C -40 ∞ C to +85 ∞ C -40 ∞ C to +85 ∞ C |

REV. D

## SIMPLIFIED SCHEMATIC

<!-- image -->

Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered  trademarks  are  the  property  of  their  respective  owners.

## REF43

The REF-43may be operated with supplyvoltages from +4.5V to +40V. The output voltage changesby less than 178μV from oneextremeofsupplyvoltagetotheother.Withonly450μA maximumquiescentcurrent,theREF-43isideallysuitedto applications where power dissipation must be minimized,as in precision battery-powered equipment. The low supply current minimizes drift due to self-heating after power-up.

ambienttemperature.Applicationsof theREF-43includeA/D andD/Aconversion,4-20mAtransmitter/receiveroperation,log amplifiers,and power-supplyregulators.

For a low-cost 2.5V reference available in small-outline packagesconsult theREF-03data sheet.

## ABSOLUTEMAXIMUM RATINGS(Note 1)

| Operating Temperature Range |
| - |
| REF-43F (J, Z) ..... -40℃to +85℃ |
| REF-43G(J, Z,P., S)...... -40℃to+85℃ |
| Storage Temperature Range ... ..-65Cto+175°C |
| Junction Temperature Range .... -65°Cto+175℃ |
| Lead Temperature (Soldering, 10 sec)... .300℃ .......* |

| PACKAGE TYPE | BjA (Note 2) |  | SLINN |
| - | - | - | - |
| 8-Pin Hermetic DIP (Z) | 148 | 16 | CW |
| 8-Pin Plastic DIP(P) | 103 | 43 | CN |
| 8-Pin SO(S) | 158 | 43 | CW |

## NOTES:

- 1.Absolute maximum ratings apply to both DlCE and packaged parts, unless otherwise noted.
2. O is specified for worst case mounting conditions, i.e., O, is specified for device in socket forTO,CerDIP,P-DIP,and LCCpackages;is specified fordevicesolderedtoprintedcircuitboardforSOpackage.

| Supply Voltage .. | 40V |
| - | - |
| Output Short-Circuit Duration | Indefinite |

## ELECTRICAL CHARACTERISTICS at Vin = +5V, IL = OmA, TA = 25°C unless otherwise noted.

|  |  | CONDITIONS | REF-43F | REF-43F | REF-43F | REF-43G | REF-43G | REF-43G |  |
| - | - | - | - | - | - | - | - | - | - |
| PARAMETER | SYMBOL |  | MIN | TYP | MAX | MIN | TYP | MAX | UNITS |
| Output Voltage Tolerance |  | No Load |  | 0.02 | 0.06 |  | 0.04 | 0.1 | % |
| Output Voltage | Vo | No Load | 2.4985 | 2.5000 | 2.5015 | 2.4975 | 2.5000 | 2.5025 | V |
| Output Voltage Noise | enRMS | 10Hz to 1kHz (Note 1) |  | 7 | 10 |  | 7 | 10 | μVRMS |
| Line Regulation |  | Vin= +4.5V to +40V |  | 0.8 | 2 | 一 | 0.8 | 2 | ppm/v |
| Load Regulation |  | IL=0mA to10mA | 一 | 14 | 20 |  | 14 | 20 | ppm/mA |
| Quiescent Supply Current | Isy | No Load | 一 | 340 | 450 | 一 | 340 | 450 | μA |
| Load Current (Sourcing) | IL | (Note 2) | 10 | 20 |  | 10 | 20 |  | mA |
| Load Current (Sinking) | Is | (Note 3) |  | -1.2 |  |  | -1.2 |  | mA |
| Short-Circuit Output Current | Isc | OutputShorted to Ground |  | 60 | 一 |  | 60 |  | mA |
| Temperature Voltage ndno | VTEMP |  |  | 567 |  |  | 567 |  | mV |
| VouT Adjust Range |  |  | 一 | ±95 |  |  | ±95 |  | mV |
| Long-Term Output Drift | △Vo | 1,000 Hours |  | 40 |  |  | 40 |  | ppm |

## NOTES:

- 1.Guaranteedbutnottested.
- 2.Guaranteedbyload regulation test.
- 3.Outputremainswithin2.5V±2.5mV.

## CAUTION

ESD  (electrostatic  discharge)  sensitive  device.  Electrostatic  charges  as  high  as  4000 V  readily accumulate on the human body and test equipment and can discharge without detection. Although the REF43 features  proprietary  ESD  protection  circuitry,  permanent  damage  may  occur  on  devices subjected to high energy electrostatic discharges. Therefore, proper ESD precautions are recommended to avoid performance degradation or loss of functionality.

<!-- image -->

ELECTRICAL CHARACTERISTICSat VIN=+5V,l=0mA,-40°C≤TA≤+85°Cforthe REF-43F/G, unless otherwise noted.

|  |  |  | REF-43F | REF-43F | REF-43F | REF-43G | REF-43G | REF-43G |  |
| - | - | - | - | - | - | - | - | - | - |
| PARAMETER | SYMBOL | CONDITIONS | MIN | TYP | MAX | MIN | TYP | MAX | UNITS |
| Output Voltage Tolerance |  | No Load | 一 | 0.06 | 0.12 |  | 0.1 | 0.2 | % |
| Output Voltage | Va | No Load | 2.497 | 2.500 | 2.503 | 2.495 | 2.500 | 2.505 | V |
| Output Voltage Temperature Coefficient | TCVo | -55*C s TA ≤ +125°℃ -40*C s TA S +85*C (Note 1) |  | 6 | 10 |  | 10 | 25 | ppmeC |
| Line Regulaition |  | VIN = +4.5V to +40V |  | 1 | 3 |  | 1 | 3 | ppm/V |
| Load Regulation |  | l=0mA to 10mA |  | 20 | 35 |  | 25 | 40 | ppm/mA |
| Qulescent Supply Current | IsY | No Load |  | 400 | 009 |  | 400 | 600 | μA |
| Load Current (Sourcing) | L | [Note 2) | 10 | 20 |  | 10 | 20 |  | mA |
| Temperature Hysteresis of Output Voltage |  | AT=±25°C | 一 | 100 |  |  | 100 |  | μV |
| Temperature Voltage Output Tempco | TCVTEMP |  |  | 1.9 |  |  | 1.9 |  | mV/C |

## NOTES:

- 1.Output voltage temperature coefficient is measured by the box method. The tempco is defined as the slope of the diagonal of a box drawn around the output voltage plottec against temperature. Vouris measured at TmiN 25°C and TmAxfor the applicable temperature range. The lowest of these three readings is subtracted from the highest reading and the resulting difference is divided by (TMAx - TMIN).
- 2.Guaranteed by Load Regulation test.

## BURN-INCIRCUIT

<!-- image -->

## OUTPUTVOLTAGETRIMMETHOD

<!-- image -->

<!-- image -->

## DICE CHARACTERISTICS

<!-- image -->

2. VIN

3. TEMPERATURE OUT

4A. GROUND *

4B. GROUND *

5. TRIM

6A. VOUT FO2. VIN

6B. VOUT SENSE‡

* PADS 4A AND 4B MUST BOTH BE BONDED TO GROUND. ‡VOUT FORCE AND SENSE ARE TYPICALLY BONDED TOGETHER AT THE LOAD.

DIE SIZE 0.085 × 0.062 inch, 5270 sq. mils (2.16 × 1.57 mm, 3.39 sq. mm)

## WAFER TEST LIMITS at Vs=+5V,T;=25*C,unless otherwise noted.

| PARAMETER | SYMBOL | CONDITIONS | REF-43N LIMIT | UNITS |
| - | - | - | - | - |
| Output Voltage Tolerance |  | No Load (Note 1) | 2.500 ± 0.005 0.2 | V MAX % MAX |
| Line Regulation |  | Vn= +4.5V to +40V | 2 | ppm MAX |
| Load Regulation |  | I, = 0mA to 10mA | 20 | ppm MAX |
| Qulescent Supply Current |  | No Load | 450 | μA MAX |
| Load Current (Sourcing) | IL | (Note 2) | 10 | mA MIN |

## NOTES:

- 1.Final output trims are not performed on standard product dice. These trims are typically performed after packaging. Precision Monolithics Inc. assumes no responsibility for improper trimming by the customer. Contact factory for trim methods.
- 2.Guaranteed by load regulation test.

Electrical tests are performed at wafer probe to the limits shown. Due to variations in assembly methods and normal yield loss, yield after packaging ls not guaranteed for standard product dice. Consult factory to negotiate specifications based on dice lot qualification through sample lot assembly and testing.

## TYPICALPERFORMANCECHARACTERISTICS

LOAD REGULATION VS TEMPERATURE

<!-- image -->

LINE REGULATION VS TEMPERATURE

<!-- image -->

OUTPUTVOLTAGECHANGE VS TEMPERATURE

<!-- image -->

SUPPLYCURRENT VS TEMPERATURE

<!-- image -->

<!-- image -->

<!-- image -->

## REF43 Typical Performance Characteristics-

<!-- image -->

RIPPLE REJECTION VSFREQUENCY

<!-- image -->

OUTPUTVOLTAGECHANGE VSLOAD CURRENT

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## REF43

## APPLICATIONSINFORMATION

TheREF-43providesastable+2.5Voutputvoltagewith minimaldependenceonloadcurrent,linevoltageortemperature.Thisvoltageistypicallyusedtosetanabsolutereferencepointindataconversioncircuits,orinanalogcircuits suchaslog amps,4-20mA transmitters andpowersupplies. TheREF-43isofparticularvalueinsystemsrequiringa high-precisionreferenceusinga single+5Vsupplyrail,or wherepowerdissipationmustbeminimized.

Becauseanonboardoperationalamplifierisusedtoamplify the basicband gap cellvoltage to 2.5V,supply decoupling is criticaltothetransientperformanceofavoltagereference. The supply line should be bypassed with a 10μF tantalum capacitorinparallelwitha0.01μFto0.1μFceramiccapacitor for bestresults.For less critical conditions,a single O.1μF capacitorisadequate.

FIGURE1:BasicConnections

<!-- image -->

Outputdecouplingisnotgenerallyrequiredorrecommended，excepttoachievethelowestpossiblehigh frequencyoutputimpedancewhenloadsarebeingswitched inandoutquickly.Aswasthecasewithsupplydecoupling, bestresultswillbeachievedwitha10μFtantalumcapacitorin parallel with a 0.01μF to 0.1μF ceramic capacitor.RecomwhilethetransientresponseoftheREF-43toasudden2mA loadisshowninFigures2Band2C.Ascanbeseenfrom Figure2B,ifthereferenceisgiven10μstosettleafterapplication or removal of the load,no output decoupling is necessary.

LoadregulationisameasureoftheDCoutputimpedanceof thereference.FortheREF-43,thisvalueisspecifiedat 20ppm/mA Max,which is equivalenttoonly50 milliohms of outputimpedance.Itisobviousthattotrulyrealizethisperformancelevel,wiringresistancesfromthereferencetothe restofthesystemmustbekeptaslowasispractical.

TheREF-43iscapableofdeliveringatleast10mAtoaload. Tomaintainitsprecisionoperation,loadsshouldbekept withinthe10mAspecification.High-speedtestingrequires thatloadregulationismeasuredonapulsebasis,therefore whencalculatingtheoutputvoltagetolerancewithinasystem,theeffectsofcurrentdeliveredtotheloadmustbe accountedforbothasloadregulationandasatemperature increaseduetopowerdissipatedwithintheIC.InACsystems,theRMSpowerdissipationshouldbeused.Thermal effectscanbesignificantsinceaREF-43delivering10mA with aninputvoltageof40V must dissipate almost 400mWof power.IntheTO-99package,400mWofpowercorresponds toadietemperatureincreaseof60°Caboveambient.

FIGURE2A:RecommendedDecouplingfor HighFrequencyPulseResponse

<!-- image -->

FIGURE 2B: Pulse Response with No Output Decoupling

<!-- image -->

FIGURE 2C: Pulse Response with Output Decoupling

<!-- image -->

Die temperature is calculated by T;= (Pp × @jA) + TA, where Ppis the sumof thepower dissipationdue toquiescent current and current delivered to the load,Pp=(lsy × Vs) + (lLoAD × (Vs-2.5V)). The OjA for different packages in a PC boardsurroundedbyfreeairarelistedbelow.

| PACKAGETYPE | TYPOJA(°C/W) |
| - | - |
| CERDIP | 80 |
| PLASTIC | 80 |

Anadditionalsourceoferrorisduetotemperaturegradients acrossthepackageleads,resultinginthermocoupleeffects. Temperature gradients will be generated when the IC is requiredtodissipatelargeamountsofpower.Evenatlow quency noise due to air currents across theleads.A significantimprovementinlowfrequencynoisewillbefoundby encasingthereferenceandanymetaljunctionssuchas solderjoints(whichform thermocouples)along the referencepathinalightinsulatingfoamorotherenclosureto reduceturbulence.Thermocoupleeffectscaneasilyaddover 10μVp-p of lowfrequency noise.

The temperature outputof theREF-43providesanoutput voltagewhichisproportionaltothedietemperature.When the REF-43 is operating at constant load current, this is a good indicationof system temperature.The nominal output voltageat25°Cis567mV,andtheslopeistypically 1.9mV/°C(±0.2mV/°C).TheTEMPoutputisaffectedbythe internaltrimmingdoneforoutputvoltagetolerance,andwill varybetweenunits.If theTemperaturePin3isconnected to externalcircuitry,itshouldbebufferedbyanopamp.Current intooroutofPin3willchangethetemperaturecoefficient andcurvatureoftheoutputvoltage,whilecapacitanceatthe pincancreateinstabilitieswithin thereferenceamplifier.

## GENERATINGA-2.5VREFERENCE

Often,thereisarequirementforanegativereferencevoltage. The simplest methodof generatinga-2.5Vreference with the asshowninFigure3.Thisprovidesbothpositiveandnegative2.5Vreferences.Figure4showsanothermethodof obtaininganegativereference,inwhichthecurrent-output

## FIGURE3:±2.5VReference

<!-- image -->

FIGURE4:-2.5VReference

<!-- image -->

elementisaPNPtransistor,withtheREF-43inaservoloopto ensurethattheoutputremains2.5Vbelowground.

## BOOST TRANSISTORPROVIDESHIGH OUTPUTCURRENT

Whenapplicationsrequiremore than10mA current delivery, anexternalboosttransistormaybeadded totheREF-43to pass the required current without dissipating excessive power within the IC. The maximum current output to the system isbounded onlybythecapabilitiesof theboost transistor.ThistechniqueisshowninFigure5withandwithout currentlimiting.Currentlimiting maybeused toprevent damagetotheboosttransistor.InFigure5b,thelimitoccurs whenthevoltage dropped across R2exceeds oneVBe(0.6V). Thecurrentlimitissensitivetothevariationsofthediodes' forward drop and the PNP's VBe with temperature,and will decreasewithincreasingtemperature.

FIGURE5:OutputCurrentBoost

<!-- image -->

## REF43

## LOWPOWERCMOSDACREFERENCE

TheREF-43makesanexcellentreferenceforusewithCMOs andbipolarDACs.Figure6showstheREF-43connected to theDAC-8012,a12-bitparallelloadingCMOSDACwith circuitrequiresless than3mAwhendrivenfromTTLgates, andlessthan2mAwhendrivenfromCMOSgates.InsituationsnotrequiringthehigherspeedoftheOP-43,enhanced linearityandsomesavingsinpowerdissipationcanberealizedusinganOP-97fortheoutputamplifier.

FIGURE6:CMOSDACReference

<!-- image -->

FlGURE 7:Precision Current Source

<!-- image -->

FlGURE 8: Single-Supply Kelvin-Output Thermometer

<!-- image -->

## PRECISIONCURRENTSOURCE

Currentsources areoftenrequiredinanalogprocessing and computationalcircuits.ThecircuitofFigure7showsahighoutput-impedancecurrentsourcecapableofsingle-supply operation.Performanceisoptimalatcurrentlevelsbelow 1mA,sinceoutputvoltagechangesdirectlyaffectthepower dissipatedwithintheREF-43.

FIGURE 9: Thermocouple Amplifier with Cold-Junction Compensation

<!-- image -->

## TEMPERATUREMEASUREMENT

Using the REF-43's TEMP output, a Kelvin-output thermomshown in Figure 8. Since the output of the REF-43's TEMP pin is theoretically zero at 0°K, trimming R3 adjusts both the slope and zero point.In actuality. the ±40mV zero point found by extrapolating the TEMP voltage vs.actual temperature to zero will create a small error. A 4-20mA temperature transmitter is described on page 10 which uses two trims to eliminate this inaccuracy.

For wider temperature ranges than semiconductors can withstand, thermocouples are commonly used. Depending upon the type used, a thermocouple can measure temperatures over 10oo°C.Thermocouples require a reference junc= tion,at a known temperature, usually O°C. Since it is not generally convenientto have an ice bath, electronic methods of simulating this junction have been developed, called coldjunction compensation. In Figure 9,diode D1 is mounted isothermally to the termination of the thermocouple,and along with R1 and R2 provides the cold-junction compensation required for accurate measurement. Using an OP-90 as the amplifier, the circuit will operate off a single +5V supply +40oC. If negative temperatures must be measured, dual supplies must be used to allow the op amp to swing negative. In cases where the electronics are subject to temperature fluctuations, an OP-77 is recommended for its extremely low TCVos.

Calibration of the thermocouple amplifier is done after a 15 minute warm-up time using R5. A copper wire short Is placed across the thermocouple terminating junctions, simulating a 0°C condition. R5 is then adjusted for a 0.0oV output. The short is then removed and the amplifier is ready for use. Note that special care must be used in calibration when this circuit is operated single-supply.as the output of the OP-90 will swing to within 500μV of ground, but not below ground. Thus R5 must be trimmed to the point where the output just barely reaches its swing limit.

By changing the appropriate resistor values, the amplifier may be used with type S, J or K thermocouples. In all cases, the output has been scaled with R9 to provide an output of 10mV/°C.

|  | SEEBECK TYPE COEFFICIENT,α | R1 | R2 | R7 | R9 |
| - | - | - | - | - | - |
| K | 39.2μV/°C | 11001 | 5.76k! | 102k0 | 269kf) |
|  | 50.2μV/°C | 100n |  | 4.02k080.6k0200kf |  |
| S | 10.3μV/°C |  |  |  | 1000 20.5k0392kn 1.07Mn |

## TWO-WIRE4-20mATRANSMITTERS

4-20mA current loops are used in noisy environments for many types of remote data acquisition. With a two-wire loop. the sensing circuitry can be powered with the same lines used for signal transmission.

## REF43

FiGURE 10:Two Wire 4-20mA Transmitter

<!-- image -->

The current transmitter ofFigure 10provides anoutput of 4mAto20mA thatis linearly proportionaltotheinput voltage. Linearityof the transmitterexceeds0.004% and linerejection isbelowmeasurementlimits,

BiasingforthecurrenttransmitterisprovidedbytheREF43FZ. The OP-90EZ regulates the output current to satisfy thecurrentsummationatthenoninvertingnode:

<!-- formula-not-decoded -->

ForthevaluesshowninFigure10,

<!-- formula-not-decoded -->

AdjustmentofR2willprovideanoffsettrimandadjustment of R1 will provide a gain trim. These trims do not interact since thenoninvertinginputofthe OP-90isatvirtual ground. TheSchottkydiode,D1,preventsinputvoltagespikesfrom pullingthenoninvertinginputmorethan300mVbelowthe invertinginput.Withoutthediode,suchspikescouldcause phasereversaloftheOp-90andpossiblelatch-upofthe transmitter.Complianceofthiscircuitisfrom4.5Vto40v.The voltagereferenceoutputcanprovideup to2mAfortransducerexcitation.

TheOP-90isalsoavailableindualandquadversions.Using anOP-490,threeoftheamplifierscanbeusedtoimplementa fullinstrumentationamplifierforsignalconditioningbefore deliverytothe4-20mAtransmitter.AllfourOP-90srequire less than 80μA supply current,and thus havevirtually no impact onthecurrent-budget of the 4-20mA loop.

Asimpletemperatureto4-20mAtransmitterisshowninFigure 11.Aftercalibration,thetransmitterisaccuratetowithin1°C overthe-50°Cto+150°Ctemperaturerange.Thetransmitter operatesfrom+6Vto+40Vwithsupplyrejectionbetterthan

3ppm/V. An OP-90is used to buffer the TEMP pin, while the secondOP-90regulatestheoutputcurrenttosatisfythe currentsummation atitsnoninvertinginput.

<!-- formula-not-decoded -->

Thechangeinoutputcurrentwithtemperatureisthederivativeofthetransferfunction:

<!-- formula-not-decoded -->

Fromtheformulas,itcanbeseenthatifthegaintrimis adjustedbeforethefinaloffsettrim,thetwotrimsarenot interactive,whichgreatlysimplifiesthecalibrationprocedure.

To calibrate the transmitter,begin by placing the REF-43 in R5,sothattheoutputcurrentisabove4mA.

Record theoutputcurrent.Next,placetheREF-02inaboilingwater（100°C)bath.Adjustthegaintrim,R6,sothatthe changeintheoutputcurrentreflectsthedesired mA/oCratio describedasfollows:

<!-- formula-not-decoded -->

Asanexample,assumethetransmitteristooperateoverthe -50°Cto+150°Ctemperaturerange:

<!-- formula-not-decoded -->

If loutin the ice waterbath equaled 6.3mA,then in the boiling waterbath:

<!-- formula-not-decoded -->

WiththeREF-43intheboilingwaterbath,thegaintrim,R6,in this example should be adjusted so lout equals 14.3mA.

Oncethe gaintrim hasbeencompleted,the offsettrim can be made.Remember,thatadjusting the offsettrim will notaffect the gain.

Theoffsettrimcanbeset atanyknown temperatureby adjustingR5untiltheoutputcurrentequals:

<!-- formula-not-decoded -->

Using theprevious example and assuming theREF-43is at 20°C:

FIGURE11:Temperatureto4-20mATransmitter

<!-- image -->

FIGURE 12:L0W Power Logarithmic Amplifier

<!-- image -->

## LOW-POWERLOGARITHMICAMPLIFIER

Alogarithmicamplifieraccurateovermorethan4decadesis showninFigure12.Thiscircuitrequireslessthan2mAof currentwhentheinputisat1V(OVoutput).Theoutput voltage is givenby VouT=log(VREF/RREF)-log(VIn/RIN), thus thezeropointmaybe adjustedbyRrerand theinput scalingbyRiN-

<!-- formula-not-decoded -->

Table1showsthevaluesofR6andR7requiredforvarious temperatureranges.

TABLE 1

| TEMP RANGE | R6 (FIXED) | R7 (TRIMPOT) |
| - | - | - |
| 0°C to+70°℃ | 10k | 5k |
| -40°Cto+85°C | 6k | 3k |
| -50°Cto+150°C | 3k | 2k |

<!-- image -->

## Revision History

| Location | Page |
| - | - |
| 8/04-Data Sheet Changed from REV. C to REV. D. |  |
| Edits to FEATURES . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . 1 |
| Changes to PIN CONFIGURATION . . . . . . . . . . . . | . . . . 1 |
| Changes to ORDERING GUIDE . . . . . . . . . . . . . . . | . . . . 1 |
| Changes to ABSOLUTE MAXIMUM RATINGS . . | . . . . 2 |
| Changes to PACKAGE TYPE . . . . . . . . . . . . . . . . . | . . . . 2 |
| Changes to ELECTRICAL CHARACTERISTICS . | . . . . 2 |
| Delected PACKAGE TYPE . . . . . . . . . . . . . . . . . . . | . . . . 7 |

## OUTLINE DIMENSIONS

## 8-Lead Ceramic Dual In-Line Package [CERDIP] (Q-8) Z-Suffix

## 8-Lead Standard Small Outline Package [SOIC] (R-8) S-Suffix

Dimensions shown in inches and (millimeters)

CONTROLLING DIMENSIONS ARE IN INCHES; MILLIMETER DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN

<!-- image -->

Dimensions shown in millimeters and (inches)

<!-- image -->

PLANE

CONTROLLING DIMENSIONS ARE IN MILLIMETERS; INCH DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF MILLIMETER EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN COMPLIANT TO JEDEC STANDARDS MS-012AA

## 8-Lead Plastic Dual In-Line Package [PDIP] (N-8) P-Suffix

Dimensions shown in inches and (millimeters)

<!-- image -->

CONTROLLING DIMENSIONS ARE IN INCHES; MILLIMETER DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN COMPLIANT TO JEDEC STANDARDS MO-095AA