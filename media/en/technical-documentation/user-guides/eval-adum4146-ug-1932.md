<!-- lastmod 2023-05-30 -->
<!-- image -->

## Evaluating the ADuM4146 11 A High Voltage Isolated Bipolar Gate Driver in Half Bridge Configuration

## FEATURES

- Optimized for use with Wolfspeed SiC MOSFETs and power modules
- Compatible with Wolfspeed SpeedVal Kit ™
- Compatible with Wolfspeed CIL test boards and half bridge evaluation boards
- High frequency, ultrafast switching operation
- Input and output side UVLO
- Short-circuit protection
- Shoot-through protection interlock
- Internal Miller clamp
- Differential inputs for increased noise immunity
- Fault and ready indicators
- Isolated NTC thermistor measurement

## EVALUATION KIT CONTENTS

- EVAL-ADuM4146WHB1Z evaluation board

## EQUIPMENT NEEDED

- Wolfspeed SpeedVal Kit modular evaluation platform ► For double pulse testing and high power testing
- For evaluating Wolfspeed half-bridge modules
- CAB011M12FM3 or CAB016M12FM3
- Wolfspeed CIL board (KIT-CRD-CIL12N-FMA)
- For evaluating Wolfspeed six-pack modules
- CCB021M12FM3 or CCB032M12FM3
- Wolfspeed CIL board (KIT-CRD-CIL12N-FMC)
- CGD12HB00D differential transceiver board
- Differential outputs for improved noise immunity

## DOCUMENTS NEEDED

- ADuM4146 data sheet

## GENERAL DESCRIPTION

The EVAL-ADuM4146WHB1Z is a half bridge gate drive board that allows simple evaluation of the performance of the ADuM4146 when driving advanced Wolfspeed third generation C3M ™  silicon carbide (SiC) metal-oxide semiconductor field-effect transistors (MOSFETs) and power modules. The EVAL-ADuM4146WHB1Z is intended to be used with Wolfspeed SpeedVal Kit, clamped inductive load (CIL) test boards, half bridge evaluation boards, and a differential transceiver board.

The EVAL-ADuM4146WHB1Z has an isolated return channel that is configured to read a negative temperature coefficient (NTC)

thermistor and provide a variable frequency output corresponding to the resistance and temperature of the NTC.

The control and input interface for the EVAL-ADuM4146WHB1Z uses RS-422 signaling for improved noise and disturbance immunity and includes a 12 V power input.

For full details on the ADuM4146, see the ADuM4146 data sheet, which must be consulted when using the EVAL-ADuM4146WHB1Z.

## EVALUATION BOARD PHOTOGRAPHS

<!-- image -->

R

Figure 1. Evaluation Board Photograph, Top

006

Figure 2. Evaluation Board Photograph, Bottom

<!-- image -->

## TABLE OF CONTENTS

| Features................................................................ | 1 |
| - | - |
| Evaluation Kit Contents......................................... | 1 |
| Equipment Needed................................................1 |  |
| Documents Needed...............................................1 |  |
| General Description...............................................1 |  |
| Evaluation Board Photographs..............................1 |  |
| Evaluation Board Hardware...................................3 |  |
| Logic Side Differential Interface......................... | 3 |
| Output Connections to Power Switch.................3 |  |
| Drain Voltage Sense for Short-Circuit Protection (SCP).............................................. | 3 |

## REVISION HISTORY

5/2023-Revision 0: Initial Version

| NTC Thermistor Temperature Feedback............3 |
| - |
| Configuration Jumpers and Resistors................4 |
| Diagnostic Light-Emitting Diodes (LEDs)...........4 |
| Test Points..........................................................4 |
| Board Use and Configuration................................ 7 |
| Gate Drive Resistor Selection............................7 |
| Power Dissipation...............................................7 |
| SCP Tuning........................................................7 |
| Evaluation Board Design Files.............................. 9 |

## EVALUATION BOARD HARDWARE

## LOGIC SIDE DIFFERENTIAL INTERFACE

The P2 logic side interface connector is a 16-position, 100 mil (2.54 mm) pitch, dual row header that is compatible with standard insulation displacement contact (IDC) connectors. The pinout for this interface is described in Table 1.

Table 1. Control Interface (P2) Pinout

| Pin No. | Parameter 1 | Description |
| - | - | - |
| 1 | V DC | 12 V nominal power supply input. |
| 2 | Common | Common. |
| 3 | HS-P | Positive line of the 5 V differential, high-side, pulse-width modulation (PWM) signal pair. |
| 4 | HS-N | Negative line of the 5 V differential, high-side, PWM signal pair. |
| 5 | LS-P | Positive line of the 5 V differential, low-side, PWM signal pair. |
| 6 | LS-N | Negative line of the 5 V differential, low-side, PWM signal pair. |
| 7 | FAULT-P | Positive line of the 5 V differential, fault condition, output signal pair. |
| 8 | FAULT-N | Negative line of the 5 V differential, fault condition, output signal pair. |
| 9 | RTD-P | Positive line of the 5 V differential, temperature dependent resistor, output signal pair. |
| 10 | RTD-N | Negative line of the 5 V differential, temperature dependent resistor, output signal pair. |
| 11 | No connection | No connection. |
| 12 | Common | Common. |
| 13 | No connection | No connection. |
| 14 | Common | Common. |
| 15 | RESET | Active low reset pin to clear fault. Bring low for at least 700 ns to clear fault and return high to allow the driver to resume operation. |
| 16 | Common | Common. |

1 Pin 3 to Pin 10 are differential pairs.

## OUTPUT CONNECTIONS TO POWER SWITCH

The P7 and P8 output connectors connect to the power switch interface board using a 4-position header, 100 mil (2.54 mm) pitch, through hole, gold plated connector (Samtec ESQ-102-xx-L-D series).

When using the EVAL-ADuM4146WHB1Z with a Wolfspeed XM3 module, use the long connector (Samtec ESQ-102-33-L-D) to clear the bus bars located between the module and the EVAL-ADuM4146WHB1Z.

When using the EVAL-ADuM4146WHB1Z with a baseplateless module interface board, use the short connector (Samtec ESQ-102-12-L-D) to reduce the gate source path length.

The EVAL-ADuM4146WHB1Z comes with the short connector by default.

## DRAIN VOLTAGE SENSE FOR SHORT-CIRCUIT PROTECTION (SCP)

The EVAL-ADuM4146WHB1Z SCP feature uses the drain voltage of the switch to detect the short-circuit condition. The VDRAIN\_H (high-side) and VDRAIN\_L (low-side) connectors are 0.110 inch (2.97 mm), quick connect male pins that must be connected to the associated switch drain.

To prevent errors in the measurement of the drain voltage, minimize the parasitic inductance between the drain and source measurement points when connecting to the switch. Kelvin style connections are encouraged.

In a traditional half bridge configuration, the low-side drain is connected to the high-side source. The EVAL-ADuM4146WHB1Z includes a 0 Ω resistor, R15, that connects VRDRAIN\_L to the highside source. When R15 is present, only the VDRAIN\_H connection must be made and VDRAIN\_L can be open circuited.

## NTC THERMISTOR TEMPERATURE FEEDBACK

The EVAL-ADuM4146WHB1Z provides a varying frequency square wave on Pin 9 and Pin 10 of the P2 interface connector that is related to the resistance of an NTC thermistor. Note that one terminal of the thermistor is electrically connected to the low-side switch source.

The ADuM4190 isolated amplifier measures the voltage generated by the biased NTC thermistor and provides a scaled voltage that is galvanically isolated from the thermistor. The LTC6990 voltage-controlled oscillator (VCO) generates a varying frequency square wave based on this scaled voltage.

Table 2 shows the output frequency as a function of the NTC temperature when the EVAL-ADuM4146WHB1Z NTC input is connected to a Littelfuse SM502F1K NTC thermistor.

The temperature reported by the NTC differs largely from the junction temperature of the SiC MOSFETs. Therefore, it is not recommended to use the temperature reported by the NTC as an accurate junction temperature measurement.

Table 2. Temperature to Output Frequency

| NTC Thermistor Temperature (°C) | NTC Thermistor Resistance (Ω) | Output Frequency (kHz) |
| - | - | - |
| 0 | 14,283 | 6.71 |
| 25 | 5,000 | 20.38 |
| 50 | 2,059 | 30.29 |
| 75 | 963 | 35.70 |
| 100 | 499 | 38.45 |
| 125 | 281 | 39.85 |
| 150 | 169 | 40.60 |
| 175 | 108 | 41.02 |

## EVALUATION BOARD HARDWARE

## CONFIGURATION JUMPERS AND RESISTORS

## Manual Reset

The reset function for the high-side and low-side gate drivers can be manually controlled by using the P3 jumper. Placing a 100 mil (2.54 mm) jumper on P3 overrides the state of the reset input by forcing the RESET pin low. Remove the jumper to allow the gate drivers to function.

## SCP Disable

The SCP circuitry can be manually disabled by inserting a 100 mil (2.54 mm) jumper on P5 (high-side) or P4 (low-side). Remove the jumper to allow the SCP circuitry to function.

## Shoot-Through Protection Interlock

The shoot-through protection interlock feature of the ADuM4146 can be enabled or disabled based on the population of the R35 and R36 resistors (high-side) or R37 and R38 resistors (low-side). This interlock only allows one switch, high-side or low-side, to be on at a time. Attempting to turn both switches on at the same time when the interlock is enabled results in both switches turning off.

Populating R35 or R37 with a 1206 package, 0 Ω resistor (and depopulating R36 or R38) disables the shoot-through protection interlock of the associated gate driver.

Populating R36 or R38 with a 1206 package, 0 Ω resistor (and depopulating R35 or R37) enables the shoot-through protection interlock of the associated gate driver.

The EVAL-ADuM4146WHB1Z by default has the shoot-through protection interlock disabled for both the high-side and low-side gate drivers.

## DIAGNOSTIC LIGHT-EMITTING DIODES (LEDS)

The states (ready and fault) of the ADuM4146 gate drivers are indicated by different diagnostic LEDs.

## Ready

The green LEDs, DS1 (low-side) and DS2 (high-side), turn on when the associated gate driver is in the ready state. The gate driver is in the ready state when the logic and isolated side supply voltages are above their undervoltage lockout (UVLO) level and there is no SCP fault. The green LEDs are off if either supply is below its UVLO threshold or there is an SCP fault.

## Fault

The red LEDs, DS3 (low-side) and DS4 (high-side), turn on when the associated gate driver is in an SCP fault state and the gate output is driven low. The gate driver is in the fault state when it experiences an overcurrent event that needs to be cleared along with the completion of a reset cycle.

## TEST POINTS

The EVAL-ADuM4146WHB1Z contains test points that allow the testing and monitoring of key signals on the gate drive board.

## EVALUATION BOARD HARDWARE

<!-- image -->

## EVALUATION BOARD HARDWARE

GND1B

GND1A

VDCD2

PWM\_H

GND1C

PWM\_L

VDD1

D3

C9

LQ2

U6

C38

P2

R54Q1

11

D4

NRESET

P3

DS4

'ROL

ACE

R55

R50

TEMP\_PWM

LOW-SIDELEDS

R56

FAULT\_H

READY\_H

IR43

L2

R10

FAULT\_L

READY\_L

S1

R29l

DS2

R9

R30

DS3

R18

ANALOG

R16

DEVICES

I|AHEADOFWHAT'SPOSSIBLET

C29

C22

C23\_R40

VDD2\_H

P5

VGATE\_

GND2\_H

二

NsS2\_H

VDRAIN\_H

P7

VDRAIN\_L

R39

EVAL-ADUM4146WHB1Z

VISO

VR1

C5R4R11

C6

C8

C7

R8

R6

R5

R12)

R2

D1

C10

R7

C4

R3

FL1

C25

VDD2\_L

R42

oc32二

## Figure 4. Top Side Feature Locations

Figure 5. Bottom Side Feature Locations

<!-- image -->

VSS2\_

R41

VGATE

GND2\_L(

M2

R17

R1

R49

C1

C28

U1

M1

P8

2

DRAIN

VDR

DRA

## BOARD USE AND CONFIGURATION

## GATE DRIVE RESISTOR SELECTION

The ADuM4146 provides two output nodes for driving a switch. The benefit of this approach is that the user can select two separate series resistances, one for the turn on and one for the turn off, which allows different time for turn on and turn off. It is generally desired to have the turn off occur faster than the turn on.

To select the series resistance, choose the maximum allowed peak current (I PEAK ) for the switch. Knowing the voltage swing on the gate, as well as the internal resistance of the gate driver, an external gate resistor (R GOFF or R GON ) can be chosen.

where RDSON\_N is the pull-down NMOS on resistance. Solve for R GOFF using the following equation:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

After R GOFF is selected, a slightly larger R GON  can be selected to arrive at a slower turn on time.

For example, if the turn off peak current is 4 A with a nominal RDSON\_N value of 0.6 Ω and a (V DD2 - V SS2 ) value of 18 V, the value is calculated as follows: R GOFF = 18 V - 4 A × 0.6 Ω /4 A = 3.9 Ω (3)

If the selected switch has a nonzero internal gate resistance (R G ), then this resistance must be subtracted from the calculated R GOFF to arrive at the final R GOFF .

The EVAL-ADuM4146WHB1Z is intended to work with Wolfspeed baseplateless modules with an internal R G  range of 2.4 Ω to 3.2 Ω, which suggests a final R GOFF in the range of 0.7 Ω to 1.5 Ω. As a compromise to work with either module, the EVAL-ADuM4146WHB1Z has a default value of R GOFF = R GON  = 1 Ω.

## POWER DISSIPATION

The power dissipation by the gate driver is a function of the switch gate charge, switching frequency, and gate voltage swing. For one channel, the power dissipation is calculated using the following equation: P DISS = Q G ×f SW × V DD2 -V SS2 (4) where:

PDISS is the power dissipation of high-side or low-side gate driver. QG is the switch gate charge. fSW is the switching frequency. VDD2 and VSS2 are the isolated supply voltages.

For the EVAL-ADuM4146WHB1Z, V DD2 = 15 V and V SS2 = -3 V.

## SCP TUNING

The SCP method used by the EVAL-ADuM4146WHB1Z is similar in structure and behavior to the desaturation detection circuit commonly used with insulated gate bipolar transistor (IGBTs). The SCP circuit measures the drain source voltage (V DS ) of the MOSFET starting a short time after the switch has turned on. If this measured voltage is above a threshold, the SCP circuit determines that a fault is present and turns off the switch using a soft turn off. After initiating the soft turn off, the SCP circuit asserts the fault status line and normal gate drive operation is locked out until the gate driver is reset.

The SCP threshold is set by the internal comparator of the ADuM4146 and the components on the EVAL-ADuM4146WHB1Z. The ADuM4146 comparator threshold is 9.2 V. However, the effective SCP threshold is lower due to the SCP sensing network shown in Figure 6.

Figure 6. SCP Sensing Network

<!-- image -->

Diode D1 to Diode D3 (see Figure 6) effectively lower the comparator threshold. Therefore, the drain source voltage that triggers the SCP circuit can be adjusted by selecting the desired Zener voltage for D1.

The comparator input voltage (V DESAT\_COMP ) is equal to the following:

VZ  is the Zener voltage. VF  is the forward voltage.

<!-- formula-not-decoded -->

For the EVAL-ADuM4146WHB1Z, with V DD2 = 15 V, R1 = 1 kΩ, and R2 = 220 Ω, the drain source voltage that trips the SCP comparator (V DS\_TRIP ) is solved with the following equation:

Assuming the forward voltage of the blocking diodes is approximately 0.5 V, and the default selected Zener voltage is 1.8 V, the trip voltage is approximately 4.2 V.

<!-- formula-not-decoded -->

## BOARD USE AND CONFIGURATION

When selecting a suitable SCP level, the drain current (I D ) vs. V DS output characteristic of the switch must be used along with the peak transient current to find the minimum V DS\_TRIP , which can then be used with the previous equation to select a suitable tuning Zener diode.

To prevent the SCP circuit from tripping when the gate is asserted, the drain connections, VDRAIN\_H and VDRAIN\_L, must be connected to their associated switch drain. Alternatively, the SCP circuits can be independently disabled by placing a 100 mil (2.54 mm) jumper on P4 (low-side) and/or P5 (high-side).

## EVALUATION BOARD DESIGN FILES

Schematic, layout, BOM, and fab files can be found in the EVALADuM4146WHB1Z landing page.

## NOTES

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but  not  limited  to  soldering  or  any  other  activity  that  affects  the  material  content  of  the  Evaluation  Board.  Modifications  to  the  Evaluation  Board  must  comply  with  applicable  law,  including  but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

<!-- image -->