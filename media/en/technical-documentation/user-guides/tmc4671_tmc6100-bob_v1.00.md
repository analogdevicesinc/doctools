<!-- lastmod 2023-09-13 -->
## TMC4671+TMC6100 BOB Description

Document Revision V1.00 · 2020-Jan-09

## Module Top View

<!-- image -->

## Pin List

| Left | Signal | Right | Signal |
| - | - | - | - |
| 1 | +5V | 16 | VM (0...50V) |
| 2 | VCCIO (3.3V) | 17 | VM (0...50V) |
| 3 | GND | 18 | GND |
| 4 | BRAKE | 19 | GND |
| 5 | ENC_N | 20 | GND |
| 6 | ENC_B | 21 | U |
| 7 | ENC_A | 22 | U |
| 8 | HALL_WY | 23 | V |
| 9 | HALL_V | 24 | V |
| 10 | HALL_UX | 25 | W |
| 11 | nCS_CTRL | 26 | W |
| 12 | nCS_DRV | 27 | STATUS |
| 13 | SPI_SCK | 28 | STEP |
| 14 | SPI_MOSI | 29 | DIR |
| 15 | SPI_MISO | 30 | CTRL_EN |

## RTMI Connector

The real-time monitoring interface connector is used to connect to Trinamic's RTMI adapter for live monitoring and tuning of the TMC4671 control loops at control loop sampling frequency.

The onboard connector itself is of type Hirose DF20F-10DP-1V(56).

The mating female counter part is of type Hirose DF20A-10DS-1C. A connecting cable comes with the USB-2-RTMI adapter.

| Left | Signal | Right | Signal |
| - | - | - | - |
| 1 | +3.3V | 2 | n.c. |
| 3 | DBG_SPI_nSCS | 4 | DBG_SPI_TRG |
| 5 | DBG_SPI_SCK | 6 | GND |
| 7 | DBG_SPI_MOSI | 8 | GND |
| 9 | DBG_SPI_MISO | 10 | GND |

<!-- image -->

## Features and additional Resources

- TMC4671LA Hardware Servo Controller
- TMC6100-LA Hardware Gate Driver + MOSFETs
- Supply and I/O voltage 3.3V and 5V
- Motor supply voltage input (8...50V)
- Motor phase current up to 10A peak (Please consider proper soldering)
- Communication and configuration via SPI
- Real-time Monitoring Interface for live debugging and tuning using Trinamic's RTMI adapter
- Additional Step/Direction Interface from a motion controller
- Encoderand Hall-Feedback, analog hall via solder pads
- Driver Fault and Status indicator LEDs
- Board width 2", board height 1.5"
- 2x15 pin 0.1" header rows for pins/connectors, distance of rows 1.9"
- [Link to TMC4671 Product page](https://www.trinamic.com/products/integrated-circuits/details/tmc4671/)
- [Link to TMC6100 Product page](https://www.trinamic.com/products/integrated-circuits/ic-details/tmc6100-la/)
- Requirements for Operation:
- -Use a DRV\_STRENGTH setting of 0 = ('weak') in the DRV\_CONF register of TMC6100 for proper operation
- -Use a BBM\_TIME setting of 400ns in the TMC4671 for proper operation

<!-- image -->

## Bill of Materials

## BOB Schematics

<!-- image -->

<!-- image -->

| Pcs. | MPN | Value | Footprint | Description |
| - | - | - | - | - |
| 2 | CRE2512-FZ-R003E-3 | 0R003/1%/3W | 2512 | Bourns |
| 6 | ERJ-3EKF1001V | 1k/1% | 0603 | Panasonic |
| 3 | C0603C102K1RACTU | 1nF/100V | 0603 | Kemet |
| 2 | C0603C222K5RACTU | 2.2nF/50V | 0603 | Kemet |
| 2 | EMK107BB7225KA-T | 2.2uF/16V | 0603 | Taiyo Yuden |
| 3 | HMK325B7225KN-T | 2.2uF/100V | 1210 | Taiyo Yuden |
| 2 | C0805C475K4RACTU | 4.7uF/16V | 0805 | Kemet |
| 13 | ERJ-3EKF4701V | 4k7/1% | 0603 | Panasonic |
| 1 | NCP18XH103F03RB | 10k/1% | 0603 | Murata |
| 1 | C0603C223K1RACTU | 22nF/100V | 0603 | Kemet |
| 1 | MC2016K25.0000C16ESH | 25MHz | MC2016 | Kyocera |
| 6 | ERJ-3EKF10R0V | 10R/1% | 0603 | Panasonic |
| 1 | ERJ-3EKF4702V | 47k/1% | 0603 | Panasonic |
| 2 | 74LVC3G17DC,125 | 74LVC3G17 | VSSOP8 | Nexperia |
| 21 | GRM188R71H104KA93D | 100nF/50V | 0603 | Murata |
| 3 | C2012X7R2A104K125AA | 100nF/100V | 0805 | TDK |
| 3 | C0603C101K5RACTU | 100pF/50V | 0603 | Kemet |
| 1 | ERJ-3EKF1000V | 100R/1% | 0603 | Panasonic |
| 2 | ERJ-3EKF1500V | 150R/1% | 0603 | Panasonic |
| 7 | C0603C101K5RACTU | 100pF/50V | 0603 | Kemet |
| 1 | ERJ-3EKF2200V | 220R/1% | 0603 | Panasonic |
| 7 | ERJ-3EKF2700V | 270R/1% | 0603 | Panasonic |
| 4 | UMK107B7474KA-TR | 470nF/50V | 0603 | Taiyo Yuden |
| 1 | 742792651 | 600R/1A | 0603 | Würth |
| 2 | AD8418WBRZ-RL | AD8418 | SO8 | Analog Devices |
| 1 | DF20F-10DP-1V(56) | DF20F-10DP-1V | DF20F-10DP-1V | Hirose |
| 3 | FDMD8260L | FDMD8260L | PQFN12 | On Semiconductor |
| 1 | LTST-C191TBKT-5A | LTST-C191TBKT-5A | 0603 | LITE-ON |
| 1 | TLMS1000-GS08 | TLMS1000-GS08 | 0603 | Vishay |
| 1 | TMC4671-LA | TMC4671-LA | QFN76 | Trinamic |
| 1 | TMC6100-LA | TMC6100-LA | QFN37 | Trinamic |

## BOB Schematics

Controller L301

600R/1A

C321

100nF/50V

C302

GND

C301

GND

X301

OUT

EN

25MHz

GND

广

R315

10k/1%

R314

4k7/1%

R316

4k7/1%

GND

NC ?

NC

55

50

ING

51

CS\_CTRL

RST

CLK

6

■ xOSldS

7

SPI\_MISO

10

SPLCS

IsowldS

SP\_SCK

oSIWldS

UART\_RXD

UART\_TXD

70

NC

NC I

0wo∞0/001d9

74

CS\_0BG\_SPI

GPI01/ADC\_1\_MC0

75

s2usoeg/0owaov/oldo

xoSlds080

DBG\_SPI\_MOSI

osnIds"080

08"s"080

C307

GND

C304

GND

+3.3v

C306

4.7uF/16V

ONS

GND

GPI02/ADC\_VM\_MCD

x0SIds580/0ond0/0ld9

0SIN"aS080/05nNs0NGv/901d9

GPI05/AENC\_UX\_MCD/DBGSPI\_MOSI

GPI07/AENC\_WY\_MCD/0BGSPI\_TRG

AGPI\_A

AGP\_B

WM\_I

STEP

DIR

REF\_L

REF\_H

REF\_R

/5

/CC\_CORE1

VCC\_CORE2

GNDA

TEST

C309

GND

GND

TMC4671LA

C310

GND

ENO

BRAKE

STATUS

31 BRAKE

PWM\_I0LE\_H

P8M\_UX1\_H

1"1xn"wd

H"Zx"md

PWM\_VX2\_L

PWM\_WY1\_H

PIWM\_WY1\_L

PIWM\_Y2\_H

PWM\_Y2\_L

93N0I0

S0"0

ADC\_11\_NEG

ADC\_VM

SOd"xnONGY

03N"xn"oN3Y

AENC\_VN\_POS

AENC\_WY\_POS

AENC\_W\_NEG

AENC\_WY\_NEG

HALL\_UX

HAL\_V

HAL\_WY

ENC1\_A

8"13NG

ENC1\_N

ENC2\_A

ENC2\_B

DRV\_EN

STATUS

59

60

39

40

UH

UL

41

-= VH

46

47

WH

WL

49

NC

16

17

n"ano

18

19

20.

25

26

27

28

29

30

38

37

36

35

34

33

64

65

ENC2\_N

66

C312

GND

CUR\_IW

ADC\_VM

SOd"xnONGY

SOdN"ONGY

AENC\_WY\_POS

NC

NC

NC

C313

GND

+2.5V\_REF

C314

AOS/3u001

GND

C328

GND

IC302

+3.3V; 8± GND; 4

C322

74LVC3G17

1nF/100V

IC303

+3.3V; 8 GND; 4

74LVC3G17

AC"+

口

C329

GND

<!-- image -->

8603

GND

GND

C305

100nF/50V

STEP

DIR

NC

NC

NC

C308

76

1

22

58

57

56

67

68

69

23

15.

45

63

54

Temperature

C303

GND

+3.3V

Not m

R301

10k/1%

IC301

C311

GND

C325

R302

4k7/1%

4k7/1%

R317

R303

4k7/1%

C323

1nF /100V

GND

R305

R318

R304

4k7/1%

1nF/100V

C324

GND

+5V

，

R320

4k7/1%

R306

1k/1%

C326

803

100pF/50V

GND

R321

4k7/1%

R307

1k/1%

C327

GND

R319

4k7/1%

HALL\_UX

4k7/1%

R322

ENC\_A

8"ONG

<!-- image -->

## BOB Schematics

<!-- image -->

<!-- image -->

<!-- image -->