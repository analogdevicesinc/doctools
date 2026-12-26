<!-- lastmod 2015-10-16 -->
<!-- image -->

## ADP1974-EVALZ User Guide UG-883

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADP1974 Bidirectional Synchronous PWM Controller for Battery Test and Formation

## FEATURES

Evaluation board for testing the features of the ADP1974 Standalone open-loop capability FAULT and COMP inputs compatible with the AD8450-EVALZ Compatible for testing with full external customer solutions Input voltage range: 6 V to 60 V On-board 5 V low dropout (LDO) regulator Selective buck or boost mode Adjustable frequency from 50 kHz to 300 kHz Programmable dead time control Synchronization output or input with adjustable phase shift Programmable maximum duty cycle Maximum internal duty cycle: 97% Programmable soft start Peak hiccup current limit protection Input voltage undervoltage lockout (UVLO) protection

Jumper for enable/shutdown control

## EVALUATION KIT CONTENTS

ADP1974-EVALZ evaluation board

## ADDITIONAL EQUIPMENT NEEDED

Power supplies Digital multimeters Oscilloscope Signal generator

## ONLINE RESOURCES

## Documents

ADP1974 data sheet

[ADP1974-EVALZ user guide](http://www.analog.com/EVAL-ADP1974?doc=ADP1974-EVALZ_UG-883.pdf)

AD8450 data sheet

## [EngineerZone](https://ez.analog.com/welcome?doc=ADP1974-EVALZ_UG-883.pdf)

Frequently asked questions (FAQs) and troubleshooting

## GENERAL DESCRIPTION

The ADP1974-EVALZ is an open-loop evaluation board that can be used to test the features of the ADP1974. The ADP1974 is a constant frequency, voltage mode, bidirectional synchronous pulse-width modulation (PWM) controller for buck or boost, dc-to-dc, battery charge and discharge applications. When connected to external, high voltage field effect transistors (FET); a half bridge driver; and an external control device, such as the AD8450-EVALZ, the ADP1974-EVALZ can be used to evaluate the ADP1974 in a complete closed-loop application.

This user guide includes input/output descriptions, setup instructions, the schematic, and the printed circuit board (PCB) layout drawings for the ADP1974-EVALZ evaluation board.

The ADP1974-EVALZ can be used to test internal features such as precision enable, pin selective battery charge or recycle mode operation, internal and external frequency synchronization control with programmable phase shift, PWM duty cycle control, programmable maximum duty cycle, programmable dead time, and programmable peak hiccup current limit. Additional protection features that can be evaluated include soft start, input voltage undervoltage lockout (UVLO), fault signaling, and thermal shutdown (TSD).

Complete specifications for the ADP1974 are available in the ADP1974 data sheet, which should be consulted in conjunction with this user guide when using the evaluation board.

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Evaluation Kit Contents................................................................... 1 |
| Additional Equipment Needed....................................................... 1 |
| Online Resources.............................................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Typical Setup for Open-Loop Evaluation...................................... 3 |
| Evaluation Board Setup Procedures............................................... 4 |
| Quick Start Steps .......................................................................... 4 |
| Adjusting the ADP1974-EVALZ Components for a Specific Application .................................................................................... 5 |

## REVISION HISTORY

10 /15-Revision 0: Initial Version

| Application Specific ADP1974 Control .....................................7 |
| - |
| Evaluation Board Hardware.............................................................8 |
| Typical Application Circuit..........................................................8 |
| Evaluation Board Schematic and Layout........................................9 |
| Schematic........................................................................................9 |
| PCB Layout ................................................................................. 10 |
| Ordering Information.................................................................... 11 |
| Bill of Materials........................................................................... 11 |
| Related Links................................................................................... 11 |

## TYPICAL SETUP FOR OPEN-LOOP EVALUATION

Figure 1.

<!-- image -->

13517-001

## EVALUATION BOARD SETUP PROCEDURES

The ADP1974-EVALZ has many features that are customizable via the resistors and capacitors on the evaluation board. Other features are observable by adjusting the voltages applied to several of the pins. Most features can be initially observed without making any physical changes to the board, with the exception of RS. If no RS is added, CL must be shorted to GND for most tests. If testing the current-limit functionality, RS must be mounted to the evaluation board. The steps in the following sections describe how to use the ADP1974-EVALZ evaluation board.

## QUICK START STEPS

To begin using the evaluation board, connect the external equipment as described in the following sections.

## GNDx Test Loop

The GND1 and GND2 test loops are the power ground connection for the device via the GND pin and the external bypass capacitors. Connect the ground connections from the external equipment to this bus.

## VIN Test Loop

Connect an external power supply from to VIN to GND1 or GND2. The VIN test loop connects the positive input supply voltage to the VIN pin. Connect the power supply to this bus and keep the wires as short as possible to minimize the EMI transmission.

## EN Test Bus

The EN test bus is used to enable/disable the ADP1974 via the EN pin. Use one of the following methods to control the ADP1974. Do not leave the EN pin floating.

- Use a jumper to connect the top two pins of the EN test bus. This jumper connects EN to VIN and enables the ADP1974 (see Figure 2).
- Use a jumper to connect the bottom two pins of the EN test bus. This jumper connects EN to GND and disables the ADP1974 (see Figure 3).
- Alternatively, connect a voltage between 0 V and 60 V to the center pin of the EN test bus for independent control of the EN pin voltage (see Figure 4). The ADP1974 is enabled when VEN ≥ 1.25 V (typical).

Figure 2. Enabled Jumper Position

<!-- image -->

Figure 3. Disabled Jumper Position

<!-- image -->

Figure 4. EN Pin Direct Connection

<!-- image -->

## VREG Test Point

Connect a multimeter from VREG to GNDx. When VEN ≥ 1.25 V (typical), VREG rises to 5 V (typical).

## MODE Test Bus

The MODE test bus is used to set the ADP1974 in buck or boost mode. Do not leave the MODE pin floating.

The state of the MODE pin can only be changed when the ADP1974 is disabled via the EN pin or disabled due to a fault condition.

- Use a jumper to connect the top two pins of the MODE bus. This jumper connects MODE to VREG and places the ADP1974 in buck/charge mode (see Figure 5).
- Use a jumper to connect the bottom two pins of the MODE test bus. This jumper connects MODE to GND and places the ADP1974 in boost/recycle mode (see Figure 6).
- Alternatively, connect a voltage between 0 V and 5.5 V to the center pin of the MODE test bus for independent control of the MODE pin voltage (see Figure 7). The MODE pin is logic high when VMODE ≥ 1.20 V (typical).

Figure 5. Enabled Jumper Position

<!-- image -->

Figure 6. Disabled Jumper Position

<!-- image -->

Figure 7. MODE Pin Direct Connection

<!-- image -->

## FAULT Test Point

Connect FAULT to VIN or apply an external voltage between 0 V and 60 V. If SYNC is configured as an output, when VFAULT ≥ 1.2 V (typical), a square wave is visible on the SYNC pin operating at the frequency set by RFREQ.

## SYNC Test Point

If SYNC is configured as an output, connect an oscilloscope to SYNC. The SYNC signal is visible when VEN ≥ 1.25 V (typical) and VFAULT ≥ 1.2 V (typical).

If SYNC is configured as an input, connect a signal with fSW between 50 kHz and 300 kHz, with VSYNC(HIGH) ≥ 1.2 V (typical) and VSYNC(LOW) ≤ 1.05 V (typical).

## COMP Test Point

Connect an external power supply to COMP. See Figure 8 for the relationship between VCOMP and the switching duty cycle of DH and DL.

Figure 8. Duty Cycle vs. VCOMP, RFREQ = 100 kΩ, No Load on DL, DH, or DMAX

<!-- image -->

## DL and DH Test Point

Connect the DH and DL pins to an oscilloscope. To observe a signal on DH or DL, enable the ADP1974 via the EN pin by setting VEN ≥ 1.25 V (typical), VFAULT ≥ 1.2 V (typical), and VCOMP ≥ 0.5 V (typical).

If VMODE ≤ 1.05 V (typical), the ADP1974 is in boost/recycle mode, and a square wave is visible on the DL pin. A complementary square wave is visible on the DH pin.

Figure 9. Signal Diagram for Boost Configuration

<!-- image -->

If VMODE ≥ 1.20 V (typical), the ADP1974 is in buck/charge mode, and a square wave is visible on the DH pin. A complementary square wave is visible on the DL pin.

Figure 10. Signal Diagram for Buck Configuration

<!-- image -->

## CL Test Point

Unless testing the current limit, connect CL to GND1 or GND2. If testing the current, see the ADP1974 data sheet for more information about current limits and selecting RS to set the current limit.

## ADJUSTING THE ADP1974-EVALZ COMPONENTS FOR A SPECIFIC APPLICATION

For more detailed guidance in selecting the components to customize the features of the ADP1974, consult the ADP1974 data sheet.

## Selecting RFREQ for a Master Device

When VSCFG is ≥ 4.53 V , the ADP1974 operates as a master device. When functioning as a master device, the ADP1974 operates at the frequency set by the external RFREQ resistor connected between FREQ and ground, and the ADP1974 outputs a clock at the programmed frequency on the SYNC pin.

Figure 11 shows the relationship between the RFREQ (MASTER) value and the programmed switching frequency.

Figure 11. RFREQ (MASTER) vs. Switching Frequency (fSET)

<!-- image -->

To calculate the RFREQ (MASTER) value for a desired master clock synchronization frequency, use the following equation:

<!-- formula-not-decoded -->

where:

RFREQ ( MASTER ) is the resistor in kΩ to set the frequency for master devices.

f SET is the switching frequency in kHz.

## Selecting RFREQ for a Slave Device

To configure the ADP1974 as a slave device, drive VSCFG &lt; 4.53 V . When functioning as a slave device, the ADP1974 operates at the frequency of the external clock applied to the SYNC pin. To ensure proper synchronization, select RFREQ to set the frequency to a value slightly slower than that of the master clock by using the following equation:

<!-- formula-not-decoded -->

where:

RFREQ (SLAVE) is the resistor value that appropriately scales the frequency for the slave device, and 1.11 is the RFREQ slave to master ratio for synchronization.

RFREQ (MASTER) is the resistor value that corresponds to the frequency of the master clock applied to the SYNC pin.

The frequency of the slave device is set to a frequency slightly lower than that of the master device to allow the digital synchronization loop of the ADP1974 to synchronize to the master clock period. The slave device can synchronize to a master clock frequency running between 2% to 20% higher than the slave clock frequency. Setting RFREQ (SLAVE) to 1.11× larger than RFREQ (MASTER) runs the synchronization loop in approximately the center of the adjustment range.

## Phase Shift Resistor (RSCFG)

If a phase shift from SYNC to DH and DL is desired, select RSCFG for the desired time delay using Figure 12 as reference.

Figure 12. RSCFG vs. Phase Delay, RFREQ = 100 kΩ

<!-- image -->

## Programming the Dead Time (RDT)

To adjust the dead time on the synchronous DH and DL outputs, connect a resistor (RDT) from DT to GND and bypass with a 47 pF capacitor. Select RDT for a given dead time using Figure 13 or calculate RDT using the following equations. To reach a single equation for RDT, combine the equations for VDT and RDT.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

where:

VDT is the DT pin programming voltage.

IDT is 20 µA, typical internal current source.

tDEAD is the desired dead time in ns.

RDT is the resistor value in kΩ for the desired dead time.

To calculate RDT for a given tDEAD, the resulting equation used is

Figure 13. DT Pin Resistance (RDT) vs. Dead Time (tDEAD)

<!-- image -->

## Maximum Duty Cycle Resistor (RDMAX)

To customize the maximum duty cycle of the DH and DL pins for the ADP1974, use Figure 14 to select RDMAX.

Figure 14. RDMAX vs. Duty Cycle, RFREQ = 100 kΩ, VCOMP = 5 V

<!-- image -->

## Current-Limit Set Resistor (RS)

If testing the current limit in an application, use the following equation to set the current limit:

<!-- formula-not-decoded -->

where:

IPK is the desired peak current limit in mA.

RS is the sense resistor used to set the peak current limit in Ω.

When the ADP1974 is configured to operate in buck (charge) mode, the internal current-limit threshold is set to 300 mV (typical) and the negative valley current-limit threshold is set to 450 mV (typical). When the ADP1974 is configured to operate in boost (recycle) mode, the internal current-limit threshold is set to 500 mV (typical). The external resistor (RCL) is needed to offset the current properly to detect the peak in both buck and boost operation. Set the RCL value to 20 kΩ. In operation, the equations for setting the peak currents follow.

For buck/charge mode, the equations are

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

For boost/recycle mode, the equation is

<!-- formula-not-decoded -->

where:

VCL (BUCK) = 300 mV typical.

VNC (BUCK) = 450 mV typical.

VCL (BOOST) = 500 mV typical.

IPK = peak inductor current.

IVL(NEG) = valley inductor current.

ICL = 20 µA, typical.

RCL = 20 kΩ.

The ADP1974 is designed so that the peak current limit is the same in both the buck mode and boost mode of operation. A tolerance of 1% or better for the RCL and RS resistors is recommended.

## Soft Start Capacitor (CSS)

The ADP1974-EVALZ comes with a 1 nF capacitor on the evaluation board.

A CSS capacitor is not required for the ADP1974. When the CSS capacitor is not used, the internal 5 µA (typical) current source pulls the SS pin voltage to VREG, and there is no soft start control. Use the following equation to calculate the delay time before switching is enabled (tREG):

<!-- formula-not-decoded -->

where:

ISS = 5 µA, typical.

CSS = soft start capacitor value.

During soft start, the ADP1974 operates in asynchronous mode, and the synchronous FET is not driven. After the soft start period is completed (SS &gt; 4.5 V), the ADP1974 switches to full synchronous mode.

13517-015

Figure 15. Soft Start Diagram

<!-- image -->

## APPLICATION SPECIFIC ADP1974 CONTROL

When integrated in a battery test solution, the ADP1974 can be controlled with external control signals from other devices in the application. The FAULT pin allows an external device to signal the ADP1974 when an external fault occurs. The COMP pin allows an external device to control the PWM output signals on the DH and DL pins. The SYNC and SCFG pins can be used to synchronize the ADP1974 to an external clock signal or to implement the ADP1974 as a master clock. The EN and MODE pins provide logic control to turn the ADP1974 on or off and to transition the system between boost/recycle mode and buck/charge mode.

## EVALUATION BOARD HARDWARE

## TYPICAL APPLICATION CIRCUIT

Figure 16. ADP1974 Typical Application Circuit

<!-- image -->

Table 1. Input Pins that Require External Power Supplies or External Control Signals

| PowerSupply | Connector | VoltageRange(V) | Purpose |
| - | - | - | - |
| V IN 1 | VIN | 6 to 60 | Supplies power to the ADP1974 internal control circuitry. |
| V EN 1 | EN | 0 to 60 | Supplies logic signal to enable operation of the ADP1974. |
| V MODE 1 | MODE | 0 to 5.5 | Supplies logic signal to select boost/recycle mode or buck/charge mode. |
| V FAULT 2 | FAULT | 0 to 60 | Supplies the signal to indicate when a fault condition has occurred in the application external to the ADP1974. |
| V COMP 3 | COMP | 0.5 to 5.0 | Supplies the error signal that is compared internally to the liner ramp to produce the PWMsignal. |
| V SYNC | SYNC | 0 to 5.5 | Supplies the external synchronization waveform when the ADP1974 is a slave device, and SYNC is configured as an input. |

Table 2. Output Pins to Observe with Ammeter or Oscilloscope

| Output Signal | Connector | Signal | Recommended Equipment | Expected Measurement |
| - | - | - | - | - |
| V VREG 1 | VREG | 5V dc | Ammeteroroscilloscope | WhenV IN > 6V,V VREG rises to 5V. |
| V DL | DL | 0VtoVREGsquarewave | Oscilloscope | When MODEis logic low, a square wave is visible on DH. When MODEis logic high, DL is complementary to DH. |
| V DH | DH | 0VtoVREGsquarewave | Oscilloscope | When MODEis logic high, a square wave is visible on DL. When MODEis logic low, DHis complementary to DL. |
| V SYNC | SYNC | 0VtoVREGsquarewave | Oscilloscope | WhenSYNCisconfiguredas an output, the SYNCpinoutputs a clock signal programmed by R FREQ . |
| I CL | CL | Magnitude dependent on R S triangle wave | Oscilloscope | The current rises and falls with the duty cycle of DHand DL. |

## EVALUATION BOARD SCHEMATIC AND LAYOUT SCHEMATIC

Figure 17. ADP1974 Evaluation Board Schematic

<!-- image -->

13517-017

## PCB LAYOUT

Figure 18. ADP1974 Evaluation Board PCB Top Layer

<!-- image -->

13517-019

<!-- image -->

Figure 19. ADP1974 Evaluation Board PCB Inner Layer 2

Figure 20. ADP1974 Evaluation Board PCB Inner Layer 1

<!-- image -->

Figure 21. ADP1974 Evaluation Board PCB Bottom Layer

<!-- image -->

## ORDERING INFORMATION BILL OF MATERIALS

Table 3.

| Qty | Reference Designator | Description | Manufacturer 1 | Part Number |
| - | - | - | - | - |
| 1 | U1 | ADP1974 buck or boost, PWMcontroller | Analog Devices, Inc. | ADP1974ARUZ-RL |
| 2 | CDL, CDH | Bypass capacitors for logic DL and DHpins, 1000 pF, 10V, 0805 | Kemet | C0805C102K8RACTU |
| 2 | RDL, RDH | Signal integrity resistor, 20 Ω, 0805, ±1% | Vishay Dale | CRCW080520R0FKEA |
| 1 | CVREG | Bypass capacitor for internal LDO, 1 µF, 6.3 V, 0805 | TDK Corporation | CGJ4J2X7R0J105K125AA |
| 1 | CVIN1 | Input voltage bypass capacitor, 4.7 µF, 100V, 10%,X7S, 1210 | TDK Corporation | C3225X7S2A475K200AB |
| 1 | CVIN2 | Input voltage bypass capacitor | Open |  |
| 1 | CSYNC | SYNC pin bypass capacitor, 0.1 µF, 6.3 V, 0805 | Kemet | C0805C104K9RACTU |
| 1 | RSYNC | SYNC pin resistor, 1 kΩ, 0805, ±1% | Vishay Dale | CRCW08051K00FKEA |
| 1 | RDT | DT pin resistor, 10 kΩ, 0805, ±1% | Vishay Dale | CRCW080510K0FKEA |
| 1 | RCL | Current-limit offset sense resistor, 20 kΩ, 0805, ±1% | Vishay Dale | CRCW080520K0FKEA |
| 1 | RS | Current-limit set resistor | Open |  |
| 1 | RSCFG | Synchronization pin control resistor | Open |  |
| 3 | CSCFG,CDMAX, CDT | SCFG, DMAX,andDTpinbypasscapacitors, 47pF, 50V, 0805 | Kemet | C0805C470J5GACTU |
| 1 | RFREQ | Frequency set resistor, 100 kΩ, 0805, ±1% | Vishay Dale | CRCW0805100KFKEA |
| 1 | RDMAX | Maximum duty cycle set resistor | Open |  |
| 1 | CSS | External soft start capacitor, 1000 pF | Kemet | C0805C102K8RACTU |
| 4 | VIN, GND1, GND2, CL | Test point loop connectors | Aavid Thermalloy | 125800D00000G |
| 2 | EN, MODE | Headers, 0.100 inches, single, straight, 3-pin | Sullins Connector Solutions | PBC03SAAN 2 |
| 8 | VREG, DL, DH, DLR, DHR, COMP, | PC test point, compact | Keystone Electronics | 5007 |
| 2 | EN, MODE | Connector, jumper, shorting, gold | Sullins Connector Solutions | SSC02SYAN |

1  Equivalent substitutions may be made for all passive components and connectors.

2  Alternatively, PBC36SAAN can be purchased and cut as necessary.

## RELATED LINKS

| Resource | Description |
| - | - |
| ADP1974 | Buck or boost, PWMcontroller for battery test solutions |
| AD8450 | Precision analog front end and controller for battery test/formation systems |

UG-883

NOTES

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer  agrees  to  return  to  ADI  the  Evaluation  Board  at  that  time.  LIMITATION  OF  LIABILITY . THE  EVALUATION  BOARD  PROVIDED  HEREUNDER  IS  PROVIDED 'AS  IS'  AND  ADI  MAKES  NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2015  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks  are  the  property  of  their  respective  owners. UG13517-0-10/15(0)

<!-- image -->