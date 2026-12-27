<!-- lastmod 2021-04-07 -->
<!-- image -->

## DESCRIPTION

## WARNING!

Do not look directly at operating LED.

This circuit produces light that can damage eyes.

Demo  Circuit  1592A  is  a  Highly  Integrated  Portable Product  PMIC  with  a  pushbutton  controller,  two  LDOs, three  buck  converters,  a  Li-Ion  battery  charger,  and  a power  path  controller featuring  the  LTC3577-3  and LTC3577-4.  This  board  utilizes  a  DC590B,  USB  to  I 2 C interface  board,  to  control  the  LTC3577-3/LTC377-4 software control window.

## Demo Circuit 1592A-A/-B QUICK START GUIDE

## LTC3577-3 AND LTC3577-4 LTC3577-3 and LTC3577-4 Highly Integrated Portable Product PMIC

sequence and reset, and a 10 LED string controller with gradation  and  PWM  control.  The  three  buck  regulators and the LED Boost controller have adjustable slew rates for EMI reduction.

The LTC3577-3 and LTC3577-4 has a high temperature battery voltage reduction feature that reduces the battery voltage  under  high  temperature  conditions  to  improve safety and reliability.

Refer  to  the  LTC3577-3  and  LTC3577-4  datasheet  for more details on the electrical and timing specifications.

## Design  files  for  this  circuit  board  are  available.  Call the LTC factory.

The  LTC3577-3  and  LTC3577-4  are  PowerPath™  manager  with  automatic  load  prioritization,  battery  charger, Bat-Track™ controller, push button controlled power up

L , LTC, LTM, LT are registered trademarks of Linear Technology Corporation. PowerPath and Bat-Track are trademarks of Linear Technology Corporation. All other trademarks are the property of their respective owners.

## PERFORMANCE SUMMARY Specifications are at T A = 25°C

| PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - |
| Input Supply Range (V BUS ) |  | 4.35 |  | 5.5 | V |
| Absolute Wall Input Threshold (V W ) | V WALL Rising V WALL Falling | 3.1 | 4.3 3.2 | 4.45 | V V |
| DV CC Operating Voltage |  | 1.6 |  | 5.5 | V |
| DV CC UVLO (V DVCC,UVLO) |  | 1 | 1 | 1 | V |
| V BAT Regulated Output Voltage (V FLOAT ) | DC1592A-A (LTC3577-3) DC1592A-B (LTC3577-4) | 4.179 4.079 | 4.200 4.100 | 4.221 4.121 | V V |
| Constant Current Mode Charge Current (I CHRG ) | R PROG = 2K Ω , Input current limit = 1A | 465 | 500 | 535 | mA |
| V OUT UVLO | V OUT Falling V OUT Rising | 2.5 | 2.7 2.8 | 2.9 | V V |
| V OUT1 | 0 to 500mA |  | 1.8 |  | V |
| V OUT2 | 0 to 500mA |  | 3.3 |  | V |
| V OUT3 | 0 to 800mA |  | 1.2 |  | V |
| LDO1 | 0 to 150mA |  | 3.3 |  | V |
| LDO2 | 0 to 150mA |  | 1.2 |  | V |
| Full-Scale LED Current |  |  | 20 |  | mA |

<!-- image -->

## QUICK START PROCEDURE

Demo Circuit  1592  is  designed  to  be  used  with  a  USB input and/or a 5V adaptor input. Demo Circuit 1592 utilizes the DC590B, USB to I 2 C interface board, to control the LED boost driver, LDO enables, and buck modes. It is also  used  to  monitor  the  buck  and  LDO  outputs,  plus battery charger status. This circuit may be evaluated using a lithium ion battery or a battery simulator consisting  of  a  0V-5V,  3A  power  supply  and  a  3.6 Ω power resistor.

The DC1592 is easy to set up to evaluate the performance of the LTC3577-3 and LTC3577-4. Refer to X Figure 1 X and Figure  2  for  proper  measurement  equipment  setup and  follow  the  procedure  below  to  evaluate  using  the DC590B board:

NOTE. When measuring the input or output voltage ripple, care must be taken to avoid a long ground lead on the oscilloscope probe. Measure the input or output voltage ripple by touching the probe tip directly across the VUSB, WALL, or VOUT and GND terminals. See X Figure 2 X for proper scope probe technique.

1. Refer to the DC590B Quick Start Guide for QuikEval TM setup and software installation details.
2. Set the VCCIO jumper, JP6, on the DC590B board to the 3.3V position.

NOTE. The DVCC voltage level may be selected on the DC590B. This is done by setting the VCCIO jumper, JP6, on the DC590B board to one of the following settings: 3.3V, 5V, removed for 2.7V or set to external if an external supply is desired to be used.

3. Make  sure  the  USB  cable  is  connected  between  the computer and the DC590B controller board.
4. Set the jumpers on the DC1592 board to the following settings:
3. JP1. ILIM0 to '0' position.
4. JP2. ILIM1 to '0' position.
5. JP3. NTC to 'INT' position.
6. JP4. PWR\_ON CNTL to 'SW' position.
7. JP5. VINLDO2 to 'VOUT' position.
5. Connect DC1592 to the DC590B USB Serial Controller using  the  supplied  14-conductor  ribbon  cable  as shown in X Figure 1 X .
6. With  power  off,  connect  a  5V,  1A  power  supply  to VUSB  and GND with a series ammeter and a voltmeter as shown in X Figure 1 X .
7. Connect  a  battery  or  a  battery  simulator  set  to  3.6V between BAT   and  GND with a series  ammeter  and  a voltmeter as shown in X Figure 1 X .
8. Turn on and set the VUSB input power supply to 5V. The DC590B board gets its power from the USB cable.
9. Run the QuikEval.exe program. The LTC35773/LTC3577-4  control  window  (shown  in X Figure 3 X ) pops up.
13. NOTE. The Status indicators on the software control window may display 'N/A' when an I 2 C ACK was not received. This occurs when the part is in the power down (PDN) state or when DVCC is missing. Please refer to the LTC3577 datasheet for more information on the PDN state.
10. On  the  LTC3577-3/LTC3577-4  control  window,  select the PWR\_ON HI/LOW button. When 'HI' is indicated on the button, the PWR\_ON pin goes high and the LDO2, VOUT1, and VOUT2 outputs sequence up. VOUT POWER GOOD for each output is indicated on the STATUS section on the control window.
11. On  the  LTC3577-3/LTC3577-4  control  window,  select  the  EN3  HI/LOW  button.  When  'HI'  is  indicated on the button, the EN3 pin goes high and the VOUT3 powers up. VOUT POWER GOOD for VOUT3 is indicated on the STATUS section on the control window.
12. On  the  LTC3577-3/LTC3577-4  control  window,  select  the  BUCK1  through  BUCK3  MODE  buttons  to switch the bucks into Burst mode. Observe the output ripple  and  the  quiescent  current  before  and  after switching modes.
13. Select the desired BUCK SW SLEW RATE option button  to  switch  between  a  fast  rise-time  for  best  efficiency to a slower rise time with better EMI performance.
14. Set the LED DAC REG vertical slider to a desired current level. The LED current and the LED DAC register setting are displayed in the test boxes below the vertical slider. The LED full scale current (I LED(FS) ) for this circuit is 20mA.

<!-- image -->

<!-- formula-not-decoded -->

15. Select  the  LED  EN/DIS  button  to  turn  on  the  LEDs. Select the button again to turn off the LEDs.
16. Select the '460ms' GRADATION TIME option button then select the LED EN/DIS button. Observe how the LEDs turn on and off smoothly when the LED boost circuit is enabled and disabled.
17. Select  the  'PWM'  LED  MODE  option  button.  This allows the LED intensity to be adjusted with the PWM controls as well as the DAC register.
18. Set the 'PWM Numerator' and the 'PWM Denominator' vertical sliders to their maximum position. The hexadecimal  value  of  'F'  is  displayed  in  the  setting text boxes below the sliders. The PWM duty cycle and frequency  are  also  displayed  below  the  setting  text boxes.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

19. With the LED boost enabled, reduce the 'PWM Numerator' vertical slider while observing the LED intensity. Notice that the LEDs dim as the numerator is decreased.
20. Select a different 'PWM Clock Speed' option button and observe the PWM frequency changes accordingly.
21. Set  the  WALL  input,  PS1,  to  5V.  Observe  that  the input current is now coming from the WALL input instead of the VUSB input and VOUT.
22. Refer  to  the  'USING  THE  LTC3577-3/LTC3577-4 SOFTWARE' section for more information on how to
5. control  the  device  using  the  LTC3577-3/LTC3577-4 control window.
23. Set  the  'PWR\_ON CNTL' jumper, JP4, to the 'PB' position  to  power  up/down the device  with the ' ON ' pushbutton, PB1.
24. Depress  the  ' ON '  pushbutton,  PB1  (minimum  of 400ms). LDO2, VOUT1, and VOUT2 outputs sequence up.  If  EN3  HI/LOW  button  is  in  the  'HI'  position, VOUT3 will also power up. VOUT POWER GOOD for each output is indicated on the STATUS section on the control window.
25. Wait at least five seconds from depressing PB1, then depress the  'PWR\_ON'  pushbutton,  PB2.  LDO2, VOUT1, and  VOUT2 (VOUT3  if  powered  up)  outputs shutdown.
26. Again  depress  PB1,  the  ' ON '  pushbutton.  LOD2, VOUT1, and VOUT2 outputs sequence up.
27. Wait at least five seconds from depressing PB1, and then  depress  and  hold  PB1  for  at  least  14  seconds. PGOOD will transition low for 1.8ms to allow the microprocessor to reset.
28. The input current limit may be adjusted by changing the  'ILIM0'  and  'ILIM1'  jumpers,  JP1  and  JP2  respectively. See Table 1 for details.
29. Refer  to  the  LTC3577-3  and  LTC3577-4  datasheet for more details on how the LTC3577 operates.
30. When  done,  turn  off  all  loads  and  power  supplies and then close the LTC3577-3/LTC3577-4 control window.

<!-- image -->

Table 1. Input Current Limit Settings

| ILIM1 | ILIM0 | CURRENT LIMIT |
| - | - | - |
| 0 | 0 | 100mA (1X) |
| 0 | 1 | 1A (10X) |
| 1 | 0 | 0.5mA (SUSP) |
| 1 | 1 | 500mA (5X) |

Figure 1. Measuring Input or Output Ripple

<!-- image -->

## USING THE LTC3577-3/LTC3577-4 SOFTWARE

The LTC3577-3/LTC3577-4 program provides control of the  mode  and  slew  rate  of  the  buck  regulators.  It  also controls the intensity and slew rate of the LED boost controller  and  allows  the  user  to  view  the  contents  of  the status register.

VIEW LTC3577 PRODUCT PAGE button opens an internet browser and searches the Linear Technology Corporation web site for information on the LTC3577 when an internet connection is available.

<!-- image -->

REG0 through REG3 text box windows display the hexadecimal value that has been written to the corresponding registers of the LTC3577-3/LTC3577-4.

STATUS REG text box window displays the hexadecimal value that has been last read from the  LTC35773/LTC3577-4 status register.

BUCK1 through BUCK3 MODE select buttons are used to individually set each buck regulator into Pulse Skip Mode or Burst Mode for light loads.

BUCK  SW  SLEW  RATE option  buttons  are  used  to choose one of four slew rates for optimal EMI reduction or efficiency.

PWR\_ON  HI/LOW select button  is used  to  set the PWR\_ON pin high or low to turn on or off LDO2, VOUT1, and VOUT2.

EN3 HI/LOW select button is used to set the EN3 pin high or low to turn on or off VOUT3.

AUTO READ BACK ENABLED/DISABLED select button is used  to  automatically  update  the  status  register  every 250ms when enabled.  When  disabled  the  read  register may be updated by selecting the 'Read Back Status' button.

Read  Back  Status button  is  used  to  update  the  status register when selected.

AUTO  UPDATE  ENABLED/DISABLED select button  is used to automatically update the LTC3577-3/LTC3577-4 I 2 C  registers  when  any  of  the  Buck  or  LED  buttons  or sliders have been changed. When disabled the LTC35773/LTC3577-4 I 2 C registers may be updated by selecting the 'Update All Registers' button.

Update All Registers button is used to update all of the LTC3577-3/LTC3577-4 I 2 C write registers when selected.

LED EN/DIS select button is used to enable or disable the LED boost controller.

BOOST SW SLEW RATE FAST/SLOW button  is  used  to turn on and off the LED switch faster or slower for optimal efficiency or EMI reduction.

<!-- image -->

LED  MODE option  buttons  are  used  to  choose  one  of three Boost controller modes. CC Boost mode is a constant  current  mode  that  allows  the  LED  current  to  be controlled by the LED DAC REG vertical slider. HV Boost mode regulates the ILED pin to 0.8V to operate the Boost at a fixed voltage. HV Boost mode should not be enabled unless  the  demo  circuit  has  been  modified  to  support this  mode of operation. PWM mode allows the LED intensity  to  be  controlled  by  pulse  width  modulating  the LEDs  based  on  the  LED  DAC  REG,  PWM  Numerator, PWM Denominator, and PWM Clock Speed settings.

NOTE: When in CC Boost or HV Boost LED modes, the PWM controls are disabled.

GRADATION TIME option buttons set the desired time to gradate  up  to  or  down  from  the  selected  LED  intensity whenever the LED controller is enabled or disabled.

LED  DAC  REG vertical  slider  controls  the  LED  current from  20uA  to  20mA  in  64  logarithmic  steps.  The  LED intensity slider may be adjusted by clicking on the up or down arrows to increment or decrement by one LSB or by clicking and dragging the slide pointer. The hex code and LED current is displayed in the two text boxes below the slider.

PWM Clock Speed option buttons are used to select the PWM clock speed. The PWM clock speed is divided by the PWM denominator to determine the PWM frequency.

PWM Numerator vertical slider is used to select a PWM numerator value. The PWM numerator is divided by the PWM denominator to determine the PWM duty cycle.

PWM Denominator vertical slider is used select a PWM denominator  value.  The  PWM  denominator  is  used  in conjunction  with  the  PWM  numerator  to  determine  the PWM duty cycle and with the PWM clock speed to determine the PWM frequency.

STATUS indicators  display  the  charge,  NTC,  and  power status  determined  by  the  LTC3577-3/LTC3577-4  status register.

<!-- image -->

Figure 2. LTC3577-3/LTC3577-4 Software Control Window

<!-- image -->

TECHNOLOGY

## LTC3577-3 AND LTC3577-4

飞

<!-- image -->

## LTC3577-3 AND LTC3577-4

## Linear TechnologyCorp.

Parts List

BillOfMaterial

LTC3577EUFF-3/LTC3577EUFF-4

DemoCircuit:1592A-A/B,Sch.ReV-A

8/18/2009

| ltem Qty | Reference-Des | PartDescription | Manufacturer,Part# |
| - | - | - | - |
| REQUIREDCIRCUITCOMPONENTS: | 1 |  |  |
| 1 | C1 | CAP,CHIP,X7R,4.7uF,±10%,50V,1206 | MURATA,GRM31CR71H475KA12L |
| 2 | C2,C3,C10,C13,C15 | CAP,CHIP,X5R,10uF,±20%,6.3V,0603 | TDK,C1608X5R0J106M |
| 5 3 4 | C4,C5,C8,C9 | CAP,CHIP,X5R,1uF,±10%,6.3V,0402 | MURATA,GRM155R60J105KE15D |
| 4 | C6,C12 | CAP,CHIP,X5R,2.2uF,±10%,10V,0603 | MURATA,GRM188R61A225KE34D |
| 5 | 2 3 C11,C14,C16 | CAP,CHIP,COG,10pF,±5%,50V,0402 | MURATA,GRM155C1H100JZ01D |
| 6 1 | C17 | CAP,CHIP,X7R,0.1uF,±10%,16V,0402 | MURATA,GRM155R71C104KA88 |
| 7 | 1 C19 | CAP, CHIP,X5R, 22μF,±20%,6.3V,0805 | TAIYOYUDEN,JMK212BJ226MG |
| 8 | 1 C20 | CAP,CHIP,X7R,1uF,±10%,50V,1206 | MURATA,GRM31MR71H105KA88L |
| 6 | 1 C21 | CAP,CHIP,X7R,22nF,±10%,50V,0603 | MURATA,GRM188R71H223KA01 |
| 10 | 10 D1-D10 | DIODE,LED,HITE,SMT,1206 | NICHIA,NSSW100BT |
| 11 | 1 D12 | DIODE,SCHOTTKY,40V,1A,SOD-323 | ZETEX, ZLLS400 |
| 12 | 2 L1,L2 | IND, SMT,4.7μH,90mQ,±20%,1A,3.2mmX2.5mm | TOKO,1098AS-4R7M |
| 13 | 1 L3 | IND, SMT, 3.3qH, 53mΩ, ±20%,1.1A, 3.6mmX3.0mm | TOKO,1072AS-3R3M |
| 14 | 1 L4 | IND,SMT,10uH,200mQ,±20%,1.1A,4.4mmX4.4mm | COILCRAFT,LPS4018-103ML |
| 15 | 1 Q1 | MOSFET,30V,65mQ,3.5A,SOT23 | VISHAY,Si2306BDS-T1-E3 |
| 16 | 1 Q2 | MOSFET,-12V,35mQ,-5.3A,SOT-23 | VISHAY,Si2333DS |
| 17 | 1 R2 | RES,CHIP,6.2KQ,±5%,1/10W,0603 | VISHAY,CRCW06036K20JNED |
| 18 | 1 R3 | RES, CHIP, 2.1KQ,±1%,1/16W, 0402 | VISHAY,CRCW04022K10FKED |
| 19 | 1 R4 | RES,CHIP,2.00KQ,±1%,1/16W,0402 | VISHAY,CRCW04022K00FKED |
| 20 | 1 R18 | RES, CHIP, 20KQ, ±1%,1/16W,0402 | VISHAY,CRCW040220K0FKED |
| 21 | 2 R23,R32 | RES,CHIP,1.02MQ,±1%,1/16W,0402 | VISHAY,CRCW04021M02FKED |
| 22 | 2 R24,R33 | RES,CHIP,324KQ,±1%,1/16W,0402 | VISHAY,CRCW0402324KFKED |
| 23 | 2 R26,R35 | RES,CHIP,402KQ,±1%,1/16W,0402 | VISHAY,CRCW0402402KFKED |
| 24 | 3 R27,R29,R36 | RES,CHIP,806KQ,±1%,1/16W,0402 | VISHAY,CRCW0402806KFKED |
| 25 | 1 R30 | RES, CHIP, 649KQ, ±1%,1/16W,0402 | VISHAY,CRCW0402649KFKED |
| 26 | 1 R37 | RES, CHIP,10MQ,±1%,1/16W,0402 | VISHAY,CRCW040210M0FKED |
| 27 | 1 U1 (DC1592A-A) 1 U1 (DC1592A-B) | HighlyIntegratedPortableAutomotivePMIC4.2VVFLOAT Highly Integrated PortableAutomotivePMIC 4.1V VFLOAT | LINEARTECH.,LTC3577EUFF-3 LINEAR TECH.,LTC3577EUFF-4 |
| ADDITIONALDEMOBOARDCIRCUITCOMPONENTS |  |  |  |
| 1 | 1 C7 | CAP,CHIP,X5R,4.7uF,+/-10% 6.3V,0603 | TDK,C1608X5R0J475K |
| 2 | 1 C18 | CAP,CHIP,X7R,0.1uF,±10%,16V,0402 | MURATA,GRM155R71C104KA88 |
| 3 0 | C22(OPT) | CAP,CHIP,0603 |  |
| 5 | 1 D11 | DIODE,LED,GREEN,SMT,0603 | PANASONIC,LNJ336W83RA |
| 6 | 2 R1,R19 | RES, CHIP,1.0Q,±1%,1/16W,0402 | VISHAY,CRCW04021R00FKED |
| 7 | 2 R5,R15 | RES, CHIP,1KQ, ±1%,1/16W,0402 | VISHAY,CRCW04021K00FKED |
| 8 | 5 R6,R12,R14,R20,R21 | RES,CHIP,1.0MQ,±1%,1/16W,0402 | VISHAY,CRCW04021M00FKED |
| 6 | 3 R7,R10,R11 | RES, CHIP,0Q jumper, 1/16W,0402 | VISHAY,CRCW04020000Z0ED |
| 10 | 2 R8,R9 | RES, CHIP,100kQ, ±1%, 1/16W,0402 | VISHAY,CRCW0402100KFKED |
| 11 | 2 R13,R43 | RES, CHIP,10kQ, ±1%,1/16W,0402 | VISHAY,CRCW040210K0FKED |
| 12 | 2 R16,R17 | RES,CHIP,5.1kQ,±5%,1/16W,0402 | VISHAY,CRCW04025K10JNED |
| 13 | 5 R22,R25,R28R31R34 | RES,CHIP,20Q,±1%,1/16W,0402 RES, CHIP,0Q jumper, 1/8W, 0805 | VISHAY,CRCW040220R0FKED VISHAY,CRCW080520000Z0ED |
| 14 15 | 1 R38 0 R39-R42(OPT) | RES, CHIP,0402 |  |
| 16 | 1 Q3 | MOSFET,-12V,35mQ,-5.3A,SOT-23 | VISHAY,Si2333DS |
| 17 | 1 U2 | I2CEEPROM | MICROCHIP,24LC025-/ST |
| HARDWAREFORDEMOBOARDONLY: |  |  |  |
| 1 | 1 J1 | CONN,USB Mini-B | TYCO,1734035-2 |
| 2 | 0 J2 (OPT) | CONN,Battery | HIROSE,DF3-3P-2DSA |
| 3 | 1 J3 | CONN,I2CHEADER | MOLEX, 87831-1420 |
| 5 | 5 JP1-JP5 | 3PinJumper,2mm | SAMTEC,TMM-103-02-L-S |
| 6 | 5 JP1-JP5 | SHUNT,2mm | SAMTEC,2SN-KB-G |
| 7 | 2 PB1,PB2 | SWITCHPUSHBUTTON,MT | C&K,PTS635SL25SMTRLFS |
| 8 6 | 19 E1-E4,E12-E14,E16-E27 | TURRET,0.09DIA | MILL-MAX, 2501-2-00-80-00-00-07-0 MILL-MAX, 2308-2-00-80-00-00-07-0 |
|  | 9 E9-E11,E15,E28 | TURRET,0.061DIA |  |
| 10 | 4 MH1-MH4 | STAND-OFF, NYLON 0.375" tall(SNAP ON) | KEYSTONE,8832(SNAPON) |

<!-- image -->