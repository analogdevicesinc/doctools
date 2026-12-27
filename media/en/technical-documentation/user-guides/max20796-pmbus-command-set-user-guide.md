<!-- lastmod 2023-12-05 -->
<!-- image -->

## MAX20796 PMBus Command Set User Guide

UG2170; Rev 0; 12/23

## Abstract

This user guide lists and describes the Power Management Bus (PMBus) commands implemented in the MAX20796 integrated step-down switching regulator. Standard commands from the PMBus specification are not described in detail unless there are deviations from the PMBus specification functionality. Analog Devices, Inc.'s manufacturer-specific commands are fully described in this document.

## Table of Contents

| Introduction .................................................................................................................................5 |  |
| - | - |
| PMBus Communication Protocol.................................................................................................6 |  |
| MAX20796 List of PMBus Commands ......................................................................................10 |  |
| On, Off, and Margin Testing Related Commands......................................................................13 |  |
| OPERATION...............................................................................................................................13 |  |
| ON_OFF_CONFIG......................................................................................................................14 |  |
| Output Voltage Related Commands..........................................................................................15 |  |
| VOUT_MODE..............................................................................................................................15 |  |
| VOUT_COMMAND......................................................................................................................15 |  |
| VOUT_TRIM................................................................................................................................16 |  |
| VOUT_MAX.................................................................................................................................16 |  |
| VOUT_MARGIN_HIGH ...............................................................................................................17 |  |
| VOUT_MARGIN_LOW................................................................................................................17 |  |
| VOUT_MIN..................................................................................................................................18 |  |
| MFR_VOUT_MIN........................................................................................................................18 |  |
| Switching Frequency and Configuration Commands.................................................................19 |  |
| INTERLEAVE..............................................................................................................................20 |  |
| PWM_RAMP...............................................................................................................................21 |  |
| LEAD_LAG..................................................................................................................................22 |  |
| IDES_GAIN.................................................................................................................................23 |  |
| F_ZERO......................................................................................................................................24 |  |
| ROCR_RINT ...............................................................................................................................25 |  |
| TON_DELAY...............................................................................................................................26 |  |
| Output Voltage Sequencing Commands ...................................................................................26 |  |
| TON_RISE ..................................................................................................................................26 |  |
| TOFF_DELAY.............................................................................................................................26 |  |
| TOFF_FALL ................................................................................................................................27 |  |
| Fault-Related Commands | .........................................................................................................28 |

<!-- image -->

<!-- image -->

| VOUT_OV_FAULT_LIMIT...........................................................................................................28 |
| - |
| VOUT_OV_FAULT_RESPONSE ................................................................................................29 |
| VOUT_OV_WARN_LIMIT ...........................................................................................................29 |
| VOUT_UV_WARN_LIMIT............................................................................................................30 |
| VOUT_UV_FAULT_LIMIT...........................................................................................................30 |
| VOUT_UV_FAULT_RESPONSE.................................................................................................31 |
| IOUT_OC_FAULT_LIMIT............................................................................................................32 |
| IOUT_OC_FAULT_RESPONSE..................................................................................................33 |
| IOUT_OC_WARN_LIMIT.............................................................................................................33 |
| OT_FAULT_LIMIT.......................................................................................................................34 |
| OT_FAULT_RESPONSE ............................................................................................................34 |
| OT_WARN_LIMIT .......................................................................................................................35 |
| TON_MAX_FAULT_LIMIT...........................................................................................................35 |
| TON_MAX_FAULT_RESPONSE................................................................................................36 |
| SLV_FAULT_RESPONSE...........................................................................................................36 |
| Status Commands.....................................................................................................................37 |
| CLEAR_FAULTS.........................................................................................................................37 |
| SMBALERT_MASK.....................................................................................................................37 |
| STATUS_BYTE...........................................................................................................................38 |
| STATUS_WORD.........................................................................................................................39 |
| STATUS_VOUT ..........................................................................................................................40 |
| STATUS_IOUT............................................................................................................................40 |
| STATUS_INPUT..........................................................................................................................41 |
| STATUS_TEMPERATURE .........................................................................................................41 |
| STATUS_CML.............................................................................................................................42 |
| STATUS_OTHER........................................................................................................................42 |
| STATUS_MFR_SPECIFIC..........................................................................................................43 |
| Telemetry Commands...............................................................................................................44 |
| READ_VIN ..................................................................................................................................44 |
| READ_VOUT ..............................................................................................................................44 |
| READ_IOUT................................................................................................................................44 |

<!-- image -->

| READ_TEMPERATURE_1..........................................................................................................44 |  |
| - | - |
| READ_TEMPERATURE_2..........................................................................................................45 |  |
| TELEMETRY_ADDR...................................................................................................................45 |  |
| TELEMETRY_DATA ...................................................................................................................45 |  |
| Inventory Information and Device Identification Commands......................................................46 | Inventory Information and Device Identification Commands......................................................46 |
| CAPABILITY................................................................................................................................46 |  |
| PMBUS_REVISION.....................................................................................................................46 |  |
| MFR_MODEL..............................................................................................................................46 |  |
| MFR_REVISION..........................................................................................................................47 |  |
| IC_DEVICE_ID............................................................................................................................47 |  |
| IC_DEVICE_REV........................................................................................................................47 |  |
| Security Commands..................................................................................................................48 |  |
| WRITE_PROTECT......................................................................................................................48 |  |
| FORCE_PEC ..............................................................................................................................49 |  |
| Memory and Storage Commands..............................................................................................50 |  |
| STORE_USER_ALL....................................................................................................................50 |  |
| RESTORE_USER_ALL...............................................................................................................50 |  |
| OTP_REMAINING.......................................................................................................................51 |  |
| STORE_INVENTORY.................................................................................................................51 |  |
| RESTORE_MAXIM_ALL.............................................................................................................52 |  |
| SMBALERT#.............................................................................................................................53 |  |
| Memory Loading and Nonvolatile PMBus Memory....................................................................54 |  |

## Introduction

This document details the PMBus™ commands implemented in the MAX20796 integrated, twophase, single-supply, step-down switching regulator. Standard commands from the PMBus specification are not described in detail unless there are deviations from the PMBus specification functionality. Analog Devices manufacturer-specific commands are fully described in this document.

The MAX20796's command functionality is based on the Revision 1.3 PMBus specifications, which are therefore referenced throughout this document. The PMBus specifications can be found on the PMBus and SMBus™ organization websites.

https://pmbus.org/current-specifications/ http://smbus.org/specs/

The commands in this document are presented in the following format:

| <COMMAND_NAME> | <COMMAND_NAME> | <COMMAND_NAME> | <COMMAND_NAME> |
| - | - | - | - |
| Reference: | <'Standard Command' or 'Analog Devices Specific'> | Stored in NVM (Nonvolatile Memory): | <'Yes (User Store)', 'Yes (Inventory Store)' or 'No'> |
| Command Code: | <Hex value> | Format: | <Data format> |
| Data Bytes: | <Byte count> | Units: | <Unit of measure> |
| Transfer: | <SMBus transaction type> | Factory Value: | <Factory setting> |
| Description/Notes: | <Command definition if 'Analog Devices Specific'; or notes on command functionality where it differs from the PMBus specification.> | <Command definition if 'Analog Devices Specific'; or notes on command functionality where it differs from the PMBus specification.> | <Command definition if 'Analog Devices Specific'; or notes on command functionality where it differs from the PMBus specification.> |

<!-- image -->

## PMBus Communication Protocol

This section describes the protocol and command packet formats required for executing PMBus transactions on the MAX20796. This has been implemented in compliance with Revision 1.3 of the PMBus Specification (Part II).

## Bit and Byte Symbols Legend

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

| BIT/BYTE SYMBOL | NO. OF BITS | DESCRIPTION |
| - | - | - |
| Gray-colored symbol | Various | The host is asserting the SDA signal and therefore the bit or byte is sent from the host to the MAX20796 device. |
| Blue-colored symbol | Various | The MAX20796 device is asserting the SDA signal and therefore the bit or byte is sent from the device to the host. |
| S | 0 | START condition: SCL and SDA lines are initially high; SDA transitions low while SCL is high; SCL transitions low thereafter. This indicates the start of a transaction. |
| S r | 0 | REPEATED START condition: Behaves the same as a standard START condition except that it is sent after a START condition without there being a STOP condition in between. |
| P | 0 | STOP condition: SCL and SDA lines are initially low; SCL transitions high while SDA is low; SDA transitions high thereafter. This indicates the completion of a transaction. |
| R | 1 | Read bit: logic-high |
| W | 1 | Write bit: logic-low |
| A | 1 | ACK (Acknowledge): If a byte transaction is successful, the receiver sends an ACK by pulling SDA low for the next SCL pulse. |
| N A | 1 | NACK (No-acknowledge): If the receiver sends a NACK, by leaving SDA high for the next SCL pulse, this indicates either a fatal condition or the end of a transaction. |
| Device Address | 7 | Each MAX20796 device's 7-bit address can be configured using the PGM0 resistor. The host sends this address at the start of a transaction to select the device it wishes to communicate with. The device address must always be followed by either a Read or Write bit to complete the byte and indicate the type of transaction. |
| Command Code | 8 | All supported PMBus commands have an associated command code to indicate which command the host wishes to execute. |
| Data Byte | 8 | Depending on the command's transaction type, a varying number of data bytes may be included (Send Byte: 0, Read/Write Byte: 1, Read/Write Word: 2, Read/Write Block: 2+). |

<!-- image -->

<!-- image -->

| BIT/BYTE SYMBOL | NO. OF BITS | DESCRIPTION |
| - | - | - |
| PEC Byte | 8 | Packet Error Check (PEC) Byte: Optional byte that is sent at the end of the transaction to protect against data corruption; calculated using a CRC-8 checksum. |

## Read Transaction Protocol

There are three main types of read transactions that are used by this part: Read Byte, Read Word, and Read Block. The command packet format for a read transaction is dependent on the specific transaction type, which varies with respect to each PMBus command. The appropriate read transaction type for each command is specified in its designated section within this document.

The following command packet format should be used for a Read Byte operation:

<!-- image -->

The following command packet format should be used for a Read Word operation:

<!-- image -->

The following command packet format should be used for a Read Block operation:

<!-- image -->

## Write Transaction Protocol

There are three main types of write transactions that are used by this part: Write Byte, Write Word, and Write Block. The command packet format for a write transaction is dependent on the specific transaction type, which varies with respect to each PMBus command. The appropriate write transaction type for each command is specified in its designated section within this document.

The following command packet format should be used for a Write Byte operation:

<!-- image -->

The following command packet format should be used for a Write Word operation:

<!-- image -->

The following command packet format should be used for a Write Block operation:

<!-- image -->

## Send Byte Transaction Protocol

The following command packet format should be used for a Send Byte operation:

<!-- image -->

<!-- image -->

## PMBus Timing Diagram

The following timing diagrams illustrate the transaction protocol for the two parts of a Read Byte transaction as an example-starting from the STOP condition of the previous transaction and leading up to the STOP condition of the Read Byte transaction itself.

<!-- image -->

<!-- image -->

## MAX20796 List of PMBus Commands

The table lists and summarizes the PMBus commands that are supported by the MAX20796, providing a brief description of each command as well as its command code, transaction type, data format, and factory value, where applicable.

| COMMAND CODE | COMMAND NAME | DESCRIPTION | TYPE | DATA FORMAT | FACTORY VALUE |
| - | - | - | - | - | - |
| 0x01 | OPERATION | Output enable/disable. | R/W Byte | Bit field | 0x00 |
| 0x02 | ON_OFF_CONFIG | EN pin and PMBus OPERATION command setting. | R/W Byte | Bit field | 0x16 |
| 0x03 | CLEAR_FAULTS | Clears any fault bits that have been set. | Send Byte | N/A | N/A |
| 0x10 | WRITE_PROTECT | Level of protection provided by the device against accidental changes. | R/W Byte | Bit field | 0x00 |
| 0x15 | STORE_USER_ ALL | Stores general user settings to PMBus nonvolatile memory. | Send Byte | N/A | N/A |
| 0x16 | RESTORE_USER_ ALL | Restores to latest settings stored in the PMBus nonvolatile memory. | Send Byte | N/A | N/A |
| 0x19 | CAPABILITY | Summary of PMBus optional communication protocols supported by this device. | R Byte | Bit field | 0xD0 |
| 0x1B | SMBALERT_MASK | Selectively masks the assertion of the ALERTB output. | Block W- Block R Process Call/W Word | Bit field | N/A |
| 0x20 | VOUT_MODE | Output voltage data format and mantissa exponent. | R Byte | Bit field | 0x17 |
| 0x21 | VOUT_COMMAND | Feedback reference voltage setpoint. | R/W Word | ULINEAR16 | PGMA Dependent |
| 0x22 | VOUT_TRIM | Fixed offset voltage for trimming output voltage | R/W Word | SLINEAR16 | 0x0000 |
| 0x24 | VOUT_MAX | Upper limit of reference voltage setpoint. | R/W Word | ULINEAR16 | PGMA Dependent |
| 0x25 | VOUT_MARGIN_ HIGH | Margin-high operation feedback reference voltage setpoint. | R/W Word | ULINEAR16 | PGMA Dependent |
| 0x26 | VOUT_MARGIN_ LOW | Margin-low operation feedback reference voltage setpoint. | R/W Word | ULINEAR16 | PGMA Dependent |
| 0x2B | VOUT_MIN | Lower limit of reference voltage setpoint. | R/W Word | ULINEAR16 | 0x0100 |
| 0x33 | FREQUENCY_ SWITCH | Switching frequency. | R/W Word | LINEAR11 | PGME Dependent |
| 0x37 | INTERLEAVE | Phase shift from SYNC_IN to LX1 | R Word | Bit field | SYNC_OUT Dependent |
| 0x40 | VOUT_OV_FAULT _LIMIT | Output/feedback overvoltage fault threshold. | R Word | ULINEAR16 | PGMA Dependent |
| 0x41 | VOUT_OV_FAULT _RESPONSE | Output/feedback overvoltage fault response. | R/W Byte | Bit field | 0xB9 |
| 0x42 | VOUT_OV_WARN_ LIMIT | Output/feedback overvoltage warning threshold. | R/W Word | ULINEAR16 | PGMA Dependent |
| 0x43 | VOUT_UV_WARN_ LIMIT | Output/feedback undervoltage warning threshold. | R/W Word | ULINEAR16 | PGMA Dependent |
| 0x44 | VOUT_UV_FAULT_ LIMIT | Output/feedback undervoltage fault threshold. | R Word | ULINEAR16 | PGMA Dependent |

<!-- image -->

<!-- image -->

| COMMAND CODE | COMMAND NAME | DESCRIPTION | TYPE | DATA FORMAT | FACTORY VALUE |
| - | - | - | - | - | - |
| 0x45 | VOUT_UV_FAULT_ RESPONSE | Output/feedback undervoltage fault response. | R/W Byte | Bit field | 0xB9 |
| 0x46 | IOUT_OC_FAULT_ LIMIT | Positive overcurrent fault threshold. | R Word | LINEAR11 | PGMD Dependent |
| 0x47 | IOUT_OC_FAULT_ RESPONSE | Positive overcurrent fault response. | R/W Byte | Bit field | 0xF9 |
| 0x4A | IOUT_OC_WARN_ LIMIT | Positive overcurrent warning threshold. | R/W Word | LINEAR11 | PGMD Dependent |
| 0x4F | OT_FAULT_LIMIT | Overtemperature fault threshold. | R/W Word | LINEAR11 | 0xF258 |
| 0x50 | OT_FAULT_ RESPONSE | Overtemperature fault response. | R/W Byte | Bit field | 0xB9 |
| 0x51 | OT_WARN_LIMIT | Overtemperature warning threshold. | R Word | LINEAR11 | 0xF230 |
| 0x60 | TON_DELAY | Delay time between enable condition and beginning of output ramp-up. | R/W Word | LINEAR11 | 0x0000 |
| 0x61 | TON_RISE | Output ramp-up time. | R/W Word | LINEAR11 | PGME Dependent |
| 0x62 | TON_MAX_FAULT _LIMIT | Maximum output ramp-up time fault threshold. | R Word | LINEAR11 | PGME Dependent |
| 0x63 | TON_MAX_FAULT _RESPONSE | Maximum output ramp-up time fault response. | R/W Word | Bit field | 0xB9 |
| 0x64 | TOFF_DELAY | Delay time between loss of enable condition and beginning of output ramp-down. | R/W Word | LINEAR11 | 0x0000 |
| 0x65 | TOFF_FALL | Output ramp-down time. | R/W Word | LINEAR11 | 0xF002 |
| 0x78 | STATUS_BYTE | One byte summary of the unit's fault condition. | R Byte | Bit field | N/A |
| 0x79 | STATUS_WORD | Two bytes summary of the unit's fault condition. | R Word | Bit field | N/A |
| 0x7A | STATUS_VOUT | Output voltage fault and warning status. | R Byte | Bit field | N/A |
| 0x7B | STATUS_IOUT | Output current fault and warning status. | R Byte | Bit field | N/A |
| 0x7C | STATUS_INPUT | Input voltage fault and warning status. | R Byte | Bit field | N/A |
| 0x7D | STATUS_ TEMPERATURE | Temperature fault and warning status. | R Byte | Bit field | N/A |
| 0x7E | STATUS_CML | Communication fault and warning status. | R Byte | Bit field | N/A |
| 0x7F | STATUS_OTHER | Miscellaneous items' fault and warning status. | R Byte | Bit field | N/A |
| 0x80 | STATUS_MFR_ SPECIFIC | Manufacture specific fault and warning status. | R Byte | Bit field | N/A |
| 0x88 | READ_VIN | Input voltage telemetry. | R Word | LINEAR11 | N/A |
| 0x8B | READ_VOUT | Feedback voltage telemetry. | R Word | ULINEAR16 | N/A |
| 0x8C | READ_IOUT | Output current telemetry. | R Word | LINEAR11 | N/A |
| 0x8D | READ_ TEMPERATURE_1 | IC junction temperature telemetry. | R Word | LINEAR11 | N/A |
| 0x8E | READ_ TEMPERATURE_2 | External power-stage junction temperature telemetry. | R Word | LINEAR11 | N/A |

<!-- image -->

| COMMAND CODE | COMMAND NAME | DESCRIPTION | TYPE | DATA FORMAT | FACTORY VALUE |
| - | - | - | - | - | - |
| 0x98 | PMBUS_REVISION | PMBus specification revision that this part is compliant with. | R Byte | Bit field | 0x33 |
| 0x9A | MFR_MODEL | User-determined identifier for a system name, rail name or number, or module. | R/W Block | ASCII string | Null |
| 0x9B | MFR_REVISION | User-determined identifier for a system revision level, configuration identification code, or module revision number. | R/W Block | ASCII string | Null |
| 0xA4 | MFR_VOUT_MIN | Lower limit of reference voltage setpoint. | R/W Word | ULINEAR16 | 0x0100 |
| 0xAD | IC_DEVICE_ID | Device root part number. | R Block | ASCII string | 'MAX20796 ETMA1' |
| 0xAE | IC_DEVICE_REV | Device revision code. | R Block | ASCII string | Various |
| 0xD4 | PWM_RAMP | Steady-state pulse-width modulation (PWM) ramp rate and dynamic PWM behavior during soft- start and soft-stop configuration. | R/W Byte | Bit field | PGMD Dependent |
| 0xD5 | LEAD_LAG | Voltage-loop lead/lag compensator configuration. | R/W Byte | Bit field | 0x00 |
| 0xD9 | SLV_FAULT_ RESPONSE | External power-stage fault response. | R/W Byte | Bit field | 0xB9 |
| 0xDD | OTP_REMAINING | Number of remaining units of User Stores to PMBus nonvolatile memory. | R Word | Unsigned Integer | 0x0005 |
| 0xE7 | IDES_GAIN | Voltage-loop gain configuration. | R/W Byte | Bit field | PGMB Dependent |
| 0xE8 | F_ZERO | Voltage-loop zero frequency configuration. | R/W Byte | Bit field | PGMB Dependent |
| 0xE9 | STORE_ INVENTORY | Store inventory and loop- compensation values to PMBus nonvolatile memory. | Send Byte | N/A | N/A |
| 0xEA | RESTORE_ MAXIM_ALL | Restores all PMBus commands to their default values. | Send Byte | N/A | N/A |
| 0xF1 | ROCR_RINT | Orthogonal current rebalancing gain-set resistance (ROCR) and integrator gain-set resistance (RINT) configuration. | R/W Byte | Bit field | PGMC Dependent |
| 0xF2 | FORCE_PEC | Toggles between modes for the noncompulsory/compulsory inclusion of the PEC byte. | R/W Byte | Bit field | 0x00 |
| 0xFC | TELEMETRY_ ADDR | Telemetry register address to be read by TELEMETRY_DATA. | R/W Byte | Unsigned Integer | 0x00 |
| 0xFD | TELEMETRY_ DATA | Raw ADC data for the telemetry register address specified by TELEMETRY_ADDRESS. | R Word | Unsigned Integer | N/A |

## On, Off, and Margin Testing Related Commands

## OPERATION

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x01

Format:

Bit Field

Data Bytes:

1

Units:

N/A

Transfer:

Read/Write Byte

Factory Value:

0x00

Description/Notes:

Refer to Section 12.1 of the PMBus Specification Part II.

This device supports five settings for the OPERATION command. Invalid data bytes trigger an 'Invalid or Unsupported Data' response per Section 10.9.3 of the PMBus specification.

Supported values for the OPERATION command:

| OPERATION | MEANING |
| - | - |
| 0x00 | Immediate-off, no sequencing |
| 0x40 | Soft-off, with sequencing |
| 0x80 | Output enabled, if allowed by ON_OFF_CONFIG setting |
| 0x98 | Margin low, acts on faults |
| 0xA8 | Margin high, acts on faults |

.

<!-- image -->

ON\_OFF\_CONFIG

| Reference: | Standard Command | Stored in NVM: | Yes (Use Store) |
| - | - | - | - |
| Command Code: | 0x02 | Format: | Bit Field |
| Data Bytes: | 1 | Units: | N/A |
| Transfer: | Read/Write Byte | Factory Value: | 0x16 |

Description/Notes:

Refer to Section 12.2 of the PMBus Specification Part II.

This device supports seven settings for the ON\_OFF\_CONFIG command. Invalid data bytes trigger  an  'Invalid  or  Unsupported  Data'  response  per Section  10.9.3 of  the PMBus specification.

Supported values for the ON\_OFF\_CONFIG command:

| ON_OFF_CONFIG | MEANING |
| - | - |
| 0x02 | Output always enabled |
| 0x12 | Output always disabled |
| 0x16 | Ignores bit 7 of OPERATION requires EN high, soft-off on loss of EN |
| 0x17 | Ignores bit 7 of OPERATION , requires EN high, immediate-off on loss of EN |
| 0x1A | Requires bit 7 of OPERATION , ignores EN |
| 0x1E | Requires bit 7 of OPERATION and EN high, soft-off on loss of EN |
| 0x1F | Requires bit 7 of OPERATION and EN high, immediate-off on loss of EN |

.

<!-- image -->

## Output Voltage Related Commands

VOUT\_MODE

Reference:

Standard Command

Stored in NVM:

Yes (Inventor Store)

Command Code:

0x20

Format:

Bit Field

Data Bytes:

1

Units:

N/A

Transfer:

Read/Write Byte

Factory Value:

0x17 (N = -9)

Description/Notes:

## VOUT\_COMMAND

Reference:

Standard Command

Stored in NVM:

Yes (User Store)

Command Code:

0x21

Format:

ULINEAR16

Data Bytes:

2

Units:

V

Transfer:

Read/Write Word

Factory Value:

PGMA Dependent

Description/Notes:

Refer to Section 13.2 of the PMBus Specification Part II.

This  device  can  receive  PMBus  ULINEAR16  values.  VOUT\_COMMAND  mantissa data sent to and from the device must be divided by either 512 ( VOUT\_MODE = 0x17, default) or 1024 ( VOUT\_MODE = 0x16) to determine the actual voltage value.

The initial value of VOUT\_COMMAND is determined by the external PGMA pin-strap resistor. This value is placed in operating memory unless a VOUT\_COMMAND value is received and saved by means of the STORE\_USER\_ALL command. The value of the pin-strap resistance is measured only once during initialization (power-up).

VOUT\_COMMAND  accepts  values  from  +0V  to  +7.999V,  but  the  device  has  a minimum output voltage setting of 0.5V and maximum setting of 5.5V. See VOUT\_MIN and VOUT\_MAX for more information.

Refer to Section 13.1 of the PMBus Specification Part II.

This device supports the PMBus ULINEAR16 format for the values of output voltage related commands. These commands return and receive two-byte data which serve as the integer mantissa in the ULINEAR16 or SLINEAR16 formats as appropriate for unsigned and signed output voltage data, respectively. The VOUT\_MODE command setting determines the exponent value.

Supported values for the VOUT\_MODE command:

| DATA BYTE VALUE | MEANING |
| - | - |
| 0x16 | Exponent = -10 |
| 0x17 | Exponent = -9 |

<!-- image -->

<!-- image -->

## VOUT\_TRIM

Reference:

Standard Command

Stored in NVM:

Yes (User Store)

Command Code:

0x22

Format:

SLINEAR16

Data Bytes:

2

Units:

V

Transfer:

Read/Write Word

Factory Value:

0x0000 (0V)

Description/Notes:

Refer to Section 13.3 of the PMBus Specification Part II.

In this device, the value of VOUT\_TRIM is summed with the value of VOUT\_COMMAND and  the  result  is  sent  to  the  control  loop  as  the  output  voltage setpoint.

For telemetry purposes, the value of VOUT\_TRIM  is not subtracted from READ\_VOUT so  non-zero  VOUT\_TRIM  values  result  in  a  difference  between VOUT\_COMMAND and READ\_VOUT .

This command is intended to allow an end user of a PMBus device to tailor a specific supply to the performance requirements of a specific load device while retaining use of a nominal voltage setpoint for all similar load devices.

VOUT\_TRIM accepts values from -62.5mV to +61.523mV.

VOUT\_MAX

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x24

Format:

ULINEAR16

Data Bytes:

2

Units:

V

Transfer:

Read/Write Word

Factory Value:

VOUT\_COMMAND x 1.25

Description/Notes:

Refer to Section 13.5 of the PMBus Specification Part II.

The initial value of VOUT\_MAX is set during initialization to VOUT\_COMMAND x 1.25.

VOUT\_MAX must be set above VOUT\_MIN ; values equal to or less than VOUT\_MIN are rejected as invalid data.

VOUT\_MAX accepts values from +0V to +5.5V. This command can only be written when the output is disabled.

## VOUT\_MARGIN\_HIGH

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x25

Format:

ULINEAR16

Data Bytes:

2

Units:

V

Transfer:

Read/Write Word

Factory Value:

VOUT\_COMMAND x 1.05

Description/Notes:

Refer to Section 13.6 of the PMBus Specification Part II.

The initial value of VOUT\_MARGIN\_HIGH is set during initialization to VOUT\_COMMAND x 1.05.

If the device is set for margin-high operation, the output rises to VOUT\_MARGIN\_HIGH  at  the  rate  determined  by VOUT\_COMMAND divided  by TON\_RISE . Likewise, when margin-high mode is canceled, the output decreases to VOUT\_COMMAND at a rate determined by -VOUT\_COMMAND divided by TOFF\_FALL .

VOUT\_MARGIN\_HIGH accepts values from +0V to +7.999V.

## VOUT\_MARGIN\_LOW

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x26

Format:

ULINEAR16

Data Bytes:

2

Units:

V

Transfer:

Read/Write Word

Factory Value:

VOUT\_COMMAND x 0.95

Description/Notes:

Refer to Section 13.7 of the PMBus Specification Part II.

The initial value of VOUT\_MARGIN\_LOW is set during initialization to VOUT\_COMMAND x 0.95.

If the device is set for margin-low operation, the output decreases to VOUT\_MARGIN\_LOW  at  the  rate  determined  by  -VOUT\_COMMAND divided  by TOFF\_FALL . Likewise, when margin-low operation is canceled, the output increases to VOUT\_COMMAND at  a  rate  determined  by VOUT\_COMMAND divided  by TON\_RISE .

VOUT\_MARGIN\_LOW accepts values from +0V to +7.999V.

<!-- image -->

<!-- image -->

VOUT\_MIN

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x2B

Format:

ULINEAR16

Data Bytes:

2

Units:

V

Transfer:

Read/Write Word

Factory Value:

0x0100 (0.500V)

Description/Notes:

Refer to Section 13.12 of the PMBus Specification Part II.

VOUT\_MIN  must  be  set  below VOUT\_MAX ;  values  equal  to  or  greater  than VOUT\_MAX are rejected as invalid data.

Also see the manufacturer-specific MFR\_VOUT\_MIN command for PMBus Specification Revision 2 legacy application support.

VOUT\_MIN accepts values from +0.5V to +7.999V.

| MFR_VOUT_MIN | MFR_VOUT_MIN | MFR_VOUT_MIN | MFR_VOUT_MIN |
| - | - | - | - |
| Reference: | Analog Devices Specific | Stored in NVM: | No |
| Command Code: | 0xA4 | Format: | ULINEAR16 |
| Data Bytes: | 2 | Units: | V |
| Transfer: | Read/Write Word | Factory Value: | 0x0100 (0.500V) |
| Description/Notes: | MFR_VOUT_MIN is a duplicate (mirror) of the standard VOUT_MIN command included for support of PMBus Specification Revision 2 legacy applications, where the standard command was not yet available. Changes to MFR_VOUT_MIN alter the value of VOUT_MIN , and vice versa; this is simply a second PMBus command code that accesses the same function. | MFR_VOUT_MIN is a duplicate (mirror) of the standard VOUT_MIN command included for support of PMBus Specification Revision 2 legacy applications, where the standard command was not yet available. Changes to MFR_VOUT_MIN alter the value of VOUT_MIN , and vice versa; this is simply a second PMBus command code that accesses the same function. | MFR_VOUT_MIN is a duplicate (mirror) of the standard VOUT_MIN command included for support of PMBus Specification Revision 2 legacy applications, where the standard command was not yet available. Changes to MFR_VOUT_MIN alter the value of VOUT_MIN , and vice versa; this is simply a second PMBus command code that accesses the same function. |

## Switching Frequency and Configuration Commands

FREQUENCY\_SWITCH

| Reference: | Standard Command | Stored in NVM: | Yes (User Store) |
| - | - | - | - |
| Command Code: | 0x33 | Format: | LINEAR11 |
| Data Bytes: | 2 | Units: | kHz |
| Transfer: | Read/Write Word | Factory Value: | PGME Dependent |

Description/Notes:

Refer to Section 14.4 of the PMBus Specification Part II.

The switching frequency is set during initialization by the external PGME pin-strap resistor. This is unless a specific value has been written to FREQUENCY\_SWITCH and saved to the User Store. The values of the pin-strap resistances are measured only once during initialization (power-up).

The device supports eight possible switching frequency settings, which are as follows:

| FREQUENCY_SWITCH | SWITCHING FREQUENCY |
| - | - |
| 0xF320 | 200kHz |
| 0xFA68 | 308kHz |
| 0xFB20 | 400kHz |
| 0xFB78 | 444kHz |
| 0xFBE8 | 500kHz |
| 0x023B | 571kHz |
| 0x029B | 667kHz |
| 0x0320 | 800kHz |

Other LINEAR11 values not listed in the table are rounded to the nearest supported setting.

The  FREQUENCY\_SWITCH command should not be changed (written)  while  the device is regulating, as any change in the fundamental PWM frequency can disturb the output voltage, possibly enough to trigger faults or otherwise upset operation of a load device. Furthermore, a large change in switching frequency without corresponding  changes  to  the  analog  compensation  components  could  result  in control-loop instability.

<!-- image -->

## INTERLEAVE

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x37

Format:

Bit Field

Data Bytes:

2

Units:

N/A

Transfer:

Read Word

Factory Value:

SYNC\_OUT Dependent

Description/Notes:

Refer to Section 14.7 of the PMBus Specification Part II.

The INTERLEAVE command indicates the phase delay, measured from the rising edge of an external clock applied at SYNC\_IN to the rising edge of the first (phase one)  PWM  positive  pulse.  This  phase  delay  is  applied  in  conjunction  with  a  40° baseline offset.

In two-phase operation (no external power stage), the second output is always clocked 180° out of phase with the first output. In three-phase operation (with external power stage), the second and third phases are timed 120° and 240°, respectively, after the first phase.

The value of this command is set by the SYNC\_OUT pin-strap resistor. The following data values are supported:

| INTERLEAVE | SYNC_OUT PIN- STRAP RESISTOR (Ω) | PHASE POSITION, SYNC_IN RISING TO LX1, LX2 RISING (NO EXTERNAL POWER STAGE) | PHASE POSITION, SYNC_IN RISING TO LX1, LX2, PWM3 RISING (WITH EXTERNAL POWER STAGE) |
| - | - | - | - |
| 0x0041 | 453 | 130°, 310° | 130°, 250°, 370° |
| 0x0061 | 549 | 100°, 280° | 100°, 220°, 340° |
| 0x0062 | 681 | 160°, 340° | 160°, 280°, 400° |
| 0x0081 | 976 | 85°, 265° | 85°, 205°, 325° |
| 0x0083 | 1180 | 175°, 355° | 175°, 295°, 415° |
| 0x0000 | 1400 (no clock output) | 40°, 220° | 40°, 160°, 280° |
| 0x0000 | ≥1690 or Open (clock output active) | 40°, 220° | 40°, 160°, 280° |

.

<!-- image -->

PWM\_RAMP

| Reference: | Analog Devices Specific | Stored in NVM: | Yes (Inventory Store) |
| - | - | - | - |
| Command Code: | 0xD4 | Format: | Bit Field |
| Data Bytes: | 1 | Units: | N/A |
| Transfer: | Read/Write Byte | Factory Value: | PGMD Dependent |

Description/Notes:

This command has two functions. Firstly, it sets the steady-state value for the pulsewidth  modulator  ramp  slew  rate.  Secondly,  it  configures  the  modulator's  dynamic behavior during soft-startup and soft-shutdown.

The modulator ramp slew rate accepts values from 0x0 to 0xF in bits [3:0] of the data byte. The factory value of the modulator ramp slew rate is set by the external PGMD pin-strap resistor to a setting of 0x2, 0x5, 0x8, or 0xA, as highlighted in the table.

| PWM_RAMP [3:0] | PWM RAMP SLEW RATE (V/µs) |
| - | - |
| 0x0 | 0.00 |
| 0x1 | 0.212 |
| 0x2 | 0.425 |
| 0x3 | 0.637 |
| 0x4 | 0.850 |
| 0x5 | 1.27 |
| 0x6 | 1.91 |
| 0x7 | 2.55 |
| 0x8 | 3.18 |
| 0x9 | 3.82 |
| 0xA | 4.46 |
| 0xB | 5.10 |
| 0xC | 5.73 |
| 0xD | 7.01 |
| 0xE | 8.28 |
| 0xF | 9.55 |

The dynamic behavior during startup and shutdown is configured using bits [5:4] of the data byte. During startup, this feature starts the modulator ramp value at a higher initial setting of either 100%, 50%, or 25%, and over TON\_RISE time, linearly decreases the modulator ramp level to the target steady-state value set by bits [3:0]. Similarly, during shutdown, the modulator ramp level is linearly increased for TOFF\_FALL time , from the target value, back to the initial setting of 100%, 50%, or 25%.

| PWM_RAMP [5:4] | DYNAMIC PULSE-WIDTH MODULATOR RAMP-RATE ADJUSTMENT |
| - | - |
| 0x0 | Decreases modulator ramp linearly from 100% to target value during TON_RISE |
| 0x1 | Decreases modulator ramp linearly from 50% to target value during TON_RISE (Factory Setting) |
| 0x2 | Decreases modulator ramp linearly from 25% to target value during TON_RISE |
| 0x3 | Disables dynamic modulator ramp adjustment feature |

.

<!-- image -->

## LEAD\_LAG

| Reference: | Analog Devices Specific | Stored in NVM: | Yes (User Store) |
| - | - | - | - |
| Command Code: | 0xD5 | Format: | Bit Field |
| Data Bytes: | 1 | Units: | N/A |
| Transfer: | Read/Write Byte | Factory Value: | 0x00 (Disabled) |

Description/Notes:

This command configures the voltage-loop lead/lag compensator. Values from 0x00 to 0x0F are accepted.

| LEAD_LAG | ATTENUATOR DC GAIN | PHASE BOOST (°) | FREQUENCY (kHz) |
| - | - | - | - |
| 0x00 | Disabled | Disabled | Disabled |
| 0x01 | 0.81 | Disabled | Disabled |
| 0x02 | 0.54 | Disabled | Disabled |
| 0x03 | 0.34 | Disabled | Disabled |
| 0x04 | 0.81 | 25 | 60 |
| 0x05 | 0.81 | 25 | 90 |
| 0x06 | 0.81 | 25 | 120 |
| 0x07 | 0.81 | 25 | 160 |
| 0x08 | 0.54 | 35 | 60 |
| 0x09 | 0.54 | 35 | 90 |
| 0x0A | 0.54 | 35 | 120 |
| 0x0B | 0.54 | 35 | 160 |
| 0x0C | 0.34 | 45 | 60 |
| 0x0D | 0.34 | 45 | 90 |
| 0x0E | 0.34 | 45 | 120 |
| 0x0F | 0.34 | 45 | 160 |

.

<!-- image -->

## IDES\_GAIN

Reference:

Analog Devices Specific

Stored in NVM:

Yes (Inventory Store)

Command Code:

0xE7

Format:

Bit Field

Data Bytes:

1

Units:

N/A

Transfer:

Read/Write Byte

Factory Value:

PGMB Dependent

Description/Notes:

This  command  sets  the  voltage-loop  gain  value.  Values  from  0x00  to  0x1F  are accepted.

The factory value is set by the external PGMB pin-strap resistor to any value from 0x00 to  0x07,  as  highlighted  in  the  table.  Note  that  this  command  can  be  changed  and stored to nonvolatile memory, but only even settings 0x00 to 0x1E can be stored; odd settings are stored as the next lower even setting.

| IDES_GAIN | VALUE (V/V) |
| - | - |
| 0x00 | 0.98 |
| 0x01 | 1.258 |
| 0x02 | 1.536 |
| 0x03 | 1.814 |
| 0x04 | 2.092 |
| 0x05 | 2.37 |
| 0x06 | 2.648 |
| 0x07 | 2.926 |
| 0x08 | 3.204 |
| 0x09 | 3.482 |
| 0x0A | 3.76 |
| 0x0B | 4.038 |
| 0x0C | 4.316 |
| 0x0D | 4.594 |
| 0x0E | 4.872 |
| 0x0F | 5.15 |
| 0x10 | 5.428 |
| 0x11 | 5.706 |
| 0x12 | 5.984 |
| 0x13 | 6.262 |
| 0x14 | 6.54 |
| 0x15 | 6.818 |
| 0x16 | 7.096 |
| 0x17 | 7.374 |
| 0x18 | 7.652 |
| 0x19 | 7.93 |
| 0x1A | 8.208 |
| 0x1B | 8.486 |
| 0x1C | 8.764 |
| 0x1D | 9.042 |
| 0x1E | 9.32 |
| 0x1F | 9.598 |

.

<!-- image -->

## F\_ZERO

Reference:

Analog Devices Specific

Stored in NVM:

Yes (Inventory Store)

Command Code:

0xE8

Format:

Bit Field

Data Bytes:

1

Units:

N/A

Transfer:

Read/Write Byte

Factory Value:

PGMB Dependent

Description/Notes:

This command sets the voltage-loop zero frequency. Values from 0x00 to 0x0F are accepted.

The factory value is set by the external PGMB pin-strap resistor to a setting of 0x02, 0x04, 0x05, or 0x08 as highlighted in the following table:

| F_ZERO | VALUE (kHz) |
| - | - |
| 0x00 | 4.10 |
| 0x01 | 7.20 |
| 0x02 | 10.3 |
| 0x03 | 13.4 |
| 0x04 | 16.5 |
| 0x05 | 19.6 |
| 0x06 | 22.7 |
| 0x07 | 25.8 |
| 0x08 | 28.8 |
| 0x09 | 31.9 |
| 0x0A | 35.0 |
| 0x0B | 38.0 |
| 0x0C | 41.1 |
| 0x0D | 44.2 |
| 0x0E | 47.2 |
| 0x0F | 50.3 |

.

<!-- image -->

## ROCR\_RINT

| Reference: | Analog Devices Specific | Stored in NVM: | Yes (Inventory Store) |
| - | - | - | - |
| Command Code: | 0xF1 | Format: | Bit Field |
| Data Bytes: | 1 | Units: | N/A |
| Transfer: | Read/Write Byte | Factory Value: | PGMC Dependent |

Description/Notes:

This  command  sets  both  the  Orthogonal  Current  Rebalancing  gain-set  resistance value (ROCR) and the integrator gain-set resistance value (RINT). The upper four bits [7:4] are an index for the RINT value and accept values from 0x0 to 0xF. The lower four bits [3:0] are an index for the ROCR value and accept values from 0x0 to 0xF.

The factory value of ROCR\_RINT is set by the external PGMC pin-strap resistor to one of the eight combinational values as highlighted in the tables below. For example, the resistor bin value that sets RINT to 2964Ω (0x6) also sets ROCR to 13530Ω (0x8). The mapping of RINT to ROCR pin-strap values is intended to provide reasonable loop compensation for typical application circuit use cases.

| ROCR_RINT [7:4] | RINT (Ω) |
| - | - |
| 0x0 | 13090 |
| 0x1 | 10950 |
| 0x2 | 8803 |
| 0x3 | 6662 |
| 0x4 | 4522 |
| 0x5 | 3668 |
| 0x6 | 2964 |
| 0x7 | 2209 |
| 0x8 | 1761 |
| 0x9 | 1257 |
| 0xA | 1098 |
| 0xB | 878 |
| 0xC | 732 |
| 0xD | 627 |
| 0xE | 518 |
| 0xF | 421 |

| ROCR_RINT [3:0] | ROCR (Ω) |
| - | - |
| 0xF | 26810 |
| 0xE | 23920 |
| 0xD | 22190 |
| 0xC | 20450 |
| 0xB | 18720 |
| 0xA | 16990 |
| 0x9 | 15260 |
| 0x8 | 13530 |
| 0x7 | 11800 |
| 0x6 | 10070 |
| 0x5 | 8341 |
| 0x4 | 6613 |
| 0x3 | 4885 |
| 0x2 | 3155 |
| 0x1 | 2002 |
| 0x0 | 1422 |

Though only eight combinational values are selectable by the external PGMC pin-strap resistor, any combination of the ROCR and RINT index values can be set using the PMBus  command.  The  value  of  this  command  can  be  saved  to  the  single-use nonvolatile 'Inventory' memory bank by sending the STORE\_INVENTORY command.

.

<!-- image -->

## Output Voltage Sequencing Commands

TON\_DELAY

Reference:

Standard Command

Stored in NVM:

Yes (User Store)

Command Code:

0x60

Format:

LINEAR11

Data Bytes:

2

Units:

ms

Transfer:

Read/Write Word

Factory Value:

0x0000 (0ms)

Description/Notes:

Refer to Section 16.1 of the PMBus Specification Part II.

The TON\_DELAY command sets the delay time between a valid enable condition and the beginning of the output ramp-up.

TON\_DELAY accepts values from 0ms to 127ms with a resolution of 0.5ms.

TON\_RISE

Reference:

Standard Command

Stored in NVM:

Yes (User Store)

Command Code:

0x61

Format:

LINEAR11

Data Bytes:

2

Units:

ms

Transfer:

Read/Write Word

Factory Value:

PGME Dependent

Description/Notes:

Refer to Section 16.2 of the PMBus Specification Part II.

The TON\_RISE command sets the ramp-up time from 0V to the regulation voltage, VOUT\_COMMAND .

TON\_RISE accepts values from 0ms to 25ms with a resolution of 0.25ms.

| TOFF_DELAY | TOFF_DELAY | TOFF_DELAY | TOFF_DELAY |
| - | - | - | - |
| Reference: | Standard Command | Stored in NVM: | Yes (User Store) |
| Command Code: | 0x64 | Format: | LINEAR11 |
| Data Bytes: | 2 | Units: | ms |
| Transfer: | Read/Write Word | Factory Value: | 0x0000 (0ms) |
| Description/Notes: | Refer to Section 16.5 of the PMBus Specification Part II. The TOFF_DELAY command sets the delay time between loss of enable condition and the beginning of the output ramp-down. | Refer to Section 16.5 of the PMBus Specification Part II. The TOFF_DELAY command sets the delay time between loss of enable condition and the beginning of the output ramp-down. | Refer to Section 16.5 of the PMBus Specification Part II. The TOFF_DELAY command sets the delay time between loss of enable condition and the beginning of the output ramp-down. |

<!-- image -->

<!-- image -->

| TOFF_FALL | TOFF_FALL | TOFF_FALL | TOFF_FALL |
| - | - | - | - |
| Reference: | Standard Command | Stored in NVM: | Yes (User Store) |
| Command Code: | 0x65 | Format: | LINEAR11 |
| Data Bytes: | 2 | Units: | ms |
| Transfer: | Read/Write Word | Factory Value: | 0xF002 (0.5ms) |
| Description/Notes: | Refer to Section 16.6 of the PMBus Specification Part II. | Refer to Section 16.6 of the PMBus Specification Part II. | Refer to Section 16.6 of the PMBus Specification Part II. |

## Fault-Related Commands

VOUT\_OV\_FAULT\_LIMIT

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x40

Format:

ULINEAR16

Data Bytes:

2

Units:

V

Transfer:

Read Word

Factory Value:

See Description/Notes

Description/Notes:

Refer to Section 15.2 of the PMBus Specification Part II.

There  are  two  output-overvoltage  protection  thresholds  in  the  device.  The  first threshold is a 'tracking' fault limit which follows the nominal output voltage as indicated by these formulae:

VOUT\_MAX ≤ 2.437V: VOUT\_OV\_FAULT\_LIMIT = (Nominal VOUT) + 210mV

VOUT\_MAX &gt; 2.437V: VOUT\_OV\_FAULT\_LIMIT = (Nominal VOUT) + 460mV

The second threshold is a fixed, 'absolute' (also called 'umbrella') voltage threshold as follows:

VOUT\_MAX ≤

2.437V: Umbrella overvoltage limit = 2.5V

VOUT\_MAX

&gt; 2.437V: Umbrella overvoltage limit = 6.0V

If either of these overvoltage limits is exceeded, the device responds per the setting of VOUT\_OV\_FAULT\_RESPONSE .

When read, the VOUT\_OV\_FAULT\_LIMIT command returns the 'tracking' fault limit value.

Note : The 'nominal output voltage' refers to the value of either VOUT\_COMMAND , VOUT\_MARGIN\_HIGH ,  or VOUT\_MARGIN\_LOW (depending on the OPERATION command  setting),  plus  the  value  of VOUT\_TRIM ,  bounded  by  the  settings  of VOUT\_MAX and VOUT\_MIN .

<!-- image -->

## VOUT\_OV\_FAULT\_RESPONSE

| Reference: | Standard Command | Stored in NVM: | Yes (User Store) |
| - | - | - | - |
| Command Code: | 0x41 | Format: | Bit field |
| Data Bytes: | 1 | Units: | N/A |
| Transfer: | Read/Write Byte | Factory Value: | 0xB9 |

Description/Notes:

Refer to sections 10.5.1 and 15.3 of the PMBus Specification Part II.

This device supports three settings for the output overvoltage fault response, which are as follows:

| VOUT_OV_FAULT_RESPONSE | MEANING |
| - | - |
| 0x00 | VOUT overvoltage fault condition is ignored. |
| 0x80 | Latchoff - no attempt is made to restart after a fault shutdown. |
| 0xB9 | Shutdown and attempt to restart continuously, with 50ms intervals, until commanded off or another fault condition causes the unit to shut down. |

Changes to the VOUT\_OV\_FAULT\_RESPONSE command only take effect when the output is disabled.

## VOUT\_OV\_WARN\_LIMIT

Reference:

Standard Command

Stored in NVM:

Yes (User Store)

Command Code:

0x42

Format:

ULINEAR16

Data Bytes:

2

Units:

V

Transfer:

Read/Write Word

Factory Value:

VOUT\_COMMAND x 1.125

Description/Notes:

Refer to Section 15.4 of the PMBus Specification Part II.

The initial value of VOUT\_OV\_WARN\_LIMIT  is set during initialization to VOUT\_COMMAND x 1.125.

VOUT\_OV\_WARN\_LIMIT accepts values from +0V to +7.999V.

<!-- image -->

<!-- image -->

## VOUT\_UV\_WARN\_LIMIT

Reference:

Standard Command

Stored in NVM:

Yes (User Store)

Command Code:

0x43

Format:

ULINEAR16

Data Bytes:

2

Units:

V

Transfer:

Read/Write Word

Factory Value:

VOUT\_COMMAND x 0.875

Description/Notes:

Refer to Section 15.5 of the PMBus Specification Part II.

The initial value of VOUT\_UV\_WARN\_LIMIT is set during initialization to VOUT\_COMMAND x 0.875.

VOUT\_OV\_WARN\_LIMIT accepts values from +0V to +7.999V.

## VOUT\_UV\_FAULT\_LIMIT

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x44

Format:

ULINEAR16

Data Bytes:

2

Units:

V

Transfer:

Read Word

Factory Value:

See Description/Notes

Description/Notes:

Refer to Section 15.6 of the PMBus Specification Part II.

The output-undervoltage protection threshold is a 'tracking' fault limit which follows the nominal output voltage as indicated by these formulae:

VOUT\_MAX ≤ 2.437V: VOUT\_UV\_FAULT\_LIMIT = (Nominal VOUT) - 290mV

VOUT\_MAX &gt; 2.437V: VOUT\_UV\_FAULT\_LIMIT = (Nominal VOUT) - 640mV

If the output voltage falls below this undervoltage limit while the output is enabled, the device responds according to the setting of VOUT\_UV\_FAULT\_RESPONSE .

When read, the VOUT\_UV\_FAULT\_LIMIT command returns the 'tracking' fault limit value.

Note : The 'nominal output voltage' refers to the value of either VOUT\_COMMAND , VOUT\_MARGIN\_HIGH ,  or VOUT\_MARGIN\_LOW (depending on the OPERATION command  setting),  plus  the  value  of VOUT\_TRIM ,  bounded  by  the  settings  of VOUT\_MAX and VOUT\_MIN .

## VOUT\_UV\_FAULT\_RESPONSE

| Reference: | Standard Command | Stored in NVM: | Yes (User Store) |
| - | - | - | - |
| Command Code: | 0x45 | Format: | Bit Field |
| Data Bytes: | 1 | Units: | N/A |
| Transfer: | Read/Write Byte | Factory Value: | 0xB9 |

Description/Notes:

Refer to sections 10.5.1 and 15.7 of the PMBus Specification Part II.

This device supports three settings for the output undervoltage fault response, which are as follows:

| VOUT_UV_FAULT_RESPONSE | Meaning |
| - | - |
| 0x00 | VOUT undervoltage fault condition is ignored. |
| 0x80 | Latchoff - no attempt is made to restart after a fault shutdown. |
| 0xB9 | Shutdown and attempt to restart continuously, with 50ms intervals, until commanded off or another fault condition causes the unit to shut down. |

Changes to the VOUT\_UV\_FAULT\_RESPONSE command only take effect when the output is disabled.

<!-- image -->

## IOUT\_OC\_FAULT\_LIMIT

| Reference: | Standard Command | Stored in NVM: | No |
| - | - | - | - |
| Command Code: | 0x46 | Format: | LINEAR11 |
| Data Bytes: | 2 | Units: | A |
| Transfer: | Read Word | Factory Value: | PGMD Dependent |

Description/Notes:

Refer to Section 15.8 of the PMBus Specification Part II.

This device supports sixteen possible overcurrent fault-limit values: eight each for twophase and three-phase application circuits. These values are the output current level at which the device enters active current-limit operation, and sustained operation at this level triggers a fault shutdown.

The maximum output current is programmed by the external PGMD pin-strap resistor. This  value  cannot  be  changed  through  PMBus,  so  the  IOUT\_OC\_FAULT\_LIMIT command is read-only.

The following fundamental settings are supported:

## Two-phase operation:

| IOUT_OC_FAULT_LIMIT | OVERCURRENT FAULT LIMIT (A) |
| - | - |
| 0xDA80 | 20.0 |
| 0xDB53 | 26.6 |
| 0xE216 | 33.4 |
| 0xE280 | 40.0 |
| 0xE2EA | 46.6 |
| 0xE356 | 53.4 |
| 0xE3C0 | 60.0 |
| 0xEA15 | 66.6 |

## Three-phase operation:

| IOUT_OC_FAULT_LIMIT | OVERCURRENT FAULT LIMIT (A) |
| - | - |
| 0xDBC0 | 30.0 |
| 0xE27E | 39.9 |
| 0xE322 | 50.1 |
| 0xE3C0 | 60.0 |
| 0xEA2F | 69.9 |
| 0xEA81 | 80.1 |
| 0xEAD0 | 90.0 |
| 0xEB1F | 99.9 |

.

<!-- image -->

## IOUT\_OC\_FAULT\_RESPONSE

| Reference: | Standard Command | Stored in NVM: | Yes (User Store) |
| - | - | - | - |
| Command Code: | 0x47 | Format: | Bit Field |
| Data Bytes: | 1 | Units: | N/A |
| Transfer: | Read/Write Byte | Factory Value: | 0xF9 |

Description/Notes:

Refer to sections 10.5.2 and 15.9 of the PMBus Specification Part II.

This  device  supports  two  settings  for  the  overcurrent  fault  response,  which  are  as follows:

| IOUT_OC_FAULT_RESPONSE | MEANING |
| - | - |
| 0xC0 | Latchoff - no attempt is made to restart after a fault shutdown. |
| 0xF9 | Shutdown and attempt to restart continuously, with 50ms intervals, until commanded off or another fault condition causes the unit to shut down. |

Changes to the IOUT\_OC\_FAULT\_RESPONSE command only take effect when the output is disabled.

## IOUT\_OC\_WARN\_LIMIT

| Reference: | Standard Command | Stored in NVM: | Yes (User Store) |
| - | - | - | - |
| Command Code: | 0x4A | Format: | LINEAR11 |
| Data Bytes: | 2 | Units: | A |
| Transfer: | Read/Write Word | Factory Value: | PGMD Dependent |

Description/Notes:

Refer to Section 15.12 of the PMBus Specification Part II.

The IOUT\_OC\_WARN\_LIMIT command accepts any value between 0A and 110A.

The factory value of IOUT\_OC\_WARN\_LIMIT is determined by the pin-strapped value of IOUT\_OC\_FAULT\_LIMIT as follows:

## Two-phase operation:

| IOUT_OC_FAULT_LIMIT | IOUT_OC_FAULT_LIMIT | IOUT_OC_WARN_LIMIT | IOUT_OC_WARN_LIMIT |
| - | - | - | - |
| LINEAR11 | DECIMAL (A) | LINEAR11 | DECIMAL (A) |
| 0xDA80 | 20.0 | 0xDA40 | 18 |
| 0xDB53 | 26.6 | 0xDA40 | 18 |
| 0xE216 | 33.4 | 0xDBC0 | 30 |
| 0xE280 | 40.0 | 0xDBC0 | 30 |
| 0xE2EA | 46.6 | 0xE2A0 | 42 |
| 0xE356 | 53.4 | 0xE2A0 | 42 |
| 0xE3C0 | 60.0 | 0xE360 | 54 |
| 0xEA15 | 66.6 | 0xE360 | 54 |

<!-- image -->

## IOUT\_OC\_WARN\_LIMIT

## Three-phase operation:

| IOUT_OC_FAULT_LIMIT | IOUT_OC_FAULT_LIMIT | IOUT_OC_WARN_LIMIT | IOUT_OC_WARN_LIMIT |
| - | - | - | - |
| LINEAR11 | DECIMAL (A) | LINEAR11 | DECIMAL (A) |
| 0xDBC0 | 30.0 | 0xDA40 | 18 |
| 0xE27E | 39.9 | 0xDBC0 | 30 |
| 0xE322 | 50.1 | 0xE2A0 | 42 |
| 0xE3C0 | 60.0 | 0xE360 | 54 |
| 0xEA2F | 69.9 | 0xEA10 | 66 |
| 0xEA81 | 80.1 | 0xEA70 | 78 |
| 0xEAD0 | 90.0 | 0xEA70 | 78 |
| 0xEB1F | 99.9 | 0xEAD0 | 90 |

.

## OT\_FAULT\_LIMIT

Reference:

Standard Command

Stored in NVM:

Yes (User Store)

Command Code:

0x4F

Format:

LINEAR11

Data Bytes:

2

Units:

°C

Transfer:

Read/Write Word

Factory Value:

0xF258 (150°C)

Description/Notes:

Refer to Section 15.17 of the PMBus Specification Part II.

The  OT\_FAULT\_LIMIT  applies  to  both  the  internal  MAX20796  IC  temperature reported  by READ\_TEMPERATURE\_1 as  well  as  the  external  power-stage  IC temperature reported by READ\_TEMPERATURE\_2 . If either signal exceeds the limit value, the overtemperature fault is triggered.

OT\_FAULT\_LIMIT accepts values from 10°C to +150°C.

| OT_FAULT_RESPONSE | OT_FAULT_RESPONSE | OT_FAULT_RESPONSE | OT_FAULT_RESPONSE |
| - | - | - | - |
| Reference: | Standard Command | Stored in NVM: | Yes (User Store) |
| Command Code: | 0x50 | Format: | Bit Field |
| Data Bytes: | 1 | Units: | N/A |
| Transfer: | Read/Write Byte | Factory Value: | 0xB9 |

<!-- image -->

## OT\_FAULT\_RESPONSE

Description/Notes:

Refer to sections 10.5.1 and 15.18 of the PMBus Specification Part II.

This device supports two settings for the overtemperature fault response, which are as follows:

| OT_FAULT_RESPONSE | MEANING |
| - | - |
| 0x80 | Latchoff - no attempt is made to restart after a fault shutdown. |
| 0xB9 | Shutdown and attempt to restart continuously, with 50ms intervals, until commanded off or another fault condition causes the unit to shut down. |

Changes to the OT\_FAULT\_RESPONSE command only take effect when the output is disabled.

## OT\_WARN\_LIMIT

Reference:

Standard Command

Stored in NVM:

Yes (User Store)

Command Code:

0x51

Format:

LINEAR11

Data Bytes:

2

Units:

°C

Transfer:

Read Word

Factory Value:

0xF230 (140°C)

Description/Notes:

Refer to Section 15.19 of the PMBus Specification Part II.

The OT\_WARN\_LIMIT is always 10°C below the OT\_FAULT\_LIMIT value, and thus has a range of 0°C to 140°C.

The OT\_WARN\_LIMIT applies to both the internal MAX20796 IC temperature reported by READ\_TEMPERATURE\_1 as  well  as  the  external  power-stage  IC  temperature reported by READ\_TEMPERATURE\_2 .  If  either  signal exceeds the limit value, the warning is triggered.

## TON\_MAX\_FAULT\_LIMIT

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x62

Format:

LINEAR11

Data Bytes:

2

Units:

ms

Transfer:

Read Word

Factory Value:

TON\_RISE + 5ms

Description/Notes:

Refer to Section 16.3 of the PMBus Specification Part II.

The timer for TON\_MAX\_FAULT\_LIMIT is started when TON\_DELAY elapses and the ramp-up begins (coincident with the beginning of TON\_RISE ).

TON\_MAX\_FAULT\_LIMIT is automatically set to TON\_RISE + 5ms.

<!-- image -->

## TON\_MAX\_FAULT\_RESPONSE

| Reference: | Standard Command | Stored in NVM: | Yes (User Store) |
| - | - | - | - |
| Command Code: | 0x63 | Format: | Bit Field |
| Data Bytes: | 1 | Units: | N/A |
| Transfer: | Read/Write Byte | Factory Value: | 0xB9 |

Description/Notes:

Refer to sections 10.5.1 and 15.18 of the PMBus Specification Part II.

This device supports two settings for the maximum startup time fault response, which are as follows:

| TON_MAX_FAULT_RESPONSE | Meaning |
| - | - |
| 0x80 | Latchoff - no attempt is made to restart after a fault shutdown. |
| 0xB9 | Shutdown and attempt to restart continuously, with 50ms intervals, until commanded off or another fault condition causes the unit to shut down. |

Changes to the TON\_MAX\_FAULT\_RESPONSE command only take effect when the output is disabled.

## SLV\_FAULT\_RESPONSE

| Reference: | Analog Devices Specific | Stored in NVM: | Yes (User Store) |
| - | - | - | - |
| Command Code: | 0xD9 | Format: | Bit Field |
| Data Bytes: | 1 | Units: | N/A |
| Transfer: | Read/Write Byte | Factory Value: | 0xB9 |

Description/Notes:

The device can detect and respond to faults and protective actions that occur in the external power-stage device, if present. The fault response options are a subset of those listed in Section 10.5.1 of the PMBus Specification.

This device supports two settings for the external power-stage fault response, which are as follows:

| SLV_FAULT_RESPONSE | MEANING |
| - | - |
| 0x80 | Latchoff - no attempt is made to restart after a fault shutdown. |
| 0xB9 | Shutdown and attempt to restart continuously, with 50ms intervals, until commanded off or another fault condition causes the unit to shut down. |

Changes to the SLV\_FAULT\_RESPONSE command only take effect when the output is disabled.

<!-- image -->

## Status Commands

| CLEAR_FAULTS | CLEAR_FAULTS | CLEAR_FAULTS | CLEAR_FAULTS |
| - | - | - | - |
| Reference: | Standard Command | Stored in NVM: | N/A |
| Command Code: | 0x03 | Format: | N/A |
| Data Bytes: | 0 | Units: | N/A |
| Transfer: | Send Byte | Factory Value: | N/A |
| Description/Notes: | Refer to Section 15.1 of the PMBus Specification Part II. | Refer to Section 15.1 of the PMBus Specification Part II. | Refer to Section 15.1 of the PMBus Specification Part II. |

<!-- image -->

| SMBALERT_MASK | Standard Command |  | Stored | in NVM: | Yes (User |  | Store) |  |  |
| - | - | - | - | - | - | - | - | - | - |
| Reference: Command Code: | 0x1B Format: Bit Field | 0x1B Format: Bit Field | 0x1B Format: Bit Field | 0x1B Format: Bit Field | 0x1B Format: Bit Field | 0x1B Format: Bit Field | 0x1B Format: Bit Field | 0x1B Format: Bit Field | 0x1B Format: Bit Field |
| Data Bytes: | 1 |  |  |  | N/A |  |  |  |  |
| Transfer: | Block Write-Block Read Process Call/Write Word |  | Units: Factory | Value: | See |  | Description/Notes |  |  |
| Description/Notes: | Refer to Section 15.38 of the PMBus Specification Part II. The SMBALERT_MASK command can be used to prevent a status bit, for a fault or warning condition, from asserting the ALERT ( SMBALERT# ) signal. See SMBALERT# section for a description of this signal's purpose and behavior. All MAX20796 STATUS_x registers (except STATUS_BYTE , STATUS_WORD, STATUS_OTHER ) can have their bits masked using SMBALERT_MASK. simplicity of implementation, mask bits for STATUS_x register bits that are supported are always set to zero. |  |  | only, | can | be not | SMBALERT_MASK | given the and For not or register of |  |
| Description/Notes: | Note that the STATUS_MFR_SPECIFIC register only entirely masked entirely unmasked; for this register bit-by-bit masking is supported. The factory mask setting for all sources is 0x00 (unmasked). The for command are Write The command to choice: | commands shown Transaction: packet W A | packet formats as follows: format is used SMBALERT_MASK Command Code | writing mask STATUS_x Command Code | and reading the bits of A | the a specific A | status PEC Byte | A P |  |
| Description/Notes: | the 'Mask Byte' bits that are set to '1' result register to be masked from asserting the |  |  |  | the |  | OPTIONAL |  |  |
| Description/Notes: | Here, status |  |  |  | in |  |  |  |  |
| Description/Notes: | Device Address S |  | A |  | Mask | Byte |  |  |  |
| Description/Notes: |  |  |  |  | ALERT | matching signal. | bits in the | chosen |  |

<!-- image -->

## SMBALERT\_MASK

## Read Transaction:

The  command  packet  format  is  used  for  retrieving  a  specific  status  register's SMBALERT\_MASK settings:

<!-- image -->

Note that for all SMBALERT\_MASK read transactions, 'Block Count' is always equal to  '0x01'.  And  once  again,  the  'Mask  Byte'  bits  that  are  set  to  '1'  indicate  that  the corresponding bit of the chosen status register has been masked from asserting the ALERT signal.

## STATUS\_BYTE

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x78

Format:

Bit Field

Data Bytes:

1

Units:

N/A

Transfer:

Read Byte

Factory Value:

N/A

Description/Notes:

Refer to Section 17.1 of the PMBus Specification Part II.

## BIT MEANING

- 7 Busy

- 6 Off

- 5 VOUT OV Fault

- 4 IOUT OC Fault

- 3 -

- 2 TEMPERATURE Faults

- 1 CML Faults

- 0 NONE OF THE ABOVE: A fault or warning not listed in bits [7:1] of STATUS\_BYTE has occurred.

.

<!-- image -->

## STATUS\_WORD

Reference:

Command Code:

Data Bytes:

Transfer:

Description/Notes:

Standard Command

0x79

2

Read Word Stored in NVM:

Format:

Units:

Factory Value:

No

Bit Field

N/A

N/A

Refer to Section 17.2 of the PMBus Specification Part II.

|  | BIT | MEANING |
| - | - | - |
| High Byte | 15 | VOUT Fault |
| High Byte | 14 | IOUT Fault |
| High Byte | 13 | VIN Fault |
| High Byte | 12 | Manufacturer-specific faults and warnings |
| High Byte | 11 | POWER_GOOD# (Power-Good signal not asserted) |
| High Byte | 10 | - |
| High Byte | 9 | OTHER (First to assert ALERT ) |
| High Byte | 8 | UNKNOWN: A fault type not given in bits [15:1] of the STATUS_WORD has been detected. |
| Low Byte | 7 | Busy |
| Low Byte | 6 | Off |
| Low Byte | 5 | VOUT OV Fault |
| Low Byte | 4 | IOUT OC Fault |
| Low Byte | 3 | - |
| Low Byte | 2 | TEMPERATURE Faults |
| Low Byte | 1 | CML Faults |
| Low Byte | 0 | NONE OF THE ABOVE: A fault or warning not listed in bits [7:1] of STATUS_BYTE has occurred. |

.

<!-- image -->

## STATUS\_VOUT

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x7A

Format:

Bit Field

Data Bytes:

1

Units:

N/A

Transfer:

Read Byte

Factory Value:

N/A

Description/Notes:

Refer to Section 17.3 of the PMBus Specification Part II.

## BIT MEANING

- 7 VOUT OV Fault

- 6 VOUT OV Warning

- 5 VOUT UV Warning

- 4 VOUT UV Fault

- 3 VOUT MAX or VOUT MIN Warnings

- 2 TON MAX Fault

1

-

0 -

.

## STATUS\_IOUT

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x7B

Format:

Bit Field

Data Bytes:

1

Units:

N/A

Transfer:

Read Byte

Factory Value:

N/A

Description/Notes:

Refer to Section 17.4 of the PMBus Specification Part II.

## BIT MEANING

- 7 IOUT OC Fault

6

-

- 5 IOUT OC Warning

4

-

3

-

2

-

1

-

0

-

.

<!-- image -->

## STATUS\_INPUT

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x7C

Format:

Bit Field

Data Bytes:

1

Units:

N/A

Transfer:

Read Byte

Factory Value:

N/A

Description/Notes:

Refer to Section 17.5 of the PMBus Specification Part II.

## BIT MEANING

7 -

6 -

5 -

4

-

3 Unit Off due to Low Input Voltage

2 -

1 -

0 -

.

## STATUS\_TEMPERATURE

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x7D

Format:

Bit Field

Data Bytes:

1

Units:

N/A

Transfer:

Read Byte

Factory Value:

N/A

Description/Notes:

Refer to Section 17.6 of the PMBus Specification Part II.

## BIT MEANING

7 OT Fault

6 OT Warning

5 -

4 -

3 -

2 -

1 -

0 -

.

<!-- image -->

## STATUS\_CML

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x7E

Format:

Bit Field

Data Bytes:

1

Units:

N/A

Transfer:

Read Byte

Factory Value:

N/A

Description/Notes:

Refer to Section 17.7 of the PMBus Specification Part II.

## BIT MEANING

- 7 Invalid or Unsupported Command Received

- 6 Invalid or Unsupported Data Received

- 5 Packet Error Check Failed

- 4 Nonvolatile Memory Error Detected

3

-

- 2 - (Reserved, per PMBus specification)

- 1 A communication fault other than the ones listed in this table has occurred.

- 0 Other Memory or Logic Fault (User Stores not available or depleted)

.

## STATUS\_OTHER

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x7F

Format:

Bit Field

Data Bytes:

1

Units:

N/A

Transfer:

Read Byte

Factory Value:

N/A

Description/Notes:

Refer to Section 17.9 of the PMBus Specification Part II.

## BIT MEANING

7

-

6

-

5

-

4

-

3

-

2

-

1

-

- 0 First to assert ALERT

.

<!-- image -->

## STATUS\_MFR\_SPECIFIC

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x80

Format:

Bit Field

Data Bytes:

1

Units:

N/A

Transfer:

Read Byte

Factory Value:

N/A

Description/Notes:

Refer to Section 17.9 of the PMBus Specification Part II.

## Bit Meaning

7 -

6 -

- 5 Unit off for low VCC voltage

4

-

- 3 External pin-strap resistor (R\_ADDR, PGMx) over/under-range fault

- 2 External power-stage (slave) fault

- 1 SNSP pin open fault

- 0 PWM pin open fault

.

<!-- image -->

## Telemetry Commands

READ\_VIN

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x88

Format:

LINEAR11

Data Bytes:

2

Units:

V

Transfer:

Read Word

Factory Value:

N/A

Description/Notes:

Refer to Section 18.1 of the PMBus Specification Part II.

## READ\_VOUT

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x8B

Format:

ULINEAR16

Data Bytes:

2

Units:

V

Transfer:

Read Word

Factory Value:

N/A

Description/Notes:

Refer to Section 18.4 of the PMBus Specification Part II.

The READ\_VOUT command returns the voltage at the feedback pin; the value is not adjusted for any external divider that might be present.

## READ\_IOUT

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x8C

Format:

LINEAR11

Data Bytes:

2

Units:

A

Transfer:

Read Word

Factory Value:

N/A

Description/Notes:

Refer to Section 18.5 of the PMBus Specification Part II.

## READ\_TEMPERATURE\_1

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x8D

Format:

LINEAR11

Data Bytes:

2

Units:

°C

Transfer:

Read Word

Factory Value:

N/A

Description/Notes:

Refer to Section 18.6 of the PMBus Specification Part II.

The device uses READ\_TEMPERATURE\_1 to report the highest of its internal power- stages' (i.e., die) junction temperatures.

<!-- image -->

## READ\_TEMPERATURE\_2

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x8E

Format:

LINEAR11

Data Bytes:

2

Units:

°C

Transfer:

Read Word

Factory Value:

N/A

Description/Notes:

Refer to Section 18.6 of the PMBus Specification Part II.

The device uses READ\_TEMPERATURE\_2 to report the junction temperature of the external  power  stage,  if  present.  If  no  external  power  stage  is  present,  the READ\_TEMPERATURE\_2 command returns a value of 0°C.

## TELEMETRY\_ADDR

Reference:

Analog Devices Specific

Stored in NVM:

No

Command Code:

0xFC

Format:

Unsigned Integer

Data Bytes:

1

Units:

N/A

Transfer:

Read/Write Byte

Factory Value:

0x00

Description/Notes:

This command sets the telemetry register address to be read using TELEMETRY\_DATA .

This pair of commands provides access to device parameters that are digitized, but not associated with a dedicated PMBus telemetry command.

## TELEMETRY\_DATA

Reference:

Analog Devices Specific

Stored in NVM:

No

Command Code:

0xFD

Format:

Unsigned Integer

Data Bytes:

2

Units:

N/A

Transfer:

Read Word

Factory Value:

N/A

Description/Notes:

This command returns the raw ADC data for the telemetry register address specified by TELEMETRY\_ADDR .

This pair of commands provides access to device parameters that are digitized, but not associated with a dedicated PMBus telemetry command.

<!-- image -->

## Inventory Information and Device Identification Commands

CAPABILITY

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0x19

Format:

Bit Field

Data Bytes:

1

Units:

N/A

Transfer:

Read Byte

Factory Value:

0xD0

Description/Notes:

Refer to Section 11.12 of the PMBus Specification Part II.

The following features are supported by this device:

- Packet Error Checking

- 1MHz bus speed

- SMBALERT#

- LINEAR11 numeric format

| PMBUS_REVISION | PMBUS_REVISION | PMBUS_REVISION | PMBUS_REVISION |
| - | - | - | - |
| Reference: | Standard Command | Stored in NVM: | No |
| Command Code: | 0x98 | Format: | Bit Field |
| Data Bytes: | 1 | Units: | N/A |
| Transfer: | Read Byte | Factory Value: | 0x33 (Revision 1.3, Parts and II) |
| Description/Notes: | Refer to Section 22.1 of the PMBus Specification Part II. | Refer to Section 22.1 of the PMBus Specification Part II. | Refer to Section 22.1 of the PMBus Specification Part II. |

| MFR_MODEL | MFR_MODEL | MFR_MODEL | MFR_MODEL |
| - | - | - | - |
| Reference: | Standard Command | Stored in NVM: | Yes (Inventory Store) |
| Command Code: | 0x9A | Format: | ASCII string |
| Data Bytes: | 1-3 | Units: | N/A |
| Transfer: | Read/Write Block | Factory Value: | Null |
| Description/Notes: | Refer to Section 22.2.2 of the PMBus Specification Part II. | Refer to Section 22.2.2 of the PMBus Specification Part II. | Refer to Section 22.2.2 of the PMBus Specification Part II. |

<!-- image -->

## MFR\_REVISION

| Reference: | Standard Command | Stored in NVM: | Yes (Inventory Store) |
| - | - | - | - |
| Command Code: | 0x9B | Format: | ASCII string (alphanumeric) |
| Data Bytes: | 1-3 | Units: | N/A |
| Transfer: | Read/Write Block | Factory Value: | Null |

Description/Notes:

Refer to Section 22.2.3 of the PMBus Specification Part II.

The MFR\_REVISION command can be used to store an ASCII string that is used to identify a system revision level, configuration identification code, or module revision number of the choice.

The byte length of this text string is arbitrary, and up to three ASCII characters may be saved  to  the  single-use  nonvolatile  'Inventory'  memory  bank  by  sending  the STORE\_INVENTORY command.

This command accepts strings containing only the ASCII alphanumeric characters: 09, A-Z, and a-z. Other ASCII characters outside these ranges are not returned correctly upon read-back.

## IC\_DEVICE\_ID

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0xAD

Format:

ASCII string

Data Bytes:

13

Units:

N/A

Transfer:

Read Block

Factory Value:

MAX20796ETMA1

Description/Notes:

Refer to Section 22.2.7 of the PMBus Specification Part II.

The IC\_DEVICE\_ID for this device is a 13-character ASCII string used to represent the part number of the IC. For this part, this command reads: 'MAX20796ETMA1.'

## IC\_DEVICE\_REV

Reference:

Standard Command

Stored in NVM:

No

Command Code:

0xAE

Format:

ASCII string

Data Bytes:

3

Units:

N/A

Transfer:

Read Block

Factory Value:

Die Revision (Various)

Description/Notes:

Refer to Section 22.2.8 of the PMBus Specification Part II.

The default value is the product revision number stored as an ASCII string. The Maxim Digital PowerTool™ GUI uses this information to identify the supported command set for a specific device version.

<!-- image -->

## Security Commands

WRITE\_PROTECT

| Reference: | Standard Command | Stored in NVM: | Yes (User Store) |
| - | - | - | - |
| Command Code: | 0x10 | Format: | Bit Field |
| Data Bytes: | 1 | Units: | N/A |
| Transfer: | Read/Write Byte | Factory Value: | 0x00 |

Description/Notes:

Refer to Section 11.1 of the PMBus Specification Part II.

Supported values for the WRITE\_PROTECT command are as follows:

| WRITE_PROTECT | MEANING |
| - | - |
| 0x80 | Disables all writes except to the WRITE_PROTECT command |
| 0x40 | Disables all writes except to the WRITE_PROTECT and OPERATION commands |
| 0x20 | Disables all writes except to the WRITE_PROTECT, OPERATION , ON_OFF_CONFIG, and VOUT_COMMAND commands |
| 0x00 | Enables writes to all commands |

Note that Send Byte commands are still accepted even when WRITE\_PROTECT is set  to  a  non-zero  value,  which  allows  storing  the  state  of  WRITE\_PROTECT  in nonvolatile memory. (This is compatible with the PMBus specification because Send Byte is not a data-write operation.)

<!-- image -->

## FORCE\_PEC

Reference:

Analog Devices Specific

Stored in NVM:

No

Command Code:

0xF2

Format:

Bit Field

Data Bytes:

1

Units:

N/A

Transfer:

Read/Write Byte

Factory Value:

0x00

Description/Notes:

This  command  enables  or  disables  a  special  mode,  wherein  the  device  does  not accept any write transactions (including Send Byte transactions) if a valid packet error check PEC byte is not included in the transaction.

Supported values for the FORCE\_PEC command are as follows:

| FORCE_PEC | MEANING |
| - | - |
| 0x00 | Normal PMBus operation. The PEC byte is optional: if sent, it must be correct, but if not sent, the data byte(s) are accepted according to their normal criteria. |
| 0x01 | PEC byte is mandatory: Write-Byte, Write-Word, Block-Write, or Send Byte transactions are not accepted without a valid PEC byte at the end of the transaction. This mode enhances communication security by requiring all writes to the device to undergo the PEC calculation check. |

.

<!-- image -->

## Memory and Storage Commands

## STORE\_USER\_ALL

Reference:

Standard Command

Stored in NVM:

N/A

Command Code:

0x15

Format:

N/A

Data Bytes:

0

Units:

N/A

Transfer:

Send Byte

Factory Value:

N/A

Description/Notes:

Refer to Section 11.6 of the PMBus Specification Part II.

When the STORE\_USER\_ALL command is sent, the contents of the working PMBus memory (volatile RAM) are written into the User Store.

The  device  features  640  bits  of  One-Time  Programmable  (OTP)  memory  for nonvolatile storage of general PMBus command values. Each successful attempt to store the PMBus command data consumes 128 bits, for a total of five possible stores.

The STORE\_USER\_ALL command can only be sent when the output is disabled. If the command is sent during regulation, it is NACKed and bit 7 of STATUS\_CML is set.

To successfully execute the STORE\_USER\_ALL command, there must be at least one 128-bit 'unit' of OTP memory available, as reported by the OTP\_REMAINING command. If STORE\_USER\_ALL is sent when OTP\_REMAINING = 0 (all five stores have been utilized), the command is NACKed and bits 7 and 0 of STATUS\_CML are set.

See  the Memory  Loading  and  Nonvolatile  PMBus  Memory section  for  more information on the use of this command and a list of the settings that are stored in the User Store nonvolatile memory.

| RESTORE_USER_ALL | RESTORE_USER_ALL | RESTORE_USER_ALL | RESTORE_USER_ALL |
| - | - | - | - |
| Reference: | Standard Command | Stored in NVM: | N/A |
| Command Code: | 0x16 | Format: | N/A |
| Data Bytes: | 0 | Units: | N/A |
| Transfer: | Send Byte | Factory Value: | N/A |
| Description/Notes: | Refer to Section 11.7 of the PMBus Specification Part II. | Refer to Section 11.7 of the PMBus Specification Part II. | Refer to Section 11.7 of the PMBus Specification Part II. |

<!-- image -->

<!-- image -->

## RESTORE\_USER\_ALL

RESTORE\_USER\_ALL is sent when OTP\_REMAINING =  5  (no  PMBus  data  has been stored), the command is NACKed and bits 7 and 0 of STATUS\_CML are set.

See  the Memory  Loading  and  Nonvolatile  PMBus  Memory section  for  more information on the use of this command.

| OTP_REMAINING | OTP_REMAINING | OTP_REMAINING | OTP_REMAINING |
| - | - | - | - |
| Reference: | Analog Devices Specific | Stored in NVM: | No |
| Command Code: | 0xDD | Format: | Unsigned integer |
| Data Bytes: | 2 | Units: | Bytes |
| Transfer: | Read Word | Factory Value: | 0x0005 (Five stores remaining) |
| Description/Notes: | The OTP_REMAINING command returns a count of the remaining units of OTP memory, where each unit can contain one set of 'User Store' PMBus command values. | The OTP_REMAINING command returns a count of the remaining units of OTP memory, where each unit can contain one set of 'User Store' PMBus command values. | The OTP_REMAINING command returns a count of the remaining units of OTP memory, where each unit can contain one set of 'User Store' PMBus command values. |

| STORE_INVENTORY | STORE_INVENTORY | STORE_INVENTORY | STORE_INVENTORY |
| - | - | - | - |
| Reference: | Analog Devices Specific | Stored in NVM: | N/A |
| Command Code: | 0xE9 | Format: | N/A |
| Data Bytes: | 0 | Units: | N/A |
| Transfer: | Send Byte | Factory Value: | N/A |
| Description/Notes: | The devices feature 128 bits of OTP for nonvolatile storage of PMBus inventory command values and control-loop compensation parameters. | The devices feature 128 bits of OTP for nonvolatile storage of PMBus inventory command values and control-loop compensation parameters. | The devices feature 128 bits of OTP for nonvolatile storage of PMBus inventory command values and control-loop compensation parameters. |

## RESTORE\_MAXIM\_ALL

| Reference: | Analog Devices Specific | Stored in NVM: | N/A |
| - | - | - | - |
| Command Code: | 0xEA | Format: | N/A |
| Data Bytes: | 0 | Units: | N/A |
| Transfer: | Send Byte | Factory Value: | N/A |

Description/Notes:

This  command  restores  all  PMBus  commands  to  their  factory  values  in  working memory (volatile RAM). For commands that are set by an external pin-strap resistor, sending the RESTORE\_MAXIM\_ALL restores the value set by the external resistance detected at initialization.

To make these 'factory' PMBus command values persist through a power cycle, the RESTORE\_MAXIM\_ALL needs to be followed by the STORE\_USER\_ALL command.

The RESTORE\_MAXIM\_ALL command can only be sent when the output is disabled.

See  the Memory  Loading  and  Nonvolatile  PMBus  Memory section  for  more information on the use of this command.

<!-- image -->

## SMBALERT#

The MAX20796 adheres to Section A.2 of Revision 3.0 of the SMBus Specification as well as Section 10.3 of Revision 1.3 of the PMBus Specification (Part II). These outline the required behavior of the SMBALERT# (i.e., the ALERT ) signal.

The purpose of the SMBALERT# signal is to notify the user or the host that the part wishes to communicate. If the part identifies a fault or warning, it responds by flagging the appropriate status bit and pulling the SMBALERT# signal low (provided that the status bit has not already been masked using the SMBALERT\_MASK command). By default, all status bits in the MAX20796 are unmasked and, therefore, pull the SMBALERT# signal low.

Even once all unmasked fault conditions and their respective status bits have been cleared, the SMBALERT# signal stays LOW until one of the following conditions is met:

- A CLEAR\_FAULTS command is sent
- The part is re-enabled (after being disabled)
- An Alert Response Address has been received

If any of these items listed is executed before all unmasked fault conditions and their respective status bits have been cleared, the SMBALERT# signal is immediately reasserted low.

## Alert Response Address

The SMBus Alert Response Address (ARA) has a pre-defined address value of 0001 100b, which is reserved for the ARA and cannot be used for any other purpose.

When the host performs a read operation using the ARA, any device that has pulled SMBALERT# low responds to the read request by sending its respective device address. Once the host acknowledges (ACKs) the device address, the device stops asserting SMBALERT# low.

If there are multiple devices pulling SMBALERT# low, the device with the lowest device address responds to the ARA first. The SMBALERT# signal continues to stay low after this device has stopped asserting it due to the other devices that are asserting it too. As the SMBALERT# has stayed low at the completion of the message transfer, the host knows to read the ARA again. It continues to do so until all devices pulling SMBALERT# low have responded, thus allowing the signal to be released high.

The ARA command packet format uses a modified Receive Byte operation as follows:

<!-- image -->

Note that the device address can be followed by either a Read or Write bit-it is 'Not Important' (X).

<!-- image -->

## Memory Loading and Nonvolatile PMBus Memory

The MAX20796 allows users to store active PMBus command settings to nonvolatile memory, therefore, allowing these settings to later be recalled. This is implemented using OTP memory. The MAX20796 supports two separate commands, STORE\_USER\_ALL and STORE\_INVENTORY , for this function, each of which stores a distinct set of PMBus command settings.

## Order of Memory Loading and Precedence

The MAX20796 adheres to Section 6.1 of Revision 1.3 of the PMBus Specification (Part II). This outlines the order with which PMBus command parameters are set in a PMBus device.

When the MAX20796 is powered up, it performs automatic initialization of the working memory and sequentially loads settings from several sources (hard-coded logic, pin-strap settings, and fieldprogrammable nonvolatile memory). This is done in the order outlined by the PMBus specification. Moreover, when new settings are loaded for a command that has already been programmed from a different source, the new settings overwrite the old values that are already in the working memory.

This is illustrated in the given figure, where the numbers indicate the order with which memory is loaded upon initial power-up. However, the various PMBus Memory Commands shown can be used to store or load memory at any point after the part has already been initialized.

<!-- image -->

As shown in the figure, the first set of values loaded into the working memory, upon initial power-up, are any hard-coded 'factory' values determined by the IC design.

<!-- image -->

<!-- image -->

The second set of values loaded into the working memory come from the pin-strap resistors external to the IC. If any of the values programmed by the pin-strap resistors are for commands that have already been hard-coded, the pin-strap values overwrite the previously loaded hard-coded values.

The third set of values are loaded from the nonvolatile memory, provided that at least one User Store has been executed. The values loaded are the settings that have been saved in the most recent User Store. If the Inventory Store has also already been saved, these values are also loaded at this time. If any of the values loaded from nonvolatile memory are for commands that have already been either hard-coded or programmed using pin-strap resistors, then the nonvolatile memory values overwrite the previous settings.

Finally, once the device has completed its initialization by loading settings from the three prior sources, it begins to accept commands from the PMBus interface. Provided their specific prerequisites have been met, commands written using PMBus always overwrite any prior settings.

## Procedure for Executing Memory Commands

To execute a User Store and save the device's active fundamental settings in nonvolatile memory, the STORE\_USER\_ALL command needs to be sent through PMBus. For the store to be successful, the part must first be disabled, and it must be ensured that the total available stores have not been exhausted-the remaining number of stores can be checked by reading the OTP\_REMAINING command.

To execute an Inventory Store and save the device's active inventory and loop-compensation settings in nonvolatile memory, the STORE\_INVENTORY command needs to be sent through PMBus. However, the STORE\_INVENTORY command does not work if more than one User Store has been used. Therefore, if it is desired to save the Inventory Store settings, the STORE\_INVENTORY command must be sent while OTP\_REMAINING is still either 0x0004 or 0x0005.

Once at least one User Store has been executed, sending the RESTORE\_USER\_ALL command loads the most recent User Store bank and the Inventory Store bank, if it has been saved, to the part's working memory. The RESTORE\_USER\_ALL command should not be sent if the STORE\_USER\_ALL command has not been sent before (i.e., if OTP\_REMAINING is still 0x0005).

Moreover, when the device first powers up, it initializes with the settings from the most recent User Store bank and Inventory Store bank, if they have been saved, overriding any hard-coded or pinstrap values for the same settings.

The MAX20796 also supports the manufacturer-specific RESTORE\_MAXIM\_ALL command. Sending this command causes the device to return to a 'fresh' state, by loading all hard-coded and pin-strap command values, with pin-strap values taking precedence. If the user wishes for the part to also initialize in its 'fresh' state, the RESTORE\_MAXIM\_ALL command needs to be followed by a STORE\_USER\_ALL command.

Each of these commands is fully described in the Memory and Storage Commands section.

## User Store Contents

The following table lists all the commands that have their active settings saved in nonvolatile memory after a User Store.

| COMMAND CODE | COMMAND NAME | DESCRIPTION |
| - | - | - |
| 0x02 | ON_OFF_CONFIG | EN pin and PMBus OPERATION command setting |
| 0x10 | WRITE_PROTECT | Level of protection provided by the device against accidental changes |
| 0x1B | SMBALERT_MASK | Selectively mask the assertion of the ALERTB output |
| 0x21 | VOUT_COMMAND | Feedback reference voltage setpoint |
| 0x22 | VOUT_TRIM | Fixed offset voltage for trimming output voltage |
| 0x33 | FREQUENCY_SWITCH | Switching frequency |
| 0x41 | VOUT_OV_FAULT_RESPONSE | Output/feedback overvoltage fault response |
| 0x42 | VOUT_OV_WARN_LIMIT | Output/feedback overvoltage warning threshold |
| 0x43 | VOUT_UV_WARN_LIMIT | Output/feedback undervoltage warning threshold |
| 0x45 | VOUT_UV_FAULT_RESPONSE | Output/feedback undervoltage fault response |
| 0x47 | IOUT_OC_FAULT_RESPONSE | Positive overcurrent fault response |
| 0x4A | IOUT_OC_WARN_LIMIT | Positive overcurrent warning threshold |
| 0x4F | OT_FAULT_LIMIT | Overtemperature fault threshold |
| 0x50 | OT_FAULT_RESPONSE | Overtemperature fault response |
| 0x60 | TON_DELAY | Delay time between enable condition and beginning of output ramp-up |
| 0x61 | TON_RISE | Output ramp-up time |
| 0x63 | TON_MAX_FAULT_RESPONSE | Maximum output ramp-up time fault response |
| 0x64 | TOFF_DELAY | Delay time between loss of enable condition and beginning of output ramp-down |
| 0x65 | TOFF_FALL | Output ramp-down time |
| 0xD5 | LEAD_LAG | Voltage-loop lead/lag compensator configuration |
| 0xD9 | SLV_FAULT_RESPONSE | External power-stage fault response |

All commands that are listed in this table are fully described in their designated sections within this document.

## Inventory Store Contents

The following table lists all the commands that have their active settings saved in nonvolatile memory after an Inventory Store.

| COMMAND CODE | COMMAND NAME | DESCRIPTION |
| - | - | - |
| 0x20 | VOUT_MODE | Output voltage data format and mantissa exponent |
| 0x9A | MFR_MODEL | User-determined identifier for a system name, rail name or number, or module |

<!-- image -->

<!-- image -->

| COMMAND CODE | COMMAND NAME |
| - | - |
| 0x9B | MFR_REVISION |
| 0xD4 | PWM_RAMP |
| 0xE7 | IDES_GAIN |
| 0xE8 | F_ZERO |
| 0xF1 | ROCR_RINT |

All commands that are listed in this table are fully described in their designated sections within this document.

## Trademarks

SMBus is a trademark of SMIF, Inc.

PMBus is a trademark of SMIF, Inc.

Maxim Digital PowerTool is a trademark of Analog Devices, Inc.

<!-- image -->

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 12/23 | Initial release | - |

©2023 Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog  Devices  for  its  use,  nor  for  any  infringements  of  patents  or  other  rights  of  third  parties  that  may  result  from  its  use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

<!-- image -->