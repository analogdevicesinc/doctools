<!-- lastmod 2025-02-14 -->
<!-- image -->

## MAX20840T PMBus Command Set User Guide

UG2177; Rev 0; 2/25

## Abstract

This user guide lists and describes the Power Management Bus (PMBus) commands implemented in the MAX20840T integrated step-down switching regulator. Standard commands from the PMBus specification are not described in detail unless there are deviations from the PMBus specification functionality. Analog Devices, Inc.'s manufacturer-specific commands are fully described in this document.

## Table of Contents

| Introduction ...................................................................................................................................4 |
| - |
| PMBus Communication Protocol ..................................................................................................5 |
| MAX20840T List of PMBus Commands........................................................................................9 |
| On, Off, and Margin Testing Related Commands.......................................................................11 |
| OPERATION .................................................................................................................................11 |
| ON_OFF_CONFIG........................................................................................................................11 |
| Output Voltage Related Commands ...........................................................................................12 |
| VOUT_MODE................................................................................................................................12 |
| VOUT_COMMAND........................................................................................................................12 |
| VOUT_MAX...................................................................................................................................12 |
| Switching Frequency and Configuration Commands..................................................................13 |
| MFR_PINSTRAP...........................................................................................................................13 |
| MFR_SCENARIO_0......................................................................................................................14 |
| MFR_SCENARIO_1......................................................................................................................15 |
| MFR_SCENARIO_2......................................................................................................................16 |
| Status Commands.......................................................................................................................17 |
| STATUS_WORD...........................................................................................................................18 |
| STATUS_BYTE.............................................................................................................................17 |
| STATUS_VOUT ............................................................................................................................19 |
| STATUS_IOUT..............................................................................................................................19 |
| STATUS_INPUT............................................................................................................................20 |
| STATUS_TEMPERATURE...........................................................................................................20 |
| STATUS_CML...............................................................................................................................21 |
| STATUS_MFR_SPECIFIC............................................................................................................21 |
| Telemetry Commands.................................................................................................................22 |
| READ_VIN.....................................................................................................................................22 |
| READ_VOUT.................................................................................................................................22 |
| READ_IOUT..................................................................................................................................22 |
| READ_TEMPERATURE_1 ...........................................................................................................22 |

<!-- image -->

<!-- image -->

| Inventory Information and Device Identification Commands.......................................................23 |
| - |
| CAPABILITY..................................................................................................................................23 |
| IC_DEVICE_ID..............................................................................................................................23 |
| IC_DEVICE_REV..........................................................................................................................23 |
| Security Commands....................................................................................................................24 |
| WRITE_PROTECT........................................................................................................................24 |

## Introduction

This  document  lists  and  describes  the  PMBus™  commands  implemented  in  the  MAX20840T integrated  step-down  switching  regulator.  The  MAX20840T  implements  a  subset  of  the  PMBus application  profile  commands  for  DC-DC  point  of  loads.  Standard  commands  from  the  PMBus specification are not described in detail unless there are deviations from the PMBus specification functionality. Analog Devices manufacturer-specific commands are fully described in this document.

The MAX20840T's command functionality is based on revision 1.3 of the PMBus Specification, which is  therefore referenced throughout this document. The PMBus specifications can be found on the PMBus and SMBus™ organization websites .

https://pmbus.org/current-specifications/ http://smbus.org/specs/

The commands in this document are presented in the following format:

| <COMMAND_NAME> | <COMMAND_NAME> | <COMMAND_NAME> | <COMMAND_NAME> |
| - | - | - | - |
| Reference: | <'Standard Command' or 'Analog Devices Specific'> |  |  |
| Command Code: | <Hex value> | Format: | <Data format> |
| Data Bytes: | <Byte count> | Units: | <Unit of measure> |
| Transfer: | <SMBus transaction type> | Factory Value: | <Factory setting> |
| Description/Notes: | <Command definition if specific to Analog Devices, or notes on command functionality where it differs from the PMBus specification> | <Command definition if specific to Analog Devices, or notes on command functionality where it differs from the PMBus specification> | <Command definition if specific to Analog Devices, or notes on command functionality where it differs from the PMBus specification> |

<!-- image -->

## PMBus Communication Protocol

This section describes the protocol and command packet formats required for executing PMBus transactions on the MAX20840T. This has been implemented in compliance with the PMBus Specification Rev. 1.3 (Part II).

## Bit and Byte Symbols Legend

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

| BIT/BYTE SYMBOL | NO. OF BITS | DESCRIPTION |
| - | - | - |
| GRAY-COLORED SYMBOL | Various | The host is asserting the SDA signal and, therefore, the bit or byte is sent from the host to the MAX20840T device. |
| BLUE-COLORED SYMBOL | Various | The MAX20840T device is asserting the SDA signal and, therefore, the bit or byte is sent from the device to the host. |
| S | 0 | START condition: SCL and SDA lines are initially high; SDA transitions low while SCL is high; SCL transitions low thereafter. This indicates the start of a transaction. |
| S R | 0 | REPEATED START condition: Behaves the same as a standard START condition except that it is sent after a START condition without there being a STOP condition in between. |
| P | 0 | STOP condition: SCL and SDA lines are initially low; SCL transitions high while SDA is low; SDA transitions high thereafter. This indicates the completion of a transaction. |
| R | 1 | Read bit: logic-high |
| W | 1 | Write bit: logic-low |
| A | 1 | ACK (Acknowledge): If a byte transaction is successful, the receiver sends an ACK by pulling SDA low for the next SCL pulse. |
| N A | 1 | NACK (No-acknowledge): If the receiver sends a NACK by leaving SDA high for the next SCL pulse, this indicates either a fatal condition or the end of a transaction. |
| DEVICE ADDRESS | 7 | Each MAX20840T device's 7-bit address can be configured using the PGM0 resistor. The host sends this address at the start of a transaction to select the device it wishes to communicate with. The device address must always be followed by either a Read or Write bit to complete the byte and indicate the type of transaction. |
| COMMAND CODE | 8 | All supported PMBus commands have an associated command code to indicate which command the host wishes to execute. |
| DATA BYTE | 8 | Depending on the command's transaction type, a varying number of data bytes may be included (Send Byte: 0, Read/Write Byte: 1, Read/Write Word: 2, Read/Write Block: 2+). |

<!-- image -->

<!-- image -->

| BIT/BYTE SYMBOL | NO. OF BITS | DESCRIPTION |
| - | - | - |
| PEC BYTE | 8 | Packet Error Check (PEC) Byte: Optional byte that is sent at the end of the transaction to protect against data corruption; calculated using a CRC-8 checksum. |

## Read Transaction Protocol

There are three main types of read transactions that are used by this part: Read Byte, Read Word, and Read Block. The command packet format for a read transaction is dependent on the specific transaction type, which varies with respect to each PMBus command. The appropriate read transaction type for each command is specified in its designated section within this document.

The following command packet format should be used for a Read Byte operation:

<!-- image -->

The following command packet format should be used for a Read Word operation:

<!-- image -->

The following command packet format should be used for a Read Block operation:

<!-- image -->

## Write Transaction Protocol

There are two main types of write transactions that are used by this part: Write Byte and Write Word. The command packet format for a write transaction is dependent on the specific transaction type, which varies with respect to each PMBus command. The appropriate write transaction type for each command is specified in its designated section within this document.

The following command packet format should be used for a Write Byte operation:

<!-- image -->

The following command packet format should be used for a Write Word operation:

<!-- image -->

## Send Byte Transaction Protocol

The following command packet format should be used for a Send Byte operation:

<!-- image -->

<!-- image -->

## PMBus Timing Diagram

The timing diagrams below illustrate the transaction protocol for the two parts of a Read Byte transaction as an example-starting from the STOP condition of the previous transaction and leading up to the STOP condition of the Read Byte transaction itself.

<!-- image -->

<!-- image -->

## MAX20840T List of PMBus Commands

The following table lists and summarizes the PMBus commands that are supported by the MAX20840T, providing a brief description of each command as well as its command code, transaction type, data format, and factory value, where applicable.

| COMMAND CODE | COMMAND NAME | DESCRIPTION | TYPE | DATA FORMAT | FACTORY VALUE |
| - | - | - | - | - | - |
| 0x01 | OPERATION | Output enable/disable | R/W Byte | Bit field | 0x80 |
| 0x02 | ON_OFF_CONFIG | EN pin and PMBus OPERATION command setting | R/W Byte | Bit field | 0x1F |
| 0x03 | CLEAR_FAULTS | Clears any fault bits that have been set | Send Byte | N/A | N/A |
| 0x10 | WRITE_PROTECT | Level of protection provided by the device against accidental changes | R/W Byte | Bit field | 0x20 |
| 0x19 | CAPABILITY | Summary of PMBus optional communication protocols supported by this device | R Byte | Bit field | 0xC0 |
| 0x20 | VOUT_MODE | Output voltage data format and exponent | R Byte | Bit field | 0x17 |
| 0x21 | VOUT_COMMAND | Feedback reference voltage setpoint | R/W Word | ULINEAR16 | 0x0100 |
| 0x24 | VOUT_MAX | Upper limit of reference voltage setpoint | R/W Word | ULINEAR16 | 0x019A |
| 0x78 | STATUS_BYTE | One byte summary of the unit's fault condition | R Byte | Bit field | N/A |
| 0x79 | STATUS_WORD | Two bytes summary of the unit's fault condition | R Word | Bit field | N/A |
| 0x7A | STATUS_VOUT | Output voltage fault and warning status | R Byte | Bit field | N/A |
| 0x7B | STATUS_IOUT | Output current fault and warning status | R Byte | Bit field | N/A |
| 0x7C | STATUS_INPUT | Input voltage fault and warning status | R Byte | Bit field | N/A |
| 0x7D | STATUS_ TEMPERATURE | IC junction temperature fault and warning status | R Byte | Bit field | N/A |
| 0x7E | STATUS_CML | Communication fault and warning status | R Byte | Bit field | N/A |
| 0x80 | STATUS_MFR_ SPECIFIC | Manufacturer-specific fault and warning status | R Byte | Bit field | N/A |
| 0x88 | READ_VIN | Input voltage telemetry | R Word | LINEAR11 | N/A |
| 0x8B | READ_VOUT | Feedback voltage telemetry | R Word | ULINEAR16 | N/A |
| 0x8C | READ_IOUT | Output current telemetry | R Word | LINEAR11 | N/A |
| 0x8D | READ_ TEMPERATURE_1 | IC junction temperature telemetry | R Word | LINEAR11 | N/A |
| 0xAD | IC_DEVICE_ID | Device root part number | R Block | ASCII | 'MAX20840' |
| 0xAE | IC_DEVICE_REV | Device revision code | R Block | ASCII | Various |
| 0xD0 | MFR_PINSTRAP | Manufacturer-specific device operating configurations | R/W Byte | Bit field | PGM0/1 dependent |
| 0xD1 | MFR_SCENARIO_0 | Manufacturer-specific device operating configurations | R/W Byte | Bit field | PGM1 dependent |
| 0xD2 | MFR_SCENARIO_1 | Manufacturer-specific device operating configurations | R/W Byte | Bit field | PGM1 dependent |

<!-- image -->

<!-- image -->

| COMMAND CODE | COMMAND NAME | DESCRIPTION | TYPE | DATA FORMAT | FACTORY VALUE |
| - | - | - | - | - | - |
| 0xD3 | MFR_SCENARIO_2 | Manufactures specific device operating configurations | R/W Byte | Bit field | PGM1 Dependent |

## On, Off, and Margin Testing Related Commands

## OPERATION

Reference:

Standard Command

Command Code:

0x01

Format:

Bit field

Data Bytes:

1

Units:

N/A

Transfer:

Read/Write Byte

Factory Value:

0x80

Description/Notes:

## ON\_OFF\_CONFIG

Reference:

Standard Command

Command Code:

0x02

Format:

Bit field

Data Bytes:

1

Units:

N/A

Transfer:

Read/Write Byte

Factory Value:

0x1F

Description/Notes:

See Section 12.2 of the PMBus Specification Rev. 1.3 (Part II).

This device supports three settings for the ON\_OFF\_CONFIG command. Invalid data bytes  trigger  an  'Invalid  or  Unsupported  Data'  response  per Section 10.9.3 of  the PMBus Specification Rev. 1.3 (Part II).

Supported Values for the ON\_OFF\_CONFIG command:

| DATA BYTE VALUE | MEANING |
| - | - |
| 0x17 | Ignore OPERATION setting; require EN high for regulation; immediate-off on loss of EN |
| 0x1B | Require OPERATION = 0x80 for regulation; ignore EN; immediate-off if OPERATION = 0x00 |
| 0x1F | Require both OPERATION = 0x80 and EN high for regulation; immediate-off on loss of EN or OPERATION = 0x00 |

See Section 12.1 of the PMBus Specification Rev. 1.3 (Part II).

This device supports two settings for the OPERATION command. Invalid data bytes trigger an 'Invalid or Unsupported Data' response per Section 10.9.3 of the PMBus Specification Rev. 1.3 (Part II).

Supported values for the OPERATION command:

| DATA BYTE VALUE | MEANING |
| - | - |
| 0x00 | Immediate-off, no sequencing |
| 0x80 | Output enabled, if allowed by ON_OFF_CONFIG setting |

<!-- image -->

## Output Voltage Related Commands

VOUT\_MODE

Reference:

Standard Command

Command Code:

0x20

Format:

Bit field

Data Bytes:

1

Units:

N/A

Transfer:

Read Byte

Factory Value:

0x17 (N = -9)

Description/Notes:

See Section 13.1 of the PMBus Specification Rev. 1.3 (Part II).

This device supports the PMBus ULINEAR16 format for the values of output voltage related commands. These commands return and receive two-byte data, which serve as the integer mantissa in the ULINEAR16 format.

The  read-only  VOUT\_MODE  command  has  a  value  of  0x17,  which  indicates  a ULINEAR16 exponent of N = -9.

## VOUT\_COMMAND

Reference:

Standard Command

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

0x0100 (0.5V)

Description/Notes:

See Section 13.2 of the PMBus Specification Rev. 1.3 (Part II).

The device can receive PMBus ULINEAR16 values. VOUT\_COMMAND data sent to and from the device is divided by 512 to determine the actual output voltage value, with an LSB size of 1.95mV.

VOUT\_COMMAND accepts values from 0x00CD (+400.4mV) to 0x019A (+800.8mV), provided that the VOUT\_MAX value is not being exceeded. Output voltages higher than +800.8mV must be adjusted by means of an external resistive voltage divider.

## VOUT\_MAX

Reference:

Standard Command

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

0x019A (0.8V)

Description/Notes:

See Section 13.5 of the PMBus Specification Rev. 1.3 (Part II).

VOUT\_MAX accepts values from 0V to +800.8mV.

The output needs to be disabled before writing to this command.

<!-- image -->

## Switching Frequency and Configuration Commands

MFR\_PINSTRAP

Reference:

Analog Devices Specific

Command Code:

0xD0

Format:

Bit field

Data Bytes:

1

Units:

See Description

Transfer:

Read/Write Byte

Factory Value:

PGM0/1 Dependent

Description/Notes:

The MFR\_PINSTRAP command sets the switching frequency, DCM operation, and POCP threshold for the device. It can be read at all times, but should only be written to when the output is disabled.

The  default  values  of  switching  frequency  and  POCP  are  selected  by  pin-strap resistors connected to the PGM0 and PGM1 pins of the IC.

| MFR_PINSTRAP [7:5] | SWITCHING FREQUENCY |
| - | - |
| 0x0 | 500kHz |
| 0x1 | 600kHz |
| 0x2 | 750kHz |
| 0x3 | 1000kHz |
| 0x4 | 1200kHz |
| 0x5 | 1500kHz |
| 0x6 | 2000kHz |

| MFR_PINSTRAP [4] | DCM OPTION |
| - | - |
| 0x0 | Device is always in CCM operation (default) |
| 0x1 | Enable DCM operation at light load |

| MFR_PINSTRAP [3:2] | POCP THRESHOLD (INDUCTOR PEAK CURRENT) |
| - | - |
| 0x0 | 50A |
| 0x1 | 43A |
| 0x2 | 37A |
| 0x3 | 30A |

| MFR_ PINSTRAP [1:0] | RESERVED/NOT USED |
| - | - |
| 0x0 | - |

<!-- image -->

## MFR\_SCENARIO\_0

Reference:

Analog Devices Specific

Command Code:

0xD1

Format:

Bit field

Data Bytes:

1

Units:

See Description

Transfer:

Read/Write Byte

Factory Value:

PGM1 Dependent

Description/Notes:

The MFR\_SCENARIO\_0 command sets the advanced modulation scheme (AMS) options, slope compensation settings, and DCM threshold for the device. It can be read at all times, but should only be written to when the output is disabled.

The default settings for AMS and the slope compensation are selected by pinstrap resistors connected to the PGM1 pin of the IC.

| MFR_SCENARIO_0 [7:4] | ADVANCED MODULATION SCHEME OPTION |
| - | - |
| 0x0 | AMS is disabled |
| 0x9 | AMS is enabled |

| MFR_SCENARIO_0 [0] | MFR_SCENARIO_0 [3:2] | SLOPE COMPENSATION |
| - | - | - |
| 0x0 | 0x0 | 560nA |
| 0x0 | 0x1 | 840nA |
| 0x0 | 0x2 | 1120nA |
| 0x0 | 0x3 | 1400nA |
| 0x1 | 0x0 | 1680nA |
| 0x1 | 0x1 | 1960nA |
| 0x1 | 0x2 | 2240nA |
| 0x1 | 0x3 | 2520nA |

| MFR_SCENARIO_0 [1] | DCM THRESHOLD |
| - | - |
| 0x0 | DCM threshold is increased by 20% |
| 0x1 | DCM threshold is default, refer to MAX20480T data sheet Electrical Characteristics table |

<!-- image -->

## MFR\_SCENARIO\_1

Reference:

Analog Devices Specific

Command Code:

0xD2

Format:

Bit field

Data Bytes:

1

Units:

See Description

Transfer:

Read/Write Byte

Factory Value:

PGM1 Dependent

Description/Notes:

The MFR\_SCENARIO\_1 command sets the voltage loop gain (RVGA), the soft startup time, and VDDH OVLO option for the device. It can be read at all times, but should only be written to when the output is disabled.

The default value of RVGA is selected by pin-strap resistors connected to the PGM1 pin of the IC.

| MFR_ SCENARIO_1 [7:4] | VOLTAGE LOOP GAIN (RVGA) |
| - | - |
| 0x0 | 10.1kΩ |
| 0x1 | 11.1kΩ |
| 0x2 | 15.7kΩ |
| 0x3 | 22.7kΩ |
| 0x4 | 26.8kΩ |
| 0x5 | 31.3kΩ |
| 0x6 | 37.3kΩ |
| 0x7 | 44.8kΩ |
| 0x8 | 52.9kΩ |
| 0x9 | 62.3kΩ |
| 0xA | 75.0kΩ |
| 0xE | 105.1kΩ |

| MFR_ SCENARIO_1 [3] | SOFT-STARTUP SLEW RATE |
| - | - |
| 0x0 | 0.167V/ms |
| 0x1 | 0.5V/ms (default) |

| MFR_ SCENARIO_1 [2] | VDDH OVLO OPTION |
| - | - |
| 0x0 | VHDD OVLO is enabled with a rising threshold of 17.8V (typical) |
| 0x1 | VHDD OVLO is disabled (default) |

| MFR_ SCENARIO_1 [1:0] | RESERVED/NOT USED |
| - | - |
| 0x0 | - |

<!-- image -->

## MFR\_SCENARIO\_2

Reference:

Analog Devices Specific

Command Code:

0xD3

Format:

Bit field

Data Bytes:

1

Units:

See Description

Transfer:

Read/Write Byte

Factory Value:

PGM1 Dependent

Description/Notes:

The MFR\_SCENARIO\_2 command sets the voltage loop zero for the device. It can be read at all times, but should only be written to when the output is disabled.

The default value of the voltage loop zero is selected by pin-strap resistors connected to the PGM1 pin of the IC.

| MFR_ SCENARIO_2 [7:5] | VOLTAGE LOOP ZERO |
| - | - |
| 0x0 | 3.22kHz |
| 0x1 | 5kHz |
| 0x2 | 7.6kHz |
| 0x3 | 8.85kHz |
| 0x4 | 10.6kHz |
| 0x5 | 12.5kHz |
| 0x6 | 15.2kHz |
| 0x7 | 17.7kHz |

| MFR_ SCENARIO_2 [4:0] | RESERVED/NOT USED |
| - | - |
| 0x00 | - |

<!-- image -->

## Status Commands

## CLEAR\_FAULTS

Reference:

Standard Command

Command Code:

0x03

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

See Section 15.1 of the PMBus Specification Rev. 1.3 (Part II).

When received, the CLEAR\_FAULTS command clears any fault bits that have been set and resets all STATUS registers.

## STATUS\_BYTE

Reference:

Standard Command

Command Code:

0x78

Format:

Bit field

Data Bytes:

1

Units:

N/A

Transfer:

Read Byte

Factory Value:

N/A

Description/Notes:

See Section 17.1 of the PMBus Specification Rev. 1.3 (Part II).

## BIT MEANING

- 7 Busy

- 6 Off

- 5 VOUT OV Fault

- 4 IOUT OC Fault

- 3 VIN UV Fault

- 2 TEMPERATURE Faults

- 1 CML Faults

- 0 NONE OF THE ABOVE. A fault or warning not listed in bits [7:1] of STATUS\_BYTE has occurred.

<!-- image -->

## STATUS\_WORD

Reference:

Standard Command

Command Code:

0x79

Format:

Bit field

Data Bytes:

2

Units:

N/A

Transfer:

Read Word

Factory Value:

N/A

Description/Notes:

See Section 17.2 of the PMBus Specification Rev. 1.3 (Part II).

|  | BIT | MEANING |
| - | - | - |
| High Byte | 15 | VOUT Fault |
| High Byte | 14 | IOUT Fault |
| High Byte | 13 | VIN Fault |
| High Byte | 12 | Manufacturer-Specific Faults and Warnings |
| High Byte | 11 | POWER_GOOD#. Power-Good signal is not asserted. |
| High Byte | 10 | - |
| High Byte | 9 | - |
| High Byte | 8 | - |
| Low Byte | 7 | Busy |
| Low Byte | 6 | Off |
| Low Byte | 5 | VOUT OV Fault |
| Low Byte | 4 | IOUT OC Fault |
| Low Byte | 3 | VIN UV Fault |
| Low Byte | 2 | TEMPERATURE Faults |
| Low Byte | 1 | CML Faults |
| Low Byte | 0 | NONE OF THE ABOVE. A fault or warning not listed in bits [7:1] of STATUS_BYTE has occurred. |

<!-- image -->

## STATUS\_VOUT

Reference:

Standard Command

Command Code:

0x7A

Format:

Bit field

Data Bytes:

1

Units:

N/A

Transfer:

Read Byte

Factory Value:

N/A

Description/Notes:

See Section 17.3 of the PMBus Specification Rev. 1.3 (Part II).

## BIT MEANING

7 VOUT OV Fault

6 -

5

-

4 VOUT UV Fault

- 3 VOUT MAX Warnings

2 -

1 -

0 -

## STATUS\_IOUT

Reference:

Standard Command

Command Code:

0x7B

Format:

Bit field

Data Bytes:

1

Units:

N/A

Transfer:

Read Byte

Factory Value:

N/A

Description/Notes:

See Section 17.4 of the PMBus Specification Rev. 1.3 (Part II).

## BIT MEANING

7 IOUT OC Fault

6 -

5

-

4

-

3 -

2 -

1

-

0

-

<!-- image -->

## STATUS\_INPUT

Reference:

Standard Command

Command Code:

0x7C

Format:

Bit field

Data Bytes:

1

Units:

N/A

Transfer:

Read Byte

Factory Value:

N/A

Description/Notes:

See Section 17.5 of the PMBus Specification Rev. 1.3 (Part II).

## BIT MEANING

7

VIN OV Fault

6

-

5

-

4 VIN UV Fault

- 3 Unit Off Due to Low Input Voltage

2

-

1

-

0

-

## STATUS\_TEMPERATURE

Reference:

Standard Command

Command Code:

0x7D

Format:

Bit field

Data Bytes:

1

Units:

N/A

Transfer:

Read Byte

Factory Value:

N/A

Description/Notes:

See Section 17.6 of the PMBus Specification Rev. 1.3 (Part II).

BIT

MEANING

7

OT Fault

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

0

-

<!-- image -->

<!-- image -->

## STATUS\_CML

Reference:

Standard Command

Command Code:

0x7E

Format:

Bit field

Data Bytes:

1

Units:

N/A

Transfer:

Read Byte

Factory Value:

N/A

Description/Notes:

See Section 17.7 of the PMBus Specification Rev. 1.3 (Part II).

## BIT MEANING

- 7 Invalid or Unsupported Command Received

- 6 Invalid or Unsupported Data Received

- 5 Packet Error Check Failed

4

-

3

-

- 2 - (Reserved, per PMBus Specification)

- 1 A communication fault other than the ones listed in this table has occurred.

0

-

## STATUS\_MFR\_SPECIFIC

Reference:

Standard Command

Command Code:

0x80

Format:

Bit field

Data Bytes:

1

Units:

N/A

Transfer:

Read Byte

Factory Value:

N/A

Description/Notes:

See Section 17.9 of the PMBus Specification Rev. 1.3 (Part II).

## BIT MEANING

- 7 Fast POCP Fault. Once triggered, it cannot be cleared until power cycle.

- 6 Seal Ring Fault. Once triggered, it cannot be cleared until power cycle.

5

-

- 4 AVDD Undervoltage

- 3 BST Undervoltage

- 2 LX Short Fault. Once triggered, it cannot be cleared until power cycle.

1

-

0

-

## Telemetry Commands

READ\_VIN

Reference:

Standard Command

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

See Section 18.1 of the PMBus Specification Rev. 1.3 (Part II).

## READ\_VOUT

Reference:

Standard Command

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

See Section 18.4 of the PMBus Specification Rev. 1.3 (Part II).

The READ\_VOUT command returns the voltage at the feedback pin. The value is not adjusted for any external divider that might be present.

## READ\_IOUT

Reference:

Standard Command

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

See Section 18.5 of the PMBus Specification Rev. 1.3 (Part II).

## READ\_TEMPERATURE\_1

Reference:

Standard Command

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

See Section 18.6 of the PMBus Specification Rev. 1.3 (Part II).

<!-- image -->

## Inventory Information and Device Identification Commands

CAPABILITY

Reference:

Standard Command

Command Code:

0x19

Format:

Bit field

Data Bytes:

1

Units:

N/A

Transfer:

Read Byte

Factory Value:

0xC0

Description/Notes:

See Section 11.12 of the PMBus Specification Rev. 1.3 (Part II).

The following features are supported:

- Packet error checking

- 1000kHz bus speed

- LINEAR11 numeric format

## IC\_DEVICE\_ID

Reference:

Standard Command

Command Code:

0xAD

Format:

ASCII string

Data Bytes:

8

Units:

N/A

Transfer:

Read Block

Factory Value:

'MAX20840T'

Description/Notes:

See Section 22.2.7 of the PMBus Specification Rev. 1.3 (Part II).

The IC\_DEVICE\_ID is an 8-character ASCII string used to represent the part number of the IC. For this part, this command reads: 'MAX20840T'.

## IC\_DEVICE\_REV

Reference:

Standard Command

Command Code:

0xAE

Format:

ASCII string

Data Bytes:

2

Units:

N/A

Transfer:

Read Block

Factory Value:

Device Revision (See

Description)

Description/Notes:

See Section 22.2.8 of the PMBus Specification Rev. 1.3 (Part II).

The  IC\_DEVICE\_REV  is  a  2-character  ASCII  string,  representing  a  5-bit  device revision code from 00-31.

<!-- image -->

## Security Commands

WRITE\_PROTECT

Reference:

Standard Command

Command Code:

0x10

Format:

Bit field

Data Bytes:

1

Units:

N/A

Transfer:

Read/Write Byte

Factory Value:

0x20

Description/Notes:

See Section 11.1 of the PMBus Specification Rev. 1.3 (Part II).

Only the following values of WRITE\_PROTECT are supported:

| DATA BYTE VALUE | MEANING |
| - | - |
| 0x80 | Disable all writes except to the WRITE_PROTECT command |
| 0x40 | Disable all writes except to the WRITE_PROTECT and OPERATION commands |
| 0x20 | Disable all writes except to the WRITE_PROTECT, OPERATION, ON_OFF_CONFIG, and VOUT_COMMAND commands |
| 0x03 | Disable all writes, including to the WRITE_PROTECT command (a power cycle is required to write to this register again) |
| 0x00 | Enable writes to all commands |

Note that despite the CLEAR\_FAULTS command being a Send Byte command, this command too is protected by WRITE\_PROTECT. Therefore, WRITE\_PROTECT needs to be set to 0x00 in order to send a CLEAR\_FAULTS

command.

<!-- image -->

## Trademarks

SMBus is a trademark of SMIF, Inc.

PMBus is a trademark of SMIF, Inc.

<!-- image -->

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 2/25 | Initial release | - |

©2025 Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog  Devices  for  its  use,  nor  for  any  infringements  of  patents  or  other  rights  of  third  parties  that  may  result  from  its  use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners. All Analog Devices products contained herein are subject to release and availability.

<!-- image -->