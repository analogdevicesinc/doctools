<!-- lastmod 2018-03-19 -->
<!-- image -->

April 1990

## Questions and Answers on the SPlCE Macromodel Library

Walt Jung

## INTRODUCTION

Thisdocumentisprovidedtoanswersomeofthepotential questionsraisedabout theLinear TechnologySPICE macromodellibrary.Itassumesthatyouhaveadiskette copyofthelibrary already,andwantsomebackground andloradditional information.Those needing a copyof the currentSPiCEmacromodeldiskettemayobtainoneby calling(800)637-5545.Themacromodel libraryisavailable onIBMPCformat (high density)diskettes,ineither5.25 or3.5"styles.lf youshould have a question not answered by this text,you may call LTC applications at (408) 4321900.FormoregeneralSPiCEquestions,referencesare provided.

## GETTINGSTARTED

Question(1):WhathardwareandsoftwaredoIneed toget theLTCSPICEmodelpackageupandrunning?

Answer（1):Obviously,youfirstneed an IBMPC compatible computerwith a high density drive,either5.25"or3.5" Beyondthat,youwillneedonlyaminimalamountofRAM (512kormore).WiththisSPlCEmacromodeldiskette,we havenot justgivenyou a model library,wehavealsofurnished aworking demo copyofPSpiceTMfromMicroSim righton the diskettewithourmodelsoftware.Torun this democopyof PSpice,thereare nominimum CPU speed， display orprinterrequirements.Unlike theproductionversion,thisspecialversionofPSpicedoesnotrequireaco processortorun,soyoucansee themodelsatwork almostimmediately,withnoconfigurationorfileediting necessary.

ThedemoPSpiceversionwillrunuptotwomodelsat once.Tosee it operate,allyouneed to do is slide the disketteintoyourcomputer,logontotheA:drive,andtype in:"DEMOLTC&lt;Enter&gt;".Therestisallautomatic!

<!-- image -->

Question(2):Thatsoundsabittooeasy.Isn't theresome configurationnecessarytorunSPiCE?Also,isthere some "on diskette"help available?

Answer(2):Tominimize the configuration necessary for PSpice,thegraphics displayProbeTMcomespre-configured fora"text"styleofscreendisplay,onewhichwill display aplotonanymonitor.Onceyougetyourfeetwet,youwill want to edit theProbe configuration file,"PROBE.DEV"to better matchyour equipment (thisfile isin the SPICE directory).

Yes,there are two help files on the diskette.One， "README.COM"is in therootdirectory,andit lists the specificLTC device types modeled.Touse it type "README&lt;Enter&gt;",then just follow the on screen prompts.The informationcanalsobeprintedout,if de sired.Thesecondhelputilityis"README2.COM",andit isintheSPiCEdirectory.Ithasinformation onPSpiceand Probeingeneral,andthisdemoversioninparticular.From theSPICEdirectory,type"README2&lt;Enter&gt;"touseit, andfollowtheprompts.Notethatthishelpfilehasthe detailedinfoneededtocustomize"PROBE.DEV",with an ASClleditor.Werecommendprintingouttheinformation inbothofthesehelputilitiesforfuturereference.

Question(3):WherecanIgetmoreinformationonPSpice andProbe?

Answer(3):The twohelputilitiesmentionedwill serveyou here,orwrite or call MicroSim（mentioning this demo diskette) at:

MicroSimCorporation 20Fairbanks,Irvine,CA92718 (714) 770-3022

Question(4):Will the devices in this LTCmacromodel libraryrunonanyversionofSPiCE?Aretheycopyprotected orencrypted?

Answer (4):Youcanuse theLTCmodelswithotherversionsofSPICE,eitheronaPCoranothercomputersys tem.AlloftheLTCSPICEmodelfilesarefurnished inan ASCllfileformat,whichareactuallyusableonanytypeof computer;aPC,aworkstationand/ormainframes.lfyou don't intend final useforthemonaPC,they canbe trans ferredfromthePCenvironmenttoadissimilarsystemvia modem,using an error checking protocol （such as Xmodem or Kermit).

Aswasnoted,themodelsareinAsCllform,and arede signed tobeBerkeley SPICE2G.6compatible(generic SPICE).They were infact developed and debugged using PSpice,butothervendors'PCbasedSPICEimplementa tionscanbeusedwiththem,andtheywill alsoworkon workstations and largemainframes(oncetransferred).So, whilewecanrecommendPSpiceashighlyuseful,the genericnatureof ourmodelsallowstheiruseonvirtually any2G.6compatiblehost.

Since themodelsareASCllfiles,theyareeasilycopied and we encourage use on diversesystems.Model encryption,in ouropinion,is counter-productiveto ourgoalsof widespreadLTCmodeluse.Infact,itcouldbesaidthatit is contrary toa"universalSPICE2G.6ASCllfileformat.

## MODELCOVERAGE

Question(5):Howmanyof theLTClineardevicesarenow includedintheSPiCEmacromodel library,andwhatde vicetypesarecovered?

Answer(5):Right now,most of theLTC operational amplifiermodelsarealreadycontainedinthelibrary.Thiscollectionof40-oddpartnumbers includesNPNandPNP bipolarandJFETinputamplifiertypes.Thereis alsoanin strumentationamplifier,anditishopedthatmoreamplifierswillsoonfollow.Otherlineardevices(comparators, A/Ds,references,regulators)arenotmodeledasyet.

## MODELSUPPORT

Question (6): If your models are infact ASCll files,that meanstheyareeasilyeditedandchanged.Does this meanthatI cantweak"amodeltosuitmyownspecific needs?

Answer(6):Yousurecaneditthe models,butyou'dbetter understandall theimplicationsofitbefore doingso！ Modifyingamodelbydefinitionmakesitsomethingother thanwhatitwaswhenreleased.Pleasenotethat LTCwill onlysupportmodelsintheirreleasedform,andatourdiscretion.Doesthisthenmean thatyouwon'teverbe ableto make useful model changes?Notreally,ifyou just use commonsense,andkeepanoriginalreferencecopyof the model,in"asreceived"form.Commonsensemeans that you don't change 10 model parameters, then call us up and askwhy"our"model doesn'tfly.LTC（orany other IC vendor)won't stepintosuchaPandora'sbox!

Question(7):WhatifIreallydohaveaproblemwiththe models?WilllbeabletogethelpfromLTC?

Answer(7):Problemsusing SPICEmodels will generally fallintooneof threetypes:1)Problemswiththeuser's systemwhicharehardwareand/orsoftwarerelated,2) Problemsof application,thatisacircuitapplicationwhich presentssomegeneral modeling difficulty.Or,insome circumstance,3)Arealproblemwith the model itself.ObviouslyLTCcannotberesponsibleforthecorrectoperation ofyourcomputersystem andapplicationofyoursoftware, sowewill notbecomeinvolvedwithcase 1).Case3),problemswhichcanbedirectly attributedtoanLTCmodel will beservicedatthediscretionof LTC.

Case2)isthemostdifficultofall,sinceitcanactuallybe open-ended,withnopractical solution.Forexample,you mayneed to simulate a circuit using an LTCmodel,but someothercrucialpart isnot modeled,say something fromanothervendor.Whilewecansympathizewith this dilemma,wecouldnot logicallybeexpectedtohelpde velopsuchamodel.Duetotimeandmanpowerrealities, wemaynotevenbeabletohelpdevelopanewmodel for oneof our ownparts(onshort notice）.More on thisand relatedareasisansweredinthenexttwoquestions.

<!-- image -->

Question(8):Are these modelsguaranteed torun?

Answer(8):Users should bear in mind that software modelsareattheirverybestjustapproximationsofthereal thing,that is they amount to clever apings of actual ICs. LTC does guarantee(and fully supports)itsICdevices,the onesyouplugintodogenuineworkonyourPCboards.By wayofcontrast,modelsaresoftwaresupportitemsand aresuppliedonan"as is"basis.Withregard to theiruse andperformance,theyshouldneverbeconfusedwiththe performanceofthereal item.Thinkabout thisasin the contextofwhatgetsshippedoutyourdoorasproduct thatisreal,andmeasuredperformanceresultsonitvalidatesyourequipmentguarantees.Modelresultswill likely meanlittleornothingtoyourcustomers,sincethey are muchlesstangible toyourproduct.

Question (9):What if a model functions,but it simply doesn'trevealeverythingIwantitto?

Answer(9):It is entirely possible thatagiven model may fallshortofspecificexpectations,especiallyiftheytend towards theunrealisticortheimpractical.Wedon'tget paranoidwhenarealopamphasfinitegainasopposed to infinite,we consider theimplications in context andpro ceedfromthere.Itissimplyimpractical(atleastatthis pointinmodelingevolution)tomakeamacromodelemulatea device'sspecswith100%fidelityinallregards,and stillremain compact,fast running,and free of conver gence problems.

Whatwehavedoneindeveloping thesemodelsistotake intoaccountall thoseperformance/specareaswesawas mostimportant,and thenpayserious attentiontothemin themodels.Granted,thisis ajudgement call on ourpart, butwehope itis areasonable one.This doesnotrule out specialcases,whereamodel maybeoptimizedtosatisfy agivensetofcustomerrequirements,and LTCwill respond totheseastheyarise.And,wewill welcomeinputs onfuturemodels!

<!-- image -->

## PARAMETERSMODELED

Question(1o):OKthen,whatarethespecificperformance areasandspecificationswhichthesemodelsdocover?

Answer（10):The LTC op amp macromodels simulate a numberof performance areas and specs,as noted in Table1.Wehavechosentypicalparametersfrom thede vice datasheetingeneratingthesemodels,androomtem perature operation.

Table1.

| SPECIFICATION | MODELED? | MODELINGACCURACY |
| - | - | - |
| Vos Ig/los Gain-bandwidth Phase margin SR AV(dc) CMRR PSRR VsAT(+and-) Isc RouT en in | Yes Yes Yes Yes Yes Yes Yes No Yes Yes Yes Yes No' No' | High High Medium Medium Medium High High NA High High High High NA NA |

Inaddition,there are functionalareasofperformance wheremodelingattentionshouldbedirectedforrealistic behavior.Forexample,ifanopampisdesignedasasin gle-supply device,then theinput/output rangesof the model should includetheV-rail(ground),withgood acthemodel shouldreflectthis,andclampatthesame level. If the amplifierispole-zerocompensated,itstransientre sponsewill notresembleaclassicsinglepoleplusparasiticrolloff,and the model should address this.Table2 summarizestheLTCmodel characteristicsinthesefunctionalregards.

Table 2.

| CHARACTERISTIC | MODELED? | MODELINGACCURACY |
| - | - | - |
| Multiplepolelzero Single supplyop. Common-modeclamps Differentialclamps | Yes Yes Yes Yes | Medium High Medium Medium |

## MODELTOPOLOGY

Question (11):Sometimes it appears that the terms "model"and"macromodel"are being used interchange ably.Isthereadifference,andwhatdefinesamacromodel?

Answer（11):"Model"is a general term,and a"macro modelis a specificmodel form,one whichismorecompact andefficient.Tobehistoricallyprecise,theopamp macromodelwasdevisedbyBoyleoriginally,andhas beenused since then.Anopampmacromodeldiffersfrom a full"devicelevel"model in thatkeypartsof the circuit aredefinedbytheuseofsyntheticSPICEelements,thatis controlled current/voltage sources,etc.,alongwith passivecircuitelementssuchasRsandCs,andaminimum number of(simplified) semiconductors.By reducing the numberofsemiconductorjunctionstoaminimum,an op ampmacromodelcanachievesimulationtimes5to10 timesfasterthanadevicelevel model,andsoeasilyallow multipleamplifiersimulationsforlargesystems.

Question （12):This sounds like an area of tradeoff! Certainly amacromodel using synthesizedelements cannotperformlikearealdevicelevelmodel,canit？

Answer(12):Formany aspects of performance,one cannot tell that macromodelinghasbeen used.Foranyperformance aspectwith simulationspeedasa criterion,a macromodelapproachwillalmostalwaysbefaster,and withreasonable fidelity，when properly executed.A qualifyingnotehere...comparatively speaking,wewill rule outaSPICE"idealop ampmodel,whichcanbebuilt withoneorafewcontrolledsources.Wefeel thisistoofar removedfromarealICopamp,asitwillbedevoidofreal biascurrents,offsetvoltages,slewrates,et.

The most useful macromodelapproachisonewhich carefullybalancesthemutualgoalsofreasonablefidelity totherealpart,alongwitharealisticsimulationtime,and finallytheoverallvigororrobustnessofthemodel.The importanceofthefirsttwoofthesepointscannotbe overemphasizedinconsideringtheevolutionofopamp macromodeling.Asacaseinpoint,itisnotawidelyuseful

Note 1:Boyle,G.R., Cohn,B.M. Pederson,D.O., Solomon,J.E.

"Macromodelingof IntegratedCircuit OperationalAmplifiers,IEEEJournalof Solid-StateCircuits,Vol.SC-9,#6,December 1974.

thingtoimprovesay，thefidelityofanopamp'stransient responsewithacomplexmodelwhichdepartsfromthe simplicityandspeedadvantagesofamorebasicmodel.ln theextreme,onemightfindaboard'sworthof"moresophisticated"opampmodelswhichtakes allnighttorun simulationsrworstyet,won'trunatall

Question(13):What is meant by"won't run at all?" Is that related tothereportedconvergenceproblemsofSPiCE?

Answer(13):Yes,therearemacromodel typeswhichhave beenpublishedwhichhaveproblemswithSPiCEconvergenceforcertaintypesofsimulations.Intheextreme case,asolutioncannotbefound andthesimulatorjust quits,reporting anerror."Tweaking"of the simulatorde faultsmaybenecessary to make it run,and then slowly. Try a unity-gainfollowersmall signal transient analysisto separatethemacromodelwheat-from-chaff,andtosee whata"robust"macromodel implies.

To ourminds,it is simplynot enough that amodelyield goodfidelitywiththeelectricalresults,itshouldalsodo sowithreasonablespeed andnotbeoverlysensitiveto system memory，applied signal,biasing,and/or supply voltages.So,wehavepurposelyincludedatransienttest for theLT1007（oneofourmorecomplexmodels)inour demotoillustratethispoint.Wewillbeinterestedtolearn of comparative tests,using othermodels(seeAppendix).

## THEBOYLEMODELANDLTCIMPROVEMENTS

Question（14):We take it then,thatyourLTCmodels are based ontheBoylemacromodel.Isit true thatthismodel cannothandledifferingtransistortypes,andthat it has otherseriousdeficiencies?

Answer(14):Yes,theLTCmacromodelsareinfactderived from thebasicBoylemodel.Weshouldhastenatthis pointtonotethatthismodelisapparentlylittleunderstoodintermsofrealversusperceivedlimits!Infact, manyBoylederivedmodels(andweincludeLTC'shere) arerelatedtopologically,buthavebeenenhanced inmany different and significantways.Perhaps a fitting analogy is that allpresent day carsusing internal combustion enginesareinasenserelatedtoHenryFord'sModelT.This isofcourseintentionallydramatizedtomakethefollowingpoint:Mostof uswill havenotrouble atallappreciatingthata basicdesignconceptcanbeusefullyenhanced in many aspects,while still retaining a fundamental lineage.

<!-- image -->

Yes,the original Boyle model used NPN bipolar input stage transistors,in the context ofa741.Butreplacing themwithPNPtypessimplychanges theconnections,not thebasicdesignequations.FETtransistorswereadded to theBoylemodelin1979,inthepaperbyKrajewskaand Holmes,inbothJFETandMOSFETform.Anyone implyingthataBoyle-basedmodelcan'thandleavarietyoftransistortypesis confused as tohistory!

Question(15):ButtheBoylemodel cannothandlemultiple polesandzeros,andisthereforenotsuitedforaccurate transient response simulations.Some companies have discarded that approachlong ago.Howcanyou guys still beusingit,with allthoseproblems?

Answer(15):TheLTCmacromodelswere developedwith an attitudethattransientresponsefidelity,whileimportant， should notnecessarilybe achievedat theexpense of many otherequallycriticalperformanceareas.Accordingly,LTC macromodelsuseextensionstotheoverallBoyletopology foradditionalpoles andzeros,as opposed todiscarding it outright.Thistechniqueallowsadditionalcontrolover phaseresponse,whilestillretainingrelativesimplicity.The LT1007demoexamplecitedusesthisformofcompensation,and theresultscanbeseenin thedemoexample(see Appendix).This approach doeshavethevirtueof still retainingitheoverallformof theBoyletopology.Whileitmaybe possibletomoreaccuratelysimulateanOP-27,forexample withupto10pole-zeropairnetworks,alegitimatequestion arises:lsitworththesubstantialoverheadofthemany additional active stages,for each and every simulation, howevertrivial?EveryelementaddedtoaSPlCEmacromodelextractssomepenaltyintermsofspeed，memory required,oroverallmodelvigor.Carriedtotheextreme,sig nificantlymore complexmodelsmay evenprecludemultipleamplifiersimulations,defeatingtheverypurposeof macromodeling.

Note2:Krajewska,G., Holmes,F.E.

<!-- image -->

Question(16):Thelast statement seems tobe a contradic tion,as you have added additional networks,diode clamps,andentirecircuitsectionstomodel theunique in ternal featuresofyourop amps.lf youquestion others ad ding additional stages,howthencanyou justifyit?

Answer(16):Theanswer liesinexactly howonegoes aboutit!Wecertainlydorecognizethepotentialpenalties theseaddedfeaturescanrepresentto userswho simply maynotcareaboutaparticulardetailwhichtheymaybe simulating.So,wehave generally implemented them in wayswhichallowthemtobeeasilydisconnected.For example,thediodeclampsattheinputsoftheLT1078 seriescanbedisconnectedif theygetintheway,ascan the differential clampsfortheLT1007(andothers).Inother words,wehaven'tlockedanyoneawayfromstripping the model bare,sotospeak,should theysowish.Inmostin stances,a"*incolumn one of a line is all that isneeded todeactivateit.

Question(17):The Boyle model usesa groundnode internally,node zero(node O).Isn't it true that this creates simulation errorsforpowersupply and load currents?

Answer(17):The model weuse doeshaveanodezero internally，which happenstobe thedefault common (ground,ornodeO)forSPICEcircuitsingeneral.Theoutput signalcurrentofourmodelsthereforeflows through thiscommonnode,andto/fromthecommonnodeofthe overall circuitinwhichitisused.Usuallythisisacommon ground between source(s)and the load(s).

Inour models(and most otherswhichoperate similarly) theactualmodeloutputcurrentcomesfromcontrolled sources,which arereferred toground (node O),inside the model.Toanextent,thisnodevoltagecanbesomewhat arbitrary;thatis,itispossibleforittobereferredtoother points,andthemodelwill still operatenormally.Forexam ple, thenode O"in single-supply op amps such as the LT1078seriesgetstiedtoV-in themain circuit,when the device is used ina single-supply mode (since the V-pin, #4 is tied to ground).All still works OKin this fashion.lf theverysamemodelisusedwithdualsupplies,obviously "nodeO"getsreferredtoalevelwhichisintermediatebe tween the two supplylevels,such as+15Vand-15V.

Abetterunderstandingofhowthisoperatescanbe realizedifitisappreciatedthattheSPiCEcontrolled sourcesdoindeedhavetwo terminal floatingoutputs, whichcanbereferredtovariouslevels.Thus,theopamp's output(load)currentcanactuallybedifferent from the powersupplyrailcurrent,forthecasewheretheinternal common node (node O) is not tied to a supply rail.

Isallof thisarealproblem?ltactuallybecomesmoreone of bookkeeping,oradding up all the currentsproperly.We hopeitisthennotagreatone,sincethetotalcurrentdrain willstillbethatintheload,plusthestaticdrainof theop ampitself.Wehavetaken thestepof makingall themod elsreflectaninternalDCpowersupplycurrentwhichis thatvaluetypicaltotheiroperation(thereal LT1007draws 2.7mA,therefore lee+lp totals 2.7mA in themodel).

## SOMEGENERALSPICEQUESTIONS

Question(18):All of thisseemstobeimplying thatSPiCE simulationscanbequiteburdensome,intermsof getting upandrunningtoapointofrealizing usefulresults.What can be said about this aspect to someone just getting startedwithmodeling?

Answer(18):SPiCEsimulationis unquestionably very in volved,anditisalsoquitedemandingofanalogcircuit skills alongwithgeneral computerproficiency.It isjust as demandingof thecomputerhardwareaswell.Whileyou don't need tobe aprogrammer touseSPICEefficiently, welldevelopedcomputerskillsdefinitelydohelp.Moreim portant tooverall effectivenesshoweverisastrong design cuitdesign.

This should seem obvious,since SPICE is an analog simulator.But,itisbeingstressed here tomakethepoint thatsomeoneproficientinanalogdesignwill likelyproducequalitySPICEresultsmuchfaster thanone equally proficient indigital design,withbothstartingfromzero. Why?BecauseSPICEhasitsquirks,whichmustbedealt with touseit most effectively.By andlarge,there areoftenanalogsbetweenSPiCEsoftwareproblemsandlinear circuitproblems.Thus,ithelpsindealingwiththesetypes ofproblems tobecomfortablein"thinkinganalog."Analogdesignersalsotendtobewell-developedintermsof patience,andSPiCEifnothing elsewillbeachallengeto one'spatience!

Thesegeneralizationsaside,SPICEwill definitelybemost demandingofhardware,asthebiggerandfaster the computer, the more quickly you get your results. The PSpicedemosuppliedwiththismacromodel libraryis quiteexceptional intermsofwhatitdoes,butthisdoes not changethe fact that thefullversion counterpart is more demanding on the hardware.In the SPICEworld, hardwaredollarsforRAM,coprocessors,andfasterPUs buy overall speedandcomplexcircuitcapability.

Question(19):OK,assuming that these general requirementscanbemet,whatotherpotential bottlenecksliein thepathof mytriptowardsSPiCEbliss?

Answer(19):Given adequateresources in terms of manpowerandcomputerhardware/software,thenextfundamentalobstacleisthe availability andqualityofmodels. Onecertainlywouldn'twanttobuildupabreadboardcircuitfacedwiththenecessitytomakeall theopampsup fromscratch,butthatiswhereyou'dstandforaSPICE simulation without adequate models.Even assumingyou hadthetimeandmanpowerresourcestomakeyourown models,thereistheveryrealquestionof theirtechnical sufficiency.

Now, this actually brings us full circle,with the IC manufacturersuch as LTC entering thepictureas a supplierof opampmodels for theircatalog of devices.With this circumstanceyu,aanuser,arentheverybestositin to do useful simulations,since it is in the ICmanufacturers interest tosupplyyouwithmodels thatreasonablyreflectactualdeviceperformance.Thisestablishesyour confidence in the devices as well as speeding your design towardscompletion,with a minimumofhasslewith models.

Ofcourse,thisdoesnotmake themodelingproblemgo completelyaway，itonlylessensitappreciably，with regard to LTCas one vendor.You still needmodelsfor all parts ofyour circuit,beyond the opamps.Thiswill very likelycontinuetobeaseriouschallengeinthemonths andyears ahead,asmoreandmorevendorsbecomeac tivewithmodelingsupport of theirdevices.

<!-- image -->

Question(20):Thebottomlineseems tobethattheSPICE userintoday'sdesignworldhastheirworkreallycutout forthem.Whatlevelofconfidencecanbeexpectedwith SPICEopampsimulations,giventypical designsandyour models?

Answer(20):SPiCEsimulationresultscan andwill vary in fidelitywithregardtoarealliveopamp,dependentupon the typeofcircuit inuse.Generallyspeaking,DCandlow frequencyACresults aregood to excellent,and themod elsdoanicejobwithbiascurrents,offsetvoltages,and most input relatedparameters.By contrast,noise is not modeledwell atall withtheenhancedBoyletopologywe employ,butwedoprovideausefuloptionhere,intheform of the alternativesoftware,AlanRich'sprogramNOlsE3 (available asnoted).

ThehighfrequencyresponseofLTCwidebandopamps suchastheLT1007andOP-27ismodeledwithmultiple polesandzeros,whichyieldsareasonableapproximation to the real device's transientresponse(see demo).It is worthwhilenotingthattheprecisepulsefidelityofasinglegivensampleofawidebandamplifier isinrealitya "moving-target."This is because device-to-device productionvariationscanbeofthesamedegreeastheerrorsin theircurrentmodeling!Therefore,there issome question as tojustwhatbenefita moreprecisehigh frequency modelwouldprovide.

Theparticularperformance areaoftransientresponsehas been andwill continue tobeone ofchallenge in termsof better models(withoutpitfalls).lt is alsolikely tocontinue asoneofcontroversy,intermsofthebestoverallsolution to thetechnical challenge.

Note 3:Rich A.

"NoiseCalculation in OpAmp Circuits,LTCDesign Note#15,September,1988.（Program availableon diskette,call(800)637-5545).

<!-- image -->

Outputstageperformanceof theLTCmodelsisgoodto excellent,withaccuratecurrentandvoltagelimits,and good simulation of the small signal characteristics,particularlythe singlesupply devicesneartherails.

All-in-all,wefeel that thismodel collectionisaquiteuseful addition to the analog designer'sbag of tricks.Like the SPICEprogramitself,the models arenopanacea,and theyneedtobeusedcarefullyandwisely.Youwill very likelyencountermanycrossroadswithSPiCEmodels,and oftenbetemptedtodecidebetweenthelabresultsanda SPICEsimulation...whichone tobelieve?Ouradvice hereistonotaccepteitherwithoutfirstcarefully checking,butdobeinclinedtoleantowardsthelabperformanceoftherealdevice,particularlyif itpasses allthe conventionalanalogbenchtests...Remember,that is realbydefault,whileSPiCEisamimicbydefault！

WehopethattheLTCmodelsserveyouwell,andwelcome yourfeedbackonthem.

## SOMEGENERALSPICEREFERENCES

1.Nagel L.W.,“Simulation Program with Integrated Pederson,D.O.Circuit Emphasis (SPICE),University CA @Berkeley,ERL-M382,1973.

- 2.Nagel,L.W.

“SPICE2:A ComputerProgram toSimu late SemiconductorCircuits,University CA@Berkeley,ERL-M520,1975.

3.Cohen,E.

"ProgramReference forSPICE2,"Univer- sityCA@Berkeley,ERL-M592,1976

## Availablefrom:

EECS/ERLIndustrialSupportOffice 497CoryHall,UniversityCA@Berkeley Berkeley,CA94720

## APPENDIX

## The LT1007OpAmpMacromodel TransientTest Demonstration

03/02/90→EvaluationPSpice（LT3.06)★★08:41:27

LTCLT1007VOLTAGEFOLLOWERDEMO:OUTPUT=V(55)

(editedforclarity/brevity;commentsitalicized)

| MATRIXSOLUTION | 6.09 |  |
| - | - | - |
| MATRIXLOAD | 8.74 |  |
| READIN | 2.48 |  |
| SETUP | 0.05 |  |
| DCSWEEP | 0.00 | 0 |
| BIASPOINT | 1.98 | 32 |
| ACandNOISE | 0.00 | 0 |
| TRANSIENTANALYSIS | 22.41 | 455 |
| OUTPUT | 0.22 |  |
| TOTALJOBTIME | 26.53 |  |

Shownaboveare(edited)portionsofanactualoutputfile "DEMO.OUT,"asrunfromfilesonareleasedLTCSPICE macromodeldiskette.Thetestisasmallsignal,voltage followertransienttest.Thecomputerusedisa16megahertz386w/387mathcoprocessor,andthetimesshownin theleftcolumnreflectoperationfromaRAMdisc.Actual runningtimesforothersituationswillvary.Weinvite relativecomparisonsusingothermodelsforthissame son model).

ShownbelowistheLT1007testwaveformsimulatedin thistransientanalysis,asseenonthescreen.

<!-- image -->

V(55)

"PSpice"and"Probe"aretrademarks of MicroSimCorporation

<!-- image -->

TECHNOLOGY