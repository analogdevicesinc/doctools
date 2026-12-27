<!-- lastmod 2023-08-18 -->
## CANOPENBASICS

<!-- image -->

1

## CANOPEN BASICS

## AGENDA

1. CAN Bus
2. CANopen
- a) Basic
- b) Communication
- c) Network Management
- d) CIA - 402

CAN BUS

<!-- image -->

3

## CAN BUS

## AGENDA

1. Basics
2. Datagram
3. Pitfalls

## CAN BUS

## BASICS

- CAN: Controller Area Network
- Highly flexible multi-master protocol
- Broadcasts of frames to max. 127 nodes
- Hardware-level arbitration by ID avoids collisions
- Data rates up to 1MBit/s
- -Typical: 20kBit/s, 50kBit/s, 100kBit/s, 125kBit/s, 250kBit/s, 500kBit/s, 1MBit/s
- Typically Sub-D 9
- -2=CAN\_LOW, 7=CAN\_HIGH, 3=GND, 6=optional GND
- CAN bus requires special adapters to PC/MAC
- -usually with proprietary API, no standard

<!-- image -->

## CAN BUS

## DATAGRAM

- Arbitration IDs 11 or 29 bits + control bits
- -Bus with lowest ID may send prioritized
- Max 8 bytes of data (max 64 bytes with CAN-FD)
- -Transport of application layer data (e.g. CANopen or TMCL)
- Build-in CRC
- Build-in Acknowledge and retry on unacknowledged datagrams

## Protocol Layer Instructions, e.g. CANopen

<!-- image -->

## CAN Datagram

<!-- image -->

## CAN BUS

## PITFALLS

- Missing 120R termination
- Non-linear/bus busses, e.g., star topology with many nodes
- Overall length of the bus determines maximum usable bitrate
- Wrong CAN adapter for toolchain
- -As there is no standard for CAN adapters, software tools like the TMCL-IDE can only support a limited number of adapters

| Bitrate | CableLength |
| - | - |
| 10 kbits/s | 6.7km |
| 20 kbits/s | 3.3km |
| 50 kbits/s | 1.3km |
| 125 kbits/s | 530m |
| 250 kbits/s | 270m |
| 500 kbits/s | 130m |
| 1 Mbits/s | 40m |

<!-- image -->

CANopen

<!-- image -->

8

## CANOPEN - BASICS

## AGENDA

1. Basics
2. Relevant Standards for Trinamic Products

## CANOPEN

## BASICS

- Goal: Standardized access to generic devices (nodes) with application specific function profiles
- Standardized by CAN in Automation consortium (CiA)
- DS301 standard since 1995
- DS301 defines CANopen protocol, which is utilized by application specific protocols
- CAN ID (here COB-ID) represents the node id and a function code
- Strict master-slave principle (exception: flying master)

## CANopen Datagram

<!-- image -->

## CANOPEN

## RELEVANT STANDARDS FOR TRINAMIC PRODUCTS

| Standard | Context | Comment |
| - | - | - |
| CiA 301 | Basic CANopen protocol |  |
| CiA 303 | Control of on-board LEDs | LEDs are standardized |
| CiA 307 | Electronical Data Sheet (EDS) | XMLfile describing objects for device, comes with firmware |
| CiA 402 | Drives and Motion Control Profile | Minimum function set for stepper and servo drives |
| Mightcomeacross: | Mightcomeacross: | Mightcomeacross: |
| CiA 304 | Safety Relevant Communication | Alias EN50325-5 |
| DSP 454 | Profile for EnergyManagement Systems | e.g. Pedelecs |

Conformance tests can prove the compatibility with standards -usually just CiA 301

## CANOPEN - COMMUNICATION

## AGENDA

1. Objects
2. Area/Object Examples
3. Service Data Objects
4. SDO: Transfer Types
5. PDO: Process Data Objects
6. PDO Settings
7. SDO vs. PDO
8. Example

## CANOPEN - COMMUNICATION

## OBJECTS

- All parameters and functions mapped to objects
- All objects are mapped to an Object Dictionary structuring the data (memory map) with index and subindex
- -Index: 16Bit
- -Sub-Index: 8Bit
- Objects can have different data types
- -e.g. INT32, STRING, BYTE…
- SDOand PDOcommunication mechanisms allow accessing objects
- -SDO: Service Data Objects
- -PDO: Process Data Objects
- Specific areas within the Object Dictionary are dedicated to certain purpose

<!-- image -->

## CANOPEN - COMMUNICATION

## AREA/OBJECT EXAMPLES

|  | Indexes | Context | Comment |
| - | - | - | - |
| Areas | 0x0000 | Not used |  |
| Areas | 0x0001…0x001F | Static dara types |  |
| Areas | 0x0020…0x003F | Complex data types. |  |
| Areas | 0x0040…0x005F | Manurfacturer specific complex data types |  |
| Areas | 0x0060…0x007F | Device profile specific complex data types |  |
| Areas | 0x00A0…0x0FFF | Reserved for further use |  |
| Areas | 0x1000…0x1FFF | Communication profile area | Communication specific parameters, according to CiA 301 |
| Areas | 0x2000…0x5FFF | Manufacturer specific profile area | E.g. non-standard Trinamic parameters/functions/features |
| Areas | 0x6000…0x9FFF | Standardized device profile area | E.g. CiA402 Motion Control Profile specific objects |
| Areas | 0xA000…0xBFFF | Standardized device communication area | E.g. PDO configuration |
| Areas | 0xC000…0xFFFF | Reserved for further use |  |
| Objects | 0x6040 | Control Word UINT16 | Controls CiA402 state machine |
| Objects | 0x6060 | Modes of Operation INT8 | E.g. 1=Profile Position (pp), 3=Profile Velocity (pv), 6=Homing (hm), 10=Cyclic Synchronous Torque (cst)) |

## CANOPEN - COMMUNICATION

## SDO: SERVICE DATA OBJECTS

- All objects can be accessed via SDOs
- SDO accesses are always acknowledged
- COB-ID defines access type and node ID
- -Access Types:  Read (=download) or Write  (=upload)

<!-- image -->

## CANOPEN - COMMUNICATION

## SDO: TRANSFER TYPES

- Expedited Transfer: 4-byte object transfer
- -One 8-byte CANopen frame for sending
- -One 8-byte CANopen frame as acknowledge
- Segmented Transfer: n&gt;4-byte-transfer
- -Segmentation to 8-byte-frames
- -Each frame is acknowledged

<!-- image -->

## CANOPEN - COMMUNICATION

## PDO: PROCESS DATA OBJECTS

- Fastest data-exchange possible
- -single CAN frame with 1…8 bytes
- -no communication overhead
- -no ACK
- RPDOs allow writing objects to a device, either:
- -Asynchronous
- -Synchronised
- TPDOs are transmitted automatically by a device, either:
- -Frequently (Time triggered)
- -Asynchronous
- -Synchronised
- Specific objects can be mapped to PDOs

<!-- image -->

## CANOPEN - COMMUNICATION

## PDO SETTINGS

- Settings for PDOs in Communication Profile Area:
- -RPDO communication settings: 0x1400…0x15FF
- -RPDO mapping: 0x1600…0x17FF
- -TPDO communication settings: 0x1800…0x19FF
- -TPDO mapping: 0x1A00…0x1BFF
- Proper definition of PDOs allows inter-devicecommunication
- -TPDO of one device can be the RPDO of another device
- -E.g. analog input measured on one device can define the target velocity for a second device

<!-- image -->

## CANOPEN - COMMUNICATION

## PDO SETTINGS

- Settings for PDOs in Communication Profile Area:
- -TPDO communication settings: 0x1800…0x19FF
- -TPDO mapping: 0x1A00…0x1BFF
- Usually there is a predefined set of COB-IDs which can be changed:
- -TPDO : 0x180+NodeID, 0x280+NodeID , …, 0x480+NodeID
- -RPDO : 0x200+NodeID, 0x300+NodeID, …, 0x500+NodeID

NodeID = 1-127

## EXAMPLE -TPDO COMMUNICATION SETTINGS

| Object Description | Object Description | Object Description | Object Description |
| - | - | - | - |
| Index | Name | Object Type | Data Type |
| 1800h-1803h | TransmitPDocommunicationparameter | RECORD | TPDO CommPar |
| 1800h | TPDO 1 | RECORD | TPDO CommPar |
| 1801h | TPDO 2 | RECORD | TPDO CommPar |
| 1802h | TPDO 3 | RECORD | TPDO CommPar |
| 1803h | TPD0 4 | RECORD | TPDO CommPar |

| Entry Description | Entry Description | Entry Description | Entry Description | Entry Description |
| - | - | - | - | - |
| Sub-index | Description | Access | Value Range | Default Value |
| 00h | Largest sub-index supported | ro | 5 | 5 |
| 01h | COB-ID | rw | UNSIGNED32 | Index1800n:180n+Node-ID Index1801h:280n+Node-ID Index1802h:380n+Node-ID Index1803h:480n+Node-ID |
| 02h | Transmissiontype | rw | UNSIGNED8 | Index1800n:FFn Index1801:FFn Index1802h:01h Index1803h:01h |
| 03h | Inhibit time | rw | UNSIGNED16 | 0 |
| 04h | Compatibility entry | ro | UNSIGNED8 | 0 |
| 05h | Event timer | rw | UNSIGNED16 | 0 |

## CANOPEN - COMMUNICATION

## PDO SETTINGS

- Settings for PDOs in Communication Profile Area:
- -TPDO communication settings: 0x1800…0x19FF
- -TPDO mapping: 0x1A00…0x1BFF

## EXAMPLE -TPDO MAPPING

| Index | Object Description Name | Object Type | Data Type |
| - | - | - | - |
| 1A00n-1A03h | Transmit PDO mapping parameter | RECORD | PDO Mapping |
| 1A00n | TPDO 1 | RECORD | PDO Mapping |
| 1A01h | TPDO 2 | RECORD | PDO Mapping |
| 1A02h | TPD03 | RECORD | PDO Mapping |
| 1A03h | TPD0 4 | RECORD | PDO Mapping |

| Entry Description | Entry Description | Entry Description | Entry Description | Entry Description |
| - | - | - | - | - |
| Sub-index | Description | Access | Value Range | Default Value |
| 00h | Number of mapped aapli- cation objects‘in PDO | rw | 0...3 | Index 1A00n: 1 Index 1A01h: 2 Index1A02h:2 Index 1A03h: 2 |
| 01n | Mapping entry 1 | rw | UNSIGNED32 | Index1A00n:60410010n Index1A01n:60410010n Index1A02h:60410010n Index1A03h:60410010n |
| 02h | Mapping entry 2 | rw | UNSIGNED32 | Index1A00n:0 Index1A01h:60610008h Index1A02h:60640020n Index1A03h:606C0020n |
| 03h | Mapping entry 3 | rw | UNSIGNED32 | Index1A00n: 0n Index1A01n:0n Index 1A02h: 0n Index 1A03n: 0n |

## CANOPEN - COMMUNICATION

## SDO VS. PDO

| SDO | PDO |
| - | - |
| As per standard, all CANopennodesmustimplementa server for write/read access via SDOsas communication interface | As per standard, all CANopennodesmustbe able to auto-transmit process data via PDOs. |
| Accessto all objects | Access to specific mappable objects |
| Master (Client) accesses a single node (Server) for reading/writing and receives answer from a single device. | Auto read/write PDOdata to master or other nodes, no acknowledge |
| Quite high communication overhead | Nocommunicationoverhead |
| Typically for configuration | Typically for application/process data |

## CANOPEN - COMMUNICATION

## EXAMPLE

- A claw machine implements different nodes for music, payment and movement.
- The master takes control of all nodes and parametrizes them via SDO.
- The joystick sends a speed value each 100ms via timer TPDO. PANdrives for x and y movement of the gripper consume the data and use it as position input.
- If the push-button is hit, a triggered TPDO is produced and consumed by the PANdrive to start the z movement.
- As soon as the z-axis PANdrive reached a certain position a triggered TPDO is produced, consumed by another PANdrive for the gripper, which starts to close the claw.

<!-- image -->

## CANOPEN-NETWORK MANAGEMENT

## AGENDA

1. NMT Network Management
2. EMCY: Emergency Messages
3. Surveillance

## CANOPEN - NETWORK MANAGEMENT

## NMT: NETWORK MANAGEMENT

- NMTframe with COB-ID = 0 (highest priority) allows changing states
- Each device implements three states:
- Nodes start PRE-OP after (power-on) reset and confirm readiness with boot-up message

|  | Allowed Operations | Allowed Operations | Allowed Operations | Allowed Operations |  |
| - | - | - | - | - | - |
| State | NMT | EMCY | SDO | PDO | GreenCANopenrunLED |
| STOPPED | x |  |  |  | Single flash; 200ms on, 1000ms off |
| PRE-OP | x | x | x |  | Blinking; 200mson/off |
| OP | x x |  | x | x | On |

<!-- image -->

<!-- image -->

## CANOPEN -EMERGENCY MESSAGES

## EMCY: EMERGENCYMESSAGES

- EMCYmessages allow indicating errors
- -COB-ID = free to define (object 0x1014, usually 0x80+NodeID, thus it's high priority)
- -eight bytes indicating an error (e.g. ref switch hit)
- The handling of errors can be specified
- -e.g. objekt 0x1029: Error Behaviour

<!-- image -->

TMCM-1240 CANopen@ Firmware Manual · Firmware Version V3.23 | Document Revision V1.02 · 2020-OCT-07

110/120

## 10 Emergency Messages(EMcY)

The module sends an emergency message if an error occurs. The message contains information about the error type.The module can map internal errors and object 1o01n(error register) ispart of every emergencyobject.

| Emergency Messages (EMCY) of the TMCM-1240 | Emergency Messages (EMCY) of the TMCM-1240 | Emergency Messages (EMCY) of the TMCM-1240 | Emergency Messages (EMCY) of the TMCM-1240 | Emergency Messages (EMCY) of the TMCM-1240 | Emergency Messages (EMCY) of the TMCM-1240 | Emergency Messages (EMCY) of the TMCM-1240 |
| - | - | - | - | - | - | - |
| Error code | Additional byte | Additional byte | Additional byte | Additional byte | Additional byte | Description |
|  |  | 2 | 3 | 4 | 5 |  |
| 2312h | 0 | 0 | 0 | 0 |  | OvercurrentbridgeA The motor driver indicates that there is overcurrent on bridge A.This can be caused by a short circuit in the motor itself orin themotor driver stage. |
| 3230n | 0 | 0 | 0 | 0 |  | stallGuard2error The actual loadvalue exceeds the stallGuard2limit. |
| 4310n |  | 0 | 0 | 0 |  | Overtemperaturepre-warning Thetemperatureinthemotordriverexceedsthepre-warning limit. |
| 4310n | 2 | 0 | 0 | 0 |  | Overtemperatureerror Themotordriverhasbeenswitchedoffbecausethetempera- ture limit has been exceeded. |
| 5441n |  | 255 | 0 |  |  | Shutdownswitchactive The enable signal is missing (due to the shutdown switch) and the motor driverhasbeen switched off. |
| 6320h |  | 255 |  | 0 |  | Parametererror The data in the received PDO is either wrong or cannot be ac- cepted dueto theinternal stateof thedrive. |

## CANOPEN - SURVEILLANCE

## SURVEILLANCE

- Trinamic devices support Heart Beat Messages to allow master and devices to monitor another and identify potential defects
- Heart Beat Producer
- -Generates Heart Beat Messages in configurable frequency
- Heart Beat Consumer
- -Expecting and monitoring Heart Beat Messages from other devices
- Heart Beat Messages contain the NMT state

## CANOPEN - CIA-402

1. Drives and Motion Control Profile
2. Important Objects
3. Important Manufacturer Specific Objects
4. Start Motor

## CANOPEN - CIA-402

## DRIVES AND MOTION CONTROL PROFILE

- Specifies objects for minimum function set and modes of operation Servo Drives
- -Applicable for BLDC, Steppers
- -More specific functions accessible via Manufacturer Specific objects → reduces replaceability of devices
- Each axis is controlled by a dedicated state machine
- -Controlword (0x6040) and Statusword (0x6041)
- -State machine not related to NMT, exception: NMT → STOPPED results in CIA-402 FAULT state

## CIA-402 STATE MACHINE

<!-- image -->

## CANOPEN - CIA-402

## IMPORTANT OBJECTS

| Index | Name | Description |
| - | - | - |
| 0x6040 | ControlWord | Controls CiA-402 state machine |
| 0x6060 | Modesof Operation | 1 = Profile Position (pp) 3 = Profile Velocity (pv) 6 = Homing (hm) 10 = Cyclic SynchronousTorque (cst) |
| 0x607A | Target Position | Target positioninmodepp |
| 0x60ff | Target Velocity | Target velocity inmodepv |
| 0x6098 | Homing Method | Referencesearchmethodinmodehm |
| 0x6071 | Target Torque | Target torque in modecst |
| 0x6064 | Position Actual Value | Actual position |
| 0x606C | Velocity Actual Value | Actual velocity |
| 0x6041 | StatusWord | Actual state of CiA state machine |

## CANOPEN - CIA-402

## IMPORTANT MANUFACTURER SPECIFIC OBJECTS (TRINAMIC)

| Index | Name | Description |
| - | - | - |
| 0x2000 | Microstep resolution | Microstep resolution |
| 0x2003 | Absolute max. current | Run current |
| 0x2004 | Standby current | Current when the object ist standing |
| 0x2005 | Switch Parameters | Configuration of stop switches |
| Plus others for StallGuard, CoolStep… | Plus others for StallGuard, CoolStep… | Plus others for StallGuard, CoolStep… |

## CANOPEN - START A MOTOR

|  | Object | Name | Value | Description |
| - | - | - | - | - |
| Prepare Operation | 0x2005 | Limit Switches | 3 | Deactivate limit switches |
| Prepare Operation | 0x6040 | Controlword | 6 | State transition to Shut Down |
| Prepare Operation | 0x6040 | Controlword | 7 | State transition to Switched On |
| Prepare Operation | 0x6040 | Controlword | 15 | State transition to Enable Operation |
| PositionMode | 0x6060 | Modes of operation | 1 | To Profile Position Mode (pp) |
| PositionMode | 0x607A | Target Position | <target position> | Set Target Position |
| PositionMode | 0x6040 | Controlword | 31 | Set state machine to Enable Operation, Reset Faults, Motor starts running to target position and then stops. |
| PositionMode | 0x6040 | Controlword | 15 | Set state machine to Enable Operation |
| Velocity Mode | 0x6060 | Modes of operation | 3 | To Velocity Mode (vl) |
| Velocity Mode | 0x60FF | Target Velocity | <target velocity> | Set target velocity |