<!-- lastmod 2025-09-05 -->
## Analog 120-Pin Probing Board Manual

an EZ-Extender ® product

Revision 1.0, September 2013

Part Number 82-000388-01

<!-- image -->

## Copyright Information

©2013 Analog Devices, Inc., ALL RIGHTS RESERVED. This document may not be reproduced in any form without prior, express written consent from Analog Devices, Inc.

Printed in the USA.

## Disclaimer

Analog Devices, Inc. reserves the right to change this product without prior notice. Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use; nor for any infringement of patents or other rights of third parties which may result from its use. No license is granted by implication or otherwise under the patent rights of Analog Devices, Inc.

## Trademark and Service Mark Notice

The Analog Devices logo, EngineerZone, EZ-Extender, and EZ-KIT Lite are registered trademarks of Analog Devices, Inc.

All other brand and product names are trademarks or service marks of their respective owners.

## Regulatory Compliance

The Analog 120-Pin Probing Board is designed to be used solely in a laboratory environment. The board is not intended for use as a consumer end product or as a portion of a consumer end product. The board is an open system design which does not include a shielded enclosure and therefore may cause interference to other electrical devices in close proximity. This board should not be used in or near any medical equipment or RF devices.

The Analog 120-Pin Probing Board is in the process of being certified to comply with the essential requirements of the European EMC directive 2004/108/EC and therefore carries the ' CE ' mark.

The probing board contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused probing boards in the protective shipping package.

<!-- image -->

## CONTENTS

## PREFACE

| Product Overview .......................................................................... | vii |
| - | - |
| Purpose of This Manual ................................................................ | viii |
| Intended Audience ........................................................................ | viii |
| Manual Contents ............................................................................ | ix |
| What's New in This Manual ............................................................ | ix |
| Technical Support ............................................................................ | x |
| Supported Products .......................................................................... | x |
| Product Information ....................................................................... | xi |
| Analog Devices Web Site ........................................................... | xi |
| EngineerZone ........................................................................... | xii |
| Notation Conventions .................................................................... | xii |

## Contents

| USING ANALOG 120-PIN PROBING BOARD |  |
| - | - |
| Package Contents ......................................................................... | 1-1 |
| Analog 120-Pin Probing Board Installation ................................... | 1-2 |
| Expansion Interface ...................................................................... | 1-3 |
| Reference Design Information ....................................................... | 1-4 |
| ANALOG 120-PIN PROBING BOARD HARDWARE REFERENCE |  |
| System Architecture ...................................................................... | 2-1 |
| Connectors ................................................................................... | 2-2 |
| Connector (J1) ....................................................................... | 2-3 |
| Connector (P1) ....................................................................... | 2-3 |
| Connector (P2-P5) ................................................................. | 2-3 |
| Connector (P7-P14) ............................................................... | 2-3 |
| ANALOG 120-PIN PROBING BOARD BILL OF MATERIALS |  |
| ANALOG 120-PIN PROBING BOARD SCHEMATIC |  |
| INDEX |  |

## PREFACE

Thank you for purchasing the Analog 120-Pin Probing Board, Analog Devices, Inc. probing board for the ADSP-CM40x family of mixed-signal control processors.

The ADSP-CM408F mixed-signal control processor is based on the ARM ®  Cortex ® -M4 processor core and is designed for motor control and industrial applications. The probing board is shipped with all of the necessary hardware-you can start the evaluation immediately.

## Product Overview

The Analog 120-Pin Probing Board is a separately sold extender board that plugs onto the ADSP-CM403F and ADSP-CM408F EZ-KIT Lite ® evaluation systems. The extender board aids the design and prototyping phases of processor-targeted applications.

The board extends the capabilities of the evaluation system by providing a point for probing any signal of the 120-pin asynchronous bus and PWM expansion interface connectors.

The board features:

- Two 120-pin connectors
- Samtec QSH-060-01-F-D-A
- Samtec QTH-060-01-F-D-A

- Four probing headers
- Samtec TSW-115-07-L-D
- Eight GND headers
- FCI 90726-402HLF

For information about the hardware components of the product, refer to Analog 120-Pin Probing Board Bill Of Materials.

## Purpose of This Manual

The Analog 120-Pin Probing Board Manual provides instructions for installing the product hardware (board). A schematic and a bill of materials are provided for reference.

## Intended Audience

The primary audience for this manual is a programmer who is familiar with an ARM Cortex-M4-based core.

The ADSP-CM40x family of mixed-signal control processors is based on the ARM Cortex-M4 processor core with floating-point unit and integrated SRAM memory, flash memory, accelerators, and peripherals.

The applicable documentation for programming the ARM Cortex-M4 processor core includes:

- Cortex-M4 Devices Generic User Guide
- CoreSight ETM-M4 Technical Reference Manual
- Cortex-M4 Technical Reference Manual

For additional information on this Analog Devices processor, see the ADSP-CM40x Mixed-Signal Control Processor Hardware Reference . This document describes the ARM Cortex-M4 processor core and memory architecture used on the ADSP-CM40x processor, but does not provide detailed programming information for the ARM core.

For more information about programming the ARM core, visit the ARM Information Center:

http://infocenter.arm.com/help/

## Manual Contents

The manual consists of:

- Chapter 1, Using Analog 120-Pin Probing Board Describes the product functionality.
- Chapter 2, Analog 120-Pin Probing Board Hardware Reference Provides information about the board's hardware components.
- Appendix A, Analog 120-Pin Probing Board Bill Of Materials Lists the hardware components used to manufacture the board.
- Appendix B, Analog 120-Pin Probing Board Schematic Lists the resources for board-level debugging.

## What's New in This Manual

This is the first edition (Revision 1.0) of the Analog 120-Pin Probing Board Manual .

## Technical Support

You can reach Analog Devices processors and DSP technical support in the following ways:

- Post your questions in the processors and DSP support community at EngineerZone ® : http://ez.analog.com/community/dsp
- Submit your questions to technical support directly at: http://www.analog.com/support
- E-mail your questions about processors and processor applications to: processor.support@analog.com or processor.china@analog.com (Greater China support)
- In the USA only , call 1-800-ANALOGD (1-800-262-5643)
- Contact your Analog Devices sales office or authorized distributor. Locate one at:

www.analog.com/adi-sales

- Send questions by mail to: Processors and DSP Technical Support Analog Devices, Inc. Three Technology Way P.O. Box 9106 Norwood, MA 02062-9106 USA

## Supported Products

This board supports Analog Devices ADSP-CM403F and ADSP-CM408F EZ-KIT Lites.

## Product Information

Product information can be obtained from the Analog Devices Web site and the online help system.

## Analog Devices Web Site

The Analog Devices Web site, www.analog.com , provides information about a broad range of products-analog integrated circuits, amplifiers, converters, and digital signal processors.

To access a complete technical library for each processor family, go to http://www.analog.com/processors/technical\_library . The manuals selection opens a list of current manuals related to the product as well as a link to the previous revisions of the manuals. When locating your manual title, note a possible errata check mark next to the title that leads to the current correction report against the manual.

Also note, myAnalog.com is a free feature of the Analog Devices Web site that allows customization of a Web page to display only the latest information about products you are interested in. You can choose to receive weekly e-mail notifications containing updates to the Web pages that meet your interests, including documentation errata against all manuals. myAnalog.com provides access to books, application notes, data sheets, code examples, and more.

Visit myAnalog.com (found on the Analog Devices home page) to sign up. If you are a registered user, just log on. Your user name is your e-mail address.

## EngineerZone

EngineerZone is a technical support forum from Analog Devices. It allows you direct access to ADI technical support engineers. You can search FAQs and technical information to get quick answers to your embedded processing and DSP design questions.

Use EngineerZone to connect with other DSP developers who face similar design challenges. You can also use this open forum to share knowledge and collaborate with the ADI support team and your peers. Visit http://ez.analog.com to sign up.

## Notation Conventions

Text conventions used in this manual are identified and described as follows.

| Example | Description |
| - | - |
| File > Close | Titles in reference sections indicate the location of an item within the CCES environment's menu system (for example, the Close command appears on the File menu). |
| {this &#124; that} | Alternative required items in syntax descriptions appear within curly brackets and separated by vertical bars; read the example as this or that . One or the other is required. |
| [this &#124; that] | Optional items in syntax descriptions appear within brackets and sepa- rated by vertical bars; read the example as an optional this or that . |
| [this,…] | Optional item lists in syntax descriptions appear within brackets delim- ited by commas and terminated with an ellipse; read the example as an optional comma-separated list of this . |
| . SECTION | Commands, directives, keywords, and feature names are in text with letter gothic font. |
| filename | Non-keyword placeholders appear in text with italic style format. |

<!-- image -->

<!-- image -->

<!-- image -->

| Example | Description |
| - | - |
| Note: For correct operation, ... A Note provides supplementary information on a related topic. In the online version of this book, the word Note appears instead of this symbol. |  |
| Caution: Incorrect device operation may result if ... Caution: Device damage may result if ... A Caution identifies conditions or inappropriate usage of the product that could lead to undesirable results or product damage. In the online version of this book, the word Caution appears instead of this symbol. |  |
| A Warning identifies conditions or inappropriate usage that could lead to conditions that are potentially devices users. In the online version of this book, the  | Warning: Injury to device users may result if ... of the product hazardous for the word Warning appears instead of this symbol. |

## Notation Conventions

## 1 USING ANALOG 120-PIN PROBING BOARD

This chapter provides information about using the Analog 120-Pin Probing Board.

The following topics are covered.

- Package Contents
- Analog 120-Pin Probing Board Installation
- Expansion Interface
- Reference Design Information

For detailed information on how to program the ADSP-CM40x processors, refer to the documents listed in the Preface.

For detailed information about the specific evaluation system, refer to the ADSP-CM403F EZ-KIT Lite Evaluation System Manual or the ADSP-CM408F EZ-KIT Lite Evaluation System Manual .

## Package Contents

Your Analog 120-Pin Probing Board package contains the following items:

- Analog 120-Pin Probing Board
- Hardware for securing the extender board onto the EK-KIT Lite

Contact the vendor where you purchased your EZ-KIT Lite or contact Analog Devices, Inc. if any item is missing.

## Analog 120-Pin Probing Board Installation

Follow these instructions to ensure correct operation of the product hardware.

1. Attach the extender board to the EZ-KIT Lite.

The P1 connector on the extender board can be connected to the corresponding 120-pin connector on the EZ-KIT Lite.

2. Use the provided hardware to secure the extender to the EZ-KIT Lite.

<!-- image -->

Figure 1-1. Mechanical Mating Details

<!-- image -->



This image shows the PWM 180-Pin Probing Board, but this is the same attachment setup for the Analog 120-Pin Probing Board.

## Expansion Interface

The expansion interface allows a custom-designed daughter board to be tested across various hardware platforms that have the same expansion interface.

The expansion interface implemented on the ADSP-CM40x EZ-KIT Lites consists of two 180-pin connectors. The connectors contain a majority of the processor's signals. There is also a 120-pin connector for Analog signals. The Analog 120-Pin Probing Board should not be connected to the 180-pin connectors.

<!-- image -->



Analog Devices does not support and is not responsible for the effects of additional circuitry.

## Reference Design Information

A reference design info package is available for download on the Analog Devices Web site. The package provides information on the design, layout, fabrication, and assembly of the probing board.

The information can be found at:

http://www.analog.com/MCEI1-AnalogProbingBoard

## 2 ANALOG 120-PIN PROBING BOARD HARDWARE REFERENCE

This chapter describes the hardware design of the Analog 120-Pin Probing Board.

The following topics are covered.

Describes the board's configuration and explains how the board

- System Architecture components interface with the processor.
- Connectors Shows the locations and provides part numbers for the on-board connectors. In addition, the manufacturer and part number information is provided for the mating parts.

## System Architecture

The Analog 120-Pin Probing Board allows all signals to be probed. Silkscreen on the board corresponds with the pin number of the QTH-060-01-F-D-A ( P1 ) connector. These numbers also match one-to-one with the QSH-060-01-F-D-A ( Jx ) connector located on the attached EZ-KIT Lite.

It is also possible to connect the Analog 120-Pin Probing Board in between the EZ-KIT Lite and an extender card with additional circuitry. To do this, connect P1 of the extender card to the EZ-KIT Lite and attach the extender card to J1 of the Analog 120-Pin Probing Board.

## Connectors

This section describes connector functionality and provides information about mating connectors. The connector locations are shown in Figure 2-1.

Figure 2-1. Connector Locations

<!-- image -->

## Analog 120-Pin Probing Board Hardware Reference

## Connector (J1)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 120-pin high speed socket | SAMTEC | QSH-060-01-F-D-A |
|  | Mating Connector |  |
| 120-pin high speed header | SAMTEC | QTH-060-01-F-D-A |

## Connector (P1)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 120-pin high speed header | SAMTEC | QTH-060-01-F-D-A |
|  | Mating Connector |  |
| 120-pin high speed socket | SAMTEC | QSH-060-01-F-D-A |

## Connector (P2-P5)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| IDC 15x2 0.1' | SAMTEC | TSW-115-07-L-D |
| Mating Connector | Mating Connector | Mating Connector |
| 0.1' female connector with wire or oscilloscope probe | 0.1' female connector with wire or oscilloscope probe | 0.1' female connector with wire or oscilloscope probe |

## Connector (P7-P14)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| IDC 2x1 0.1' | FCI | 90726-402HLF |
| Mating | Connector |  |
| 0.1' oscilloscope probe GND |  |  |

## Connectors

## A ANALOG 120-PIN PROBING BOARD BILL OF MATERIALS

The bill of materials corresponds to Analog 120-Pin Probing Board Schematic.

| Ref. | Qty | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 8 | IDC 2X1 IDC2X1 | P7-P14 | FCI | 90726-402HLF |
| 2 | 1 | 0.5MM 120PIN SAMTEC_ QSH-060-F-D-A | J1 | SAMTEC | QSH-060-01-F-D-A |
| 3 | 1 | 0.5MM 120PIN SAMTEC_ QTH-060-F-D-A | P1 | SAMTEC | QTH-060-01-F-D-A |
| 4 | 4 | IDC 15X2 SAMTEC_ TSW-115-07-L-D | P2-P5 | SAMTEC | TSW-115-07-L-D |

1

2

3

4

A

A

B

D

C

## ANALOG 120-PIN PROBING BOARD

<!-- image -->

D

B

C

1

2

3

4

1

2

3

4

PIN\_2

PIN\_6

PIN\_10

PIN\_14

PIN\_18

PIN\_22

PIN\_26

PIN\_30

PIN\_34

PIN\_38

PIN\_42

PIN\_46

PIN\_50

PIN\_54

PIN\_58

PIN\_60

PIN\_62

PIN\_64

PIN\_66

PIN\_68

PIN\_70

PIN\_72

PIN\_74

PIN\_76

PIN\_78

PIN\_80

PIN\_82

PIN\_84

PIN\_86

PIN\_88

PIN\_90

PIN\_92

PIN\_94

PIN\_96

PIN\_98

PIN\_100

PIN\_102

PIN\_104

PIN\_106

PIN\_108

PIN\_110

PIN\_112

PIN\_114

PIN\_116

PIN\_118

PIN\_120

AGND

2

4

6

8

10

12

14

16

18

20

22

24

26

28

30

32

34

36

38

40

42

44

46

48

50

52

54

56

58

60

125

126

127

128

62

64

66

68

70

72

74

76

78

80

82

84

86

88

90

92

94

96

98

100

102

104

106

108

110

112

114

116

118

120

P1

A

121

122

123

124

125

126

127

128

SAMTEC\_QTH-060-F-D-A

A

1

3

5

7

9

11

13

15

17

19

21

23

25

27

29

31

33

35

37

39

41

43

45

47

49

51

53

55

57

59

121

122

123

124

61

63

65

67

69

71

73

75

77

79

81

83

85

87

89

91

93

95

97

99

101

103

105

107

109

111

113

115

117

119

AGND

PIN\_1

PIN\_5

PIN\_9

PIN\_13

PIN\_17

PIN\_21

PIN\_25

PIN\_29

PIN\_33

PIN\_37

PIN\_41

PIN\_45

PIN\_49

PIN\_53

PIN\_57

PIN\_59

PIN\_61

PIN\_63

PIN\_65

PIN\_67

PIN\_69

PIN\_71

PIN\_73

PIN\_75

PIN\_77

PIN\_79

PIN\_81

PIN\_83

PIN\_85

PIN\_87

PIN\_89

PIN\_91

PIN\_93

PIN\_95

PIN\_97

PIN\_99

PIN\_101

PIN\_103

PIN\_105

PIN\_107

PIN\_109

PIN\_111

PIN\_113

PIN\_115

PIN\_117

PIN\_119

PIN\_1

PIN\_5

PIN\_9

PIN\_13

PIN\_17

PIN\_21

PIN\_25

PIN\_29

PIN\_61

PIN\_63

PIN\_65

PIN\_67

PIN\_69

PIN\_71

PIN\_73

PIN\_75

PIN\_77

PIN\_79

PIN\_81

PIN\_83

PIN\_85

PIN\_87

PIN\_89

B

AGND

B

P2

1

3

5

7

9

11

13

15

17

19

21

23

25

27

2

4

6

8

10

12

14

16

18

20

22

24

26

28

29

30

SAMTEC\_TSW-115-07-L-D

AGND

P4

1

3

5

7

9

11

13

15

17

19

21

23

25

27

2

4

6

8

10

12

14

16

18

20

22

24

26

28

PIN\_62

PIN\_64

PIN\_66

PIN\_68

PIN\_70

PIN\_72

PIN\_74

PIN\_76

PIN\_78

PIN\_80

PIN\_82

PIN\_84

PIN\_86

PIN\_88

29

30

PIN\_90

SAMTEC\_TSW-115-07-L-D

PIN\_2

PIN\_6

PIN\_10

PIN\_14

PIN\_18

PIN\_22

PIN\_26

PIN\_30

AGND

P11

1

2

IDC2X1

P12

1

2

IDC2X1

R1

0

0805

DNP

AGND

1

2

IDC2X1

P8

1

2

IDC2X1

P7

1

2

IDC2X1

P14

1

2

IDC2X1

P13

1

2

IDC2X1

P10

1

2

IDC2X1

PIN\_33

PIN\_37

PIN\_41

PIN\_45

PIN\_49

PIN\_53

PIN\_57

PIN\_59

PIN\_91

PIN\_93

PIN\_95

PIN\_97

PIN\_99

PIN\_101

PIN\_103

PIN\_105

PIN\_107

PIN\_109

PIN\_111

PIN\_113

PIN\_115

PIN\_117

PIN\_119

P9

AGND

1

3

5

7

9

11

13

15

17

19

21

23

25

27

29

1

3

5

7

9

11

13

15

17

19

21

23

25

27

29

P3

2

4

6

8

10

12

14

16

18

20

22

24

26

28

30

SAMTEC\_TSW-115-07-L-D

AGND

P5

2

4

6

8

10

12

14

16

18

20

22

24

26

28

PIN\_92

PIN\_94

PIN\_96

PIN\_98

PIN\_100

PIN\_102

PIN\_104

PIN\_106

PIN\_108

PIN\_110

PIN\_112

PIN\_114

PIN\_116

PIN\_118

30

PIN\_120

SAMTEC\_TSW-115-07-L-D

C

PIN\_34

PIN\_38

PIN\_42

PIN\_46

PIN\_50

PIN\_54

PIN\_58

PIN\_60

C

Title

Size

C

Date PIN\_1

PIN\_5

PIN\_9

PIN\_13

PIN\_17

PIN\_21

PIN\_25

PIN\_29

PIN\_33

PIN\_37

PIN\_41

PIN\_45

PIN\_49

PIN\_53

PIN\_57

PIN\_59

PIN\_61

PIN\_63

PIN\_65

PIN\_67

PIN\_69

PIN\_71

PIN\_73

PIN\_75

PIN\_77

PIN\_79

PIN\_81

PIN\_83

PIN\_85

PIN\_87

PIN\_89

PIN\_91

PIN\_93

PIN\_95

PIN\_97

PIN\_99

PIN\_101

PIN\_103

PIN\_105

PIN\_107

PIN\_109

PIN\_111

PIN\_113

PIN\_115

PIN\_117

PIN\_119

1

3

5

7

9

11

13

15

17

19

21

23

25

27

29

31

33

35

37

39

41

43

45

47

49

51

53

55

57

59

121

122

123

124

61

63

65

67

69

71

73

75

77

79

81

83

85

87

89

91

93

95

97

99

101

103

105

107

109

111

113

115

117

119

J1

01/23/2013

121

122

123

124

125

126

127

128

2

4

6

8

10

12

14

16

18

20

22

24

26

28

30

32

34

36

38

40

42

44

46

48

50

52

54

56

58

60

125

126

127

128

62

64

66

68

70

72

74

76

78

80

82

84

86

88

90

92

94

96

98

100

102

104

106

108

110

112

114

116

118

120

SAMTEC\_QSH-060-F-D-A

AGND

ANALOG

AGND

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ANALOG 120-PIN PROBING BOARD

Connectors

Board No.

A0388-2012

D

D

PIN\_2

PIN\_6

PIN\_10

PIN\_14

PIN\_18

PIN\_22

PIN\_26

PIN\_30

PIN\_34

PIN\_38

PIN\_42

PIN\_46

PIN\_50

PIN\_54

PIN\_58

PIN\_60

PIN\_62

PIN\_64

PIN\_66

PIN\_68

PIN\_70

PIN\_72

PIN\_74

PIN\_76

PIN\_78

PIN\_80

PIN\_82

PIN\_84

PIN\_86

PIN\_88

PIN\_90

PIN\_92

PIN\_94

PIN\_96

PIN\_98

PIN\_100

PIN\_102

PIN\_104

PIN\_106

PIN\_108

PIN\_110

PIN\_112

PIN\_114

PIN\_116

PIN\_118

PIN\_120

Sheet

2

of Rev

0.2

2

1

2

3

4

I

## INDEX

| A architecture, of this probing board, 2-1 | N notation conventions, xii |
| - | - |
| B bill of materials, A-1 board installation, 1-2 mechanical mating details, 1-3 board schematic, B-1 | P P1 connector, 2-3 P2-P5 connector, 2-3 P7-P14 connector, 2-3 package contents, 1-1 product overview, vii |
| C connector (J1), 2-3 connectors, 2-2 diagram of locations, 2-2 J1, 2-3 P1, 2-3 P2-P5, 2-3 P7-P14, 2-3 contents, of this probing board package, 1-1 E EngineerZone, xii | R reference design information, 1-4 S schematic of board, B-1 |
| expansion interface, 1-3 I installation of board, 1-2 mechanical mating details, 1-3 | system architecture, of this probing board, 2-1 |
|  | T |
|  | technical support, |
|  | x |

## Index