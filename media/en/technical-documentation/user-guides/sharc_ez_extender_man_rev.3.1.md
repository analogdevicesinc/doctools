<!-- lastmod 2025-09-05 -->
Analog Devices, Inc. One Technology Way Norwood, Mass. 02062-9106

## SHARC ®  EZ-Extender ® Manual

Revision 3.1, August 2012

Part Number 82-000805-01

<!-- image -->

## Copyright Information

© 2012 Analog Devices, Inc., ALL RIGHTS RESERVED. This document may not be reproduced in any form without prior, express written consent from Analog Devices, Inc.

Printed in the USA.

## Disclaimer

Analog Devices, Inc. reserves the right to change this product without prior notice. Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use; nor for any infringement of patents or other rights of third parties which may result from its use. No license is granted by implication or otherwise under the patent rights of Analog Devices, Inc.

## Trademark and Service Mark Notice

The Analog Devices logo, CrossCore, EngineerZone, EZ-Extender, EZ-KIT Lite, SHARC, and VisualDSP++ are registered trademarks of Analog Devices, Inc.

All other brand and product names are trademarks or service marks of their respective owners.

## Regulatory Compliance

The SHARC EZ-Extender is designed to be used solely in a laboratory environment. The board is not intended for use as a consumer end product or as a portion of a consumer end product. The board is an open system design which does not include a shielded enclosure and therefore may cause interference to other electrical devices in close proximity. This board should not be used in or near any medical equipment or RF devices.

The SHARC EZ-Extender has been certified to comply with the essential requirements of the European EMC directive 89/336/EEC (inclusive 93/68/EEC) and, therefore, carries the 'CE' mark.

The SHARC EZ-Extender has been appended to Analog Devices, Inc. EMC Technical File (EMC TF) referenced 'DSPTOOLS1' dated December 21, 1997 and was declared CE compliant by an appointed Notified Body (No.0673) as listed below.

Notified Body Statement of Compliance: Z600ANA1.018

<!-- image -->

Issued by: Technology International (Europe) Limited 60 Shrivenham Hundred Business Park Shrivenham, Swindon, SN6 8TY, UK

The SHARC EZ-Extender contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused extender boards in the protective shipping package.

<!-- image -->

## CONTENTS

## PREFACE

| Product Overview ......................................................................... | viii |
| - | - |
| Purpose of This Manual | .................................................................. ix |
| Intended Audience | .......................................................................... ix |
| Manual Contents ............................................................................. | x |
| What's New in This Manual | ............................................................. x |
| Technical Support ........................................................................... | xi |
| Supported Products ........................................................................ | xii |
| Product Information ...................................................................... | xii |
| Analog Devices Web Site .......................................................... | xii |
| EngineerZone .......................................................................... | xiii |
| Related Documents ........................................................................ | xiv |
| EZ-EXTENDER INTERFACES |  |
| ADC HSC Interface ...................................................................... | 1-1 |
| Breadboard Area ........................................................................... | 1-2 |

## Contents

## EZ-EXTENDER HARDWARE REFERENCE

| System Architecture ...................................................................... | 2-1 |
| - | - |
| DIP Switches and Jumpers ............................................................ | 2-3 |
| Direction/Clock Source Control Switch (SW1) ........................ | 2-3 |
| MISO Disconnect Jumper (P6) ............................................... | 2-5 |
| SMA Connector Clock Disconnect Jumper (P10) .................... | 2-5 |
| EZ-EXTENDER BILL OF MATERIALS |  |
| EZ-EXTENDER SCHEMATIC |  |

INDEX

## PREFACE

Thank you for purchasing the SHARC ®  EZ-Extender ® , Analog Devices (ADI) extension board to the EZ-KIT Lite ®  evaluation system for ADSP-21262 SHARC processors.

The SHARC processors are based on a 32-bit super Harvard architecture that includes a unique memory architecture comprised of two large on-chip, dual-ported SRAM blocks coupled with a sophisticated IO processor, which gives SHARC the bandwidth for sustained high-speed computations. SHARC represents today's de facto standard for floating-point processors targeted for premium audio applications.

The SHARC EZ-Extender is designed to be used in conjunction with the CrossCore ® Embedded Studio (CCES) and VisualDSP++ ®  software development environments. The development environment facilitates advanced application code development and debug, such as:

- Create, compile, assemble, and link application programs written in C++, C, and SHARC EZ-Extender assembly
- Load, run, step, halt, and set breakpoints in application programs
- Read and write data and program memory
- Read and write core and peripheral registers
- Plot memory

To learn more about Analog Devices development software, go to http://www.analog.com/dsp/tools .

Example programs are available to demonstrate the capabilities of the SHARC EZ-Extender board.

## Product Overview

The SHARC EZ-Extender is a separately sold assembly that plugs onto the expansion interface of the ADSP-21262 EZ-KIT Lite evaluation system.

The board extends the capabilities of the evaluation system by providing a connection between the parallel data access port (PDAP) of the ADSP-21262 processor and an Analog Devices analog-to-digital high-speed converter (ADC HSC) evaluation board. Moreover, the extender broadens the range of the EZ-KIT Lite applications by providing surface-mounted (SMT) footprints for breadboard capabilities and access to all of the pins on the EZ-KIT Lite's expansion interface.

The extender features:

- High-speed converter evaluation board interface
- 40-pin, right angle, 0.1 in. spacing, female socket to connect to analog-to-digital converter boards
- Switches for routing and direction selection
- RJ-45 with serial peripheral interconnect (SPI) to configure converter registers

- SMT footprint area
- 1206 and 805 footprints
- SOIC24 and SOIC20 footprints
- Dimensions
- 5 in (H) x 5 in (W)

## Purpose of This Manual

The SHARC EZ-Extender Manual describes the operation and configuration of the components on the board. A schematic and a bill of materials are provided as a reference for future ADSP-21262 processor board designs.

## Intended Audience

This manual is a user's guide and reference to the SHARC EZ-Extender. Programmers who are familiar with the Analog Devices SHARC processor architecture, operation, and development tools are the primary audience for this manual.

Programmers who are unfamiliar with Analog Devices processors can use this manual but should supplement it with other texts that describe your target architecture. For the locations of these documents, see 'Related Documents'.

Programmers who are unfamiliar with CCES or VisualDSP++ should refer to the online help and user's manuals.

## Manual Contents

The manual consists of:

- Chapter 1, 'EZ-Extender Interfaces' on page 1-1 Provides basic board information.
- Chapter 2, 'EZ-Extender Hardware Reference' on page 2-1 Provides information on the hardware aspects of the board.
- Appendix A, 'EZ-Extender Bill of Materials' on page A-1 Provides a list of components used to manufacture the SHARC EZ-Extender board.
- Appendix B,'EZ-Extender Schematic' on page B-1 Provides the resources to allow modifications to the SHARC EZ-Extender or to use as a reference design. Appendix B is part of the online help.

## What's New in This Manual

This is revision 3.1 of the SHARC EZ-Extender Manual . The manual has been updated to include CCES information. In addition, modifications and corrections based on errata reports against the previous manual revision have been made.

For the latest version of this manual, please refer to the Analog Devices Web site.

## Technical Support

You can reach Analog Devices processors and DSP technical support in the following ways:

- Post your questions in the processors and DSP support community at EngineerZone ® : http://ez.analog.com/community/dsp
- Submit your questions to technical support directly at: http://www.analog.com/support
- E-mail your questions about processors, DSPs, and tools development software from CrossCore Embedded Studio or VisualDSP++ :

Choose Help &gt; Email Support . This creates an e-mail to processor.tools.support@analog.com and automatically attaches your CrossCore Embedded Studio or VisualDSP++ version information and license.dat file.

- E-mail your questions about processors and processor applications to:
- In the USA only , call 1-800-ANALOGD (1-800-262-5643)
- Contact your Analog Devices sales office or authorized distributor. Locate one at:

```
processor.support@analog.com or processor.china@analog.com (Greater China support)
```

www.analog.com/adi-sales

- Send questions by mail to: Processors and DSP Technical Support Analog Devices, Inc. Three Technology Way P.O. Box 9106 Norwood, MA 02062-9106 USA

## Supported Products

The SHARC EZ-Extender is designed as an extension to the ADSP-21262 EZ-KIT Lite evaluation system.

## Product Information

Product information can be obtained from the Analog Devices Web site and the online help.

## Analog Devices Web Site

The Analog Devices Web site, www.analog.com , provides information about a broad range of products-analog integrated circuits, amplifiers, converters, and digital signal processors.

To access a complete technical library for each processor family, go to http://www.analog.com/processors/technical\_library . The manuals selection opens a list of current manuals related to the product as well as a link to the previous revisions of the manuals. When locating your manual title, note a possible errata check mark next to the title that leads to the current correction report against the manual.

Also note, myAnalog is a free feature of the Analog Devices Web site that allows customization of a Web page to display only the latest information about products you are interested in. You can choose to receive weekly e-mail notifications containing updates to the Web pages that meet your interests, including documentation errata against all manuals. myAnalog provides access to books, application notes, data sheets, code examples, and more.

Visit myAnalog to sign up. If you are a registered user, just log on. Your user name is your e-mail address.

## EngineerZone

EngineerZone is a technical support forum from Analog Devices. It allows you direct access to ADI technical support engineers. You can search FAQs and technical information to get quick answers to your embedded processing and DSP design questions.

Use EngineerZone to connect with other DSP developers who face similar design challenges. You can also use this open forum to share knowledge and collaborate with the ADI support team and your peers. Visit http://ez.analog.com to sign up.

## Related Documents

For additional information about the product, refer to the following publications.

Table 1. Related Processor Publications

| Title | Description |
| - | - |
| ADSP-21261/ADSP-21262/ADSP-21266 SHARC Processor Data Sheet | General functional description, pinout, and timing of the processor |
| ADSP-2126x SHARC Processor Hardware Reference | Description of the internal processor architecture and all register functions |
| ADSP-21160 SHARC DSP Instruction Set Reference | Description of all allowed processor assembly instructions |

<!-- image -->



If you plan to use the EZ-KIT Lite board in conjunction with a JTAG emulator, also refer to the documentation that accompanies the emulator.

## 1 EZ-EXTENDER INTERFACES

This chapter relates how the extender interfaces with the compatible boards. The information is presented in the following sections.

- 'ADC HSC Interface' on page 1-1
- 'Breadboard Area' on page 1-2

## ADC HSC Interface

The SHARC EZ-Extender can connect to an analog-to-digital high-speed converter (ADC HSC) evaluation board via the ADC HSC interface. The ADC HSC interface consists of a 40-pin female header, which contains all of the control and data signals necessary to transfer data between the parallel data access port (PDAP) of the processor and the HSC evaluation board. Additionally, the extender provides a RJ-45 connector, which contains all of the serial peripheral interconnect (SPI) signals necessary to configure the control registers of capable high-speed converters. For a block diagram of the ADC HSC interface, see Figure 2-1.

Before using the SHARC EZ-Extender, familiarize yourself with the documentation and schematics of the target board and the ADSP-21262 EZ-KIT Lite. For example, on the EZ-KIT Lite, it may be necessary to disable other devices on the PDAP or disable the push buttons.

To configure the SHARC EZ-Extender to connect to an ADC HSC evaluation board, determine the source of the PDAP clock and the direction of the general-purpose signals, DAI\_P15\_GP1 and DAI\_P16\_GP2 . To learn about possible clock settings, refer to 'Direction/Clock Source Control Switch (SW1)' on page 2-3. The setup of the general-purpose signals DAI\_P15\_GP1 and DAI\_P16\_GP2 is dependent on the specific ADC HSC evaluation board being interfaced; therefore, the board's model must be taken into consideration.

The data bus of the EZ-Extender must be enabled before data is read. Enable the data bus by a memory read from address 0x160 0000 , which the AD[15:0] pins set up as the external port. Then, the AD[15:0] pins can be set up in PDAP mode.

To learn more about Analog Devices data converters, go to www.analog.com .

## Breadboard Area

SHARC EZ-Extender broadens the range of the EZ-KIT Lite applications by providing surface mounted (SMT) footprints for breadboard capabilities and access to all of the pins on the EZ-KIT Lite's expansion interface.

## 2 EZ-EXTENDER HARDWARE REFERENCE

This chapter describes the hardware design of the SHARC EZ-Extender. The following topics are covered.

- 'System Architecture' on page 2-1 Describes the configuration of the extender and explains how the board components interface with the processor and EZ-KIT Lite.
- 'DIP Switches and Jumpers' on page 2-3 Describes the function of the configuration DIP switches and jumpers.

## System Architecture

A detailed block diagram of the SHARC EZ-Extender is shown in Figure 2-1. Note that the arrow in the bidirectional driver symbols denotes the direction of the driver when in transmit mode. The bidirectional driver is in transmit mode when the direction pin is pulled high. Use the diagram in conjunction with information in 'DIP Switches and Jumpers' on page 2-3 section of this manual to configure your SHARC EZ-Extender.

Before using the SHARC EZ-Extender, familiarize yourself with the documentation and schematics of the target board and the ADSP-21262 EZ-KIT Lite. For example, on the EZ-KIT Lite, it may be necessary to disable other devices on the parallel data access port (PDAP) or disable the push buttons.

Figure 2-1. SHARC EZ-Extender Block Diagram

<!-- image -->

The block diagram in Figure 2-1 shows that each clock and general-purpose signal attached to the analog-to-digital high-speed converter (ADC HSC) interface is configured depending on how the interface operates.

The EZ-Extender has two clock signals, TX\_CLK and RX\_CLK . The TX\_CLK signal is used as an output and can be generated in three ways: by applying a signal via an SMA connector, by using the RX\_CLK signal, or by populating a socket with an oscillator. Only one of these sources can be used at a time, the other sources must be disabled. For more information on how to disable the TX\_CLK sources, see 'SMA Connector Clock Disconnect Jumper (P10)' on page 2-5. The RX\_CLK signal is generated by the target board. Both the TX\_CLK and RX\_CLK can connect to the processor's clock-in signal ( DAI\_P2\_CLOCKIN ) as an input. See 'Direction/Clock Source Control Switch (SW1)' on page 2-3 for more information.

The ADC interface has two general-purpose signals, DAI\_P15\_GP1 and DAI\_P16\_GP2 . The evaluation board with which the extender interfaces determines how these signals are set up. For information on how to set the direction and the source of these signals, refer to 'Direction/Clock Source Control Switch (SW1)' on page 2-3.

The ADC interface connects to the PDAP of the ADSP-21262 processor. The PDAP is multiplexed with the address and data bus. To avoid bus contention with the memory devices on the EZ-KIT Lite, the driver connected to the data bus of the ADC must be enabled. For more information about enabling the data bus, see 'ADC HSC Interface' on page 1-1.

## DIP Switches and Jumpers

The following section describes the function of all of the jumpers and switches on the EZ-Extender. Before connecting the extender, familiarize yourself with each possible setting's effect on your application.

## Direction/Clock Source Control Switch (SW1)

A designated DIP switch, SW1 , provides an independent direction control for the general-purpose signals ( DAI\_P15\_GP1 and DAI\_P16\_GP2 ), as illustrated in Figure 2-1. Each signal can be hardwired to be either transmit or receive, or can be changed in real time using the DAI\_P18 processor pin. If the DAI\_P18 processor pin is intended for the direction control, ensure the pin is not used for other purposes on the EZ-KIT Lite. When the SW1

switch connects a direction control signal to ground ( GND ), the corresponding signal (signals) is (are) controlled as input. The direction control functionality is summarized in Table 2-1.

Table 2-1. DAI\_P15\_GP1/DAI\_P16\_GP2 Direction Control Settings

| SW1 Position 3 SW1 Position 5 | SW1 Position 4 SW1 Position 6 | DAI_P15_GP1 Direction DAI_P16_GP2 Direction |
| - | - | - |
| OFF | OFF | EZ-KIT Lite is transmitter |
| OFF | ON | DAI_P18 sets the direction: 0 = EZ-KIT Lite is receiver 1 = EZ-KIT Lite is transmitter |
| ON | OFF | EZ-KIT Lite is receiver |
| ON | ON | Do not use |

The source of the PDAP clock input signal, DAI\_PP2\_CLOCKIN , is configured through positions 1 and 2 of the DIP switch SW1 , as illustrated in Figure 2-1. The switch settings are summarized in Table 2-2.

Table 2-2. PDAP Clock-in Source Settings

| SW1 Position 1 RX_CLK | SW1 Position 2 TX_CLK | DIA_P2_CLOCKIN Source |
| - | - | - |
| OFF | OFF | Not generated by the EZ-Extender |
| OFF | ON | In this configuration, the TX_CLK signal must be generated by one of the user configured clock sources. |
| ON | OFF | RX_CLK |
| ON | ON | RX_CLK ; in this configuration, the RX_CLK signal is also routed to the TX_CLK to be used as an output. |

## MISO Disconnect Jumper (P6)

The MISO signal of the serial peripheral interconnect (SPI) connector ( J2 ) is driven by a buffer to the processor's MISO signal, as illustrated in Figure 2-1. When the SPI connector is not in use, remove the P6 jumper to prevent the signal from interfering with other devices on the SPI bus.

## SMA Connector Clock Disconnect Jumper (P10)

The SMA connector ( J3 ) enables a clock input from a signal generator or from other clock source. The input signal is directed though a buffer, as illustrated in Figure 2-1. When the SMA connector is not in use, remove the P10 jumper to prevent the buffer from driving other signals on the net.

## A EZ-EXTENDER BILL OF MATERIALS

The bill of materials corresponds to 'EZ-Extender Schematic' on page B-1.

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 1 | 74LVX244M SOIC20 | U6 | FAIRCHILD | 74LVX244M |
| 2 | 1 | SN74ALVTH162 44 SSOP48 | U1 | TI | 74ALVTH16244DGGE4 |
| 3 | 1 | SN74LVC1G125 SOT23-5 | U5 | TI | 74LVC1G125DBVRE4 |
| 4 | 1 | 74LVTH16245M EA SSOP48 | U2 | FAIRCHILD | 74LVTH16245MEA |
| 5 | 1 | SN74LVC1G14D BVR SOT23-5 | U3 | DIGI-KEY | 296-11607-1-ND |
| 6 | 1 | DIP8DIP8SOC | U7 | MILL-MAX | 614-43-308-31-007000 |
| 7 | 3 | 0.05 45x2 CON018 | P1-3 | SAMTEC | TFC-145-32-F-D |
| 8 | 1 | DIP6SWT017 | SW1 | C&K | TDA06H0SB1 |
| 9 | 1 | IDC 20X2 IDC20X2RASOC | J1 | SAMTEC | SSW-120-02-G-D-RA |
| 10 | 1 | RJ45 8PIN CON_RJ45 | J2 | TYCO | 1-16609214-1 |
| 11 | 1 | SMA XPINS CON043 | J3 | JOHNSON COMP | 142-0701-201 |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 12 | 2 | IDC 2X1 IDC2X1 | P6,P10 | FCI | 90726-402HLF |
| 13 | 2 | IDC 2PIN_JUMPER_ SHORT | SJ1-2 | DIGI-KEY | S9001-ND |
| 14 | 1 | 511/8W5%1206 | R9 | VISHAY | CRCW120651R0JKEA |
| 15 | 14 | 0.1UF 50V 10% 0805 | C3-10,C12, C14-18 | AVX | 08055C104KAT |
| 16 | 16 | 10K 1/10W 5% 0805 | R1-2,R5-7, R11-12,R16 | VISHAY | CRCW080510K0JNEA |
| 17 | 3 | 33 1/10W 5% 0805 | R10,R13,R18 | VISHAY | CRCW080533R0JNEA |
| 18 | 4 | 10UF 25V +80-20% 1210 | C1-2,C11,C13 | PANASONIC | ECJ4YF1E106Z |
| 19 | 2 | 22 1/10W 5% 0805 | R3-4 | VISHAY | CRCW080522R0JNEA |
| 20 | 2 | 1.2K 1/10W 5% 0805 | R15,R17 | VISHAY | CRCW08051K20JNEA |
| 21 | 1 | 10K 1/2W 10% RES002 | R8 | COPAL ELECT | CT9EW103 |

1

2

3

4

A

A

B

D

C

## ADSP-21262 EZ-Extender 1

<!-- image -->

Title

Size

C

Date ADSP21262 EX-EXTENDER 1

TITLE

Board No.

4-24-2006\_9:28

A0182-2003

D

B

C

Sheet

1

of Rev

2.0

7

1

2

3

4

1

2

3

4

<!-- image -->

A

P1\_[21:86]

AD[0:15]

A

AD0

AD4

AD8

AD12

P1\_21

P1\_25

P1\_29

P1\_33

P1\_41

P1\_45

P1\_49

P1\_53

P1\_57

P1\_61

P1\_65

P1\_69

P1\_73

P1\_77

P1\_81

P1\_85

5V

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

P1A

IDC23X2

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

AD2

AD6

AD10

AD14

P1\_23

P1\_27

P1\_31

P1\_35

P1\_39

P1\_43

P1\_47

P1\_51

P1\_55

P1\_59

P1\_63

P1\_67

P1\_71

P1\_75

P1\_79

P1\_83

B

B

P1\_[21:86]

AD[0:15]

## EXPANSION INTERFACE (TYPE A)

5V

P1

AD0

AD2

AD4

AD6

AD8

AD10

AD12

AD14

P1\_21

P1\_23

P1\_25

P1\_27

P1\_29

P1\_31

P1\_33

P1\_35

P1\_39

P1\_41

P1\_43

P1\_45

P1\_47

P1\_49

P1\_51

P1\_53

P1\_55

P1\_57

P1\_59

P1\_61

P1\_63

P1\_65

P1\_67

P1\_69

P1\_71

P1\_73

P1\_75

P1\_77

P1\_79

P1\_81

P1\_83

P1\_85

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

CON018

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

AD1

AD3

AD5

AD7

AD9

AD11

AD13

AD15

P1\_22

P1\_24

P1\_26

P1\_28

P1\_30

P1\_32

P1\_34

P1\_36

P1\_40

P1\_42

P1\_44

P1\_46

P1\_48

P1\_50

P1\_52

P1\_54

P1\_56

P1\_58

P1\_60

P1\_62

P1\_64

P1\_66

P1\_68

P1\_70

P1\_72

P1\_74

P1\_76

P1\_78

P1\_80

P1\_82

P1\_84

P1\_86

C

C

P1\_[21:86]

AD[0:15]

AD1

AD5

AD9

AD13

P1\_22

P1\_26

P1\_30

P1\_34

P1\_42

P1\_46

P1\_50

P1\_54

P1\_58

P1\_62

P1\_66

P1\_70

P1\_74

P1\_78

P1\_82

P1\_86

Title

Size

C

Date

5V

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

P1B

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

IDC23X2

ANALOG

D

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP21262 EX-EXTENDER 1

EXPANSION CONNECTOR P1

Board No.

A0182-2003

4-24-2006\_9:28

Sheet

AD3

AD7

AD11

AD15

P1\_24

P1\_28

P1\_32

P1\_36

P1\_40

P1\_44

P1\_48

P1\_52

P1\_56

P1\_60

P1\_64

P1\_68

P1\_72

P1\_76

P1\_80

P1\_84

D

2

of Rev

2.0

7

1

2

3

4

1

2

3

4

A

P2\_[5:86]

DAI\_P1\_PDAP\_HOLD

MOSI

<!-- image -->

A

P2\_5

P2\_9

P2\_13

P2\_17

P2\_21

P2\_25

P2\_29

P2\_33

P2\_37

P2\_41

P2\_45

P2\_53

P2\_57

P2\_61

P2\_65

P2\_69

P2\_73

P2\_85

3.3V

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

P2A

IDC23X2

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

P2\_7

P2\_11

P2\_19

P2\_23

P2\_27

P2\_31

P2\_35

P2\_39

P2\_43

P2\_47

P2\_51

P2\_55

P2\_59

P2\_67

P2\_71

P2\_75

P2\_83

DAI\_P15\_GP1

MISO

DAI\_P15\_GP1

MISO

MOSI

B

P2\_[5:86]

DAI\_P1\_PDAP\_HOLD

B

R1

10K

0805

## EXPANSION INTERFACE (TYPE A)

3.3V

P2

P2\_5

P2\_7

P2\_9

P2\_11

P2\_13

P2\_17

P2\_19

P2\_21

P2\_23

P2\_25

P2\_27

P2\_29

P2\_31

P2\_33

P2\_35

P2\_37

P2\_39

P2\_41

P2\_43

P2\_45

P2\_47

P2\_51

P2\_53

P2\_55

P2\_57

P2\_59

P2\_61

P2\_65

P2\_67

P2\_69

P2\_71

P2\_73

P2\_75

P2\_83

P2\_85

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

CON018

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

P2\_6

P2\_8

P2\_10

P2\_12

P2\_14

P2\_18

P2\_20

P2\_22

P2\_24

P2\_26

P2\_28

P2\_30

P2\_32

P2\_36

P2\_38

P2\_40

P2\_42

P2\_44

P2\_46

P2\_48

P2\_52

P2\_54

P2\_56

P2\_58

P2\_60

P2\_62

P2\_68

P2\_70

P2\_72

P2\_74

P2\_76

P2\_80

P2\_84

P2\_86

C

FLAG1\_SPI\_CS

DAI\_P2\_CLOCKIN

DAI\_P16\_GP2

DAI\_P18\_DIRCTRL

SCK

C

P2\_[5:86]

FLAG1\_SPI\_CS

DAI\_P2\_CLOCKIN

DAI\_P18\_DIRCTRL

SCK

P2\_6

P2\_10

P2\_14

P2\_18

P2\_22

P2\_26

P2\_30

P2\_38

P2\_42

P2\_46

P2\_54

P2\_58

P2\_62

P2\_70

P2\_74

P2\_86

Title

Size

C

Date

3.3V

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

P2B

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

IDC23X2

ANALOG

D

DAI\_P16\_GP2

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP21262 EX-EXTENDER 1

EXPANSION CONNECTOR P2

Board No.

A0182-2003

4-24-2006\_9:28

Sheet

P2\_8

P2\_12

P2\_20

P2\_24

P2\_28

P2\_32

P2\_36

P2\_40

P2\_44

P2\_48

P2\_52

P2\_56

P2\_60

P2\_68

P2\_72

P2\_76

P2\_80

P2\_84

D

3

of Rev

2.0

7

1

2

3

4

1

2

3

4

A

<!-- image -->

<!-- image -->

A

B

B

## EXPANSION INTERFACE (TYPE A)

<!-- image -->

C

C

<!-- image -->

ANALOG

D

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP21262 EX-EXTENDER 1

EXPANSION CONNECTOR P3

Board No.

A0182-2003

4-24-2006\_9:28

Sheet

Title

Size

C

Date

D

4

of Rev

2.0

7

1

2

3

4

1

2

3

4

3.3V

C7

0.1UF

0805

74LVTH16245

C8

0.1UF

0805

A

A

3.3V

C9

0.1UF

0805

74LVTH16244

C18

0.1UF

0805

Interface to ADC

Eval Board

J1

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

IDC20X2RASOC

AD0\_C

AD1\_C

AD2\_C

AD3\_C

AD4\_C

AD5\_C

AD6\_C

AD7\_C

AD8\_C

AD9\_C

AD10\_C

AD11\_C

AD12\_C

AD13\_C

AD14\_C

AD15\_C

DAI\_P16\_GP2\_C

DAI\_P15\_GP1\_C

B

B

TX\_CLK

RX\_CLK

EXP\_CS1

3.3V

R7

10K

0805

R4

22

0805

R3

22

0805

C

C

47

46

44

43

41

40

38

37

36

35

33

32

30

29

27

26

1

48

25

24

U1

1A1

1A2

1A3

1A4

2A1

2A2

2A3

2A4

3A1

3A2

3A3

3A4

4A1

4A2

4A3

4A4

OE1

OE2

OE3

OE4

SN74ALVTH16244

SSOP48

Place close to connector

U2

2

1B1

3

1B2

5

1B3

6

1B4

8

1B5

9

1B6

11

1B7

12

1B8

13

2B1

14

2B2

16

2B3

17

2B4

19

2B5

20

2B6

22

2B7

23

2B8

47

1A1

46

1A2

44

1A3

43

1A4

41

1A5

40

1A6

38

1A7

37

1A8

36

2A1

35

2A2

33

2A3

32

2A4

30

2A5

29

2A6

27

2A7

26

2A8

1

T/~R1

24

T/~R2

48

OE1

25

OE2

74LVTH16245MEA

SSOP48

1Y1

1Y2

1Y3

1Y4

2Y1

2Y2

2Y3

2Y4

3Y1

3Y2

3Y3

3Y4

4Y1

4Y2

4Y3

4Y4

2

3

5

6

8

9

11

12

13

14

16

17

19

20

22

23

Title

Size

C

Date DAI\_P16\_GP2

DAI\_P15\_GP1

AD0

AD1

AD2

AD3

AD4

AD5

AD6

AD7

AD8

AD9

AD10

AD11

AD12

AD13

AD14

AD15

R6

10K

0805

3.3V

R5

10K

0805

D

DIR\_GP2

DIR\_GP1

When T/~R is high the signals are transmitted from the EZ-KIT.

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP21262 EX-EXTENDER 1

HSC INTERFACE

Board No.

4-24-2006\_9:28

A0182-2003

Sheet

D

5

of Rev

2.0

7

1

2

3

4

1

2

3

4

J3

SMA

CON043

1

2

3.3V

C16

0.1UF

0805

SN74LVC1G125

R9

51

1206

3.3V

C10

0.1UF

0805

SN74LVC1G125

A

A

3.3V

R16

10K

0805

C3

0.1UF

0805

3.3V

Place close to each other

U7

1

OE/NC

OUT

5

DIP8SOC

CLOCK SQUARING CIRCUITRY

R10

33

0805

R11

10K

0805

R8

10K

RES002

R12

10K

0805

C14

0.1UF

0805

SN74LVC1G125

3.3V

OSC

C12

0.1UF

0805

R18

33

0805

U3

2

4

SN74LVC1G14DBVR

SOT23-5

3.3V

3.3V

C6

0.1UF

0805

74LVX244M

1

P10

IDC2X1

SJ1

2

SHORTING

JUMPER

DEFAULT=NOT INSTALLED

Install when using the SMA connector

as a clock source.

Be sure that the oscillator is not installed.

B

1

B

Label pin 1 = TXCLK

Label pin 2 = GND

To be used as test point

P4

2

TX\_CLK

IDC2X1

DNP

RX\_CLK

DIR\_GP1

DIR\_GP2

Direction/Clock Source Control

Default Settings:

1 = ON, 2 = OFF, 3 = OFF, 4 = OFF, 5 = OFF, 6 = OFF

SW1

1

1

2

2

3

3

4

4

5

5

6

6

DIP6

SWT017

ON

12

11

10

9

8

7

R17

1.2K

R15

1.2K

0805

0805

Be sure that the pushbutton on the EZ-KIT Lite is not

driving FLAG1.

FLAG1\_SPI\_CS

SCK

MOSI

MISO\_IN

DAI\_P18\_DIRCTRL

C

C

3.3V

R2

10K

0805

2

4

6

8

11

13

15

17

1

19

U6

1A1

1A2

1A3

1A4

2A1

2A2

2A3

2A4

OE1

OE2

74LVX244M

SOIC20

U5

1

2

4

SN74LVC1G125

SOT23-5

18

1Y1

16

1Y2

14

1Y3

12

1Y4

9

2Y1

7

2Y2

5

2Y3

3

2Y4

Title

Size

C

Date

CLOCK SHIFT CIRCUITRY

Place close to each other R14

0

0805

DNP

R13

33

0805

BCS\_L

BSCK

BMOSI

MISO\_IN

U4

1

2

4

SN74LVC1G125

SOT23-5

DNP

2

SHORTING

JUMPER

DEFAULT=NOT INSTALLED

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP21262 EX-EXTENDER 1

CONTROL - SPI INTERFACE

Board No.

A0182-2003

4-24-2006\_9:28

Sheet

P6

1

IDC2X1

SJ2

MISO

D

1

CON\_RJ45

D

IDC2X1

DNP

Label pin 1 = CLOCKIN

Label pin 2 = GND

SPI

J2

1

2

3

4

5

6

7

8

DAI\_P2\_CLOCKIN

To be used as test point

P5

2

6

of Rev

2.0

7

1

2

3

4

1

2

3

4

TP99

TP5

TP32

TP53

A

P17

1

1

1

1

0805

A

0805

P16

0805

P18

0805

P19

2

2

2

2

TP126

TP6

TP7

TP8

TP9

TP10

TP11

TP12

TP108

TP21

TP43

TP69

1

3

5

7

9

11

13

15

TP80

TP101

TP103

TP104

P13

2

4

6

8

10

12

14

16

SOIC16

<!-- image -->

1

1

1

1

P20

0805

P21

0805

P22

0805

P23

0805

TP13

TP14

TP15

TP16

TP17

TP18

TP19

TP20

2

2

2

2

TP94

TP100

TP102

TP105

TP106

TP110

TP112

TP114

1

1

1

1

P24

0805

P25

0805

P26

0805

P27

0805

2

2

2

2

TP52

TP50

TP51

TP54

TP56

TP55

TP58

1

3

5

7

9

11

13

TP57

15

SOIC16

<!-- image -->

## 1 3 2 SOT23D P32 2 3 1 SOT23D P33 TP124 TP123 TP125 TP98 TP97 TP96

TP107

TP109

TP111

TP113

TP115

TP118

TP120

TP121

P12

2

4

6

8

10

12

14

16

B

P28

1

1

1

1

0805

P29

0805

P30

0805

P31

0805

TP59

TP60

TP61

TP62

TP63

TP64

TP65

TP66

B

2

2

2

2

TP116

TP117

TP119

TP122

MH3

MH2

MH1

C

C

TP89

TP91

TP90

TP33

TP34

TP36

TP35

TP38

TP37

TP40

TP39

TP41

TP42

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

1

3

5

SOT23-6

P15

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

P9

SOIC20

2

4

6

TP92

TP93

TP95

TP22

TP23

TP24

TP25

TP26

TP27

TP28

TP29

TP30

TP31

P8

SOT23-6

P14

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

TP46

TP44

TP45

TP68

TP86

TP84

TP85

TP82

TP83

TP79

TP81

TP88

TP87

TP49

TP48

TP47

TP76

TP75

TP67

TP74

TP73

TP72

TP71

TP70

TP77

TP78

SOIC20

<!-- image -->

Title ADSP21262 EX-EXTENDER 1 BREADBOARD AREA FOOTPRINTS

Size

C

A0182-2003

Date Board No.

4-24-2006\_9:28

Sheet

7

1

3

5

2

4

6

D

D

of Rev

2.0

7

1

2

3

4

I

## A

## INDEX

| ADC (analog-to-digital converter) interface, 1-1, 2-2 address bus, 2-3 ADSP-21262 processors clock in signal 2-3, 2-4 MIS0 signal, 2-5 ADx pins, 1-2 | DAI_Px signals, 1-1, 2-3 data bus, 1-2, 2-3 transfer (PDAP/HSC), 1-1 dimensions, of this EZ-Extender, ix DIP switch (SW1), 2-3 direction control switch (SW1), 2-3 E |
| - | - |
| B bidirectional drivers, 2-1 |  |
| (DAI_PP2_CLOCKIN), |  |
| architecture, of this EZ-Extender, 2-1 | expansion interface, viii, 1-2 external port, 1-2 |
| bill of materials, A-1 block diagram, of this EZ-Extender, 2-1 board schematic (SHARC EZ-Extender), | F features, of this EZ-Extender, viii |
| B-1 breadboard capabilities, viii, 1-2 | G |
|  | general-purpose signals, 1-1, 2-2, 2-3 |
| C clock, 2-2 | H HSC (high-speed converter), viii, 1-1, 2-2 |
| disconnect jumper (P10), 2-5 signals, 2-2, 2-3, 2-4 source control switch (SW1), 2-3 sources, 2-5 connectors | I |
|  | interface, ADC and HSC, viii, 1-1, 2-2 |
| J2 (SPI), 2-5 |  |
| J3 (SMA), 2-2, 2-5 |  |

D

## Index

```
J jumpers, 2-3 clock disconnect (P10), 2-5 MISO disconnect (P6), 2-5 M MISO disconnect jumper (P6), 2-5 O oscillator, 2-3 P P10 (SMA connector clock disconnect) jumper, 2-5 P6 (MISO disconnect) jumper, 2-5 parallel data access port (PDAP), viii, 1-1, 2-1, 2-3 R RJ-45 connector, viii, 1-1 RX_CLK signal, 2-2, 2-4 S schematic, of SHARC EZ-Extender, B-1 serial peripheral interconnect (SPI) connector (J2), 2-5 signals, viii, 1-1 signal generator, 2-5 SMA connector (J3), 2-2, 2-5 surface-mounted (SMT) footprints, viii, 1-2 SW1 (direction/clock source control) switch, 2-3
```

## T

technical support, xi

transmit mode, 2-1

TX\_CLK signal, 2-2, 2-4