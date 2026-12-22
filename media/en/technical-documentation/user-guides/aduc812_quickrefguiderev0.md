<!-- lastmod 2015-01-26 -->
## INSTRUCTION SET

## Arithmetic Operations

| ADD | A,source | add source to A | 1,2 | 12 |
| - | - | - | - | - |
| ADD | A,#data | add source to A | 2 | 12 |
| ADDC | A,source | add with carry | 1,2 | 12 |
| ADDC | A,#data | add with carry | 2 | 12 |
| SUBB | A,source | subtract from A with borrow | 1,2 | 12 |
| SUBB | A,#data | subtract from A with borrow | 2 | 12 |
| INC | A | increment | 1 | 12 |
| INC | source | increment | 1,2 | 12 |
| INC | DPTR * | increment | 1 | 24 |
| DEC | A | decrement | 1 | 12 |
| DEC | source | decrement | 1,2 | 12 |
| MUL | AB | multiply A by B | 1 | 48 |
| DIV | AB | divide A by B | 1 | 48 |
| DA | A | decimal adjust | 1 | 12 |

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
| XCH A,source | XCH A,source | exchange bytes | 1,2 | 12 |
| XCHD | A,@Ri | exchg low digits | 1 | 12 |

bytes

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

OSC

periods

* INC DPTR increments the 24bit value DPP/DPH/DPL

bytes

| Logical Operations | Logical Operations |  | OSC |
| - | - | - | - |
| ANL A,source | logical AND | 1,2 | 12 |
| ANL A,#data |  | 2 | 12 |
| ANL | direct,A | 2 | 12 |
| ANL | direct,#data | 3 | 24 |
| ORL | A,source | 1,2 | 12 |
| ORL | A,#data | 2 | 12 |
| ORL | direct,A | 2 | 12 |
| ORL | direct,#data | 3 | 24 |
| XRL | A,source | 1,2 | 12 |
| XRL | A,#data | 2 | 12 |
| XRL | direct,A | 2 | 12 |
| XRL | direct,#data | 3 | 24 |
| CLR | A clear A to zero | 1 | 12 |
| CPL | A complement A | 1 | 12 |
| RL | A rotate A left | 1 | 12 |
| RLC | A ...through C | 1 | 12 |
| RR | A rotate A right | 1 | 12 |
| RRC | A ...through C | 1 | 12 |
| SWAP A | swap nibbles | 1 | 12 |

bytes OSC

periods

periods periods bytes OSC

| Program Branching | Program Branching | bytes | OSC |
| - | - | - | - |
| ACALL addr11 | call subroutine | 2 | 24 |
| LCALL addr16 |  | 3 | 24 |
| RET | return from sub. | 1 | 24 |
| RETI | return from int. | 1 | 24 |
| AJMP addr11 | jump | 2 | 24 |
| LJMP addr16 |  | 3 | 24 |
| SJMP rel |  | 2 | 24 |
| JMP | @A+DPTR | 1 | 24 |
| JZ rel | jump if A = 0 | 2 | 24 |
| JNZ rel | jump if A not 0 | 2 | 24 |
| CJNE | A,direct,rel | 3 | 24 |
| CJNE A,#data,rel | compare and jump if not | 3 | 24 |
| CJNE | Rn,#data,rel equal | 3 | 24 |
| CJNE | @Ri,#data,rel | 2 | 24 |
| DJNZ Rn,rel | decrement and jump if not zero | 2 | 24 |
| DJNZ | direct, rel | 3 | 24 |
| NOP | no operation | 1 | 12 |

| Boolean Variable | Boolean Variable | Manipulation |  |  |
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

## ASSEMBLER DIRECTIVES

| EQU DATA IDATA XDATA BIT CODE DS DBIT DB | define symbol define internal memory symbol define indirect addressing symbol define external memory symbol define internal bit memory symbol define program memory symbol reserve bytes of data memory reserve bits of bit memory store byte values in program memory | DW ORG END CSEG XSEG DSEG ISEG BSEG | store word values in program memory set segment location counter end of assembly source file select program memory space select external data memory space select internal data memory space select indirectly addressed internal data memory space select bit addressable memory space |
| - | - | - | - |

| 1 | P1.0 / ADC0 / T2 |
| - | - |
| 2 | P1.1 / ADC1 / T2EX |
| 3 | P1.2 / ADC2 |
| 4 | P1.3 / ADC3 |
| 5 | AV DD |
| 6 | AGND |
| 7 | C REF |
| 8 | V REF |
| 9 | DAC0 |
| 10 | DAC1 |
| 11 | P1.4 / ADC4 |
| 12 | P1.5 / ADC5 / SS |
| 13 | P1.6 / ADC6 |

| 14 | P1.7 / ADC7 |
| - | - |
| 15 | RESET |
| 16 | P3.0 / RxD |
| 17 | P3.1 / TxD |
| 18 | P3.2 / INT0 |
| 19 | P3.3 / INT1 / MISO |
| 20 | DV DD |
| 21 | DGND |
| 22 | P3.4 / T0 |
| 23 | P3.5 / T1 / CONVST |
| 24 | P3.6 / WR |
| 25 | P3.7 / RD |
| 26 | SCLOCK |

## PIN FUNCTIONS

<!-- image -->

| 27 | SDATA / MOSI |
| - | - |
| 28 | P2.0 / A8 / A16 |
| 29 | P2.1 / A9 / A17 |
| 30 | P2.2 / A10 / A18 |
| 31 | P2.3 / A11 / A19 |
| 32 | XTAL1 (in) |
| 33 | XTAL2 (out) |
| 34 | DV DD |
| 35 | DGND |
| 36 | P2.4 / A12 / A20 |
| 37 | P2.5 / A13 / A21 |
| 38 | P2.6 / A14 / A22 |
| 39 | P2.7 / A15 / A23 |

| 40 | EA |
| - | - |
| 41 | PSEN |
| 42 | ALE |
| 43 | P0.0 / AD0 |
| 44 | P0.1 / AD1 |
| 45 | P0.2 / AD2 |
| 46 | P0.3 / AD3 |
| 47 | DGND |
| 48 | DV DD |
| 49 | P0.4 / AD4 |
| 50 | P0.5 / AD5 |
| 51 | P0.6 / AD6 |
| 52 | P0.7 / AD7 |

## PROGRAM MEMORY SPACE (read only)

<!-- image -->

## INTERRUPT VECTOR ADDRESSES

| Interrupt Bit | Interrupt Name | Vector Address | Priority within Level |
| - | - | - | - |
| PSMCON.5 | Power Supply Monitor Interrupt | 43h | 1 |
| IE0 | External Interrupt 0 | 03h | 2 |
| ADCI | End of ADC Conversion Interrupt | 33h | 3 |
| TF0 | Timer0 Overflow Interrupt | 0Bh | 4 |
| IE1 | External Interrupt 1 | 13h | 5 |
| TF1 | Timer1 Overflow Interrupt | 1Bh | 6 |
| ISPI/I2CI | SPI/I2C Interrupt | 3Bh | 7 |
| RI/TI | UART Interrupt | 23h | 8 |
| TF2/EXF2 | Timer2 Interrupt | 2Bh | 9 |

## G3697-5-10/99

## PRINTED IN U.S.A.

<!-- image -->

## MicroConverter ® Quick Reference Guide

## a 'Data Acquisition System on a Chip'

ADC:

12bit, 5µs, 8channel, self calibrating 0.5LSB INL &amp; 70dB SNR

DAC:

dual, 12bit, 15µs, voltage output 1LSB DNL

Flash/EEPROM:

8K bytes Flash/EE program memory 640 bytes Flash/EE data memory

microcontroller:

industry standard 8052

DC to 16MHz, up to 1.3MIPS, 32 I/O lines

other on-chip features:

temperature sensor, power supply monitor, watchdog timer, flexible serial interface ports, precision voltage reference

the ADuC812 is:

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

| decimal address | HEX address |  | LOWER RAM | LOWER RAM | LOWER RAM | LOWER RAM | LOWER RAM | LOWER RAM | LOWER RAM | LOWER RAM |
| - | - | - | - | - | - | - | - | - | - | - |
| 127 | 7Fh | General Purpose Area | address |  |  |  |  |  |  |  |
| ... | ... | General Purpose Area | address |  |  |  |  |  |  | address |
| 48 | 30h | General Purpose Area | address | MSB | MSB | MSB | MSB | MSB | MSB | LSB |
| 47 | 2Fh | Bit Addressable Area | 7Fh | 7Eh | 7Dh | 7Ch | 7Bh | 7Ah | 79h | 78h |
| 46 | 2Eh | Bit Addressable Area | 77h | 76h | 75h | 74h | 73h | 72h | 71h | 70h |
| 45 | 2Dh | Bit Addressable Area | 6Fh | 6Eh | 6Dh | 6Ch | 6Bh | 6Ah | 69h | 68h |
| 44 | 2Ch | Bit Addressable Area | 67h | 66h | 65h | 64h | 63h | 62h | 61h | 60h |
| 43 | 2Bh | Bit Addressable Area | 5Fh | 5Eh | 5Dh | 5Ch | 5Bh | 5Ah | 59h | 58h |
| 42 | 2Ah | Bit Addressable Area | 57h | 56h | 55h | 54h | 53h | 52h | 51h | 50h |
| 41 | 29h | Bit Addressable Area | 4Fh | 4Eh | 4Dh | 4Ch | 4Bh | 4Ah | 49h | 48h |
| 40 | 28h | Bit Addressable Area | 47h | 46h | 45h | 44h | 43h | 42h | 41h | 40h |
| 39 | 27h | Bit Addressable Area | 3Fh | 3Eh | 3Dh | 3Ch | 3Bh | 3Ah | 39h | 38h |
| 38 | 26h | Bit Addressable Area | 37h | 36h | 35h | 34h | 33h | 32h | 31h | 30h |
| 37 | 25h | Bit Addressable Area | 2Fh | 2Eh | 2Dh | 2Ch | 2Bh | 2Ah | 29h | 28h |
| 36 | 24h | Bit Addressable Area | 27h | 26h | 25h | 24h | 23h | 22g | 21h | 20h |
| 35 | 23h | Bit Addressable Area | 1Fh | 1Eh | 1Dh | 1Ch | 1Bh | 1Ah | 19h | 18h |
| 34 | 22h | Bit Addressable Area | 17h | 16h | 15h | 14h | 13h | 12h | 11g | 10h |
| 33 | 21h | Bit Addressable Area | 0Fh | 0Eh | 0Dh | 0Ch | 0Bh | 0Ah | 09h | 08h |
| 32 | 20h | Bit Addressable Area | 07h | 06h | 05h | 04h | 03h | 02h | 01h | 00h |

<!-- image -->

<!-- image -->

|  |  | SFR MAP & RESET VALUES | SFR MAP & RESET VALUES | SFR MAP & RESET VALUES | SFR MAP & RESET VALUES | SFR MAP & RESET VALUES | SFR MAP & RESET VALUES | SFR MAP & RESET VALUES | SFR MAP & RESET VALUES | SFR MAP & RESET VALUES | SFR MAP & RESET VALUES | SFR MAP & RESET VALUES | SFR MAP & RESET VALUES | SFR MAP & RESET VALUES | SFR MAP & RESET VALUES |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| (not used) | SPIDAT F7h 00h | ADCCON1 EFh 20h | (reserved) | PSMCON DFh DEh | (reserved) | (reserved) | (reserved) | EDATA4 BFh 00h | (not used) | (not used) | (not used) | (not used) | (not used) | (not used) | PCON 87h 00h |
| (reserved) | (reserved) | (reserved) | (reserved) | (reserved) | (reserved) | (reserved) | EADRL C6h 00h | EDATA3 BEh 00h | (not used) | (not used) | (not used) | (not used) | (not used) | (not used) | (reserved) |
| DACCON FDh 04h | ADCCON3 F5h 00h | (reserved) | (reserved) | (reserved) | (reserved) | TH2 CDh 00h | (reserved) | EDATA2 BDh 00h | (not used) | (not used) | (not used) | (not used) | (not used) | TH1 8Dh 00h | (reserved) |
| DAC1H FCh 00h | ADCGAINH F4h *00h | (reserved) | (reserved) | (reserved) | DMAP D4h 00h | TL2 CCh 00h | ETIM3 C4h C9h | EDATA1 BCh 00h | (not used) | (not used) | (not used) | (not used) | (not used) | TH0 8Ch 00h | DPP 84h 00h |
| DAC1L FBh 00h | ADCGAINL F3h *00h | (reserved) | (reserved) | (reserved) | DMAH D3h 00h | RCAP2H CBh 00h | (not used) | ETIM2 BBh 04h | (not used) | (not used) | (not used) | I2CADD 9Bh 55h | (not used) | TL1 8Bh 00h | DPH 83h 00h |
| DAC0H FAh 00h | ADCOFSH F2h *20h | (reserved) | (reserved) | ADCDATAH DAh 00h | DMAL D2h 00h | RCAP2L CAh 00h | (not used) | ETIM1 BAh 52h | (not used) | (not used) | (not used) | I2CDAT 9Ah 00h | (not used) | TL0 8Ah 00h | DPL 82h 00h |
| DAC0L F9h 00h | ADCOFSL F1h *00h | (reserved) | (reserved) | ADCDATAL D9h 00h | (reserved) | (reserved) | (not used) | ECON B9h 00h | (not used) | IE2 A9h 00h | (not used) | SBUF 99h 00h | (not used) | TMOD 89h 00h | SP 81h 07h |
| SPICON F8h 00h | B F0h 00h | I2CCON E8h 00h | ACC E0h 00h | ADCCON2 D8h 00h | PSW D0h 00h | T2CON C8h 00h | WDCON C0h 00h | IP B8h 00h | P3 B0h FFh | IE A8h 00h | P2 A0h FFh | SCON 98h 00h | P1 90h FFh | TCON 88h 00h | P0 80h FFh |
| SPR0 F8h 0 SPR1 F9h 0 0 | F0h 0 F1h 0 0 | I2CI E8h 0 I2CTX E9h 0 0 | E0h 0 E1h 0 0 | CS0 D8h 0 CS1 D9h 0 | P D0h 0 F1 D1h 0 | CAP2 C8h 0 CNT2 C9h 0 | WDE C0h 0 WDS C1h 0 0 | PX0 B8h 0 PT0 B9h 0 | RXD B0h 1 TXD B1h 1 | EX0 A8h 0 ET0 A9h 0 | A0h 1 A1h 1 1 | RI 98h 0 TI 99h 0 | T2 90h 1 T2EX 91h 1 | IT0 88h 0 IE0 89h 0 | 80h 1 81h 1 1 |
| CPHA FAh | F2h | I2CRS EAh 0 | E2h | CS2 DAh 0 | OV D2h 0 | TR2 CAh 0 | WDR2 C2h | PX1 BAh 0 | INT0 B2h 1 | EX1 AAh 0 | A2h | RB8 9Ah 0 | 92h 1 | IT1 8Ah 0 | 82h |
| CPOL FBh 0 | F3h 0 | I2CM EBh 0 | E3h 0 | CS3 DBh 0 | RS0 D3h 0 | EXEN2 CBh 0 | WDR1 C3h 0 | PT1 BBh 0 | INT1 B3h 1 | ET1 ABh 0 | A3h 1 | TB8 9Bh 0 | 93h 1 | IE1 8Bh 0 | 83h 1 |
| SPIM FCh 0 | F4h 0 | MDI ECh | E4h 0 | SCONV DCh 0 | RS1 D4h 0 | TCLK CCh 0 | C4h 0 | PS BCh 0 | T0 B4h 1 | ES ACh 0 | A4h 1 | REN 9Ch 0 | 94h 1 | TR0 8Ch 0 | 84h 1 |
| SPE FDh 0 | F5h 0 | MCO EDh 0 | E5h 0 | CCONV DDh 0 | F0 D5h 0 | RCLK CDh 0 | PRE0 C5h 0 | PT2 BDh 0 | T1 B5h 1 | ET2 ADh 0 | A5h 1 | SM2 9Dh 0 | 95h 1 | TF0 8Dh 0 | 85h 1 |
| WCOL FEh 0 | F6h 0 | MDE EEh 0 | E6h 0 | DMA DEh 0 | AC D6h 0 | EXF2 CEh 0 | PRE1 C6h 0 | PADC BEh 0 | WR B6h 1 | EADC AEh 0 | A6h 1 | SM1 9Eh 0 | 96h 1 | TR1 8Eh 0 | 86h 1 |
| ISPI FFh 0 | F7h 0 | MDO EFh 0 | E7h 0 | ADCI DFh 0 | CY D7h 0 | TF2 CFh 0 | PRE2 C7h 0 | PSI BFh 0 | RD B7h 1 | EA AFh 0 | A7h 1 | SM0 9Fh 0 | 97h 1 | TF1 8Fh 0 | 87h 1 |
| * calibration | SPR0 F8h 0 SPICON F8h 00h SPR1 F9h 0 mnemonic reset value address mnemonic address reset value these bits this byte are contained in MAP KEY | SPR0 F8h 0 SPICON F8h 00h SPR1 F9h 0 mnemonic reset value address mnemonic address reset value these bits this byte are contained in MAP KEY | SPR0 F8h 0 SPICON F8h 00h SPR1 F9h 0 mnemonic reset value address mnemonic address reset value these bits this byte are contained in MAP KEY | SPR0 F8h 0 SPICON F8h 00h SPR1 F9h 0 mnemonic reset value address mnemonic address reset value these bits this byte are contained in MAP KEY | SPR0 F8h 0 SPICON F8h 00h SPR1 F9h 0 mnemonic reset value address mnemonic address reset value these bits this byte are contained in MAP KEY | SPR0 F8h 0 SPICON F8h 00h SPR1 F9h 0 mnemonic reset value address mnemonic address reset value these bits this byte are contained in MAP KEY | SPR0 F8h 0 SPICON F8h 00h SPR1 F9h 0 mnemonic reset value address mnemonic address reset value these bits this byte are contained in MAP KEY | SPR0 F8h 0 SPICON F8h 00h SPR1 F9h 0 mnemonic reset value address mnemonic address reset value these bits this byte are contained in MAP KEY | SPR0 F8h 0 SPICON F8h 00h SPR1 F9h 0 mnemonic reset value address mnemonic address reset value these bits this byte are contained in MAP KEY | SPR0 F8h 0 SPICON F8h 00h SPR1 F9h 0 mnemonic reset value address mnemonic address reset value these bits this byte are contained in MAP KEY | SPR0 F8h 0 SPICON F8h 00h SPR1 F9h 0 mnemonic reset value address mnemonic address reset value these bits this byte are contained in MAP KEY | SPR0 F8h 0 SPICON F8h 00h SPR1 F9h 0 mnemonic reset value address mnemonic address reset value these bits this byte are contained in MAP KEY | SPR0 F8h 0 SPICON F8h 00h SPR1 F9h 0 mnemonic reset value address mnemonic address reset value these bits this byte are contained in MAP KEY | SPR0 F8h 0 SPICON F8h 00h SPR1 F9h 0 mnemonic reset value address mnemonic address reset value these bits this byte are contained in MAP KEY | SPR0 F8h 0 SPICON F8h 00h SPR1 F9h 0 mnemonic reset value address mnemonic address reset value these bits this byte are contained in MAP KEY |

## SFR DESCRIPTIONS

| DACCON.7 ModeSelect (0=12bit, 1=8bit) DACCON.6 DAC1 RangeSelect (0=V REF , 1=V DD ) DACCON.5 DAC0 RangeSelect (0=V REF , 1=V DD ) DACCON.4 Clear DAC1 (0=0V, 1=normal operation) DACCON.3 Clear DAC0 (0=0V, 1=normal operation) DACCON.2 SynchronousUpdate (1=asynchronous) DACCON.1 PowerDown DAC1 (0=off, 1=on) DACCON.0 PowerDown DAC0 (0=off, 1=on) ISPI SPI inturrupt (set at end of SPI transfer) WCOL write collision error flag SPE SPI enable (0=disable SPI & enable I2C) SPIM master mode select (0=slave) CPOL clock polarity select (0=SCLK idles low) CPHA clock phase select (0=leading edge latch) SPR1 SPI bitrate select bits SPR0 bitrate = Fosc / [4, 8, 32, 64] ADCCON3.7 busy indicator flag (0=ADC not active) ADCCON3.6 (this bit must contain zero) ADCCON3.5 (this bit must contain zero) ADCCON3.4 (this bit must contain zero) ADCCON3.3 (this bit must contain zero) ADCCON3.2 (this bit must contain zero) ADCCON3.1 (this bit must contain zero) ADCCON3.0 (this bit must contain zero) ADCCON1.7 ADC power control bits ADCCON1.6 [shtdn, norm, autoshtdn, autostby] ADCCON1.5 conversion time = 15.5 / ADCclk ADCCON1.4 ADCclk = Mclk / [1,2,4,8] ADCCON1.3 acquisition time select bits ADCCON1.2 acq time = [1,2,3,4] / ADCclk ADCCON1.1 Timer2 convert enable ADCCON1.0 external CONVST enable MDO master mode SDATA output bit MDE master mode SDATA output enable MCO master mode SCLK bit MDI master mode SDATA input bit I2CM master mode select I2CRS serial port reset I2CTX transmission direction status I2CI serial interface interrupt DACCON DAC Control register DAC1H,DAC1L DAC1 data registers SPICON SPI Control register SPIDAT SPI Data register ADCCON3 ADC Control register #3 ADCGAINH ADC Gain calibration coefficients ADCGAINL ADCOFSH ADCOFSL ADC Offset calibration coefficients ADCCON1 ADC Control register #1 I2CCON I2C Control register ADCDATAH ADC Data registers ADCDATAL ADCCON2 ADC Control register #2 ADCI ADC interrupt flag DMA DMA mode enable CCONV continuous conversion enable bit SCONV single conversion start bit CS3 input channel select bits CS2 0000 - 0111 = ADC0 - ADC7 CS1 1000 = temperature sensor CS0 1111 = 'HALT' command (DMA mode only) DMAP,DMAH,DMAL DMA address pointer DAC0H,DAC0L DAC0 data registers EADRL data EE/FLASH address register EDATA1,EDATA2,EDATA3,EDATA4 data EE/FLASH Data registers 01h READ 02h WRITE 03h (reserved) ECON data EE/FLASH comand register I2CADD I2C Address register 04h VERIFY 05h ERASE 06h ERASE ALL ETIM1,ETIM2,ETIM3 EE/FLASH timing regs | TH2,TL2 Timer2 register RCAP2H,RCAP2L Timer2 Reload/Capture TF2 overflow flag EXF2 external flag RCLK receive clock enable (0=Timer1 used for RxD clk) TCLK transmit clock enable (0=Timer1 used for TxD clk) EXEN2 external enable (0=ignore T2EX, 1=cap/rld on T2EX) TR2 run control (0=stop, 1=run) CNT2 timer/counter select (0=timer, 1=counter) CAP2 capture/reload select (0=reload, 1=capture) T2CON Timer2 Control register PSI priority of ISPI/I2CI (serial interface interrupt) PADC priority of ADCI (ADC interrupt) PT2 priority of TF2/EXF2 (Timer2 overflow interrupt) PS priority of RI/TI (serial port interrupt) PT1 priority of TF1 (Timer1 overflow interrupt) PX1 priority of IE1 (external INT1) PT0 priority of TF0 (Timer0 overflow interrupt) PX0 priority of IE0 (external INT0) IP Interrupt Priority register RD external data memory read strobe WR external data memory write strobe T1 timer/counter 1 external input T0 timer/counter 0 external input INT1 external interrupt 1 INT0 external interrupt 0 TxD serial port transmit data line RxD serial port receive data line P3 Port3 register IE2.1 enable PSMI (power supply monitor interrupt) IE2.0 enable ISPI/I2CI (serial interface interrupt) IE2 Interrupt Enable register #2 EA enable inturrupts (0=all inturrupts disabled) EADC enable ADCI (ADC interrupt) ET2 enable TF2/EXF2 (Timer2 overflow interrupt) ES enable RI/TI (serial port interrupt) ET1 enable TF1 (Timer1 overflow interrupt) EX1 enable IE1 (external interrupt 1) ET0 enable TF0 (Timer0 overflow interrupt) EX0 enable IE0 (external interrupt 0) IE Interrupt Enable register #1 P2 Port2 register (also A8-A15 & A16-A23) SBUF Serial port Buffer register SM0 UART mode control bits baud rate: SM1 00 - 8bit shift register - F OSC /12 01 - 8bit UART - TimerOverflowRate/32(x2) 10 - 9bit UART - F OSC /64(x2) 11 - 9bit UART - TimerOverflowRate/32(x2) SM2 in modes 2&3, enables multiprocessor communication REN receive enable control bit TB8 in modes 2&3, 9th bit transmitted RB8 in modes 2&3, 9th bit received TI transmit interrupt flag RI receive interrupt flag SCON Serial communications Control register T2EX timer/counter 2 capture/reload trigger T2 timer/counter 2 external input P1 Port1 register (analog & digital inputs) TH0,TL0 Timer0 registers TH1,TL1 Timer1 registers TMOD.3/.7 gate control bit (0=ignore INTx) TMOD.2/.6 counter/timer select bit (0=timer) TMOD.1/.5 timer mode selecton bits TMOD.0/.4 [13bitT, 16bitT/C, 8bitT/Creload, 2x8bitT] (upper nibble = Timer1, lower nibble = Timer0) TMOD Timer Mode register TF1 Timer1 overflow flag (auto cleared on vector to TR1 Timer1 run control (0=off, 1=run) TF0 Timer0 overflow flag (auto cleared on vector to TR0 Timer0 run control (0=off, 1=run) IE1 external INT1 flag (auto cleared on vector to ISR) IT1 IE1 type (0=level trig, 1=edge trig) IE0 external INT0 flag (auto cleared on vector to ISR) IT0 IE0 type (0=level trig, 1=edge trig) TCON Timer Control register PCON Power Control register P0 Port0 register (also A0-A7 & D0-D7) |
| - | - |
|  | ISR) ISR) |