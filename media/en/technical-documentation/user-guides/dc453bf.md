<!-- lastmod 2021-04-07 -->
<!-- image -->

## DESCRIPTION

Demonstration  circuit  453B  is  useful  for  evaluating  the LT1970A, a power amplifier with adjustable current limiting.    The  demo  circuit  is  available  in  two  versions; DC453B-A  with  up  to  500mA  of  output  current  and DC453B-B for applications with up to 5 Amps of output current.  For the 5 Amp version a Class B MOSFET based current boost stage has been added to the output section with current limit control still provided by the LT1970A.

The maximum output current of the board is set by two on-board  potentiometers  to  permit  independent  control of  the  sinking  and  sourcing  current  limit.    The  current limit adjustment can also be provided by external voltage sources. Symmetrical sourcing and sinking current limit with a single control is also possible.

## LT1970A DEMO CIRCUIT 453B QUICK START GUIDE

## LT1970A Power Amplifier with Adjustable Current Limiting

LEDs  provide  an  indication  of  faults  detected  by  the LT1970A.  Separate  indicators  illuminate  when  the  amplifier enters sourcing or sinking current limit and if the LT1970A overheats and enters thermal shutdown protection.

Several jumpers enable flexible amplifier operation. Configurations include:

- Q Single or dual power supplies
- Q Separate or common input stage and power output stage supplies
- Q AC or DC coupled inputs
- Q Non-Inverting gains of 1 or 2, Inverting gain of -1
- Q Separate or common current limit control

Design  files  for  this  circuit  board  are  available.  Call the LTC factory.

, LTC and LT are registered trademarks of Linear Technology Corporation. ThinSOT and PowerPath are trademarks of Linear Technology Corporation.

## TYPICAL PERFORMANCE SUMMARY

## T A  = 25°C, Common ±12V Supplies

| SYMBOL | PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - |
| V SUPPLY | Power Supply Range | Single Supply Dual Supply | 8 ±8 |  | 36 ±18 | V V |
| I OUT | Adjustable Output Current Limit Range | DC453B-A (LT1970A basic amplifier), Vcc ≥ 8V DC453B-B (Boosted) | ±4 ±0.04 |  | ±500 ±5 | mA A |
| BW S | Small Signal -3dB Bandwidth | DC453B-A (LT1970A basic amplifier) A V = +1, Vout=200mV P-P , R LOAD =100 Ω , DC453B-B (Boosted) A V = +1, Vout=200mV P-P , R LOAD =10 Ω | 1.6 7.2 |  |  | MHz KHz |
| BW L | Large Signal -3dB Bandwidth | DC453B-A (LT1970A basic amplifier) A V = +1, Vout=20V P-P , R LOAD =100 Ω DC453B-B (Boosted) A V = +1, Vout=10V P-P , R LOAD =10 Ω , |  | 58 7 |  | KHz KHz |
| SR | Slew Rate |  | 1.6 |  |  | V/µS |
| V SATH | Output Sat Voltage High | DC453B-A (LT1970A basic amplifier), V SAT =V+- V OUT Common ±12V Supplies, R LOAD =250 Ω Common ±12V Supplies, R LOAD =25 Ω | 1.4 | 2.1 0.1 |  | V V V |

<!-- image -->

## TYPICAL PERFORMANCE SUMMARY

T A  = 25°C, Common ±12V Supplies

| SYMBOL | PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - |
|  |  | DC453B-B (Boosted), See Operational Notes |  |  |  |  |
| V SATL | Output Sat Voltage Low | DC453B-A (LT1970A basic amplifier), V SAT = V OUT- V- Common ±12V Supplies, R LOAD =250 Ω Common ±12V Supplies, R LOAD =25 Ω Vcc/Vee=±12V and V+/V-=±5V, R LOAD =100 Ω Vcc/Vee=±12V and V+/V-=±5V, R LOAD =10 Ω DC453B-B (Boosted), See Operational Notes |  |  |  |  |
|  |  |  |  | 2.1 |  | V |
|  |  |  |  | 2.8 |  | V |
|  |  |  |  | 0.3 |  | V |
|  |  |  |  | 1.3 |  | V |
| I S | Total Quiescent Supply Current | No Load |  |  |  |  |
|  |  | DC453B-A (LT1970A basic amplifier) |  | 9 |  | mA |
|  |  | DC453B-B (Boosted) |  | 12 |  | mA |

## QUICK START PROCEDURE

Demonstration circuit 453B is easy to set up to evaluate the performance of the LT1970A. Before applying power to  the  amplifier,  configure  all  on-board  jumpers  for  the desired operation. Figure 1 provides an overview of how

## JP1: Input Signal Coupling, AC or DC

the placement of each of the jumpers adjusts the configuration. Position each jumper for the following results:

DC  coupling,  non-inverting,  applies  the  input  signal  directly  to  the  amplifier  +  input  with  a  5K Ω input  impedance,  inverting,  directly  connects  to  a  10K Ω resistor  to the amplifier - input.

AC coupling  connects  the  input  signal  through  a  series 10µF capacitor. Depending on the amplifier topology the lower -3dB corner frequency is in the range of 1.6Hz to 6.2Hz.

## JP2: Inverting (INV) or Non-Inverting (NI)

Directs the input signal for an Inverting or Non-Inverting amplifier.

## JP3: Input biasing for SINGLE or DUAL Power Supplies

DUAL  sets  the  DC  bias  of  the  inputs  and  output  to ground when symmetrical dual + and - power supplies are used.

SINGLE sets the DC bias of the inputs and output to ½ Vcc when a single power supply is used. This setting also biases the inputs and output to the midpoint of asymmetrical dual supplies.

Removing the shunt from this jumper can allow the power amplifier to bias at the same dc potential as the input signal for DC coupled single supply uses.

## JP4: Gain Configuration Setting

The four positions of this jumper configure the amplifier to  one  of  three  gain  values.  The  inset  diagram  on  the schematic, Figure 4, shows how the amplifier feedback is arranged for each jumper position. A small table is also included on the printed circuit board to serve as a ready reference for the jumper settings.

The jumper position shorting pins 2 and 3 provides the same configuration as shorting pins 3 and 4.

## JP5: Separate (S) or Common (C) Current Limit Control

Separate (S) position allows for the independent setting of the amplifier sourcing current limit and sinking current limit  through  two  10K  potentiometers  and  an  on-board 5V regulator. Any voltage between 0V and 5V applied to the  LT1970A  pins  VCSRC  and  VCSNK  sets  the  output current limit value.

<!-- image -->

Common (C) position connects the VCSRC and VCSNK input pins together to force the sourcing and sinking current limit values to be the same. With this setting, only the potentiometer labeled VCSRC adjusts the current limit control voltage.

## JP6: Vee biasing for SINGLE or DUAL Power Supplies

SINGLE setting connects the Vee supply of the LT1970A directly to ground.

DUAL setting connects the Vee supply to the VEE input jack.

.

With  the  Common  (COM)  selection  just  one  power source, a single positive supply, or one pair of plus and minus supplies, is required. This supply powers both the  input  stage  supplies  of  the  LT1970A,  Vcc  and  Vee, and the output stage supplies, V+ and V-. JP7: Common (COM) or Separate (SEP) Power Supplies

With the Separate (SEP) selection the output stage supplies must be provided separately to the V+ and Vinput jacks. This feature reduces power dissipation in the output stage by running the supplies at a lower value than the main amplifier input stage.

<!-- image -->

Figure 1. DC453B Jumper Configuration

<!-- image -->

## POWER CONNECTIONS

Figure 2 shows how to properly connect power to the 453B demo circuit.

Figure 2. Power Supply Connections

<!-- image -->

## OPTIONAL EXTERNAL CONNECTIONS

Several test point turrets have been added, see Figure 3, to make it easy to use external equipment to control the operation of the power amplifier.

<!-- image -->

Figure 3. External Control Options

<!-- image -->

## OPERATIONAL NOTES

## Minimum Supply Voltage

The LT1970A can operate with a total supply voltage of only 5 Volts. For convenience, a 5V regulator is included on DC453B to provide the control voltage for the current limit adjustments. To keep this regulator properly biased the minimum positive Vcc supply must be at least 8 Volts when using either a single or dual power supply. Lower supply voltage is possible if external current limit control voltages are provided.

## Current Limit Control

To ensure proper operation of the LT1970A two 100k Ω resistors to ground are connected to the two current limit control inputs. These resistors prevent open circuit control inputs with jumper JP5 removed. The effect of these resistors slightly attenuates the current limit control voltages  provided  by  the  on-board  potentiometers.  With separate  limit  control,  the  maximum  voltage  is  4.6V. When  tied  together  for  common  control  the  maximum voltage is 4.2V.

The  actual  current  limit  of  DC453B  is  actually  slightly greater than the expected nominal value at higher output current  levels  (greater  than  400mA  for  the  -A  version and 4A for the -B version). The reason for this is the inclusion  of  diode  package  D5.  The  back-to-back  diodes across the current sense inputs prevent erratic behavior in  the  unlikely  event  of  an  abrupt  output  short  circuit condition.  These  diodes  limit  the  maximum  voltage  difference seen at the sense amplifier inputs. When the voltage  across  the  sense  resistor,  Rsense,  exceeds  0.4 Volts, the diodes begin to conduct current and decrease the actual voltage difference seen by the sense amplifier.

## Boosted Current Version

DC453B-B  contains  complimentary  P  and  N  channel power MOSFETs for output current up to ±5A. The same easy voltage control of the output current is provided by the LT1970A. The current boost stage is a class B design intended for DC and low frequency applications.

<!-- image -->

The crossover distortion of this typical Class B design is apparent  at  frequencies  greater  than  7kHz.  Above  this frequency, the total  time in crossover becomes 10% or more of the period of a sine wave input.

The frequency response of the current boosted amplifier will vary as a function of the load resistance. Resistor R9, 100 Ω ,  and  the  load  resistor  create  an  attenuation  network inside the feedback loop of the amplifier. This causes the LT1970A to run at a higher closed loop gain than the  overall  amplifier  gain,  limiting  the  observed  output

<!-- formula-not-decoded -->

closed  loop  frequency  response.  The  -3dB  corner  frequency of the boosted amplifier is:

Where R F  (10K Ω ) and C 24  (220pf) are feedback components already provided on the board. Refer to the Figure 4 schematic. With no load, the non-inverting unity gain bandwidth is 72kHz. Depending on signal levels the usable bandwidth may be less due to the 1.6V/µs slew rate.

The  large  power  MOSFETs  in  the  output  stage  can  pull the output voltage very near the supply voltage rails. This can cause the sense amplifier inputs to exceed their input common  mode  voltage  range,  which  is  1V  away  from either  the  Vcc  or  Vee  supply  rail.  This  can  cause  what appears to be a latch-up condition where the output goes to one rail or the other and illuminates the current limit indicators.  Reducing  the  input  voltage  and  cycling  the power supplies will reset the amplifier back to normal. To prevent  this  from  occurring,  places  for  resistor  divider networks to reduce the voltages seen at the sense amplifier  inputs  are  provided.  These  are  resistors  R12 through R15 on the board. The identical divider networks should  ensure  that  the  peak  voltages  at  the  sense  amplifier  inputs  are  never  within  1  Volt  of  the  Vcc  or  Vee supply rails.

1

2

3

4

5

REVISION HISTORY

REVISION HISTORY

REVISION HISTORY

DATE

DATE

DATE

APPROVED

APPROVED

APPROVED

DESCRIPTION

DESCRIPTION

DESCRIPTION

REV

REV

REV

11-28-12

11-28-12

11-28-12

TIM R.

TIM R.

TIM R.

PRODUCTION

PRODUCTION

PRODUCTION

1

1

1

ECO

ECO

ECO

\_\_

\_\_

\_\_

VCC

VCC

TP13

C7

C7

C6

C6

INPUT

TP11

V+

+

+

10uF

10uF

C1

C1

GND

V+

+18V MAX

FET\_V+

0.1uF

0.1uF

10uF

35V

35V

10uF

INPUT\_OPA

TP1

25V

25V

TP12

(OPT.)

J1

J1

C9

C9

0.1uF

0.1uF

+

+

C8

C8

10uF

10uF

E4

FET\_V+

1

INPUT

D

35V

35V

TP6

R23

R23

*

TBD

TBD

R22

R22

*

TBD

TBD

RED

ISRC

AMB

ISNK

AMB

TSD

3

2

JP1

BNC

BNC

D

GND

AC

DC

VCC

E6

V+

VCC

D3

D2

D1

R4

10K

1

JP2

C11

C11

0.1uF

0.1uF

+

+

C10

C10

10uF

10uF

35V

35V

V-

SEP

COM

V-

2

4

6

A

R7

R7

R6

1.5K

1.5K

1.5K

R6

1.5K

R5

R5

1.5K

1.5K

TP10

ENABLE IN

NON

INV

2

R18

R18

4.99K

4.99K

-18V MAX

E5

V-

JP7

OUTPUT

SUPPLIES

VEE

R10

C12

C12

*

TBD

TBD

R3

R3

*

*

TBD

TBD

B

TSD

3

R19

VCC

1

3

5

S

TBD

TBD

R21

R21

*

TP14

ISNK

JP3

1

2.5K

VCC

+18V MAX

Q1

Q1

*

C21

C21

+

+

C20

C20

E1

IRF9530N

IRF9530N

G

TP15

2

SINGLE

C16

DUAL

10uF

10uF

C16

35V

35V

+

+

R17

R17

4.99K

4.99K

PFET

TP16

10uF

10uF

D

19

16

17

18

7

15

+IN

R27

R27

TP2

4.99K

4.99K

R20

4.99K

ISRC

3

0.1uF

0.1uF

35V

35V

GND

C23

C23

+

+

C22

C22

E2

OUT FET D

TP9

OPA OUT

TP5

0.1uF

0.1uF

10uF

10uF

35V

35V

VEE

D4

D4

10uF

10uF

BAT54WS

BAT54WS

25V

25V

C17

C17

JP4

1

VEE

2

V+

V+

ISRC

ISRC

ISNK

ISNK

TSD

TSD

VCC

VCC

ENABLE

ENABLE

+IN

+IN

9

U1

U1

3

C

-18V MAX

E3

R9

R9

3

OPA OUT

OPA OUT

1/2W

1/2W

*

R8

R8

*

100

100

V-

V-

SENSE+

SENSE+

FILTER

FILTER

SENSE-

SENSE-

VCSRC

VCSRC

VCSNK

VCSNK

VEE

VEE

VEE

VEE

VEE

VEE

VEE

VEE

-IN

-IN

8

VCC

LT1970A

LT1970A

COMMON

COMMON

14

VEE

4

C

5

R26

R26

10K

10K

1/2W

1/2W

JP4 SETTINGS

AC GAIN

DC GAIN

JP4

+2

+1

1-2

-1, +1

-1, +1

2-3

D

C24

2

4

5

6

13

12

20

10

11

1

VEE\_DEVICE

TP17

R16

R16

2K

2K

-1, +1

-1, +1

3-4

+2

+2

4-5

Q2

Q2

IRF530N

IRF530N

*

G

220pF

R29

VEE\_DEVICE

C15

C15

NFET

S

R28

R28

100K

100K

C5

C5

0.1uF

0.1uF

+

+

C4

C4

1uF

1uF

8

U2

U2

LTC3010EMS8E-5

LTC3010EMS8E-5

10uF

35V

35V

VCSNK

10uF

3

R11

JP4 SETTING DIAGRAM

FET\_V-

FET\_V-

*

C13

C13

*

TBD

TBD

3

1

D5

D5

2

100K

TP3

VCSNK

A

0-&gt; +5V

2

VR1

VR1

10K

10K

5

SHDN

IN

DUAL

SINGLE

2-3

IN

DUAL

SINGLE

1-2

SUPPLY

JP2

IN

TP7

BAV99

BAV99

SUPPLY

R30

100

R30

100

C18

TBD

B

JP2

2

1

R1

R1

1

INCREASE

CW

+5V

1

OUT

B

+

+

3

NC

3

B

2

SENSE

NC

6

-

NON

INV

-

NON

INV

R13

R12

*

S C

JP5

10K

10K

10K

10K

*

TBD

VCSRC/VCLCONT

VCSRC

3

1uF

C14

GND

NC

7

10uF

OUTPUT

R\_SENSE

10K

10K

OUTPUT

TP8

*

R15

R15

*

R14

R14

*

TP4

R2

R2

+5V MAX

2

VR2

4

J4

TBD

TBD

TBD

TBD

10K

10K

10K

1

INCREASE

CW

DUAL

SUPPLY

4-5

ONLY

JP2

IN

DUAL

SINGLE

3-4

GND

J6

R1K\_LOAD

R1K\_LOAD

1K

1K

SUPPLY

JP2

IN

(OPT.)

VEE

VEE\_DEVICE

+

+

-

NON

INV

-

10K

NON

INV

(OPT.)

OUTPUT

J2

J2

RF

RF

JP6

3

2

DUAL

10K

MONITOR

BNC

BNC

10K

10K

SINGLE

10K

10K

C2

C2

1

TBD

TBD

1630 McCarthy Blvd.

1630 McCarthy Blvd.

1630 McCarthy Blvd.

A

www.linear.com

www.linear.com

www.linear.com

Milpitas, CA 95035

Milpitas, CA 95035

Milpitas, CA 95035

Phone: (408)432-1900

Phone: (408)432-1900

Phone: (408)432-1900

APPROVALS

APPROVALS

APPROVALS

CUSTOMER NOTICE

CUSTOMER NOTICE

CUSTOMER NOTICE

LINEAR TECHNOLOGY HAS MADE A BEST EFFORT TO DESIGN A

LINEAR TECHNOLOGY HAS MADE A BEST EFFORT TO DESIGN A

LINEAR TECHNOLOGY HAS MADE A BEST EFFORT TO DESIGN A

* VERSION TABLE

A

Fax: (408)434-0507

Fax: (408)434-0507

Fax: (408)434-0507

LTC Confidential-For Customer Use Only

LTC Confidential-For Customer Use Only

LTC Confidential-For Customer Use Only

TECHNOLOGY

TECHNOLOGY

TECHNOLOGY

AK

AK

AK

PCB DES.

PCB DES.

PCB DES.

CIRCUIT THAT MEETS CUSTOMER-SUPPLIED SPECIFICATIONS;

CIRCUIT THAT MEETS CUSTOMER-SUPPLIED SPECIFICATIONS;

CIRCUIT THAT MEETS CUSTOMER-SUPPLIED SPECIFICATIONS;

HOWEVER, IT REMAINS THE CUSTOMER'S RESPONSIBILITY TO

HOWEVER, IT REMAINS THE CUSTOMER'S RESPONSIBILITY TO

HOWEVER, IT REMAINS THE CUSTOMER'S RESPONSIBILITY TO

SCHEMATIC

SCHEMATIC

SCHEMATIC

TITLE:

TITLE:

TITLE:

TIM R.

TIM R.

TIM R.

APP ENG.

APP ENG.

APP ENG.

VERIFY PROPER AND RELIABLE OPERATION IN THE ACTUAL

VERIFY PROPER AND RELIABLE OPERATION IN THE ACTUAL

VERIFY PROPER AND RELIABLE OPERATION IN THE ACTUAL

R3, R21

R22, R23

R13,R15

C12, C13

R\_SENSE

Q1, Q2

R12,R14

R8

R9, R10, R11

Assembly Type

TP22

TP21

TP20

TP19

TP18

APPLICATION.  COMPONENT SUBSTITUTION AND PRINTED

APPLICATION.  COMPONENT SUBSTITUTION AND PRINTED

APPLICATION.  COMPONENT SUBSTITUTION AND PRINTED

CIRCUIT BOARD LAYOUT MAY SIGNIFICANTLY AFFECT CIRCUIT

CIRCUIT BOARD LAYOUT MAY SIGNIFICANTLY AFFECT CIRCUIT

CIRCUIT BOARD LAYOUT MAY SIGNIFICANTLY AFFECT CIRCUIT

POWER OP AMP WITH ADJUSTABLE CURRENT LIMIT

POWER OP AMP WITH ADJUSTABLE CURRENT LIMIT

POWER OP AMP WITH ADJUSTABLE CURRENT LIMIT

PERFORMANCE OR RELIABILITY.  CONTACT LINEAR

PERFORMANCE OR RELIABILITY.  CONTACT LINEAR

PERFORMANCE OR RELIABILITY.  CONTACT LINEAR

NOT

INSTALLED

0 JUMPER

NOT

INSTALLED

1 OHM

NOT

NOT

&gt;=0.5W

INSTALLED

INSTALLED

NOT

INSTALLED

0 JUMPER

DC453B-A

NON BOOSTED

GND

REV.

REV.

REV.

1

1

1

LT1970A

LT1970A

DEMO CIRCUIT 453B

DEMO CIRCUIT 453B

LT1970A

DEMO CIRCUIT 453B

IC NO.

IC NO.

IC NO.

SIZE

SIZE

SIZE

TECHNOLOGY APPLICATIONS ENGINEERING FOR ASSISTANCE.

TECHNOLOGY APPLICATIONS ENGINEERING FOR ASSISTANCE.

TECHNOLOGY APPLICATIONS ENGINEERING FOR ASSISTANCE.

NOT

INSTALLED

0 JUMPER

INSTALLED

0.1 OHM

&gt;=3W

INSTALLED

NOT

INSTALLED

INSTALLED

100

DC453B-B

BOOSTED

N/A

N/A

N/A

THIS CIRCUIT IS PROPRIETARY TO LINEAR TECHNOLOGY AND

THIS CIRCUIT IS PROPRIETARY TO LINEAR TECHNOLOGY AND

THIS CIRCUIT IS PROPRIETARY TO LINEAR TECHNOLOGY AND

1

1

1

OF

OF

OF

1

1

1

SHEET

SHEET

SHEET

Wednesday, November 28, 2012

Wednesday, November 28, 2012

Wednesday, November 28, 2012

DATE:

DATE:

DATE:

SCALE = NONE

SCALE = NONE

SCALE = NONE

SUPPLIED FOR USE WITH LINEAR TECHNOLOGY PARTS.

SUPPLIED FOR USE WITH LINEAR TECHNOLOGY PARTS.

SUPPLIED FOR USE WITH LINEAR TECHNOLOGY PARTS.

1

2

3

4

5