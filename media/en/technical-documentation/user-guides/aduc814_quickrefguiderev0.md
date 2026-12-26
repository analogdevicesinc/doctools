<!-- lastmod 2015-01-26 -->
TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP

## INSTRUCTION SET

periods

## Legend

| Rn | register addressing using R0-R7 |
| - | - |
| direct | 8bit internal address (00h-FFh) |
| @Ri | indirect addressing using R0 or R1 |
| source | any of [Rn, direct, @Ri] |
| dest | any of [Rn, direct, @Ri] |
| #data | 8bit constant included in instruction |
| #data16 | 16bit constant included in instruction |
| bit | 8bit direct address of bit |
| rel | signed 8bit offset |
| addr11 | 11bit address in current 2K page |
| addr16 | 16bit address |

bytes

| Logical Operations | Logical Operations |  |  |  |
| - | - | - | - | - |
| ANL | A,source | logical AND | 1,2 | 12 |
| ANL | A,#data | logical AND | 2 | 12 |
| ANL | direct,A | logical AND | 2 | 12 |
| ANL | direct,#data | logical AND | 3 | 24 |
| ORL | A,source | logical OR | 1,2 | 12 |
| ORL | A,#data | logical OR | 2 | 12 |
| ORL | direct,A | logical OR | 2 | 12 |
| ORL | direct,#data | logical OR | 3 | 24 |
| XRL | A,source | logical XOR | 1,2 | 12 |
| XRL | A,#data | logical XOR | 2 | 12 |
| XRL | direct,A | logical XOR | 2 | 12 |
| XRL | direct,#data | logical XOR | 3 | 24 |
| CLR | A | clear A to zero | 1 | 12 |
| CPL | A | complement A | 1 | 12 |
| RL | A | rotate A left | 1 | 12 |
| RLC | A | ...through C | 1 | 12 |
| RR | A | rotate A right | 1 | 12 |
| RRC | A | ...through C | 1 | 12 |
| SWAP | A | swap nibbles | 1 | 12 |

| Arithmetic Operations | Arithmetic Operations | bytes | OSC |
| - | - | - | - |
| ADD | A,source add source to A | 1,2 | 12 |
| ADD | A,#data | 2 | 12 |
| ADDC | A,source add with carry | 1,2 | 12 |
| ADDC | A,#data | 2 | 12 |
| SUBB | A,source subtract from A with borrow | 1,2 | 12 |
| SUBB | A,#data | 2 | 12 |
| INC | A | 1 | 12 |
| INC | source increment | 1,2 | 12 |
| INC | DPTR | 1 | 24 |
| DEC | A | 1 | 12 |
| DEC | source | 1,2 | 12 |
| MUL | AB multiply A by B | 1 | 48 |
| DIV | AB divide A by B | 1 | 48 |
| DA | A decimal adjust | 1 | 12 |

## Data Transfer Operations

| MOV | A,source | move source to destination | 1,2 | 12 |
| - | - | - | - | - |
| MOV | A,#data | move source to destination | 2 | 12 |
| MOV | dest,A | move source to destination | 1,2 | 12 |
| MOV | dest,source | move source to destination | 1,2,3 | 24 |
| MOV | dest,#data | move source to destination | 2,3 | 12,24 |
| MOV | DPTR,#data16 | move source to destination | 3 | 24 |
| MOVC A,@A+DPTR | MOVC A,@A+DPTR | move from code memory | 1 | 24 |
| MOVC A,@A+PC | MOVC A,@A+PC | move from code memory | 1 | 24 |
| MOVX A,@Ri | MOVX A,@Ri | move to/from data memory | 1 | 24 |
| MOVX A,@DPTR | MOVX A,@DPTR | move to/from data memory | 1 | 24 |
| MOVX @Ri,A | MOVX @Ri,A | move to/from data memory | 1 | 24 |
| MOVX @DPTR,A | MOVX @DPTR,A | move to/from data memory | 1 | 24 |
| PUSH direct | PUSH direct | push onto stack | 2 | 24 |
| POP direct | POP direct | pop from stack | 2 | 24 |
| XCH | A,source | exchange bytes | 1,2 | 12 |
| XCHD A,@Ri | XCHD A,@Ri | exchg low digits | 1 | 12 |

bytes OSC

periods

periods OSC

| Program Branching | Program Branching |  | bytes | OSC |
| - | - | - | - | - |
| ACALL addr11 | ACALL addr11 | call subroutine | 2 | 24 |
| LCALL addr16 | LCALL addr16 | call subroutine | 3 | 24 |
| RET | RET | return from sub. | 1 | 24 |
| RETI | RETI | return from int. | 1 | 24 |
| AJMP | addr11 | jump | 2 | 24 |
| LJMP addr16 | LJMP addr16 | jump | 3 | 24 |
| SJMP rel | SJMP rel | jump | 2 | 24 |
| JMP @A+DPTR | JMP @A+DPTR | jump | 1 | 24 |
| JZ rel | JZ rel | jump if A = 0 | 2 | 24 |
| JNZ rel | JNZ rel | jump if A not 0 | 2 | 24 |
| CJNE A,direct,rel | CJNE A,direct,rel | compare and jump if not equal | 3 | 24 |
| CJNE A,#data,rel | CJNE A,#data,rel | compare and jump if not equal | 3 | 24 |
| CJNE Rn,#data,rel | CJNE Rn,#data,rel | compare and jump if not equal | 3 | 24 |
| CJNE @Ri,#data,rel | CJNE @Ri,#data,rel | compare and jump if not equal | 2 | 24 |
| DJNZ Rn,rel | DJNZ Rn,rel | decrement and jump if not zero | 2 | 24 |
| DJNZ direct, rel | DJNZ direct, rel | decrement and jump if not zero | 3 | 24 |
| NOP | NOP | no operation | 1 | 12 |

| Boolean | Variable | Manipulation |  |  |
| - | - | - | - | - |
| CLR | C | clear bit to zero | 1 | 12 |
| CLR | bit | clear bit to zero | 2 | 12 |
| SETB | C | set bit to one | 1 | 12 |
| SETB | bit | set bit to one | 2 | 12 |
| CPL | C | complement bit | 1 | 12 |
| CPL | bit | complement bit | 2 | 12 |
| ANL | C,bit | AND bit with C | 2 | 24 |
| ANL | C,/bit | ...NOTbit with C | 2 | 24 |
| ORL | C,bit | OR bit with C | 2 | 24 |
| ORL | C,/bit | ...NOTbit with C | 2 | 24 |
| MOV | C,bit | move bit to bit | 2 | 12 |
| MOV | bit,C | move bit to bit | 2 | 24 |
| JC | rel | jump if C set | 2 | 24 |
| JNC | rel | jmp if C not set | 2 | 24 |
| JB | bit,rel | jump if bit set | 3 | 24 |
| JNB | bit,rel | jmp if bit not set | 3 | 24 |
| JBC | bit, rel | jmp&clear if set | 3 | 24 |

periods

bytes OSC

periods

## ASSEMBLER DIRECTIVES

| EQU | define symbol | DW ORG END | store word values in program memory |
| - | - | - | - |
| DATA | define internal memory symbol |  | set segment location counter |
| IDATA | define indirect addressing symbol |  | end of assembly source file |
| XDATA | define external memory symbol | CSEG | select program memory space |
| BIT | define internal bit memory symbol | XSEG | select external data memory space |
| CODE | define program memory symbol | DSEG | select internal data memory space |
| DS | reserve bytes of data memory | ISEG | select indirectly addressed internal |
| DBIT | reserve bits of bit memory |  | data memory space |
| DB | store byte values in program memory | BSEG | select bit addressable memory space |

## PIN FUNCTIONS

<!-- image -->

10

11

12

13

14

| 1 | DGND |
| - | - |
| 2 | DLOAD |
| 3 | P3.0 / RxD |
| 4 | P3.1 / TxD |
| 5 | P3.2 / INT0 |
| 6 | P3.3 / INT1 |
| 7 | P3.4 / T0 / CONVST |
| 8 | P1.0 / T2 |
| 9 | P1.1 / T2EX |
| 10 | RESET |
| 11 | P1.2 / ADC0 |
| 12 | P1.3 / ADC1 |
| 13 | AV DD |
| 14 | AGND |

| 28 | DV DD |
| - | - |
| 27 | XTAL2 |
| 26 | XTAL1 |
| 25 | SCLOCK / D0 |
| 24 | P3.7 / MOSI / D1 |
| 23 | P3.6 / MISO |
| 22 | P3.5 / T1 / SS / EXTCLK |
| 21 | P1.7 / ADC5 / DAC1 |
| 20 | P1.6 / ADC4 / DAC0 |
| 19 | P1.5 / ADC3 |
| 18 | P1.4 / ADC2 |
| 17 | C REF |
| 16 | V REF |
| 15 | AGND |

## PROGRAM MEMORY SPACE (read only)

<!-- image -->

## INTERRUPT VECTOR ADDRESSES

| Interrupt Bit | Interrupt Name | Vector Address | Priority within Level |
| - | - | - | - |
| PSMCON.5 | Power Supply Monitor Interrupt | 43h | 1 |
| PLLCON.6 | PLL Lock Interrupt | 4Bh | 2 |
| WDS | WatchDog Timer Interrupt | 5Bh | 3 |
| IE0 | External Interrupt 0 | 03h | 4 |
| ADCI | End of ADC Conversion Interrupt | 33h | 5 |
| TF0 | Timer0 Overflow Interrupt | 0Bh | 6 |
| IE1 | External Interrupt 1 | 13h | 7 |
| TF1 | Timer1 Overflow Interrupt | 1Bh | 8 |
| ISPI | SPI Interrupt | 3Bh | 9 |
| RI/TI | UART Interrupt | 23h | 10 |
| TF2/EXF2 | Timer2 Interrupt | 2Bh | 11 |
| TIMECON.2 | Time Interval Counter Interrupt | 53h | 12 |

## ADuC814

<!-- image -->

## MicroConverter ® Quick Reference Guide

## a 'Data Acquisition System on a Chip'

ADC:

12bit, 5µs, 6channel, self calibrating, guaranteed no missing codes, high-speed data capture mode

DAC:

dual, 12bit, 15µs, voltage output &lt;1LSB DNL

Flash/EEPROM:

8K bytes Flash/EE program memory 640 bytes Flash/EE data memory

microcontroller:

industry standard 8052 16 I/O lines, programmable PLL clock (131KHz to 16MHz from 32KHz crystal)

other on-chip features:

temperature monitor, power supply monitor, watchdog timer, flexible serial interface ports,

the ADuC814 is:

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

www.analog.com/microconverter REV. 0

TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP

G02945-1-4/02 (0)

## PRINTED IN U.S.A.

TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP

## SFR DESCRIPTIONS

<!-- image -->

<!-- image -->

SFR details

address

MSB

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

lower RAM

details

TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP    TSSOP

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

05h

04h

03h

02h

01h

DATA MEMORY SPACE

(read/write area)

9Fh

00h

FFh

00h

( page 159 )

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

DATA MEMORY: RAM, SFRs, user Flash/EE  (all read/write)

decimal address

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

address LOWER RAM

HEX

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

SFRs

(direct

addressing

only)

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