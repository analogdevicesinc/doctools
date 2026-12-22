<!-- lastmod 2021-04-07 -->
## QUICK START GUIDE FOR DC989B-B

## DESCRIPTION

Demonstration  circuit  989B-B  is  a  single-output boost  converter,  it  features  tiny,  boost  controller LTC3872-1. The input voltage is from 3.0V to 4.5V without output de-rating. The supply has one output:  5V/2A MAX .  Minimum  input  voltage  is  2.75V. When input voltage is  lower  than  3V,  output  current  should be de-rated. The design employs the LTC3872-1,  the  small  footprint  NO  R SENSE  boost regulator. The switching frequency is fixed at 550 kHz.  With  current  mode  control  and  OPTI-LOOP compensation,  DC989B-B  can  be  optimized  to provide  fast  transient  response.  NO  R SENSE  technique  reduces  both:  size  of  the  converter  and power dissipation. However, care should be taken

Table 1.  Performance Summary (TA = 25°C)

| PARAMETER | CONDITION | VALUE |
| - | - | - |
| Minimum Input Voltage | If the input voltage must be lower than 3V, degrade output load current. | 2.75V |
| Maximum Input Voltage |  | 4.5V |
| Output Voltage V OUT |  | 5V +/- 2% |
| Maximum Continuous output Current | Vin = 3V to 4.5V | 2A |
| Typical Operating Frequency | Fixed | 550kHz |
| Typical Output Ripple (V OUT ) | 20MHz BW, 2A load, V IN = 3V, frequency = 550kHz | 30mV P-P |
| Efficiency | V IN =3V, V OUT =5V I OUT =2A | 90% |

## QUICK START PROCEDURE

Demonstration circuit 989B-B is easy to set up to evaluate the performance of the LTC3872-1. Please refer to  Figure  1  for  proper  measurement equipment setup and follow the procedure below:

1. Place RUN in ON position for normal operation.

Connect  the  desired  loads  between  5V  output terminal and the GND terminal on the board.

NOTE:

The maximum load is 2A.

<!-- image -->

## TINY NO RSENSE BOOST CONVERTER

LTC3872-1

to  MOSFET selection, it's  not  only  switching  element,  but  also  its  R DS(ON) represents  the  current sensing element for the control loop, see LTC3872-1  datasheet  for  details.  LTC3872-1  allows design small size and high efficiency step-up DC/DC solutions.

## Design files for this circuit board are available. Call the LTC factory.

TM-NO RSENSE is trademark of Linear Technology Corporation

2. Connect the input power supply to the VIN and GND terminals on the right, center of the board.
3. Vary  the  input  voltage  from  3.0V  to  4.5V and  adjust  the  load  current  from  0  to  2A. Measure the output  voltages.  V OUT  should read  between  5.0V  0.1V  within  specified maximum load current.
4. Measure the output ripple voltage at maximum output current level and minimum in-

NOTE:

Do not increase V IN  over 5V.

## QUICK START GUIDE FOR DC989B-B

## TINY NO RSENSE BOOST CONVERTER

put  voltage;  it  usually  will  measure  less than 30mV.

<!-- image -->

Figure 1. Proper Measurement Equipment Setup

<!-- image -->

Figure 2. Scope Probe Placements for Measuring Input or Output Ripple.

<!-- image -->

## QUICK START GUIDE FOR DC989B-B

## TINY NO RSENSE BOOST CONVERTER

Figure 3.  Typical Switch Node and Output Ripple Waveform

<!-- image -->

VIN =3.0V, V OUT =5V, IOUT=2A

Figure 4. Load Step Response

<!-- image -->

VIN = 3.3V, VOUT = 5V &amp; 1.6A Load Step

<!-- image -->

## QUICK START GUIDE FOR DC989B-B

## TINY NO RSENSE BOOST CONVERTER

<!-- image -->

<!-- image -->

## QUICK START GUIDE FOR DC989B-B

## TINY NO RSENSE BOOST CONVERTER

| Item | Qty | Ref-Des | PartDescription | Manufacturer'sPartNumber |
| - | - | - | - | - |
|  |  | REQUIREDCIRCUITCOMPONENTS: |  |  |
| 1 | 2 | C1,C2 | CAP1210100uF20%10VX5R | TAIYOYUDENLMK325ABJ107MM-T |
| 2 | 1 | C6 | CAP04021800pF5%50VX7R | AVX04025C182JAT |
| 3 | 1 | C7 | CAP040247pF5%25VNPO | AVX0603YC104KAT |
| 4 | 一 | C8 | CAP7343470UF20%6.3VPOSCAP | SANYO6TPE470M |
| 5 |  | C9 | CAP04020.1uF10%16VX5R | TDKC1005X5R1C104K |
| 6 | 1 | C10 | CAP120610UF10%10VX5R | TAIYOYUDENLMK316BJ106KD-T |
| 7 |  | D1 | DIODEB320A-13 | DIODESINC.B320A-13 |
| 8 |  | [L1 | IND1.0uH | TOYOFDV0630-1R0M-P3 |
| 9 |  | Q1 | XSTRMOSFETN-CHANNEL20V | VISHAYSi3460DDV |
| 10 | 1 | R1 | RES040211kOHMS1%1/16W | VISHAYCRCW040211K0FKED |
| 11 |  | R2 | RES040234.8kOHMS1%1/16W | VISHAYCRCW040234K8FKED |
| 12 | 1 | R3 | RES040217.4kOHMS1%1/10W | VISHAYCRCW040217K4FKED |
| 13 | 1 | R4 | RES04025.11kOHMS1%1/16W | VISHAYCRCW04025K11FKED |
| 14 | 1 | U1 | ICCURRENTMODEBOOSTDC/DCCONTROLLER | LINEARTECH.LTC3872-1ETS8#TRPBF |
|  |  | ADDITIONALDEMOBOARDCIRCUITCOMPONENTS: |  |  |
| 1 |  | C3,C4,C5,C11,C13 |  | OPT |
| 2 |  | Q3 |  | VISHAYSi4116DYOPTION |
| 3 |  | R5,R6 |  | OPT |
|  |  | HARDWARE |  |  |
| 1 | 4 | E1,E2,E3,E4 | TURRET | MILLMAX2501-2-00-80-00-00-07-0 |
| 2 | 1 | J1 | HEADER3PIN2mm | SULLINSNRPN031PAEN-RC |
| 3 |  | JP1 | SHUNT | SAMTEC2SN-BK-G |

<!-- image -->