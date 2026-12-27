<!-- lastmod 2021-04-07 -->
## QUICK START GUIDE FOR DEMONSTRATION CIRCUIT 1255 16-BIT, 250KSPS ADC

## LTC1605CG/LTC1606CG

Demonstration circuit 1255  provides the user a means of evaluating the performance of the LTC1605/LTC1606  and  is  intended  to  demonstrate recommended  grounding,  part  placement,  routing and bypassing.

Design files for this circuit board are available. Call the LTC factory.

## DESCRIPTION

The  LTC1606  is  a  250Ksps  ADC  that  draws  only 75mW from a single +5V Supply, while the LTC1605 is a 100Ksps ADC that draws only 55mW from a single +5V supply. DC1255 can use either part. The following text refers to the LTC1606 but it also applies to the LTC1605 with appropriate sampling frequency considerations.

LTC is a trademark of Linear Technology Corporation

Figure1. Connection Diagram

<!-- image -->

<!-- image -->

## DC718B QUICK START PROCEDURE

Connect DC1255A to a DC718B USB High Speed Data Collection Board using connector J2. Connect DC718B to a host PC with a standard USB A/B cable. Apply 7V9V  DC  to  the  7V-9V  and  GND  terminals.  Apply  +15V and  -15V  to  the  indicated  terminals,  if  the  internal buffer is to be used (default). Apply a low jitter signal source  to  J1.  As  a  clock  source,  either  the  onboard clock  or  a  low  jitter  250kHz  10dBm  sine  wave  or square wave to connector J3 can be used. Note that J3 has  a  50   termination  resistor  to  ground.  Run  the QuickEval-II software (Pscope.exe version K51 or later) supplied with DC718B or download it from www.linear.com.

## DC1255 SETUP

## DC Power

DC1255 requires 7-9VDC at approximately 24mA and +/- 15V to power amplifier U3. If you do not use U3 (see jumper JP1) you do not have to provide +/-15V. The 7-9VDC supply powers the ADC through a LT1761-5 regulator witch  provides  protection  against  accidental  reverse bias. See Figure 1 for connection details.

## Clock Source

JP10  (CLK)  determines  whether  DC1255  is  internally  (default)  or  externally  clocked.  The  internal clock  consists  of  an  ECS  1MHz  clock  oscillator, which is divided by a 74VHC161 counter. This oscillator  can  be  turned  off  by  setting  JP9  (OSCEN)  to the OFF position. Jumpers (JP4-JP7) set the internal  clock  divider  ratio  for  the  appropriate  ADC (LTC1605 or LTC1606).   See the table in Figure 1 for jumper settings.

For  an  external  clock,  you  must  provide  a  low  jitter 10dBm sine or square wave to J3. Note that J3 has a 50  termination resistor to ground. Driving this input with  logic  will  be  difficult.  Slow  rising  edges  may compromise SNR of the converter in the presence of high-amplitude  higher  frequency  input  signals.  The demo board incorporates an edge detector circuit in Complete  software  documentation  is  available  from  the Help menu. Updates can be downloaded from the Tools menu.  Check  for  updates  periodically  as  new  features may be added.

<!-- image -->

The  Pscope  software  should  recognize  DC1255A  and configure itself automatically.

Click the Collect button (See Figure 2) to begin acquiring data. Depending on which board was previously used by Pscope, it  may be  necessary  to  press  Collect  a  second time.  The  Collect  button  then  changes  to  Pause,  which can be clicked to stop data acquisition.

the form of an inverter (U14) followed by a 200nsec delay, feeding, along with the original clock source, a two input NAND gate (U7B). This will generate an approximate 200nsec active low pulse at the ADC if the clock high time is greater than 200nsec. A 50% duty cycle  clock  at  250kHz  is  typically  used  to  test  these demo boards. Shorter duty cycle pulses (active High at J3) can be used to a minimum of 40nsec.

## Data Output

Parallel data output from this board (0V-3.3V), if not connected to DC718, can be acquired by a logic analyzer, and subsequently imported into a spreadsheet, or mathematical package depending on what form of digital signal processing is desired.

## BYTE and CS# Jumpers

The demo board is typically shipped with BYTE ( JP3 ) and CS# ( JP8 ) tied to ground. If you intend to operate this device in a fashion that involves these lines, you can use the jumpers as a means of introducing these signals from an external source.

## Reference

JP2 allows you to select an on chip reference or an external LT1019A-2.5 (default) as the reference. The typical  drift  specifications  of  the  external  reference are similar to the on chip reference, but the LT10192.5 has guaranteed maximums.

## Analog Input

The demo board is shipped with JP1 in the   IN   position, in which case, the input amplifier is in the signal path. With JP1 in the   IN   position, U3 (LT1468) provides a gain of 9dB. This will allow a signal generator, with a 2.5V RMS output level to drive the converter to full  scale.  This  amplifier  does  not  compromise  the SNR or distortion performance of the converter. The input noise density of the LT1468 itself is 5nV/ Hz.

In the circuit as configured, the feedback network impedance and the amplifier s input noise current contribute  noise  power;  to  produce  an  input  referred noise density of 7.44nV/ Hz. With a gain of 2.82, this produces  17uV  RMS  of  noise  in  the  675kHz  bandwidth  imposed  by  the  converter.  This  is  a  signal  to noise ratio of 112dB at full scale. This is of course not verifiable at the output of the ADC.

With JP1 in the   OUT   position, the input impedance at J1 is 10K . With JP1 in the   IN   position, the input impedance is very high.

If J1 is driven by a generator intended to drive a 50 impedance,  you  may  want  to  use  a  50   throughterminator.  If  a  higher  impedance  source  is  to  be evaluated, you will see better results with the amplifier in the signal path.

If you want to evaluate the amplifier in unity gain, remove  R5,  or  solder  a  low  value  resistor  in  parallel with  R16.  If  you  want  to  evaluate  the  amplifier  with higher gain, you may reduce the value of R5. If you use very high quality resistors, you should be able to increase the gain to 50 before the noise floor of the converter  rises  discernibly.  A  voltage  gain  of  10 should result in the typical SNR of 90dB dropping to 89.9dB.  A  voltage  gain  of  50  should  give  approx 88.7dB, and a gain of 100 would give approximately 86dB SNR. THD will increase but with a gain of 50, the THD of the LT1468 is still typically in the range of -90dB.

If  the  amplifier  is  configured  for  high  gain,  ground potential differences between the various instruments on your bench top may be found to develop a differential  component  at  the  input  to  the  demo  board. Transformer  isolation  may  be  required  to  produce good results with a gain of 50.

<!-- image -->

## Data Collection

The  system  used  for  data  collection  may  have  a negative effect on how well the demo board performs, if  it  produces  significant  ground current through the demo board.

This demo board is tested in house by duplicating the FFT  plot  shown  in  the  lower  left  of  page  6  of  the LTC1606 data sheet. This involves using a low jitter, 250kHz clock source for the encode clock, along with a  low  noise,  low  distortion  sinusoidal  generator  at  a frequency in the neighborhood of 1KHz. The amplifier is   IN   for in house test, and the input signal level is approx -1dBfs. The FFT shown in the data sheet is a 4096-point FFT, with the input frequency at precisely 1037.5976Hz. This frequency is   coherent   (produces an  integral  number  of  cycles  of  the  fundamental within the window) for a 250kHz clock frequency, and a prime number of cycles (17 cycles). A prime number  of  integral  cycles  exercises  the  greatest  number of possible input codes. Other clock rates require different  input  frequencies  for  coherent  sampling.  To calculate the input frequency f i ,  for  a  given sampling frequency f s , number of samples n and prime integer m, use the following formula.

There  are  a  number  of  scenarios  that  can  produce misleading results when evaluating an ADC. One that

<!-- formula-not-decoded -->

is common is feeding the converter with a frequency, that  is  a  sub-multiple  of  the  sample  rate,  and  which will only exercise a small subset of the possible output codes.

Also, note that DC1255 does not have an anti-aliasing filter. Following jumper JP1, is an 800kHz first order low pass filter (R1 and C2).

This  does  not  appreciably  change  the  -- -3dB point of the  converter,  which  is  typically  675kHz.  Hence,  R1 and C2 do not constitute an anti-aliasing filter. If you

## QUICK START GUIDE FOR DEMONSTRATION CIRCUIT 1255 16-BIT, 250KSPS ADC

require  an  anti-aliasing  filter  in  your  evaluation,  it should generally be placed prior to the LT1468 or any external amplifier in the signal path. If you have frequency  components  that  are  above  Nyquist  (1/2 f s ), and up to and beyond 675KHz they will fold back into the  DC-125KHz  base  band,  and  become  indistinguishable from signals in this band.

If you do not have a signal generator capable of ppm levels of frequency accuracy, you can use an FFT with windowing  to  reduce  the    leakage    or  spreading  of the fundamental, to get a close approximation of the performance  parameters.  If  an  amplifier  or  clock source with poor phase noise is used, the windowing will not improve the SNR.

The signal source typically used for in house testing is a B&amp;K 1051. The internal clock source is adequate for most applications.  As with any high performance ADC, this part is sensitive to layout. The area immediately surrounding the ADC should be used as a guideline for placement, and routing of the various components associated with the ADC. Note should also be taken  of  the  ground  plane  used  in  the  layout  of  this board.

Figure 2. DC1255 FastDAACS Screenshot

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

BillOfMaterial

11/6/2007

| Manufacturer/Part# | AVX,06033C104KAT2A | ,LT1019ACS8-2.5#PBF ,LT1761ES5-3.3#PBF TaiyoYuden,TMK316BJ106KL-T Murata,GRM188R60J106ME47D TaiyoYuden,EMK107BJ225KA-T TaiyoYuden,EMK107BJ105KA-TR TaiyoYuden,EMK325BJ476MM-T LINEARTECH.,LT1468CS8#PBF LT1761ES5-5#PBF LINEARTECH.,LTC1605ACG#PBF YAGEO,RC0603JR-07200RL RC0603FR-0733K2L RT0603FR-074R7L RC0603FR-072R2L YAGEO,RT0603FR-072K74L YAGEO,RT0603FR-070RL RT0603FR-074K99L YAGE,RC0603JR-0710RL YAGEO,RT0603FR-071KL YAGEO,RT1206FR-0749R9L ，74LCX573MTCX ,74VHC161MTCX FAIRCHILD,74AC20MTCX ECSINC,ECS-8FMX-010-TR MICROCHIP24LC025-I/ST FAIRCHILD,NC7SZ04P5X AVX,06035C103KAT AVX,06035A102KAT AVX,06035A150KAT AVX,06035A330KT LINEARTECH.,L LINEARTECH., LINEAR TECH. FAIRCHILD, FAIRCHILD, YAGEO, YAGEO, YAGEO, YAGEO, | FAIRCHILD,NC7SZ04P5X AVX,06033C104KAT2A | SAMTEC,TSW-103-07-L-D SAMTEC,TSW-103-07-L-S MILL-MAX,2501-2-00-80-00-00 SAMTEC,TSW-120-07-L-D KEYSTONE,8832(SNAPON) SAMTECSNT-100-BK-G ，112404 CONNEX, |
| - | - | - | - | - |
| PartDescription | CAP.,X7R,0.1uF,25V,10%,0603 | CAP.,X5R,10uF,25V,10%,1206 .,X5R, 10uF, 6.3V, 10%, 0603 ，16V,10%,0603 ,10%,0603 ，10%,0603 CAP.,X5R,47uF,16V,20%,1210 10%,0603 ，10%,0603 ，10%,0603 ，5%,0603 1%,0603 1%,0603 ，1%,0603 ，1%,0603 1%,0603 ，CHIP,10,1/10W,5%,0603 1%,0603 1%, 1206 ，74LCX573MTC,TSSOP-20PIN ,X7R,1uF,16V, ,X7R, 0.01uF, 50V, NPO,1000pF,50V， ，15pF,50V, CAP., X7R, 33pF, 50V,1 ，200,1/10W CHIP,33.2K,1/10W 1/10W， ,CHIP, 2.2, 1/10W, ，CHIP,2.74K,1/10W， ,CHIP,0,1/10W,0603 ,CHIP,4.99K,1/10W， 1/10W， 1/4W， LT1019ACS8-2.5,S8 74VHC161MTC,TSSOP TSSOP LT1761ES5-3.3,SOT-23 1.000MHZECS-8FMX-010 ,24LC025ST,TSSOP NC7SZ04P5X,SC71 LT1761ES5-5,SOT-23 IC,LTC1605ACG#PBF,SSOP X5R,2.2uF, ,CHIP,49.9, LT1468CS8,S8 ,CHIP,4.7, 1K, 74AC20MTC, ,CHIP, ,CHIP, CAP. CAP. CAP., CAP. CAP. CAP. RES., RES., RES. RES., RES., RES., RES., RES., RES., RES., C C C | ,X7R,0.1uF,25V,10%,0603 IC,NC7SZ04P5X,S70 CAP. | 0.1"DOUBLEROWHEADER2x3 0.1SINGLEROWHEADER,3PI .1CNTRS,40PIN 0.375"tall 960 ,TURRET, CONN,BNC,5IN STAND-OFF,NYLON .1"BLK 1X. TESTPOINT, CON,HDR, SHUNT, |
| ItemQtyReference | REQUIREDCIRCUITCOMPONENTS: C1,C11,C6-C8,C15-C17 13 | C20,C24,C27-C29 C9,C10,C25 C5,C14,C23 R7,R8,R9,R16 R11,R13,R15 U14,U15,U16 C4,C12 C13,C22 C2,C26 R1,R12 C3 C21 C30 C31 R2 2 R4 R5 R6 R10 R14 U2,U5 U3 U4 U6 U7 U8 U9 U10 U13 U1 3 2 3 2 2 2 2 2 3 4 6 7 8 9 10 1 2 3 14 15 16 7 18 19 2 8 25 2 2 28 2 30 3 | ADDITIONAL DEMO BOARD CIRCUIT COMPONENTS: C18,C19(OPT) U11,U12(OPT) 0 0 2 | HARDWARE-FOR DEMO BOARD ONLY: STANDOFF JP2-JP10 JP1-JP10 TP1-TP5 JP1 J1,J3 J2 10 5 2 4 2 3 4 5 6 7 |

## QUICK START GUIDE FOR DEMONSTRATION CIRCUIT 1255 16-BIT, 250KSPS ADC

Demo Bd.#1255A-A

<!-- image -->

BillOfMaterial

Demo Bd.#1255A-B

## QUICK START GUIDE FOR DEMONSTRATION CIRCUIT 1255 16-BIT, 250KSPS ADC

| Manufacturer/Part# | AVX,06033C104KAT2A | LINEARTECH.,LT1019ACS8-2.5#PBF LT1761ES5-3.3#PBF TaiyoYuden,EMK107BJ105KA-TR .,LT1761ES5-5#PBF LINEAR TECH.,LTC1606ACG#PBF TaiyoYuden,TMK316BJ106KL-T Murata,GRM188R60J106ME47D TaiyoYuden,EMK107BJ225KA-T TaiyoYuden,EMK325BJ476MM-T TECH.,LT1468CS8#PBF YAGEO,RC0603JR-07200RL YAGEO,RC0603FR-0733K2L RT0603FR-074R7L RC0603FR-072R2L RT0603FR-072K74L RT0603FR-070RL RT0603FR-074K99L RC0603JR-0710RL YAGEO,RT0603FR-071KL YAGEO,RT1206FR-0749R9L 74LCX573MTCX ，74VHC161MTCX 74AC20MTCX ECSINC,ECS-8FMX-010-TR MICROCHIP24LC025-I/ST FAIRCHILD,NC7SZ04P5X AVX,06035C103KAT 06035A102KAT 06035A150KAT AVX,06035A330KAT LINEARTECH., LINEARTECH., FAIRCHILD, FAIRCHILD, FAIRCHILD, LINEARTE YAGEO, YAGEO, YAGEO, YAGEO, YAGEO, YAGEO, AVX, AVX | FAIRCHILD,NC7SZ04P5X AVX,06033C104KAT2A | SAMTEC,TSW-103-07-L-D TSW-103-07-L-S SAMTECSNT-100-BK-G MILL-MAX,2501-2-00-80-00-00 SAMTEC,TSW-120-07-L-D KEYSTONE,8832(SNAPON) ，112404 SAMTEC, CONNEX, |
| - | - | - | - | - |
| PartDescription | CAP.,X7R,0.1uF,25V,10%,0603 REQUIREDCIRCUITCOMPONENTS: | ，10%,0603 1%,0603 1%,0603 ，1%,0603 CAP.,X5R,10uF,25V,10%,1206 CAP., X5R, 10uF, 6.3V, 10%, 0603 ，10%,0603 10%,0603 10%,0603 X5R,47uF,16V,20%,1210 10%,0603 ., X7R, 33pF, 50V, 10%, 0603 ，5%,0603 1%,0603 1%,0603 ,5%,0603 1%,0603 1%,1206 IC,74LCX573MTC,TSSOP-20PIN 1.000MHZECS-8FMX-010 IC,LTC1606ACG#PBF,SSOP ，0603 74VHC161MTC,TSSOP LT1761ES5-3.3,SOT-23 ，X5R,2.2uF,16V, 16V, ，50V， 1000pF，50V X7R,15pF,50V, CHIP,200,1/10W, 1/10W， 1/10W 1/10W 1/10W， 1/10W CHIP,4.99K,1/10W， 10,1/10W， ，1/10W， RES., CHIP, 49.9, 1/4W, LT1019ACS8-2.5,S8 TSSOP 24LC025ST,TSSOP NC7SZ04P5X,SC71 LT1761ES5-5,SOT-23 CHIP,33.2K, CHIP, 2.74K, LT1468CS8,S8 ，1uF. CHIP,4.7 CHIP,2.2, CHIP,0, 1K， 74AC20MTC, X7R, NPO, CHIP, CHIP, CAP., CAP., CAP., CAP., CAP., CAP., RES., RES. RES., RES., RES., RES., RES., RES. RES., R | CAP., X7R, 0.1uF, 25V, 10%, 0603 IC,NC7SZ04P5X,70 | 0.1"DOUBLEROWHEADER2X3 0.1"SINGLE ROW HEADER,3 PIN .1CNTRS,40PIN 0.375"tall "960 ,TURRET, CONN,BNC,5PINS STAND-OFF,NYLON .1"BLK TESTPOINT, CON,HDR, SHUNT, |
| ItemQtyReference | C1,C11,C6-C8,C15-C17 13 | C20,C24,C27-C29 C9,C10,C25 C5,C14,C23 R7,R8,R9,R16 R11,R13,R15 U14,U15,U16 C13,C22 C4,C12 C2,C26 R1,R12 U2,U5 C3 C21 C30 C31 R2 22 R4 R5 R6 R10 R14 3 U4 U6 U7 U8 U9 U10 U13 U1 3 2 3 2 2 2 2 3 | C18,C19(OPT) U11,U12(OPT) 0 | HARDWARE-FOR DEMO BOARD ONLY: JP2-JP10 JP1-JP10 STANDOFF TP1-TP5 J1,J3 JP1 10 5 2 |
|  |  | 2 3 4 5 6 N 8 10 1 14 15 16 7 18 19 2 2 2 25 26 2 28 2 3 3 | 2 | 4 2 3 4 5 9 |

LTC1606ACG#PBF

<!-- image -->

11/6/2007