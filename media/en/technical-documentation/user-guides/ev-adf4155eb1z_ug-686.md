<!-- lastmod 2015-01-26 -->
<!-- image -->

## EV-ADF4155EB1ZUser Guide UG-686

One Technology Way·P.0.Box 9106·Norwood, MA 02062-9106, U.S.A.·Tel:781.329.4700·Fax:781.461.3113· www.analog.com

## Evaluation Board for the ADF4155 PLL Frequency Synthesizer

## FEATURES

Self-contained board, including ADF4155 synthesizer, differential 122.88 MHz temperature controlled crystal oscillator(TcxO), voltage controlled oscillator (VcO) 5.725 GHzto 5.875 GHz, loop filter, USB interface, and voltage regulators

Designed fora 61.44 MHz phase frequency detector (PFD) (  n    nb loop bandwidth

Accompanyingsoftware allowscompletecontrolof synthesizer functions from a PC Externally powered by 5.5V

## EVALUATIONKITCONTENTS

EV-ADF4155EB1Zboard

CDwithevaluationsoftware USBcable

## REQUIREDADDITIONALEQUIPMENT

Windows-based PCwith USB port for evaluation software Power supply (5.5 V) Spectrum analyzer 50Q terminators

## DOCUMENTSNEEDED

ADF4155datasheet EV-ADF4155EB1Zuserguide

UG-476 user guide

## REQUIREDSOFTWARE

Analog Devices ADF4155 software, Version 1.0.0 or higher (included on the CD in the evaluation board kit or availablefordownloadatwww.analog.com)

## GENERALDESCRIPTION

The EV-ADF4155EB1Zboard evaluates the performance of the ADF4155 frequency synthesizer for phase-locked loops (PLLs). A photograph of the evaluation board is shown in Figure 1. The evaluation board contains the ADF4155 synthesizer, the loop filter, a VCO, a differential 122.88 MHz reference TCXO, a USB interface, power supply connectors, and SMA connectors. A USB cable is included to connect the board to a PC USB port.

In addition, the evaluationkit contains Windows-based software to allow easy programming of the synthesizer.

## EVALUATIONBOARDPHOTOGRAPH

Figure1.EV-ADF4155EB1Z

<!-- image -->

## UG-686

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Evaluation Kit Contents................................................................... 1 |
| Required Additional Equipment .................................................... 1 |
| Documents Needed.......................................................................... 1 |
| Required Software ............................................................................ 1 |
| General Description......................................................................... 1 |
| Evaluation Board Photograph......................................................... 1 |
| Revision History ............................................................................... 2 |
| Getting Started.................................................................................. 3 |
| Software Instalation Procedures................................................. 3 |
| Evaluation Board Setup Procedures........................................... 3 |

## REVISION HISTORY

6/14-Revision 0: Initial Version

| Evaluation Board Hardware.............................................................4 |
| - |
| Power Supplies...............................................................................4 |
| Local Oscillator..............................................................................4 |
| Output Signals ...............................................................................4 |
| Default Operation Settings ..........................................................4 |
| Evaluation Board Software...............................................................5 |
| Main Controls................................................................................5 |
| Evaluation and Test ...........................................................................6 |
| Evaluation Board Schematics and Artwork...................................8 |
| Bill of Materials............................................................................... 13 |
| Related Links................................................................................... 17 |

## GETTINGSTARTED SOFTWAREINSTALATIONPROCEDURES

To install the software, see the UG-476 user guide. The CD in the evaluation board kit contains the control software for the EV-ADF4155EB1Z.

## EVALUATIONBOARDSETUPPROCEDURES

To run the software,

- Click the ADF4155 file on the desktop or from the Start menu.
- On theSelect Device and Connection tab,choose ADF4155 and USB board (green), and then click Connect (see Figure 2).

Figure2.SoftwareFrontPanelDisplay—SelectDeviceand Connection

<!-- image -->

UG-68 UG-686

- Confirm that Analog Devices RFG.L Eval Board connected is displayed at the bottom left of the windov Note that when connecting the board; allow 5 sec to 10 for the status label to change. Confirm that Analog Devices RFG.L Eval Board connected is displayed at the bottom left of the window. Note that when connecting the board; allow 5 sec to 10 sec for the status label to change.
- Under the File menu, the current settings can be saved and loaded from a text file. Under the File menu, the current settings can be saved to andloadedfrom atextfile.

12276-002

## EVALUATIONBOARDHARDWARE

The EV-ADF4155EB1Z schematics are shown in Figure 7, Figure 8, Figure 9, and Figure 10. The silkscreen for the evaluation board is shown in Figure 11 and Figure 12.

## POWERSUPPLIES

The board is powered by a 5.5 V power supply connected to the red and black banana connectors. Connect the red connector to a 5.5 V power supply and the black connector to ground.

The power supply circuit uses the ADP151AUJZ-3.3 low noise, low dropout (LDO) linear regulators to provide the required 3.3 V supplies. The low noise, ADP7104ACPZ-5.0-R7 regulators provide the required 5 V supplies.

The USB host powers the USB section of the evaluation board (see the area bounded by the gold box in Figure 1).

## LOCALOSCILLATOR

The 122.88 MHz TXCO provides the on chip differential reference frequency.

An external differential reference signal can be connected between REFIN+ and REFIN- edge mount connectors. Configure the board by removing R1, R62, R63, and inserting 0 Ω links in place of R2 and R68. To assure 50 Ω input impedance, populate R3 and R67 with 50 Ω resistors.

To use a single-ended TCXO, configure the board by replacing Y1, with Y1(ALT), remove R62, R63, C11 and insert 0 Ω links for R3 and R78.

A single-ended external signal generator can be connected to REFIN+ edge-mounted SMA connector. Configure the board by removing R1, R62, R63 and insert 0 Ω links in places of R3 and R68. To adjust impedance matching of the evaluation board to the external reference source, R67 can be populated witha50Qresistor.

## OUTPUTSIGNALS

The VCO output is available at the edge-mount SMA connector,VCO\_1/O. The ADF4155 differential RFour+ and RFouT- pins are available at the RFOUT+ and RFOUT- edge mountSMA connectors.

## DEFAULTOPERATIONSETTINGS

board. This board is shipped with the ADF4155 synthesizer, a differential 122.88 MHz reference TCXO, a fourth-order 80 kHz loop filter (Icp = 0.9 mA), and a VCO with a 5725 MHz to 5875 MHz frequency range.

## EVALUATIONBOARDSOFTWARE IALOAITONDUARDSOTTWARE

ThecontrolsoftwarefortheEVAL-ADF4151EB1Zaccompanies the board on the CDincluded in the evaluationkit. Toinstall the software, see the UG-476 user guide. ne control software for the EVAL-ADF4151EB1Z accompanies e board on the CD included in the evaluation kit. To install e software, see the UG-476 user guide.

## MAINCONTROLS AINCONTROLS

The Main Controls tab selects the RF and user configurable register settings. Consult the register description of the ADF4155datasheetfordetails. ne Main Controls tab selects the RF and user configurable gister settings. Consult the register description of the OF4155 data sheet for details.

In the RF Settings area, the VCO RF Frequency should equal the VCO frequency. The reference frequency should be the same as the applied reference signal. The PFD frequency is calculated from the reference frequency, the R-counter, the reference doubler, and the reference-divide-by-2. Ensure that the value in the PFD Frequency box matches the value specified in the loop filter design.

In the Register 4 area, program the Charge pump current to the value for which the loop filter was designed.

Figure3.SoftwareFrontPanelDisplay—MainControls

<!-- image -->

## EVALUATIONANDTEST

To evaluate and test the performance of the ADF4155, use the following procedure:

- Install the ADF4155 software (see the UG-476 user guide).
- Connect the EV-ADF4155EB1Zboard to thePC.
- Follow the hardware driver installation procedure (Windows XP only).
4. Connect 50 Ω terminators to RFOUT+ and RFOUT-.
- Connect the power supply to the banana connectors (5.5 V).
- Run the ADF4155 software.
- Select USB board (green) and ADF4155 in the Select Device and Connection tab of the software front panel display window.
8. Click the Main Controls tab. Click Write All Registers
- Connect thespectrum analyzer to theSMAconnector VCO\_I/O. Refer to Figure 6 for a typical evaluation setup.
- for a VCO frequency of 5.8 GHz.
- VCOour = 5800 MHz.
- RFouT+, RFour+/RFour-= 2900 MHz. To configure the EV-ADF4155EB1Z for this plot, use the following steps:
-  Set the output divider in theRF settings to 2.
-  Enable the RF output in Register 6.
-  Remove the 50 Ω terminators from SMA RFOUT+ and connecttoSMAVCO\_I/O.

<!-- image -->

Figure4.Fractional-N PhaseNoiseandSpurPerformance, VCO\_I/O,VCOoUT=5 5800MHz

<!-- image -->

Figure5.RFouT+PhaseNoise,RFDivider=TwoEnabled,Fractional-N， RFoUT+/RFoUT-=2900MHz,

<!-- image -->

(IntegerBoundarySpurat12.32MHzandtheSecondHarmonicInteger BoundarySpur26.64MHzVisible)

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 7. Evaluation Board Schematic (Page 1)

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## BILL OF MATERIALS

Table 1.

| Reference Designator | Value | Part Descri Part Description | Manufacturer/PartNumber |
| - | - | - | - |
| 3V3_USB |  | Red testpoir Red testpoint | Vero20-313137 |
| 5V_USB |  | Red testpoir Red testpoint | Ver020-313137 |
| AGND |  | Blacktestpo Blacktestpoint | Vero20-2137 |
| C1 | 0.1 μF 0.1 μF | C040216V, C040216V,X7Rceramiccapacitor | KemetC0402C104K4RAC |
| C2 | 10 pF 10 pF | C040250V C040250VNP0ceramiccapacitor | AVX04025U100GAT2A |
| C3 | 10 pF 10 pF | C040250V C040250VNP0ceramiccapacitor | AVX04025U100GAT2A |
| C4 | 0.1 μF 0.1 μF | C0402 16 V, C040216V,X7Rceramiccapacitor | KemetC0402C104K4RAC |
| C5 | 1 μF 1 μF | Capacitor,0 Capacitor,06031μF10VX5R | MurataGRM188R61A105KA61D |
| C6 | 100pF 100 pF | C040250V C040250VCOGceramiccapacitor | MurataGRM1555C1H101JD01D |
| C7 | 1 μF 1 μF | Capacitor,0 Capacitor,06031μF10VX5R | MurataGRM188R61A105KA61D |
| C8 | 1 μF 1 μF | Capacitor,0 Capacitor, 0603 1 μF 10V X5R | MurataGRM188R61A105KA61D |
| 6 | 22 μF 22 μF | TAJ_A capac TAJ_Acapacitor,tantalum,22μF,6.3V,A | AVXTAJA226K006RNJ |
| C10 | 100 pF 100 pF | C040250V C040250VCOGceramiccapacitor | MurataGRM1555C1H101JD01D |
| C11 | 1 nF 1 nF | C060350V C060350VNP0ceramiccapacitor | AVX06035A102JAT2A |
| C12 | 1 nF 1 nF | C060350V C060350V NP0 ceramiccapacitor | AVX06035A102JAT2A |
| C13 | 10 nF 10 nF | Capacitor,N Capacitor,NP0,0603,25V,10000pF | KemetC0603C103J3GACTU |
| C14 | 330pF 330pF | Capacitor,N Capacitor, NP0,0603,100V, 330 pF | KemetC0603C331J1GACTU |
| C15 | 10 pF 10 pF | C040250V C040250VNPOceramiccapacitor | AVX04025U100GAT2A |
| C16 | 10 pF 10 pF | C040250V C0402 50 V NP0 ceramic capacitor | AVX04025U100GAT2A |
| C17 | 100 pF 100 pF | C040250V C040250VCOGceramiccapacitor | MurataGRM1555C1H101JD01D |
| C18 | 0.1 μF 0.1 μF | C0402 16 V, C040216V,X7Rceramiccapacitor | KemetC0402C104K4RAC |
| C19 | 1 pF 1 pF | C040250V C040250VCOGceramiccapacitor | AVX04025A1R0BAT2A |
| C20 | 1 pF 1 pF | C040250V C040250VCOGceramiccapacitor | AVX04025A1R0BAT2A |
| C21 | 470 pF 470 pF | Capacitor, N Capacitor,NP0,0603,100V,470PF | KemetC0603C471J1GACTU |
| C22 | 1 μF 1 μF | C0603capae C0603 capacitor, 0603 1 μF 10V X5R | MurataGRM188R61A105KA61D |
| C23 | 100μF 100μF | RTAJ_Bcapa RTAJ_B capacitor, Case B, 100 μF, 6V | KemetT520B107M006ATE040 |
| C24 | 120 pF 120 pF | C040250V C040250VNP0ceramiccapacitor | AVX04025A121JAT2A |
| C25 | 0.1 μF 0.1 μF | C040216V, C040216V,X7Rceramiccapacitor | KemetC0402C104K4RAC |
| C26 | 12 pF 12 pF | C060350V C060350VNPOSMDceramiccapacitor | Phyc0mpCC0603JRNPO9BN120 |
| C27 | 12 pF 12 pF | C060350V C060350VNPOSMDceramiccapacitor | PhyC0mpCC0603JRNPO9BN120 |
| C28 | 1 μF 1 μF | Capacitor, 0 Capacitor,06031μF10VX5R | MurataGRM188R61A105KA61D |
| C29 | 1 μF 1 μF | Ceramiccap Ceramiccapacitor1μF50V10%X5R0805 | TaiyoYudenUMK212BJ105KG-T |
| C30 | 1 μF 1 μF | Ceramiccap Ceramiccapacitor1μF50V10%X5R0805 | TaiyoYudenUMK212BJ105KG-T |
| C31 | 1 μF 1 μF | Ceramiccap Ceramiccapacitor1μF50V10%X5R0805 | TaiyoYudenUMK212BJ105KG-T |
| C32 | 10 μF 10 μF | Ceramiccap Ceramic capacitor10μF10V 10%X5R0805 | MurataGRM21BR61A106KE19L |
| C33 | 10 pF 10 pF | C040250V C040250VNP0ceramiccapacitor | AVX04025U100GAT2A |
| C34 | 0.1 μF 0.1 μF | C0402 16 V, C040216V,X7Rceramiccapacitor | KemetC0402C104K4RAC |
| C37 | 1 pF 1 pF | C040250V C040250VCOGceramiccapacitor | AVX04025A1R0BAT2A |
| C41 | 100μF 100μF | RTAJ_Bcapa RTAJ_B capacitor, case B, 100 μF, 6V | KemetT520B107M006ATE040 |
| C42 | 1 nF 1 nF | Ceramiccap Ceramiccapacitor1000PF50VC0G0402 | MurataGRM1555C1H102JA01D |
| C43 | 1 nF 1 nF | Ceramiccap Ceramiccapacitor1000PF50VC0G0402 | MurataGRM1555C1H102JA01D |
| C44 | 0.1 μF 0.1 μF | C0402 16 V, C040216V,X7Rceramiccapacitor | KemetC0402C104K4RAC |
| C45 | 0.1 μF 0.1 μF | C0402 16 V, C040216V,X7Rceramiccapacitor | KemetC0402C104K4RAC |
| C46 | 0.1 μF 0.1 μF | C040216V, C040216V,X7Rceramiccapacitor | KemetC0402C104K4RAC |
| C47 | 1 μF 1 μF | Ceramiccap Ceramiccapacitor1μF50V10%X5R0805 | TaiyoYudenUMK212BJ105KG-T |
| C48 | 22 μF 22 μF | RTAJ_A6.3 RTAJ_A6.3Vtantalumcapacitor(TAJ-ACase) | AVxTAJA226K006R |
| C49 C50 | 1 nF 1 μF 1 nF 1 μF | C060350V Ceramiccap C060350VNP0ceramiccapacitor Ceramiccapacitor1μF50V10%X5R0805 | AVX06035A102JAT2A TaiyoYudenUMK212BJ105KG-T |
| C51 | 22 μF 22 μF | RTAJ_A6.31 RTAJ_A6.3Vtantalumcapacitor(TAJ-ACase) | AVXTAJA226K006R |

| Reference Designator | Value Value | Part Description | Manufacturer/PartNumber |
| - | - | - | - |
| C52 | 10pF 10 pF | C040250VNP0ceramiccapacitor | AVX04025U100GAT2A |
| C53 | 0.1 μF 0.1μF | C040216V,X7Rceramiccapacitor | KemetC0402C104K4RAC |
| C54 | 0.1 μF 0.1 μF | C0402 16 V, X7R ceramic capacitor | KemetC0402C104K4RAC |
| C55 | 0.1 μF 0.1 μF | C040216V,X7Rceramiccapacitor | KemetC0402C104K4RAC |
| C56 | 10pF 10 pF | C040250VNP0ceramiccapacitor | AVX04025U100GAT2A |
| C57 | 0.1 μF 0.1 μF | C040216V,X7Rceramiccapacitor | KemetC0402C104K4RAC |
| C58 | 0.1 μF 0.1 μF | C0402 16 V, X7R ceramic capacitor | KemetC0402C104K4RAC |
| C59 | 0.1 μF 0.1 μF | C040216V,X7Rceramiccapacitor | KemetC0402C104K4RAC |
| C60 | 0.1 μF 0.1 μF | C040216V,X7Rceramiccapacitor | KemetC0402C104K4RAC |
| C61 | 0.1 μF 0.1 μF | C040216V,X7Rceramiccapacitor | KemetC0402C104K4RAC |
| C64 | 1μF 1μF | Ceramiccapacitor1μF50V10%X5R0805 | TaiyoYudenUMK212BJ105KG-T |
| C65 | 10 μF 10 μF | Ceramiccapacitor10 μF10V10%X5R0805 | MurataGRM21BR61A106KE19L |
| C66 | 1 μF 1 μF | Capacitor,06031μF10VX5R | MurataGRM188R61A105KA61D |
| C67 | 330pF 330pF | Capacitor,NP0,0603,100V,330PF | KemetC0603C331J1GACTU |
| C68 | 33pF 33pF | C040250VCOGceramiccapacitor | KemetC0402C330J5GACTU |
| C69 | 33pF 33 pF | C040250V C0Gceramiccapacitor | KemetC0402C330J5GACTU |
| C70 | 1 μF 1 μF | Ceramic capacitor1 μF 50 V 10% X5R 0805 | TaiyoYudenUMK212BJ105KG-T |
| C71 | 68pF 68 pF | C0402 50V COGceramic capacitor | KemetC0402C680J5GACTU |
| C72 | 1.2 nF 1.2 nF | C040250VCOGceramiccapacitor | KemetC0402C122K5RACTU |
| C73 | 1 μF 1μF | Ceramiccapacitor1μF50V10%X5R0805 | TaiyoYudenUMK212BJ105KG-T |
| C75 | 1μF 1 μF | Capacitor,06031μF10VX5R |  |
|  | 10 pF 10 pF | C040250VNP0ceramiccapacitor | MurataGRM188R61A105KA61D AVX04025U100GAT2A |
| C76 | 1 μF 1 μF | Capacitor,06031μF10VX5R | MurataGRM188R61A105KA61D |
| C77 C79 | 10pF 10 pF | C0402 50 V NP0 ceramic capacitor | AVX04025U100GAT2A |
| C80 | 0.1 μF 0.1 μF | C0402 16 V, X7R ceramic capacitor | KemetC0402C104K4RAC |
| C81 | 1 nF 1 nF | C060350VNP0ceramiccapacitor | AVX06035A102JAT2A |
| C82 | 1 nF 1 nF | C060350VNP0ceramiccapacitor | AVX06035A102JAT2A |
| CE |  | Red testpoint | Vero20-313137 |
| CLK |  | Red testpoint | Ver020-313137 |
| D1 |  | LED-0805 green LED | Avago Technologies HSMG-C170 |
| D2 | 7.5V 7.5V 7.5V | SOT23Zenerdiode,7.5V,300MW | FairchildBZX84C7V5 |
| D3 |  | 0805redLED | AvagoTechnologiesHSMS-C170 |
| D4 |  | SOT23diode,SCKYRECTI,0.75A,40V,SOT23 | DiodesInc.BAT750-7-F |
| D6 |  | LED-0805greenLED | Avago Technologies HSMG-C170 |
| DATA |  | Red testpoint | Vero20-313137 |
| GND |  | Black4mmbananasocket | Deltron571-0100-01 |
| L1 | 18 nH 18nH 18 nH | 0402CSSMDinductor | Coilcraft0403HQ-18NXJLU |
| L2 | 18nH 18nH 18 nH | 0402CSSMDinductor | Coilcraft0403HQ-18NXJLU |
| L3 | 47 nH 47 nH 47 nH | 0402CSSMDinductor | Coilcraft0402CS-47NXLU |
| L4 | 4.7 μH 4.7 μH 4.7 μH | IND-EPL2014inductor,SMTpowerEPL2014series | CoilcraftEPL2014-472ML |
| L5 | 4.7 μH 4.7 μH 4.7 μH | IND-EPL2014inductor,SMTpowerEPL2014series | CoilcraftEPL2014-472ML |
| LE |  | Red testpoint | Vero20-313137 |
| MUXOUT |  | Red testpoint | Vero20-313137 |
| PDRF |  | Red testpoint | Vero20-313137 |
| R1 | 470 Ω@1 470Ω@100MHz | L0603ferritebead | WuerthElektronik7427-92642 |
| R2 | DNI DNI | 0603resistorlocation—notinserted | Notapplicable |
| R3 | DNI DNI | 0603resistorlocation—notinserted | Notapplicable |
| R4 | 4.7kQ 4.7 kQ | R0603SMDresistor | MulticompMC0063W060314K7 |
| R5 | DNI DNI | 0603resistorlocation—notinserted | Notapplicable |
| R6 | DNI DNI | 0603resistorlocation—notinserted | Notapplicable |
| R7 | 1 kQ 1 kQ | R0603SMDresistor | MulticompMC0.063W06031K |

| Reference Designator | Value | Part Descri PartDescription | Manufacturer/PartNumber |
| - | - | - | - |
| R8 | 0Q | R0603SMD R0603SMDresistor | MulticompMC0.063W06030R |
| R9 | 470 Ω | Resistor,060 Resistor,0603,470Ω | MulticompMC0063W06031470R |
| R10 | DNI | 0603resisto 0603resistorlocation-notinserted | Not applicable |
| R11 | 68Ω | 0402SMDre 0402SMDresistor | MulticompMC00625W0402168R |
| R12 | 0.33Q | RESISTOR,0 RESISTOR,0.33Q1%0402 | WelwynLRCS0402-0R33FT5 |
| R13 | 0Q | R0603SMD R0603SMDresistor | MulticompMC0.063W06030R |
| R14 | DNI | 0603resisto 0603resistorlocation—notinserted | Notapplicable |
| R15 | 10 kQ | R0603SMD R0603SMDresistor | MulticompMC0.063W060310K |
| R16 | 10kQ | R0603SMD R0603SMDresistor | MulticompMC0.063W060310K |
| R17 | 10kQ | R0603SMD R0603SMDresistor | MulticompMC0.063W060310K |
| R18 | DNI | 0603resisto 0603resistorlocationnotinserted | Not applicableNot applicable |
| R19 | 10kQ | R0603SMD R0603SMDresistor | MulticompMC0.063W060310K |
| R20 | 100Q | 0402SMDre 0402SMDresistor | MulticompMC0.0625W04021%100R |
| R21 | 100Q | 0402SMDre 0402SMDresistor | MulticompMC0.0625W04021%100R |
| R22 | DNI | Resistor,040 Resistor,0402,0Ω,0.1W | PanasonicERJ2GE0R00X |
| R23 | DNI | R0402SMD R0402SMDresistor | MulticompMC0.063W040251R |
| R24 | DNI | R0402SMD R0402SMDresistor | MulticompMC0.063W040251R |
| R25 | DNI | 0603resisto 0603resistorlocation-notinserted | Not applicable |
| R26 | 18Ω | 0402SMDre 0402SMDresistor | MulticompMC0.0625W04021%18R |
| R27 | 18Ω | 0402SMDre 0402SMDresistor | MulticompMC0.0625W04021%18R |
| R28 R29 | 18Q | 0402SMDre R0603SMD 0402SMDresistor R0603SMDresistor | MulticompMC0.0625W04021%18R Multicomp MC0.063W0603 0R |
|  | 0Ω |  |  |
| R30 R31 |  | R0603SMD R0603SMD R0603SMDresistor R0603SMDresistor | MulticompMC0.063W06030R |
| R32 | 0Q | R0603SMD R0603SMDresistor | MulticompMC0.063W06030R MulticompMC0.063W06030R |
| R33 | 51Q | 0402SMDre 0402SMDresistor | MulticompMC0.063W040251R |
| R34 |  |  |  |
|  | 470Ω | Resistor,060 Resistor,0603,470Q | MulticompMC0063W06031470R |
| R35 | 0Q | R0603SMD R0603SMDresistor | MulticompMC0.063W06030R Not applicable |
| R36 | DNI | 0603resisto R0603SMD 0603resistorlocation-notinserted R0603SMDresistor | MulticompMC0.063W06030R |
| R37 R38 | 0Q 1 kQ | R0603SMD R0603SMDresistor | MulticompMC0.063W06031K |
| R39 | 2.2 kQ | R0603SMD R0603SMDresistor | MulticompMC0.063W06032k2 |
| R40 | 140 kQ | R0603SMD R0603SMDresistor | Multicomp MC0.063W 06031%140K |
| R41 | 78.7kQ | R0603SMD R0603SMDresistor | MulticompMC0.063W06031%78K7 |
| R42 | DNI | 0603resisto 0603resistorlocation—notinserted | Notapplicable |
| R43 | DNI | 0603resisto 0603resistorlocation-notinserted | Notapplicable |
| R44 | 100kQ | R0603SMD R0603SMDresistor | MulticompMC0.063W0603100K |
| R45 | 100kQ | R0603SMD R0603SMDresistor | MulticompMC0.063W0603100K |
| R46 | DNI | 0603resisto 0603resistorlocation-notinserted | Notapplicable |
| R47 | DNI | 0603resisto 0603resistorlocation-notinserted | Not applicable |
| R48 |  | R0603SMD R0603SMDresistor | MulticompMC0.063W06030R |
| R49 | 2.2 kQ | R0603SMD R0603SMDresistor | MulticompMC0.063W06032k2 |
| R50 | 2.2 kQ | R0603SMD R0603SMDresistor | MulticompMC0.063W06032k2 |
| R51 | OQ | R0603SMD R0603SMDresistor | MulticompMC0.063W06030R |
| R52 |  | R0603SMD R0603SMDresistor | MulticompMC0.063W06030R |
| R53 R54 | DNI | 0603resisto 0603resisto 0603resistorlocation—notinserted 0603resistorlocationnotinserted | Not applicable Not applicable |
| R55 | DNI DNI | 0603resisto 0603resistorlocation-notinserted | Notapplicable |
| R56 |  | R0603SMD R0603SMDresistor | MulticompMC0.063W06030R |
| R57 | DNI | 0603resisto 0603resistorlocation-notinserted | NotapplicableNotapplicable |
| R58 | OQ | R0603SMD R0603SMDresistor | MulticompMC0.063W06030R |
| R59 | 680Ω | Resistor,060 Resistor,0603,680Ω | MulticompMC0063W06031680R |

| Reference Designator | Value | Part Description | Manufacturer/PartNumber |
| - | - | - | - |
| R60 | DNI | R0402resistor,0402,0Ω,0.1W | PanasonicERJ2GE0R00X |
| R61 | 0Q | R0603SMDresistor | MulticompMC0.063W06030R |
| R62 | 0Q | R0603SMDresistor | MulticompMC0.063W06030R |
| R63 | 0Q | R0603SMDresistor | MulticompMC0.063W06030R |
| R64 | 0.33Q | R0402resistor,0.33Q1%0402 | WelwynLRCS0402-0R33FT5 |
| R65 | 0Q | R0603SMDresistor | Multicomp MC0.063W0603 0R |
| R66 | DNI | 0603resistorlocation—notinserted | Not applicable |
| R67 | DNI | 0603 resistor location—not inserted | Not applicable |
| R68 | DNI | 0603resistorlocation—notinserted | Not applicable |
| R69 | DNI | 0603resistorlocation—notinserted | Not applicable |
| R70 | DNI | 0603resistor location—not inserted | Not applicable |
| R71 | DNI | 0603resistorlocation—notinserted | Not applicable |
| R72 | DNI | 0603resistorlocation-notinserted | Not applicable |
| R73 | DNI | 0603resistorlocation—notinserted | Not applicable |
| R74 | DNI | 0603 resistor location—not inserted | Notapplicable |
| R75 | DNI | 0603resistorlocation—notinserted | Not applicable |
| R76 | DNI | 0603 resistor location—not inserted | Not applicable |
| R77 | DNI | 0603resistorlocation-notinserted | Not applicable |
| R78 | DNI | 0603resistorlocation—notinserted | Not applicable |
| R79 | 0Q | R0603SMDresistor | MulticompMC0.063W06030R |
| R80 | 0Q | R0603SMDresistor | MulticompMC0.063W06030R |
| R81 | DNI | 0603 resistor location—not inserted | Not applicable |
| R82 | DNI | 0603 resistor location—not inserted | Not applicable |
| REFIN+ |  | SMA_CARD_EDGE_RF_VER2CONNjackendlaunch PC GOLDSMA | Emerson142-0701-851 |
| REFIN- |  | SMA_CARD_EDGE_RF_VER2 CONN jack end launch PC GOLDSMA | Emerson142-0701-851 |
| RFOUT+ |  | SMA_CARD_EDGE_RF_VER2 CONN jack end launch PC GOLDSMA | Emerson142-0701-851 |
| RFOUT- |  | SMA_CARD_EDGE_RF_VER2 CONN jack end launch PC GOLD SMA | Emerson142-0701-851 |
| T1 |  | Red testpoint | Vero 20-313137 |
| T2 |  | Red testpoint | Vero20-313137 |
| U1 |  | LFCSP-24-7 PLL | AnalogDevices ADF4155BCPZ |
| U2 | 3.3V 3.3V | TSOT-5linear regulator | Analog Devices ADP151AUJZ-3.3 |
| U3 |  | LFCSP-8-5 linear regulator ADJ, 20V, 300 mA,ultralow | Analog Devices ADP7104ACPZ-5.0 |
| U4 |  | noise,CMOS LFCSP-8-5linearregulatorADJ,20V,300 mA,ultralow noise,CMOS | AnalogDevicesADP7104ACPZ-5.0 |
| U5 |  | MSO8 adjustableLDOregulator | AnalogDevicesADP3334ARMZ |
| U6 |  | LFCSP-56_RPUSBmicrocontroller | Cypress Semiconductor CY7C68013A- 56LFXC |
| U7 |  | SO8NB64KI2CserialEEPROM | MicrochipTechnology 24LC64-ISN |
| U8 |  | 8-lead LFCSP3 mm 50 MHzto6GHz RF/IF gain block | AnalogDevicesADL5541ACPZ |
| U9 | 3.3V 3.3V | TSOT-5 linear regulator | AnalogDevicesADP151AUJZ-3.3 |
| U10 | 3.3V 3.3V | TSOT-5linearregulator | AnalogDevices ADP151AUJZ-3.3 |
| USB |  | USB-MINI-B USB Mini-B connector(usb-otg) | Molex54819-0578 |
| VCO_1/0 |  | SMA_CARD_EDGE_RF_VER2CONNjackendlaunch PC GOLD SMA | Emerson142-0701-851 |
| VDD |  | Red testpoint | Vero20-313137 |
| VDD_TCXO |  | Red testpoint | Vero20-313137 |
| VOUT |  | Red testpoint | Vero20-313137 |
| VSUPPLY_5V5 |  |  | Deltron571-0500-01 |
|  |  | Red 4 mmbananasocket |  |

| Reference Designator | Value | Part Descri Part Description | Manufacturer/PartNumber |
| - | - | - | - |
| VTUNE |  | SMA_CARD PCGOLDSN SMA_CARD_EDGE_RF_VER2CONNjackendlaunch PCGOLDSMA | Emerson142-0701-851 |
| VVCO |  | SMA_CARD PCGOLDSN SMA_CARD_EDGE_RF_VER2CONN jackend launch PCGOLDSMA | Emerson142-0701-851 |
| Y1 | 122.8 MHz 122.8MHz | OSC-VCC63 OSC-VCC63.3VLVDScrystaloscillator | VectronInternationalVCC6-LAB-122- LAB122M880000 |
| Y1(ALT) | 25 MHz 25MHz | OSC_TCXO oscillator OSC_TCXO SMD temperature compensated crystal oscillator | RakonTXO225B |
| Y2 | 24.0 MHz 24.0MHz | XTAL-CSM-8 XTAL-CSM-8ASMDcrystal | ECSInternationalECS-240-12-20A-TR |
| Y3 |  | VCO190-175 VCO190-1750TVCO | Z-Communications,Inc.V940ME03 |

## RELATEDLINKS

| Resource | Description |
| - | - |
| ADF4155 | ProductPage,Integer-N/Fractional-N PLL Synthesizer |
| ADP151 | Product Page, Ultra Low Noise, 150 mA CMOS Linear Regulator |
| ADP7104 | Product Page, 20 V, 500 mA, Low Noise, CMOS LDO |
| ADP3334 |  |
| ADL5541 | Product Page,50 MHz to 6 GHz RF/IF Gain Block, Gain of 15 dB |

UG-686

NOTES

I2Creferstoa communicationsprotocoloriginallydevelopedbyPhilipsSemiconductors(nowNxPSemiconductors).

<!-- image -->

ESDCaution

ESD(electrostaticdischarge)sensitivedevice.Chargeddevicesandcircuitboardscandischargewithoutdetection.Althoughthisproductfeaturespatentedorproprietaryprotection

## Legal Termsand Conditions

By using theevaluationboard discussed herein(togetherwith anytools,componentsdocumentationorsupport materials,the"EvaluationBoard'),you are agreeing tobebound bytheterms and conditions setforthbelow("Agreement")unlessyouhavepurchasedtheEvaluationBoard,inwhichcasetheAnalogDevicesStandardTermsandConditionsofSaleshallgovern.DonotusetheEvaluationBoarduntil you haveread and agreed totheAgreement.Youruse of the EvaluationBoard shall signify your acceptance of theAgreement.ThisAgreement ismade by and between you("Customer") and Analog Devices,Inc. ("ADI"),with itsprincipal place of business at OneTechnologyWay,Norwood,MA 02062,USA.Subject tothe terms and conditions of the Agreement,ADI hereby grants toCustomera free,limited,personal, temporary,non-exclusive,non-sublicensable,non-transferablelicensetousetheEvaluationBoardFOREVALUATIONPURPOSESONLY.CustomerunderstandsandagreesthattheEvaluationBoard isprovided for thesoleandexclusivepurposereferenced above,and agrees not tousetheEvaluationBoardforany otherpurpose.Furthermore,thelicensegranted isexpresslymadesubject tothefollowing additional limitations:Customershallnot(i)rent,lease,display,sell,transfer,assign,sublicense,ordistributetheEvaluationBoard;and(i)permitanyThirdPartytoaccesstheEvaluationBoard.Asusedherein,theterm "ThirdParty"includesanyentityotherthanADl,Customer,theiremployees,affliatesandin-houseconsultants.TheEvaluationBoard isNOTsoldtoCustomer;allrightsnotexpresslygrantedherein,including ownershipof theEvaluationBoard,arereserved byADl.CONFIDENTIALITY.ThisAgreementand theEvaluationBoard shallallbeconsidered theconfidentialandproprietaryinformationofADl.Customermay notdiscloseortransferanyportionof theEvaluationBoard to any otherpartyfor anyreason.Upondiscontinuationof useof theEvaluationBoard orterminationof thisAgreement,Customer agreesto promptly return the EvaluationBoard toADl.ADDITIONAL RESTRICTIONS.Customermaynot disassemble, decompile orreverse engineer chips ontheEvaluation Board.Customer shallinform ADI of any occurred damages orany modifications or alterationsit makesto theEvaluation Board, including but not limited to soldering or any otheractivity that affects the material content of theEvaluation Board. ModificationstotheEvaluationBoard mustcomplywithapplicablelaw,includingbut not limitedtotheRoHSDirective.TERMINATiON.ADI mayterminatethisAgreementatanytime upongivingwrittennotice toCustomer.CustomeragreestoreturntoADItheEvaluationBoardatthattime.LIMITATIONOFLIABILITY.THEEVALUATIONBOARDPROVIDEDHEREUNDERISPROVIDED"ASIS"ANDADIMAKESNO TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FORA PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTYRIGHTS.IN NOEVENTWILLADIANDITSLICENSORSBELIABLEFORANYINCIDENTAL,SPECIAL,INDIRECT, ORCONSEQUENTIALDAMAGESRESULTINGFROM CUSTOMER'SPOSSESSION ORUSEOF THE EVALUATION BOARD,INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITEDTO THE submits to thepersonal jurisdictionand venueof suchcourts.TheUnited NationsConvention onContractsfortheInternational Saleof Goods shallnot applytothisAgreement andisexpressly disclaimed.

2014AnalogDevices,Inc.Allrightsreserved.Trademarksand registeredtrademarksarethepropertyoftheirrespectiveowners. UG12276-0-6/14(0)

<!-- image -->

www.analog.com