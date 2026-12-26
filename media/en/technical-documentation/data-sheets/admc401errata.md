<!-- lastmod 2015-12-01 -->
<!-- image -->

These changes have been made in REV B issued on May 25, 2000

## ERRATA

ADMC401

| PageNo. | Description |
| - | - |
| 4 | Add 'ADMC401-ADVEVALKIT' and 'ADMC401-PB' to the Ordering Guide Table |
| 19 | Delete ( POR ) in the paragraph heading: Reset and Power On Reset Circuit |
| 33 | In the PWM Shutdown section, the following sentence is required to clarify the condition of the three low side PWM signals when the PWMTRIP pin is in the SR Mode *Note, however, when the PWMTRIP pin is in the SR mode, the three low side PWM signals from the three-phase timing unit will remain in the ON state |
| 36 | Figure 30: The uppermost '3t CK' label should be replaced: 't CK ' |
| 37 | Text in right column, 3 rd line from top: word 'EISZLATCH' should be spelled 'EISLATCH' |
| 38 | Text in right column, section 'EET Status Register', 2 nd paragraph, 1 st sentence: Change from '....the encoder event timer is set to zero and ...' to '...the encoder event timer is set to one and...' The following sentence should be deleted: 'In the case of a direction reversal, the contents of the EETDELTAT register is valid, representing the time from the direction reversal to the instant at which the EIUCNT register is read' |
| 39 | Table VI: in the Unit Column, the word 'Bits' should be 'MHz' |
| 43 | Figure 34: There are 2 pin pairs labeled 'TFS1'. The lower 'TFS1 pins should be labeled 'SCLK1' |
| 46 | Table VIII (continued from previous page): 'EEE Timer Period Register' should be swapped with 'EET Delta Timer Register' |
| 48 | Figure 36: The PWMGATE (R/W) register and the PWMGATE (R/W) register: Bit '0' should be shown with a '0' not blank (undefined) |
| 49 | Figure 37: The EIUSCALE register should be blank (undefined) and not have zeros in the white rectangles; bits 0 through 7. These bits are undefined at reset |

## REV.A  Errata   5/23/00