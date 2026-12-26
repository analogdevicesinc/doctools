<!-- lastmod 2015-01-26 -->
## INSTRUCTION SET

| Arithmetic | Operations | Operations | bytes OSC periods | bytes OSC periods | Legend | Legend | Legend | Legend | Legend |
| - | - | - | - | - | - | - | - | - | - |
| ADD | A,source | add source to A | 1,2 | 12 | Rn register addressing using R0-R7 | Rn register addressing using R0-R7 | Rn register addressing using R0-R7 | Rn register addressing using R0-R7 | Rn register addressing using R0-R7 |
| ADD | A,#data | add source to A | 2 | 12 | direct 8bit internal address (00h-FFh) | direct 8bit internal address (00h-FFh) | direct 8bit internal address (00h-FFh) | direct 8bit internal address (00h-FFh) | direct 8bit internal address (00h-FFh) |
| ADDC | A,source | add source to A | 1,2 | 12 | @Ri indirect addressing using R0 or R1 | @Ri indirect addressing using R0 or R1 | @Ri indirect addressing using R0 or R1 | @Ri indirect addressing using R0 or R1 | @Ri indirect addressing using R0 or R1 |
| ADDC | A,#data | add with carry | 2 | 12 | source any of [Rn, direct, @Ri] | source any of [Rn, direct, @Ri] | source any of [Rn, direct, @Ri] | source any of [Rn, direct, @Ri] | source any of [Rn, direct, @Ri] |
| SUBB | A,source | subtract from A with borrow | 1,2 | 12 | dest any of [Rn, direct, @Ri] #data 8bit constant included in instruction | dest any of [Rn, direct, @Ri] #data 8bit constant included in instruction | dest any of [Rn, direct, @Ri] #data 8bit constant included in instruction | dest any of [Rn, direct, @Ri] #data 8bit constant included in instruction | dest any of [Rn, direct, @Ri] #data 8bit constant included in instruction |
| SUBB | A,#data | subtract from A with borrow | 2 | 12 | #data16 16bit constant included in instruction | #data16 16bit constant included in instruction | #data16 16bit constant included in instruction | #data16 16bit constant included in instruction | #data16 16bit constant included in instruction |
| INC | A | subtract from A with borrow | 1 | 12 | bit 8bit direct address of bit | bit 8bit direct address of bit | bit 8bit direct address of bit | bit 8bit direct address of bit | bit 8bit direct address of bit |
| INC | source | increment | 1,2 | 12 | rel signed 8bit offset | rel signed 8bit offset | rel signed 8bit offset | rel signed 8bit offset | rel signed 8bit offset |
| INC | DPTR * | subtract from A with borrow | 1 | 24 | addr11 11bit address in current 2K page | addr11 11bit address in current 2K page | addr11 11bit address in current 2K page | addr11 11bit address in current 2K page | addr11 11bit address in current 2K page |
| DEC | A | decrement | 1 | 12 | addr16 16bit address | addr16 16bit address | addr16 16bit address | addr16 16bit address | addr16 16bit address |
| DEC | source | subtract from A with borrow | 1,2 | 12 | INC DPTRincrements the 24bit value DPP/DPH/DPL | INC DPTRincrements the 24bit value DPP/DPH/DPL | INC DPTRincrements the 24bit value DPP/DPH/DPL | INC DPTRincrements the 24bit value DPP/DPH/DPL | INC DPTRincrements the 24bit value DPP/DPH/DPL |
| MUL | AB | multiply A by B | 1 | 48 | Logical Operations | Logical Operations | Logical Operations |  |  |
| DIV | AB | divide A by B | 1 | 48 | ANL A,source ANL A,#data logical AND ANL direct,A | 1,2 | 12 |  |  |
| DA | A | decimal adjust | 1 | 12 |  | 2 | 12 |  |  |
| Data Transfer Operations | Data Transfer Operations | Data Transfer Operations | bytes OSC periods | bytes OSC periods |  | 2 | 12 |  |  |
| MOV | A,source | move source to destination | 1,2 | 12 | ANL direct,#data | 3 | 24 |  |  |
| MOV | A,#data | move source to destination | 2 | 12 | ORL A,source | 1,2 | 12 |  |  |
| MOV | dest,A | move source to destination | 1,2 | 12 | ORL A,#data | 2 | 12 |  |  |
| MOV | dest,source | move source to destination | 1,2,3 | 24 | logical OR ORL direct,A | 2 | 12 |  |  |
| MOV | dest,#data | move source to destination | 2,3 | 12,24 | ORL direct,#data | 3 | 24 |  |  |
| MOV DPTR,#data16 | MOV DPTR,#data16 | MOV DPTR,#data16 | 3 | 24 | XRL A,source | 1,2 | 12 |  |  |
| MOVC A,@A+DPTR move from code memory | MOVC A,@A+DPTR move from code memory | MOVC A,@A+DPTR move from code memory | 1 | 24 | XRL A,#data logical XOR | 2 | 12 |  |  |
| MOVC A,@A+PC | MOVC A,@A+PC | MOVC A,@A+PC | 1 | 24 | XRL direct,A | 2 | 12 |  |  |
| MOVX A,@Ri | MOVX A,@Ri | MOVX A,@Ri | 1 | 24 | XRL direct,#data | 3 | 24 |  |  |
| MOVX A,@DPTR move to/from | MOVX A,@DPTR move to/from | MOVX A,@DPTR move to/from | 1 | 24 | A clear A to zero | 1 | 12 |  |  |
| data memory MOVX @Ri,A | data memory MOVX @Ri,A | data memory MOVX @Ri,A | 1 | 24 | CLR CPL A complement A | 1 | 12 |  |  |
| MOVX @DPTR,A | MOVX @DPTR,A | MOVX @DPTR,A |  |  | RL A rotate A left | 1 | 12 |  |  |
|  |  |  | 1 | 24 | A ...through C | 1 | A ...through C |  |  |
| PUSH | direct | push onto stack | 2 | 24 | RLC | RLC | 12 |  |  |
| POP direct pop from stack 2 24 XCH A,source exchange bytes 1,2 12 XCHD A,@Ri exchg low digits 1 12 Program Branching bytes OSC periods | POP direct pop from stack 2 24 XCH A,source exchange bytes 1,2 12 XCHD A,@Ri exchg low digits 1 12 Program Branching bytes OSC periods | POP direct pop from stack 2 24 XCH A,source exchange bytes 1,2 12 XCHD A,@Ri exchg low digits 1 12 Program Branching bytes OSC periods | POP direct pop from stack 2 24 XCH A,source exchange bytes 1,2 12 XCHD A,@Ri exchg low digits 1 12 Program Branching bytes OSC periods | POP direct pop from stack 2 24 XCH A,source exchange bytes 1,2 12 XCHD A,@Ri exchg low digits 1 12 Program Branching bytes OSC periods | Boolean Variable Manipulation | bytes | OSC periods |  |  |
| ACALL addr11 call subroutine | ACALL addr11 call subroutine | ACALL addr11 call subroutine | 2 | 24 | CLR C clear bit to zero | 1 | 12 |  |  |
| LCALL | addr16 | LCALL | 3 | 24 | CLR bit SETB C | 2 | 12 |  |  |
| RET return from sub. | RET return from sub. | RET return from sub. | 1 | 24 | set bit to one | set bit to one | set bit to one |  |  |
| AJMP | addr11 | AJMP | 2 | 24 | SETB bit | 1 | 12 |  |  |
|  |  |  | 3 |  | CPL C complement bit bit | 2 | 12 |  |  |
| LJMP addr16 jump | LJMP addr16 jump | LJMP addr16 jump |  | 24 | CPL | CPL | CPL |  |  |
| SJMP rel | SJMP rel | SJMP rel | 2 1 | 24 24 | ANL C,bit AND bit with C | 2 | 24 |  |  |
| JMP @A+DPTR | JMP @A+DPTR | JMP @A+DPTR |  |  | ANL C,/bit ...NOTbit with C | 2 | 24 |  |  |
| JZ | rel | jump if A = 0 | 2 | 24 |  | 2 | 24 |  |  |
|  |  |  | 2 | 24 | ORL C,bit OR bit with C ORL C,/bit ...NOTbit with C | 2 | 24 |  |  |
| JNZ rel jump if A not 0 | JNZ rel jump if A not 0 | JNZ rel jump if A not 0 |  |  |  |  |  |  |  |
| CJNE A,direct,rel | CJNE A,direct,rel | CJNE A,direct,rel | 3 3 | 24 | MOV C,bit move bit to bit | 2 | 12 |  |  |
| CJNE A,#data,rel compare and jump if not | CJNE A,#data,rel compare and jump if not | CJNE A,#data,rel compare and jump if not | 3 | 24 | MOV bit,C | 2 | 24 |  |  |
| CJNE Rn,#data,rel equal CJNE @Ri,#data,rel | CJNE Rn,#data,rel equal CJNE @Ri,#data,rel | CJNE Rn,#data,rel equal CJNE @Ri,#data,rel | 3 | 24 | JC rel jump if C set JNC rel jmp if C not set | 2 | 24 24 |  |  |
|  |  |  |  | 24 |  | 2 |  |  |  |
|  |  |  | 2 | 24 |  | 3 | 24 |  |  |
| DJNZ Rn,rel decrement and jump if not zero DJNZ direct, rel | DJNZ Rn,rel decrement and jump if not zero DJNZ direct, rel | DJNZ Rn,rel decrement and jump if not zero DJNZ direct, rel |  |  | JB bit,rel jump if bit set | JB bit,rel jump if bit set | JB bit,rel jump if bit set |  |  |
| NOP no operation | NOP no operation | NOP no operation | 3 1 | 24 | JNB bit,rel jmp if bit not set JBC bit, rel jmp&clear if | 3 3 | 24 24 |  |  |
|  |  |  |  | 12 | set | set | set |  |  |

## ASSEMBLER DIRECTIVES

| EQU | define symbol | DW | store word values in program memory |
| - | - | - | - |
| DATA | define internal memory symbol | ORG | set segment location counter |
| IDATA | define indirect addressing symbol | END | end of assembly source file |
| XDATA | define external memory symbol | CSEG | select program memory space |
| BIT | define internal bit memory symbol | XSEG | select external data memory space |
| CODE | define program memory symbol | DSEG | select internal data memory space |
| DS | reserve bytes of data memory | ISEG | select indirectly addressed internal |
| DBIT | reserve bits of bit memory |  | data memory space |
| DB | store byte values in program memory | BSEG | select bit addressable memory space |

| 1 | 56 | P1.0 / T2 |
| - | - | - |
| 2 | 1 | P1.1 / T2EX |
| 3 | 2 | P1.2 / I EXC 1 / DAC |
| 4 | 3 | P1.3 / I EXC 2 / AIN5 |
| 5 | 4,5 | AV DD |
| 6 | 6,7,8 | AGND |
| 7 | 9 | REFIN- |
| 8 | 10 | REFIN+ |
| 9 | 11 | P1.4 / AIN1 |
| 10 | 12 | P1.5 / AIN2 |
| 11 | 13 | P1.6 / AIN3 |
| 12 | 14 | P1.7 / AIN4 / DAC |
| 13 | 15 | SS |

1

2

3

4

5

6

7

8

9

10

11

12

13

PQFP

| 14 | 16 | MISO |
| - | - | - |
| 15 | 17 | RESET |
| 16 | 18 | P3.0 / RxD |
| 17 | 19 | P3.1 / TxD |
| 18 | 20 | P3.2 / INT0 |
| 19 | 21 | P3.3 / INT1 |
| 20 | 22 | DV DD |
| 21 | 23 | DGND |
| 22 | 24 | P3.4 / T0 |
| 23 | 25 | P3.5 / T1 |
| 24 | 26 | P3.6 / WR |
| 25 | 27 | P3.7 / RD |
| 26 | 28 | SCLOCK / D0 |

## PIN FUNCTIONS

55

54

43

44

45

46

47

48

49

50

51

52

53

pin 1 identifier

ADuC816

56pin CSP

TOP VIEW

(not to scale)

15

16

17

18

26

25

24

23

22

21

20

19

CSP

| 40 | 43 | EA |
| - | - | - |
| 41 | 44 | PSEN |
| 42 | 45 | ALE |
| 43 | 46 | P0.0 / AD0 |
| 44 | 47 | P0.1 / AD1 |
| 45 | 48 | P0.2 / AD2 |
| 46 | 49 | P0.3 / AD3 |
| 47 | 50 | DGND |
| 48 | 51 | DV DD |
| 49 | 52 | P0.4 / AD4 |
| 50 | 53 | P0.5 / AD5 |
| 51 | 54 | P0.6 / AD6 |
| 52 | 55 | P0.7 / AD7 |

| 27 | 29 | MOSI / D1 |
| - | - | - |
| 28 | 30 | P2.0 / A8 / A16 |
| 29 | 31 | P2.1 / A9 / A17 |
| 30 | 32 | P2.2 / A10 / A18 |
| 31 | 33 | P2.3 / A11 / A19 |
| 32 | 34 | XTAL1 (in) |
| 33 | 35 | XTAL2 (out) |
| 34 | 36 | DV DD |
| 35 | 37,38 | DGND |
| 36 | 39 | P2.4 / A12 / A20 |
| 37 | 40 | P2.5 / A13 / A21 |
| 38 | 41 | P2.6 / A14 / A22 |
| 39 | 42 | P2.7 / A15 / A23 |

## PROGRAM MEMORY SPACE (read only)

<!-- image -->

## INTERRUPT VECTOR ADDRESSES

| Interrupt Bit | Interrupt Name | Vector Address | Priority within Level |
| - | - | - | - |
| PSMCON.5 | Power Supply Monitor Interrupt | 43h | 1 |
| WDS | WatchDog Timer Interrupt | 5Bh | 2 |
| IE0 | External Interrupt 0 | 03h | 3 |
| RDY0/RDY1 | End of ADC Conversion Interrupt | 33h | 4 |
| TF0 | Timer0 Overflow Interrupt | 0Bh | 5 |
| IE1 | External Interrupt 1 | 13h | 6 |
| TF1 | Timer1 Overflow Interrupt | 1Bh | 7 |
| ISPI | SPI Interrupt | 3Bh | 8 |
| RI/TI | UART Interrupt | 23h | 9 |
| TF2/EXF2 | Timer2 Interrupt | 2Bh | 10 |
| TIMECON.2 | Time Interval Counter Interrupt | 53h | 11 |

42

41

40

39

38

37

36

35

34

33

32

31

30

29

1

2

3

4

5

6

7

8

9

10

11

12

13

14

56

27

28

52

14

51

50

49

43

44

45

46

47

48

42

pin 1 identifier

ADuC816

52pin PQFP

TOP VIEW

(not to scale)

41

40

39

38

37

36

35

34

33

32

31

30

29

28

27

15

16

17

18

19

20

21

22

23

24

25

26

G02416-2.5-02/02 (A)

## PRINTED IN U.S.A.

<!-- image -->

## MicroConverter ® Quick Reference Guide

## a 'Data Acquisition System on a Chip'

ADC:

16bit SD with programmable gain, plus 16bit SD auxiliary ADC

DAC:

12bit, 15µs, voltage output, rail-to-rail &lt;1LSB DNL

EEPROM: 8K bytes Flash/EE program memory 640 bytes Flash/EE data memory

## microcontroller:

industry standard 8052 32 I/O lines, programmable PLL clock (98KHz to 12MHz from 32KHz crystal)

other on-chip features:

calibrated temperature sensor, power supply monitor, watchdog timer, flexible serial interface ports, voltage reference, time interval counter

## the ADuC816 is:

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

DATA MEMORY:

decimal address HEX

address

127

...

48

47

46

45

44

43

42

41

40

39

38

37

36

35

34

33

32

31

30

29

28

27

26

25

24

23

22

21

20

19

18

17

16

15

14

13

12

11

10

9

8

7

6

5

4

3

2

1

0

7Fh

...

30h

2Fh

2Eh

2Dh

2Ch

2Bh

2Ah

29h

28h

27h

26h

25h

24h

23h

22h

21h

20h

1Fh

1Eh

1Dh

1Ch

1Bh

1Ah

19h

18h

17h

16h

15h

14h

13h

12h

11h

10h

0Fh

0Eh

0Dh

0Ch

0Bh

0Ah

09h

08h

07h

06h

05h

04h

03h

02h

01h

00h General Purpose Area Bit Addressable Area R7

R6

R5

R4

R3

R2

R1

R0

R7

R6

R5

R4

R3

R2

R1

R0

R7

R6

R5

R4

R3

R2

R1

R0

R7

R6

R5

R4

R3

R2

R1

R0

Register

Bank 3

Register

Bank 2

Register

Bank 1

Register

Bank 0

RAM, SFRs, user Flash/EE  (all read/write)

LOWER RAM

MSB

address

7Fh

77h

6Fh

67h

5Fh

57h

4Fh

47h

3Fh

37h

2Fh

27h

1Fh

17h

0Fh

07h

9Fh

00h

FFh

00h

lower RAM

details

7Eh

76h

6Eh

66h

5Eh

56h

4Eh

46h

3Eh

36h

2Eh

26h

1Eh

16h

0Eh

06h

7Dh

75h

6Dh

65h

5Dh

55h

4Dh

45h

3Dh

35h

2Dh

25h

1Dh

15h

0Dh

(bit addresses)

7Ch

7Bh

74h

6Ch

64h

5Ch

54h

4Ch

44h

3Ch

34h

2Ch

24h

1Ch

14h

0Ch

73h

6Bh

63h

5Bh

53h

4Bh

43h

3Bh

33h

2Bh

23h

1Bh

13h

0Bh

7Ah

72h

6Ah

62h

5Ah

52h

4Ah

42h

3Ah

32h

2Ah

22g

1Ah

12h

0Ah

79h

71h

69h

61h

59h

51h

49h

41h

39h

31h

29h

21h

19h

11g

09h

05h

04h

03h

02h

01h

DATA MEMORY SPACE

(read/write area)

( page 159 )

FFFFFFh

640 bytes

(160 pages)

data

Flash/EE

(accessible

through

SFRs)

(   page 0   )

128 bytes

upper RAM

(indirect

addressing

only)

128 bytes

lower RAM

(direct or

indirect

addressing)

LSB

address

78h

70h

68h

60h

58h

50h

48h

40h

38h

30h

28h

20h

18h

10h

08h

00h

SFRs

(direct

addressing

only)

000000h

SFR details

external

data

memory

(16MEG

addressable)

(reserved)

(reserved)

DACCON

DACH

DACL

(reserved)

(reserved)

SPICON

SPR0

SPR1

CPHA

CPOL

SPIM

SPE

WCOL

ISPI

00h

FDh

00h

FCh

00h

FBh

04h

F8h

0

F8h

0

F9h

1

FAh

0

FBh

0

FCh

0

FDh

0

FEh

0

FFh SPIDAT

(reserved)

(reserved)

(reserved)

(reserved)

(not used)

(reserved)

(reserved)

B

MAP KEY

SFR MAP &amp; RESET VALUES

DEh

00h

03h

DFh

00h

DDh

00h

DCh

00h

DBh

00h

DAh

00h

D8h

0

D8h

0

D9h

0

DAh

0

DBh

0

DCh

0

DDh

0

DEh

80h

E5h

00h

E4h

80h

E3h

00h

E2h

00h

E0h

0

E0h

0

E1h

0

E2h

0

E3h

0

E4h

0

E5h

0

E6h

0

0

E7h PSMCON

(reserved)

ADC1H

ADC1L

ADC0H

ADC0M

(reserved)

ADCSTAT

ERR1

ERR0

NOXREF

CAL

RDY1

RDY0

DFh

mnemonic

address BFh PLLCON

EDATA4

(reserved)

(reserved)

(reserved)

(not used)

(reserved)

ICON

SF

ADC1CON

ADC0CON

ADCMODE

PSW

P

F1

OV

RS0

RS1

F0

AC

CY

(reserved)

TH2

TL2

RCAP2H

RCAP2L

(reserved)

T2CON

CAP2

CNT2

TR2

EXEN2

TCLK

RCLK

EXF2

EADRL

(reserved)

(reserved)

(reserved)

CHIPID

(reserved)

WDCON

WDWR

WDE

WDS

WDIR

PRE0

PRE1

PRE2

00h

C6h

16h

C2h

10h

C0h

0

C0h

0

C1h

0

C2h

0

C3h

1

C4h

0

C5h

0

C6h

0

C7h

00h

BEh

00h

BDh

00h

BCh

00h

B9h

00h

B8h

0

B8h

0

B9h

0

BAh

0

BBh

0

BCh

0

BDh

0

BEh

0

FFh

B0h

1

B0h

1

B1h

1

B2h

1

B3h

1

B4h

1

B5h

1

B6h

1

BFh B7h RD

00h

CDh

00h

CCh

00h

CBh

00h

CAh

00h

C8h

0

C8h

0

C9h

0

CAh

0

CBh

0

CCh

0

CDh

0

CEh

0

TF2

CFh PRE3

these bits are contained in

SPR1

F9h SPR0

F8h A0h A9h

00h

A8h

0

A8h

0

A9h

0

AAh

0

ABh

0

ACh

0

ADh

0

AEh

0

00h

A6h

00h

A5h

00h

A4h

00h

A3h

00h

A2h

00h

A1h

FFh

A0h

1

A0h

1

A1h

1

A2h

1

A3h

1

A4h

1

A5h

1

A6h

1

EA

A7h

AFh

this byte

SPICON

F8h

0

00h

0

reset value

* calibration coefficients are preconfigured at power-up to factory calibrated values

EDATA3

EDATA2

EDATA1

(reserved)

(reserved)

ECON

IP

PX0

PT0

PX1

PT1

PS

PT2

PADC

(reserved)

(reserved)

(not used)

(not used)

(not used)

(not used)

P3

RXD

TXD

INT0

INT1

T0

T1

WR

(reserved)

(reserved)

(reserved)

(reserved)

(reserved)

IEIP2

IE

EX0

ET0

EX1

ET1

ES

ET2

EADC

(not used)

INTVAL

HOUR

MIN

SEC

HTHSEC

TIMECON

P2

D7h

00h

D5h

45h

D4h

00h

D3h

07h

D2h

00h

D1h

00h

D0h

0

D0h

0

D1h

0

D2h

0

D3h

0

D4h

0

D5h

0

D6h

0

D7h

00h

F7h

00h

F0h

0

F0h

0

F1h

0

F2h

0

F3h

0

F4h

0

F5h

0

F6h

0

F7h

(reserved)

(reserved)

GN1H*

GN1L*

GN0H*

GN0M*

(reserved)

DCON

D0EN

D0

D1EN

D1

~59h

EDh

~9Ah

ECh

~53h

EBh

~55h

EAh

00h

E8h

0

E8h

0

E9h

0

EAh

0

EBh

0

ECh

0

EDh

0

EEh

0

EFh

(reserved)

(reserved)

OF1H

OF1L

OF0H

OF0M

(reserved)

ACC

(not used)

(not used)

(not used)

(not used)

(reserved)

(reserved)

SBUF

SCON

RI

TI

RB8

TB8

REN

SM2

SM1

SM0

00h

99h

00h

98h

0

98h

0

99h

0

9Ah

0

9Bh

0

9Ch

0

9Dh

0

9Eh

0

9Fh

(not used)

(not used)

(not used)

(not used)

(not used)

(not used)

(not used)

P1

T2

T2EX

FFh

90h

1

90h

1

91h

1

92h

1

93h

1

94h

1

95h

1

96h

1

97h TF1

00h

8Dh

00h

8Ch

00h

8Bh

00h

8Ah

00h

89h

00h

88h

0

88h

0

89h

0

8Ah

0

8Bh

0

8Ch

0

8Dh

0

8Eh

0

8Fh

mnemonic

reset value

address

(reserved)

(reserved)

TH1

TH0

TL1

TL0

TMOD

TCON

IT0

IE0

IT1

IE1

TR0

TF0

TR1

PCON

(reserved)

(reserved)

DPP

DPH

DPL

SP

P0

00h

87h

00h

84h

00h

83h

00h

82h

07h

81h

FFh

80h

1

80h

1

81h

1

82h

1

83h

1

84h

1

85h

1

86h

1

87h ADCSTAT

## SFR DESCRIPTIONS

ADC Status Register

RDY0

primary ADC ready flag

RDY1

CAL

NOXREF

ERR0

auxiliary ADC ready flag

calibration flag

no external reference flag

primary ADC error flag

ERR1

auxiliary ADC error flag

ADCMODEADC Mode Register

ADMODE.5

primary ADC enable bit

ADMODE.4

ADMODE.2

ADMODE.1

auxiliary ADC enable bit

mode bits

[powerdown, idle, sngl-conv, cont-conv,

ADMODE.0

zero-selfcal, fs-selfcal, zero-syscal, fs-syscal]

ADC0CON Primary ADC Control Register

AD0CON.7

(this bit must contain zero)

AD0CON.6

AD0CON.5

AD0CON.4

AD0CON.3

AD0CON.2

AD0CON.1

external reference select bit (0=internal ref)

channel selection bits:

[AIN1-AIN2,AIN3-AIN4,AIN2-AIN2,AIN3-AIN2]

unipolar select bit (0=bipolar)

range select bits:

[±20mV, ±40mV, ±80mV, ±160mV, ±320mV,

AD0CON.0

±640mV, ±1.28V, ±2.56V]

ADC1CON Auxiliary ADC Control Register

AD1CON.6

external reference select bit (0=internal ref)

AD1CON.5

AD1CON.4

channel selection bits:

[AIN3, AIN4, TEMP, AIN5]

AD1CON.3

unipolar select bit (0 = bipolar)

SF Sync Filter Register:  f ADC  = 4,096Hz ÷ (3·SF)

OF0H,OF0M,OF0L

ADC0 offset coefficient

OF1H,OF1L

ADC1 offset coefficient

GN0H,GN0M,GN0L ADC0 gain coefficient

GN1H,GN1L

ADC1 gain coefficient

ADC0H,ADC0M

ADC1H,ADC1L

ADC0 data

ADC1 data

ICON

Current Source Control Register

ICON.6

ICON.5

ICON.4

ICON.3

ICON.2

ICON.1

burnout current enable bit

ADC1 current correction bit (0=correction off)

ADC0 current correction bit (0=correction off)

I2 pin select bit [0=pin4 / 1=pin3]

I1 pin select bit [0=pin3 / 1=pin4]

I2 enable bit (0=disable)

ICON.0

I1 enable bit (0=disable)

DACCON

DAC Control register

DACCON.4

DACCON.3

DACCON.2

DACCON.1

DAC pin select bit [0=pin3 / 1=pin12]

ModeSelect (0=12bit, 1=8bit)

RangeSelect (0=2.5V, 1=AVDD)

Clear DAC (0=0V, 1=normal operation)

DACCON.0

PowerDown DAC (0=off, 1=on)

DACH,DACL

DAC data registers

PLLCON

PLL Control Register

PLLCON.7

PLLCON.6

PLLCON.5

PLLCON.4

PLLCON.3

PLLCON.2

PLLCON.1

oscillator powerdown control bit (0=normal)

PLL lock indicator flag (0=out of lock)

(this bit must contain zero)

EA detect status bit (reflects state of EA pin)

'fast interrupt' control bit (0=normal)

3-bit clock divideer value, 'CD' (default=3):

f CORE  = 12,582,912Hz ÷ 2 CD

PLLCON.0

TIMECON Time Interval Counter Control Register

TIMECON.6

24hour select bit (0=255hour)

TIMECON.5

TIMECON.4

TIMECON.3

TIMECON.2

TIMECON.1

TIMECON.0

INTVAL

HTHSEC

SEC

MIN

HOUR

CHIPID

ECON

interval timebase select bits

[128th sec, seconds, minutes, hours]

single time interval control bit (0=reload&amp;restart)

time interval interrupt bit, 'TII'

time interval enable bit (0=disable&amp;clear)

time clock enable bit (0=disable)

TIC Interval Register

TIC Elapsed 128th Second Register

TIC Elapsed Seconds Register

TIC Elapsed Minutes Register

TIC Elapsed Hours Register

Chip ID Register  (1X hex = ADuC816)

Data Flash/EE comand register

01h READ page

81h READ byte

02h PROGRAM page

04h VERIFY page

05h ERASE page

06h ERASE ALL

82h

0Fh PROGRAM byte EXIT ULOAD mode

F0h ENTER ULOAD mode

(all others reserved)

EADRH,EADRL

Data Flash/EE address registers

EDATA1,EDATA2,EDATA3,EDATA4

Data Flash/EE data registers

SPICON

SPI Control register

ISPI

WCOL

SPE

SPIM

CPOL

CPHA

SPR1

SPI inturrupt (set at end of SPI transfer)

write collision error flag

SPI enable (0=DCON enable, 1=SPI enable)

master mode select (0=slave)

clock polarity select (0=SCLK idles low)

clock phase select (0=leading edge latch)

SPI bitrate select bits

SPR0

bitrate = FCORE / [2, 4, 8, 16]

SPIDAT

SPI Data register

DCON

D0 &amp; D1 Control register

(enabled if SPE=0, see SPICON register above)

D1

D1 output bit

D1EN

D0

D1 output enable (0=disable)

D0 output bit

D0EN

D0 output enable (0=disable)

WDCON

Watchdog Timer control register

PRE3

PRE2

PRE1

PRE0

WDIR

WDS

WDE

WDWR

watchdog timeout selection bits

0000-0111 = timeout=[15.6, 31.2, 62.5, 125, 500

1000 = immediate reset

1000, 2000] ms

all others codes = reserved

watchdog interrupt response enable

watchdog status flag

watchdog enable

watchdog write enable Power Supply Monitor control register PSMCON

PSMCON.7

PSMCON.6

PSMCON.5

PSMCON.4

PSMCON.3

PSMCON.2

PSMCON.1

PSMCON.0

SP

IE

EA

EADC

ET2

ES

ET1

EX1

ET0

EX0

IEIP2

IEIP2.7

IEIP2.6

IEIP2.5

IEIP2.4

IEIP2.3

IEIP2.2

IEIP2.1

IEIP2.0

IP

IP.7

PADC

PT2

PS

PT1

PX1

PT0

PX0

DVDD compare bit (0=fault)

AVDD compare bit (0=fault)

PSM interrupt bit

DVDD trip point select bits

[4.63V, 3.08V, 2.93V, 2.63V]

AVDD trip point select bits

[4.63V, 3.08V, 2.93V, 2.63V]

PSM powerdown control (1=on / 0=off)

Stack Pointer

Interrupt Enable register #1

enable inturrupts (0=all inturrupts disabled)

enable RDY0/RDY1 (ADC interrupt)

enable TF2/EXF2 (Timer2 overflow interrupt)

enable RI/TI (serial port interrupt)

enable TF1 (Timer1 overflow interrupt)

enable IE1 (external interrupt 1)

enable TF0 (Timer0 overflow interrupt)

enable IE0 (external  interrupt 0)

Interrupt Enable/Priority register #2

(not used)

pirority of TII interrupt (timer interval)

priority of PSMI interrupt (power supply monitor)

priority of ISPI interrupt (serial interface)

(this bit must contain zero)

enable TII interrupt (timer interval)

enable PSMI interrupt (power supply monitor)

enable ISPI interrupt (serial interface)

Interrupt Priority register

(not used)

priority of RDY0/RDY1 (ADC interrupt)

priority of TF2/EXF2 (Timer2 overflow interrupt)

priority of RI/TI (serial port interrupt)

priority of TF1 (Timer1 overflow interrupt)

priority of IE1 (external INT1)

priority of TF0 (Timer0 overflow interrupt)

priority of IE0 (external INT0)

TMOD

Timer Mode register

TMOD.3/.7

TMOD.2/.6

TMOD.1/.5

gate control bit (0=ignore INTx)

counter/timer select bit (0=timer)

timer mode selecton bits

TMOD.0/.4

[13bitT, 16bitT/C, 8bitT/Creload, 2x8bitT]

(upper nibble = Timer1, lower nibble = Timer0)

TCON

Timer Control register

TF1

TR1

TF0

TR0

IE1

IT1

IE0

Timer1 overflow flag

Timer1 run control (0=off, 1=run)

Timer0 overflow flag

Timer0 run control (0=off, 1=run)

external INT1 flag

IE1 type (0=level trig, 1=edge trig)

external INT0 flag

IT0

IE0 type (0=level trig, 1=edge trig)

TH0,TL0

Timer0 registers

TH1,TL1

T2CON

Timer1 registers

Timer2 Control register

TF2

overflow flag

EXF2

RCLK

TCLK

EXEN2

TR2

CNT2

external flag

receive clock enable (0=Timer1 used for RxD clk)

transmit clock enable (0=Timer1 used for TxD clk)

external enable (0=ignore T2EX, 1=cap/rld on T2EX)

run control (0=stop, 1=run)

timer/counter select (0=timer, 1=counter)

CAP2

capture/reload select (0=reload, 1=capture)

TH2,TL2

Timer2 register

RCAP2H,RCAP2L

P0

Port0 register

P1

P1.2-1.7

T2EX

T2

P2

P3

RD

WR

T1

T0

INT1

INT0

TxD

RxD

SCON

Port1 register

analog/digital pins (1=analog function, 0=digital input)

timer/counter 2 capture/reload trigger (or digital I/O)

timer/counter 2 external input (or digital I/O)

Port2 register

Port3 register

external data memory read strobe

external data memory write strobe

timer/counter 1 external input

timer/counter 0 external input

external interrupt 1

external interrupt 0

serial port transmit data line

serial port receive data line

Serial communications Control register

SM0

SM1

SM2

REN

TB8

RB8

TI

UART mode control bits baud rate:

00 -

8bit shift register

01 -

10 -

8bit UART

9bit UART

- FCORE/12

- TimerOverflowRate/32(x2)

- FCORE/64(x2)

11 -

9bit UART

- TimerOverflowRate/32(x2)

in modes 2&amp;3, enables multiprocessor communication

receive enable control bit

in modes 2&amp;3, 9th bit transmitted

in modes 2&amp;3, 9th bit received

transmit interrupt flag

RI

receive interrupt flag

SBUF

Serial port Buffer register

PCON

PCON.7

PCON.6

PCON.5

PCON.4

PCON.3

PCON.2

PCON.1

PCON.0

PSW

CY

AC

F0

RS1

RS0

OV

F1

P

Power Control register

double baud rate control

enable serial interrupt (ISI) from power-down mode

enable interrupt 0 (INT0) from power-down mode

ALE disable (0=normal, 1=forces ALE high)

general purpose flag

general purpose flag

power-down control bit (0=normal)

idle-mode control (0=normal)

Program Status Word

carry flag

auxiliary carry flag

general purpose flag 0

register bank select control bits

active register bank = [0,1,2,3]

overflow flag

general purpose flag 1

parity of ACC

DPP

DPH,DPL (DPTR)

ACC

Data Pointer Page

Data Pointer

Accumulator

B

auxiliary math register

Timer2 Reload/Capture