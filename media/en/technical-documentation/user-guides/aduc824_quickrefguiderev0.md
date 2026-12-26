<!-- lastmod 2015-01-26 -->
## INSTRUCTION SET

| Arithmetic Operations | Arithmetic Operations | Arithmetic Operations | bytes OSC periods | bytes OSC periods |  |  |  |  |
| - | - | - | - | - | - | - | - | - |
| ADD | A,source | add source to A | 1,2 | 12 | Rn | register addressing using R0-R7 | register addressing using R0-R7 | register addressing using R0-R7 |
| ADD | A,#data | add source to A | 2 | 12 | direct | 8bit internal address (00h-FFh) | 8bit internal address (00h-FFh) | 8bit internal address (00h-FFh) |
| ADDC | A,source | add with carry | 1,2 | 12 | @Ri | indirect addressing using R0 or R1 | indirect addressing using R0 or R1 | indirect addressing using R0 or R1 |
| ADDC | A,#data | add with carry | 2 | 12 | source | any of [Rn, direct, @Ri] any of [Rn, direct, @Ri] | any of [Rn, direct, @Ri] any of [Rn, direct, @Ri] | any of [Rn, direct, @Ri] any of [Rn, direct, @Ri] |
| SUBB | A,source | subtract from A with borrow | 1,2 | 12 | dest #data | 8bit constant included in instruction | 8bit constant included in instruction | 8bit constant included in instruction |
| SUBB | A,#data | subtract from A with borrow | 2 | 12 | #data16 | 16bit constant included in instruction | 16bit constant included in instruction | 16bit constant included in instruction |
| INC | A | subtract from A with borrow | 1 | 12 | bit | 8bit direct address of bit | 8bit direct address of bit | 8bit direct address of bit |
| INC | source | increment | 1,2 | 12 | rel | signed 8bit offset | signed 8bit offset | signed 8bit offset |
| INC | DPTR * | subtract from A with borrow | 1 | 24 | addr11 | 11bit address in current 2K page | 11bit address in current 2K page | 11bit address in current 2K page |
| DEC | A | subtract from A with borrow | 1 | 12 | addr16 16bit address | addr16 16bit address | addr16 16bit address | addr16 16bit address |
| DEC | source | decrement | 1,2 | 12 | INC DPTRincrements the 24bit value DPP/DPH/DPL | INC DPTRincrements the 24bit value DPP/DPH/DPL | INC DPTRincrements the 24bit value DPP/DPH/DPL | INC DPTRincrements the 24bit value DPP/DPH/DPL |
| MUL | AB | multiply A by B | 1 | 48 | bytes OSC periods | bytes OSC periods | bytes OSC periods | bytes OSC periods |
| DIV | AB |  |  | 48 | Logical | Operations | Logical | Logical |
|  |  | divide A by B | 1 |  | ANL A,source | ANL A,source | 1,2 | 12 |
| DA | A | decimal adjust | 1 | 12 | ANL A,#data | ANL A,#data | 2 | 12 |
| Data Transfer Operations | Data Transfer Operations | Data Transfer Operations | bytes OSC periods | bytes OSC periods | logical ANL direct,A | logical ANL direct,A | AND 2 | 12 |
| MOV | A,source | move source to destination | 1,2 | 12 | ANL direct,#data | ANL direct,#data | 3 | 24 |
| MOV | A,#data | move source to destination | 2 | 12 | ORL A,source | ORL A,source | 1,2 | 12 |
| MOV | dest,A | move source to destination | 1,2 | 12 | ORL | A,#data | 2 | 12 |
| MOV | dest,source | move source to destination | 1,2,3 | 24 | logical OR ORL direct,A | logical OR ORL direct,A | 2 | 12 |
| MOV | dest,#data | move source to destination | 2,3 | 12,24 | ORL direct,#data | ORL direct,#data | 3 | 24 |
| MOV | DPTR,#data16 | move source to destination | 3 | 24 | XRL A,source | XRL A,source | 1,2 | 12 |
| MOVC | A,@A+DPTR | move from code memory | 1 | 24 | XRL A,#data XOR | XRL A,#data XOR | 2 | 12 |
| MOVC | A,@A+PC | move from code memory | 1 | 24 | logical XRL direct,A | logical XRL direct,A | 2 | 12 |
| MOVX | A,@Ri | move from code memory | 1 | 24 | XRL direct,#data | XRL direct,#data | 3 | 24 |
| MOVX | A,@DPTR | move to/from data memory | 1 | 24 | CLR A clear A to zero | CLR A clear A to zero | 1 | 12 |
| MOVX | @Ri,A | move to/from data memory | 1 | 24 | CPL A complement | CPL A complement | A 1 | 12 |
| MOVX | @DPTR,A | move to/from data memory | 1 | 24 | RL A rotate A left | RL A rotate A left | 1 | 12 |
| PUSH | direct | push onto stack | 2 | 24 | RLC A ...through | RLC A ...through | C 1 | 12 |
| POP | direct | pop from stack | 2 | 24 | RR A rotate A right | RR A rotate A right | 1 | 12 |
| XCH | A,source | exchange bytes | 1,2 | 12 | RRC A ...through C | RRC A ...through C | 1 | 12 |
| XCHD | A,@Ri | exchg low digits | 1 | 12 | SWAP A swap nibbles | SWAP A swap nibbles | 1 | 12 |
| Program Branching | Program Branching | Program Branching | bytes OSC periods | bytes OSC periods | Boolean Variable Manipulation bytes OSC periods | Boolean Variable Manipulation bytes OSC periods | Boolean Variable Manipulation bytes OSC periods | Boolean Variable Manipulation bytes OSC periods |
| ACALL addr11 | ACALL addr11 | ACALL addr11 | 2 | 24 | CLR | C | 1 to zero | 12 |
| call subroutine LCALL addr16 | call subroutine LCALL addr16 | call subroutine LCALL addr16 | 3 | 24 | clear bit CLR bit | clear bit CLR bit | 2 | 12 |
| RET return from sub. | RET return from sub. | RET return from sub. | 1 | 24 | SETB C | set | 1 bit to one | 12 |
| RETI return from int. | RETI return from int. | RETI return from int. | 1 | 24 | SETB bit | SETB bit | 2 | 12 |
| AJMP addr11 | AJMP addr11 | AJMP addr11 | 2 | 24 | CPL C | CPL C | 1 complement bit | 12 |
| LJMP addr16 jump | LJMP addr16 jump | LJMP addr16 jump | 3 | 24 | CPL bit | CPL bit | 2 | 12 |
| SJMP rel | SJMP rel | SJMP rel | 2 | 24 | ANL C,bit | AND | bit with C 2 | 24 |
| JMP @A+DPTR | JMP @A+DPTR | JMP @A+DPTR | 1 | 24 | ANL C,/bit ...NOTbit | ANL C,/bit ...NOTbit | with C 2 | 24 |
| JZ rel jump if A = 0 | JZ rel jump if A = 0 | JZ rel jump if A = 0 | 2 | 24 | ORL C,bit | OR | bit with C 2 | 24 |
| JNZ rel jump if A not 0 | JNZ rel jump if A not 0 | JNZ rel jump if A not 0 | 2 | 24 | ORL C,/bit ...NOTbit | ORL C,/bit ...NOTbit | with C 2 | 24 |
| CJNE | A,direct,rel | CJNE | 3 | 24 | MOV C,bit | move | 2 bit to bit | 12 |
| CJNE A,#data,rel compare and | CJNE A,#data,rel compare and | CJNE A,#data,rel compare and | 3 | 24 | MOV bit,C | MOV bit,C | 2 | 24 |
| jump if not CJNE Rn,#data,rel equal | jump if not CJNE Rn,#data,rel equal | jump if not CJNE Rn,#data,rel equal | 3 | 24 | JC rel | jump | if C set 2 | 24 |
| CJNE @Ri,#data,rel | CJNE @Ri,#data,rel | CJNE @Ri,#data,rel | 3 | 24 | JNC rel | jmp | if C not set 2 | 24 |
| DJNZ | Rn,rel | decrement and | 2 | 24 | JB bit,rel | JB bit,rel | jump if bit set 3 | 24 |
| jump if not zero DJNZ direct, rel NOP no operation | jump if not zero DJNZ direct, rel NOP no operation | jump if not zero DJNZ direct, rel NOP no operation | 1 |  | bit, rel jmp&clear | bit, rel jmp&clear | 3 | 24 |
|  |  |  |  | 12 | JBC | JBC | if set |  |

## ASSEMBLER DIRECTIVES

| EQU DATA IDATA XDATA BIT CODE DS DBIT DB | define symbol define internal memory symbol define indirect addressing symbol define external memory symbol define internal bit memory symbol define program memory symbol reserve bytes of data memory reserve bits of bit memory store byte values in program memory | DW ORG END CSEG XSEG DSEG ISEG BSEG | store word values in program memory set segment location counter end of assembly source file select program memory space select external data memory space select internal data memory space select indirectly addressed internal data memory space select bit addressable memory space |
| - | - | - | - |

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

56

<!-- image -->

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

<!-- image -->

12

13

PQFP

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

## PRINTED IN U.S.A.

<!-- image -->

## MicroConverter ® Quick Reference Guide

## a 'Data Acquisition System on a Chip'

ADC:

24bit SD with programmable gain, plus 16bit SD auxiliary ADC

DAC:

12bit, 15µs, voltage output, rail-to-rail &lt;1LSB DNL

EEPROM: 8K bytes Flash/EE program memory 640 bytes Flash/EE data memory

## microcontroller:

industry standard 8052 32 I/O lines, programmable PLL clock (98KHz to 12MHz from 32KHz crystal)

other on-chip features:

calibrated temperature sensor, power supply monitor, watchdog timer, flexible serial interface ports, voltage reference, time interval counter

## the ADuC824 is:

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

<!-- image -->

<!-- image -->

ADCSTAT

## SFR DESCRIPTIONS

ADC Status Register

RDY0

RDY1

CAL

NOXREF

ERR0

Power Supply Monitor control register

PSMCON

primary ADC ready flag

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

ADC0H,ADC0M,ADC0L

ADC0 data

ADC1H,ADC1L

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

PLLCON.7

PLLCON.6

PLLCON.5

PLLCON.4

PLLCON.3

PLLCON.2

PLLCON.1

PLL Control Register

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

Chip ID Register  (0X hex = ADuC824)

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

watchdog timeout selection bits

PRE2

PRE1

PRE0

WDIR

WDS

WDE

WDWR

0000-0111 = timeout=[15.6, 31.2, 62.5, 125, 500

1000 = immediate reset

1000, 2000] ms

all others codes = reserved

watchdog interrupt response enable

watchdog status flag

watchdog enable

watchdog write enable PSMCON.7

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

EXF2

RCLK

TCLK

EXEN2

TR2

CNT2

overflow flag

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

UART mode control bits

SM1

SM2

REN

TB8

RB8

TI

baud rate:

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