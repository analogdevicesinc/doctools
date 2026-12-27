<!-- lastmod 2024-03-14 -->
<!-- image -->

## General Description

Evaluation  Board  EVAL-LT8374-1-AZ  is  a  synchronous step-down LED driver featuring the LT®8374-1. It drives up  to  15V  of  LEDs  at  1A  when  the  EMIVIN  terminal  is between 18V and 47V. EVAL-LT8374-1-AZ runs at 2MHz switching frequency  and  features  options  for  spread spectrum modulation (SSFM) or external synchronization.

The LT8374-1 has an input voltage range of 6.5V to 60V. It  features  60V  synchronous  internal  power  switches  for high  efficiency  and  small  solution  size.  The  switching frequency of LT8374-1 is fixed at 2MHz, and the device can  be  synchronized  with  an  external  clock  source  or configured  with  internal  SSFM  for  low  EMI.  With  SSFM enabled,  LT8374-1  modulates  its  switching  frequency between 2MHz and 2.5MHz to reduce switching emissions.  EVAL-LT8374-1-AZ  includes  a  SYNC/SSFM jumper  to  configure  the  LT8374-1  for  either  external synchronization, SSFM, or set to normal operation.

The LT8374-1 can be analog dimmed by applying a DC voltage between 1.25V and 250mV to the CTRL pin. An internal  20μA  current  source  allows  for  a  single  resistor connected  between  CTRL  pin  and  GND  to  provide  this voltage. Alternatively, the LT8374-1 can be analog dimmed by applying a 15kHz to 200kHz PWM signal with a duty cycle between 12.5% to 62.5% to the CTRL pin. For higher-resolution  LED  brightness  control,  a  100Hz  to 200Hz PWM signal can be applied to the CTRL pin.

Small  ceramic  input  and  output  capacitors  are  used  to save space and cost. This evaluation board is designed with high frequency capacitors placed close to the IC's VIN pins  to  form  a  compact  switching  hotloop  for  best  EMI performance. Ferrite bead filters placed at the input and output help further reduce switching emissions. For best

## Performance Summary TA = 25°C

| PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - |
| EMIVIN Input Voltage Range | Operating | 18 |  | 47 | V |
| Switching Frequency (f SW ) | JP1 = NO SSFM/SYNC | 2000 | 2000 | 2000 | kHz |
| Switching Frequency (f SW ) | JP1 = SSFM ON | 2000 |  | 2500 | kHz |
| LED Current (I LED ) | R1 = 0.1Ω, 18V < EMIVIN < 47V, V LED ≤ 15V |  | 1 |  | A |
| OPENLED Voltage (V OVP ) | R9 = 316k |  | 20 |  | V |
| Typical Efficiency | EMIVIN = 24V, V LED = 15V, I LED = 1 A |  | 91 |  | % |

## 60V 1.2A Synchronous Step-Down LED Driver

efficiency, the EMI filters at the input and output can be removed. Please follow the recommended layout and the four-layer PCB thickness of EVAL-LT8374-1-AZ for optimal performance.

The  LT8374-1  features  overvoltage  protection  (OVP) which  uses  the  IC's  constant  voltage  regula tion  loop  to regulate the output to approximately 20V in the case of an OPENLED event. A single resistor connecting VOUT to FB provides  this  regulation  setpoint.  Both  LED  current  and output  overvoltage  protection  (OVP)  can  all  be  adjusted with simple modifications to EVAL-LT8374-1-AZ.

The LT8374-1 also features optional internal compensation options for reduced component-count designs. To utilize the internal compensation options, the external compensation components must be removed and the VC pin must be left floating. With external compensation  components  removed,  the  CAP  pin  can either  be  left  floating  or  connected  to  GND  to  select between  the  two  internal  compensation  options.  EVALLT8374-1-AZ is configured with optimized external compensation network by default and includes a jumper for selecting between  the  two  internal and  external compensation configurations.

The LT8374-1 datasheet gives a complete description of the device, its operation, and applications information. The datasheet  must  be  read  in  conjunction  with  this  demo manual  for  evaluation  board  EVAL-LT8374-1-AZ.  The LT8374-1 is assembled in a 16-lead plastic QFN package with  a  thermally-enhanced  exposed  ground  pad.  Proper board layout is essential for maximum performance. See the datasheet sect ion 'Designing the Printed Circuit Board'.

Design files for this circuit board are available.

## Quick Start Procedure

Demonstration circuit EVAL-LT8374-1-AZ is easy to set up to evaluate the performance of the LT8374-1. See Figure 1 for proper measurement equipment setup and use the following procedure:

1. With power off, connect an input power supply between the EMIVIN and GND turrets. Connect a string of LEDs that will run with forward voltage less than or equal to 15V at 1A between the LED+ and LED- turrets on the PCB as shown in Figure 1.
2. Set JP2 jumper to EXT COMP to enable the external compensation components populated on EVAL-LT8374-1-AZ. To use internal compensation settings, external components must be removed.
3. Set JP1 to NO SSFM/SYNC to run at 2MHz fixed switching frequency, or to SSFM ON for 2MHz to 2.5MHz modulated switching frequency for improved in EMI performance.
4. Turn the input power supply and slowly increase the voltage to 24V

Note:  Ensure that the input voltage applied to EVAL-LT8374-1-AZ is always within the range specified in the performance summary table.

5. Observe the LED string running at the programmed LED current of 1A.
6. LED brightness can be adjusted by applying a voltage at the CTRL turret

ANALOG DIMMING (Method 1): Applying a DC voltage between 0.25V and 1.25V to the CTRL pin will adjust the DC level of LED current. Refer to 'LED Current (Analog CTRL)' in the Typical Performance Characteristics section of the LT8374-1 datasheet for the relationship of V(ISP-ISN) to VCTRL. An internal 20µA current source allows for a single resistor from CTRL pin to GND to set VCTRL. Up to 20:1 Analog Dimming advised.

ANALOG DIMMING (Method 2): Applying an external PWM signal between 15kHz to 200kHz with variable duty cycle from 12.5% to 62.5% to the CTRL pin will adjust the DC level of LED current. Refer to 'LED Current (Digital CTRL)' in the Typical Performance Characteristics of the LT8374 -1 datasheet for the relationship of V(ISP-ISN) to CTRL duty cycle. Up to 20:1 Analog Dimming advised

PWM DIMMING: Applying an external PWM signal under 10kHz with variable duty cycle to the CTRL pin with allow the LED brightness to be controlled by delivering pulses of current to the LEDs. Lower PWM dimming frequencies allow for higher achievable dimming ratios while maintaining output regulation. EVAL-LT8374-1-AZ can achieve up to 1000:1 dimming ratios with 100Hz PWM dimming signal.

Figure 1. EVAL-LT8374-1-AZ Board Connections

<!-- image -->

## 60V 1.2A Synchronous

## Step-Down LED Driver

## Table 1. SYNC/SPRD Jumper (JP1) Setting

| SHUNT POSITION | SYNC/SPRD PIN CONNECTION | SWITCHING FREQUENCY |
| - | - | - |
| 1-2* | INTV CC | SSFM ON |
| 3-4 | External Connection | EXTERNAL SYNC |
| 5-6 | GND | No SYNC / SSFM OFF |

*Default position

## Table 2. Compensation Jumper (JP2) Setting

| SHUNT POSITION | CAP PIN CONNECTION | COMPENSATION SELECTION |
| - | - | - |
| 1-2* | INTV CC | External Compensation Network |
| 3-4 | Floating | Internal Compensation (28k + 1nF) |
| 5-6 | GND | Internal Compensation (19k + 220pF) |

## Typical Performance

(VIN =24V, VLED = 15V, ILED = 1A, SSFM = ON, TA = 25°C unless otherwise noted)

Figure 2. Evaluation Board Thermal Image

<!-- image -->

## 60V 1.2A Synchronous

## Step-Down LED Driver

## Typical Performance

(VIN =24V, VLED = 15V, ILED = 1A, SSFM = ON, TA = 25°C unless otherwise noted)

<!-- image -->

Figure 3. External PWM Dimming

<!-- image -->

Figure 5. Peak Conducted Emissions (Voltage Method)

<!-- image -->

Figure 7. Peak Radiated Emissions (ALSE Method)

<!-- image -->

Figure 4. Efficiency vs. Input Voltage

Figure 6. Average Conducted Emissions (Voltage Method)

<!-- image -->

Figure 8. Average Radiated Emissions (ALSE Method)

<!-- image -->

## 60V 1.2A Synchronous

## Step-Down LED Driver

## Bill of Materials

| ITEM | QTY | REFERENCE | DESCRIPTION | MANUFACTURER PART # |
| - | - | - | - | - |
| REQUIRED CIRCUIT COMPONENTS | REQUIRED CIRCUIT COMPONENTS | REQUIRED CIRCUIT COMPONENTS | REQUIRED CIRCUIT COMPONENTS | REQUIRED CIRCUIT COMPONENTS |
| 1 | 1 | C7 | CAP.,4.7uF,X5R,50V,10%,0805,AEC-Q200 | TDK, CGA4J3X5R1H475K125AB |
| 2 | 1 | C9 | CAP.,2.2uF,X5R,6.3V,20%,0402,AEC-Q200 | TAIYO YUDEN, JMK105BJ225MVHF |
| 3 | 1 | C10 | CAP.,1uF,X7R,50V,10%,0805,AEC-Q200 | MURATA, GCM21BR71H105KA03L |
| 4 | 1 | C11 | CAP.,47pF,C0G/NP0,50V,5%,0402,AEC-Q200 | MURATA, GCM1555C1H470JA16D |
| 5 | 1 | C13 | CAP.,0.022uF,X7R,25V,10%,0402,AEC-Q200 | MURATA, GCM155R71E223KA55D |
| 6 | 1 | C14 | CAP.,2.2uF,X7R,25V,10%,0805,AEC-Q200 | TDK, CGA4J3X7R1E225K125AB |
| 7 | 1 | L1 | IND.,10uH,PWR,SHIELDED,20%,4A,76.9mOHMS, 2525CD, IHLE-5A Series,AEC-Q200 | VISHAY, IHLE2525CDER100M5A |
| 8 | 1 | R4 | RES.,10k OHMS,1%,1/16W,0402,AEC-Q200 | VISHAY, CRCW040210K0FKED |
| 9 | 1 | R9 | RES.,316k OHMS,1%,1/16W,0402,AEC-Q200 | VISHAY, CRCW0402316KFKED |
| 10 | 1 | R10 | RES.,0.10 OHM,1%,1/2W,0805,AEC-Q200 | PANASONIC, ERJ6DSFR10V |
| 11 | 1 | U1 | IC,LED DRIVER CTRLR,QFN-16 | ANALOG DEVICES, INC., LT8374RUFM-1#WPBF |
| OPTIONAL EMI FILTER COMPONENTS | OPTIONAL EMI FILTER COMPONENTS | OPTIONAL EMI FILTER COMPONENTS | OPTIONAL EMI FILTER COMPONENTS | OPTIONAL EMI FILTER COMPONENTS |
| 12 | 1 | C1 | CAP.,0.1uF,X7R,50V,10%,0402,AEC-Q200 | MURATA, GCM155R71H104KE02D |
| 13 | 1 | C2 | CAP.,1uF,X7R,50V,10%,0805,AEC-Q200 | MURATA, GCM21BR71H105KA03L |
| 14 | 1 | C5 | CAP.,22uF,ALUM POLY HYB,50V,20%,6.3x5.8mm,SMD,RADIAL,AEC-Q200 | PANASONIC, EEHZC1H220P |
| 15 | 1 | C16 | CAP.,0.1uF,X7R,25V,10%,0402,AEC-Q200 | MURATA, GCM155R71E104KE02D |
| 16 | 2 | FB1, FB2 | IND.,1k OHM@100MHz,FERRITE BEAD,25%,1.5A,150mOHMS,0805,AEC-Q200 | TDK, MPZ2012S102ATD25 |
| OPTIONAL ELECTRICAL COMPONENTS | OPTIONAL ELECTRICAL COMPONENTS | OPTIONAL ELECTRICAL COMPONENTS | OPTIONAL ELECTRICAL COMPONENTS | OPTIONAL ELECTRICAL COMPONENTS |
| 17 | 2 | C6, C15 | CAP., OPTION, 0805 |  |
| 18 | 2 | C8, C12 | CAP., OPTION, 0402 |  |
| 19 | 1 | D1 | DIODE,OPTION, SOD-323F |  |
| 20 | 5 | R2,R5,R6,R7,R8 | RES., OPTION, 0402 |  |
| 21 | 1 | R3 | RES., OPTION, 0805 |  |
| HARDWARE - FOR EVALUATION BOARD ONLY | HARDWARE - FOR EVALUATION BOARD ONLY | HARDWARE - FOR EVALUATION BOARD ONLY | HARDWARE - FOR EVALUATION BOARD ONLY | HARDWARE - FOR EVALUATION BOARD ONLY |
| 22 | 4 | E1,E2,E3,E4 | TEST POINT,TURRET,0.094" MTG. HOLE,PCB 0.062" THK | MILL-MAX, 2501-2-00-80-00-00-07-0 |
| 23 | 5 | E5,E6,E8,E9,E10 | TEST POINT,TURRET,0.064" MTG. HOLE,PCB 0.062" THK | MILL-MAX, 2308-2-00-80-00-00-07-0 |
| 24 | 2 | JP1,JP2 | CONN.,HDR,MALE,2x3,2mm,VERT,ST,THT | WURTH ELEKTRONIK, 62000621121 |
| 25 | 2 | XJP1,XJP2 | CONN.,SHUNT,FEMALE,2-POS,2mm | WURTH ELEKTRONIK, 60800213421 |

## 60V 1.2A Synchronous Step-Down LED Driver

## Schematic Diagram

## 60V 1.2A Synchronous Step-Down LED Driver

<!-- image -->

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 03/23 | Initial release | - |

<!-- image -->

Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

## 60V 1.2A Synchronous Step-

## Down LED Driver