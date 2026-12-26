<!-- lastmod 2025-09-05 -->
## Probing EI3 Extender Board Manual

an EZ-Extender ®  product

Revision 1.0, August 2012

Part Number 82-000243-01

<!-- image -->

Analog Devices, Inc. One Technology Way Norwood, Mass. 02062-9106

## Copyright Information

© 2012 Analog Devices, Inc., ALL RIGHTS RESERVED. This document may not be reproduced in any form without prior, express written consent from Analog Devices, Inc.

Printed in the USA.

## Disclaimer

Analog Devices, Inc. reserves the right to change this product without prior notice. Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use; nor for any infringement of patents or other rights of third parties which may result from its use. No license is granted by implication or otherwise under the patent rights of Analog Devices, Inc.

## Trademark and Service Mark Notice

The Analog Devices logo, Blackfin, CrossCore, EngineerZone, EZ-Board, EZ-Extender, EZ-KIT Lite, and VisualDSP++ are registered trademarks of Analog Devices, Inc.

All other brand and product names are trademarks or service marks of their respective owners.

## Regulatory Compliance

The Probing EI3 Extender Board is designed to be used solely in a laboratory environment. The board is not intended for use as a consumer end product or as a portion of a consumer end product. The board is an open system design which does not include a shielded enclosure and therefore may cause interference to other electrical devices in close proximity. This board should not be used in or near any medical equipment or RF devices.

The Probing EI3 Extender Board is in the process of being certified to comply with the essential requirements of the European EMC directive 89/336/EEC (inclusive 93/68/EEC) and, therefore, carries the 'CE' mark.

The extender board contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused extender boards in the protective shipping package.

<!-- image -->

## CONTENTS

## PREFACE

| Product Overview ........................................................................ | vii |
| - | - |
| Purpose of This Manual .............................................................. | viii |
| Intended Audience ...................................................................... | viii |
| Manual Contents .......................................................................... | ix |
| What's New in This Manual .......................................................... | ix |
| Technical Support .......................................................................... | x |
| Supported Products ....................................................................... | xi |
| Product Information ..................................................................... | xi |
| Analog Devices Web Site ......................................................... | xi |
| EngineerZone ......................................................................... | xii |
| Related Documents ..................................................................... | xiii |
| USING PROBING EI3 EXTENDER BOARD |  |
| Package Contents .......................................................................... | 1-2 |
| Supported Operating Systems ........................................................ | 1-2 |
| System Requirements .................................................................... | 1-3 |
| Probing EI3 Extender Board Installation ........................................ | 1-3 |

## Contents

| Expansion Interface III ................................................................. | 1-4 |
| - | - |
| Board Design Database ................................................................. | 1-5 |
| PROBING EI3 EXTENDER BOARD HARDWARE REFERENCE |  |
| System Architecture ...................................................................... | 2-2 |
| Connectors ................................................................................... | 2-3 |
| Expansion Interface III (EI3) Connectors (J1-2) ...................... | 2-3 |
| Expansion Interface III (EI3) Connectors (P1-2) ..................... | 2-4 |
| Probing Connectors (P3-P6) ................................................... | 2-4 |
| Power Connector (J3) ............................................................. | 2-5 |
| LEDs ........................................................................................... | 2-5 |
| Power LED (LED1) ................................................................ | 2-5 |
| PROBING EI3 EXTENDER BOARD BILL OF MATERIALS |  |
| PROBING EI3 EXTENDER BOARD SCHEMATIC |  |
| INDEX |  |

## PREFACE

Thank you for purchasing the Probing EI3 Extender Board, an EZ-Extender ®  product for EZ-KIT Lite ® /EZ-Board ® evaluation systems with the expansion interface 3 (EI3).

The EZ-KIT Lite/EZ-Board and Probing EI3 Extender Board are designed to be used in conjunction with the CrossCore ®  Embedded Studio (CCES) development environment.

To learn more about Analog Devices development software, go to http://www.analog.com/dsp/tools .

## Product Overview

The Probing EI3 Extender Board is a separately sold daughter board that plugs onto the EI3 of an EZ-KIT Lite/EZ-Board evaluation system. The extender board aids the design and prototyping phases of embedded processor-targeted applications.

The board extends the capabilities of the evaluation system by providing a point for probing any of the signals on the Expansion Interface 3 connector.



The following is a list of the Probing EI3 Extender Board interfaces.

- 30  2 headers for probing signals
- Expansion Interface III
- No power supply required: derives power from the EZ-KIT Lite/EZ-Board
- CE certified

## Purpose of This Manual

The Probing EI3 Extender Board Manual provides instructions for installing the product hardware (board). The text describes operation and configuration of the board components and provides guidelines for running your own code on the Probing EI3 Extender Board. Finally, a schematic and a bill of materials are provided for reference.

## Intended Audience

The primary audience for this manual is a programmer who is familiar with Analog Devices processors. This manual assumes that the audience has a working knowledge of the appropriate processor architecture, instruction set, and C/C++ programming languages.

Programmers who are unfamiliar with Analog Devices processors can use this manual, but should supplement it with other texts that describe your target architecture and hardware development tools.

Programmers who are unfamiliar with the CrossCore Embedded Studio programming environment or the mating evaluation board should refer to the CCES online help.



## Manual Contents

The manual consists of:

- Chapter 1, 'Using Probing EI3 Extender Board' on page 1-1 Provides basic product information.



- Chapter 2, 'Probing EI3 Extender Board Hardware Reference' on page 2-1  Provides information about the product's hardware components.
- Appendix A, 'Probing EI3 Extender Board Bill Of Materials' on page A-1  Provides a list of hardware components used to manufacture the board.
- Appendix B, 'Probing EI3 Extender Board Schematic' on
- page B-1  Provides all circuits on the extender board.

## What's New in This Manual

This is the first revision of the Probing EI3 Extender Board Manual .



## Technical Support

You can reach Analog Devices processors and DSP technical support in the following ways:

- Post your questions in the processors and DSP support community at EngineerZone ® : 
- [http://ez.analog.com/community/dsp](http://ez.analog.com/community/dsp)
- Submit your questions to technical support directly at: http://www.analog.com/support



- E-mail your questions about processors, DSPs, and tools development software from CrossCore Embedded Studio or VisualDSP++ ® :

Choose Help &gt; Email Support . This creates an e-mail to  processor.tools.support@analog.com and automatically attaches your CrossCore Embedded Studio or VisualDSP++ version information and license.dat file.

- E-mail your questions about processors and processor applications
- to:  processor.support@analog.com or  processor.china@analog.com (Greater China support)
- In the USA only , call 1-800-ANALOGD (1-800-262-5643)
- Contact your Analog Devices sales office or authorized distributor. Locate one at: 

[www.analog.com/adi-sales](http://www.analog.com/adi-sales)



- Send questions by mail to:  Processors and DSP Technical Support Analog Devices, Inc.  Three Technology Way  P.O. Box 9106  Norwood, MA 02062-9106  USA

## Supported Products

This extender board supports EZ-KIT Lite/EZ-Board evaluation systems with the expansion interface 3.

## Product Information

Product information can be obtained from the Analog Devices Web site and the CCES online help system.

## Analog Devices Web Site

The Analog Devices Web site, www.analog.com , provides information about a broad range of products-analog integrated circuits, amplifiers, converters, and digital signal processors.

To access a complete technical library for each processor family, go to http://www.analog.com/processors/technical\_library . The manuals selection opens a list of current manuals related to the product as well as a link to the previous revisions of the manuals. When locating your manual title, note a possible errata check mark next to the title that leads to the current correction report against the manual.

Also note, myAnalog is a free feature of the Analog Devices Web site that allows customization of a Web page to display only the latest information





about products you are interested in. You can choose to receive weekly e-mail notifications containing updates to the Web pages that meet your interests, including documentation errata against all manuals. myAnalog provides access to books, application notes, data sheets, code examples, and more.

Visit myAnalog (found on the Analog Devices home page) to sign up. If you are a registered user, just log on. Your user name is your e-mail address.

## EngineerZone

EngineerZone is a technical support forum from Analog Devices. It allows you direct access to ADI technical support engineers. You can search FAQs and technical information to get quick answers to your embedded processing and DSP design questions.

Use EngineerZone to connect with other DSP developers who face similar design challenges. You can also use this open forum to share knowledge and collaborate with the ADI support team and your peers. Visit http://ez.analog.com to sign up.



## Related Documents

For additional information about the processor, refer to the following publications.

Table 1. Related Processor Publications

| Title | Description |
| - | - |
| Processor Data Sheet | General functional description, pinout, and timing of the processor |
| Processor Hardware Reference | Description of the internal processor archi- tecture and all register functions |
| Blackfin Processor Programming Reference | Description of all allowed processor assembly instructions |



## Related Documents



## 1 USING PROBING EI3 EXTENDER BOARD

This chapter provides the setup procedure for the Probing EI3 Extender Board and describes two types of interfaces the extender supports.

The information is presented in the following order.

- 'Package Contents' on page 1-2
- 'Supported Operating Systems' on page 1-2
- 'System Requirements' on page 1-3
- 'Probing EI3 Extender Board Installation' on page 1-3
- 'Expansion Interface III' on page 1-4
- 'Board Design Database' on page 1-5



## Package Contents

Your Probing EI3 Extender Board package contains the following items.

- Probing EI3 Extender Board
- A bag containing hardware for securing the extender board onto the EZ-KIT Lite/EZ-Board
- Release note containing information about the product download

Contact the vendor where you purchased your extender board or contact Analog Devices, Inc. if any item is missing.

## Supported Operating Systems

CrossCore Embedded Studio is supported on the following operating systems:

- Windows ®  XP Professional SP3 (32-bit only)
- Windows Vista ™  Business, Enterprise, or Ultimate SP2 (32-bit only)
- Windows 7 Professional, Enterprise, or Ultimate (32- and 64-bit)

-  Windows Vista and Windows 7 users may experience User Access Control (UAC) related errors if the software is installed into a pro- tected location, such as Program Files or Program Files (x86) . We recommend installing the software in a non-UAC-protected location.



## System Requirements

Verify that your PC has these minimum requirements for the CCES installation:

- 2 GHz single-core processor
- 1 GB RAM
- 8 GB available disk space
- One open USB port

<!-- image -->



A faster disk drive decreases the build time, especially for a large amount of source files .

## Probing EI3 Extender Board Installation

Follow these instructions to ensure correct operation of the product hardware and software.

1. Attach the extender board to the EZ-KIT Lite/EZ-Board.





The J1 connector on the extender board can be connected to the P1A , P2A , or P3A connector on the EZ-KIT Lite/EZ-Board. Refer to the example program for a reference to the proper connector.

2. Use the provided hardware to secure the extender to the EZ-KIT Lite/EZ-Board. See Figure 1-1.
3. Refer to the EZ-KIT Lite/EZ-Board manual for information on connecting to a personal computer (PC) and running CCES.



Figure 1-1. Assembled Board Diagram

<!-- image -->

## Expansion Interface III

The Expansion Interface III (EI3) allows an extender board to be used across various hardware platforms that have the same expansion interface connectors.

The connectors contain a majority of the processor's signals. For pinout information, go to Appendix B, 'Probing EI3 Extender Board Schematic'. The mechanical dimensions of the expansion connectors can be obtained by contacting 'Technical Support'.



The Probing EI3 Extender Board can interface with EZ-KIT Lites/EZ-Boards operating at an IO voltage of 3.3V. Other IO voltages are not supported. The extender can be powered from either the EZ-KIT Lite/EZ-Board or through the on-board 5V power connector ( P1 ).

Analog Devices offers many EZ-Extender products that plug on to the expansion interface. For more information on these products, visit the Analog Devices Web site at:

[www.analog.com/processors/tools/blackfin .](http://www.analog.com/processors/tools/blackfin)

Limits to current and interface speed must be taken into consideration when using the EI3. Current for the EI3 can be sourced from the EZ-KIT Lite/EZ-Board; therefore, the current should be limited to 200 mA for 5V and 300 mA for the 3.3V planes. If more current is required, then a separate power connector and a regulator must be designed on the daughter card. Additional circuitry can add extra loading to signals, decreasing their maximum effective speed.

<!-- image -->

Analog Devices does not support and is not responsible for the effects of additional circuitry.

## Board Design Database

A .zip file containing all of the electronic information required for the design, layout, fabrication and assembly of the product is available for download from the Analog Devices board design database at:  http://www.analog.com/board-design-database .



## Board Design Database



## 2 PROBING EI3 EXTENDER BOARD HARDWARE REFERENCE

This chapter describes the hardware design of the Probing EI3 Extender Board.

The following topics are covered.

Describes the daughter board configuration and explains how the

- 'System Architecture' on page 2-2  board components interface with the processor.
- 'Connectors' on page 2-3  Shows the locations and provides part numbers for the on-board connectors. In addition, the manufacturer and part number information is provided for the mating parts.
- 'LEDs' on page 2-5  Describes the on-board LEDs.



## System Architecture

A block diagram of the Probing EI3 Extender Board is shown in Figure 2-1.

Figure 2-1. Probing EI3 Extender Board Block Diagram

<!-- image -->



## Connectors

This section describes connector functionality and provides information about mating connectors. Figure 2-2 shows the locations of all connectors on the Probing EI3 Extender Board.

Figure 2-2. Connector Locations

<!-- image -->

## Expansion Interface III (EI3) Connectors (J1-2)

Two board-to-board connector ( J1 and J2 ) provide signals from the PPI, SPI, TWI, UART, SPORT, and GPIO interfaces of the processor. The connectors are located on the top side of the board.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 120-pin, 0.6 mm | HIROSE | FX8-120S-SV(21) |
| Mating Connector | Mating Connector | Mating Connector |
| 120-pin, 0.6 mm | HIROSE | FX8-120P-SV1(91) |



## Expansion Interface III (EI3) Connectors (P1-2)

Two board-to-board connector ( P1 and P2 ) provide signals from the PPI, SPI, TWI, UART, SPORT, and GPIO interfaces of the processor. The connectors are located on the bottom side of the board and used when stacking another.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 120-pin, 0.6 mm | HIROSE | FX8-120P-SV1(91) |
| Mating Connector | Mating Connector | Mating Connector |
| 120-pin, 0.6 mm | HIROSE | FX8-120S-SV(21) |

## Probing Connectors (P3-P6)

The probing connectors ( P3-P6 ) are 30  2 IDC connectors which are used for probing any of the signals on the Expansion Interface III connectors.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| HDMI | FCI | 10029449-002TLF |
| Mating Cable | Mating Cable | Mating Cable |
| HDMI cable | MEDIABRIDGE | 91-02X-06B |



## Probing EI3 Extender Board Hardware Reference

## Power Connector (J3)

Under normal circumstances, the power connector is not needed and is not populated on the board.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 2.5 mm power jack | CUI | PJ-036BH-SMT |
| Mating Cable | Mating Cable | Mating Cable |
| 5.0VDC@3.6A power supply | GLOBETEK | GS-1750(R) |

## LEDs

This section describes the on-board LEDs.

## Power LED (LED1)

When LED1 is lit solid (green), it indicates that power is being supplied to the board properly.



## LEDs



## A PROBING EI3 EXTENDER BOARD BILL OF MATERIALS

The bill of materials corresponds to 'Probing EI3 Extender Board Schematic' on page B-1.

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 1 | EI3_PROBING_ADAPTER 24LC32AF U1 | U1 | MICROCHIP | 24LC32AF-I/ST |
| 2 | 2 | 0.6MM 120PIN HIROSE_FX8-120P-SV1(91) | P1,P2 | HIROSE | FX8-120P-SV1(91) |
| 3 | 2 | .6MM 120PIN HIROSE_FX8-120S-SV(21) | J1,J2 | HIROSE | FX8-120S-SV(21) |
| 4 | 4 | IDC 30X2 IDC30X2 | P3-P6 | FCI | 77313-101-60LF |
| 5 | 1 | 0.1UF 10V 10% 0402 | C1 | AVX | 0402ZD104KAT2A |
| 6 | 4 | 0 1/16W 5% 0402 | R2,R5-R7 | PANASONIC | ERJ-2GE0R00X |
| 7 | 1 | 1K 1/10W 5% 0603 | R3 | DIGI-KEY | 311-1.0KGRTR-ND |
| 8 | 1 | GREEN LED001 | LED1 | PANASONIC | LN1361CTR |
| 9 | 1 | 200MA BAT54 SOT23D | D1 | MOUSER | 512-BAT54 |
| 10 | 3 | 100K 1/16W 5% 0402 | R1,R4,R8 | DIGI-KEY | 541-100KJTR-ND |





1

2

3

4

A

A

B

C

## EI3 Probing Adapter

B

C

D

<!-- image -->

D

1

2

3

4

1

2

3

4

J1-94

J1-95

J1-101

J1-102

J1-103

J1-105

J1-106

J1-107

J1-108

J1-12

J1-111

J1-112

J1-113

J1-114

J1-99

J1-87

J1-89

J1-29

J1-88

J1-32

J1-35

J1-82

J1-83

J1-33

J1-39

J1-37

J1-61

TWI0\_A0

SCL0

SDA0

J1-43

J1-44

J1-45

J1-47

J1-48

J1-49

J1-59

J1-65

J1-60

J1-71

VIN

PS\_IN

J1-2

J1-22

J1-25

J1-53

J1-55

J1-67

J1-70

J1-97

J1-119

94

95

101

102

103

105

106

107

108

12

111

112

113

114

99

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

61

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

22

25

53

55

67

70

97

119

J1

PPI0\_CLK

PPI0\_FS2

PPI0\_D0

PPI0\_D2

PPI0\_D4

PPI0\_D6

PPI0\_D8

PPI0\_D10

PPI0\_D12

PPI0\_D14

PPI0\_D16

PPI0\_D18

PPI0\_D20

PPI0\_D22

PPI0\_INT

SPORT0\_CLK

SPORT0\_FS

SPORT0\_TDV

SPORT0\_D0

SPORT0\_D1

SPORT\_INT

SPI0\_CLK

SPI0\_MISO

SPI0\_D2

SPI0\_SEL1/SPI0\_SS*

SPI0\_SEL\_B

EXT\_BOOT

TWI0\_A0*

SCL0*

SDA0*

GPIO0

GPIO2

GPIO4

GPIO6

TMR\_A

TMR\_C

UART0\_RX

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

HIROSE\_FX8-120S-SV(21)

A

A

PPI\_FS1

PPI0\_FS3

PPI0\_D1

PPI0\_D3

PPI0\_D5

PPI0\_D7

PPI0\_D9

PPI0\_D11

PPI0\_D13

PPI0\_D15

PPI0\_D17

PPI0\_D19

PPI0\_D21

PPI0\_D23

SPORT1\_CLK

SPORT1\_FS

SPORT1\_TDV

SPORT1\_D0

SPORT1\_D1

27

26

20

19

18

16

15

14

13

110

10

9

8

7

92

90

30

91

31

SPI0\_RDY

50

84

SPI0\_MOSI

SPI0\_D3

34

SPI0\_SEL\_A

85

SPI0\_SEL\_C 38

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

73

TMR\_D*

UART0\_TX

SLEEP*

RESET\_OUT*

72

62

64

57

USB\_VCC

5

116

VIO

GND2

4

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

21

24

51

54

66

68

96

100

J1-27

J1-26

J1-20

J1-19

J1-18

J1-16

J1-15

J1-14

J1-13

J1-110

J1-10

J1-9

J1-8

J1-7

J1-92

J1-90

J1-30

J1-91

J1-31

J1-50

J1-84

J1-34

J1-85

J1-38

J1-42

J1-41

J1-78

J1-77

J1-76

J1-74

J1-73

J1-72

J1-62

J1-64

J1-57

USB\_VCC

VIO

J1-21

J1-24

J1-51

J1-54

J1-66

J1-68

J1-96

J1-100

J2-8

J2-10

J2-21

J2-22

J2-26

J2-29

J2-31

J2-33

J2-35

J2-38

J2-41

J2-43

J2-45

J2-95

J2-97

J2-101

J2-102

J2-103

J2-105

J2-106

J2-107

J2-108

J2-110

J2-47

J2-49

J2-51

J2-54

J2-57

J2-56

J2-73

J2-64

J2-66

J2-68

J2-72

VIN

PS\_IN

J2-2

J2-61

J2-74

J2-77

J2-79

J2-82

J2-84

J2-87

J2-89

J2-91

J2-100

J2-112

J2-114

J2

8

ASYNC\_AMS0

10

ASYNC\_AMS3

21

ASYNC\_ARDY

22

ASYNC\_BR

26

ASYNC\_A4

29

ASYNC\_A6

31

ASYNC\_A8

33

ASYNC\_A10

35

ASYNC\_A12

38 ASYNC\_A14

41

ASYNC\_A16

43

ASYNC\_A18

45

ASYNC\_A20

95

ASYNC\_A22

97

ASYNC\_A24

101

ASYNC\_D16

102

ASYNC\_D18

103

ASYNC\_D120

105

ASYNC\_D22

106

ASYNC\_D24

107

ASYNC\_D26

108

ASYNC\_D28

110

ASYNC\_D31

47

PWM0\_AH

49

PWM0\_BH

51

PWM0\_CH

54

PWM0\_DH

57

PWM0\_TRIP0

56

PWM0\_SYNC

73

ACM0\_CLK

64

ACM0\_A0

66

ACM0\_A2

68

ACM0\_A4

72

ACM0\_T1

1

VIN

120

PS\_IN

3

GND1

6

GND3

17

GND5

28

GND7

40

GND9

52

GND11

63

GND13

75

GND15

86

GND17

98

GND19

109

GND21

117

GND23

2

RSVD1

61

RSVD3

74

RSVD5

77

RSVD7

79

RSVD9

82

RSVD11

84

RSVD13

87

RSVD15

89

RSVD17

91

RSVD19

100

RSVD21

112

RSVD23

114

RSVD25

HIROSE\_FX8-120S-SV(21)

B

B

ASYNC\_AMS2

ASYNC\_AOE

ASYNC\_BGH

ASYNC\_BG

ASYNC\_A5

ASYNC\_A7

ASYNC\_A9

ASYNC\_A11

ASYNC\_A13

ASYNC\_A15

ASYNC\_A17

ASYNC\_A19

ASYNC\_A21

ASYNC\_A23

9

7

25

24

27

30

32

34

37

39

42

44

94

96

ASYNC\_A25

99

20

ASYNC\_D17

19

ASYNC\_D19

18

ASYNC\_D21

16

ASYNC\_D23

15

ASYNC\_D25

14

ASYNC\_D27

13

ASYNC\_D29

12

ASYNC\_D30

48

PWM0\_AL

50

PWM0\_BL

53

PWM0\_CL

55

PWM0\_DL

59

PWM0\_TRIP1

70

ACM0\_FS

65

ACM0\_A1

67

ACM0\_A3

71

ACM0\_T0

5

USB\_VCC

116

VIO

4

GND2

11

GND4

23

GND6

36

GND8

46

GND10

58

GND12

69

GND14

GND16

81

93

GND18

104

GND20

115

GND22

118

GND24

RSVD2

RSVD4

RSVD6

60

62

76

RSVD8

78

80

RSVD10

83

RSVD12

85

RSVD14

88

RSVD16

90

RSVD18

92

RSVD20

111

RSVD22

113

RSVD24

119

RSVD26

J2-9

J2-7

J2-25

J2-24

J2-27

J2-30

J2-32

J2-34

J2-37

J2-39

J2-42

J2-44

J2-94

J2-96

J2-99

J2-20

J2-19

J2-18

J2-16

J2-15

J2-14

J2-13

J2-12

J2-48

J2-50

J2-53

J2-55

J2-59

J2-70

J2-65

J2-67

J2-71

USB\_VCC

VIO

J2-60

J2-62

J2-76

J2-78

J2-80

J2-83

J2-85

J2-88

J2-90

J2-92

J2-111

J2-113

J2-119

J1-94

J1-95

J1-101

J1-102

J1-103

J1-105

J1-106

J1-107

J1-108

J1-12

J1-111

J1-112

J1-113

J1-114

J1-99

J1-87

J1-89

J1-29

J1-88

J1-32

J1-35

J1-82

J1-83

J1-33

J1-39

J1-37

J1-61

TWI0\_A0

SCL0

SDA0

J1-43

J1-44

J1-45

J1-47

J1-48

J1-49

J1-59

J1-65

J1-60

J1-71

VIN

PS\_IN

J1-2

J1-22

J1-25

J1-53

J1-55

J1-67

J1-70

J1-97

J1-119

P1

94

PPI0\_CLK

95

PPI0\_FS2

101

PPI0\_D0

102

PPI0\_D2

103

PPI0\_D4

105

PPI0\_D6

106

PPI0\_D8

107

PPI0\_D10

108

PPI0\_D12

12

PPI0\_D14

111

PPI0\_D16

112

PPI0\_D18

113

PPI0\_D20

114

PPI0\_D22

99

PPI0\_INT

87

SPORT0\_CLK

89

SPORT0\_FS

29

SPORT0\_TDV

88

SPORT0\_D0

32

SPORT0\_D1

35

SPORT\_INT

82

SPI0\_CLK

83

SPI0\_MISO

33

SPI0\_D2

39

SPI0\_SEL1/SPI0\_SS*

37

SPI0\_SEL\_B

61

EXT\_BOOT

56

TWI0\_A0*

79

SCL0*

80

SDA0*

43

GPIO0

44

GPIO2

45

GPIO4

47

GPIO6

48

TMR\_A

49

TMR\_C

59

UART0\_RX

65

WAKE*

60

RESET\_IN*

71

CLKOUT

1

VIN

120

PS\_IN

GND

GND1

3

6

GND3

17

GND5

28

GND7

40

GND9

52

GND11

63

GND13

75

GND15

86

GND17

98

GND19

109

GND21

117

GND23

2

RSVD1

22

RSVD3

25

RSVD5

53

RSVD7

55

RSVD9

67

RSVD11

70

RSVD13

97

RSVD15

119

RSVD17

HIROSE\_FX8-120P-SV1(91)

C

C

27

PPI\_FS1

26

PPI0\_FS3

20

PPI0\_D1

19

PPI0\_D3

18

PPI0\_D5

16

PPI0\_D7

15

PPI0\_D9

14

PPI0\_D11

13

PPI0\_D13

110

PPI0\_D15

10

PPI0\_D17

9

PPI0\_D19

8

PPI0\_D21

7

PPI0\_D23

92

SPORT1\_CLK

90

SPORT1\_FS

30

SPORT1\_TDV

SPORT1\_D0

91

31

SPORT1\_D1

50

SPI0\_RDY

SPI0\_MOSI

84

34

SPI0\_D3

85

SPI0\_SEL\_A

SPI0\_SEL\_C 38

42

SCL1*

41

SDA1*

78

GPIO1

77

GPIO3

76

GPIO5

GPIO7*

74

TMR\_B

73

72

TMR\_D*

62

UART0\_TX

64

SLEEP*

57

RESET\_OUT*

5

USB\_VCC

VIO

116

4

GND2

11

GND4

23

GND6

36

GND8

46

GND10

58

GND12

69

GND14

GND16

81

93

GND18

104

GND20

115

GND22

118

GND24

21

RSVD2

24

RSVD4

51

RSVD6

54

RSVD8

66

RSVD10

68

RSVD12

96

RSVD14

100

RSVD16

J1-27

J1-26

J1-20

J1-19

J1-18

J1-16

J1-15

J1-14

J1-13

J1-110

J1-10

J1-9

J1-8

J1-7

J1-92

J1-90

J1-30

J1-91

J1-31

J1-50

J1-84

J1-34

J1-85

J1-38

J1-42

J1-41

J1-78

J1-77

J1-76

J1-74

J1-73

J1-72

J1-62

J1-64

J1-57

USB\_VCC

VIO

J1-21

J1-24

J1-51

J1-54

J1-66

J1-68

J1-96

J1-100

Title

Size

C

Date J2-8

J2-10

J2-21

J2-22

J2-26

J2-29

J2-31

J2-33

J2-35

J2-38

J2-41

J2-43

J2-45

J2-95

J2-97

J2-101

J2-102

J2-103

J2-105

J2-106

J2-107

J2-108

J2-110

J2-47

J2-49

J2-51

J2-54

J2-57

J2-56

J2-73

J2-64

J2-66

J2-68

J2-72

VIN

PS\_IN

J2-2

J2-61

J2-74

J2-77

J2-79

J2-82

J2-84

J2-87

J2-89

J2-91

J2-100

J2-112

J2-114

Board No.

8

10

21

22

26

29

31

33

P2

ASYNC\_AMS0

ASYNC\_AMS3

ASYNC\_ARDY

ASYNC\_BR

ASYNC\_A4

ASYNC\_A6

ASYNC\_A8

ASYNC\_A10

35

ASYNC\_A12

38 ASYNC\_A14

41

ASYNC\_A16

43

45

95

ASYNC\_A18

ASYNC\_A20

ASYNC\_A22

97

ASYNC\_A24

101

ASYNC\_D16

102

ASYNC\_D18

103

ASYNC\_D20

105

ASYNC\_D22

106

ASYNC\_D24

107

ASYNC\_D26

108

ASYNC\_D28

110

ASYNC\_D31

47

PWM0\_AH

49

51

54

57

56

73

64

66

68

72

PWM0\_BH

PWM0\_CH

PWM0\_DH

PWM0\_TRIP0

PWM0\_SYNC

ACM0\_CLK

ACM0\_A0

ACM0\_A2

ACM0\_A4

ACM0\_T1

1

VIN

120

PS\_IN

3

GND1

6

17

28

40

52

63

75

86

GND3

GND5

GND7

GND9

GND11

GND13

GND15

GND17

98

GND19

109

GND21

117

GND23

2

61

74

77

79

82

84

87

89

RSVD1

RSVD3

RSVD5

RSVD7

RSVD9

RSVD11

RSVD13

RSVD15

RSVD17

91

RSVD19

100

RSVD21

112

RSVD23

114

RSVD25

D

9

ASYNC\_AMS2

7

ASYNC\_AOE

25

ASYNC\_BGH

24

ASYNC\_BG

27

ASYNC\_A5

30

ASYNC\_A7

32

ASYNC\_A9

34

ASYNC\_A11

37

ASYNC\_A13

39

ASYNC\_A15

42

ASYNC\_A17

44

ASYNC\_A19

94

ASYNC\_A21

96

ASYNC\_A23

99

ASYNC\_A25

20

ASYNC\_D17

19

ASYNC\_D19

18

ASYNC\_D21

16

ASYNC\_D23

15

ASYNC\_D25

14

ASYNC\_D27

13

ASYNC\_D29

12

ASYNC\_D30

48

PWM0\_AL

50

PWM0\_BL

53

PWM0\_CL

55

PWM0\_DL

59

PWM0\_TRIP1

ACM0\_FS

70

65

ACM0\_A1

67

ACM0\_A3

71

ACM0\_T0

5

USB\_VCC

VIO

116

4

GND2

11

GND4

23

GND6

36

GND8

46

GND10

58

GND12

69

GND14

GND16

81

93

GND18

104

GND20

115

GND22

118

GND24

60

RSVD2

62

RSVD4

76

RSVD6

78

RSVD8

80

RSVD10

83

RSVD12

85

RSVD14

88

RSVD16

90

RSVD18

92

RSVD20

111

RSVD22

113

RSVD24

119

RSVD26

HIROSE\_FX8-120P-SV1(91)

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

EI3 Probing Adapter

EI3 Connectors

A0243-2010

D

07/27/2010

Sheet J2-9

J2-7

J2-25

J2-24

J2-27

J2-30

J2-32

J2-34

J2-37

J2-39

J2-42

J2-44

J2-94

J2-96

J2-99

J2-20

J2-19

J2-18

J2-16

J2-15

J2-14

J2-13

J2-12

J2-48

J2-50

J2-53

J2-55

J2-59

J2-70

J2-65

J2-67

J2-71

USB\_VCC

VIO

J2-60

J2-62

J2-76

J2-78

J2-80

J2-83

J2-85

J2-88

J2-90

J2-92

J2-111

J2-113

J2-119

2

of Rev

0.1

2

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

<!-- image -->

C

<!-- image -->

<!-- image -->

D

20 Cotton Road

Nashua, NH 03063

PH: 1-800-ANALOGD

| Probing Connectors EI3 Probing Adapter Title | Probing Connectors EI3 Probing Adapter Title | Probing Connectors EI3 Probing Adapter Title | Probing Connectors EI3 Probing Adapter Title |
| - | - | - | - |
| C Size | Board No. |  | 0.1 Rev |
| Date | 07/27/2010 | Sheet | 3 of |

D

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

<!-- image -->

<!-- image -->

D

20 Cotton Road

Nashua, NH 03063

PH: 1-800-ANALOGD

| Flash and Power EI3 Probing Adapter Title | Flash and Power EI3 Probing Adapter Title | Flash and Power EI3 Probing Adapter Title | Flash and Power EI3 Probing Adapter Title |
| - | - | - | - |
| C Size | Board No. |  | 0.1 Rev |
| Date | 07/27/2010 | Sheet | 4 of |

D

1

2

3

4

I

## INDEX

| A architecture, of Probing EI3 Extender 2-2 assembled board diagram, 1-4 | E EngineerZone, xii expansion interface III connectors (J1-2), connectors (P1-2), |
| - | - |
| Board, | (EI3) 2-3 |
| B | 2-4 |
|  | overview, 1-4 |
| bill of materials, A-1 | extender board block diagram, 2-2 |
| block diagram | I |
| assembled board, 1-4 Probing EI3 Extender Board, 2-2 board design, 1-5 | IDC connectors, 2-4 installation, of this Extender Board, 1-3 |
| board schematic (Probing EI3 Extender Board), B-1 C | L LEDs, 2-5 LED1 (power), 2-5 |
| diagram of locations, 2-3 IDC, 2-4 J1-2 (EI3), 2-3 | O operating systems, supported, 1-2 |
| J3 (power), 2-5 | P package contents, 1-2 power |
| P1-2 (EI3), 2-4 |  |
| P1 (power), 1-5 P3-P6 (probing), 2-4 |  |
| contents, of this Extender Board package, | connector (J3), 2-5 connector (P1), 1-5 LED (LED1), 2-5 |
|  | probing connector), |
|  | 2-4 product overview, vii |
| 1-2 |  |

## Index

| R related documents, xiii |
| - |
| S schematic, of Probing EI3 Extender Board, B-1 supported operating systems, 1-2 supported products, xi system architecture, 2-2 system requirements, 1-3 |
| T technical support, x |