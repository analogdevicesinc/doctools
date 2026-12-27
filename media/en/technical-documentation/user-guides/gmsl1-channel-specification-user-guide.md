<!-- lastmod 2024-09-20 -->
## Abstract

The GMSL1 Channel Specification defines the hardware system design requirements necessary for proper operation of GMSL1 devices. It should be used in conjunction with the relevant GMSL1 serializer and deserializer data sheets to develop compliant GMSL1 systems.

<!-- image -->

## GMSL1 Channel Specification User Guide

## Rev 2; 09/24

## Table of Contents

| Purpose and Scope..............................................................................................................................................3 |
| - |
| GMSL1 Channel Descriptions and Definitions......................................................................................................4 |
| GMSL1 Overview..............................................................................................................................................4 |
| GMSL1 Channel Definition................................................................................................................................5 |
| GMSL1 Channel Frequency Bands ..................................................................................................................6 |
| GMSL1 Channel S-Parameter Definitions ........................................................................................................7 |
| Insertion Loss (S 21/S dd21, S12/S dd12) .......................................................................................................7 |
| Return Loss (S 11/S dd11, S22/S dd22) ..........................................................................................................7 |
| GMSL1 System Channel Specification.................................................................................................................8 |
| GMSL1 System Channel Compliance...........................................................................................................8 |
| GMSL1 Pin-to-Pin Channel Specification .........................................................................................................8 |
| Maximum Insertion Loss Specification (Pin-to-Pin Channel).........................................................................8 |
| Maximum Return Loss Specification (Pin to Pin) ........................................................................................14 |
| Noise Tolerance..............................................................................................................................................16 |
| GMSL1 Link Margin Specification...................................................................................................................16 |
| GMSL1 Module Channel Specifications .............................................................................................................17 |
| Maximum Insertion Loss Specification (PCB & Cable Channels)...................................................................18 |
| Maximum Return Loss Specification (PCB & Cable Channels)......................................................................21 |
| Appendix A: Single-Ended and Differential S-parameters..................................................................................23 |
| Revision History..................................................................................................................................................24 |

## Purpose and Scope

The GMSL1 Channel Specification defines the hardware system design requirements necessary for proper operation of GMSL1 systems as specified by device datasheets.

This document describes important system design considerations and should be used as a reference for system development and component evaluation. Relevant system elements include PCB material, PCB layout, passive PCB components, cable(s), and connectors.

Compliant GMSL1 systems meet or exceed the S-parameter curves, crosstalk specifications, and link margin requirements detailed in this document.

A compliant GMSL1 system channel has an expected Bit Error Rate (BER) of 1E-15 or better.

## GMSL1 Channel Descriptions and Definitions

## GMSL1 Overview

GMSL1 devices use Maxim's proprietary Gigabit Multimedia Serial Link (GMSL1) technology to transport highspeed serialized data over coax or shielded twisted-pair cable for automotive camera and display applications. GMSL1 links operate proportional to the PCLK rate: up to 1.74Gbps or 3.125Gbps on the forward channel (depending on device capabilities and configuration) and up to 1Mbps on the reverse channel. A block diagram of a typical GMSL1 system is shown below in Figure 1 .

Note: The forward channel is defined as serializer-to-deserializer transmission; the reverse channel is defined as deserializer-to-serializer transmission.

Figure 1. GMSL1 System Block Diagram

<!-- image -->

## GMSL1 Channel Definition

Figure 2 GMSL1 Channel Definition

<!-- image -->

Note: AC-coupling capacitors and optional power over coax (PoC) or line-fault components are not depicted in Figure 2 .

The 'GMSL1 system channel' is defined as the pin-to-pin channel from the SIO pin(s) of the serializer to the SIO pin(s) of the deserializer and consists of the following:

- Serializer PCB channel
- Cable channel
- Deserializer PCB channel

Note: For multi-link configurations (i.e., dual link, splitter mode, and reverse splitter mode), each GMSL link is treated as an independent pin-to-pin channel.

## GMSL1 Channel Frequency Bands

GMSL1 is a serialized and frequency divided protocol. The GMSL1 forward channel data rate is up to either 3.125Gbps  or  1.74Gbps;  the  reverse  channel  data  rate  is  1Mbps.  The  transmitted/received  data  rate  is  a proportional to the payload. For example, if a camera or display application requires 2Gbps, the forward channel data rate on the link will operate at 2Gbps.

GMSL1 uses a non-return to zero (NRZ) encoding scheme. A key frequency of NRZ encoding is half link rate (f ½Linkrate ).  For  the  3.125Gbps  forward  channel  bit  rate,  f ½Linkrate   =  1.5625GHz.  Note  that  the  maximum frequency is defined in the channel specification factors in the rise/fall-time dependent signal content above f ½Linkrate

( Table 1 ). The attenuation, due to insertion loss, of the signal at f ½Linkrate  is the most critical value to consider when exploring the maximum channel length used in a system. For all NRZ encoding schemes, where bitrate is the serial data rate:

<!-- formula-not-decoded -->

Equation 1. f1/2Linkrate Equation

Table 1. Frequency Bandwidth Allocation for GMSL1

| GMSL - Speed | Minimum Frequency | f ½Linkrate | Maximum Frequency in Channel Specification |
| - | - | - | - |
| Forward Channel - 1.74Gbps | 10MHz | 0.87GHz | 2.25GHz |
| Forward Channel - 3.125Gbps | 10MHz | 1.5625GHz | 3.75GHz |
| Reverse Channel - 1Mbps | 50kHz | 0.5MHz | 1MHz |

The reverse channel of GMSL1 necessitates emphasis on low frequency insertion loss. Power over coax circuitry must pass DC power, when used, and are especially important to consider when designing the channel. For system optimization, insertion loss must be kept to spec when choosing external components/cables.

## GMSL1 Channel S-Parameter Definitions

The GMSL1 channel specification defines minimum or maximum values of scattering parameters (S-parameters) across the frequency band of interest. S-parameters are defined for insertion loss, return loss, and the insertion loss to return loss ratio (IRR). Reference Figure 3 and the corresponding sections below. For the GMSL1 channel specification, the serializer is defined as Port 1, and the deserializer is defined as Port 2.

Figure 3 GMSL1 Channel S-Parameter Definitions

<!-- image -->

## Insertion Loss (S 21 /S dd21 , S 12 /S dd12 )

Insertion loss is the energy loss across the transmission channel.

- S21/Sdd21 - Forward channel insertion loss
- S12/Sdd12 - Reverse channel insertion loss

S21/Sdd21 defines the amount of energy loss for the high-speed channel (forward channel), and S 12 /S dd12 defines the amount of energy loss for the low-speed channel (reverse channel). For typical GMSL1 channels consisting of passive PCB components and cables, S 21 /S dd21  and S 12 /S dd12  are equal.

For  differential  applications  (STP),  use  differential  S-parameters  (S dd21   and  S dd12 ).  For  more  information regarding S-parameter definitions, see Appendix A: Single-Ended and Differential S-parameters .

## Return Loss (S11/Sdd11, S22/Sdd22)

Return loss is the reflected energy back to the transmitter.

- S11/Sdd11 - Forward channel return loss
- S22/Sdd22 - Reverse channel return loss

S11/Sdd11 is used to evaluate the high-speed transmitter energy reflected into the low-speed receiver; S 22 /S dd22 is used to evaluate the reflected energy of the low-speed transmitter back into the high-speed receiver.

For differential applications (i.e., STP), use differential S-parameters (S dd11  and S dd22 ). For more information regarding S-parameter definitions, see Appendix A: Single-Ended and Differential S-parameters .

## GMSL1 System Channel Specification

Figure 4 GMSL1 System Channel

<!-- image -->

## GMSL1 System Channel Compliance

A compliant GMSL1 system must meet the overall Pin-to-Pin Channel Specification, including the S-parameter curves, crosstalk specification, and the link margin requirements under worst-case conditions* as defined by the system designer.

* Worst-case conditions include longest cable (highest insertion loss), cable aging effects, channel degradation due  to  temperature,  PCB  impedance  variation,  min/max  system  PoC  loads.  Worst-case  conditions  can  be simulated; contact cable manufacturer and PCB designer for technical advice.

## GMSL1 Pin-to-Pin Channel Specification

## Maximum Insertion Loss Specification (Pin-to-Pin Channel)

- Defined by S21 and S12
- Single-ended and differential configurations
- High Frequency Channel depends on PE and EQ level and Data rate (1.74Gbps or 3.125Gbps)
- High Frequency Channel Insertion loss is normalized to 0dB at 10MHz
- Preemphasis (if used) is applied at the serializer. Maximum PE is 14dB
- Equalization (if used) is applied at the deserializer. Maximum EQ is 13.6dB
- Low Frequency Channel Requires HIM = 1 (legacy Mode not Supported)

Table 2 . GMSL1 1.74Gbps Maximum System Channel Insertion Loss (Pin-to-Pin Channel)

| GMSL1 1.74Gbps Maximum Channel Insertion Loss (No Preemphasis, Pin-to-Pin) | GMSL1 1.74Gbps Maximum Channel Insertion Loss (No Preemphasis, Pin-to-Pin) | GMSL1 1.74Gbps Maximum Channel Insertion Loss (No Preemphasis, Pin-to-Pin) | GMSL1 1.74Gbps Maximum Channel Insertion Loss (No Preemphasis, Pin-to-Pin) |
| - | - | - | - |
|  | Low Frequency* | NO EQ | MAX EQ |
| Applied Band | 50kHz to 1MHz | 10MHz to 2.25GHz | 10MHz to 2.25GHz |
| Insertion Loss | -8dB @50kHz -1.5dB @1MHz | -5.9dB @870MHz | -18.9dB @870MHz |

## MAX INSERTION LOSS PIN-TO-PIN 1.74Gbps HIGH FREQUENCY BAND (NO PREEMPHASIS)

Figure 5 GMSL1 1.74Gbps System Channel - Pin-to-Pin Maximum Insertion Loss (No Preemphasis)

<!-- image -->

<!-- formula-not-decoded -->

Equation 2. f1/2Linkrate Equation

Table 3 . GMSL1 1.74Gbps Maximum System Channel Insertion Loss (Pin-to-Pin Channel)

| GMSL1 1.74Gbps Maximum Channel Insertion Loss (Max Preemphasis, Pin-to-Pin) | GMSL1 1.74Gbps Maximum Channel Insertion Loss (Max Preemphasis, Pin-to-Pin) | GMSL1 1.74Gbps Maximum Channel Insertion Loss (Max Preemphasis, Pin-to-Pin) | GMSL1 1.74Gbps Maximum Channel Insertion Loss (Max Preemphasis, Pin-to-Pin) |
| - | - | - | - |
|  | Low Frequency* | NO EQ | MAX EQ |
| Applied Band | 50kHz to 1MHz | 10MHz to 2.25GHz | 10MHz to 2.25GHz |
| Insertion Loss | -8dB @50kHz -1.5dB @1MHz | -16.9dB @870MHz | -27.2dB @870MHz |

## MAX INSERTION LOSS PIN-TO-PIN 1.74Gbps HIGH FREQUENCY BAND (MAX PREEMPHASIS)

Figure 6 GMSL1 1.74Gbps System Channel - Pin-to-Pin Maximum Insertion Loss (Max Preemphasis)

<!-- image -->

<!-- formula-not-decoded -->

Equation 3. Insertion Loss 1.74Gbps (Max Preemphasis)

## 3.125Gbps Channel

Table 4 . GMSL1 3.125Gbps Maximum System Channel Insertion Loss (Pin-to-Pin Channel)

| GMSL1 3.125Gbps Maximum Channel Insertion Loss (No Preemphasis, Pin-to-Pin) | GMSL1 3.125Gbps Maximum Channel Insertion Loss (No Preemphasis, Pin-to-Pin) | GMSL1 3.125Gbps Maximum Channel Insertion Loss (No Preemphasis, Pin-to-Pin) | GMSL1 3.125Gbps Maximum Channel Insertion Loss (No Preemphasis, Pin-to-Pin) |
| - | - | - | - |
|  | Low Frequency* | NO EQ | MAX EQ |
| Applied Band | 50kHz to 1MHz | 10MHz to 3.75GHz | 10MHz to 3.75GHz |
| Insertion Loss | -8dB @50kHz -1.5dB @1MHz | -7.83dB @1.56GHz | -17.9dB @1.56GHz |

## MAX INSERTION LOSS PIN-TO-PIN 3.125Gbps HIGH FREQUENCY BAND (NO PREEMPHASIS)

Figure 7 GMSL1 3.125Gbps System Channel - Pin-to-Pin Maximum Insertion Loss (No Preemphasis)

<!-- image -->

<!-- formula-not-decoded -->

Equation 4. Insertion Loss 3.125Gbps (No Preemphasis)

Table 5 . GMSL1 3.125Gbps Maximum System Channel Insertion Loss (Pin-to-Pin Channel)

| GMSL1 3.125Gbps Maximum Channel Insertion Loss (Max Preemphasis, Pin-to-Pin) | GMSL1 3.125Gbps Maximum Channel Insertion Loss (Max Preemphasis, Pin-to-Pin) | GMSL1 3.125Gbps Maximum Channel Insertion Loss (Max Preemphasis, Pin-to-Pin) | GMSL1 3.125Gbps Maximum Channel Insertion Loss (Max Preemphasis, Pin-to-Pin) |
| - | - | - | - |
|  | Low Frequency* | NO EQ | MAX EQ |
| Applied Band | 50kHz to 1MHz | 10MHz to 3.75GHz | 10MHz to 3.75GHz |
| Insertion Loss | -8dB @50kHz -1.5dB @1MHz | -20.6dB @1.56GHz | -25.2dB @1.56GHz |

## MAX INSERTION LOSS PIN-TO-PIN 3.125Gbps HIGH FREQUENCY BAND (MAX PREEMPHASIS)

<!-- image -->

Figure 8 GMSL1 3.125Gbps System Channel - Pin-to-Pin Maximum Insertion Loss (Max Preemphasis)

<!-- formula-not-decoded -->

Equation 5. Insertion Loss 3.125Gbps (Max Preemphasis)

Low Frequency Channel (HIM = 1)

Table 6 . GMSL1 Low Frequency Channel Insertion Loss (Pin-to-Pin Channel)

| GMSL1 3.125Gbps Maximum Channel Insertion Loss (Max Preemphasis, Pin-to-Pin) | GMSL1 3.125Gbps Maximum Channel Insertion Loss (Max Preemphasis, Pin-to-Pin) |
| - | - |
| Applied Band | 50kHz to 1MHz |
| Insertion Loss | -8dB @50kHz -1.5dB @1MHz |

## MAX INSERTION LOSS PIN-TO-PIN LOW FREQUENCY BAND (HIM = 1)

<!-- image -->

Figure 9 GMSL1 Low Frequency Channel - Pin-to-Pin Maximum Insertion Loss (No Preemphasis)

<!-- formula-not-decoded -->

Equation 6. Insertion Loss 3.125Gbps (No Preemphasis)

## Maximum Return Loss Specification (Pin to Pin)

- Defined by S11 and S22
- Single-ended and differential configurations

## MAX RETURN LOSS PIN-TO-PIN

Figure 10 GMSL1 System Channel - Pin-to-Pin Maximum Return Loss

<!-- image -->

The equations provided below can be used to calculate and plot return loss profiles of each forward/reverse channel configuration.

## 1.74Gbps Channel

<!-- formula-not-decoded -->

Equation 7. Return Loss (1.74Gbps)

## 3.125Gbps Channel

<!-- formula-not-decoded -->

Equation 8. Return Loss (3.125Gbps)

## Noise Tolerance

For proper communications, the induced noise measured at the Serializer receiver cannot exceed the below specifications.

Figure 11 Noise Limit for Various Settings

<!-- image -->

## GMSL1 Link Margin Specification

Link margin is specifically used to quantitatively test the signal integrity of the GMSL link.

The link margin test starts at the default transmit voltage amplitude for both the forward and reverse channels. The test decreases the transmit amplitude in 10mV steps and performs an error check before proceeding to the next test amplitude. The test ends at any point an error is detected. The link margin is reported as the difference between the default transmitter amplitude and the lowest amplitude at which no errors are detected. Table 7 below contains the required minimum link margin for both the forward and reverse channels.

Table 7 . Minimum Required Link Margin

| Cable | Minimum Required Forward Channel Link Margin [mV] | Minimum Required Reverse Link Margin [mV] |
| - | - | - |
| COAX/STP | 200 | 40 |

## GMSL1 Module Channel Specifications

Figure 12 GMSL1 Module Channels

<!-- image -->

## GMSL1 Module Compliance

Meeting module compliance requirements assists in achieving Pin-to-Pin GMSL1 System Channel Compliance when implemented with other compliant modules and cable(s).

## For GMSL1 Module Compliance:

- Serializer/Deserializer Module Channels must meet the PCB insertion loss and return loss requirements under worst-case conditions* as defined by the system designer.
- Cable Module Channels must meet the cable insertion loss and return loss requirements under worstcase conditions* as defined by the system designer.

* Worst-case conditions include longest cable (highest insertion loss), cable aging effects, channel degradation due to temperature, PCB impedance variation, min/max system PoC loads. Worst-case conditions can be simulated; contact cable manufacturer and PCB designer for technical advice.

- *Note: A module meeting the GMSL1 Module Compliance Specification is interoperable with other compliant modules.

*Note: The PCB and Cable Channels comprising a compliant GMSL1 System Channel may not meet the standards required for GMSL1 Module Compliance. Modules must be independently evaluated for GMSL1 Module Compliance.

## Maximum Insertion Loss Specification (PCB &amp; Cable Channels)

- Defined by S21 and S12
- Single-ended and differential configurations
- Do not normalize insertion loss for modules

Maximum Insertion Loss Specification (PCB &amp; Cable Channels)

Table 8 . Maximum Required Link Margin

| GMSL1 Maximum Insertion Loss PCB & Cable Channels | GMSL1 Maximum Insertion Loss PCB & Cable Channels | GMSL1 Maximum Insertion Loss PCB & Cable Channels | GMSL1 Maximum Insertion Loss PCB & Cable Channels | GMSL1 Maximum Insertion Loss PCB & Cable Channels |
| - | - | - | - | - |
|  |  | Low Frequency | 1.74Gbps | 3.125Gbps |
| Applied Band | Applied Band | 50kHz to 1MHz | 10MHz to 2.25GHz | 10MHz to 3.75GHz |
| Insertion Loss | Serializer PCB Module | -3.5dB @50kHz -0.25dB @1MHz | -2.8dB @870MHz | -2.9dB @1.56GHz |
| Insertion Loss | Cable Module | -1dB | -17.1dB @870MHz | -15.8dB @1.56GHz |
| Insertion Loss | Deserializer PCB Module | -3.5dB @50kHz -0.25dB @1MHz | -2.8dB @870MHz | -2.9dB @1.56GHz |

<!-- image -->

Figure 13 GMSL1 Cable Channel Insertion Loss

Figure 14 GMSL1 PCB Channel Insertion Loss

<!-- image -->

Figure 15 GMSL1 PCB Low Frequency Channel Insertion Loss

<!-- image -->

The equations provided below can be used to calculate and plot insertion loss profiles for both PCB and Cable system segments of each forward/reverse channel configuration.

## 1.74Gbps Channel

<!-- formula-not-decoded -->

Equation 9. PCB Insertion Loss (1.74Gbps)

<!-- formula-not-decoded -->

Equation 10. Cable Insertion Loss (1.74Gbps)

## 3.125Gbps Channel

<!-- formula-not-decoded -->

Equation 11. PCB Insertion Loss (3.125Gbps)

<!-- formula-not-decoded -->

Equation 12. Cable Insertion Loss (3.125Gbps)

## Maximum Return Loss Specification (PCB &amp; Cable Channels)

- Defined by S11 and S22
- Single-ended and differential configurations

## MAX RETURN LOSS PCB AND CABLE

Figure 16 Maximum GMSL1 PCB &amp; Cable Channel Return Loss

<!-- image -->

The equations provided below can be used to calculate and plot return loss profiles for both PCB and Cable system segments of each forward/reverse channel configuration.

## 1.74Gbps Channel

<!-- formula-not-decoded -->

Equation 13. PCB and Cable Return Loss (1.74Gbps)

## 3.125Gbps Channel

<!-- formula-not-decoded -->

Equation 14. PCB and Cable Return Loss (3.125Gbps)

## Appendix A: Single-Ended and Differential S-parameters

S-parameters (scattering parameters or scattering matrix) are used to characterize the Maxim GMSL1 channel specification requirement. S-parameters are used to quantify how RF energy propagates through a multi-port network. For COAX mode, which uses single-ended signaling, the channel is characterized as a two-port, single-ended network ( Figure 17 ). These networks have one input port and one output port. Signals on the input and output ports are referenced to ground. Measurements should be made using a vector network analyzer.

*Note: The GMSL1 Channel Specification applies to the componentry and cabling from the pin(s) of the transmitter to the pin(s) of the receiver. See GMSL1 Channel Definition above for additional information.

Figure 17 Two-Port, Single-Ended Network

<!-- image -->

STP mode requires the use of differential S-parameters (Sdd) to evaluate the network. In real-world application, balanced measurements may not be possible (or preferred). Instead, the two-port, differential network ( Figure 18 ) can be considered a four-port, single-ended network ( Figure 19 ).

Figure 18 Two-Port, Differential-Ended Network

<!-- image -->

Figure 19 Four-Port, Single-Ended Network

<!-- image -->

Mixed-mode S-parameters can be extracted from S4P files (or four-port, single-ended S-matrix) with the standard formula or professional tools.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION/CHANGE(S) | PAGES |
| - | - | - | - |
| 1 | 7/21 | Initial release |  |
| 2 | 9/24 | • Fix PCB Insertion loss equations • Moved the content to the new template • Updated the figures | All |

©2024 by Analog Devices, Inc. All rights reserved. Information in this publication concerning the devices, applications, or technology described is intended to suggest possible uses and may be superseded. Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.