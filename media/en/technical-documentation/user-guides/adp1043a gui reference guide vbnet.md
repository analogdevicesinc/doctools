<!-- lastmod 2015-01-26 -->
<!-- image -->

Preliminary Technical Data

## GENERAL DESCRIPTION

This user guide gives describes the various controls and indicators of the ADP1043A Evaluation Software. It gives the details of what each button on the GUI does, in terms of the register that is being updated, along with a brief description.

Figure 1. GUI Main Interface Window

<!-- image -->

## ADP1043A Evaluation Software Reference Guide

EVAL-ADP1043A-GUI-RG

## EVAL-ADP1043A-GUI-RG

## TABLE OF CONTENTS

| General Description......................................................................... | 1 |
| - | - |
| Revision History ............................................................................... | 2 |
| GUI Controls..................................................................................... | 3 |
| Link................................................................................................. | 3 |
| Structural navigation.................................................................... | 3 |
| Windows navigation .................................................................... | 4 |
| Tools ............................................................................................... | 4 |
| Dashboard ..................................................................................... | 5 |
| Setup................................................................................................... | 6 |
| Voltage Settings................................................................................. | 7 |
| OrFET Settings.................................................................................. | 9 |
| CS1 Settings..................................................................................... | 11 |
| CS2 Settings..................................................................................... | 13 |

## REVISION HISTORY

06/09-Rev. 1

09/09-Rev. 2

## Preliminary Technical Data

| Register Access................................................................................ | 15 |
| - | - |
| Topology PWMandSR Setup ...................................................... | 16 |
| General......................................................................................... | 16 |
| Modulating Edges....................................................................... | 18 |
| Adaptive dead time .................................................................... | 19 |
| Resonant Mode........................................................................... | 20 |
| Filter Settings .................................................................................. | 22 |
| Share Bus Settings........................................................................... | 24 |
| General settings .............................................................................. | 25 |
| Flag Settings .................................................................................... | 27 |
| Monitor............................................................................................ | 30 |
| Flags and Power Monitoring......................................................... | 32 |

## GUI CONTROLS LINK

## Table 1. Referring to Figure 2

<!-- image -->

<!-- image -->

Figure 2.

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| 'USB to I2C interface' Number |  |  |  | This number shows the last three digits of the ''USB to I2C interface'' connected to ADP1043A. This number is also physically printed on the ''USB to I2C Interface'' | 1 |
| ADP1043AAddress |  |  |  | This number shows the address of ADP1043A the GUI is connected to. | 2 |
| Communication link |  |  |  | This animated indicator shows if the GUI is communicating withADP1043A | 3 |
| Scan |  |  |  | The GUI scans for all the ADP1043A connected to the computer. This helps in connecting and disconnecting devices once the GUI is already running. | 4 |
| Save/Load Options |  |  |  | This control opens the Tools window | 5 |
| Dashboard |  |  |  | This control opens the Dashboard window | 6 |
| Update EEPROM | 0x5E 0x7B | [7:0] | W | This control writes the contents of the registers to the EEPROM ofADP1043A This is done by writing 0h twitce to register 0x5E, followed by writing 0h to 0x7B, | 7 |
| Spy |  |  |  | This control opens the Spy window | 8 |

## STRUCTURAL NAVIGATION

<!-- image -->

Figure 3.

| No. | Name | REG | Bits | Description |
| - | - | - | - | - |
| Device -Window Info 1 |  |  |  | This indicator shows the device address and the window name of the window which is currently open |
| Structural Navigation 2 |  |  |  | If you have only one device connected to the GUI, then clicking on the buttons opens the respective windows. If you have multiple devices connected, then clicking on the buttons opens the window for the device selected in the ''Link'' section shown above in Figure 2 |

## Table 2. Referring to Figure 3

## EVAL-ADP1043A-GUI-RG

## WINDOWS NAVIGATION

<!-- image -->

## Table 3. Referring to Figure 4

Figure 4.

| No. Name | REG | Bits | R/W | Description |
| - | - | - | - | - |
| Arrows 1 |  |  |  | The arrows move the tabs in the respective directions |
| Tabs 2 |  |  |  | The tabs open the window whose name and device address is displayed on it |

## TOOLS

<!-- image -->

Figure 5.

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| Save Register Settings |  |  |  | This control saves the contents of the register map of the device selected in the ''Link'' section shown above in Figure 2, to a'.43r'file | 1 |
| Load register Settings |  |  |  | This control loads the contents of the register map to the device selected in the ''Link'' section shown above in Figure 2, from a'.43r'file | 2 |
| Save Board Settings |  |  |  | This control saves the information about the extrenal components required by the GUI to a'.43b'file | 3 |
| Load Board Settings |  |  |  | This control loads the information about the extrenal components required by the GUI from a'.43b'file | 4 |
| Update GUI |  |  |  | This control connects to'www.analog.com'and redirects you to the page which has the latest version of the GUI | 5 |
| Reference Guide |  |  |  | This control opens the GUI Reference Guide | 6 |

## Table 4. Referring to Figure 5

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## DASHBOARD

<!-- image -->

Figure 6.

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
|  | 0x2C | [5] | W | This control turns ONor OFF the PSON control signal when Software PSON is selected. | PSON 1 |
| VS1 | 0x15 | [15:4] | R | This value displays the voltage measured at the VS1 pin and scaled using the R1 and R2 values entered by the user. | 2 |
| VS3 3 | 0x17 | [15:4] | R | This value R1 and R2 values entered | displays the voltage measured at the VS3 pin and scaled using the by the user. |
| CS2 4 | 0x18 | [15:4] | R | This | value displays the output current. The CS2ADC gives a value corresponding to the voltage drop across the CS2 pins, using the Rsense resistance value, the software calculates the output current and is scaled using the CS2 Nominal Voltage Setting |
| Power Supply | 0x00 | [7] | R | Red = Power supply is off. All PWMoutputs are disabled. This bit stays high until a PS ONis performed. | 5 |
| Sync Rectifiers | 0x00 | [3] | R | Red = Sync rects are disabled. This flag is enabled when any of these three cases is true: | 6 |
| OrFET | 0x00 | [6] | R | Red = OrFET signal at the GATE pin (Pin 16) is off. | control 7 |

## Table 5. Referring to Figure 6.

## EVAL-ADP1043A-GUI-RG

## SETUP

<!-- image -->

Figure 7.

| No. | Name | REG | Bits R/W | Description |
| - | - | - | - | - |
| External Components High-Side 1 2 | Current 0x24 | [7] | W | These external components values are entered by the user, which helps the GUI in calculating scale factors, full loop phase and gain response of the system. The user can also select various other options like topology for display purposes The user can select between High-Side or Low-Side Current Sensing by clicking |
| ADP1043ASetup Blocks 3 |  |  |  | The grey block representsADP1043Aand the blue blocks represent the various setup blocks of theADP1043A. These blue blocks can be clicked to open the corresponding window for settings |
| Resonant Mode 4 | 0x40 | [7:0] | W | The user can select between Resonant Mode or other topologies by clicking on |

## Table 6. Referring to Figure 7

<!-- image -->

<!-- image -->

<!-- image -->

## VOLTAGE SETTINGS

Figure 8.

<!-- image -->

Table 7. Referring to Figure 8.

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| VS1 Trim Value | 0x38 | [7:0] | W | This sets the amount of gain trim that is applied to theVS1ADC reading. This control trims the voltage at the VS1 pin for external resistor tolerances. This control is trimmed until the VS1 Value indicator displays the desired 2 | 1 |
| VS1 Value | 0x15 | [15:4] | R | This value displays the voltage measured at the VS1 pin and scaled using the resistor values entered by the user in the Setup Window. | 2 |
| VS2 Trim Value | 0x39 | [7:0] | W | This sets the amount of gain trim that is applied to the VS2 ADCreading. This control trims the voltage at the VS2 pin for external resistor tolerances. This | 3 |
| VS2 Value | 0x16 | [15:4] | R | This value displays the voltage measured at the VS2 pin and scaled using the resistor values entered by the user in the Setup Window. | 4 |
| VS3 Trim Value | 0x3A | [7:0] | W | This sets the amount of gain trim that is applied to theVS3ADC reading. This control trims the voltage at the VS3 pin for external resistor tolerances. This | 5 |
| Output Voltage Setting | 0x31 | [7:0] | W | This control is used to change the output voltage. It is programmable from 0%to 155% of nominal voltage. | 6 |

## EVAL-ADP1043A-GUI-RG

## EVAL-ADP1043A-GUI-RG

## Table 8. Referring to Figure 8.

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## Preliminary Technical Data

| No. Name | REG | Bits | R/W | Description |
| - | - | - | - | - |
| VS3 Value 7 | 0x17 [15:4] |  | R | This value displays the voltage measured at the VS3 pin and scaled using the resistor values entered by the user in the Setup Window. |
| Auto Trim VS1, VS2 and VS3 8 |  |  |  | Follow the three steps mentioned in the ''Voltage Trim Procedure'', to trim VS3. Then click on this button to Auto-Trim VS1 and VS2 |
| VS1 OVPSetting 9 | 0x32 | [7:3] | W | Local overvoltage limit. This range is programmable from 107.7% to 145.3% of the nominal VS1 voltage. 0x00 corresponds to 108.5%. Each LSB results in an increase of 1.21%. |
| VS1 OV Debounce 10 | 0x32 | [1:0] | W | Delay before setting the OVP Flag |
| VS1 UVP Setting 11 | 0x34 | [6:0] | W | This control sets the UVP limit. The range is programmable from 0%to 155% of the nominal VS1 voltage. Each LSB increases the voltage by 155% / 128 = 1.21% |
| VS3 OVPSetting 12 | 0x33 | [7:3] | W | Local overvoltage limit. This range is programmable from 107.7% to 145.3% of the nominal VS3 voltage. 0x00 corresponds to 107.7%. Each LSB results in an increase of 1.21%. |
| VS3 OV Debounce 13 | 0x33 | [1:0] | W | Delay before setting the OVP Flag |
| Load OVP(VS2 or VS3) Action Timing 14 | 0x09 | [1:0] [3] | W W | This control sets the action that theADP1043Aneeds to take once the flag is set. This control sets a debounce between the flag being set and the action that the |
| Line Impedance Action Timing 15 | 0x0C | [1:0] [3] | W W | This control sets the action that theADP1043Aneeds to take once the flag is set. This control sets a debounce between the flag being set and the action that the ADP1043Aneeds to take. |
| Local OVP(VS1) Action Timing Resolve Issue 16 | 0x0A | [5:4] [7] [6] | W W W | This control sets the action that theADP1043Aneeds to take once the flag is set. This control sets a debounce between the flag being set and the action that the ADP1043Aneeds to take. This control selects whether to re-enableADP1043Aor remain disabled after the flag is set. |
| Local UVP (VS1) Action Timing 17 | 0x0B | [1:0] [3] [2] | W W | This control sets the action that theADP1043Aneeds to take once the flag is set. This control sets a debounce between the flag being set and the action that the ADP1043Aneeds to take. This control selects whether to re-enableADP1043Aor remain disabled after the |
| Resolve Issue 18 |  | [2] | W | flag is set. |
| Regulate with VS3 at times | 0x33 |  | W | Set the regulating point to VS3 at all times. (If not set, then theADP1043Auses the VS1 voltage as the regulating point during soft-start) |

## ORFET SETTINGS

<!-- image -->

Figure 9.

| No. | Name | REG | Bits R/W | Description |
| - | - | - | - | - |
| OrFET Enable Threshold 1 | 0x30 | [5:4] | W | This control programs the voltage difference between VS1 and VS2 before the OrFET is enabled. |
| Fast OrFETThreshold 2 | 0x30 | [3:2] | W | This control programs the threshold voltage difference between CS2+ and CS2- at which the OrFET is disabled. |
| Debounce 3 | 0x30 | [1] | W | This control determines the debounce on the fast OrFET control before it disables the OrFET. |
| Fast OrFET Enabled | 0x30 | [0] | W | This switch enables or disable Fast OrFET 4 |
| Accurate OrFET Threshold 5 | 0x30 | [7:6] | W | This control programs the voltage difference between CS2+ and CS2- at which the Reverse Voltage flag is set. |
| Reverse Voltage (Accurate OrFET Threshold) Action 6 | 0x0C | [5:4] | W | This control sets the action that the ADP1043A needs to take once the flag is set. |
| Timing |  | [7] | W | This control sets a debounce between the flag being set and the action that the ADP1043A needs to take. |
| Resolve Issue |  | [6] | W | This control selects whether to re-enable ADP1043A or remain disabled after the flag is set. |

## Table 9. Referring to Figure 9.

## EVAL-ADP1043A-GUI-RG

## EVAL-ADP1043A-GUI-RG

<!-- image -->

## Preliminary Technical Data

| Table 10. Referring to Figure 9 | Table 10. Referring to Figure 9 | Table 10. Referring to Figure 9 | Table 10. Referring to Figure 9 | Table 10. Referring to Figure 9 | Table 10. Referring to Figure 9 |
| - | - | - | - | - | - |
| No. | Name | REG | Bits | R/W | Description |
| 7 | Gate Polarity | 0x2D | [1] | W | This switch sets the polarity of the OrFET Gate control pin |

## CS1 SETTINGS

Figure 10.

<!-- image -->

Table 11. Referring to Figure 10

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| Auto Trim |  |  |  | This control is used to start the CS1 automatic trimming routine | 1 |
|  | 0x27 | [5] | W | Enabling this checkbox enables current balance for the main transformer (used for full-bridge configurations). This value introduces extra modulation on the OUTB and OUTD modulating waveforms to give current balance in both | Enabled 2 |
| Trim Value | 0x21 | [7:0] | W | This control trims the voltage at the CS1 pin for external resistor and transformer tolerances. This control is trimmed until the CS1Value indicator displays the 10 | 3 |
| CS1 Value | 0x13 | [15:4] | R | This value displays the current measured on the primary side. The CS1ADC gives a value corresponding to the voltage on the CS1 pin, using the resistance value, the software calculates the current at that pin and then scales it using the N1:N2 | 4 |
| CS1Accurate OCPLimit | 0x22 | [4:0] | W | This control programs the CS1 accurate OCPthreshold. The digital word that is output from the CS1ADC is compared with this threshold setting. If the CS1ADC | 5 |
| Accurate OCPOFF Delay | 0x0E | [4:2] | R | This control displays the debounce time before the OCPCS2 flag is set. | 6 |

## EVAL-ADP1043A-GUI-RG

## EVAL-ADP1043A-GUI-RG

## Table 12. Referring to Figure 10

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## Preliminary Technical Data

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| Fast OCPBypass 7 | 0x27 | [4] | W |  | Disabling this switch means that the FLAGIN pin is used for CS1 OCP instead of the CS1 pin. Enabling it means that the Fast OCP comparator is used. |
| Blanking 8 | 0x22 | [7:5] | W |  | This control determines the blanking time for CS1 before fast OCP is enabled. This time is measured from the start of a switching cycle. It is synchronized with the rising edge of OUTB and OUTD. If regulating using OUTAUX, it is synchronized with the rising edge of OUTAUX. |
| Debounce 9 | 0x27 | [7:6] | R |  | This control displays the CS1 debounce value. This is the minimum time that the CS1 signal must be constantly above the fast OCP limit before it shuts down the PWMs. Once this happens, all PWM's are disabled for the remainder of the switching cycle. |
| Timeout 10 | 0x27 | [1:0] |  | W | If the CS1 Fast OCP comparator is set, all PWM's are immediately disabled for the remainder of the switching cycle. The PWM's resume as normal at the beginning of the next switching cycle. This sets the number of consecutive switching cycles where the comparator is set before the CS1 FAST OCP flag is set. |
| Leading Edge Blanking 11 | 0x27 | [2] |  | R/W | Setting this switch to ''Blanking'' means that the current spike at the beginning of each CS1 reading is ignored by the VS Balance circuit |
| VS Balance on SR PWMs 12 | 0x52 | [1] |  | R/W | Enabling this switch means that the VSBalance circuit will also modulate SR1 and SR2, along with OUTB and OUTD. When set, it is the rising edge of SR1 and SR2 that the VSBalance modulation is applied to. |
| Gain 13 | 0x28 | [1:0] |  | R/W | If the CS1 Fast OCP comparator is set, all PWM's are immediately disabled for the remainder of the switching cycle. The PWM's resume as normal at the beginning of the next switching cycle. This sets the number of consecutive switching cycles where the comparator is set before the CS1 FAST OCP flag is set. |
| Flag-In Polarity 14 | 0x2D | [2] |  | W | This switch sets the polarity of the FlagIN input pin |
| CS1 Fast OCP Action 15 | 0x08 | [5:4] |  | W | This control sets the action that the ADP1043A performs once this flag is set. |
| Resolve Issue | 0x08 | [6] [1:0] |  | W W | This sets whether to re-enable or remain disabled after the flag is set. control sets the action that the ADP1043A needs to take once the flag is |
| CS1Accurate OCP Action Timing 16 | 0x08 | 0x0E [3] [4:2] |  | W | This set. This control sets a debounce between the flag being set and the action that the ADP1043A needs to take. |
| Resolve Issue CS1 17 |  | [2] |  | W | This control selects whether to re-enable ADP1043A or remain disabled after the flag is set. |
| Input Type |  |  |  |  | This switch lets you specify the type of signal the CS1 pin is seeing. This value is used then used to accurately calculate CS1 value |

## CS2 SETTINGS

<!-- image -->

Figure 11.

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| Auto Trim |  |  |  | This control is used to start the CS1 automatic trimming routine | 1 |
| CS2 Nominal Voltage | 0x23 | [7:6] | W | This control sets the nominal full-load voltage drop across the sense resistor | 2 |
| Offset Trim | 0x24 | [6:0] | W | This control calibrates the secondary side (CS2) current sense common-mode error. It calibrates for errors in the resistor divider network. | 3 |
| Digital Offset Trim | 0x25 | [7:0] | W | This control is used to calibrate the CS2 value that is read in Register 0x18 | 4 |
| Gain Trim | 0x23 | [5:0] | W | This control calibrates the secondary side (CS2) current sense gain. It calibrates for errors in the sense resistor. | 5 |
| CS2 Value | 0x18 | [15:4] | R | This value displays the output current. The CS2ADC gives a value corresponding to the voltage drop across the CS2 pins, using the Rsense resistance value, the | 6 |
| CS2Accurate OCPLimit | 0x26 | [7:0] | W | This control programs the CS2 OCPthreshold. The digital word that is output from the CS2ADC is compared with this threshold setting. If the CS2ADC reading | 7 |

## Table 13. Referring to Figure 11.

## Table 14. Referring to Figure 11.

No.

Name REG

Bits R/W

Description

## EVAL-ADP1043A-GUI-RG

## EVAL-ADP1043A-GUI-RG

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## Preliminary Technical Data

|  | Accurate OCPOFF Delay | 0x0E | [4:2] | R | This control displays the debounce before the OCP CS2 flag is set. |
| - | - | - | - | - | - |
| CS2Accurate OCP Action | 0x09 | [5:4] | W | This control sets the action that the ADP1043A needs to take once the flag is set. | 9 |
| Timing | 0x09 0x0E | [7] [4:2] | W | This control sets a | debounce between the flag being set and the action that the ADP1043A needs to take. |
| Resolve Issue |  | [6] | W |  | This control selects whether to re-enableADP1043Aor remain disabled after the flag is set. |
| Load Line Setting | 0x36 | [2:0] | W | This control sets the impedance for the Load Line Setting | 10 |
| Load Line Enable | 0x36 | [3] | W | This voltage | switch enables or disables the load line. This sets how much the output decreases from nominal at full load. For example, a 12V system, programmed with an 8%load-line means that the output voltage will vary from 12V at no load to 11.04V at 100% load. 11 |
| Light Load Current Threshold | 0x3B | [2:0] | W | This control Rectifier | sets the load current limit on the CS2 ADC below which the Sync (SR1 and SR2) outputs are disabled. This value also determines the point at which the power supply goes into DCMmode. Below this limit, the DCMfilter registers are used. Above this limit, the CCMfilter registers are used. This value is programmable from 0 to 46mV of the CS2 ADC . There is an 8mV hysteresis on 12 |
| Constant Current Mode | 0x27 | [3] | W | This switch is used to enable constant current mode | 13 |
| Disable OUT'X' | 0x3B | [7:3] | W | Enabling disabled | this checkbox means that the corresponding output will also be if the load current drops below the Light Load Current threshold. 14 |

## REGISTER ACCESS

<!-- image -->

Figure 12.

| No. | Name | Bits | R/W | REG Description |
| - | - | - | - | - |
| Register Map | 0x00 - 0x7E |  | This control displays the complete ADP1043A register map, Selecting any particular register will display the data contained in that register, and will allow this register to be read and written to. | 1 |
| Register Details |  |  | These set of indicators display the selected register's (selected in ) Command Name, Code and its value in hexadecimal and decimal formats. 1 | 2 |
| Bit Display |  |  | This control / indicator displays the current value of the selected register, and can be modified by clicking on the individual bits. | 3 |
| Read |  |  | This control reads the value of the register selected by control 1 | 4 |
| Write |  |  | This control writes the value to the register selected by control 1 | 5 |
| Continuous Read |  |  | If this checkbox is enabled then the GUI will continuously read the value of the register selected in control 1 | 6 |
| DisableAutomatic Read- Back |  |  | The GUI automatically does a read operation after a write operation to verify if the write operation was successful. Enabling this checkbox disables this automatic read-back feature. | 7 |
| Description |  |  | This indicator displays the description of the selected register | 8 |

## Table 15. Referring to Figure 12.

## EVAL-ADP1043A-GUI-RG

## TOPOLOGY PWM AND SR SETUP GENERAL

<!-- image -->

## Table 16. Referring to Figure 13.

Figure 13.

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| Disable'XXXXX' | 0x5D | [7:1] |  | Enabling this checkbox disables the corresponding output | 1 |
| T'X'< 2 |  |  |  | This Control increases or decreases the corresponding edge timing in 5ns steps | > |
| PWMEdges 3 | 0x41 0x43 0x45 0x47 0x49 0x4B 0x4D 0x4F 0x51 0x53 0x55 0x57 0x59 0x5B | [7:0] | W |  | Both the rising and falling PWMedges can be clicked on and dragged to move to the desired position to set the positive and negative edge timings |

## Preliminary Technical Data

## Table 17. Referring to Figure 13.

<!-- image -->

## EVAL-ADP1043A-GUI-RG

<!-- image -->

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| Modulation Limits Box |  |  |  | These boxes display the modulation limits for that edge. These are set using controls . Changing the limits will be displayed here. 9 10 11 | 4 |
| Timings |  |  |  | These indicators display the positive and negative edge timings set by controls 2 3 | 5 |
| PWMSettings |  |  |  | This control lets a user select between the settings stored in the part, orADI recommended settings for the selected topology | 6 |
| PWMFrequency | 0x40 | [5:0] | W | This control sets the switching frequency of OUTA, OUTB, OUTC, OUTD, SR1, SR2. | 7 |
| AUX PWMFrequency | 0x3F | [5:0] | W | This control sets the switching frequency of the OUTAUX signal | 8 |
| PWMFull-Bridge Mode Enabled | 0x2E | [7] | W | Enable this control when operating in full-bridge mode. This mode distributes the modulation equally between two PWMs instead of one. It affects the modulation high limit and the modulation low limit settings. | 9 |
| Modulation High Limit | 0x2E | [6:4] | W | This control sets the maximum allowed modulation that will be applied to a PWM. The value is a percentage of the switching period. Changes here will be displayed in | 10 |
| Modulation Low Limit | 0x2E | [1:0] | W | This control sets the minimum allowed modulation that will be applied to a PWM. If the modulation calculated is to be lower than this limit, pulse skipping 12 | 11 |
| Pulse Skipping Enabled | 0x2E | [2] | W | Enabling this checkbox enables pulse skipping mode. If the ADP1043A requires a duty cycle lower than the Modulation Low Limit, pulse skipping will be enabled. | 12 |
| Regulate with OUTAUX | 0x5C | [1] | W | If this checkbox is enabled then control loop PWMmodulation is regulated by OUTAUX. The CS1 blanking signal is synchronized with OUTAUX | 13 |
| Timings |  |  |  | Select any two edges using these controls. The difference between these edges is calculated in 15 | 14 |
| Time Display |  |  |  | This indicator displays the requested difference in times between the edges selected by controllers 14 | 15 |
| Apply Settings |  |  |  | This control programs all the PWMsettings to the part and then writes to bit 0 of register 0x5D. This bit latches in all registers from Address 0x40 to Address 0x5D. This is to prevent the PWMtiming from being temporarily incorrect, if changing PWMtiming while the power supply is on. | 16 |
| Reset |  |  |  | This button loads the settings programmed in the ADP1043A connected to the software | 17 |

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## EVAL-ADP1043A-GUI-RG

## MODULATING EDGES

<!-- image -->

Figure 14.

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| Modulation onT'X'Edge 1 | 0x42 0x44 0x46 0x48 0x4A 0x4C 0x4E 0x50 0x52 0x54 0x56 0x58 0x5A 0x5C | [3] |  | W | Enabling this checkbox enables modulation on the corresponding edge |

## Table 18. Referring to Figure 14.

## Preliminary Technical Data

## ADAPTIVE DEAD TIME

<!-- image -->

Figure 15.

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| Dead TimeThreshold | 0x68 | [2:0] | W | This value determines the adaptive dead time threshold. Below this load current, the offsets from Register 0x69 to Register 0x6F will be introduced. | 1 |
| D'X'(ns) | 0x69 0x6A 0x6B 0x6C 0x6D 0x6E 0x6F | [7:0] | W | This control sets the offset from the nominal timing for the corresponding edge and output | 2 |
| T'X' |  |  |  | This indicator displays then new time for the edge after adding or subtracting the offset to the nominal time | 3 |

## Table 19. Referring to Figure 15.

## EVAL-ADP1043A-GUI-RG

## EVAL-ADP1043A-GUI-RG

## RESONANT MODE

<!-- image -->

Figure 16.

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| Disable'XXXXX' | 0x5D | [7:1] |  | Enabling this checkbox disables the corresponding output | 1 |
| T'X'< |  |  |  | This Control increases or decreases the corresponding edge timing in 5ns steps | > 2 |
| PWMEdges 3 | 0x41 0x43 0x45 0x47 0x49 0x4B 0x4D 0x4F 0x51 0x53 0x55 0x57 0x59 0x5B | [7:0] | W | Both | the rising and falling PWMedges can be clicked on and dragged to move to the desired position to set the positive and negative edge timings |

## Table 20. Referring to Figure 16.

## Preliminary Technical Data

## Table 21. Referring to Figure 13.

## EVAL-ADP1043A-GUI-RG

<!-- image -->

<!-- image -->

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| Arrows |  |  |  | These arrows display the time between the nominal value and the location where the edge is set | 4 |
| Timings |  |  |  | These indicators display the positive and negative edge timings set by controls 2 3 | 5 |
| PWMSettings |  |  |  | This control lets a user select between the settings stored in the part, orADI recommended settings for the selected topology | 6 |
| MAXFrequency | 0x46 0x48 | [7:0] [7:4] | W | This control sets the maximum switching frequency of OUTA, OUTB, OUTC, OUTD, SR1, SR2. | 7 |
| MIN Frequency | 0x42 0x44 | [7:0] [7:4] | W | This control sets the minimum switching frequency of OUTA, OUTB, OUTC, OUTD, SR1, SR2. | 8 |
| AUX PWMFrequency | 0x3F | [5:0] | W | This control sets the switching frequency of the OUTAUX signal | 9 |
| Enable Burst Mode | 0x4A | [6] | W | These bits enable burst mode when the desired switching frequency for regulation is higher than the threshold set in 12 | 10 |
| During Soft-Start | 0x4A | [7] | W | These bits enable burst mode when the desired switching frequency for regulation is higher than the threshold set in during soft-start | 11 |
| Threshold to enter Burst Mode | 0x4A | [5:0] | W | This control sets the frequency at which the part enter burst mode | 12 |
| Timings 13 |  |  |  | Select any two edges using these controls. The difference between these is calculated in 15 | edges |
| Time |  |  |  | This indicator displays the requested difference in times between the edges selected by controllers 14 | Display 14 |
| Apply Settings 15 |  |  |  | This control programs register 0x5D. This bit latches in all registers from Address 0x40 to Address This is to prevent | all the PWMsettings to the part and then writes to bit 0 of 0x5D. the PWMtiming from being temporarily incorrect, if changing PWMtiming while the power supply is on. |
| Reset 16 |  |  |  | button loads the settings programmed in the ADP1043A connected to the | This software |

<!-- image -->

<!-- image -->

## FILTER SETTINGS

<!-- image -->

Figure 17.

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| Low Frequency Gain | 0x60 0x64 | [5:0] | R | This indicator displays the low frequency gain of the loop response. Programmable over a20 dB range. It has a resolution of 0.3dB. (0x60 is for | 1 |
| High Frequency Gain | 0x63 0x67 | [5:0] | R | This indicator displays the high frequency gain of the loop response. (0x63 is for Normal Mode and 0x67 is for Light-Load Mode) | 2 |
| Zero Frequency | 0x61 0x65 | [5:0] | R | This indicator displays the position of the final zero. (0x61 is for Normal Mode and 0x65 is for Light-Load Mode) | 3 |
| Pole Frequency | 0x62 0x66 | [5:0] | W | This indicator displays the position of the final pole. (0x62 is for Normal Mode and 0x66 is for Light-Load Mode) | 4 |
| Settings Radio Buttons |  |  |  | These radio buttons selcet between the Light Load Mode Settings and Normal Mode Settings | 5 |
| Loop Filter Gain Cross- over Frequency |  |  |  | This indicator displays the full loop filter Gain Cross-over Frequency | 6 |
| Loop Filter Phase Margin |  |  |  | This indicator displays the full loop phase margin for the power supply | 7 |
| Loop Filter Phase Cross- over Frequency |  |  |  | This indicator displays the full loop filter phase Cross-over Frequency | 8 |
| Loop Filter Gain Margin |  |  |  | This indicator displays the full loop gain margin for the power supply | 9 |

## Table 22. Referring to Figure 17.

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## Preliminary Technical Data

## Table 23. Referring to Figure 17.

## EVAL-ADP1043A-GUI-RG

|  | Name | REG | Bits R/W | No. Description |
| - | - | - | - | - |
| Enable Plot |  |  |  | If the checkbox is enabled then the corresponding plot is plotted on the graph 10 |
| Green Dot 1 | 0x60 0x64 | [5:0] | R | The green dot can be moved left or right, and this in turn sets the low frequency gain of the loop response. Programmable over a20 dB range. It has a resolution of 0.3dB. (0x60 is for Normal Mode and 0x64 is for Light-Load Mode) 11 |
| Green Dot | 0x61 0x65 | [5:0] | R | The green dot can memoved left or right and is used to set the Zero Frequency (0x61 is for Normal Mode and 0x65 is for Light-Load Mode) 12 |
| Red Dot | 0x63 0x67 0x62 0x66 | [5:0] | R | The red dot can be moved left, right, up or down, which sets the high frequency gain of the loop response. (0x63 is for Normal Mode and 0x67 is for Light-Load Mode). It is also used to set the pole frequency(0x62 is for Normal Mode and 0x66 is for Light-Load Mode) 13 |
| Apply Settings |  |  |  | This control programs all the above values to the corresponding registers and bits . 14 |

## EVAL-ADP1043A-GUI-RG

## SHARE BUS SETTINGS

<!-- image -->

Figure 18.

| No. | Name | REG | Bits R/W | Description |
| - | - | - | - | - |
| Share Bus Bandwidth 1 | 0x29 | [2:0] | W | This control sets the share bus bandwidth |
| Current Sensing options for Current Sharing 2 | 0x29 | [3] | W | This switch selects between CS1 and CS2 sensing, the selected ADC is used for performing current sharing. |
| Power Supplies 3 | 0x2A | [7:4] | W | This determines how much a Master reduces his output voltage to maintain current sharing. |
| Current Share Difference between master and slave 4 | 0x2A | [3:0] | W | This determines how close a Slave tries to match the current of the Master device. The higher the setting, the larger the distance that satisfies the current sharing criteria |
| Current Sensing Type 5 | 0x29 | [4] | W | Setting this switch to analog will result in the Current SenseADC reading coming directly out on the ShareO pin. This bitstream can be used for analog current sharing. Setting this switch to digital will result in the Digital Share Bus signal coming out on the ShareO pin. This can be used for digital current sharing. |
| Share Bus Action Timing 6 | 0x0D | [5:4] | W | This control sets the action that theADP1043Aneeds to take once the flag is set. |
|  |  | [7] | W | This control sets a debounce between the flag being set and the action that the ADP1043Aneeds to take. |
| Resolve Issue |  | [6] | W | This control selects whether to re-enableADP1043Aor remain disabled after the flag is set. |

## Table 24. Referring to Figure 18.

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## GENERAL SETTINGS

Figure 19.

<!-- image -->

Table 25. Referring to Figure 19.

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| Trim | 0x2B | [4:0] | W | This control calibrates the RTD ADC gain. It calibrates for errors in the ADC. This trim allows ±12% trim to be realized. | 1 |
| OTPThreshold | 0x2F | [7:0] | W | This is the value that is compared to the RTD ADC reading. If the RTD ADC reading is lower than the threshold set here, then the OTP flag is set. (The reason that the flag is set below the threshold is that using an NTC causes the reading to decrease as the temperature increases). Each LSB corresponds typically to an increased OTP threshold of 3 mV. Note that the RTD ADC range is 0 V to 1.58V, and that the OTP threshold is 0 V to 765 mV. There is a hysteresis of 12mV on the | 2 |
| PGOOD ON/OFF Debounce | 0x2D | [7:4] | W | At startup, there is a delay before PGOOD1 is enabled. PGOOD1 is not enabled until a period of time after the following signals are all within normal limits: ACSNS, OCP CS1, OCP CS2, VS1 OVP,VS2 OVP, and UVP. When PSON is disabled, there is a delay before PGOOD1 is disabled. This delay is programmed using this | 3 |
| Soft Stop | 0x2C | [2] | W | This control is used to enable or disable the Soft-Stop feature | 4 |
| Soft Start Ramp Rate | 0x2C | [1:0] | W | This control is used to set the rise time of the Soft-Start ramp | 5 |
| PS_ON Delay Time | 0x2C | [4:3] | W | This control sets the time from when the PS_ON signal is set to when the soft- start begins. | 6 |

## EVAL-ADP1043A-GUI-RG

## EVAL-ADP1043A-GUI-RG

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## Preliminary Technical Data

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| PSON | 0x2C | [5] | W | This control turns ONor OFF the PSON control signal when Software PSON is selected. | 7 |
| PSONType | 0x2C | [7:6] | W | This control selects between the different Software and Hardware PSON options. | 8 |
| Neglect Flags being ignored by PGOOD2 | 0x2D | [3] | W | 0 =Any flag can set the PGOOD2 pin 1 =Any flag that is not Ignored can set the PGood2 pin. | 9 |
| PSON Polarity | 0x2D | [0] | W | This control sets the polarity of the PSON input pin: If Inverted then low = on | 10 |
| Enable SR Soft-Start | 0x54 | [0] | W | Setting this means that the SR signals will have a soft-start function | 11 |
| SR Soft-Start Always | 0x54 | [1] | W | Checked = SR signals will soft-start every time they are enabled. | 12 |
| Soft-Start Filter Setting | 0x5F | [1:0] | W | This control determines the bandwidth of the low pass digital filter that is used during soft-start | 13 |
| Blank SR During Soft Start | 0x0F | [7] | W | Setting this checkbox means that SR is ignored until the end of the soft-start ramp time. | 14 |
| Temperature 15 | 0x1A | [15:4] | R | This value displays the temperature in degrees Celsius, which is converted from | the voltage measured at the RTD pin. |
| OTP Action 16 | 0x0B | [5:4] | W | This control sets the action that theADP1043Aneeds to take once the flag is | set. |
| Timing |  | [7] | W |  | This control sets a debounce between the flag being set and the action that the ADP1043Aneeds to take. |
| Resolve Issue |  | [6] | W |  | This control selects whether to re-enableADP1043Aor remain disabled after the flag is set. |

## FLAG SETTINGS

<!-- image -->

Figure 20.

| No. | Name | REG Bits | R/W | Description |
| - | - | - | - | - |
| CS1 FastOCP 1 | 0x08 | [5:4] | W | This control sets the action that the ADP1043A performs once this flag is set. |
| Timing | 0x08 0x27 | [7] [7:6] | W | This sets the debounce between the flag being set and the action. |
| Resolve Issue |  | [6] | W | This sets whether to re-enable or remain disabled after the flag is set. |
| CS1AccurateOCP Action 2 | 0x08 | [1:0] | W | This control sets the action that the ADP1043A needs to take once the flag is set. |
| Timing | 0x08 0x0E | [3] [4:2] | W | This control sets a debounce between the flag being set and the action that the ADP1043A needs to take. |
| Resolve Issue |  | [2] | W | This control selects whether to re-enableADP1043Aor remain disabled after the flag is set. |
| CS2AccurateOCP 3 | 0x09 | [5:4] | W | This control sets the action that the ADP1043A needs to take once the flag is set. |
| Timing | 0x09 0x0E | [7] [4:2] | W | This control sets a debounce between the flag being set and the action that the ADP1043A needs to take. |
| Resolve Issue |  | [6] | W | This control selects whether to re-enableADP1043Aor remain disabled after the flag is set. |

## Table 27. Referring to Figure 20.

## EVAL-ADP1043A-GUI-RG

Table 28. Referring to Figure 20.

<!-- image -->

<!-- image -->

<!-- image -->

| No. | Name | REG Bits | R/W | Description |
| - | - | - | - | - |
| Line 4 | impedance | 0x0C [1:0] | W | This control sets the action that the ADP1043A needs to take once the flag is set. |
| Action Timing |  | [3] | W | This control sets a debounce between the flag being set and the action that the ADP1043A needs to take. |
| Resolve Issue |  | [2] | W | This control selects whether to re-enableADP1043Aor remain disabled after the flag is set. |
| UVP 5 | 0x0B | [1:0] | W | This control sets the action that the ADP1043A needs to take once the flag is set. |
| Timing |  | [3] | W | This control sets a debounce between the flag being set and the action that the ADP1043A needs to take. |
| Resolve Issue |  | [2] | W | This control selects whether to re-enableADP1043Aor remain disabled after the flag is set. |
| Reverse Voltage (Accurate OrFET 6 | 0x0C | [5:4] | W | This control sets the action that the ADP1043A needs to take once the flag is set. |
| Timing |  | [7] | W | This control sets a debounce between the flag being set and the action that the ADP1043A needs to take. |
| Resolve Issue |  | [6] | W | This control selects whether to re-enableADP1043Aor remain disabled after the flag is set. |
| Load OVP(VS2 orVS3) 7 | 0x09 | [1:0] | W | This control sets the action that the ADP1043A needs to take once the flag is set. |
| Timing |  | [3] | W | This control sets a debounce between the flag being set and the action that the ADP1043A needs to take. |
| Resolve Issue |  | [2] | W | This control selects whether to re-enableADP1043Aor remain disabled after the flag is set. |
| Local OVP(VS1) 8 | 0x0A | [5:4] | W | This control sets the action that the ADP1043A needs to take once the flag is set. |
| Timing |  | [7] | W | This control sets a debounce between the flag being set and the action that the ADP1043A needs to take. |
| Resolve Issue |  | [6] | W | This control selects whether to re-enableADP1043Aor remain disabled after the flag is set. |
| OTP 9 | 0x0B | [5:4] | W | This control sets the action that the ADP1043A needs to take once the flag is set. |
| Timing |  | [7] | W | This control sets a debounce between the flag being set and the action that the ADP1043A needs to take. |
| Resolve Issue |  | [6] | W | This control selects whether to re-enableADP1043Aor remain disabled after the flag is set. |

## Preliminary Technical Data

## Table 29. Referring to Figure 20.

<!-- image -->

## EVAL-ADP1043A-GUI-RG

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| 10 | Share Bus | 0x0D | [5:4] | W | This control sets the action that the ADP1043A needs to take once the flag is set. |
| Timing | Action |  | [7] | W | This control sets a debounce between the flag being set and the action that the ADP1043A needs to take. |
| External (FLAGIN) Action Timing 11 | Flag Input | 0x0A | [1:0] [3] | W W | This control sets the action that the ADP1043A needs to take once the flag is set. This control sets a debounce between the flag being set and the action that the |
| ACSNS Action Timing 12 | Resolve Issue Power Supply Re-Enable | 0x0D | [1:0] [3] [2] [1:0] | W W W W | This control sets the action that the ADP1043A needs to take once the flag is set. This control sets a debounce between the flag being set and the action that the ADP1043A needs to take. This control selects whether to re-enableADP1043Aor remain disabled after the flag is set. This control sets the Power Supply re-enable time |
| Time Timing 14 13 | VDD /VCORE OV | 0x0E | [7] | W | Setting this bit means that theVDD OV andVCORE OV Flags will be ignored This control sets a debounce between the flag being set and the action that the ADP1043A needs to take. |
| Resolve 15 | 0x0E Issue |  | [5] [6] | W W | Setting this bit to 1 means that if the part shuts down, it will download EEPROM contents again before restarting. Setting this bit to 0 means that the part shuts down. It does not download EEPROM. |
| Blank Flag Start | During Soft 0x0F |  | [6:0] | W | Setting this checkbox means that corresponding flag is ignored until the end of the soft-start ramp time. |
| Flag 16 | Shutdown 0x34 |  | [7] | W | This bit is only valid when the OUTAUX is used for regulation. Checked:When any flag decides to shutdown the power supply, OUTAUX PWMis immediately shutdown, and all other PWM's are shutdown at the end of the switching cycle. Un-Checked:When any flag decides to shutdown the power supply, OUTAUX PWMis immediately shutdown, and all other PWM's are also immediately shutdown. |

## MONITOR

<!-- image -->

Figure 21.

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| I/P Voltage |  |  |  | This indicator displays the input voltage calculated by the GUI using the duty cycle, VS3 and the N1:N2 values | 1 |
| I/P Current 2 | 0x13 | [15:4] | R | This value displays the current measured on the primary side. The CS1ADC gives a value corresponding to the voltage on the CS1 pin, using the Rcs1 resistance value, | the software calculates the current at that pin and then scales it using the N1:N2current transformer ratio |
| O/PVoltage | 0x17 | [15:4] | R | This value displays the voltage measured at the VS3 pin and scaled using the R1 and R2 values entered by the user. 1 | 3 |
| O/P 4 | 0x18 | [15:4] | R | This value displays the output current. The CS2ADC gives a value corresponding to the voltage drop across the CS2 pins, using the Rsense resistance value, the | Current |
| VS1 | 0x15 | [15:4] | R | This value displays the voltage measured at the VS1 pin and scaled using the R1 and R2 values entered by the user. | 5 |
|  | 0x16 | [15:4] | R | This value displays the voltage measured at the VS2 pin and scaled using the R1 and R2 values entered by the user. | VS2 6 |
| SR OFF 7 | 0x00 | [3] | R | Red = Sync rects are disabled. This flag is enabled when any of these three cases is true: | • SR1 and SR2 are disabled by the user. • The load current has fallen below the threshold in Register 0x3C. • A flag that was configured to disable the sync rects has been set. |

## Table 30. Referring to Figure 21.

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## Preliminary Technical Data

## Table 31. Referring to Figure 21.

<!-- image -->

<!-- image -->

## EVAL-ADP1043A-GUI-RG

| No. | Name | REG | Bits R/W | Description |
| - | - | - | - | - |
| OrFET 8 | 0x00 | [6] | R | Red = OrFET control signal at the GATE pin (Pin 16) is off. |
| ADP1043AMonitor Blocks 9 |  |  |  | The grey block representsADP1043Aand the blue blocks represent the various monitor blocks of theADP1043A. These blue blocks can be clicked to open the corresponding window for monitor |

## FLAGS AND POWER MONITORING

<!-- image -->

Figure 22.

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| 1 | Power Supply | 0x00 | [7] | R | Red = Power supply is off. All PWMoutputs are disabled. This bit stays high until a PS ONis performed. |
|  | OrFET | 0x00 | [6] | R | Red = OrFET control signal at the GATE pin (Pin 16) is off. |
|  | PGOOD1 Fault | 0x00 | [5] | R | Red = Power-good 1 fault. At least one of the following is out of range: ACSNS, OCP CS1, OCP CS2, VS1 OVP, VS2 OVP, or UVP. |
|  | PGOOD2 Fault | 0x00 | [4] | R | Red = Power-good 2 fault. Any of these flag has been set: Power Supply, OrFET, Fast OCP CS1, OCP CS1, OCP CS2, Voltage Continuity, UVP, Accurate OrFET Disable, V DD UV, V CORE OV, V DD OV, Load OVP, Local OVP, OTP, CRC Fault, EEPROM Unlocked |
|  | SR OFF | 0x00 | [3] | R | Red = Sync rects are disabled. This flag is enabled when any of these three cases is true: • SR1 and SR2 are disabled by the user. • The load current has fallen below the threshold in Register 0x3C. • A flag that was configured to disable the sync rects has been set. |
|  | Fast OCP(CS1) | 0x00 | [2] | R | Red = Fast OCP current is above its Over Current Protection limit. This is a 1.2V threshold on the CS1 pin. Fast OCP is a comparator |
|  | OCPCS1 | 0x00 | [1] | R | Red = CS1 current is above its Accurate Over Current Protection limit |
|  | OCPCS2 | 0x00 | [0] | R | Red = CS2 current is above its Accurate Over Current Protection limit |

## Table 32. Referring to Figure 22.

## Preliminary Technical Data

## Table 33. Referring to Figure 22.

## EVAL-ADP1043A-GUI-RG

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| 2 | Voltage Continuity | 0x01 | [7] | R | Red = Voltage differential between VS1, VS2, VS3 pins is outside limits. Either (VS1 - VS2) > 100 mVor (VS2 - VS3) > 100 mV. |
|  | UVP | 0x01 | [6] | R | Red = VS1 is below its undervoltage limit. |
|  | Accurate OrFET Disable | 0x01 | [5] | R | Red = Reverse voltage across CS2 pins is above limit. This is the Accurate OrFET Reverse Voltage. |
|  | VDD UV | 0x01 | [4] | R | Red = V DD is below limit. |
|  | VCORE OV | 0x01 | [3] | R | Red = 2.5 V V CORE is above limit. |
|  | VDD OV | 0x01 | [2] | R | Red = V DD is above limit. The I2C interface stays functional, but a PS_ON toggle is required to restart the power supply. |
|  | Load OVP | 0x01 | [1] | R | Red = VS2 or VS3 is above its overvoltage limit. |
|  | Local OVP | 0x01 | [0] | R | Red = VS1 is above its overvoltage limit. |
| 3 | OTP | 0x02 | [7] | R | Red = Temperature is above OTP limit. |
|  | Reserved | 0x02 | [6] | R | Reserved |
|  | Share Bus | 0x02 | [5] | R | Red = Current share is outside regulation limit. |
|  | Constant Current | 0x02 | [4] | R | Red = Power supply is operating in constant current mode. |
|  | Reserved | 0x02 | [3] | R | Reserved. |
|  | Line Impedance | 0x02 | [2] | R | Red = Line impedance between VS2 and VS3 is above limit. |
|  | Soft-Start Filter | 0x02 | [1] | R | Red = The Soft-Start Filter is in use |
|  | External Flag | 0x02 | [0] | R | Red = The external flag pin (FLAGIN) is set. |
| 4 | Reserved | 0x03 | [7] | R | Reserved. |
|  | Modulation | 0x03 | [6] | R | Red = Modulation is at either minimum or maximum limit. |
|  | Address | 0x03 | [5] | R | Red = The ADDRESS resistor is not correct. |
|  | Light Load Mode | 0x03 | [4] | R | Red = The system is in Light Load mode. |
|  | Reserved | 0x03 | [3] | R | Reserved. |
|  | ACSNS | 0x03 | [2] | R | Red = The ac sense timing or amplitude is not correct. The AC Sense comparator has not tripped for one switching cycle. |
|  | CRC Fault | 0x03 | [1] | R | Red = The EEPROM contents downloaded are incorrect |
|  | EEPROM Unlocked | 0x03 | [0] | R | Red = The EEPROM is unlocked. |

## EVAL-ADP1043A-GUI-RG

## Table 34. Referring to Figure 22.

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## Preliminary Technical Data

<!-- image -->

| No. | Name | REG | Bits | R/W | Description |
| - | - | - | - | - | - |
| I/P Voltage |  |  |  | This indicator displays the input voltage calculated by the GUI using the duty cycle, VS3 and the N1:N2 values | 5 |
| I/P Current | 0x13 | [15:4] | R | This value displays the current measured on the primary side. The CS1ADC gives a value corresponding to the voltage on the CS1 pin, using the Rcs1 resistance value, the software calculates the current at that pin and then scales it using the | 6 |
| I/P Power |  |  |  | This indicator displays the input power which is calculated using I/P Voltage and I/P Current 1 2 | 7 |
| O/PVoltage | 0x17 | [15:4] | R | This value displays the voltage measured at the VS3 pin and scaled using the R1 and R2 values entered by the user. | 8 |
| O/P Current | 0x18 | [15:4] | R | This value displays the output current. The CS2ADC gives a value corresponding to the voltage drop across the CS2 pins, using the Rsense resistance value, the software calculates the output current and is scaled using the CS2 Nominal | 9 |
| O/P Power |  |  |  | This indicator displays the input power which is calculated using O/PVoltage and O/P Current 2 | 10 |
| VS1 | 0x15 | [15:4] | R | This value displays the voltage measured at the VS1 pin and scaled using the R1 and R2 values entered by the user. | 11 |
| VS2 | 0x16 | [15:4] | R | This value displays the voltage measured at the VS2 pin and scaled using the R1 and R2 values entered by the user. | 12 |
| Temperature | 0x1A | [15:4] | R | This value displays the temperature in degrees Celsius, which is converted from the voltage measured at the RTD pin. | 13 |
| Share Bus | 0x1D | [7:0] | R | This indicator displays share bus voltage information. If the power supply is the master, this register will output zero. | 14 |
| Modulation Value | 0x1E | [7:0] | R | This indicator displays the amount of modulation from 0%to 100% that is being placed on the modulating edges. | 15 |
| Slave / Master | 0x1D | [7:0] | R | This indicator displays if theADP1043Ais in the Master Mode or Slave Mode. | 16 |
| Grey Lines |  |  |  | These grey lines represent the various threshold levels for the indicator it is on. | 17 |
| Get First Flag | 0x10 | [3:0] | R | This button gets the flag that was set first. Restarting the power supply resets this value. Pressing this button also resets the value. | 18 |
| 1st | 0x10 | [3:0] | R | This indicator represents the first flag that was set. | 19 |

<!-- image -->

<!-- image -->

## Preliminary Technical Data

<!-- image -->

EVAL-ADP1043A-GUI-RG