<!-- lastmod 2021-04-07 -->
<!-- image -->

10A Step-Down µModule ®  Regulator

LTM4648EY

quiring only a few input and output capacitors. Output voltage tracking is available through the TRACK/SS pin for supply rail sequencing. External clock synchronization is also available through the CLKIN pin. The LTM4648 datasheet must be read in conjunction with this demo manual for working on or modifying demo circuit 1856A-A.

## Design files for this circuit board are available at www.linear.com/demo

## DESCRIPTION

Demonstration circuit 1856A-A features the LTM ® 4648EY µModule regulator, a highperformance high efficiency step-down regulator. The LTM4648EY has an operating input voltage range of 2.375V to 5.5V and is able to provide an output current of up to 10A. The output voltage is programmable from 0.6V to 3.3V and can be remotely sensed with the internal differential remote sensing amplifier. The LTM4648EY is a complete DC-DC point of load regulator in a thermally enhanced 15mm x 9mm x 5.01mm BGA package re-

Table 1. Performance Summary

| PARAMETER | CONDITIONS / NOTES | VALUE |
| - | - | - |
| Input Voltage Range |  | 2.375V - 5.5V |
| Output Voltage V OUT | Jumper selectable | 1.0V DC , 1.2V DC , 1.5V DC , 1.8V DC , 2.5V DC , 3.3V DC |
| Maximum Continuous Output Current | De-rating is necessary for certain operating conditions. See datasheet for details | 10A DC |
| Default Operating Frequency |  | 450kHz |
| External Clock Sync. frequency range |  | 250kHz - 780kHz |
| Efficiency | V IN = 5V, V OUT = 1.8V, I OUT = 10A | 91.1% See Figure 2 |

## DEMO BOARD PHOTO

<!-- image -->

<!-- image -->

## QUICK START PROCEDURE

Demonstration circuit 1856A-A is an easy way to evaluate the performance of the LTM4648EY. Please refer to Figure 1 for test setup connections and follow the procedure below.

1. With power off, place the jumpers in the following positions for a typical 1.8V out application:
2. Before connecting input supply, load and meters, pre-set the input voltage supply to be between 2.375V to 5.5V. Pre-set the load current to 0A.
3. With power off, connect the load, input voltage supply and meters as shown in Figure 1.
4. Turn on input power supply. The output voltage meter should display the selected output voltage ± 2%.
5. Once the proper output voltage is established, adjust the load current within the 0-10A range and observe the load regulation, efficiency, and other parameters. Output voltage ripple should be measured at J6 with a BNC cable and oscilloscope.
6. To observe increased light load efficiency place the Mode pin jumper (JP9) in the Burst Mode position. To observe increased light load efficiency with a reduced output ripple as compared to Burst Mode ® place the Mode pin jumper in the Pulse skip position.
7. For optional load transient testing apply an adjustable positive pulse signal between IOSTEP CLK and GND pins. The pulse amplitude sets the load step current amplitude. The pulse width should be short (&lt; 1ms) and pulse duty cycle should be low (&lt; 15%) to limit the thermal stress on the load transient circuit. The load step current can be monitored with a BNC connected to J5 (10mV/A).

| JP8 | JP7 | JP9 | JP2 |
| - | - | - | - |
| TRACK/SS | RUN | MODE | V OUT Select |
| SS | ON | CCM | 1.8V |

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

Figure 2. Measured Supply Efficiency at 2.5Vin &amp; 5Vin

<!-- image -->

| V in (V) | V out (V) | C out Ceramic |
| - | - | - |
| 5 | 1 | 2x100uF/6.3V + 1x22uF/6.3V |

Figure 3. Measured load transient response (5A-10A load step)

<!-- image -->

| V in (V) | V out (V) | I out (A) | Airflow | Ambient (ºC) |
| - | - | - | - | - |
| 5 | 3.3 | 10 | Natural Convection | 23 |

Figure 4. Measured thermal capture

<!-- image -->

4

## LTM4648EY

<!-- image -->

<!-- image -->

## Linear Technology Corporation

BillOfMaterials

DemoBd.1856A-A

4/3/2013

LTM4648EV/LTM4649EV

|  | REQUIREDCIRCUITCOMPONENTS: | REQUIREDCIRCUITCOMPONENTS: | REQUIREDCIRCUITCOMPONENTS: | REQUIREDCIRCUITCOMPONENTS: |
| - | - | - | - | - |
| Item | Qty | Reference | Part Description | Manufacturer/Part# |
|  | 2 | CO4,CO5 | CAP,100uF20%6.3VX5R 1210 | AVX12106D107MAT2A |
| 2 |  | CO2 | CAP,22uF20%6.3VX5R 1210 | AVX12106D226MAT2A |
| 3 |  | CIN1 | CAP,22uF20%16VX7R 1210 | MURATA,GRM32ER71C226KE18L |
| 4 |  | CIN3 | CAP,150uF10%25VOS-CON | SANYO,25HVH150MT |
| 5 | 2 | CIN4,CIN5 | CAP,22uF20%16VX5R 1206 | TAIYOYUDEN,EMK316BJ226ML-T |
|  | 2 | R22,R23 | RES,060310OHMS5%1/10W | VISHAYCRCW060310R0JNEA |
|  |  | R19 | RES,06031%1/10W | OPTION |
| 8 |  | C1 | CAP,0.1uF 20%25VX7R 0603 | AVX06033C104MAT2A |
| 9 |  | C3 | CAP,2.2uF20%10VX5R 0603 | TAIYOYUDENLMK107BJ225MA-T |
| 10 |  | U1 | I.C.LOWVOLTAGEPOWERMODULE | LINEARTECH.LTM4648 |
|  | ADDITIONALDEMOBOARDCIRCUITCOMPONENTS: | ADDITIONALDEMOBOARDCIRCUITCOMPONENTS: | ADDITIONALDEMOBOARDCIRCUITCOMPONENTS: | ADDITIONALDEMOBOARDCIRCUITCOMPONENTS: |
|  |  | CO7 | CAP,OPTIONPOSCAP 7343 | OPTION |
| 2 | 0 | CO1.CO3.CO6 | CAP,OPTION 1210 | OPTION |
| 3 |  | C2 | CAP,1uF20%10VX5R 0603 | TAIYOYUDENLMK107BJ105MA-T |
| 4 | 0 | C4,C5,CTHP,CP,CFF | CAP,OPTION 0603 | OPTION |
| 5 |  | R11 | RES,25120.01OHM5%1W | PANASONICERJ-M1WSF10MU |
| 6 | 2 | R10,RS,R14 | RES,060310KOHMS1%1/10W | VISHAYCRCW060310K0FKEA |
|  |  | R16 | RES,060320KOHMS5%1/10W | VISHAYCRCW060320K0JNEA |
| 8 | 2 | R17,R18 | RES,060351OHMS5%1/10W | VISHAYCRCW060351R0JNEA |
| 9 |  | R15 | RES.100KOHMS5%1/10W 0603 | VISHAYCRCW0603100K0JNEA |
| 10 |  | R1 | RES,06034.99KOHMS1%1/10W | VISHAYCRCW06034K99FKEA |
| 11 |  | R2 | RES,06036.65KOHMS1%1/10W | VISHAYCRCW06036K65FKEA |
| 12 |  | R3 | RES,06033.16KOHMS1%1/10W | VISHAYCRCW06033K16FKEA |
| 13 |  | R4 | RES,06032.21KOHMS1%1/10W | VISHAYCRCW06032K21FKEA |
| 14 | 0 | R5,R7,8R92,120R214 | RES,603PTN | OPTION |
| 15 | 2 | R6,R25 | RES06030OHMJUMPER | VISHAYCRCW06030000Z0EA |
| 16 | 1 | Q14 | XSTR,SUD50N03-09PMOSFET | SILICONIXSUD50N03-09P-GE3 |
|  | HARDWARE | HARDWARE | HARDWARE | HARDWARE |
|  | 10 | E1-E10 | TESTPOINTTURRET0.094 | MILLMAX2501-2-00-80-00-00-07-0 |
| 2 | 6 | JP1,JP2,JP3,P4,JP5, | HEADER,2PIN,2mm | SAMTECTMM102-02-L-S |
|  | 2 | JP7,JP8 | HEADER,3PIN,2mm | SAMTECTMM-103-02-L-S |
| 34 |  | JP9 | HEADER,3X22mm | SAMTECTMM-103-02-L-D |
| 5 | 4 | J1,J2,J3,J4 | JACK,BANANA | KEYSTONE 575-4 |
| 6 | 2 | J5.J6 | CONNBNC,5PINS | CONNEX112404 |
| 7 | 4 | XJP1,XJP7,XJP8,XJP9 | SHUNT,2mm | SAMTEC 2SN-BK-G |
| 8 | 4 |  | STANDOFF,SNAPON | KEYSTONE8834 |

Page 1-of -1

<!-- image -->