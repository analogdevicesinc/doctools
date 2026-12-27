<!-- lastmod 2020-10-01 -->
<!-- image -->

## DESCRIPTION

Demonstration Circuit 3018A features the LTC ® 3311S 12.5A,  low  voltage,  synchronous  step-down  Silent Switcher ®  2 operating as a 2MHz 3.3V to 1.2V 12.5A buck regulator . The LTC3311S supports output voltages from 0.5V to V IN  with operating frequencies from 500kHz up to 5MHz. The LTC3311S is a compact, ultralow emission, high efficiency, and high speed synchronous monolithic step-down switching regulator . The integrated bypass capacitors optimize all the fast current loops and make it easier to minimize EMI/EMC emissions by reducing layout sensitivity. Fast minimum on-time of 35ns enables high VIN  to low V OUT  conversion at high frequency.

DC3018A is set up to run in forced continuous mode with a 2MHz switching frequency but can be configured to pulse skip mode or different switching frequencies. RT is connected to VIN which sets the MODE/SYNC pin as an input and allows the LTC3311S to sync from an external clock. Connecting the MODE/SYNC pin to VIN sets the mode to pulse skip mode and connecting the MODE/SYNC pin to GND sets the mode to forced continuous mode. The Efficiency vs Load graph shows the efficiency and

## PERFORMANCE SUMMARY

## [DEMO MANUAL DC3018A](https://www.analog.com/DC3018A?doc=DC3018A.pdf)

## LTC3311S 3.3V to 1.2V at 12.5A, 2MHz Low EMI Buck Regulator in a 1.17cm 2  Solution

the power loss of the circuit with a 3.3V input in forced continuous mode operation.

The DC3018A also has an EMI filter to reduce conducted EMI. This EMI filter can be included by applying the input voltage at the VIN EMI terminal. The EMI performance of the board is shown in the EMI Test Results section. The red lines in the EMI performance graphs illustrate the CISPR25 Class 5 peak limits for the conducted and radiated emission tests.

The LTC3311S data sheet gives a complete description of the part, operation and application information. The data sheet must be read in conjunction with this demo. The LTC3311S is assembled in a 3mm × 3mm LQFN package with exposed pads for low thermal resistance. The layout recommendations for low EMI operation and maximum thermal performance are available in the data sheet section Low EMI PCB Layout.

[Design files for this circuit board are available.](https://www.analog.com/en/design-center/evaluation-hardware-and-software/evaluation-boards-kits/DC3018A.html#eb-documentation?doc=DC3018A.pdf)

All registered trademarks and trademarks are the property of their respective owners.

## Specifications are at T A  = 25°C

| PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - |
| Input Voltage Range |  | 2.25 |  | 5.5 | V |
| V OUT Voltage Range* |  | 1.176 | 1.2 | 1.224 | V |
| OUTPUT Current | V IN > 3V |  |  | 12.5 | A |
| Switching Frequency |  | 1.8 |  | 2.2 | MHz |
| Minimum On-Time |  |  | 35 | 60 | ns |

## QUICK START PROCEDURE

Demonstration circuit 3018A is easy to set up and evaluate the performance of the LTC3311S. Refer to Figure 1 for proper measurement equipment setup and follow the procedure below:

NOTE: For accurate V IN , V OUT  and efficiency measurements, measure V IN  at the VIN SNSE and GND SNSE turrets and V OUT  at the VOUT SNSE and GND SNSE turrets as illustrated as VM1 and VM2 in Figure 1. When measuring the input or output voltage ripple, care must be taken to avoid a long ground lead on the oscilloscope probe. Measure the output voltage ripple by touching the probe tip directly across the output turrets or to TP1 as shown in Figure 2.

1. Set the JP1 Jumper to the HI position.
2. With power off, connect the input power supply to VIN and GND. If the input EMI filter is desired, connect the input power supply to VIN EMI and GND.
3.  Slowly increase PS1 to 1V. If AM1 reads less than 20mA, increase PS1 to  3.3V.  Verify  that  VM1  reads  3.3V and VM2 reads 1.2V. Record VM1, VM2, VM3 AM1 and AM2. Connect an oscilloscope voltage probe as shown in Figure 2. Set Channel to AC-coupled, voltage scale to 20mV and time base to 10μs. Record V OUT ripple voltage. Verify that PGOOD voltage is above 3V. Calculate die temperature using formula below:

<!-- formula-not-decoded -->

4. Increase the  load  by  1A  intervals  up  to  12A  and  observe the voltage output regulation, ripple voltage, and the voltage  on  the  SSTT  turret.  Observe  the  switching waveform by contacting a second voltage probe, set to 1V scale, to the SW node of UI pins 6, 7, 8 and 9 as shown in Figure 1.
5. If pulse skip mode is desired, set PS1 to 0V. Install a 100k resistor  in  the  R3  location  and  remove  R6  or  short the MODE/SYNC turret to VIN. Repeat steps 1 through 4. In step 4 observe that the switching waveform is now operating in pulse skip mode at low currents.
6. To  change  the  frequency,  remove  R4  and  R6  if  installed. Install  the  desired  RT  resistor  in  the  R7  location. Note, the MODE/SYNC pin is an output when R4 is installed and the MODE/SYNC pin should have high impedance to GND and VIN. Size the inductor, output capacitors and compensation components to provide the desired inductor ripple and a stable output. Refer to  the  LTC3311S  data  sheet  and  L TPowerCAD  for  more information on choosing the required components.
7. To test the transient response with a base load, add the desired resistor to produce a minimum load between VOUT and I\_STEP turrets (RL shown on Figure 1). Note  that  the  total  load  resistance  will  be  RL  plus R14 (50mΩ). Adjust a signal generator with a 10ms period, 10% duty cycle and an amplitude from 1V to 2V to start.
8.  Measure the I\_STEP voltage to observe the current, VI\_STEP/50mΩ. Adjust the amplitude of the pulse to provide the desired transient. Adjust the rising and falling edge of the pulse to provide the desired ramp rate.  Figure  3  shows  a  load  step  from  2.5A  (RL  = 0.43Ω) to 8A. Refer to the following equations:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

9.  Turn off PS1 and Load. Remove all connections to demo board.

## QUICK START PROCEDURE

Figure 1. Test Setup for the DC3018A Demo board

<!-- image -->

Figure 2. Technique for Measuring Output Ripple and Step Response

<!-- image -->

## QUICK START PROCEDURE

## Load Transient Response Forced Continuous Mode

Figure 3. Technique for Measuring Load Step Response

<!-- image -->

## CIRCUIT SCHEMATIC

<!-- image -->

4

6

9

dc3018a CS01b

## BOARD PHOTO

<!-- image -->

## EMI TEST RESULTS

## Conducted EMI Performance (CISPR25 Conducted Emission Test with Class 5 Peak Limits)

<!-- image -->

Radiated EMI Performance (CISPR25 Radiated Emission Test with Class 5 Peak Limits)

<!-- image -->

Radiated EMI Performance (CISPR25 Radiated Emission Test with Class 5 Peak Limits)

<!-- image -->

## THEORY OF OPERATION

## Introduction to the DC3018A

The  DC3018A  demonstration  circuit  features  the LTC3311S, a low voltage synchronous step-down Silent Switcher . The LTC3311S is a monolithic, constant frequency, current mode step-down DC/DC converter. An oscillator , with frequency set using a resistor on the RT pin, turns on the internal top power switch at the beginning of each clock cycle. Current in the inductor then increases until the top switch comparator trips and turns off the top power switch. The peak inductor current at which the top switch turns off is controlled by the voltage on the internal ITH node. The error amplifier servos the ITH node by comparing the voltage on the VFB pin with an internal 500mV reference. When the load current increases, it causes a reduction in the feedback voltage relative to the reference leading the error amplifier to raise the ITH voltage until the average inductor current matches the new load current. When the top switch turns off, the synchronous power switch turns on until the next clock cycle begins or the inductor current falls to zero. If overload conditions result in excessive current flowing through the bottom switch, the next clock cycle will be delayed until the switch current returns to a safe level.

If the EN pin is low, the LT3311S is in shutdown and in a low quiescent current state. When the EN pin is above its threshold, the switching regulator will be enabled.

The MOD/SYNC pin synchronizes the switching frequency to an external clock, is a clock output or sets the PWM mode. The PWM modes of operation are either pulse skip or forced continuous. See the LTC3311S data sheet for more detailed information.

The maximum allowable operating frequency is influenced by the minimum on time of the top switch, the ratio of V OUT  to V IN  and the available inductor values. The maximum allowable operating frequency may be calculated using a minimum t ON  of 35ns in the formula below.

<!-- formula-not-decoded -->

Select an operating switching frequency below f SW(MAX) . Typically, it is desired to obtain an inductor current of 30% of the maximum LTC3311S operating load, 12.5A. Use the formulas below to calculate the inductor value to obtain a 30% (3.75A) inductor ripple for the operating frequency.

<!-- formula-not-decoded -->

When determining the compensation components, C4, C10,  C11  and  R12,  controlling  the  loop  stability  and transient response are the two main considerations. The LTC3311S has been designed to operate at a high bandwidth for fast transient response capabilities. This reduces output capacitance required to meet the desired transient response. The mid-band gain of the loop increases with R12 and the bandwidth of the loop increases with decreasing C11. C4 along with R4 provides a phase lead which will improve the phase margin. C10 along with R12 provide a high frequency pole to reduce the high frequency gain.

Loop stability is generally measured using the Bode plot method of plotting loop gain in dB and phase in degrees. The 0dB crossover frequency should be less than 1/6 of the operating frequency to reduce the effects of added phase shift of the modulator . The control loop phase margin goal should be 45° or greater and a gain margin goal of 8dB or greater .

## PARTS LIST

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components |
| 1 | 2 | C2, C3 | CAP ., 22µF, X5R, 25V, 20%, 0805 | AVX, 08053D226MAT2A |
| 2 | 1 | C4 | CAP ., 6.8pF, C0G, 50V, ±0.25pF, 0402 | MURATA, GJM1555C1H6R8CB01D |
| 3 | 3 | C5, C6, C8 | CAP ., 47µF, X5R, 6.3V, 20%, 0805, AEC-Q200 | MURATA, GRT21BR60J476ME13L |
| 4 | 1 | C9 | CAP ., 0.033µF, X7R, 25V, 10%, 0402 | WURTH ELEKTRONIK, 885012205053 |
| 5 | 1 | C11 | CAP ., 470pF, C0G, 50V, 5%, 0402, AEC-Q200 | TDK, CGA2B2C0G1H471J050BA |
| 6 | 1 | L1 | IND., 0.1µH, PWR, SHIELDED, 20%, 25.8A, 1.8mΩ, 4.3x4.3mm, XEL4030, AEC-Q200 | COILCRAFT , XEL4030-101MEB |
| 7 | 1 | R9 | RES., 140k, 1%, 1/16W, 0402, AEC-Q200 | VISHAY, CRCW0402140KFKED |
| 8 | 1 | R10 | RES., 100k, 1%, 1/16W, 0402, AEC-Q200 | VISHAY, CRCW0402100KFKED |
| 9 | 1 | R12 | RES., 15k, 1%, 1/16W, 0402 | VISHAY, CRCW040215K0FKED |
| 10 | 1 | U1 | IC, LOW VOLTAGE SYN. STEP-DOWN REG, LQFN-18 | ANALOG DEVICES, LTC3311SEV#PBF |
| Additional Demo Board Circuit Components | Additional Demo Board Circuit Components | Additional Demo Board Circuit Components | Additional Demo Board Circuit Components | Additional Demo Board Circuit Components |
| 1 | 2 | C1, C18 | CAP ., 470µF, TANT , POSCAP , 6.3V, 20%, 7343, 18mΩ, TPE | PANASONIC, 6TPE470MI |
| 2 | 2 | C7, C15 | CAP ., 0.1µF, X5R, 25V, 10%, 0402 | AVX, 04023D104KAT2A |
| 3 | 0 | C10, C12 | CAP ., OPTION, 0402 |  |
| 4 | 4 | C13, C14, C16, C17 | CAP ., 10µF, X5R, 10V, 20%, 0603 | AVX, 0603ZD106MAT2A |
| 5 | 2 | C19, C20 | CAP ., 0.22µF, X7R, 16V, 10%, 0402, AEC-Q200 | MURATA, GCM155R71C224KE02D |
| 6 | 1 | C21 | CAP ., 1µF, X5R, 10V, 20%, 0402 | MURATA, GRM153R61A105ME95D |
| 7 | 2 | C22, C23 | CAP ., 0.1µF, X7S, 16V, 10%, 0201 | MURATA, GRM033C71C104KE14D |
| 8 | 1 | L2 | IND., 100Ω AT 100MHz, FERRITE BEAD, 25%, 8A, 6mΩ, 1812 | WURTH ELEKTRONIK, 74279226101 |
| 9 | 1 | Q1 | XSTR., MOSFET, N-CH, 40V, 14A, DPAK (TO-252) | VISHAY, SUD50N04-8M8P-4GE3 |
| 10 | 1 | R1 | RES., 1M, 1%, 1/16W, 0402, AEC-Q200 | VISHAY, CRCW04021M00FKED |
| 11 | 1 | R2 | RES., 249k, 1%, 1/16W, 0402, AEC-Q200 | VISHAY, CRCW0402249KFKED |
| 12 | 0 | R3, R5, R7 | RES., OPTION, 0402 |  |
| 13 | 2 | R4, R13 | RES., 0Ω, 1/16W, 0402, AEC-Q200 | VISHAY, CRCW04020000Z0ED |
| 14 | 2 | R6, R11 | RES., 100k, 5%, 1/16W, 0402, AEC-Q200 | VISHAY, CRCW0402100KJNED |
| 15 | 1 | R8 | RES., 20Ω, 1%, 1/16W, 0402, AEC-Q200 | VISHAY, CRCW040220R0FKED |
| 16 | 1 | R14 | RES., 0.05Ω, 1%, 10W, 2818, AEC-Q200, METAL, HP | VISHAY, WSHP2818R0500FEA |
| 17 | 1 | R15 | RES., 10k, 5%, 1/16W, 0402, AEC-Q200 | VISHAY, CRCW040210K0JNED |
| Hardware: For Demo Board Only | Hardware: For Demo Board Only | Hardware: For Demo Board Only | Hardware: For Demo Board Only | Hardware: For Demo Board Only |
| 1 | 10 | E1-E3, E5, E12, E14-E17, E20 | TEST POINT , TURRET , 0.064" MTG. HOLE, PCB 0.062" THK | MILL-MAX, 2308-2-00-80-00-00-07-0 |
| 2 | 6 | E4, E7, E10, E13, E18, E21 | TEST POINT , TURRET , 0.094" MTG. HOLE, PCB 0.062" THK | MILL-MAX, 2501-2-00-80-00-00-07-0 |
| 3 | 5 | E6, E8, E9, E11, E19 | CONN., BANANA JACK, FEMALE, THT , NON-INSULATED, SWAGE, 0.218" | KEYSTONE, 575-4 |
| 4 | 1 | JP1 | CONN., HDR, MALE, 1x3, 2mm, VERT , ST , THT | WURTH ELEKTRONIK, 62000311121 |
| 5 | 4 | MP1-MP4 | STANDOFF , NYLON, SNAP-ON, 0.50" | KEYSTONE, 8833 |
| 6 | 1 | XJP4 | CONN., SHUNT, FEMALE, 2 POS, 2mm | WURTH ELEKTRONIK, 60800213421 |

## SCHEMATIC DIAGRAM

<!-- image -->

<!-- image -->

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device. Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONL Y. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer , assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer , their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer . Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT . ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT , OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT . Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW . This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

<!-- image -->

<!-- image -->