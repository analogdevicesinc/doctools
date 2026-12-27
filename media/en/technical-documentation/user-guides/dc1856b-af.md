<!-- lastmod 2021-04-07 -->
<!-- image -->

10A Step-Down µModule ®  Regulator

LTM4648EY

quiring only a few input and output capacitors. Output voltage tracking is available through the TRACK/SS pin for supply rail sequencing. External clock synchronization is also available through the CLKIN pin. The LTM4648 datasheet must be read in conjunction with this demo manual for working on or modifying demo circuit 1856B-A.

## Design files for this circuit board are available at www.linear.com/demo

## DESCRIPTION

Demonstration circuit 1856B-A features the LTM ® 4648EY µModule regulator, a highperformance high efficiency step-down regulator. The LTM4648EY has an operating input voltage range of 2.375V to 5.5V and is able to provide an output current of up to 10A. The output voltage is programmable from 0.6V to 3.3V and can be remotely sensed with the internal differential remote sensing amplifier. The LTM4648EY is a complete DC-DC point of load regulator in a thermally enhanced 15mm x 9mm x 4.92mm BGA package re-

Table 1. Performance Summary

| PARAMETER | CONDITIONS / NOTES | VALUE |
| - | - | - |
| Input Voltage Range |  | 2.375V - 5.5V |
| Output Voltage V OUT | Jumper selectable | 1.0V DC , 1.2V DC , 1.5V DC , 1.8V DC , 2.5V DC , 3.3V DC |
| Maximum Continuous Output Current | De-rating is necessary for certain operating conditions. See datasheet for details | 10A DC |
| Default Operating Frequency |  | 450kHz |
| External Clock Sync. frequency range |  | 250kHz - 650kHz |
| Efficiency | V IN = 5V, V OUT = 1.8V, I OUT = 10A | 91.1% See Figure 2 |

## DEMO BOARD PHOTO

<!-- image -->

<!-- image -->

## QUICK START PROCEDURE

Demonstration circuit 1856B-A is an easy way to evaluate the performance of the LTM4648EY. Please refer to Figure 1 for test setup connections and follow the procedure below.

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

Figure 1. Test Setup of DC1856B-A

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

| PARTS UIST | PARTS UIST | PARTS UIST | PARTDESCRIPTION | MANUFACTURER/PARTNUMBER |
| - | - | - | - | - |
| ITEM QTY REFERENCE | ITEM QTY REFERENCE | ITEM QTY REFERENCE |  |  |
| 1 | Required 2 | Circuit Components C04,C05 | CAP, 100μF, 20%, 6.3V,X5R,1210 | AVX,12106D107MAT2A |
| 2 | 1 | CO2 | CAP, 22μF, 20%,6.3V,X5R,1210 | AVX,12106D226MAT2A |
| 3 | 1 | CIN1 | CAP, 22μF, 20%, 16V, X7R,1210 | MURATA,GRM32ER71C226KE18L |
| 4 | 1 | CIN3 | CAP,150uF,10%,25V,OS-CON | SUNELECT.,25HVH150MT |
| 5 | 2 | CIN4,CIN5 | CAP,22uF,20%,16V,X5R,1206 | TAIYOYUDEN,EMK316BJ226ML-T |
| 6 | 2 | R22,R23 | RES,10Q,5%,1/10W,0603 | VISHAY,CRCW060310R0JNEA |
| 7 | 1 | R19 | RES,15kQ,1%,1/10W,0603 | VISHAY,CRCW060315K0FKEA |
| 8 | 1 | C1 | CAP,0.1μF,20%,25V,X7R,0603 | AVX,06033C104MAT2A |
| 9 | 1 | C3 | CAP，2.2μF,20%,10V,X5R,0603 | TAIYOYUDEN,LMK107BJ225MA-T |
| 10 | 1 | U1 | 1.C.,LOWVOLTAGEPOWERMODULE | LINEARTECH.,LTM4648EY |
| Additional [ Demo Board Circuit Components | Additional [ Demo Board Circuit Components | Additional [ Demo Board Circuit Components | Additional [ Demo Board Circuit Components | Additional [ Demo Board Circuit Components |
| 1 | 0 | C07 | CAP,OPTION,7343 | OPTION |
| 2 | 0 | C01,C03,C06 | CAP, OPTION,1210 | OPTION |
| 3 | 1 | C2 | CAP, 1μF, 20%, 10V, X5R, 0603 | TAIYOYUDEN,LMK107BJ105MA-T |
| 4 | 0 | C4,C5,CTHP,CP,CFF | CAP,OPTION,0603 | OPTION |
| 5 | 1 | R11 | RES,0.01Q,5%,1W,2512 | PANASONIC,ERJ-M1WSF10MU |
| 6 | 3 | R10,R14,RS | RES,10kQ,1%,1/10W,0603 | VISHAY,CRCW060310K0FKEA |
| 7 | 1 | R16 | RES,20kQ,5%,1/10W,0603 | VISHAY,CRCW060320K0JNEA |
| 8 | 2 | R17,R18 | RES,51Q,5%,1/10W,0603 | VISHAY,CRCW060351R0JNEA |
| 9 | 1 | R15 | RES,100kQ,5%,1/10W,0603 | VISHAY,CRCW0603100K0JNEA |
| 10 | 1 | R1 | RES,4.99kQ,1%,1/10W,0603 | VISHAY,CRCW06034K99FKEA |
| 11 | 1 | R2 | RES,6.65kQ,1%,1/10W,0603 | VISHAY,CRCW06036K65FKEA |
| 12 | 1 | R3 | RES,3.16kQ,1%,1/10W,0603 | VISHAY,CRCW06033K16FKEA |
| 13 | 1 | R4 | RES,2.21kQ,1%,1/10W,0603 | VISHAY,CRCW06032K21FKEA |
| 14 | 0 | R5,R7,R8,R9,R12,R13,R20,R21,R24 | RES,OPTION,0603 | OPTION |
| 15 | 2 | R6,R25 | RES,0Q,JUMPER,0603 | VISHAY,CRCW06030000Z0EA |
| 16 | 1 | Q14 | XSTR,MOSFET,N-CHANNEL,30V | VISHAY,SUD50N04-8M8P-4GE3 |
| Hardware | Hardware | Hardware | Hardware | Hardware |
| 1 | 10 | E1-E10 | TESTPOINT,TURRET0.094" | MILLMAX, 2501-2-00-80-00-00-07-0 |
| 2 | 6 | JP1,JP2JP3,JP4,JP5,P6 | HEADER,2PIN,2mm | SULLIN,NRPN021PAEN-RC |
| 3 | 2 | JP7,JP8 | HEADER,3PIN,2mm | SULLIN,NRPN031PAEN-RC |
| 4 | 1 | JP9 | HEADER,3X22mm | SULLIN,NRPN032PAEN-RC |
| 5 | 4 | J1,J2,J3,J4 | JACK,BANANA | KEYSTONE,575-4 |
| 6 | 2 | J5,J6 | CONN,BNC,PINS | CONNEX,112404 |
| 7 | 4 | XJP1,XIJP7,XJP8,XIP9 | SHUNT,2mm | SAMTEC,2SN-BK-G |
| 8 | 4 |  | STANDOFF,SNAPON | KEYSTONE_8834 |

<!-- image -->

## LTM4648EY

<!-- image -->

<!-- image -->