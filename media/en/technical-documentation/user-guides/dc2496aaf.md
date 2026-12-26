<!-- lastmod 2021-04-07 -->
<!-- image -->

## Description

Demonstration circuit 2496A features the LTC6432-15 differential ADC Driver/IF Amplifier . The LTC ® 6432-15 has a fixed power gain of 15.9dB and works from 100kHz to 1400MHz. It is part of the high linearity LTC643X-YY amplifier series.

As a differential amplifier , the LTC6432-15 offers flat gain and impressive linearity from 100kHz to 1GHz using a single output bias network. Since high fidelity differential test equipment is lacking, the DC2496A offers single

<!-- image -->

## DEMO MANUAL DC2496A-A/DC2496A-B

## LTC6432-15 100kHz to 1000MHz Differential ADC Driver/IF/RF Amplifier

ended inputs and outputs so that the LTC6432-15 performance may be evaluated with standard test equipment. The native LTC6432-15 has 100Ω differential source and load impedances, so the demo circuit uses 2:1 transformers to convert the differential input/output impedances to 50Ω single-ended impedance.

Design  files  for  this  circuit  board  are  available  at http://www.linear .com/demo/DC2496A-A

L , L T , L TC, L TM, Linear Technology and the Linear logo are registered trademarks of Analog Devices, Inc. All other trademarks are the property of their respective owners.

## operation

Demo Circuit 2496A is a high linearity, fixed gain amplifier . It is designed for ease of use. The LTC6432-15 is internally matched to 100Ω differential source and load impedances from 100kHz to 1400MHz. Due to the unpopularity of 100Ω differential test equipment, transformers have been added to convert these impedances to single-ended 50Ω. Hence, demo boards with various transformers are built for corresponding working frequency ranges. The frequency range of the 2496A evaluation circuit is limited by these input and output transformers. There are provisions for installing various SMT transformers on either the top or bottom side of DC2496A's PCB.

Because LTC6432-15 has a very wide working frequency range, no single transformer can cover its full 13 octave frequency band. The DC2496A PCB is quite versatile. There are footprints for various transformers on the PCB. Two demo board versions cover most commonly used frequencies as shown in Table 1.

Table 1. Frequency Ranges and Suggested 2:1 T ransformers.

| DC NUMBER | FREQUENCY (MHz) | TRANSFORMER'S PART # | MANUFACTURER |
| - | - | - | - |
| 2496A-A | 0.1 to 20 | SYTX2-6T-1+ | Mini-Circuits |
| 2496A-B | 1 to 250 | ADT2-1T+ | Mini-Circuits |
| -- | 20 to 400 | ADT2-1T-1P+ | Mini-Circuits |
| -- | 200 To 950 | ADTL2-18+ | Mini-Circuits |

Please  note  that  the  suggested  frequency  bands  are narrower than small-signal S-Parameters would indicate. At the edges of their useful band, these transformers contribute distortion that degrades the performance of the LTC6432-15.

Figure  1  and  Figure  2  show  demo  board  DC2496A-A and DC2496A-B schematics. Each demo circuit's schematic shows the required passive support components. At the board's inputs and outputs are the low frequency transformer , SYTX2-6T-1+ or the mid-frequency transformer , ADT2-2T+. Each of these transformers has a 1:2 impedance transformation ratio. The input and output DC blocking capacitors (C7, C9, C12 and C17) are required because this device is internally DC-biased for optimal operation. The V CC  pull-up networks (L1, L2, L3, L4, R1, R5, R9 and R13) and the de-coupling capacitors (C2, C3, C4, C5, C19, C20, C21 and C22) provide the proper DC bias to the RF ±OUT nodes. A single 5V supply is required for the V CC  pins on the device.

A pair of stability networks have been added. They consist of a 1µF capacitor (C6 and C15) and 348Ω resistor (R4 and R14) in parallel at the LTC6432-15 inputs to ensure low frequency stability.

It is important to note that X8R capacitors are used in the RF signal path. The DC block and feedback caps have been specified as X8R capacitors. High capacitance density (high capacitor values in a small package) typically contribute distortion products due to their poor voltage coefficient. Film and NPO capacitors have low distortion but are unwieldy at 1µF values. As a compromise we have found that X8R capacitors exhibit low distortion at reasonable capacitance densities.

If  the  user is concerned with thermal heating and the associated reliability, the chip provides a means to determine the chip temperature. The T\_DIODE pin (turret E4) can be forward biased to ground with 1mA of current. The measured voltage will be an indicator of the chip junction temperature (T J ).

Please note that eight DNC pins are connected on the demo board. These connections are not utilized for normal operation and should be left open circuit on the final PCB.

Table 2 shows the function of each input and output on the board.

Table 2. DC2496A board I/O descriptions

| CONNECTOR | FUNCTION |
| - | - |
| J1 (IN) | Single-ended input. Impedance matched to 50Ω. Drive from a 50Ω network analyzer or signal source. |
| J4 (OUT) | Single-ended output. Impedance matched to 50Ω. Drives a 50Ω network analyzer or spectrum analyzer . |
| E4 (T_DIODE) | When forward biased, the measured voltage will be an indicator of the chip junction temperature (T J ). |
| E2 (V CC ) | Positive supply voltage source. |
| E3 (GND) | Supply ground. |

## operation

1

2

3

4

5

D

C

<!-- image -->

D

C

B

Figure 1. DC2496A-A Simplified Schematic

NOTE: UNLESS OTHERWISE SPECIFIED

1630 McCarthy Blvd.

Milpitas, CA 95035

Milpitas, CA 95035

1630 McCarthy Blvd.

Milpitas, CA 95035

1630 McCarthy Blvd.

APPROVALS

APPROVALS

APPROVALS

CUSTOMER NOTICE

CUSTOMER NOTICE

CUSTOMER NOTICE

ALL CAPACITORS ARE 0603.

1.  ALL RESISTORS ARE IN OHMS, 0603

Phone: (408)432-1900

Fax: (408)434-0507

LTC Confidential-For Customer Use Only

Fax: (408)434-0507

Phone: (408)432-1900

LTC Confidential-For Customer Use Only

Fax: (408)434-0507

Phone: (408)432-1900

LTC Confidential-For Customer Use Only

AK

JOHN C.

AK

JOHN C.

AK

JOHN C.

PCB DES.

PCB DES.

PCB DES.

LINEAR TECHNOLOGY HAS MADE A BEST EFFORT TO DESIGN A

APP ENG.

APP ENG.

APP ENG.

CIRCUIT THAT MEETS CUSTOMER-SUPPLIED SPECIFICATIONS;

HOWEVER, IT REMAINS THE CUSTOMER'S RESPONSIBILITY TO

VERIFY PROPER AND RELIABLE OPERATION IN THE ACTUAL

LINEAR TECHNOLOGY HAS MADE A BEST EFFORT TO DESIGN A

CIRCUIT THAT MEETS CUSTOMER-SUPPLIED SPECIFICATIONS;

HOWEVER, IT REMAINS THE CUSTOMER'S RESPONSIBILITY TO

VERIFY PROPER AND RELIABLE OPERATION IN THE ACTUAL

LINEAR TECHNOLOGY HAS MADE A BEST EFFORT TO DESIGN A

CIRCUIT THAT MEETS CUSTOMER-SUPPLIED SPECIFICATIONS;

HOWEVER, IT REMAINS THE CUSTOMER'S RESPONSIBILITY TO

VERIFY PROPER AND RELIABLE OPERATION IN THE ACTUAL

2.  ALL DNC PINS ON U1 ARE FOR LINEAR USE ONLY

A

TITLE:  DEMO CIRCUIT SCHEMATIC,

TITLE:  DEMO CIRCUIT SCHEMATIC,

TITLE:  DEMO CIRCUIT SCHEMATIC,

IC NO.

100kHz TO 1000MHz DIFFERENTIAL ADC DRIVER/AMPLIFIER

100kHz TO 1000MHz DIFFERENTIAL ADC DRIVER/AMPLIFIER

100kHz TO 1000MHz DIFFERENTIAL ADC DRIVER/AMPLIFIER

LTC6432-15

IC NO.

LTC6432-15

IC NO.

LTC6432-15

APPLICATION.  COMPONENT SUBSTITUTION AND PRINTED

APPLICATION.  COMPONENT SUBSTITUTION AND PRINTED

APPLICATION.  COMPONENT SUBSTITUTION AND PRINTED

CIRCUIT BOARD LAYOUT MAY SIGNIFICANTLY AFFECT CIRCUIT

CIRCUIT BOARD LAYOUT MAY SIGNIFICANTLY AFFECT CIRCUIT

CIRCUIT BOARD LAYOUT MAY SIGNIFICANTLY AFFECT CIRCUIT

PERFORMANCE OR RELIABILITY.  CONTACT LINEAR

PERFORMANCE OR RELIABILITY.  CONTACT LINEAR

PERFORMANCE OR RELIABILITY.  CONTACT LINEAR

TECHNOLOGY APPLICATIONS ENGINEERING FOR ASSISTANCE.

TECHNOLOGY APPLICATIONS ENGINEERING FOR ASSISTANCE.

TECHNOLOGY APPLICATIONS ENGINEERING FOR ASSISTANCE.

SCHEMATIC NO. AND REVISION:

SCHEMATIC NO. AND REVISION:

SCHEMATIC NO. AND REVISION:

700-DC2496A\_REV02

700-DC2496A\_REV02

700-DC2496A\_REV02

PCA BOM:

PCA BOM:

PCA BOM:

SKU NO.

SKU NO.

SKU NO.

## operation

1

2

3

4

5

C

B

<!-- image -->

D

C

B

Figure 2. DC2496A-B Simplified Schematic

NOTE: UNLESS OTHERWISE SPECIFIED

1630 McCarthy Blvd.

Milpitas, CA 95035

Milpitas, CA 95035

1630 McCarthy Blvd.

Milpitas, CA 95035

1630 McCarthy Blvd.

APPROVALS

APPROVALS

APPROVALS

CUSTOMER NOTICE

CUSTOMER NOTICE

CUSTOMER NOTICE

ALL CAPACITORS ARE 0603.

1.  ALL RESISTORS ARE IN OHMS, 0603

A

www.linear.com

www.linear.com

www.linear.com

Phone: (408)432-1900

Fax: (408)434-0507

LTC Confidential-For Customer Use Only

Fax: (408)434-0507

Phone: (408)432-1900

LTC Confidential-For Customer Use Only

Fax: (408)434-0507

Phone: (408)432-1900

LTC Confidential-For Customer Use Only

AK

JOHN C.

AK

JOHN C.

AK

JOHN C.

PCB DES.

PCB DES.

PCB DES.

LINEAR TECHNOLOGY HAS MADE A BEST EFFORT TO DESIGN A

APP ENG.

APP ENG.

APP ENG.

CIRCUIT THAT MEETS CUSTOMER-SUPPLIED SPECIFICATIONS;

HOWEVER, IT REMAINS THE CUSTOMER'S RESPONSIBILITY TO

VERIFY PROPER AND RELIABLE OPERATION IN THE ACTUAL

LINEAR TECHNOLOGY HAS MADE A BEST EFFORT TO DESIGN A

CIRCUIT THAT MEETS CUSTOMER-SUPPLIED SPECIFICATIONS;

HOWEVER, IT REMAINS THE CUSTOMER'S RESPONSIBILITY TO

VERIFY PROPER AND RELIABLE OPERATION IN THE ACTUAL

LINEAR TECHNOLOGY HAS MADE A BEST EFFORT TO DESIGN A

CIRCUIT THAT MEETS CUSTOMER-SUPPLIED SPECIFICATIONS;

HOWEVER, IT REMAINS THE CUSTOMER'S RESPONSIBILITY TO

VERIFY PROPER AND RELIABLE OPERATION IN THE ACTUAL

2.  ALL DNC PINS ON U1 ARE FOR LINEAR USE ONLY

A

TITLE:  DEMO CIRCUIT SCHEMATIC,

TITLE:  DEMO CIRCUIT SCHEMATIC,

TITLE:  DEMO CIRCUIT SCHEMATIC,

IC NO.

100kHz TO 1000MHz DIFFERENTIAL ADC DRIVER/AMPLIFIER

100kHz TO 1000MHz DIFFERENTIAL ADC DRIVER/AMPLIFIER

100kHz TO 1000MHz DIFFERENTIAL ADC DRIVER/AMPLIFIER

LTC6432-15

IC NO.

LTC6432-15

IC NO.

LTC6432-15

APPLICATION.  COMPONENT SUBSTITUTION AND PRINTED

APPLICATION.  COMPONENT SUBSTITUTION AND PRINTED

APPLICATION.  COMPONENT SUBSTITUTION AND PRINTED

CIRCUIT BOARD LAYOUT MAY SIGNIFICANTLY AFFECT CIRCUIT

CIRCUIT BOARD LAYOUT MAY SIGNIFICANTLY AFFECT CIRCUIT

CIRCUIT BOARD LAYOUT MAY SIGNIFICANTLY AFFECT CIRCUIT

PERFORMANCE OR RELIABILITY.  CONTACT LINEAR

PERFORMANCE OR RELIABILITY.  CONTACT LINEAR

PERFORMANCE OR RELIABILITY.  CONTACT LINEAR

TECHNOLOGY APPLICATIONS ENGINEERING FOR ASSISTANCE.

TECHNOLOGY APPLICATIONS ENGINEERING FOR ASSISTANCE.

TECHNOLOGY APPLICATIONS ENGINEERING FOR ASSISTANCE.

## operation

Figure 3 and Figure 4 show the two port DC2496A-A's and DC2496A-B's S-Parameters performances, and Figure 5

Figure 3. Demo Board DC2496A-A S-Parameters Performance

<!-- image -->

Figure 5. DC2496A-A OIP3, Gain and Noise Figure Performance

<!-- image -->

and Figure 6 show demo boards' typical linearity, noise figures and gain performances.

<!-- image -->

Figure 4. Demo Board DC2496A-B S-Parameters Performance

<!-- image -->

DC2496 F05

Figure 6. DC2496A-B OIP3, Gain and Noise Figure Performance

## operation

## Setup Signal Sources and Spectrum Analyzer

The LTC6432-15 is an amplifier with high linearity performance. Therefore, the output intermodulation products are very low. Even using high dynamic range test equipment, third-order intercept (IP3) measurements can drive test setups to their limits. Consequently, accurate measurement of IP3 for a low distortion IC such as the LTC6432-15 requires certain precautions to be observed in the test setup as well as the testing procedure.

## Set Up Signal Sources

Figure 7 shows a proposed IP3 test setup. This setup has low phase noise, good reverse isolation, high dynamic range, sufficient harmonic filtering and wideband impedance matching. The setup is outlined below:

- a.  High  performance  signal  generators  1  and  2  (HP8644A) are used. These suggested generators have low harmonic distortion and very low phase noise.
- b.  High  linearity  amplifiers  are  used  to  improve  the  reverse isolation.  This  prevents  cross  talk  between  the  two signal generators and provides higher output power.
- c.  A  low  pass  filter  is  used  to  suppress  the  harmonic content from interfering with the test signal. Note that second order inputs can 'mix' with the fundamental frequency  to  form  intermodulation  (IM)  products  of  their own. We suggest filtering the harmonics to -50dBc or better.
- d.  For  improved  VSWR,  distortion  and  isolation,  the H-6287-10  signal  combiner  from  Werlatone  covers the 100kHz to 50MHz band. It features &gt;30dB isolation over this band. From 20MHz to 1400MHz, we suggest the H9 signal combiner from MA/COM which features &gt;40dB isolation. Passive devices (e.g. combiners) with magnetic elements can contribute nonlinearity to the signal chain and should be used cautiously.
- e.  The  attenuator  pads  on  all  three  ports  of  the  signal combiner will further support isolation of the two input signal  sources.  They  also  reduce  reflections  and  promote maximum power transfer with wideband impedance matching.

## Set Up the Spectrum Analyzer

- a.  Adjust the spectrum analyzer for maximum possible resolution of the intermodulation products' amplitude in  dBc.  A  narrower resolution bandwidth will take a longer time to sweep.
- b.  Optimize the dynamic range of the spectrum analyzer by adjusting the input attenuation. First increase the spectrum  analyzer's  input  attenuation  (normally  in steps of 5 or 10dB). If the IM product levels decrease when the input attenuation is increased, then the input power level is too high for the spectrum analyzer to make a valid measurement. Most likely, the spectrum analyzer's 1st mixer was overloaded and producing its own IM products. If the IM reading holds constant with increased input attenuation, then a sufficient amount of attenuation was present. Adding too much attenuation will bury the intended IM signal in the noise floor. Therefore, select just enough attenuation to achieve a stable and valid measurement.
- c.  In order to achieve this valid measurement result, the test system must have lower total distortion than the DUT's  intermodulation.  For  example,  to  measure  a 53dBm OIP3, the measured intermodulation products will be -102dBc below a -13dBm/tone input level and the test system must have intermodulation products approximately -108dBc or better. For best results, the IM products and noise floor should measure at least -112dBc before connecting the DUT.

## Quick start proceDure

Demo Circuit 2496A-A can be set up to evaluate the performance of the LTC6432-15. Refer to Figure 7 for proper equipment connections and follow the procedure below:

## Two-Tone Measurement:

Connect all test equipment as suggested in Figure 7.

1.  The power labels of 'VCC 4.75V-5.25V' and GND directly correspond to the power supply. Typical current consumption of the LTC6432-15 is about 166mA.
2.  Apply two independent signals f1 and f2 from signal generator 1  and  signal  generator  2  at  5MHz  and  5.2MHz, while  setting  the  amplitude  to  -13dBm/tone  at  the  demo board input (J1).
3.  Monitor the output tone level on the spectrum analyzer. Adjust the signal generator levels such that the output power measures +2dBm/tone at the amplifier output J4, after correcting for external cable losses and attenuations.
4.  Change the spectrum analyzer's center frequency and observe the two IM3 tones at 0.2 MHz below and above the input frequencies. The frequencies of IM3 \_LOW  and

IM3\_HIGH  are 4.8MHz and 5.4MHz, respectively. The measurement levels should be approximately -102dBc; +  53dBm is  typical  OIP3  performance  for  the  DC2496A-A demo board at 5 MHz.

The OIP3 calculation is:

<!-- formula-not-decoded -->

## Where:

POUT  is the lower of the two fundamental output signal products.

∆IMD3 = P OUT  - P IM3 ; P IM3  is the higher of the two third-order intermodulation products.

## Single-Tone Measurement:

5.  Continue with step 4 above, turn off one signal source to measure gain and harmonic distortions.

## ADDITIONAl DOCUMENTATION

Refer to the demo board link from the LTC6432-15 product  page  for  BOM,  PCB,  Gerber ,  Check  Plots  and  full unabridged schematic.

Figure 7. Proper Measurement Equipment Setup

<!-- image -->

## DEMO MANUAl DC2496A-A/DC2496A-B

## DEMONSTRATION BOARD IMPORTANT NOTICE

Linear Technology Corporation (LTC) provides the enclosed product(s) under the following AS IS conditions:

This demonstration board (DEMO BOARD) kit being sold or provided by Linear Technology is intended for use for ENGINEERING DEVElOPMENT OR EVAlUATION PURPOSES ONlY and is not provided by LTC for commercial use. As such, the DEMO BOARD herein may not be complete in terms of required design-, marketing-, and/or manufacturing-related protective considerations, including but not limited to product safety measures typically found in finished commercial goods. As a prototype, this product does not fall within the scope of the European Union directive on electromagnetic compatibility and therefore may or may not meet the technical requirements of the directive, or other regulations.

If this evaluation kit does not meet the specifications recited in the DEMO BOARD manual the kit may be returned within 30 days from the date of delivery for a full refund. THE FOREGOING WARRANTY IS THE EXCLUSIVE WARRANTY MADE BY THE SELLER TO BUYER AND IS IN LIEU OF ALL OTHER WARRANTIES, EXPRESSED, IMPLIED, OR STATUTORY, INCLUDING ANY WARRANTY OF MERCHANTABILITY OR FITNESS FOR ANY PARTICULAR PURPOSE. EXCEPT TO THE EXTENT OF THIS INDEMNITY, NEITHER PARTY SHALL BE LIABLE TO THE OTHER FOR ANY INDIRECT, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES.

The user assumes all responsibility and liability for proper and safe handling of the goods. Further, the user releases LTC from all claims arising from the handling or use of the goods. Due to the open construction of the product, it is the user's responsibility to take any and all appropriate precautions with regard to electrostatic discharge. Also be aware that the products herein may not be regulatory compliant or agency certified (FCC, UL, CE, etc.).

No License is granted under any patent right or other intellectual property whatsoever. lTC assumes no liability for applications assistance, customer product design, software performance, or infringement of patents or any other intellectual property rights of any kind.

LTC currently services a variety of customers for products around the world, and therefore this transaction is not exclusive .

Please read the DEMO BOARD manual prior to handling the product . Persons handling this product must have electronics training and observe good laboratory practice standards. Common sense is encouraged .

This notice contains important safety information about temperatures and voltages. For further safety concerns, please contact a LTC application engineer.

Mailing Address:

Linear Technology 1630 McCarthy Blvd. Milpitas, CA 95035

Copyright © 2004, Linear Technology Corporation

<!-- image -->

<!-- image -->