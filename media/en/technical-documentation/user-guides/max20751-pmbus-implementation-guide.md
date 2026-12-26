<!-- lastmod 2025-09-05 -->
<!-- image -->

## MAX20751 PMBus APPLICATION NOTE

## 1.0 MAX20751 PMBus INTERFACE OVERVIEW

The  MAX20751  master  controller  includes  a  serial  bus (PMBus) that supports advanced regulator monitoring and control capabilities. The PMBus interface supports a subset of the PMBus 1.2 and SMBus 2.0 specifications. More information about these specifications can be found at www.pmbus.org  and  www.smbus.org.  The  following  features are supported.

- Static PMBus Address programming with external resistors
- Compliant with high-power SMBus DC specification (3.1.3)
- Supported PMBus Protocols
- Write Byte/Word (5.5.4)
- Read Byte/Word (5.5.5)
- Send Byte (5.5.2)
- Block Write
- Block Read
- Block Write Block Read Process Call
- Packet Error Checking Mechanism Support (5.4)
- SMBALERT# Signal via ALERTB Pin
- Clock Stretching

## 1.1 Monitoring Functions

The  following  monitoring  functions  are  available  via  the MAX20751 PMBus interface.

- Various Fault Status
- Manufacturer's Device ID
- Manufacturer's Model
- Manufacturer's Revision
- Manufacturer's Serial Number
- Input Voltage
- Output Voltage
- Temperature
- Power Output
- Output Current
- System Fault Log (saves up to 5 system faults in chronological order, fault log must be cleared before other faults will be logged)
- PMBus revision

## 1.2 Control Functions

- Overtemperature Warning and Fault Thresholds
- Undertemperature Warning Threshold
- Input Voltage Overvoltage (OV) Warning and Fault Thresholds
- Input Voltage Undervoltage (UV) Warning and Fault Thresholds
- Output Current Warning Threshold
- Output Voltage OV Warning Threshold
- Output Voltage UV Warning and Fault Thresholds
- Output Voltage Command
- Output Voltage Margin Low and High Thresholds
- Power Good On and Off Threshold
- Operation - On and Off Configuration
- Restore/Store Default and User Settings
- Startup T ON  and T OFF  Delay Timing
- Maximum T ON  Fault
- Switching Frequency
- Orthogonal Current Rebalance Gain
- Output Voltage Slew Rate
- Fault Responses

## 1.3 Calibration Features

- Output current gain and offset
- Input voltage divider ratio and offset
- Output voltage offset

## MAX20751 PMBus Application Note

## 2.0 MAX20751 PMBus PROTOCOL

## 2.1 Write/Read Format

The  MAX20751  PMBus  interface  supports  single-byte  and dual-byte (word) register read and write, block read and write, block write-block read process call, and send byte protocols. Table 1  through  Table 8  show  the  formats  used  for  all  supported operations. Packet error checking can be used on any transaction. Table 9 shows all PMBus commands supported by the MAX20751 controller.

## Table 1: Read Byte Format

| # of bits | 1 | 7 | 1 | 1 | 8 1 | 1 | 7 | 1 | 1 | 8 | 1 | 1 |
| - | - | - | - | - | - | - | - | - | - | - | - | - |
|  | S | MAX20751 PMBus Address W |  | ACK | Command ACK | S | MAX20751 PMBus Address | R | ACK | Data Byte | NACK | P |

## Table 2: Write Byte Format

| # of bits | 1 | 7 | 1 | 1 | 8 | 1 | 8 | 1 | 1 |
| - | - | - | - | - | - | - | - | - | - |
|  | S | MAX20751 PMBus Address | W | ACK | Command | ACK | Data Byte | ACK | P |

## Table 3: Read Word Format

| # of bits | 1 | 7 | 1 | 1 | 8 | 1 | 1 | 7 | 1 | 1 | 8 | 1 | 8 | 1 | 1 |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
|  | S | MAX20751 PMBus Address | W | ACK | Command ACK |  | S | MAX20751 PMBus Address | R | ACK | Data Byte Low | ACK | Data Byte High | NACK | P |

## Table 4: Write Word Format

| # of bits | 1 | 7 | 1 | 1 | 8 | 1 | 8 | 1 | 8 | 1 | 1 |
| - | - | - | - | - | - | - | - | - | - | - | - |
| S | MAX20751 PMBus Address | W | ACK | Command | ACK | Data Byte Low | ACK | Data Byte High | ACK |  | P |

## Table 5: Send Byte Format

| # of bits | 1 | 7 | 1 | 1 | 8 | 1 | 1 |
| - | - | - | - | - | - | - | - |
|  | S | MAX20751 PMBus Address | W | ACK | Data Byte | ACK | P |

## Table 6: Block Write Format

| # of bits | 1 | 7 | 1 | 1 | 8 | 1 | 8 | 8 | 1 | 8 | 1 |
| - | - | - | - | - | - | - | - | - | - | - | - |
|  | S | MAX20751 PMBus Address | W | ACK | Command | ACK | Byte Count = N | Byte Count = N | ACK | Data Byte 1 | ACK |
|  |  |  |  |  | 8 | 1 |  | 8 | 1 | 1 |  |
|  |  |  |  |  | Data Byte 2 | ACK | ……… | Data Byte N | ACK | P |  |

## Table 7: Block Read Format

| # of bits | 1 | 7 | 1 | 1 | 8 | 1 | 1 | 7 | 1 | 1 | 8 | 1 | 1 |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - |
|  | S | MAX20751 PMBus Address | W | ACK | Command | ACK | S | MAX20751 PMBus Address | R | ACK | Byte Count = N | ACK | P |
|  |  |  |  |  | 8 | 1 |  | 8 | 1 |  | 8 | 1 | 1 |
|  |  |  |  |  | Data Byte 1 | ACK |  | Data Byte 2 | ACK | …… | Data Byte N | NACK | P |

## MAX20751 PMBus Application Note

Table 8: Block Write Block Read Process Call

| # of bits | 1 | 7 | 1 | 1 | 8 | 1 | 8 | 1 | 8 | 1 | 8 | 1 |
| - | - | - | - | - | - | - | - | - | - | - | - | - |
| ACK | S | MAX2075 1 PMBus Address | W | ACK | Command | ACK | Byte Count = N | ACK | Data Byte 1 | ACK | Data Byte 2 | ACK |
|  |  |  |  |  | 8 | 1 |  | 1 | 7 |  | 1 | 1 |
|  |  |  |  | …… | Data Byte N | ACK | ……. | SR | MAX20751 PMBus Address |  | R | ACK |
|  |  |  |  |  | 8 | 1 | 8 | 1 | 8 | 1 |  |  |
|  |  |  |  | ……. | Byte Count = N | ACK | Data Byte 1 | ACK | Data Byte 2 | ACK |  |  |
|  |  |  |  |  | 8 | 1 | 1 |  |  |  |  |  |
|  |  |  |  | ……… | Data Byte N | NACK | P |  |  |  |  |  |

## Table 1-8 Legend

S = Start Condition: Clock and Data lines initially high

Data transitions low while clock is high

clock transitions low

P = Stop Condition: Clock and Data lines initially low

Clock transitions high while data is low Data transitions high

R = Read bit (Logic High)

W = Write bit (Logic Low)

Command = Relevant MAX20751 PMBus register

ACK = Acknowledge (logic-low)

NACK = Not acknowledge (logic-high)

SR = Repeated Start condition

Note 1: Shaded areas in Tables 1-8 are driven by the MAX20751. Unshaded areas are driven by bus host.

- 2: Packet Error Check (PEC) can be used in conjunction with these commands.
- 3: The PEC is a CRC-8 error checking byte, calculated on all the message bytes.
- 4: Block write/block read and block write-block read process call commands support up to two data bytes.

## MAX20751 PMBus Application Note

## Table 9: MAX20751 PMBus Command List

| Command Code (Reg) | PMBus Command Name | Type | Units | Format | Two's Complement | Default | b7 | b6 | b5 | High b4 | Byte b3 | b2 | b1 | b0 | b7 | b6 |  | b5 b4 | Low | Byte b3 | b2 | b1 b0 | Stored in Upon USER_ ALL | NV_OTP STORE_ Command Factory Default Stored | in NV_OTP | in NV_OTP | in NV_OTP | in NV_OTP | in NV_OTP | in NV_OTP | in NV_OTP | in NV_OTP | in NV_OTP |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| 01h | OPERATION | R/W Byte | - |  |  | 00h |  |  |  |  |  |  |  |  | OP(7) | OP(6) | OP(5) | OP(4) OP(3) | OP(2) |  | Any Value | Any Value |  | - | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 02h | ON_OFF_CONFIG | R/W Byte | - |  |  | 17h |  |  |  |  |  |  |  |  | 0 | 0 |  | 0 1 |  | Config (3) | Config (2) | 1 | Config (0) | Y |  |  |  |  |  |  | Y |  |  |
| 03h CLEAR_FAULTS | Send | Byte | - |  |  | - |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | - |  |  |
| 12h RESTORE_DEFAULT_ ALL |  | Send Byte | - |  |  | - |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | - |  |  |  |  |  |  | - |  |  |
| 15h | STORE_USER_ALL | Send Byte | - |  |  | - |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | - | - | - | - | - | - | - | - | - | - |
| 16h | RESTORE_USER_ALL | Send Byte | - |  |  | - |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | - | - | - | - | - | - | - | - | - | - |
| 19h | CAPABILITY | R Byte | - |  |  | B0h |  |  |  |  |  |  |  |  | 1 | 0 | 1 | 1 |  | 0 | 0 | 0 | 0 | - | - | - | - | - | - | - | - | - | - |
| 1Ah | QUERY | Block Read | - |  |  | - |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | Process Call |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | - | - | - | - | - | - | - | - | - | - |
| 1Bh | SMBALERT_ MASK | Block Write- Block Read Process Call | - |  | - |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | - | - | - | - | - | - | - | - | - | - |
| 20h |  | R Byte R/W Word | - |  |  | 20h | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0 | - | - | - | - | - | - | - | - | - | - |
| 21h | VOUT_MODE |  |  | VID |  | Table |  |  |  |  |  | 0 | 0 |  | 0 VoutC | 0 |  | 1 0 |  | 0 VoutC | 0 0 | VoutC md(1) | md(0) |  |  |  |  |  |  |  |  |  |  |
| 24h | VOUT_COMMAND |  |  |  | N | 00FFh |  | 0 | 0 | 0 0 |  |  |  | 0 | md(7) |  | VoutC | VoutC md(5) | VoutC md(4) | md(3) | VoutC md(2) |  | VoutC | Y |  |  |  |  |  |  |  |  |  |
|  | VOUT_MAX | R/W Word |  |  | N | 14 00FFh | 0 | 0 | 0 | 0 | 0 |  |  |  |  |  | md(6) | Vmax | Vmax | Vmax | Vmax Vmax | Vmax | (0) | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 25h | VOUT_MARGIN_HIGH | R/W Word |  | VID |  | (1.52V) | 0 | 0 | 0 | 0 0 |  | 0 | 0 | 0 | Vmax (7) | Vmax( 6) |  | (5) (4) | (3) Vhigh | (2) |  | (1) Vhigh | Vhigh | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 26h | VOUT_MARGIN_LOW | R/W Word |  | VID | N (1.52V) | 0001h | 0 | 0 | 0 | 0 | 0 | 0 0 | 0 0 | 0 | Vhigh (7) Vlow | Vhigh Vlow | (6) Vlow | Vhigh (5) Vhigh (4) Vlow | 0 (3) | Vhigh (2) Vlow | (1) Vlow | (0) |  | Y |  |  |  |  |  |  |  |  |  |
| 38h | IOUT_CAL_GAIN | R/W Word |  | VID Direct | N Y | (0.25V) 0000h | Igain | Igain (14) | Igain (13) | Igain | Igain | Igain | Igain |  | (7) Igain | (6) Igain | (5) Igain | (4) Igain | Igain (3) | (3) Igain (2) | (2) Igain (1) | Igain (0) |  | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
|  | IOUT_CAL_OFFSET | R/W Word | A | Direct | (0 Y |  ) 0000h (0A) | (15) Ioff | (15)Ioff (14) | Ioff (13) | (12) (11) Ioff Ioff |  | (10) Ioff(10) | (9) Ioff(9) | (8) | (7) | (6) | Igain (5) | (4) | Ioff(8) | Ioff(3) | Ioff(1) |  | Ioff(0) |  | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 39h | VOUT_OV_WARN_LIMIT | R/W Word |  | VID | N | Table 15 | 0 |  | 0 0 | (12) 0 | (11) 0 | 0 |  | 0 | Ioff(7) Vown | Ioff(6) Vown | Ioff(5) Vown | Ioff(4) Vown |  | Ioff(2) Vown | Vown Vown |  |  | Y | - | - | - | - | - | - | - | - | - |
| 42h |  | R/W Word | V | VID | N | Table 15 |  | 0 | 0 0 | 0 0 | 0 |  | 0 | 0 | (7) | (6) Vuwn | Vuwn | (5) (4) Vuwn Vuwn | Vuwn (3) | (3) Vuwn (2) | (2) Vuwn (1) | (1) (0) Vuwn | Vown | Y | - | - | - | - | - | - | - | - | - |
| 43h 44h | VOUT_UV_WARN_LIMIT VOUT_UV_FAULT_LIMIT | R/W Word | V V | VID | N | Table 15 | 0 | 0 | 0 |  |  |  | 0 |  |  | (7) | (6) | (5) (4) |  | Vuflt | Vuflt (2) | Vuflt | (0) Vuflt | Y | - | - | - | - | - | - | - | - | - |
|  | VOUT_UV_FAULT_ | R/W Byte | - - |  |  | 00h |  |  |  | 0 | 0 | 0 | 0 | 0 | (7) | Vuflt | Vuflt (6) | Vuflt (5) Vuflt | (4) | (3) |  | (1) 0 | (0) 0 | Y |  |  |  |  |  |  |  |  |  |
| 45h | RESPONSE | R/W Byte |  |  |  |  |  |  |  |  |  |  |  |  | off on Flt |  | 0 | 0 0 |  | 0 | 0 |  | 1 |  | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 47h | IOUT_OC_FAULT_ RESPONSE |  |  |  |  | B9h FBFFh |  |  |  |  |  |  |  |  | 1 |  | 0 | 1 1 |  | 1 0 |  | 0 |  | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 4Ah | IOUT_OC_WARN_LIMIT | R/W Word | A | Linear | N | (511.5A) | 1 | 1 0 | 1 0 | 1 0 | 1 | 0 OTFlt | Iwn (9) OTFlt | (8) | Iwn | Iwn(7) | Iwn(6) | Iwn(5) | Iwn(4) | Iwn(3) | Iwn(2) |  | Iwn(1) Iwn(0) | Y | - | - | - | - | - | - | - | - | - |
| 4Fh | OT_FAULT_LIMIT | R/W Word | °C | Linear | Y | 0096h (150°C) | 0 |  |  |  | 0 | (10) | (9) | OTFlt (8) | OTFlt (7) | OTFlt | (6) OTFlt | (5) OTFlt (4) | OTFlt (3) | OTFlt (2) | (1) | OTFlt | OTFlt (0) | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 50h | OT_FAULT_RESPONSE | R/W Byte | - |  |  | 00h |  |  |  |  |  |  |  |  | off | on Flt 0 |  | 0 0 | 0 | 0 | 0 | 0 |  | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 51h | OT_WARN_LIMIT | R/W Word | °C | Linear | Y | 0087h (135°C) | 0 | 0 | 0 | 0 0 |  | OTwn (10) | OTwn (9) | OTwn (8) | OTwn (7) | OTwn (6) | OTwn (5) OTwn (4) | OTwn (3) | UTwn | (2) | OTwn | OTwn (1) | OTwn (0) | Y |  | Y | Y | Y | Y | Y | Y | Y | Y |
| 52h | UT_WARN_LIMIT | R/W Word |  | Linear | Y 07D8h (-40°C) | 0 |  | 0 | 0 | 0 | UTwn |  | UTwn (9) | UTwn (8) | UTwn (7) | UTwn | UTwn | (3) (2) | UTwn |  |  | UTwn (1) |  | Y | (0) |  | UTwn |  | Y | Y | Y |  |  |
| 55h | VIN_OV_FAULT_LIMIT | R/W Word | °C V | Linear | N | D9E0h (15V) | 1 | 1 | 0 | 1 | 0 1 | (10) 0 | OVflt (9) |  | OVFlt (8) (7) | (6) OVflt OVFlt (6) | UTwn (5) | (4) | OVFlt (5) OVFlt | (4) | OVFlt (3) | OVFlt (2) | (1) | OVFlt | Y |  | OVFlt | (0) |  | Y | Y |  |  |
| 56h | VIN_OV_FAULT_ RESPONSE | R/W Byte | - |  | 00h |  |  |  |  |  |  |  |  |  | off on Flt | 0 |  | 0 0 | 0 | 0 |  |  | 0 | 0 |  |  |  |  |  | Y | Y |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0 |  |  |  |  |  | OVwn | (0) |  |  |  | Y |  |  |  |
| 57h | VIN_OV_WARN_LIMIT | R/W Word | V | Linear | N | D9DDh (14.9V) | 1 | 1 |  | 1 | 1 | 0 |  | OVwn( 9) OVwn( 8) | OVwn (7) | OVwn (6) | OVwn (5) (4) | OVwn | OVwn (3) | OVwn (2) | (1) | OVwn | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |

## MAX20751 PMBus Application Note

## Table 9: MAX20751 PMBus Command List

| Command Code (Reg) | PMBus Command Name | Type | Units | Format | N Two's Complement | Default | b7 | b6 | b5 | High b4 | Byte b3 | b2 | b1 | b0 b7 | b6 b5 b4 | Low | Byte b3 | b2 | b0 | Stored in NV_OTP Upon STORE_ USER_ ALL Command | Factory Default Stored in NV_OTP b1 | Factory Default Stored in NV_OTP b1 | Factory Default Stored in NV_OTP b1 | Factory Default Stored in NV_OTP b1 | Factory Default Stored in NV_OTP b1 | Factory Default Stored in NV_OTP b1 | Factory Default Stored in NV_OTP b1 | Factory Default Stored in NV_OTP b1 | Factory Default Stored in NV_OTP b1 | Factory Default Stored in NV_OTP b1 | Factory Default Stored in NV_OTP b1 |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| 58h | VIN_UV_WARN_LIMIT | R/W Word V | Linear | -5 | N | D895h (4.66V) | 1 | 1 | 0 1 | 1 | 0 | UVwn( 9) | UVwn( 8) | UVwn (7) | UVwn (6) UVwn (5) UVwn (4) | UVwn (3) | UVwn UVwn (1) | UVwn (0) |  | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 59h | VIN_UV_FAULT_LIMIT | R/W Word | V Linear | -5 | N | D892h (4.56V) | 1 | 1 | 0 | 1 1 | 0 |  | UVflt(9) | UVFlt(8 ) UVflt (7) | UVFlt (6) UVFlt (5) (4) | UVFlt | UVFlt (3) | UVFlt (2) UVFlt (1) | UVFlt (0) | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 5Ah | VIN_UV_FAULT_ RESPONSE | R/W Byte | - |  |  | 00h |  |  |  |  |  |  |  | off on Flt | 0 | 0 0 0 |  | 0 | 0 | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 5Eh | POWER_GOOD_ON | R/W Word V |  | VID | N | Table 15 | 0 | 0 | 0 | 0 0 | 0 |  | 0 | 0 Pgon (7) | Pgon (6) Pgon (5) | Pgon (4) | Pgon (3) | Pgon Pgon (1) | Pgon (0) | Y | - | - | - | - | - | - | - | - | - | - | - |
| 5Fh | POWER_GOOD_OFF | R/W Word | V | VID | N | Table 15 | 0 | 0 | 0 | 0 0 | 0 | 0 | 0 | Pgoff (7) | Pgoff (6) Pgoff (5) Pgoff (4) | Pgoff (3) | Pgoff (2) | Pgoff (1) | Pgoff (0) | Y | - | - | - | - | - | - | - | - | - | - | - |
| 60h | TON_DELAY | R/W Word | ms | Direct | N | 0800h (0ms) |  | Ton(15)Ton(14) | Ton (13) | Ton (12) Ton (11) | Ton(10) |  | Ton(9) | Ton(8) Ton(7) | Ton(6) Ton(5) | Ton(4) | Ton(3) Ton(2) | Ton(1) | Ton(0) | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 62h | TON_MAX_FAULT_LIMIT | R/W Word | ms | Direct | N | 0800h (disabled) | Ton- flt(15) | Ton- flt(14) | Ton- flt(13) | Ton- flt(12) Ton- flt(11) | Ton- flt(10) | Ton- flt(9) | Ton- flt(8) | Tonflt (7) | Tonflt (6) Tonflt (5) Tonflt (4) | Tonflt (3) | Tonflt (2) | Tonflt (1) | Tonflt (0) | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 63h | TON_MAX_FAULT_ RESPONSE | R/W Byte | - |  |  | 00h |  |  |  |  |  |  |  | off on Flt | 0 0 0 |  | 0 | 0 | 0 | 0 Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 64h | TOFF_DELAY | R/W Word | ms | Direct | N | 0800h |  | Toff(15)Toff(14) | Toff(13 ) | Toff(12 ) | Toff(11 ) | Toff(10) | Toff(9) Toff(8) | Toff(7) | Toff(6) Toff(5) Toff(4) | Toff(3) | Toff(2) | Toff(1) | Toff(0) | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 78h | STATUS_BYTE | R/W Byte | - |  |  | - |  |  |  |  |  |  |  | Busy | off OVP | OCP | UVLO | Temp | 0 | - | CML - | CML - | CML - | CML - | CML - | CML - | CML - | CML - | CML - | CML - | CML - |
| 79h | STATUS_WORD | R/W Word | - |  |  | - | Vout | Pout | Input | Mfr_ spec PG | 0 |  | 0 | 0 Busy | off OVP | OCP | UVLO | Temp | 0 | - | CML | CML | CML | CML | CML | CML | CML | - | CML | CML | CML |
| 7Ah | STATUS_VOUT | R/W Byte | - |  |  | - |  |  |  |  |  |  |  | 0 | OVP_w arn UVP_w arn flt | UVP_ | Vout- Max Ton_ | Max 0 | 0 | - | - | - | - | - | - | - | - | - | - | - | - |
| 7Bh | STATUS_IOUT | R/W Byte | - |  |  | - |  |  |  |  |  |  |  | OCP_ flt | 0 OCP_ warn 0 | 0 | 0 | 0 | 0 | - | - | - | - | - | - | - | - | - | - | - | - |
| 7Ch | STATUS_INPUT | R/W Byte | - |  |  | - |  |  |  |  |  |  |  | OVLO_ flt | OVLO_ warn UVLO_ warn flt | UVLO_ | 0 | 0 | 0 | - | - | - | - | - | - | - | - | - | - | - | - |
| 7Dh | STATUS_TEMPERATURE | R/W Byte | - |  |  | - |  |  |  |  |  |  |  | OTP_ flt | OTP_w arn UTP_w arn 0 |  | 0 | 0 |  | 0 - | - | - | - | - | - | - | - | - | - | - | - |
| 7Eh | STATUS_CML | R/W Byte | - |  |  | - |  |  |  |  |  |  |  | Invalid cmd | Invalid data Incor- rect PEC 0 | 0 |  | Flt_ other_c |  | 0 - | - | - | - | - | - | - | - | - | - | - | - |
| 80h 88h | STATUS_MFR_SPECIFIC R/W READ_VIN | Byte R Word | - V | Linear -5 | N | - | 1 | 1 | 0 | 1 1 | 0 | Vin | Vin | Flt Config Vin | Flt Slave OVP_fl t mb Vin Vin | OVP_U Vin | 0 | 0 Vin | 0 | - Vin | - Vin | - Vin | - Vin | - Vin | - Vin | - Vin | - | - | - Vin | - Vin | - Vin |
| 8Bh | READ_VOUT | R Word |  | VID | N | - | 0 | 0 | 0 | 0 0 | 0 | (9) 0 | (8) 0 | (7) Vout (7) | (6) (5) Vout (6) Vout (5) (4) | (4) (3) Vout Vout (3) | (2) Vout (2) | Vout (1) | Vout (0) | (0) - | (1) - | (1) - | (1) - | (1) - | (1) - | (1) - | (1) - | (1) - | (1) - | (1) - | (1) - |
| 8Ch | READ_IOUT | R Word |  | Linear | -1 | - | 1 | 1 | 1 | 1 1 | Iout |  | Iout |  | Iout Iout | Iout | Iout (3) | Iout (1) | Iout (0) |  | - | - | - | - | - | - | - | - | - | - | - |
| 8Dh | READ_TEMPERATURE_1 |  | A o C | Linear | Y 0 Y | - | 0 | 0 | 0 | 0 0 | (10) Temp | Iout (9) Temp | (8) Temp | Iout (7) Temp | (6) (5) Temp Temp | (4) Temp |  | Temp |  | - Temp | Temp | Temp | Temp | Temp | Temp | Temp | Temp | - | Temp | Temp | Temp |
| 96h | READ_POUT | R Word R Word | W | Linear | 1 Y | - | 0 | 0 | 0 | 0 1 | (10) Pout(10) | (9) Pout(9) | (8) Pout(8) | (7) Pout (7) | (6) (5) Pout (6) Pout (5) Pout (4) | (3) (3) | Pout | (4) Pout (1) (0) | (0) Pout | - - | (1) - | (1) - | (1) - | (1) - | (1) - | (1) - | (1) - | (1) - | (1) - | (1) - | (1) - |
| 98h | PMBUS_REVISION | R Byte | - |  |  | 22h |  |  |  |  |  |  |  | 0 | 0 1 0 | 0 |  | 1 | 0 | - | - | - | - | - | - | - | - | - | - | - | - |
| 99h | MFR_ID | Block R/W | - |  |  | ascii"VT" | 0 | 1 | 0 | 1 0 | 1 | 1 | 0 | 0 | 1 0 1 | 0 | 1 | 0 |  | 0 - | - | - | - | - | - | - | - | - | - | - | - |
| 9Ah | MFR_MODEL | Block R/W | - |  |  | 01h |  |  |  |  |  |  |  | 0 | 0 0 0 | 0 |  | 0 | 1 | Y | - | - | - | - | - | - | - | - | - | - | - |
| 9Bh | MFR_REVISION | Block R/W | - |  |  | 00h |  |  |  |  |  |  |  | 0 | 0 0 0 | 0 |  | 0 | 0 | Y | - | - | - | - | - | - | - | - | - | - | - |
| 9Eh | MFR_SERIAL | Block R/W | - |  |  | 0000h | 0 | 0 | 0 0 | 0 | 0 | 0 | 0 | 0 | 0 0 0 | 0 | 0 |  | 0 | Y | 0 - | 0 - | 0 - | 0 - | 0 - | 0 - | 0 - | 0 - | 0 - | 0 - | 0 - |
| D1h | Manufacturer-Specific VIN_RATIO | R/W Word | - | Linear | -11 N | A88Ch | 1 | 0 | 1 | 0 | 1 | 0 ratio | (9)ratio | (8)ratio (7)ratio | (6)ratio (5)ratio | (4)ratio | (3)ratio | (2)ratio | (1)ratio (0) | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| D6h | FSW | R/W Byte |  |  |  | Table 15 |  |  |  |  |  |  |  | 0 |  |  |  | (1) | FSW (0) | Y | - | - | - | - | - | - | - | - | - | - | - |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0 0 0 | 0 |  | FSW (2) | FSW |  |  |  |  |  |  |  |  |  |  |  |  |
| D7h | HARDWARE FLAGS | R Word | - |  |  | - |  |  |  |  |  |  | vddh_u vlob | sense_ p_open _core | rref r_ mramp wdof | slave_ fault | slave_ popula- tion | slave_s tartup | pwm_o pen |  |  |  |  |  |  |  |  |  |  |  |  |
| DDh | STORE_USER_ALL_NUM | R Byte | - |  |  | - |  |  |  |  |  |  |  | 0 | 0 0 0 | 0 |  | SNo (2) | SNo (1) | SNo (0) | - | - | - | - | - | - | - | - | - | - | - |
| E2h FAULT_LOG1 | R Byte |  | - |  |  | - |  |  |  |  |  |  |  | slave_ fault | wdof ocp_ core uv | vddh_ | 0 | ovp_ umb_ core 0 | ovp_ core | - |  | - | - | - | - | - | - | - | - | - | - |
| E3h | FAULT_LOG2 | R Byte | - |  |  | - |  |  |  |  |  |  |  | slave_ fault | wdof ocp_co re vddh_ uv | 0 | ovp_ umb_ core | 0 | ovp_ |  |  |  | core | - |  |  |  | - |  |  |  |
| E4h | FAULT_LOG3 | R Byte | - |  |  | - |  |  |  |  |  |  |  | slave_ fault wdof | vddh_u v | 0 |  |  | ocp_ core | 0 |  | ovp_ umb_ core |  | ovp_ core | - | - | - | - |  |  |  |
| E5h | FAULT_LOG4 | R Byte | - |  |  | - |  |  |  |  |  |  |  | slave_ fault |  |  | 0 | wdof | ocp_ core uv |  | 0 | ovp_ umb_ core | - |  | ovp_ core |  | - | - |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | vddh_ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

## MAX20751 PMBus Application Note

Table 9: MAX20751 PMBus Command List

| Command Code (Reg) | PMBus Command Name | Type | Units | Format N | Two's Default | High Byte | High Byte | High Byte | High Byte | High Byte | High Byte | High Byte | High Byte | Low Byte | Low Byte | Low Byte | Low Byte | Low Byte | Low Byte | Low Byte | Stored in NV_OTP Upon STORE_ USER_ | Factory Default Stored in |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Command Code (Reg) | PMBus Command Name | Type | Units |  | Complement | b7 | b6 | b5 | b4 b3 | b2 | b1 | b0 | b7 | b6 | b5 b4 | b3 |  | b2 | b1 | b0 | ALL Command | NV_OTP |
| E6h | FAULT_LOG5 | R Byte | - |  | - |  |  |  |  |  |  |  | slave_f ault | wdof | ocp_ core v | vddh_u | 0 | ovp_ umb_ core | 0 | ovp_ core | - | - |
| E7h | CLEAR FAULT_LOG | WByte | - |  | - |  |  |  |  |  |  |  | 0 | 0 |  | 0 0 |  | 0 0 | 0 | clear | - | - |
| E8h | FIRMWARE_REVISION | R Byte | - |  | - |  |  |  |  |  |  |  | Sw (7) | Sw (6) |  | Sw (5) Sw | (4) | Sw (3) | Sw (2) Sw (1) | Sw (0) | - | - |
| ECh | VOUT_COMMAND_FINE | R/W Byte | - |  | 03h (0mV) |  |  |  |  |  |  |  | 0 | 0 | 0 | 0 | 0 | fine (2) | fine (1) | fine (0) | Y | Y |
| EDh | VIN_CAL_OFFSET | R/W Word | V | Direct | Y 0000h (0V) | Vinoff (15) | Vinoff (14) | Vinoff (13) | Vinoff (12) Vinoff (11) | Vinoff (10) | Vinoff (9) | Vinoff (8) |  | Vinoff (7) | Vinoff (6) | Vinoff (5) Vinoff (4) | (3) | Vinoff | Vinoff (2) Vinoff (1) | Vinoff (0) | Y | Y |
| EFh | SLEW_RATE | R/W Byte | - |  | Table 14 |  |  |  |  |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | Slew (1) | Slew (0) | Y | - |
| F1h | OCR_GAIN | R/W Byte | - |  | 01h (4x) |  |  |  |  |  |  |  | 0 | 0 | 0 0 |  | 0 | 0 | OCR (1) | OCR (0) | Y | Y |
| F2h | OCS_TON | R/W Byte | - |  | 01h (1.3µs) |  |  |  |  |  |  | 0 | 0 |  | 0 0 |  | 0 | 0 | Swch (1) | Swch (0) | Y | Y |

## 2.2 Configuring the MAX20751 Address

MAX20751  PMBus  address  is  set  through  R\_SEL0  and R\_SEL1. Eight unique addresses are possible as shown in Table 10.

Table 10: MAX20751 PMBus Address Format

| PMBus Address (ADDR) Bit Number | Bit Value |
| - | - |
| <7> | 1 |
| <6> | 1 |
| <5> | 1 |
| <4> | 0 |
| <3> | R_SEL0 bit 4 |
| <2> | R_SEL1 bit 4 |
| <1> | R_SEL1 bit 3 |

## 3.0 STATUS REPORTING

MAX20751 supports the following status reporting registers, STATUS\_BYTE, STATUS\_WORD, STATUS\_INPUT, STATUS\_VOUT, STATUS\_IOUT, STATUS\_TEMPERATURE, STATUS\_CML, and STATUS\_MFR\_SPECIFIC. Figure 1 contains  a  detailed  summary  of  the  status  register  contents. CLEAR\_FAULT (Reg\_03H) is used to clear any fault bits that have  been  set.  At  the  same  time,  the  device  clears  its ALERTB  signal  output.  Sending  the  CLEAR\_FAULT  command does not cause a unit that has shut down due to a fault to restart. The OVP\_FAULT, OVP\_UMBRELLA, FAULT\_SLAVE, FAULT\_CONFIG, and WDOF faults will only be cleared by device V DD  or V DD33  power cycling. If the fault is still present, the fault bit will be set again.

STATUS\_BYTE returns more critical faults. STATUS\_WORD returns  two  bytes  of  fault  information.  The  low  byte  of STATUS\_WORD is the same register as the STATUS\_BYTE command. Based on the information in these summary registers, the host can get more information by reading more specific fault status registers.

## MAX20751 PMBus Application Note

Figure 1: Summary of Status Registers

<!-- image -->

Table 11: STATUS\_WORD

| Byte | Bit Number | Status Bit Name | Meaning |
| - | - | - | - |
| High | 7 | V OUT | An output voltage fault or warning has occurred. |
| High | 6 | I OUT /P OUT | An output current fault or warning has occurred. |
| High | 5 | Input | An input voltage, input current, or input power fault or warning has occurred. |
| High | 4 | MFR_SPECIFIC | A manufacturer-specific fault or warning has occurred. |
| High | 3 | Power_Good# | If this bit is set, power is "not good." |
| High | 2 | NA | Not supported |
| High | 1 | NA | Not supported |
| High | 0 | NA | Not supported |
| Low | 7 | BUSY | A fault is asserted because the device was busy and unable to respond. |
| Low | 6 | OFF | This bit is asserted if the unit is not provid- ing power to the output, regardless of the reason, including simply not being enabled. |
| Low | 5 | VOUT_OV_Fault | An output overvoltage fault has occurred. |
| Low | 4 | IOUT_OC_Fault | An output overcurrent fault has occurred. |
| Low | 3 | VIN_UV_Fault | An input under voltage fault has occurred. |
| Low | 2 | Temperature | A temperature fault or warning has occurred. |
| Low | 1 | CML | A communications, memory or logic fault has occurred. |
| Low | 0 | NA | Not supported |

The MAX20751 has manufacturer-specific fault logs that save up  to  five  system  faults  logs  (Reg\_E2h  to  Reg\_E6h).  Set CLEAR\_FAULT\_LOG (command E7h) to 1h followed by 0h clear the fault logs. Table 12 shows the fault log bit information.

Table 12: Faults Logs Bit Information

| Bit # | Bit Name |
| - | - |
| 7 | SLAVE FAULT-OTP, Boost fault, VX short, VDDH OVLO, VDDH UVLO, VDD UVLO |
| 6 | WDOF-µC Watchdog Timer trip |
| 5 | OCP_CORE-Overcurrent Protection Fault |
| 4 | VIN_UV-Input Voltage Fault |
| 3 | 0 |
| 2 | OVP_UMB_CORE-Overvoltage Protection. Output voltage exceeds the maximum fixed (umbrella) level allowed. |
| 1 | 0 |
| 0 | OVP_CORE-Overvoltage Protection, tracking. Output voltage exceeds the overvoltage level that tracks the VOUT_COMMAND value. |

## MAX20751 PMBus Application Note

Table 13: Hardware Flags

| Byte | Bit Number | Hardware Flag | Meaning |
| - | - | - | - |
|  | 7 | 0 | None |
|  | 6 | 0 | None |
|  | 5 | 0 | None |
|  | 4 | 0 | None |
| Upper | 3 | 0 | None |
|  | 2 | 0 | None |
|  | 1 | 0 | None |
|  | 0 | vddh_uvlob | A negated version of the undervoltage lockout (UVLO) of the VIN_UV pin. Low when the voltage on the VIN_UV pin is below the VIN_UV UVLO threshold. |
|  | 7 | sense_p_open_ core | The SENSE_P pin is not connected (floating). |
|  | 6 | rref | The resistor connected to R_REF pin is out of range. |
|  | 5 | r_mramp | The resistor connected to MRAMP pin is out of range. |
|  | 4 | wdof | Watchdog timer overflow (timeout). |
| Lower | Lower | Lower | Lower |
|  | 3 | slave_fault | Slave IC fault (slave IC pulled TS_FAULTB pin low). |
|  | 2 | slave_population | Slave ICs are not populated in the correct order. |
|  | 1 | slave_startup | Slave IC fault occurred during startup of slave IC. |
|  | 0 | pwm_open | A PWM pin is not connected (floating). |

## 4.0 CONTROL

## 4.1 OPERATION and ON\_OFF\_CONFIG

The  OPERATION command is used to  control  turn-on  and turn-off  in  conjunction  with  the  VR\_ON  pin.  Exact  control behavior  is  set  by  the  ON\_OFF\_CONFIG  command.  The default value of the ON\_OFF\_CONFIG command is 17h.  Bit 4 of ON\_OFF\_CONFIG must always be set to 1. Also note that  the  MAX20751 will  not  perform  a  soft-off  ramp-down  if ON\_OFF\_CONFIG  is  set to 1Bh  and  OPERATION  is changed from 80h to 40h; the workaround for this is to set ON\_OFF\_CONFIG to 1Ah instead. Also note that only activehigh VR\_ON polarity is supported.

## 4.2 Output Voltage Control

The  following  registers  are  used  for  output  voltage  related configuration settings. All of the formats are in VID VR12.0. The output voltage mode and VID data byte format are shown in  Figure 2.  VOUT\_COMMAND  and  other  output  voltage related commands are a 2 byte unsigned variable where the least  significant  bit  is  5mV.  If  the  output  voltage  is  programmed  below  0.25V,  the  output  is  disabled.  The  output voltage formulas are as follows:

## Equation 1

<!-- image -->

## Example:

To  set  V OUT   =  1V,  VOUT\_COMMAND  needs  to  be  written 97h, which is equivalent to 151 in decimal.

## Equation 3

<!-- image -->

## MAX20751 PMBus Application Note

## Equation 8

<!-- image -->

The  VOUT\_UV\_FAULT\_RESPONSE  command  configures the fault response when a UVP condition occurs. A value of 00h will mean no turn-off on fault and 80h will disable the output until the fault is cleared.

Figure 2: VID Format Data Bytes

<!-- image -->

## 4.3 Output Current Control

The IOUT\_OC\_FAULT\_RESPONSE command is used to set the warning limit of output current. The data must be sent in Linear format with N = -1 and the least significant bit is 0.5A.

## Equation 10

Overcurrent Warning Limit IOUT\_OC\_WARN\_LIMIT[10:0] 2 -1  =

The IOUT\_OC\_WARN\_LIMIT command configures the fault response when output current overcurrent condition occurs. A value of 00h configures the overcurrent mode to constant current, B9h to hiccup mode, and C0h to turn-off mode.

## 4.4 Temperature Control

There are four commands, OT\_FAULT\_LIMIT,OT\_WARN\_LIMIT, UT\_WARN\_LIMIT, and OT\_FAULT\_RESPONSE, that are used to control the temperature warning, fault threshold and response. The data format is in linear format with N = 0. The LSB is 1°C.

## Equation 11

Overtemperature Fault Limit OT\_FAULT\_LIMIT 10:0   2 0  =

## Equation 12

Overtemperature Warning Limit OT\_WARN\_LIMIT 10:0   2 0  =

## Equation 13

Undertemperature Warning Limit UT\_WARN\_LIMIT 10:0   2 0  =

The OT\_FAULT\_RESPONSE command configures the fault response when an overtemperature condition occurs. Setting 00h will mean no turn-off on fault and 80h will turn off the output until the fault is cleared.

## 4.5 Input Voltage Control

The following commands are used to control the input voltage warning, fault thresholds and fault responses. The data format is linear format with N = -5.

## Equation 14

## Equation 15

## Equation 16

## Equation 17

VIN OV Fault Limit VIN\_OV\_FAULT\_LIMIT[10:0] 2 -5  =

VIN OV Warn Limit VIN\_OV\_WARN\_LIMIT[10:0] 2 -5  =

VIN UV Warn Limit VIN\_UV\_WARN\_LIMIT[10:0] 2 -5  =

VIN UV Fault Limit VIN\_OV\_FAULT\_LIMIT[10:0] 2 -5  =

The VIN\_OV\_FAULT\_RESPONSE and VIN\_UV\_FAULT\_RESPONSE commands configure the fault response when an input overvoltage or undervoltage condition occurs. A value of 00h will mean no turn-off on fault and 80h will turn off the output until the fault is cleared.

## MAX20751 PMBus Application Note

## 4.6 Startup and Shutdown Delay Timing

The  TON\_DELAY  command  sets  the  time,  in  milliseconds, from when  a start condition is received until the output voltage starts to rise. The TOFF\_DELAY command sets the time in milliseconds, from a stop condition is received until the unit stops transferring energy to the output. The TON\_MAX\_FAULT\_LIMIT  command  sets  an  upper  limit,  in milliseconds, on how long the unit can attempt to power up the output without reaching the output undervoltage fault limit. If TON\_MAX\_FAULT\_LIMIT is set for 0ms, the TON\_MAX\_FAULT function  is  disabled.  The  data  format  is direct and  the  least significant bit  is  2ms.  Do  not  set TON\_DELAY, TON\_MAX\_FAULT\_LIMIT, or TOFF\_DELAY to less than 800h or more than BFFh. There is an exception to the startup  delay  timing  set  by  TON\_DELAY  during  a READ\_TEMPERATURE\_1 command transaction. See Section 7.3.

## Equation 18

## Equation 19

## Equation 20

T ON Delay (TON\_DELAY[15:0] - 800h) 2 ms  =

T OFF Delay (TOFF\_DELAY[15:0] - 800h) 2 ms  =

T ON MAX Fault Limit (TON\_MAX\_FAULT\_LIMIT[15:0] - 800h) 2 ms  =

## MAX20751 PMBus Application Note

## 5.0 OPERATING MEMORY AND NONVOLATILE STORAGE

## 5.1 Default/User Configurations

The MAX20751 configuration settings are stored in operating memory, which is volatile.  The  operating  memory  is  loaded from one or more of the following places:

- -Values hard-coded into MAX20751
- -Values programmed from configuration resistor pins
- -A nonvolatile memory called the default store
- -A nonvolatile memory called the user store
- -Communications from the PMBus

Parameters should be loaded into the operating memory in the following order:

1. Hard-coded parameters
2. Configuration resistors pins
3. Nonvolatile default values

The values  of  the  default  store  are  programmed  by  Maxim during  the  manufacturing  process.  The  end  user  can  have their own set of settings stored in the nonvolatile user store. MAX20751 supports  three  PMBus  commands  to  store  and restore values from nonvolatile memory, RESTORE\_DEFAULT\_ALL, STORE\_USER\_ALL and RESTORE\_USER\_ALL  (if  the  RESTORE\_USER\_ALL  command is used and no configurations have been saved by the user, the default values are used). To prevent any unpredictable and catastrophic results, these commands can only be executed when in shutdown mode. See Table 9 for a list of parameters  that  will  be  transferred  when  these  commands are sent.

## 5.2 Configuration Resistors Registers

The MAX20751 PMBus interface can be used to verify and change  command  values  that  are  set  using  configuration resistors. Table 14 shows a list of configuration resistors settings, and Table 15 shows the list of PMBus commands used to verify or change these resistor-set command values. Note that  command  values  changed  using  the  PMBus  interface, but not saved to the user store, will revert back to resistor-set values once V DD  or V DD33  is toggled. Table 15 and Table 17 show  the  detailed  switching  frequency  and  slew  rate  command information.

Table 14: MAX20751 R\_SEL Table

|  |  | R_SEL3 | R_SEL3 | R_SEL2 | R_SEL1 | R_SEL1 | R_SEL0 | R_SEL0 |
| - | - | - | - | - | - | - | - | - |
| Code | R | <4:3> V OUT | <2:0> Fsw | <4:0> VOUT_COM MAND[7:3] | <4:3> ADDR[2:1] | <2:0> VOUT_CO MMAND | <4> ADDR[3] | <3:0> R DES |
| 0 | 0 | 1.25 | 300 |  | 00 | -0.005 0.000 |  | 604 |
| 1 | 17.8 | 1.25 | 350 |  | 00 |  |  | 549 |
| 2 | 33.2 | 1.25 | 400 |  | 00 | 0.005 |  | 511 |
| 3 | 48.7 | 1.25 | 450 |  | 00 | 0.010 |  | 464 |
| 4 | 64.9 | 1.25 | 500 |  | 00 | 0.015 |  | 432 |
| 5 | 80.6 | 1.25 | 600 |  | 00 | 0.020 |  | 412 |
| 6 | 95.3 | 1.25 | 700 | 0.49 | 00 | 0.025 |  | 383 |
| 7 | 115 | 1.25 | 800 | 0.53 | 00 | 0.030 |  | 365 |
| 8 | 133 | 2.5 | 300 | 0.57 | 00 | -0.005 | 0 | 340 |
| 9 | 154 | 2.5 | 350 | 0.61 | 00 | 0.000 |  | 324 |
| 10 | 178 | 2.5 | 400 | 0.65 | 00 | 0.005 |  | 309 |
| 11 | 200 | 2.5 | 450 | 0.69 | 00 | 0.010 |  | 294 |
| 12 | 226 | 2.5 | 500 | 0.73 | 01 | 0.015 |  | 280 |
| 13 | 249 | 2.5 | 600 | 0.77 | 00 | 0.020 |  | 274 |
| 14 | 274 | 2.5 | 700 | 0.81 | 00 | 0.025 |  | 261 |
| 15 | 301 | 2.5 | 800 | 0.85 | 00 | 0.030 |  | 249 |
| 16 | 332 | 2.5 | 300 | 0.89 | 00 | -0.005 |  | 604 |
| 17 |  | 5 | 350 450 |  | 10 | 0.015 |  | 464 |
|  | 365 402 | 5 |  | 0.93 0.97 | 10 | 0.000 0.005 |  | 549 |
| 18 19 | 432 | 5 | 400 | 1.01 | 10 | 0.010 |  | 511 |
| 20 | 464 | 5 | 500 | 1.05 | 10 |  |  | 432 |
| 21 | 499 | 5 | 600 | 1.09 | 10 | 0.020 |  | 412 |
| 22 | 536 | 5 | 700 | 1.13 | 10 | 0.025 0.030 |  | 383 |
| 23 | 576 | 5 | 800 | 1.17 | 10 |  |  | 365 |
| 24 | 619 | 5 | 300 | 1.21 | 10 | -0.005 | 1 | 340 |
| 25 | 665 | 5 | 350 | 1.25 | 10 | 0.000 |  | 324 |
| 26 | 715 | 5 | 400 | 1.29 | 10 | 0.005 |  | 309 |
| 27 | 768 | 5 | 450 | 1.33 | 10 | 0.010 |  | 294 |
| 28 | 825 | 0.5 | 500 | 1.37 | 11 | 0.015 |  | 280 |
| 29 | 887 | 5 | 600 |  | 10 |  |  | 274 |
|  |  | 5 |  | 1.41 | 10 | 0.020 |  |  |
| 30 | 953 | 5 | 700 | 1.45 | 10 | 0.025 |  | 261 |
| 31 | 1020 | 5 | 800 | 1.49 | 10 | 0.030 |  | 249 |

Note 1. VOUT\_COMMAND is interpreted according to the VID VR12.0 table; the least significant bit corresponds to a 5mV step.

Note 2: RDES  defines I LIM and I CCMAX .

## MAX20751 PMBus Application Note

Table 15: PMBus Commands Set by RSEL Resistors

| Command Code | PMBus Command Name | Default | Default | Min | Max |
| - | - | - | - | - | - |
| D6h | Fsw | R/W Byte | Table 14 | 00h | 07h |
| EFh | SLEW_RATE | R/W Byte | Table 14 | 00h | 03h |
| 21h | VOUT_COMMAND | R/W Word | Table 14 | 0000h | 00FFh |
| 42h | VOUT_OV_WARN_LIMIT | VOUT_COMMAND x 1.05 | Table 14 | 0000h | 00FFh |
| 43h | VOUT_UV_WARN_LIMIT | VOUT_COMMAND x 0.95 | Table 14 | 0000h | 00FFh |
| 44h | VOUT_UV_FAULT_LIMIT | VOUT_COMMAND x 0.82 | Table 14 | 0080h | 0B00h |
| 5Eh | POWER_GOOD_ON | VOUT_COMMAND x 0.94 | Table 14 | 0000h | 00FFh |
| 5Fh | POWER_GOOD_OFF | VOUT_COMMAND x 0.92 | Table 14 | 0080h | 00FFh |

Table 16: FSW Command

| Code | f SW (KHz) |
| - | - |
| 0 | 300 |
| 1 | 350 |
| 2 | 400 |
| 3 | 450 |
| 4 | 500 |
| 5 | 600 |
| 6 | 700 |
| 7 | 800 |

Table 17: SLEW\_RATE Command

| Code | Slew Rate (mV/µs) |
| - | - |
| 0 | 1.25 |
| 1 | 2.5 |
| 2 | 5 |
| 3 | 0.5 |

## 5.3 OCS\_T\_ON

The on-chip switcher on time setting can be read and modified  with  the  OCS\_TON  command,  which  is  defined  in Table 18.

Table 18: OCS\_TON Command

| Code | Switcher On Time (µs) |
| - | - |
| 0 | 0.65 |
| 1 | 1.30 |
| 2 | 1.90 |
| 3 | 2.75 |

## 5.4 OCR Gain

The orthogonal current rebalance (OCR) gain setting can be read and modified with the OCR\_GAIN command. (Table 19)

Table 19: OCR\_GAIN Command

| Code | OCR Gain |
| - | - |
| 0 | 0 |
| 1 | 4 |
| 2 | 8 |
| 3 | 10 |

## 5.5 Output Voltage Fine Adjustment

The  VOUT\_COMMAND\_FINE  manufacturer-specific  command is used to fine-tune the output voltage in smaller increments that is otherwise possible with the VID VR12.0 table. VOUT\_COMMAND  adjusts  the  output  setpoint  as  shown Table 20.

Table 20: VOUT\_COMMAND\_FINE Command

| Code | Output Voltage Fine Adjustment (mV) |
| - | - |
| 0 | 3.75 |
| 1 | 2.5 |
| 2 | 1.25 |
| 3 | 0 |
| 4 | -1.25 |
| 5 | -2.5 |
| 6 | -3.75 |
| 7 | -5 |

## MAX20751 PMBus Application Note

## 6.0 DEVICE INDENTIFICATION AND CAPABILITY

The  PMBus  MFR\_XX  commands  in  Table 21  are  used  to store manufacturer data. These are manufacturer ID, model, revision, and serial number.

The PMBUS\_REVISION command returns the PMBus specification revision information that is supported by the MAX20751.  The  CAPABILITY  command,  which  allows  the user to identify some key capabilities of MAX20751, returns B0h. This means the IC supports PEC, maximum speed of 400kHz  and  has  an  ALERTB  output  pin  and  supports  the SMBus Alert Response protocol.

The QUERY command is used to ask the MAX20751 if it supports a given command. The command uses the block writeblock read process call command. For the write portion of the process call, the one data byte is the command code of the command being investigated. For the read portion of the process call, the one data byte is unsigned binary integer with values defined in Table 22.

Table 21: Device Identification Commands

| Command Code | PMBus Command Name | Type | Default |
| - | - | - | - |
| 98h | PMBUS_REVISION | R Byte | 22h |
| 99h | MFR_ID | Block R/W | ASCII 'VT' |
| 9Ah | MFR_MODEL | Block R/W | 01h |
| 9Bh | MFR_REVISION | Block R/W | Block R/W 00h |
| 9Eh | MFR_SERIAL | Block R/W | 0000h |
| 19h | CAPABILITY | R Byte | B0h |
| 1Ah | QUERY | Block Write-Block Read Process Call |  |

Table 22: QUERY Command Return Data Byte Format

| Bits | Value | Meaning |
| - | - | - |
| 7 | 1 | Command is supported. |
| 7 | 0 | Command is not supported. |
| 6 | 1 | Command is supported for Write. |
| 6 | 0 | Command is not supported for Write. |
| 5 | 1 | Command is supported for read. |
| 5 | 0 | Command is Not supported for read. |
| 4:2 | 0 | Linear data format used. |
| 4:2 | 1 | 16-bit signed number. |
| 4:2 | 10 | Reserved |
| 4:2 | 11 | Direct mode format used. |
| 4:2 | 100 | 8-bit unsigned number. |
| 4:2 | 101 | VID mode format is used. |
| 4:2 | 110 | Manufacturer-specific format is used. |
| 4:2 | 111 | Command does not return numeric data. This is also used for command that return blocks of data. |
| 1:0 | XX | Reserved for future use. |

If bit [7] is zero, then the rest of the bits are don't care.

## 7.0 TELEMETRY COMMANDS

The MAX20751 provides a wide range of system parameter reporting, including input voltage, highest slave temperature, output current, output voltage, and output power.

## 7.1 Read Input Voltage

The READ\_VIN command returns the input voltage in volts. Input  voltage  read  back  is  affected  by  two  other  registers, namely VIN\_RATIO and VIN\_CAL\_OFFSET.

The  VIN\_CAL\_OFFSET command is a user  input  for  input voltage reporting fine calibration. The least significant bit is 1/ 32V  with  values  ranges  from  -4  to  3.  Input  voltage  ratio  is used to match the external input voltage ratio resistor values. The data format is linear with N = -11.

## Equation 21

VIN  Divider Ratio = VIN\_RATIO[10:0]  2 -11

## Equation 22

<!-- formula-not-decoded -->

## Equation 23

<!-- formula-not-decoded -->

## 7.2 Read Output Current

The  READ\_IOUT  command  returns  the  output  current  in amperes. READ\_IOUT data is in linear format. IOUT\_CAL\_OFFSET and IOUT\_CAL\_GAIN are used to calibrate  the  output  current  read  back  value.  The  value  of IOUT\_CAL\_GAIN is used to trim the apparent value of R DES in the MAX20751 application circuit to provide current-sense gain calibration. The value of IOUT\_CAL\_OFFSET is summed with  the  READ\_IOUT  data  to  allow  current-sense offset calibration. IOUT\_CAL\_OFFSET and IOUT\_CAL\_GAIN can accept 16-bit two's complement values from -32 to 31.

## Equation 24

<!-- formula-not-decoded -->

## Equation 25

<!-- formula-not-decoded -->

## Equation 26

## MAX20751 PMBus Application Note

## 7.3 Read Temperature

READ\_TEMPERATURE\_1 returns the highest slave temperature in °C. Read temperature data is in linear format. When the MAX20751 output is disabled, the READ\_TEMPERATURE\_1 command will take up to 6ms to complete. During this time, the device is unable to respond to a  VR\_ON  enable  signal,  and  startup  is  delayed  until  the READ\_TEMPERATURE\_1 transaction is complete. The temperature cannot be read if a STATUS\_MFR\_SPECIFIC fault bit is set.

## Equation 27

Highest Slave Temperature READ\_TEMPERATURE\_1[10:0] 2 0  =

## 7.4 Read Output Voltage

The  READ\_VOUT  command  returns  the  output  voltage  in volts. The data is in VID VR12.0 format.

## Equation 28

<!-- formula-not-decoded -->

## 7.5 Read P OUT

READ\_POUT is in linear format.

## Equation 29

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

## MAX20751 PMBus Application Note

## 8.0 SMBus ALERT RESPONSE PROTOCOL

The MAX20751 supports an alert response address protocol as described in the SMBus 2.0 specification. The MAX20751 implements  combined  alert  request.  Other  fault  or  warning sources will not trigger another alert until a CLEAR fault command  or  VR\_ON  toggle  and/or  PMBus  OPERATION  command is issued. See the SMBus 2.0 specification Appendix A for more details.

## 8.1 PMBus Alert Pin

The ALERTB pin supports the SMBALERT# signal described in the SMBus 2.0 specification. The fault conditions that will assert the alert line low are as follows:

- Any bits different from 0 and not masked by SMBALERT\_MASK command will pull the AlertB pin low in Status\_CML.
- Any bits different from 0 and not masked by SMBALERT\_MASK command will pull the AlertB pin low in Status\_VOUT.
- Any bits different from 0 and not masked by SMBALERT\_MASK command will pull the AlertB pin low in Status\_IOUT.
- Any bits different from 0 and not masked by SMBALERT\_MASK command will pull the AlertB pin low in Status\_Temperature.
- Any bits different from 0 and not masked by SMBALERT\_MASK command will pull the AlertB pin low in Status\_MFR\_Specific.
- Any bits different from 0 and not masked by SMBALERT\_MASK command will pull the AlertB pin low in Status\_Input.
- PMBus message lasts longer than expected.

The SMBALERT\_MASK command is used to prevent a warning or fault condition from asserting the ALERTB signal. The command format (write word) used to block a status bit or bits from causing the ALERTB signal to be asserted is shown in Table 23. The bits in the mask byte align with the bits in the corresponding status register.

Table 23: SMBALERT\_MASK Command Packet Format

| # of bits | 1 | 7 | 1 | 1 | 8 | 1 | 8 | 1 | 8 | 1 | 1 |
| - | - | - | - | - | - | - | - | - | - | - | - |
| S | MAX20751 PMBus Address | W |  | ACK | SMBALERT_MASK Command Code | ACK | Status_x Command Code | ACK | Mask Byte | ACK | P |

The  command  format  (block  write-block  read  process  call) used to determine the setting of the SMBALERT\_MASK for a given status register is shown in Table 24.

Table 24: Retrieving the SMBALERT\_MASK Setting for a Given Status Register

| # of bits | 1 | 7 | 1 | 1 | 8 | 1 | 8 | 1 | 8 | 1 |
| - | - | - | - | - | - | - | - | - | - | - |
|  | S | MAX20751 PMBus Address | W | ACK | SMBALERT_MASK Com- mand Code | ACK | Byte Count = 1 | ACK | Status_x Command Code | ACK |
|  | 1 | 7 | 1 | 1 | 8 | 1 | 8 | 1 | 1 |  |
|  | SR | MAX20751 PMBus Address | R | ACK | Block Count = 1 | ACK | Mask Byte | NACK | P |  |

## MAX20751 PMBus Application Note

The three ways to release the alert line are:

- CLEAR\_FAULTS command: The command also enables new faults/warnings to trigger another alert.
- ARA (see the SMBUS specification 2.0): The MAX20751 will respond with its PMBus address if it has asserted ALERTB low. It follows the standard arbitration protocol to resolve multiple devices sending alert to host. If the MAX20751 wins arbitration and successfully sends its address to the master, ALERTB is released. Another alert cannot be triggered until the master sends the CLEAR\_FAULTS command, toggles VR\_ON, or toggles the OPERATION command.
- Toggling VR\_ON and/or sending a PMBus OPERATION command has the same effect as a CLEAR\_FAULTS command.

## Appendix A: Known Issues

1. Does not acknowledge (ACK) the general call address (00h). Implements the command, but does not acknowledge the address.

## REVISION HISTORY

| Revision | Description | Date |
| - | - | - |
| 0 | Initial Application Note | N/A |
| 1 | Updated Table 9 and Section 7.4 | 12/16 |

For pricing, delivery, and ordering information, please contact Maxim Direct at 1-888-629-4642, or visit Maxim Integrated's website at www.maximintegrated.com.

Maxim Integrated cannot assume responsibility for use of any circuitry other than circuitry entirely embodied in a Maxim Integrated product. No circuit patent licenses are implied. Maxim Integrated reserves the right to change the circuitry and specifications without notice at any time. The parametric values (min and max limits) shown in the Electrical Characteristics table are guaranteed. Other parametric values quoted in this data sheet are provided for guidance.

Maxim Integrated and the Maxim Integrated logo are trademarks of Maxim Integrated Products, Inc.

© 2016 Maxim Integrated Products, Inc.

## MAX20751 PMBus Application Note