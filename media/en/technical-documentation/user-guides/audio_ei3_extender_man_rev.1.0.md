<!-- lastmod 2025-09-05 -->
Analog Devices, Inc. One Technology Way Norwood, Mass. 02062-9106

## Audio EI3 Extender Board Manual

an EZ-Extender ®  product

Revision 1.0, April 2012

Part Number 82-000300-01

<!-- image -->

## Copyright Information

©2012 Analog Devices, Inc., ALL RIGHTS RESERVED. This document may not be reproduced in any form without prior, express written consent from Analog Devices, Inc.

Printed in the USA.

## Disclaimer

Analog Devices, Inc. reserves the right to change this product without prior notice. Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use; nor for any infringement of patents or other rights of third parties which may result from its use. No license is granted by implication or otherwise under the patent rights of Analog Devices, Inc.

## Trademark and Service Mark Notice

The Analog Devices logo, Blackfin, CrossCore, EZ-Board, EZ-Extender, EZ-KIT Lite, and SigmaDSP are registered trademarks of Analog Devices, Inc.

EngineerZone is a trademark of Analog Devices, Inc.

All other brand and product names are trademarks or service marks of their respective owners.

## Regulatory Compliance

The Audio EI3 Extender Board is designed to be used solely in a laboratory environment. The board is not intended for use as a consumer end product or as a portion of a consumer end product. The board is an open system design which does not include a shielded enclosure and therefore may cause interference to other electrical devices in close proximity. This board should not be used in or near any medical equipment or RF devices.

The Audio EI3 Extender Board is in the process of being certified to comply with the essential requirements of the European EMC directive 89/336/EEC (inclusive 93/68/EEC) and, therefore, carries the 'CE' mark.

The extender board contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused extender boards in the protective shipping package.

<!-- image -->

## CONTENTS

## PREFACE

| Product Overview ........................................................................ | vii |
| - | - |
| Purpose of This Manual .............................................................. | viii |
| Intended Audience ...................................................................... | viii |
| Manual Contents .......................................................................... | ix |
| What's New in This Manual ........................................................... | x |
| Technical Support .......................................................................... | x |
| Supported Products ....................................................................... | xi |
| Product Information ..................................................................... | xi |
| Analog Devices Web Site ......................................................... | xi |
| EngineerZone ......................................................................... | xii |
| Related Documents ..................................................................... | xiii |
| Notation Conventions .................................................................. | xiv |
| USING AUDIO EI3 EXTENDER BOARD |  |
| Package Contents .......................................................................... | 1-2 |
| Supported Operating Systems ........................................................ | 1-2 |
| System Requirements .................................................................... | 1-3 |
| Audio EI3 Extender Board Setup ................................................... | 1-3 |

## Contents

| Audio Interface ............................................................................. | 1-4 |
| - | - |
| Connectors ................................................................................... | 1-4 |
| Power LED (LED1) ...................................................................... | 1-6 |
| Power ........................................................................................... | 1-6 |
| AUDIO EI3 EXTENDER BOARD BILL OF MATERIALS |  |
| AUDIO EI3 EXTENDER BOARD SCHEMATIC | AUDIO EI3 EXTENDER BOARD SCHEMATIC |
| Title Page ..................................................................................... | B-1 |
| EI3 Conn, ADAU1761 ................................................................. | B-2 |
| Power, LED .................................................................................. | B-3 |

## INDEX

## PREFACE

Thank you for purchasing the Audio EI3 Extender Board, an EZ-Extender ®  product for EZ-KIT Lite ® /EZ-Board ® evaluation systems.

The EZ-KIT Lite/EZ-Board and Audio EI3 Extender Board are designed to be used in conjunction with the CrossCore ®  Embedded Studio development environment. CrossCore Embedded Studio (CCES) offers a powerful programming tool with new flexibility that significantly decreases the time required to port software code to a processor, reducing time-to-market.

To learn more about Analog Devices development software, go to http://www.analog.com/processors/tools .

## Product Overview

The Audio EI3 Extender Board is a separately sold daughter board that plugs onto the expansion interface (EI3) of an EZ-KIT Lite/EZ-Board evaluation system. The extender board aids the design and prototyping phases of the embedded processor-targeted applications. For more information refer to the product website, http://www.analog.com/EI3-Audio .

The Audio EI3 Extender Board utilizes the ADAU1761 SigmaDSP ® stereo, low power, 96 kHz, 24-bit audio codec. The codec provides line input, line output, auxiliary input and headphone output.

The following is a list of the Audio EI3 Extender Board interfaces.

- 3.5 mm line input connector ( J4 )
- 3.5 mm line output connector ( J3 )
- 3.5 mm auxiliary input ( J5 )
- 3.5 mm headphone ( J2 )
- Two omnidirectional MEMs microphones ( U3 and U4 )

Before using any of the interfaces, follow the setup procedure in 'Audio EI3 Extender Board Setup' on page 1-3.

Example programs are available to demonstrate capabilities of the Audio EI3 Extender Board.

## Purpose of This Manual

The Audio EI3 Extender Board Manual describes operation and configuration of the extender board components. A schematic and a bill of materials are provided as a reference guide for future processor board designs.

## Intended Audience

The primary audience for this manual is a programmer who is familiar with Analog Devices processors. This manual assumes that the audience has a working knowledge of the appropriate processor architecture, instruction set, and C/C++ programming languages.

Programmers who are unfamiliar with Analog Devices processors can use this manual, but should supplement it with other texts that describe your target architecture and hardware development tools.

Programmers who are unfamiliar with the CrossCore Embedded Studio programming environment or the mating evaluation board, should refer to the CCES online help or the manual describing the board (see 'Related Documents').

## Manual Contents

The manual consists of:

- Chapter 1, 'Using Audio EI3 Extender Board' on page 1-1 Provides basic board information.
- Appendix A, 'Audio EI3 Extender Board Bill Of Materials' on page A-1 Provides a list of hardware components used to manufacture the EZ-Extender board.
- Appendix B, 'Audio EI3 Extender Board Schematic' on page B-1 Provides all of the circuits on the extender board.

## What's New in This Manual

This is the first revision of the Audio EI3 Extender Board Manual .

## Technical Support

You can reach Analog Devices processors and DSP technical support in the following ways:

- Post your questions in the processors and DSP support community at EngineerZone TM : http://ez.analog.com/community/dsp
- Submit your questions to technical support directly at: http://www.analog.com/support
- E-mail your questions about processors, DSPs, and tools development software from CrossCore Embedded Studio or VisualDSP++ :

Choose Help &gt; Email Support . This creates an e-mail to processor.tools.support@analog.com and automatically attaches your CrossCore Embedded Studio or VisualDSP++ version information and license.dat file.

- ·
- In the USA only , call 1-800-ANALOGD (1-800-262-5643)

```
E-mail your questions about processors and processor applications to: processor.support@analog.com or processor.china@analog.com (Greater China support)
```

- Contact your Analog Devices sales office or authorized distributor. Locate one at:

www.analog.com/adi-sales

- Send questions by mail to: Processors and DSP Technical Support Analog Devices, Inc. Three Technology Way P.O. Box 9106 Norwood, MA 02062-9106

USA

## Supported Products

This extender board supports the Expansion Interface 3 (EI3), and requires TWI and SPORT interfaces. When connecting to the ADSP-BF609 EZ-KIT Lite, use connector P1A , P1B , P2A , or P3A .

## Product Information

Product information can be obtained from the Analog Devices Web site and the CCES online help system.

## Analog Devices Web Site

The Analog Devices Web site, www.analog.com , provides information about a broad range of products-analog integrated circuits, amplifiers, converters, and digital signal processors.

To access a complete technical library for each processor family, go to http://www.analog.com/processors/technical\_library . The manuals selection opens a list of current manuals related to the product as well as a link to the previous revisions of the manuals. When locating your manual title, note a possible errata check mark next to the title that leads to the current correction report against the manual.

Also note, myAnalog.com is a free feature of the Analog Devices Web site that allows customization of a Web page to display only the latest information about products you are interested in. You can choose to receive weekly e-mail notifications containing updates to the Web pages that meet your interests, including documentation errata against all manuals. myAnalog.com provides access to books, application notes, data sheets, code examples, and more.

Visit myAnalog.com (found on the Analog Devices home page) to sign up. If you are a registered user, just log on. Your user name is your e-mail address.

## EngineerZone

EngineerZone is a technical support forum from Analog Devices. It allows you direct access to ADI technical support engineers. You can search FAQs and technical information to get quick answers to your embedded processing and DSP design questions.

Use EngineerZone to connect with other DSP developers who face similar design challenges. You can also use this open forum to share knowledge and collaborate with the ADI support team and your peers. Visit http://ez.analog.com to sign up.

## Related Documents

For additional information about the product, refer to the following publications.

Table 1. Related Processor Publications

| Title | Description |
| - | - |
| Processor Data Sheet | General functional description, pinout, and timing of the processor |
| Processor Hardware Reference | Description of the internal processor archi- tecture and all register functions |
| Blackfin Processor Programming Reference | Description of all allowed processor assembly instructions |

Table 2. Related CCES Publications

| Title | Description |
| - | - |
| ADSP-BF60x EZ-KIT Lite Evaluation System Manual | Description of the boards' interfaces and hardware components |
| CrossCore Embedded Studio Licensing Guide | Description of the product's licensing options, installation, and activation |
| CrossCore Embedded Studio Assembler and Preprocessor Manual | Description of the assembler functions and commands |
| CrossCore Embedded Studio C/C++ Complier and Library Manual for Blackfin Processors | Description of the complier functions and commands for Blackfin processors |
| CrossCore Embedded Studio Linker and Utilities Manual | Description of the linker functions and com- mands |
| CrossCore Embedded Studio Loader and Utilities Manual | Description of the loader/splitter functions and commands |

## Notation Conventions

Text conventions used in this manual are identified and described as follows.

<!-- image -->

<!-- image -->

<!-- image -->

| Example | Description |
| - | - |
| Close command ( File menu) | Titles in reference sections indicate the location of an item within the CCES environment's menu system (for example, the Close command appears on the File menu). |
| {this &#124; that} | Alternative required items in syntax descriptions appear within curly brackets and separated by vertical bars; read the example as this or that . One or the other is required. |
| [this &#124; that] | Optional items in syntax descriptions appear within brackets and sepa- rated by vertical bars; read the example as an optional this or that . |
| [this,…] | Optional item lists in syntax descriptions appear within brackets delim- ited by commas and terminated with an ellipse; read the example as an optional comma-separated list of this . |
| . SECTION | Commands, directives, keywords, and feature names are in text with letter gothic font. |
| filename | Non-keyword placeholders appear in text with italic style format. |
|  | Note: For correct operation, ... A Note provides supplementary information on a related topic. In the online version of this book, the word Note appears instead of this symbol. |
|  | Caution: Incorrect device operation may result if ... Caution: Device damage may result if ... A Caution identifies conditions or inappropriate usage of the product that could lead to undesirable results or product damage. In the online version of this book, the word Caution appears instead of this symbol. |
|  | Warning: Injury to device users may result if ... A Warning identifies conditions or inappropriate usage of the product that could lead to conditions that are potentially hazardous for the devices users. In the online version of this book, the word Warning appears instead of this symbol. |

## 1 USING AUDIO EI3 EXTENDER BOARD

This chapter provides the Audio EI3 Extender Board setup procedure and describes the interfaces the extender supports.

The information is presented in the following order.

- 'Package Contents' on page 1-2
- 'Supported Operating Systems' on page 1-2
- 'System Requirements' on page 1-3
- 'Audio EI3 Extender Board Setup' on page 1-3
- 'Audio Interface' on page 1-4
- 'Connectors' on page 1-4
- 'Power LED (LED1)' on page 1-6
- 'Power' on page 1-6

## Package Contents

Your Audio EI3 Extender Board package contains the following items.

- Audio EI3 Extender Board
- A bag containing hardware for securing the extender board on the EZ-KIT Lite/EZ-Board
- One 3.5 mm male/male cable
- One set of stereo headphones
- Release note containing information about the product download

Contact the vendor where you purchased your extender board or contact Analog Devices, Inc. if any item is missing.

## Supported Operating Systems

CCES is supported on the following operating systems:

- Windows ®  XP Professional SP3 (32-bit only)
- Windows Vista ™  Business, Enterprise, or Ultimate SP2 (32-bit only)
- Windows 7 Professional, Enterprise, or Ultimate (32- and 64-bit)

-  Windows Vista and Windows 7 users may experience User Access Control (UAC) related errors if the software is installed into a pro- tected location, such as Program Files or Program Files (x86) . We recommend installing the software in a non-UAC-protected location.

## System Requirements

Verify that your PC has these minimum requirements for the CCSE installation:

- 2 GHz single-core processor
- 1 GB RAM
- 8 GB available disk space
- One open USB port

<!-- image -->



A faster disk drive decreases the build time, especially for a large amount of source files .

## Audio EI3 Extender Board Setup

The Audio EI3 Extender Board does not have any configuration that is required. Make sure the EZ-KIT Lite/EZ-Board that the Audio EI3 Extender Board will be connected to is set up properly.

Before powering the board, use the provided hardware to secure the extender to the EZ-KIT Lite/EZ-Board. The small spacers are intended for between the extender board and the mating board. If used, standoffs on the EZ-KIT Lite/EZ-Board may need to be removed. The extender board uses shorter standoffs and a screw secures these standoffs.

Refer to the readme text files in the CrossCore Embedded Studio directory ( &lt; install\_path &gt;\Audio\_EI3\_Extender\_Board-Rel X.X.X \Audio\_EI3 , where X.X.X denotes the support package release number) for information on how to configure the EZ-KIT Lite boards. For more information on the Audio EI3 Extender Board, please go to http://www.analog.com/ EI3-Audio . The board support package (BSP) for the Audio EI3 Extender Board can be found at this website.

## Audio Interface

The SigmaDSP ADAU1761 ( U2 ) connects to the SPORT interface of the EI3 connector ( J1 ). All control and setup communication uses the TWI interface. The TWI address is set to 0111 000X (where X is the read or write bit) by resistors R9 and R10. The last two address bits can be adjusted through populating R7 and/or R8, in conjunction with depopulating R9 and/or R10.

There are two input connectors and two output connectors. J2 is the stereo headphone output. J3 is line out and is a single-ended stereo output. J5 is the auxiliary input. J4 connects a single-ended stereo line in to the codec. A standard 3.5 mm male-to-male cable connects to any of these four connectors.

The board also has two omnidirectional MEMS microphones, which are Analog Devices part number ADMP421 ICs (U3 and U4). The microphones connect gluelessly to the ADAU1761 processor.

Example programs demonstrating the audio interface capabilities are included in the CrossCore Embedded Studio directory. Once installed, the example programs can be found in the &lt; install\_path &gt;\Audio\_EI3\_ Extender\_Board-Rel X.X.X \Audio\_EI3 directory, where X.X.X denotes the support package release number.

## Connectors

The LED, connector, and jumper locations are shown in Figure 1-1.

The J2-J5 connectors are 3.5 mm stereo jacks from CUI Inc. (part number SJ-3523-SMT). Use any 3.5 mm audio cable to connect to J2-J5 .

The P1 connector is a 0.65 mm power jack from CUI Inc. (part number CP1-022PJTR-ND). Use this jack when the EZ-KIT Lite/EZ-Board cannot provide adequate power. The 5V adaptor is then connected to P1 and the main board produces the 1.8-3.3V needed for the Audio EI3 Extender Board to operate on the signal VIO .

The J1 connector is a 120-pin 0.6 mm pitch connector from Hirose (part number FX8-120S-SV(21)). This connector mates with Hirose part number FX8-120P-SV1(91).

P2 is the SigmaStudio interface connector. The interface cable is Analog Devices part number EVAL-ADUSB2EBZ, which is available through www.analog.com . This provides a USB connection to a host PC and the full capabilities of the SigmaDSP ADAU1761 are available through SigmaStudio. Only the I 2 C interface of the connection is available.

<!-- image -->

Figure 1-1.  LED, Connector and Jumper Locations

<!-- image -->



As shown in Figure 1-1, connector J1 is located on the opposite side of the board. For this reason, J1 is shown with a dashed line.

## Power LED (LED1)

The power LED ( LED1 ) is located on the bottom of the board and is green when the Audio EI3 Extender Board is powered.

## Power

The Audio EI3 Audio Extender Board needs the EZ-KIT Lite/EZ-Board to be powered and does not require power input to the P2 power connector.

The VIO power rail of the Audio EI3 Extender Board must be in the range of 1.8V-3.3V for proper operation. Ensure that any main board connected to the Audio EI3 Extender Board supplies this voltage over pin 116 of J1 .

## A AUDIO EI3 EXTENDER BOARD BILL OF MATERIALS

The bill of materials corresponds to 'Audio EI3 Extender Board Schematic' on page B-1.

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 1 | 12.288MHZ OSCL254P500X320 | U1 | DIG01 | 535-10982-2-ND |
| 2 | 1 | ADAU1761 QFN50P500X500-33N | U2 | ANALOG DEVICES | ADAU1761BCPZ-R7 |
| 3 | 2 | ADMP421 LGA400X300-5N | U3-U4 | ANALOG DEVICES | ADMP421ACEZ-RL7 |
| 4 | 1 | PWR .65MM CON027 | P1 | DIGI-KEY | CP1-022PJCT-ND |
| 5 | 1 | 3A RESETABLE FUS004 | F1 | TYCO | SMD300F-2 |
| 6 | 1 | .6MM 120PIN HIROSE_FX8-120S-SV (21) | J1 | HIROSE | FX8-120S-SV(21) |
| 7 | 4 | 3.5MM STEREO_JACK CON_SJ-3523-SMT | J2-J5 | DIGI-KEY | CP-3523SJCT-ND |
| 8 | 1 | IDC 5X2 TSM-105-01-T-DV | P2 | SAMTEC | TSM-105-01-T-DV |
| 9 | 2 | 600 100MHZ 500MA 1206 | FER1-FER2 | STEWARD | HZ1206B601R-10 |
| 10 | 1 | 190 100MHZ 5A FER002 | FER3 | MURATA | DLW5BSN191SQ2 |
| 11 | 1 | GREEN LED009 | LED1 | DIGI-KEY | 160-1169-1-ND |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 12 | 9 | 10UF 6.3V 10% 0805 | C1,C3-C6,C15,C17-C19 | AVX | 08056D106KAT2A |
| 13 | 3 | 10K 1/16W 5% 0402 | R9-R10,R23 | VISHAY | CRCW040210K0FKED |
| 14 | 9 | 0 1/16W 5% 0402 | R13-R15,R26-R31 | PANASONIC | ERJ-2GE0R00X |
| 15 | 1 | 33 1/16W 5% 0402 | R21 | VISHAY | CRCW040233R0JNEA |
| 16 | 7 | 0.1UF 16V 10% 0603 | C2,C7-C10,C14,C16 | AVX | 0603YC104KAT2A |
| 17 | 1 | 10UF 10V 10% 0805 | C13 | PANASONIC | ECJ-2FB1A106K |
| 18 | 1 | 10UF 16V 10% 1210 | C21 | AVX | 1210YD106KAT2A |
| 19 | 2 | 1000PF 50V 5% 1206 | C20,C22 | AVX | 12065A102JAT2A |
| 20 | 1 | 430 1/16W 1% 0402 | R32 | DIGI-KEY | 311-430LRCT-ND |
| 21 | 1 | 5A MBRS540T3G SMC | D2 | ON SEMI | MBRS540T3G |
| 22 | 2 | 1.0K 1/16W 1% 0402 | R17-R18 | PANASONIC | ERJ-2RKF1001X |
| 23 | 6 | 100K 1/16W 5% 0402 | R1-R6 | DIGI-KEY | 541-100KJTR-ND |
| 24 | 1 | 30A GSOT05 SOT23-3 | D1 | VISHAY | GSOT05-GS08 |

1

2

3

4

A

A

B

D

C

## AUDIO EI3 EXTENDER SCHEMATICS

<!-- image -->

Title

Size

C

Date AUDIO EI3 EXTENDER

TITLE PAGE

A0300-2011

D

B

C

Board No.

1/20/12

Sheet

1

of Rev

1.0

3

1

2

3

4

1

2

3

4

SPORT\_CLK\_TX

SPORT\_FS\_TX

SPORT\_DATA\_TX

SPI\_CLK

SPI\_MISO

SPI\_SEL1

SCL

SDA

VIN

5V

A

21

22

96

97

101

102

103

105

106

107

108

110

87

89

29

88

32

35

82

83

33

39

37

56

79

80

43

44

45

47

48

49

59

65

60

71

1

120

3

6

17

28

40

52

63

75

86

98

109

117

2

8

10

27

53

55

66

68

94

111

113

119

A

J1

ASYNC\_RD

ASYNC\_AMS1

ASYNC\_A0

ASYNC\_A2

ASYNC\_D0

ASYNC\_D2

ASYNC\_D4

ASYNC\_D6

ASYNC\_D8

ASYNC\_D10

ASYNC\_D12

ASYNC\_D15

SPORT2\_CLK

SPORT2\_FS

SPORT2\_TDV

SPORT2\_D0

SPORT2\_D1

SPORT\_INT

SPI1\_CLK

SPI1\_MISO

SPI1\_D2

SPI1\_SEL1/SPI1\_SS*

SPI1\_SEL\_B

TWI0\_A0*

SCL0*

SDA0*

GPIO0

GPIO2

GPIO4

GPIO6

TMR\_A

TMR\_C

UART1\_RX

WAKE*

RESET\_IN*

CLKOUT

VIN

PS\_IN

GND1

GND3

GND5

GND7

GND9

GND11

GND13

GND15

GND17

GND19

GND21

GND23

RSVD1

RSVD3

RSVD5

RSVD7

RSVD9

RSVD11

RSVD13

RSVD15

RSVD17

RSVD19

RSVD21

RSVD23

HIROSE\_FX8-120S-SV(21)

ASYNC\_WR

ASYNC\_INT

ASYNC\_A1

ASYNC\_A3

ASYNC\_D1

ASYNC\_D3

ASYNC\_D5

ASYNC\_D7

ASYNC\_D9

ASYNC\_D11

ASYNC\_D13

ASYNC\_D14

SPORT3\_CLK

SPORT3\_FS

SPORT3\_TDV

SPORT3\_D0

SPORT3\_D1

SPI1\_RDY

SPI1\_MOSI

SPI1\_D3

100

99

25

24

20

19

18

16

15

14

13

12

92

90

30

91

31

50

84

34

SPI1\_SEL\_A

85

SPI1\_SEL\_C 38

SCL1*

42

SDA1*

41

78

GPIO1

77

GPIO3

76

GPIO5

74

GPIO7*

TMR\_B

TMR\_D*

UART1\_TX

SLEEP*

RESET\_OUT*

USB\_VCC

VIO

GND2

GND4

GND6

GND8

GND10

GND12

GND14

GND16

GND18

GND20

GND22

GND24

RSVD2

RSVD4

RSVD6

RSVD8

RSVD10

RSVD12

RSVD14

RSVD16

RSVD18

RSVD20

RSVD22

73

72

62

64

57

5

116

4

11

23

36

46

58

69

81

93

104

115

118

7

9

26

51

54

61

67

70

95

112

114

SPORT\_CLK\_RX

SPORT\_FS\_RX

SPORT\_DATA\_RX

SPI\_MOSI

VIO

AUDIO\_CLK

AUDIO\_DATA

SPORT\_CLK\_RX

SPORT\_CLK\_TX

SPORT\_FS\_TX

SPORT\_FS\_RX

SPORT\_DATA\_TX

SPORT\_DATA\_RX

B

B

1

3

5

7

9

P2

VIO

2

4

6

8

10

TSM-105-01-T-DV

R28

0402

R29

0402

R30

0402

R31

0402

R14

0402

R15

0402

C11

22PF

0402

DNP

AUX IN

0

0

0

0

0

0

J5

2

3

1

CON\_SJ-3523-SMT

3.5MM

3.5MM

J4

2

3

1

CON\_SJ-3523-SMT

3.5MM

3.5MM

LINE IN

R23

10K

0402

R22

10K

0402

DNP

U1

VIO

4

VDD

1 STANDBY

GND

2

SCL

SDA

C23

22PF

0402

C24

22PF

0402

DNP

DNP

DAC\_SDATA

ADC\_SDATA

C12

680PF

0402

DNP

R17

1.0K

0402

R18

1.0K

0402

OUT

3

12.288MHZ

OSCL254P500X320

VIO

R11

2.0K

0402

DNP

BCLK

LRCLK

R21

33

0402

R1

100K

0402

VIO

R12

2.0K

0402

DNP

SPI\_CLK

SPI\_MISO

SPI\_SEL1

SPI\_MOSI

R2

100K

0402

C7

0.1UF

0603

VIO

R3

100K

0402

R4

100K

0402

TP1

TP2

R26

0402

R27

0402

C15

10UF

0805

SW1

1

1

2

2

DIP2

SWT020

DNP

SW2

1

1

2

2

3

3

4

4

DIP4

SWT018

DNP

ON

4

3

ON

8

7

6

5

C10

0.1UF

0603

C17

10UF

0805

C18

10UF

0805

C3

10UF

0805

C6

10UF

0805

DAC\_SDATA

ADC\_SDATA

BCLK

C

TWI ADDRESS: 0111 000X

WHERE X IS READ OR WRITE BIT

U2

C19

10UF

0805

R13

LRCLK

0402

AUDIO\_SPISEL

AUDIO\_MOSI

AUDIO\_CLK

AUDIO\_DATA

0

0

C14

0.1UF

0603

MICBIAS

MICIN

AUDIO\_CLK

AUDIO\_DATA

VIO

R8

10K

0402

DNP

R10

10K

0402

C

R7

10K

0402

DNP

R9

10K

0402

0

1

24

25

5

4

6

14

10

11

12

13

7

27

26

28

29

3

30

32

31

2

C13

10UF

0805

AUDIO\_CLK

AUDIO\_DATA

AUDIO\_SPISEL

AUDIO\_MOSI

IOVDD

DVDDOUT

DGND

MICBIAS

JACKDET/MICIN

LAUX

RAUX

LINP

LINN

RINP

RINN

CM

DAC\_SDATA/GPIO0

ADC\_SDATA/GPIO1

BCLK/GPIO2

LRCLK/GPIO3

ADDR0/CLATCH

ADDR1/CDATA

SCL/CCLK

SDA/COUT

MCLK

ADAU1761

QFN50P500X500-33N

MICBIAS

BCLK

Title

Size

C

Date AVDD0

AVDD1

AGND0

AGND1

LHP

RHP

MONOOUT

LOUTP

LOUTN

ROUTP

ROUTN

EP

Board No.

8

23

9

22

20

19

21

18

17

15

16

33

VIO

U3

4 VDD

1

CLK

2

L\_R\_SELECT

ADMP421

LGA400X300-5N

RIGHT

U4

4 VDD

1

CLK

2

L\_R\_SELECT

ADMP421

LGA400X300-5N

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

AUDIO EI3 EXTENDER

EI3 CONN, ADAU1761

A0300-2011

1/20/12

Sheet

C1

10UF

0805

C4

10UF

0805

C5

10UF

0805

C16

0.1UF

0603

R5

100K

0402

LEFT

5

DATA

3

GND

5

DATA

3

GND

D

R6

100K

0402

D

C2

0.1UF

0603

MICIN

2

3

1

2

3

1

2

HP

J2

CON\_SJ-3523-SMT

3.5MM

3.5MM

J3

CON\_SJ-3523-SMT

3.5MM

3.5MM

LINE OUT

MICBIAS

C8

0.1UF

0603

C9

0.1UF

0603

Rev

1.0

3

MICBIAS

of

1

2

3

4

1

2

3

4

A

A

B

<!-- image -->

B

C

C

D

<!-- image -->

<!-- image -->

| Title | AUDIO EI3 EXTENDER POWER, LED | AUDIO EI3 EXTENDER POWER, LED | AUDIO EI3 EXTENDER POWER, LED |
| - | - | - | - |
| C Size | A0300-2011 Board No. | A0300-2011 Board No. | 1.0 Rev |
| Date | 1/20/12 | Sheet | 3 of |

D

1

2

3

4

I

## INDEX

| A ADAU1761 SigmaDSP, 1-4 Audio EI3 Extender Board interfaces, viii audio interface, 1-4 | J J1 connector, 1-5 J2-J5 connectors, 1-4 jumpers, diagram of locations, 1-5 |
| - | - |
| B |  |
|  | L |
| bill of materials, A-1 board layout, 1-4, 1-5 board schematic (Audio EI3 Extender | LED, diagram of location, 1-5 |
| Board), B-1 | M manual contents, ix MEMS microphone, 1-4 |
| C configuration, of Audio EI3 Extender Board, 1-3 connectors, 1-4 J1, 1-5 J2-J5, 1-4 | N notation conventions, xiv |
| P1, 1-4 P2, 1-5 connectors, diagram of locations, 1-5 contents, of this EZ-Board package, 1-2 E EngineerZone, xii | O operating systems, supported, |
|  | 1-2 P |
|  | P1 connector, 1-4 P2 connector, 1-5 package contents, 1-2 power, 1-6 power LED (LED1), |
| expansion interface, of EZ-KIT Lite, vii | 1-6 product information, xi |
|  | product overview, vii |
| I |  |
| interfaces, viii |  |

## Index

| R related documents, xiii |
| - |
| S schematic, of Audio EI3 Extender Board, B-1 setup, of Audio EI3 Extender Board, 1-3 SigmaDSP ADAU1761, 1-4 supported operating systems, 1-2 supported products, xi system requirements, 1-3 |
| T technical support, x |