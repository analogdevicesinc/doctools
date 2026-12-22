<!-- lastmod 2015-12-01 -->
<!-- image -->

## Silicon Anomaly

This anomaly list describes the known bugs, anomalies, and workarounds for the ADAU1452.

Analog Devices, Inc., is committed, through future silicon revisions, to continuously improve silicon functionality. Analog Devices tries to ensure that these future silicon revisions remain compatible with your present software/systems by implementing the recommended workarounds outlined here.

## ADAU1452 FUNCTIONALITY ISSUES

| Silicon Revision | Silicon Status | AnomalySheet | No. of Reported Anomalies |
| - | - | - | - |
| C | Release | Rev. 0 | 1 |

## FUNCTIONALITY ISSUES

## Table 1. Failure to Service Interrupt Request [er001]

| Background | If a certain interrupt source is active at the same time as a data memory access, there is a chance that the interrupt request will not be serviced. This can result in a missed audio sample, missed data block, or communication failure, which can manifest itself as distortion or noise on the audio outputs. | If a certain interrupt source is active at the same time as a data memory access, there is a chance that the interrupt request will not be serviced. This can result in a missed audio sample, missed data block, or communication failure, which can manifest itself as distortion or noise on the audio outputs. |
| - | - | - |
| Issue | The failure can occur if at least one interrupt source is active at the same time as a memory access while the DSP is running. | The failure can occur if at least one interrupt source is active at the same time as a memory access while the DSP is running. |
|  | Interrupt Source used in SigmaStudio Project | MemoryAccess D uring DSP Operation |
|  | Block processing | The I 2 C/SPI slave port is used to read from or write to the data memory |
|  | I 2 C/SPI master control port | The DSP core reads from or writes to the registermap |
|  | The failure is caused when the memory controller attempts to access the memory at the same time as an interrupt is issued by one of the previously mentioned interrupt sources. In this situation, the memory controller forces the DSP core clock to stop for 1 clock cycle. If an interrupt request happens during this brief period when the DSP core clock is stopped, the DSP misses the interrupt, and the interrupt request is cleared, even though the interrupt service routine was not executed. | The failure is caused when the memory controller attempts to access the memory at the same time as an interrupt is issued by one of the previously mentioned interrupt sources. In this situation, the memory controller forces the DSP core clock to stop for 1 clock cycle. If an interrupt request happens during this brief period when the DSP core clock is stopped, the DSP misses the interrupt, and the interrupt request is cleared, even though the interrupt service routine was not executed. |
| Workaround | To avoid this functionality issue, the user must observe at least one of the two following restrictions: | To avoid this functionality issue, the user must observe at least one of the two following restrictions: |
|  | • Do not use block processing or the I 2 C/SPI master control port in the SigmaStudio project | • Do not use block processing or the I 2 C/SPI master control port in the SigmaStudio project |
|  | • Do not access the data memory via the I 2 C/SPI slave control port while the DSP is running | • Do not access the data memory via the I 2 C/SPI slave control port while the DSP is running |
| Related Issues | None. | None. |

## SECTION 1. ADAU1452 FUNCTIONALITY ISSUES

| ReferenceNumber | Description | Status |
| - | - | - |
| er001 | Failure to service interrupt request | Resolved in Revision Dsilicon |

## SigmaDSP Digital Audio Processor

[ADAU1452](http://www.analog.com/ADAU1452?doc=ADAU1452_Silicon_Anomaly.pdf)

ADAU1452

NOTES

I 2 C refers to a communications protocol originally developed by Philips Semiconductors (now NXP Semiconductors).

©2014  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks  are  the  property  of  their  respective  owners. S11486-0-3/14(0)

<!-- image -->