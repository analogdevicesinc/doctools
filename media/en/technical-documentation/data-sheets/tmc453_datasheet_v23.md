<!-- lastmod 2023-08-03 -->
## DATASHEET TMC453

## TRINAMIC MOTION CONTROL CHIP

<!-- image -->

TRINAMIC Motion Control GmbH &amp; Co KG Sternstraße 67 20357 Hamburg GERMANY

T +49 - (0) 40 - 51 48 06 - 0 F +49 - (0) 40 - 51 48 06 - 60 WWW.TRINAMIC.COM INFO@TRINAMIC.COM

V2.3 / 1-Oct-04

## Life support policy

TRINAMIC Motion Control GmbH &amp; Co KG does not authorize or warrant any of its products for use in life support systems, without the specific written consent of TRINAMIC Motion Control GmbH &amp; Co KG.

Life support systems are equipment intended to support or sustain life, and whose failure to perform, when properly used in accordance with instructions provided, can be reasonably expected to result in personal injury or death.

## © TRINAMIC Motion Control GmbH &amp; Co KG 2004

Information given in this data sheet is believed to be accurate and reliable. However no responsibility is assumed for the consequences of its use nor for any infringement of patents or other rights of third parties which may result form its use.

Specifications subject to change without notice.

| Table of contents | Table of contents | Table of contents | Table of contents |
| - | - | - | - |
| 1 Features........................................................................................................................................................ 2 | 1 Features........................................................................................................................................................ 2 | 4 |  |
| Introduction.................................................................................................................................................. | Introduction.................................................................................................................................................. | Introduction.................................................................................................................................................. |  |
| 2.1 | Control of Stepper Motors .................................................................................................................... | 4 4 |  |
| 2.2 | Microstepping ....................................................................................................................................... More precision using motor current control .......................................................................................... | 5 |  |
| 2.3 | 2.3 |  |  |
| 2.4 | Conclusion ............................................................................................................................................ | 5 |  |
| 3 Block diagram............................................................................................................................................... 4 Electrical data of the TMC453 ...................................................................................................................... | 3 Block diagram............................................................................................................................................... 4 Electrical data of the TMC453 ...................................................................................................................... | 6 7 |  |
|  | Pinout ................................................................................................................................................... | 7 |  |
| 4.1 4.2 | Absolute Maximum Ratings................................................................................................................... | 8 |  |
| 4.3 | Analog functions................................................................................................................................... | 8 |  |
| 4.4 | Digital part ............................................................................................................................................ | 8 |  |
|  | 4.5 Characteristics of the analog components of the TMC453.................................................................... | 9 |  |
| 5 The | Bus interface........................................................................................................................................ | 11 |  |
|  | 5.1 Parallel Interface.................................................................................................................................. | 11 |  |
|  | 5.2 Serial Interface .................................................................................................................................... | 12 |  |
| 6 Description of the COMMAND FIFO............................................................................................................ | 6 Description of the COMMAND FIFO............................................................................................................ | 14 |  |
|  | 6.1 Accessing the TMC453........................................................................................................................ | 14 |  |
|  | 6.2 General functionality........................................................................................................................... | 14 |  |
| 6.3 | Description of the registers of the COMMAND FIFO............................................................................14 |  |  |
| 6.3.1 FIFO Commands........................................................................................................................... | 6.3.1 FIFO Commands........................................................................................................................... | 14 |  |
|  | 6.3.2 Description of the status bits........................................................................................................ | 17 |  |
|  | 6.3.3 STOP and SLOWDOWN-functions................................................................................................17 |  |  |
|  | 6.3.4 Finding the Reference Position | ..................................................................................................... 17 |  |
| 6.3.5 Programming example for the FIFO..............................................................................................18 7 The Ramp Generator .................................................................................................................................. | 6.3.5 Programming example for the FIFO..............................................................................................18 7 The Ramp Generator .................................................................................................................................. | 6.3.5 Programming example for the FIFO..............................................................................................18 7 The Ramp Generator .................................................................................................................................. |  |
|  | General Description............................................................................................................................. | 19 19 |  |
| 7.1 7.2 | Principle of Operation.......................................................................................................................... | 19 |  |
| 7.3 | Programming the Ramp generator ......................................................................................................21 |  |  |
| 7.3.1 | Automatic Ramp generation ........................................................................................................21 |  |  |
|  | 7.3.2 Programmed / Interactive Ramp generation .................................................................................22 |  |  |
|  | 7.3.3 Synchronization of multiple TMC453s..........................................................................................23 |  |  |
| 7.4 | Ramp adaptive motor current | 24 |  |
| control.................................................................................................. | control.................................................................................................. | Interface.............................................................................................................. 25 |  |
| 8 The 8.1 | Incremental Encoder General Description............................................................................................................................. | 25 |  |
|  | 8.2 Registers of the Incremental Encoder The Sequencer............................................................................................................................................ | Interface....................................................................................25 27 |  |
|  | Registers for Sinestep operation .......................................................................................................... | 27 |  |
| 9.1 9.1.1 | Programming the Sine Generator.................................................................................................28 |  |  |
|  | 9.2 Full- and Halfstep Operation................................................................................................................ | 31 |  |
|  | 9.2.1 Automatic Phase Pattern Setup....................................................................................................31 |  |  |
|  | 9.2.2 Manual Phase Pattern Setup | ........................................................................................................32 |  |
|  | 9.3 Registers for Microstep Operation ....................................................................................................... | 35 |  |
|  | 9.4 Administration of the different modes of operation and output control.............................................. | 38 |  |
| 10 The PID Controller................................................................................................................................... | 10 The PID Controller................................................................................................................................... | 41 |  |
| 10.1 General introduction ........................................................................................................................... | 10.1 General introduction ........................................................................................................................... | 41 |  |
| 10.1.1 Increasing stepping accuracy and stabilizing the position ............................................................. | 10.1.1 Increasing stepping accuracy and stabilizing the position ............................................................. | 41 |  |
| 10.2 Description of the registers of the PID controller.................................................................................. | 10.2 Description of the registers of the PID controller.................................................................................. | 42 |  |
| 11 Interrupt control and Interrupt Sources ................................................................................................... Overview..................................................................................................................... | 11 Interrupt control and Interrupt Sources ................................................................................................... Overview..................................................................................................................... | 46 |  |
| 12 TMC453 Register | 12 TMC453 Register | 48 |  |

## 1 Features

## General Features

- Seven stage command FIFO relieves host processor from all real-time requirements
- Step pulse generation from millihertz to megahertz
- Three 8 Bit DACs for direct microstep control of 2- and 3-phase stepper motors
- Optional pulse- and direction interface
- 8 Bit parallel interface / serial 2-wire interface
- Low Power 5V, 0.8µm CMOS process
- Direct  interfacing  to  industry  standard  power drivers
- Package:  PLCC68  (-PI)  /  CLCC68  (-CI)  or  dice (bare chip) (-D)
- Extended temperature range -25..+85°C

## Ramp Generation

- Automatic generation of S-shaped ramps
- Synthesis of ramps of any shape with constant, linear and parabolic segments
- Synchronization between multiple TMC453s
- Programmable interrupt events
- Control inputs for stop and slowdown

## 2 Introduction

## 2.1 Control of Stepper Motors

Stepper  motors  are  historically  used  in  applications,  where  a  positioning  to  preprogrammed  or  calculated positions  is  needed.  Examples  are  linear  and  rotational  axes  in  robots.  The  reason  for  using  stepper  motors  in these applications is that they work extremely precise without the necessity to use a control loop. Precautions have to be taken to avoid overloading the motor, e.g. by too fast movements or too high accelerations. In many of  these  applications  an  incremental encoder is coupled mechanically to the motor to measure the position or velocity or to detect failures.

New  applications  for  stepper  motors  have  the  demand  for  a  high  reliability  while  reducing  costs,  e.g.  the minimization of mechanical parts, which is possible because the stepper motor provides high torque without gear and  precise  positioning  without  feedback.  It  is  expected  that  stepper  motors  and  electronically  commutated motors will replace DC motors in many applications which incorporate DC motors today. The reduction in cost is possible  because  control  electronics  continues  to  get  less  expensive  while  costs  of  mechanic  parts  cannot  be reduced in such a dramatic way.

The TMC453 is a universal controller for stepper motors. It interfaces directly to a CPU and offloads the CPU from all time critical tasks.

After  setting  up  the  chip  with  a  number  of  control  parameters,  the  motor  can  be  controlled  by  simply programming  the  target  position  for  a  movement.  The  TMC453  automatically  drives  the  motor  with  smooth movement curves (ramps) to reduce mechanical stress and to avoid the loss of steps. Where necessary the CPU can control all phases of the movement itself.

## 2.2 Microstepping

A stepper motor has an inherent resolution given by the number of fullsteps per rotation. These positions are achieved by switching the coils on and off. In applications where a higher step resolution than the inherent step

## Sequencer

- Freely programmable halfstep, fullstep and microstep patterns
- Supports 2-, 3- ,4- and 5-phase stepper motors with unipolar or bipolar control
- Sine  generator  for  up  to  256  microsteps  per fullstep
- Intelligent motor current control
- 128X8 RAM for user defined microsteps adapted to the motor characteristics
- Direct  output  of  the  velocity  value  for  servo motor control

## Incremental Encoder

- Supports 2-phase incremental encoders for position control and feedback control loop

## Feedback controlled motion

- Stabilization against varying motor loads
- Exact position control via incremental encoder

resolution or its double, the halfstep resolution, is required, a control scheme called microstepping can be used. It allows a positioning of the motor between the full (or half) steps. Therefore the coils of the motor are driven by weighed currents. In principle, a sine-wave driving scheme would be sufficient, but since the characteristics of most motors are not linear, it is desirable to be able to program the current patterns for a number of microsteps between each two fullsteps. Using microstepping can also be necessary to reduce the abruptness of the change between two full-/halfstep positions.

A stepper motor is very sensitive to static and changing loads in microstep positions. In cases where microstepping is used to improve the accuracy of positioning, a feedback control system using a position encoder reduces the need for adjustment of the microstepping table and minimizes the effect of varying loads. The TMC453 contains a programmable filter to build a PID-(Proportional-Integral-Differential) regulator for position stabilization.

## 2.3 More precision using motor current control

In most of today's applications based on stepper motors, the motors are driven with the full current, independent of the torque actually needed. This not only wastes energy, reduces lifetime of electronical and mechanical parts, but also reduces precision because of the thermal expansion of the mechanical parts.

Since the torque of a stepper motor is a function of the coil current, the required current depends on load and acceleration. The TMC453 supports an effective means to reduce power consumption: It monitors acceleration and speed to adjust the motor current according to a user defined table. TMC453 users have reported a dramatic reduction of thermal problems.

## 2.4 Conclusion

The TMC453 is an efficient and inexpensive motor controller. It integrates the complete control function set to drive all kinds of stepper motors and directly interfaces to power drivers. Further on it integrates interfaces and the logic to control DC servo motors. Programming of the TMC453 is easy, because it integrates all time critical features  in  hardware.  Only  a  few  parameters  have  to  be  programmed  to  adapt  the  TMC453  to  a  given application. Then the TMC453 does all the positioning by just programming the desired target position and motor velocity.  The  TMC453  provides  the  ultimate  function  set  to  get  the  highest  possible  resolution  without  the necessity for feedback while also integrating the complete logic for feedback control without processor overhead.

Figure 2-1: System environment of the TMC453

<!-- image -->

Depending on the requirements the TMC453 can be programmed via a serial or a parallel interface. It provides an efficient synchronization mechanism to control multiple motors synchronously.

This large set of features is controlled via 84 integrated registers. While this may seem to be a large number of function,  control  and  status  registers,  only  4  registers  have  to  be  programmed  to  start  an  automatic  ramp function.

## 3 Block diagram

The TMC453 is built in a modular way. Every module realizes a defined set of functions. Only the modules which are needed for an application have to be programmed.

Figure 3-1: Block diagram of the TMC453's modules

<!-- image -->

## 4 Electrical data of the TMC453

## 4.1 Pinout

Pin 1 is marked by a dot on the package and is in the middle of the flattened side.

| Pin | PLCC68 | In/Out | Description |
| - | - | - | - |
| NRES | 10 | I | Reset (inverted) |
| ALE | 11 | I | Address Latch Enable (1=Address valid) |
| NOE | 12 | I | Output Enable (inverted) |
| NCS | 13 | I | Chip Select (inverted) |
| AD0-AD7 | 14-17, 20-23 | I/O | Bidirectional Address-/Data bus |
| NWE_SCL | 24 | I | Write Enable (inverted) / Serial Clock |
| SDA | 25 | I/O | Serial Data (O.C.) |
| SERIAL_EN | 26 | I | Serial Enable (reset-option) |
| INT | 27 | O | Interrupt Output (polarity programmable) |
| DAC0OUT | 29 | O | Output of DAC 0 |
| DAC0RN | 30 | I | Negative reference input of DAC0 |
| DAC0RP | 31 | I | Positive reference input of DAC0 |
| DAC1OUT | 32 | O | Output of DAC 1 |
| DAC1RN | 33 | I | Negative reference input of DAC1 |
| DAC1RP | 34 | I | Positive reference input of DAC1 |
| DAC2OUT | 35 | O | Output of DAC 2 |
| DAC2RN | 36 | I | Negative reference input of DAC2 |
| DAC2RP | 37 | I | Positive reference input of DAC2 |
| REFOUT | 38 | O | Output of Reference Voltage Source |
| REFIN | 39 | I | Input of Reference Voltage Amplifier |
| MC0,MC1 | 44,45 | O (8mA) | Digital Control of Motor Current |
| STO0-STO9 | 46-50, 53-57 | O (8mA) | Digital Motor Control Outputs for full-/half step patterns sine waves and velocity values |
| DIR_OUT | 60 | O (8mA) | Direction Output |
| STEP_OUT | 61 | O (8mA) | Step Impulse Output (1 clock high on change of position) |
| CHN | 62 | I (S) | Null-Signal of Incremental Encoder |
| CHA | 63 | I (S) | Channel A of Incremental Encoder |
| CHB | 64 | I (S) | Channel B of Incremental Encoder |
| NSTOPL | 65 | I (S) | End Switch Left |
| NSTOPR | 66 | I (S) | End Switch Right |
| NSLDL | 67 | I (S) | Slowdown Switch Left |
| NSLDR | 68 | I (S) | Slowdown Switch Right |
| CLKIN | 3 | I | System Clock |
| TEST_SE | 4 | I | Test Enable (activates scan test, switches analog part off) Tie this input to GND for operation! |
| RAMP_ SQUARE | 5 | O (8mA) | Symmetrical Step Impulse Output |
| DIR_IN | 6 | I | External Step Input: Direction |
| STEP_IN | 7 | I | External Step Input: Pulse (edge triggered, min. pulse length 1 clock) |
| SYNCIN | 8 | I | Synchronization Input for Command FIFO |
| SYNCOUT | 9 | O | Synchronization Output for Command FIFO |
| VCC | 1,18,43,51,58 |  | Digital Supply 5V |
| GND | 2,19,42,52,59 |  | Digital Ground |
| VDDA | 40 41 |  | Analog Supply 5V |
| VSSA |  |  | Analog Ground |

(S) are Schmitt-Trigger inputs

## 4.2 Absolute Maximum Ratings

DC Supply Voltage

-0.3V ≤ VDD ≤ 7V

DC Voltage on any Pin

VSS -0.3V ≤ Vin ≤ VDD+0.3V

Input Current

≤ 10mA

Output Current

≤ 50mA

ESD Voltage on any Pin

1000V

Max. Junction Temperature

≤ 150°C

Storage Temperature

-65°C ≤ 150°C

## Recommended Operating Conditions / Typical Characteristics

|  | Min | Typ | Max | Units |
| - | - | - | - | - |
| Digital Supply Voltage VCC Analog Supply Voltage Tamb Operating Frequency Supply Current f=0 MHz Supply Current | 4.5 | 5.0 12 3 25 | 5.5 5.5 16 | V V °C |
| VDD | 4.5 | VCC |  |  |
|  | -25 | +25 | +85 |  |
|  | 0 |  |  | MHz |
|  |  |  |  | mA |
|  |  |  |  | mA |
| f=10MHz |  |  |  |  |

## 4.3 Analog functions

The TMC453 contains an analog part integrating three DACs buffered by operational amplifiers and a reference voltage source which can be programmed via an external resistive divider. The reference inputs of all DACs are accessible separately. This allows different functions to be realized, for example current control for a two phase motor, by supplying the reference inputs of DAC 0 and DAC 1 with the output voltage of DAC 2.

## 4.4 Digital part

TTL DC Characteristics (VDD 5V ± 10 %; -25°C ≤ TA ≤ 85°C)

|  | Min | Typ | Max | Units |
| - | - | - | - | - |
| Input Low Level Input High Level Switching Threshold Schmitt Trigger Neg. VDD=5.0V Schmitt Trigger Pos. VDD=5.0V Schmitt-Trigger Hysteresis Output Low Level, I=4mA (resp. I=8 mA) Output High Level, I=-4mA (resp. I=-8 mA) Input Current High Impedance Current (GND to VDD) Output Short Circuit Current VDD =5.5V | 0 2.0 1.2 3.0 4.0 |  | 0.8 | V |
|  |  |  | 5.5 | V |
|  |  | 1.5 |  | V |
| Threshold |  |  | 1.8 | V |
| Threshold |  |  | 3.7 | V |
|  |  | 1.8 |  | V |
|  |  |  | 0.4 | V |
|  |  |  |  | V |
|  |  | ± 1 |  | µA |
|  |  |  | 10 | µA |
|  |  |  | 50 | mA |
| Input Capacitance |  | 2 |  | pF |

## 4.5 Characteristics of the analog components of the TMC453

<!-- image -->

Figure 4-1: Analog components of the TMC453.

| OP AMP | Min | Typ | Max | Units |
| - | - | - | - | - |
| Offset | -10 |  | +10 | mV |
| Amplification |  | 113 |  | dB |
| Bandwidth |  | 1.4 |  | MHz |
| Slew rate |  | 2.7 |  | V/µs |
| Current consumption |  | 0.63 |  | mA |
| Input voltage range | 0.2 | - | Vdd-0.7 | V |
| Output voltage range Rl=2.2kOhm | 0.2 |  | Vdd-0.7 | V |
| Bandgap Reference | Min | Typ | Max | Units |
| Output Voltage (REFIN = REFOUT) | 1.12 | 1.25 | 1.38 | V |
| Current Consumption |  | 100 |  | µA |
| Output Voltage Range | 1.25 |  | 4.3 | V |

DACOUT = (VRP-VRN)/256 * dac\_data + VRN

| DAC 8 | Min | Typ | Max | Units |
| - | - | - | - | - |
| Differential nonlinearity |  | ± 0.25 |  | LSB |
| Integral nonlinearity |  | ± 0.5 |  | LSB |
| Offset Voltage |  | ± 0.25 |  | LSB |
| Reference Impedance | 6.7 | 8 | 10.4 | k Ω |
| Power Supply Range Vrefp-Vrefn =1V | 4.5 | 5 | 5.5 | V |
| Power Supply Vrefp-Vrefn =1V |  | 0.15 |  | mA |
| Power Consumption |  | 0.65 |  | mW |
| Output Resistance |  | 21 |  | k Ω |
| Settling Time |  |  | 1 | µs |

Vout = (VRP-VRN)/256 * dac\_data + VRN

| Typical performance of analog outputs in sample application | Min | Typ | Max | Units |
| - | - | - | - | - |
| Output voltage range Vout | 0.25 |  | Vdd-0.7 | V |
| Integral nonlinearity |  | ± 0.5 |  | LSB |
| Offset Voltage |  | ± 20 |  | mV |
| Reference Impedance | 6.7 | 8 | 10.4 | k Ω |

## Hints for the design of the supply:

The pins VSSA and GND should be connected directly near the case of the TMC453. The analog supply voltage and the digital supply voltage should not deviate more than about 1V in operation.

## Note on the usage of the reference voltage source:

Use a voltage divider with a total resistance of typical 10 to 100k Ω to set the voltage at the reference output. Vout = Vref * (R1+R2) / R2

<!-- image -->

## Note on the usage of the analog outputs:

The output voltage range of the TMC453 is limited by the integrated operational amplifiers to about 0.2V to 4.3V. When the (lower) offset voltage range in an application is critical, e.g. for precise micro step applications, the reference voltage should be chosen as high as possible (ca. 3 - 4.3V), to minimize this effect. To remove the offset voltage completely, the lower reference of the DACs can be raised to 0.2 - 1V. This voltage then has to be used  as  lower  reference  for  the  motor  drivers  or  can  be  externally  subtracted  from  the  output  voltage,  for example using an operational amplifier as analog adder.

The integrated operational amplifiers are not suitable for driving long cables. Large capacitive loads should be isolated using a series resistor.

## 5 The Bus interface

The TMC453 has got both a parallel interface with multiplexed address/data bus and a serial 2-wire interface to allow  communication  with  a  host  processor.  The  parallel  interface  can  either  be  directly  connected  to  a  host processor or can be driven via port lines. The serial interface also allows operation of other circuits on the same bus. Which interface is enabled is decided by the polarity of the SERIAL\_EN pin during a chip reset. The polarity of SERIAL\_EN is latched with the rising edge at the /RES pin.

## 5.1 Parallel Interface

The parallel  interface  allows  direct  connection  to  processor  systems  with  multiplexed  address/data  bus  like  the 8051  series.  It  is  important  to  make  sure  that  the  TMC453  is  clocked  fast  enough  to  satisfy  the  access  time requirements of the processor. For non-multiplexed processor systems it is possible to decode the TMC453s ALE signal  on  one  address of the CPUs address space and the TMC453s /CS on the following address. This allows write accesses to the TMC453 using two subsequent writes and read accesses using a write access to the address register and a subsequent read access to the data register.  Another possibility is control of the TMC453 using 11 I/O ports. This is especially recommended when many TMC453s are controlled by one processor or the distance between host CPU and TMC453 is large.

<!-- image -->

<!-- image -->

Figure 5-1: Timing of the parallel interface

| Symbol | Meaning | Min | Max |
| - | - | - | - |
| t ALE | ALE active time | 30 ns | - |
| t WECSL | Write enable valid to CS active or ALE inactive (whichever comes last) | 10 ns | - |
| t AH | Address hold time after ALE inactive | 10 ns | - |
| t W | Write time. A write occurs during the overlap of an active CS, active WE and inactive ALE. | 1 t clk + 10 ns | - |
| t WDH t WREC | Write data hold time after Write end Write recovery time. Time from write access end to next | 10 ns 2 t clk | - - |
| t RDV | Write / Read access Read access time. Time from read start to valid data out. A read occurs during the overlap of an active CS, inactive WE and inactive ALE. | - | 3 t clk +20 ns |
| t RREC | Read recovery time. Time from read access end to next | 1 t clk | - |
| t RHZ | write / read access Output tristate time (from CS, WE, OE or ALE) | 0 ns | 10 ns |

1) t clk is the length of one clock period at the clock input of the TMC453, t clk &gt;= 80 ns (t.b.d.)

## 5.2 Serial Interface

The serial 2-wire bus allows data transfer rates of several 100kbit/s and addressing of up to 128 TMC453s using a simple  protocol.  It  uses  the  lines  SDA  and  SCL  (pin  NWE\_SCL).  The  protocol  can  be  simply  implemented  in software while hardware interfaces are available also. In this mode the address/data pins AD1 to AD7 select the serial address of the TMC453. The remaining pins of the parallel interface are not used and should be connected to a defined voltage (/CS inactive). The serial lines SCL and SDA are internally filtered over three system clocks.

The internal address counter is incremented after every access.

| Symbol | Meaning | Min | Max |
| - | - | - | - |
| t SCL t | SCL high / low time | 5 t clk | - |
| SUSS | Start / Stop condition data setup time | 5 t clk | - |
| t HSS | Start / Stop condition data hold time | 5 t clk | - |

1) t clk is the length of one clock period at the clock input of the TMC453

## Serial Bus Data Transfer Sequence

Figure 5-2: Data transfer on the serial bus

<!-- image -->

The data line SDA is a bi-directional open-drain port. An external pullup resistor with a value of some kilo ohms is required for operation. During data transmission the logic level on SDA is only allowed to changed, when the level on SCL is low. Changes during the high-phase of SCL are reserved for start and stop conditions.

The clock line SCL is only used as input for the synchronization of the data bits.

<!-- image -->

a

..

.

Figure 5-3: Telegram on the serial bus

## 6 Description of the COMMAND FIFO

## 6.1 Accessing the TMC453

The TMC453 contains a set of registers with a width of up to 32 bits. Its bus interfaces transfer data in portions of 8 bits. To allow the access to 32 bit values, the TMC453 internally uses a 32 bit bus architecture. When accessing registers, which are wider than one byte, the new value is transferred into the internal register whenever the most significant byte is written. Therefore, the host processor has to write the bytes in ascending order, e.g. the least significant byte (lowest address) first. When using the serial bus interface this is already implied by the automatic address increment. Accordingly, when reading registers with a width of more than one byte, the least significant byte has to be read first. Whenever the first byte of a register is read, the complete register is copied into an internal latch, which is read on the subsequent accesses to the higher bits of the register. Thus it is guaranteed that the values are consistent.

## Reset Values

All registers contain 'all bits cleared' after reset, unless stated differently. All functions which can be enabled by register bits are enabled by a 'one-' bit.

## 6.2 General functionality

This  module  controls  all  real  time-critical  functions  in  the  TMC453.  These  are  especially  the  functions  for  the generation  of  velocity  ramps,  as  well  as  the  control  of  motor  parameters,  which  could  have  to  be  altered  in different segments of a ramp. The system's microprocessor writes commands into the command FIFO which are executed sequentially whenever the preceding command is finished. The commands consist each of a number of actions  and  a  condition  for  the  termination.  When  the  condition  is  met,  the  TMC453  continues  with  the execution of the next command at once. In fact the execution time is only three clock cycles, so that typically a number of values can be changed between each two motor steps.

## 6.3 Description of the registers of the COMMAND FIFO

| fifo_command: 32 Bit (address: 0x00h) | fifo_command: 32 Bit (address: 0x00h) |  |
| - | - | - |
| Bit | Term | description |
| 0..31W | FIFO_COMMAND | Entry of new commands into the FIFO |
| 0..31 R | ACTIVE_COMMAND | Readout of the command currently in execution |

## 6.3.1  FIFO Commands

The Command FIFO interprets a 32 bit wide command word in each execution step. The command can either consist of a 16 bit wide operation code and up to 16 data bits, or of an 8 bit wide operation code and up to 24 data  bits.  24  data  bits  are  used  for  position  registers  and  time  limit.  The  code  in  byte  0  of  the  command determines  the  type  (width  of  the  argument  and  opcode).  Commands  can  only  write  to  registers.  Reading registers is possible via separate read-registers.

Figure 6-1: FIFO-Command types

<!-- image -->

## Structure of the two command types

| Command Type | FIFO Byte 3 (Bit 31..24) | FIFO Byte 2 (Bit 23..16) | FIFO Byte 1 (Bit 15..8) | FIFO Byte 0 (Bit 7..0) |
| - | - | - | - | - |
| 24 Bit value | Value3 [23..16] | Value3 [15..8] | Value3 [7..0] | Control [7..0] |
| 16 Bit value | Value2 [15..8] | Value2 [7..0] | Extended Control [15..8] | Control [7..0] |

The parameters associated with Value2 / Value3 are adjusted with the LSB at the least significant bit position. It is always necessary to write the complete 32 bit entry, the most significant byte as last value.

## Components of the Command code, lower byte

| Control [0..7] | Control [0..7] |  |
| - | - | - |
| Bit | Term | Description |
| 0..3 | Command Opcode | Operation code (s. table) |
| 4 | WAIT_ON_SYNC | When set: This command is not executed before SYNC_IN has got the polarity which is defined by Bit 5 (SYNC_POLARITY) |
| 5 | SYNC_POLARITY | Polarity of SYNC_IN for the WAIT_ON_SYNC function |
| 6 | COPY_REG_INT | When this flag is set, the following actions are done, when execution of the command is started: 1. The actual values of the ramp registers are copied to a set of holding registers 2. A FIFO-Interrupt is generated |
| 7 | FIFO_OVERRIDE | When this bit is set in a command, all previous FIFO entries which write values are executed at once, while all ramp commands are skipped and the waiting conditions are ignored. Then the new command is executed. This bit is interpreted at once when writing to the FIFO |

## Command Opcodes for bits 0..3

| Command | Opcode | Description |
| - | - | - |
| PRP | 0000 | Start parabolic ramp : In this type of ramp the acceleration RAMP_ACT_ACCEL is increased continuously by the value FIFO_BOW, while the velocity RAMP_ACTVEL is increased continuously by the resulting acceleration value. Necessary precondition: FIFO_BOW, FIFO_A_NOM and FIFO_V_NOM are set Termination conditions: FIFO_A_NOM reached, FIFO_V_NOM reached, FIFO_POS_END reached or FIFO_T_LIM reached |
| LRP | 0001 | Start linear ramp : The acceleration ACT_ACCEL is constant and is added continuously to the velocity ACTVEL. Necessary precondition: ACT_ACCEL and FIFO_V_NOM are set Termination conditions: FIFO_V_NOM reached, FIFO_POS_END reached or FIFO_T_LIM reached |
| CRP | 0010 | Constant ramp (constant velocity): The velocity is not changed. Necessary preconditions: The desired velocity value is set Termination conditions: FIFO_POS_END reached or FIFO_T_LIM reached |
| ARP | 0011 | Start automatic ramp : The motor is driven to its target position using and S-shaped ramp. Necessary preconditions: ACTVEL=0; FIFO_BOW, FIFO_A_NOM and FIFO_V_NOM are set Termination conditions: FIFO_POS_END reached (always enabled) or FIFO_T_LIM reached Note: When a different ramp function was active before, you should set the mode CRP and set ACTVEL=0 before starting an automatic ramp. |
| SET_ANA | 1000 | Setting analog registers: The register is specified by the Extended Control-ANA command code. |
| SET_RMP | 1010 | Setting parameters of the ramp generator: The register is specified by the Extended Control command code. |
| SET_TLIM | 1100 | Setting a time limit: (8 bit command with 24 bit parameters) FIFO_T_LIM = Value3 The time limit register is loaded with the specified value. |
| SET_POS_ ACT | 1101 | Setting the position counter: (8 bit command with 24 bit parameters) POS_ACT = Value3 POS_ACT is loaded with the new value |

| SET_POS_ END | 1110 | Setting the target position: (8 bit command with 24 bit parameters) POS_END = Value3 POS_END is loaded with the new value. |
| - | - | - |
| NOP | 1111 | No operation resp. no change of the ramp mode: This opcode does not change the operation mode. The other command bits are evaluated as in a 16 bit wide opcode. |

Structure of the Command code, upper byte, only with 16 bit command code, except with SET\_ANA command

With 8 bit command code the previous settings of the bits 12..15 are maintained.

| Extended Control [8..15] | Extended Control [8..15] |  |  |  |
| - | - | - | - | - |
| Bit | Term | Description | Description | Description |
| 8..11 | Register Write Command Code | The parameters selected with these bits are loaded with the value which is given as Value2: | The parameters selected with these bits are loaded with the value which is given as Value2: | The parameters selected with these bits are loaded with the value which is given as Value2: |
|  |  | 0000: FIFO_A_NOM | = Value2 | (14 Bit signed) |
|  |  | 0001: FIFO_V_NOM | = Value2 | (14 Bit signed) |
|  |  | 0010: ACTACCEL | = Value2 | (14 Bit signed) |
|  |  | 0011: ACTVEL | = Value2 | (14 Bit signed) |
|  |  | 0100: FIFO_A_SLD | = Value2 | (13 Bit unsigned) |
|  |  | 0101: FIFO_V_SLD | = Value2 | (13 Bit unsigned) |
|  |  | 0110: FIFO_BOW | = Value2 | (14 Bit signed) |
|  |  | 0111: FIFO_PRE_DIV4 | = Value2 | (4 Bit) |
|  |  | 1110: FIFO_MISC_CTRL = Value2 (2 Bit) (see Ramp Generator description) 1111: Do not change any parameters The values have to be right adjusted with the width given in parentheses. | 1110: FIFO_MISC_CTRL = Value2 (2 Bit) (see Ramp Generator description) 1111: Do not change any parameters The values have to be right adjusted with the width given in parentheses. | 1110: FIFO_MISC_CTRL = Value2 (2 Bit) (see Ramp Generator description) 1111: Do not change any parameters The values have to be right adjusted with the width given in parentheses. |
| 12 | END_BY_POS | Only when this flag is set, the current command can be terminated by reaching the target position. When cleared, this termination condition is switched off. This flag has no influence | Only when this flag is set, the current command can be terminated by reaching the target position. When cleared, this termination condition is switched off. This flag has no influence | Only when this flag is set, the current command can be terminated by reaching the target position. When cleared, this termination condition is switched off. This flag has no influence |
| 13 | END_BY_TIME | Only when this flag is set, the current command can be terminated when the time limit is reached. | Only when this flag is set, the current command can be terminated when the time limit is reached. | Only when this flag is set, the current command can be terminated when the time limit is reached. |
| 14 | SYNC_OUT_VAL | This bit controls the polarity of the synchronization output. | This bit controls the polarity of the synchronization output. | This bit controls the polarity of the synchronization output. |
| 15 | CLEAR_TIMER | When this bit is set, the time counter is set to zero upon command begin. | When this bit is set, the time counter is set to zero upon command begin. | When this bit is set, the time counter is set to zero upon command begin. |

Structure of the command code, upper byte, only with SET\_ANA command

| Extended Control [8..15] | Extended Control [8..15] |  |  |  |
| - | - | - | - | - |
| Bit | Term | Description |  |  |
| 8..11 | SET_ANA Register Write Command Code | The parameters of the analog controller selected by these bits are loaded with the value which is given as Value2: | The parameters of the analog controller selected by these bits are loaded with the value which is given as Value2: | The parameters of the analog controller selected by these bits are loaded with the value which is given as Value2: |
|  |  | 0000: FIFO_A_COMP1 | = Value2 | (13 Bit unsigned) |
|  |  | 0001: FIFO_V_COMP1 | = Value2 | (13 Bit unsigned) |
|  |  | 0010: FIFO_A_COMP2 | = Value2 | (13 Bit unsigned) |
|  |  | 0011: FIFO_V_COMP2 | = Value2 | (13 Bit unsigned) |
|  |  | 0100: FIFO_IMOT0 | = Value2 | (8 Bit unsigned) |
|  |  | 0101: FIFO_IMOT1 | = Value2 | (8 Bit unsigned) |
|  |  | 0110: FIFO_IMOT2 | = Value2 | (8 Bit unsigned) |
|  |  | 0111: FIFO_IMOT3 | = Value2 | (8 Bit unsigned) |

## 6.3.2 Description of the status bits

| fifo_status: 14 bit r (address: 0x04h) | fifo_status: 14 bit r (address: 0x04h) |  |
| - | - | - |
| Bit | Term | Description |
| 0..2 | FIFO_ENTRIES | actual number of FIFO entries (0..7), 0=FIFO empty |
| 8 | A_NOM_REACHED | nominal acceleration reached |
| 9 | V_NOM_REACHED | nominal velocity reached |
| 10 | POS_END_REACHED | target position reached |
| 11 | AUTO_ACTIVE | automatic ramp active |
| 12 | STOP_CONDITION | Stop condition has occurred (Flag is cleared upon read of this register) |
| 13 | SLD_CONDITION | Slowdown function is active (caused by a SLD pin) (Flag is cleared upon read of this register) |

| fifo_input_status: 5 Bit r (address: 0x06h) | fifo_input_status: 5 Bit r (address: 0x06h) |  |
| - | - | - |
| Bit | Term | Description |
| 0 | SLD_RIGHT | right slowdown switch is active |
| 1 | SLD_LEFT | left slowdown switch is active |
| 2 | STOP_RIGHT | right brake switch is active |
| 3 | STOP_LEFT | left brake switch is active |
| 4 | SYNC_IN | polarity of external synchronization pin |

| fifo_port_func: 2 Bit r/w (address: 0x07h) | fifo_port_func: 2 Bit r/w (address: 0x07h) |  |
| - | - | - |
| Bit | Term | Description |
| 0 | ENABLE_STOP | Enable stop function via stop switches (Default: 1) |
| 1 | ENABLE_SLD | Enable function of the slowdown switches |

## 6.3.3  STOP and SLOWDOWN-functions

The  TMC453  supports  stop  switches  (pins  NSTOPL,  NSTOPR)  and  a  slowdown  function  (pins  NSLDL,  NSLDR). When an impulse occurs on the stop input which corresponds to the motor direction (increasing position value corresponds to right switch), the motor is stopped at once. This is done by setting the velocity value to zero and stopping the ramp function. The stop flag in the FIFO-Status register is set.

While  an  SLD  input  is  active,  the  ramp  generator  is  switched  to  linear  ramp  and  the  velocity  is  continuously decreased by the pre-programmed slowdown acceleration fifo\_a\_sld until the velocity fifo\_v\_sld is reached. The SLD  function  can  not  be  used  with  automatic  ramps.  When  an  automatic  ramp  function  was  active,  it  is terminated and the motor stops at once. The application environment of the TMC453 should be designed in a way, that the SLD input stays active for at least the time that the external host processor needs to switch off the previously active ramp function, e.g. by switching to a constant ramp. Short impulses on the SLD functions could lead to uncontrolled reactions - they have to be filtered, e.g. using an RC-network. It is advised to completely control the slowdown function via software, because interaction of the processor is required in most cases. This can be efficiently realized using the interrupt ability of the SLD pins.

Stop and SLD flag are automatically reset upon read of the FIFO status register.

## 6.3.4 Finding the Reference Position

The FIFO synchronization input SYNC\_IN can be efficiently used to perform as reference input for null position finding. This is possible using the synchronization condition: The motor drives a linear or constant ramp segment in the direction of the reference switch. The next command has got the WAIT\_ON\_SYNC and the COPY\_REG\_INT bits set together with FIFO\_OVERRIDE. The reference switch then triggers this command via SYNC\_IN. The latched ramp position now describes the exact position of the reference switch.

The reference position can also be found using the stop switches and the automatic stop function: First do a rough search for the stop switch using a high velocity. Then, drive the motor out of the switch again and go back to the switch using a constant ramp with the motors start-/ stop velocity and with stop function enabled. As soon as the motor is stopped, you can set the actual position to zero.

## 6.3.5  Programming example for the FIFO

The  following  example  shows  how  to  program  the  TMC453  to  start  an  automatic  ramp  in  positive  direction driving a 2 phase stepper motor in sine step mode. The codes for the control registers are shown in binary form (%).

```
1. Switch off the sequencer: seq_config Byte0 = %00000000, Byte1 = %00000000 2. Program sinestep and switch on the sequencer: seq_config Byte0 = %10001100, Byte1 = %00000101 3. Program the pre-divider for the desired step frequency range, e.g. FIFO_PRE_DIV4 = 8 using the FIFO command SET_RMP: FIFO-Command Byte0 = %00001010, Byte1 = %00000111, Byte2 = 8, Byte3 = 0 4. Program the bow parameter, e.g. FIFO_BOW = 5: FIFO-Command Byte0 = %00001010, Byte1 = %00000110, Byte2 = 5, Byte3 = 0 5. Program the acceleration parameter, e.g. FIFO_A_NOM = 100: FIFO-Command Byte0 = %00001010, Byte1 = %00000000, Byte2 = 100, Byte3 = 0 6. Program the velocity parameter, e.g. FIFO_V_NOM = 6000 = 0x1770: FIFO-Command Byte0 = %00001010, Byte1 = %00000001, Byte2 = 0x70, Byte3 = 0x17 7. Program the target position, e.g. POS_END = 70000 = 0x011170 using the FIFO command SET_POS_END: FIFO-Command Byte0 = %00001110, Byte1 = 0x70, Byte2 = 0x11, Byte3 = 0x01 8. Start the automatic ramp via FIFO command ARP without modification of further parameters: FIFO-Command Byte0 = %00000011, Byte1 = %00001111, Byte2 = 0, Byte3 = 0
```

## 7 The Ramp Generator

## 7.1 General Description

The ramp generator can generate velocity ramps (velocity over time) with constant velocity, constant acceleration and  linear  rising  acceleration.  This  allows  the  generation  of  step-less  and  smooth  ramps  to  avoid  the  motor loosing steps at the joints of each two curve segments. The so called S-curve can be generated automatically. It has got several advantages compared to the trapezoidal ramps which are commonly used for positioning tasks.

## 7.2 Principle of Operation

In  principle  the  ramp  generator  is  a  cascade  of  three  integrators  (Figure  7-1).  All  integrators  work  with  the frequency f ramp , which is divided from the clock frequency via a divider ( fifo\_pre\_div ) which can be programmed in powers  of  two.  The  same  frequency  is  used  to  derive  the  step  frequency  of  the  motor.  The  first  integrator generates a linear change of the acceleration for parabolic curves. It adds up the 14 bit wide parameter fifo\_bow in every time step to the 22 bit wide acceleration register ( ramp\_actaccel ).  The integrator is stopped as soon as the pre-programmed value for the nominal acceleration ( fifo\_a\_nom ) is reached. The velocity value is generated using the same mechanism: The 22 bit wide velocity integrator adds up the upper 14 bits of the acceleration value in every time step until the nominal velocity ( fifo\_v\_nom ) is reached.

The  TMC453  avoids  overflows  of  the  integrators  by  stopping  the  integration  if  the  next  addition  step  would exceed the preprogrammed nominal values. Thus it is important to always choose correct nominal values to stop integration.

To  yield  a  finer  step  resolution,  the  input  values  of  the  integrators  are  shifted  to  the  right  by  8  bits.  This corresponds to a division by 256.

The velocity value ( ramp\_actvel ) calculated by the integrator chain feeds a programmable pulse generator, which generates one impulse for every motor step. The frequency of this pulse generator can be calculated as follows:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

full step frequency = micro step frequency (f ) / microstep count step f clk : external clock frequency of the TMC453 v: actual 14 bit velocity value, signed (-8191..8191)

## Operation frequency of the ramp generator

The calculation of the actual velocity and acceleration values as well as the time counter work with a frequency which is controlled by the pre-divider (f ramp ):

<!-- formula-not-decoded -->

All  settings  of  the  ramp  generator  are  controlled  via  the  command  FIFO.  The  corresponding  registers  and commands are listed in the chapter on the command FIFO.

Figure 7-1: Schematic of the ramp generator

<!-- image -->

Registers of the ramp generator

| Address | Term | Width | Description |
| - | - | - | - |
| 0x40 | latch_ramp_params | 0 (w) | A write access to this register causes all relevant data of the ramp generator to be copied to the ramp-holding registers. (This is the same as the execution of a command with the bit COPY_REG_INT set) |
| 0x41 | ramp_status | 8 (r) | Holding register for the state of the ramp generator |
| 0x44 | ramp_time_cnt | 24 (rw) | Internal ramp time reference (counts ramp generator clocks) (On read access: value of the holding register) |
| 0x48 | ramp_actvel | 22 (r) | Holding register for velocity value (s. rounding *) |
| 0x4C | ramp_actaccel | 22 (r) | Holding register for acceleration value (s. rounding *) |
| 0x50 | ramp_pos_act | 24 (r) | Holding register for position counter (actual value) |
| 0x60 | fifo_a_nom | 14 (r) | Nominal acceleration for ramp generation |
| 0x62 | fifo_v_nom | 14 (r) | Nominal velocity for ramp generation |
| 0x64 | fifo_a_sld | 13 (r) | Acceleration for slowdown operation |
| 0x66 | fifo_v_sld | 13 (r) | Final velocity for slowdown operation |

| 0x68 | fifo_bow14 | 14 (r) | Ascent of acceleration (bow parameter) for ramp generation |
| - | - | - | - |
| 0x6A | fifo_a_comp1 | 13 (r) | Acceleration compare value for automatic motor current control (MC0, MC1,AOUT2) |
| 0x6C | fifo_v_comp1 | 13 (r) | Velocity compare value for automatic motor current control (MC0, MC1, AOUT2) |
| 0x6E | fifo_a_comp2 | 13 (r) | Acceleration compare value for automatic motor current control (MC0, MC1, AOUT2) |
| 0x70 | fifo_v_comp2 | 13 (r) | Velocity compare value for automatic motor current control (MC0, MC1, AOUT2) |
| 0x74 | fifo_pre_div4 | 4 (r) | Pre-divider for ramp generator (division in powers of two) |
| 0x75 | fifo_imot0 | 8 (r) | Output value for analog output AOUT2 for automatic ramp-dependant current control with 0 exceeded compare values |
| 0x76 | fifo_imot1 | 8 (r) | Output value for analog output AOUT2 for automatic ramp-dependant current control with 1 exceeded compare value |
| 0x77 | fifo_imot2 | 8 (r) | Output value for analog output AOUT2 for automatic ramp-dependant current control with 2 exceeded compare values |
| 0x78 | fifo_imot3 | 8 (r) | Output value for analog output AOUT2 for automatic ramp-dependant current control with 3 or 4 exceeded compare values |
| 0x79 | fifo_misc_ctrl | 2 (r) | Flag for PID controller (bit 1) and flag for control based on the measured velocity (bit 0) |
| 0x7C | fifo_t_lim | 24 (r) | Time limit for execution of the actual FIFO-command |
| 0x80 | fifo_pos_end | 24 (r) | End position for ramp segment |

## (*) Rounding of the 22 bit wide values in ramp\_actvel and ramp\_actaccel :

For all internal calculations the values in the 22 bit wide velocity and acceleration registers are rounded to 14 bit signed  values.  The  internal  rounding  algorithm  rounds  into  the  direction  of  the  next  number  with  a  higher absolute value when the least significant 8 bits have got a value between 0x80 and 0xFF for positive numbers, respectively between 0x7F and 0x00 for negative numbers.

## Hint:

When reading the two's-complement signed numbers from the TMC453 into the host processor, please note, that they have to be sign-extended before using in 16 or 32 bit arithmetic.

| Ramp_status: 7 Bit r (address: 0x41h) | Ramp_status: 7 Bit r (address: 0x41h) |  |
| - | - | - |
| Bit | Term | Description |
| 0 | SLD_RIGHT | Right slowdown switch active |
| 1 | SLD_LEFT | Left slowdown switch active |
| 2 | STOP_RIGHT | Right stop switch active |
| 3 | STOP_LEFT | Left stop switch active |
| 4 | A_NOM_REACHED | Nominal acceleration reached |
| 5 | V_NOM_REACHED | Nominal velocity reached |
| 6 | POS_NOM_REACHED | Target position reached |
| 7 | AUTO_ACTIVE | Automatic ramp generation active |

## 7.3 Programming the Ramp generator

## 7.3.1  Automatic Ramp generation

Before  starting  a  ramp,  the  necessary  parameters  of  the  ramp  generator  have  to  be  programmed.  For  an automatic  ramp  (Figure  7-2)  for  example,  the  parameters fifo\_bow , fifo\_a\_nom , fifo\_v\_nom ,  and  the  target position fifo\_pos\_end have to be programmed. It is very important to select the signs of all parameters correctly: For  example  consider  the  motor  driving  in  negative  direction  (decreasing  position)  -  then  all  ramp  parameters have to be set to negative values. Further the automatic ramp generator does not start if the actual velocity is different from zero.

Figure 7-2: Automatically generated S-ramp

<!-- image -->

## Note: Terminating an automatic ramp

Should a mistake occur when programming the automatic ramp, e.g. the programmed velocity value is zero, it can only be terminated by writing a FIFO-command with the override-bit set (FIFO\_OVERRIDE) which sets the actual position  to  the  preprogrammed  target  position,  or  by  activating  one  of  the  other  ramp  types.  In  every  case termination of the automatic ramp clears the values for actual velocity and actual acceleration to zero leading to an abrupt stop of the motor.

To terminate an automatic ramp and slow down to zero in a controlled way, use the following programming sequence:

1. Write a command for a linear ramp (LRP) into the FIFO. (This command is not yet executed!)
2. Program an acceleration for slowing down to zero using a write to ACTACCEL command (mind the sign!).
3. Set the new nominal velocity (that is 0) using a write to FIFO\_V\_NOM command.
4. Now read the actual velocity and, (if it is not 0 anyway,) at once write it back to the actual velocity with the override bit (FIFO\_OVERRIDE) set using a linear ramp command (LRP) combined with write to ACTVEL.
5. Program  an  acceleration  of  zero  using  a  write  to  ACTACCEL  command,  to  signal  the  automatic  current control, that current can be reduced to standstill value after motor stop.

Now the TMC453 slows down to zero with the programmed acceleration. The command FIFO is empty as soon as the motor has stopped.

## 7.3.2  Programmed / Interactive Ramp generation

A number of applications requires the precise calculation of ramps, to reach certain coordinates on given points of time. An example is a plotter, where two axes have to be synchronized. In these cases the host CPU can program user defined ramps by constructing the desired curve shapes from bits of parabolic and linear ramps. Then it will be necessary to exactly control the number of steps driven in every ramp segment and to reprogram the ramp generator at the calculated positions before the next motor step is done. Because of the limited time between each  two  steps  the  TMC453  supports  a  programming  method  capable  of  real  time  reprogramming  using  its command FIFO: As soon as a preprogrammed condition is satisfied, the next command is fetched from the FIFO and executed. Some of the possible conditions are: Nominal velocity or nominal acceleration reached, position reached or time limit reached. To inform the host CPU, when the next command starts, it can issue an interrupt after each command. Further on a snapshot of all ramp registers can be triggered at the same moment.

Figure 7-3: User defined ramp

<!-- image -->

## 7.3.3 Synchronization of multiple TMC453s

The command FIFO allows the synchronization of multiple TMC453s on a ramp segment basis, e.g. to start all motors in the same moment. In a typical application the host processor would program all TMC453s with the necessary commands and then start execution of the commands via the synchronization inputs (SYNCIN). Each FIFO command can specify the polarity of the SYNCIN pin as pre-condition for its execution. To start the TMC453s without further interaction of the host processor, each command can also control the polarity of the SYNCOUT pin of the TMC453. Using an external AND-operation between all SYNCOUT pins to control all SYNCIN pins in a system, allows functions like all axes waiting for the slowest one, before the next ramp is started. A step wise synchronization can be achieved by clocking multiple TMC453s with the same clock or by interconnecting the STEP\_IN and STEP\_OUT pins in the desired way.

## Example for the programming of a ramp and FIFO usage:

| No. | No. of entries | Command |
| - | - | - |
| 1 | 0 | set fifo_a_nom (positive) |
| 2 | 0 | set fifo_bow (positive) |
| 3 | 0 | set fifo_v_nom |
| 4 | 0 | set fifo_pos_end |
| 5 | 1 | start parabolic curve with SYNCIN condition |
| 6 | 2 | set fifo_bow again (negative), Start linear movement |
| 7 | 3 | set fifo_a_nom to 0, start parabolic curve |
| 8 | 4 | set fifo_a_nom (negative), start constant phase |

---

Now set sync signal to start execution.

This example shows the programming of the first half of an S-curve.

## 7.4 Ramp adaptive motor current control

In many applications the stepper motor drives dynamic loads. Dynamic loads require a low static torque but a high torque when accelerating. To meet all requirements, the TMC453 is equipped with two compare registers for velocity control and two compare registers for acceleration control (fifo\_a\_comp1/2, fifo\_v\_comp1/2). The sum of the values exceeded in each moment is available as binary number at the outputs MC0/MC1 (limited to 0 to 3). At the  same  time  this  sum  is  used  as  a  pointer  to  one  of  four  IMOT  registers.  The  value  of  the  selected  IMOTRegisters  can  be  output to DAC2. This DAC can be used for control of the motor current by using the DAC2 output voltage as reference voltage for DAC0 and DAC1 in microstepping applications. A time dependant current control can be achieved using the timer commands of the command FIFO.

## 8 The Incremental Encoder Interface

## 8.1 General Description

This module decodes the signals of a digital incremental encoder (CHA,CHB,CHN) and provides a position register. Additional  function  registers  allow  position  comparison  of  ramp  position  (ramp  generator)  and  actual  position (encoder) to monitor the stepper motor, or to enable regulation via the integrated PID controller. An interrupt can be issued when the difference exceeds a user programmable maximum value. Further the encoder signals can be converted to pulse and direction signals.

Figure 8-1: Schematic of the Incremental Encoder Interface

<!-- image -->

## 8.2 Registers of the Incremental Encoder Interface

| enc_control: 7 bit rw (address: 0x10h) | enc_control: 7 bit rw (address: 0x10h) |  |
| - | - | - |
| Bit | Term | Description |
| 0 | CHN_POL | Selects the polarity of the CHN input. [1] : positive, [0]: negative |
| 1 | CLR_POS_CNT_CHN | Set: The next CHN signal sets ENC_COUNT to zero |
| 2 | LTH_POS_CNT_CHN | Set: The next CHN signal copies ENC_COUNT to LTH_POS |
| 3 | LTH_POS_CNT_IMD | ENC_COUNT is copied to LTH_POS at once (bit resets automatically) |
| 4 | ACT_POS_IS_NOM_POS | ENC_COUNT is loaded with the ramp position RAMP_POS_ACT at once (bit resets automatically) |
| 5 | LTH_POS_CNT_RAMP_PAR | ENC_COUNT will be copied to LTH_POS together with the ramp parameters (when bit COPY_REG_INT is set in a FIFO command). |
| 6 | DIR_POL | Defines the direction of the encoder signals. [1]: CHA->CHB, [0]: CHB->CHA |

| enc_portstat: 3 bit r (address: 0x11h) | enc_portstat: 3 bit r (address: 0x11h) |  |
| - | - | - |
| Bit | Term | Description |
| 0 | CHN | State of the input port CHN |
| 1 | CHB | State of the input port CHB |
| 2 | CHA | State of the input port CHA |

| enc_count: 24 bit rw (address: 0x14h) | enc_count: 24 bit rw (address: 0x14h) |  |
| - | - | - |
| Bit | Term | Description |
| 0- | ENC_COUNT | Actual value of the encoder counter |
| 23 |  |  |

| enc_holdreg: 24 bit r (address: 0x18h) | enc_holdreg: 24 bit r (address: 0x18h) |  |
| - | - | - |
| Bit | Term | Description |
| 0- | LTH_POS | Holding register for encoder counter ENC_COUNT |
| 23 |  |  |

| enc_prediv_cnt: 8 bit rw (address: 0x1Ch) | enc_prediv_cnt: 8 bit rw (address: 0x1Ch) |  |
| - | - | - |
| Bit | Term | Description |
| 0- | ENC_PRE_DIV_CNT | Pre-divider for incremental encoder (counts encoder signal changes) |

| enc_prediv_ratio: 8 bit rw (address: 0x1Dh) | enc_prediv_ratio: 8 bit rw (address: 0x1Dh) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 7 | ENC_PRE_DIV_RATIO | Pre-divider ratio for incremental encoder (maximum value of counter) Ratio: 1/1..1/256 |

| enc_deviation: 12 bit rw (address: 0x1Eh) | enc_deviation: 12 bit rw (address: 0x1Eh) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 11 | ENC_DEVIATION | Maximum deviation between ramp position counter and encoder position counter: ABS( ENC_COUNT - RAMP_POS_ACT ) ≤ ENC_DEVIATION . If the deviation is exceeded an interrupt is issued. |

## 9 The Sequencer

The sequencer generates the control signals required by the different types of stepper motors. Motor type and stepping type can be programmed freely. For the ease of use the typical control patterns for 2-, 3-, and 5-phase motors are  hardwired.  Additionally  the  user  can  define  any  required  step  pattern  with  a  length  of  up  to  128 patterns. In microstep mode two different operation modes are distinguished. Microstep operation can either use the built in sine generator (sinestep) to control the coil currents or the integrated 128x8 RAM for user defined waves. The sine generator generates sine and cosine functions with programmable frequency and amplitude. The microstep RAM (MSR) can store either user defined waves or user defined control patterns of both.

The following chapters detail the registers required for the control of each stepping mode and their usage.

## 9.1 Registers for Sinestep operation

| seq_sig_sin: 16 bit (address: 0x24) | seq_sig_sin: 16 bit (address: 0x24) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 15 | SINUS_ AMPLITUDE | Controls the amplitude of the sine wave. The signed value is given as a two's complement (7FFFh-8001h). The possible range is 3FFFh-C001h. Amplitudes larger than 3FFFh are clipped to 3FFFh. Reset value: 1FFFh |

| seq_sig_cos: 16 bit (address: 0x26) | seq_sig_cos: 16 bit (address: 0x26) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 15 | COSINUS_ AMPLITUDE | Controls the amplitude of the cosine wave. The signed value is given as a two's complement (7FFFh-8001h). The possible range is 3FFFh-C001h. Amplitudes larger than 3FFFh are clipped to 3FFFh. Reset value: 2FFFh |

| seq_reg_shift: 4 bit (address: 0x2E) | seq_reg_shift: 4 bit (address: 0x2E) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 3 | SINE_RESOLUTION | Controls the resolution of the sine wave. Reset value: 4h |

| seq_sine_offset: 8 bit (address: 0x3A) | seq_sine_offset: 8 bit (address: 0x3A) |  |
| - | - | - |
| Bit | Term | Description |
| 0- | SINE_OFFSET | Defines an optional DC-offset added to the sine and cosine wave. |

Sine and cosine amplitude are signed values in two's complement notation. The valid range is 16384 to -16384. Internally  the  sine  calculation  uses  a  range  of  32767  to  -32768 to check for overflows. When the result is an overflow, the value is clipped to 16384 resp. -16384. If the result is under maximum value again, the sine wave is continued.  To  generate  a  full  sine  wave,  the  square-sum  of  sine  register  ( seq\_sig\_sin )  and  cosine  register ( seq\_sig\_cos )  has  to  be  below  16384  squared  (SINUS\_  AMPLITUDE  +  COSINUS\_  AMPLITUDE ≤ 16384).  Figure  9-1 shows the valid parameter range of both registers.

The register seq\_sine\_offset allows the addition of a constant to both waves. When using the offset, the sum of the squares of the registers seq\_sig\_sin, seq\_sig\_cos and seq\_sine\_offset has to be less or equal to the squared maximum value (SINUS\_ AMPLITUDE² + COSINUS\_ AMPLITUDE² + SINE\_OFFSET ≤ 16384²).

The register seq\_reg\_shift controls the resolution of the sine wave.

Figure 9-1: Range for sine wave and cosine wave.

<!-- image -->

## 9.1.1  Programming the Sine Generator

The sine steps are calculated using the following equations:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

S n and C n are  sine-  and  cosine  amplitude of the sine wave and n the sequence of microsteps with n=1..Smax. Smax is the number of sine steps to be generated. k is the resolution control parameter, given by the register seq\_reg\_shift .

These equations are built from a digital differential equation. The three parameters S n , C n and k have an influence on this equation. With a fixed register width one has to calculate using a restricted resolution, so that different numbers of steps per wave result from rounding errors for different amplitudes.

Therefore the following rules should be obeyed when programming the sine generator:

The higher the amplitude is chosen, the better the sine resolution and the smoother the sine waves become. Resulting from the differential equation three different behavioral patterns of the sine generator can occur:

With the amplitude difference fulfilling [ maximum value ] ≥ S n -C n ≥ 2 k+1 , sine waves result.

Figure 9-2: Amplitude vs. step number. Sinusoidal  curve with k=1 and S n -C n = 255

<!-- image -->

The smaller the amplitude difference is, the coarser the wave becomes. Figure 9-3 shows clearly that the curves get coarser and that the number of steps for the full wave has increased slightly.

Figure 9-3: Amplitude vs. step number. Near sine curve with k=1 and S n -C n = 4

<!-- image -->

When the amplitude difference becomes too small (with 2 k+1 &gt;  S n -C n ≥ 2 k ), a  linear  rising  resp.  falling  curve results instead of the sine wave. Figure 9-4 shows this case.

Figure 9-4: Amplitude vs. step number. Linear Wave with k=1 and S n -C n = 3

<!-- image -->

If the amplitude difference becomes smaller than 2 k a constant wave results.

For a sinusoidal curve the following heuristical formula shows the calculation of the number of steps per wave:

<!-- formula-not-decoded -->

N is the number of steps in a full sine wave.

The full wave shown in Figure 9-2 thus has N = 2 3 +4+1 =13 steps.

| register value seq_reg_shift | number of steps per full wave |
| - | - |
| 1 | 13 |
| 2 | 26 |
| 3 | 51 |
| 4 | 100 |
| 5 | 197 |
| 6 | 406 |

Since the internal DACs have a resolution of only 8 bit, values of more than 5 for the s eq\_reg\_shift register do not lead to more sine steps, but, transferred to the motor, to a slower and smoother movement.

Output of the sine steps via the port:

In sine step operation the fullsteps for the control of the phase polarity are directly taken from the sine waves.

Figure 9-5: Derivation of the phase polarity in sinestep mode

<!-- image -->

Figure  9-6  illustrates  the  mapping  of  the  outputs.  The  analog  outputs  DAC0OUT  and  DAC1OUT  output  the absolute value of the respective wave (s. Figure 9-5). STO0 and STO2 are controlled by the respective signs.

Figure 9-6: Output mapping in sinestep mode

<!-- image -->

For the activation of sinestep mode the following setup has to be done in the configuration register seq\_config : [SO\_PHASE\_OR\_SIN = 0; SINUS\_GEN\_ON = 1; PHASE\_GEN\_ON = 0; SET\_AUTO\_PHASE\_PATTERN = 0; SET\_AUTO\_PHASE\_INDEX = 0; SINE\_OUTPUT\_TYPE = 0; TRIGGER\_TYPE = 00; STEP\_TYPE = 11; MOTOR\_TYPE = 00]

The bit SO\_PHASE\_OR\_SIN allows to output the internally generated sine wave on the outputs STO0-STO9.

## 9.2 Full- and Halfstep Operation

## 9.2.1 Automatic Phase Pattern Setup

The sequencer contains freely programmable registers for the generation of halfstep and fullstep patterns. For the common motors with a bipolar drive, the phase patterns are stored in the TMC453 and can be accessed via the register seq\_config .

For the automatic phase pattern setup, the motor type has to be identified with the bits MOTOR\_TYPE and the mode of operation via the bits STEP\_TYPE. Before programming the phase patterns, the ramp generator has to be disabled by clearing the bit PHASE\_GEN\_ON. Only in inactive state the automatic phase patterns can be recalled. By setting the bits SET\_AUTO\_PHASE\_PATTERN and SET\_AUTO\_PHASE\_INDEX the corresponding phase patterns are  selected  and  the  phase  pointers  are  loaded  into  the  registers seq\_phase1\_index,  seq\_phase2\_index, seq\_phase3\_index, seq\_phase4\_index and seq\_phase5\_index .

## 9.2.2  Manual Phase Pattern Setup

For manual programming of the phase patterns the following registers have to be programmed:

seq\_phase1\_index: 4 bit

(address: 0x28)

seq\_phase2\_index: 4 bit

(address: 0x29)

seq\_phase3\_index: 4 bit

(address: 0x2A)

seq\_phase4\_index: 4 bit

(address: 0x2B)

seq\_phase5\_index: 4 bit

(address: 0x2C)

| Bit | Term | Description |
| - | - | - |
| 0- | PHASE1_INDEX | Sets the corresponding index pointer for the phase pattern. |
| 4 | PHASE2_INDEX | The index pointer addresses a bit in the register seq_phase_pattern . The valid range is |
|  | PHASE3_INDEX | 0 to 19. |
|  | PHASE4_INDEX | These registers can only be programmed when the phase generator is disabled |
|  | PHASE5_INDEX | by clearing the bit PHASE_GEN_ON (Register seq_config ). |

| seq_phase_pattern: 20 bit (address: 0x30) | seq_phase_pattern: 20 bit (address: 0x30) |  |
| - | - | - |
| Bit | Term | Description |
| 0- | PHASE_PATTERN | Defines the phase pattern for fullstep generation. Used for 2-,3- and 5-phase motors. |

| seq_dis_current: 20 bit (address: 0x34) | seq_dis_current: 20 bit (address: 0x34) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 19 | CURRENT_PATTERN | Defines the additional phase patterns for halfstep generation. (Disable of single coils) Used for 2-,3- and 5-phase motors. |

## Principle of phase pattern generation

The  20  bit  wide  registers seq\_phase\_pattern and seq\_dis\_current are  used  for  the  basic  phase  patterns.  The registers seq\_phase1\_index, seq\_phase2\_index, seq\_phase3\_index, seq\_phase4\_index and seq\_phase5\_index are used as pointers. The addressed bits in the basic phase patterns ( seq\_phase\_pattern, seq\_dis\_current )  are directly output at STO0-STO9.

The register seq\_phase\_pattern controls  the  phase polarity in fullstep and halfstep operation while the register seq\_dis\_current controls  the  current  disable  in  halfstep  operation.  Figure  9-7  shows  a  motor  coil  driver  for halfstep operation. The phase input is controlled by the corresponding index pointer pointing to one bit in the register seq\_phase\_pattern . The disable input is controlled by the same index pointing to one bit in the register seq\_dis\_current .

Figure 9-7: Driving a coil

<!-- image -->

Figure 9-8 shows an example for a pattern and pointer configuration. In every step the pointers are incremented respectively decremented depending on the direction. The increment resp. decrement is automatically calculated as modulus of the length of the phase pattern.

Figure 9-8: Example for user programmed phase pattern (5-phase motor in halfstep op.)

<!-- image -->

The following table shows the phase patterns stored in the TMC453 for the different operation modes:

| basic phase pattern seq_phase_pattern | disable pattern seq_dis_current | pointer (Z = 1..5) seq_phase(Z)_index | maximum length of phase pattern |
| - | - | - | - |
| 2 phase / fullstep | 2 phase / fullstep | 2 phase / fullstep | 2 phase / fullstep |
| 00000000000000000011 | 00000000000000000000 | Z1: 0 Z2: 3 | 4 |
| 2 phase / halfstep | 2 phase / halfstep | 2 phase / halfstep | 2 phase / halfstep |
| 00000000000000000111 | 00000000000010001000 | Z1: 0 Z2: 6 | 8 |
| 3 phase / fullstep | 3 phase / fullstep | 3 phase / fullstep | 3 phase / fullstep |
| 00000000000000000011 (*) | 00000000000000100100 | Z1: 0 Z2: 2 Z3: 4 | 6 |
| 3 phase / halfstep | 3 phase / halfstep | 3 phase / halfstep | 3 phase / halfstep |
| 00000000000000011111 | 00000000100000100000 | Z1: 0 Z2: 4 Z3: 8 | 12 |
| 5 phase / fullstep | 5 phase / fullstep | 5 phase / fullstep | 5 phase / fullstep |
| 00000000000000001111 | 00000000001000010000 | Z1: 0 Z2: 9 Z3: 8 Z4: 7 Z5: 6 | 10 |
| 5 phase / halfstep | 5 phase / halfstep | 5 phase / halfstep | 5 phase / halfstep |
| 00000000000111111111 | 10000000001000000000 | Z1: 0 Z2: 18 Z3: 16 Z4: 14 Z5: 12 | 20 |

(*)The three phase motor fullstep pattern in the TMC453 is a modified halfstep pattern. For microstep operation the user should program a phase pattern of '0...0111'

Figure 9-9: Port mapping in the  different modes of operation

<!-- image -->

Figure 9-9 shows how the ports are controlled depending on phase count and step mode. In 2-, 3- and 4-phase operation  not  all  STO  port  bits  are  used.  The  free  outputs  can  be  user  programmed  via  the  register seq\_phase\_pattern .

The following table shows the STO port bits available in dependence of the operation mode:

<!-- image -->

| MOTOR_TYPE | Free STO ports / corresponding register bits |
| - | - |
| 2-phase motor | STO4 = seq_phase_pattern(14) STO5 = seq_phase_pattern(15) STO6 = seq_phase_pattern(16) STO7 = seq_phase_pattern(17) STO8 = seq_phase_pattern(18) STO9 = seq_phase_pattern(19) |
| 3-phase motor | STO6 = seq_phase_pattern(16) STO7 = seq_phase_pattern(17) STO8 = seq_phase_pattern(18) STO9 = seq_phase_pattern(19) |
| 4-phase motor | STO8 = seq_phase_pattern(18) STO9 = seq_phase_pattern(19) |

The register seq\_config configures the sequencer for the desired mode, step type and port mapping. In normal operation the internal pulse generator is used to generate the stepping clock. Additionally, it is possible to select different external sources for the stepping clock. The bits TRIGGER\_TYPE allow to select other sources, like the incremental encoder.

| seq_config: 12 bit | seq_config: 12 bit |  |
| - | - | - |
| Bit | Term | Description |
| 0-1 | MOTOR_TYPE | Sets the motor type for phase pattern generation: 00: 2 phase motor 01: 3 phase motor 10: 4 phase motor 11: 5 phase motor Reset value: 00 |
| 2-3 | STEP_TYPE | Controls the step type for the selected motor: 00: fullstep operation 01: halfstep operation 10: microstep operation 11: sinestep operation Reset value: 00 |
| 4-5 | TRIGGER_TYPE | Controls the pulse source for the stepping clock: 00: internal pulse generator (controlled by ramp generator) 01: incremental encoder (divided by the encoder predivider) 10: external signals STEP_IN and DIR_IN 11: external signals CHA (step) and CHB (direction) Reset value: 00 |
| 6 | SINE_OUTPUT_TYPE | Controls the sine wave output: 0: Absolute value and sign 1: Signed sine wave Reset value: 0 |
| 7 | SET_AUTO_PHASE_INDEX | Controls the automatic loading of the index pointers: 1 : Load automatic pointer values 0 : No operation Condition: Can only be used, with PHASE_GEN_ON = 0. This register resets automatically. |
| 8 | SET_AUTO_PHASE_PATTERN | Controls the phase pattern source (automatic / user programmed): 1: Use automatic phase patterns 0: Use user programmed phase patterns Reset value: 0 |
| 9 | PHASE_GEN_ON | Activates generation of the phase patterns: 1: On 0: Off Reset value: 0 |
| 10 | SINUS_GEN_ON | Activates the sinestep mode 1: On 0: Off Reset value: 0 |
| 11 | SO_PHASE_OR_SIN | Sets the outputs STO0-STO9 to output the phase signals or the sinewave 0: Output of phase signals 1: Output of sinewave Reset value: 0 |

## 9.3 Registers for Microstep Operation

User  defined  microsteps  for  2-  and  3-phase  motors  can  be  generated  using  the  internal  RAM.  This  allows programming of a microstep pattern adapted to the characteristics of the motor. Up to 128 microstep values can be stored in the internal RAM with a resolution of 8 bits. Only one half wave is stored in the RAM. Thus up to 64 user defined microsteps are possible between each two fullsteps. It is also possible to store multiple half-waves or up to three different half-waves for the different coils of the motor. Further the microstep RAM can store user defined digital patterns.

For  each  of  the  three  DACs  in  the  TMC453  one  pointer  (mstep\_phase0\_cnt,  mstep\_phase1\_cnt,  mstep\_phase2\_cnt) points to a location in the microstep RAM. The pointers are increased resp. decreased with every motor step.

| mstep_ram_adr: 7 bitw (address: 0xE0) | mstep_ram_adr: 7 bitw (address: 0xE0) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 6 | RAM_ADR | Address register for the access to the internal RAM. Write directly before write / read access to the RAM. |

| mstep_ram_data: 8 bit rw (address: 0xE1) | mstep_ram_data: 8 bit rw (address: 0xE1) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 6 | RAM_DATA | Data register for RAM access. |

| mstep_table_end: 7 bit rw (address: 0xE4) | mstep_table_end: 7 bit rw (address: 0xE4) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 6 | TABLE_END | Defines the end of the user programmed microstep table. The RAM pointers count with a modulus of MSTEP_TABLE_END+1. |

| mstep_phase0_cnt: 7 bit rw (address: 0xE5) mstep_phase1_cnt: 7 bit rw (address: 0xE6) mstep_phase2_cnt: 7 bit rw (address: 0xE7) | mstep_phase0_cnt: 7 bit rw (address: 0xE5) mstep_phase1_cnt: 7 bit rw (address: 0xE6) mstep_phase2_cnt: 7 bit rw (address: 0xE7) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 6 | PHASE0_CNT PHASE1_CNT PHASE2_CNT | Pointer to the microstep table. The addressed RAM byte can be output to the corresponding DAC. The pointers increase / decrease with every step. |

| mstep_full_step_dist: 7 bit rw (address: 0xE8) | mstep_full_step_dist: 7 bit rw (address: 0xE8) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 6 | FULL_STEP_DIST | Fullstep distance for microstep generation. Defines the microstep count (-1) after which the fullstep sequencer has to be clocked. |

| mstep_cnt_full_step_dist: 7 bit rw (address: 0xE9) | mstep_cnt_full_step_dist: 7 bit rw (address: 0xE9) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 6 | CNT_FULL_STEP_DIST | Counts the number of microsteps. On underflow or exceeding the fullstep distance (FULL_STEP_DIST), the fullstep sequencer is clocked. |

| mstep_conf: 1bit (address: 0xEA) | mstep_conf: 1bit (address: 0xEA) |  |
| - | - | - |
| Bit | Term | Description |
| 1 | TABLE_DIV | Sets the configuration for the microstep table: 0: The RAM is addressed in its full length. The register mstep_table_end defines the length of the table. The pointers phase0_cnt, phase1_cnt and phase2_cnt address the whole table. 1: The RAM is addressed as 3 separate areas. Each area can contain a table. The first area begins at address 0 and ends at the address defined by the register mstep_table_end. The second area begins at the address given by the register mstep_table_end + 1 and ends at the address 2* mstep_table_end +1. The third area begins at the address 2* mstep_table_end +2 and ends at the address 3* mstep_table_end +2. The pointers phase0_cnt, phase1_cnt and phase2_cnt count cyclic in their areas. When the third area is not needed, the mstep_table_end can be set at up to address 63 to use half of the RAM for each of two tables. |

## Note:

All registers for microstep operation (except for the RAM) can only be programmed while the sequencer is off (PHASE\_GEN\_ON=0). The microstep generation is enabled by the bit PHASE\_GEN\_ON in register seq\_config .

| RAM |
| - |
| 0 |
| 180 |
| 220 |
| 255 |
| 220 |
| 180 |
| 0 |

Figure 9-10: Using the microstep RAM (Example for a 2 phase motor)

<!-- image -->

| mstep_table_end = 7 |
| - |
| mstep_full_step_dist = 3 |
| mstep_phase0_cnt = 0 |
| mstep_phase1_cnt = 4 |
| mstep_phase2_cnt = 6 |

Figure 9-11: Organization of the microstep RAM when using three separate tables.

<!-- image -->

For  microstep  operation  via  the  microstep  RAM,  the  fullstep  distance  has  to  be  programmed  into  the  register MSTEP\_FULL\_STEP\_DIST. The fullstep distance controls after how many microsteps a new fullstep is generated. After each fullstep the sequencer then switches to the next phase pattern. Thus the corresponding phase pattern has  to  be  programmed  into  the  sequencer  before  the  microstep  mode  can  be  used  (see  chapter  9.2Full-  and Halfstep Operation).

## Note :

In  the  08  Version  of  the  TMC453  writing  to  the  microstep  RAM  is  only  reliable  when  the  motor  stands  still (sequencer  off  or  no  pulses).  When  the  microstep  RAM  has  to  be  changed  during  operation  of  the  motor, multiple write accesses could be necessary to change the contents of RAM locations.

## 9.4 Administration of the different modes of operation and output control

The TMC453 supports all kinds off stepper motors and thus has a number of different modes of operation. The outputs have to be configured differently depending on the mode. Some operation modes need both the digital and the analog outputs. Unused outputs can be used as general purpose output.

The analog outputs are controlled via the module analog motor control.

The registers pmap\_dac0 , pmap\_dac1 and pmap\_dac2 allow direct control of the output voltages for all three DACs.

| pmap_dac0: 8 bit rw (address: 0x90) | pmap_dac0: 8 bit rw (address: 0x90) |  |
| - | - | - |
| Bit | Term | Description |
| 0-7 | DAC0_REG_DIRECT | Controls the output value for DAC0OUT in direct mode. |
| pmap_dac1: 8 bit rw (address: 0x91) | pmap_dac1: 8 bit rw (address: 0x91) |  |
| Bit | Term | Description |
| 0-7 | DAC1_REG_DIRECT | Controls the output value for DAC1OUT in direct mode. |
| pmap_dac2: 8 bit rw (address: 0x92) | pmap_dac2: 8 bit rw (address: 0x92) |  |
| Bit | Term | Description |
| 0-7 | DAC2_REG_DIRECT | Controls the output value for DAC2OUT in direct mode. |
| pmap_mc: 2 bit rw (address: 0x93) | pmap_mc: 2 bit rw (address: 0x93) |  |
| Bit | Term | Description |
| 0,1 | MC_REG_DIRECT | Controls the outputs MC0 and MC1 in direct mode. |

The register pmap\_conf controls, which unit operates the analog outputs (DAC0OUT, DAC1OUT, DAC2OUT).

| pmap_conf: 6 bit rw (address: 0x94) | pmap_conf: 6 bit rw (address: 0x94) |  |
| - | - | - |
| Bit | Term | Description |
| 0 | ENABLE_DAC0_REG_DIRECT | Controls the analog output DAC0OUT. When sinestep operation is active, (s.register seq_config ) the cosine wave is output. In microstep mode, the value of the microstep RAM addressed by mstep_phase0_cnt (s.Register seq_config ) is output. If neither mode is active this flag selects: 1: The output is controlled by the value in pmap_dac0 . 0: The output gives the microstep table contents. |
| 1 | ENABLE_DAC1_REG_DIRECT | Controls the analog output DAC1OUT. When sinestep operation is active, (s.register seq_config ) the sine wave is output. In microstep mode, the value of the microstep RAM addressed by mstep_phase1_cnt (s.Register seq_config ) is output. If neither mode is active this flag selects: 1: The output is controlled by the value in pmap_dac1 . 0: The output gives the microstep table contents. |
| 2 | ENABLE_DAC2_REG_DIRECT | Controls the analog output DAC2OUT. When the ENABLE_STO_VOUT_DIRECT is set, the actual velocity value is output via DAC3. It is output as absolute value (MSB-bound: bits 12-5). In microstep mode, the value of the microstep RAM addressed by mstep_phase2_cnt (s.Register seq_config ) is output, when a 3-phase motor is selected. If neither mode is active this flag selects: 1: The output is controlled by the value in pmap_dac2 . 0: The output is controlled by the automatic motor current control unit (described in the chapter on the FIFO). |
| 3 | ENABLE_MC0/MC1_REG_DIRECT | 0: The digital outputs MC0 and MC1 are controlled by the current control unit. 1: The digital outputs MC0 and MC1 are controlled by the register pmap_mc . |
| 4 | ENABLE_DAC2_VOUT_DIRECT | 0: DAC2OUT is controlled by the standard functions. 1: The actual absolute velocity value is output via DAC2OUT This function is useful for servo motor control! |
| 5 | ENABLE_STO_VOUT_DIRECT | 0: STO0-STO9 is controlled by the standard functions. 1: The actual velocity value is output via STO0-STO9 (MSB-bound: bits 12-3). This function is useful for servo motor control! |

The digital outputs STO0-STO9 are controlled according to the chosen function:

They are influenced by the following registers:

- -seq\_sot\_output\_select selects the microstep RAM or the sequencer as source.
- -ENABLE\_STO\_VOUT\_DIRECT in register pmap\_conf switches the velocity value to the outputs.

The different combinations are shown in the following table:

| seq_sto_output_select: 2 bit rw (address: 0x2D) | seq_sto_output_select: 2 bit rw (address: 0x2D) |  |
| - | - | - |
| Bit | Term | Description |
| 0-1 | STO_OUTPUT_SELECT | Configures the digital outputs STO0-STO9 With ENABLE_STO_VOUT_DIRECT = 0: 01: 10 bit value from the microstep RAM (bits 9-0) 10: 10 bit value from the microstep RAM (bits 17-8) 11: 10 bit value from the microstep RAM (bits 23-14) 00: Control via sequencer When ENABLE_STO_VOUT_DIRECT = 1, the actual velocity is output as 10 bit signed integer. |

The  selection  of  bit  patterns  from  the  microstep  RAM  is  done  by  the  RAM  pointers  (mstep\_phase0\_cnt, mstep\_phase1\_cnt, mstep\_phase2\_cnt). Each pointer addresses an 8 bit value from the RAM. The combination of all  three  values  result  in  a  24  bit  wide  value.  This  value  can  be  output  at  the  digital  outputs  (STO0-STO9)  as chosen via the register seq\_sto\_output\_select .

Figure 9-12: Control of the digital outputs STO0-STO9

<!-- image -->

## 10 The PID Controller

## 10.1  General introduction

This  module  allows  feedback  control  for  position  stabilization.  This  is  only  possible  in  connection  with  an incremental encoder as feedback for the actual position. The PID controller allows positioning in encoder steps, provided  that  the  motor  resolution  is  set  high  enough.  The  idea  of  the  regulator  is  a  generalization  of  the microstep  function.  The  regulator  will  try  to  correct  the  position  of  the  motor,  if  a  difference  between  the generated desired ramp position and the actual, measured position occurs. Because of the inherent time delays in the loop TMC453-motor-encoder-TMC453, this type of regulation can cause oscillations of the system. The delay time  of  this  loop  inside  the  TMC453  has  to  be  minimized.  However  a  careful  adaptation  of  the  regulation characteristic to the mechanical characteristics of the application is necessary to optimize the regulation stability and speed.

The main function of the regulator is to enforce the actual position calculated by the ramp generator at every point  of  time  as  precisely  as  possible  using  the  position  indicated  by  the  incremental  encoder.  This  includes compensation of movements caused by varying loads. The TMC453 additionally calculates the actual motor speed from the encoder signal.

In  dependence  of  the  calculated  position  difference  and  a  set  of  parameters  the  PID  controller  calculates  a correction  velocity  which  is  added  to  the  actual  velocity  of  the  ramp  generator  and  then  used  to  clock  the sequencer. As an option the velocity calculated from the incremental encoder can be used as velocity base instead of the ramp generator velocity. This mode allows load adaptive motor driving.

Figure 10-1: Simplified schematic the PID controller

<!-- image -->

## 10.1.1 Increasing stepping accuracy and stabilizing the position

Basically  the  regulator  is  intended  to  increase  the stepping accuracy and to stabilize the motor against varying mechanical loads. A proportional filter (p-filter) weighs the difference between the actual (encoder) position and the desired (ramp) position. The result is used to influence the motor via the PID speed correction input (v\_diff) of the pulse generator. To limit the effect of this speed correction to a relatively small value in the case of a failure, the difference is symmetrically clipped to a programmable bound.

## 10.2  Description of the registers of the PID controller

| pid_control: 9 bit (address: 0xA0h) | pid_control: 9 bit (address: 0xA0h) |  |
| - | - | - |
| Bit | Term | Description |
| 0-2 | PID_CLK | Controls the prescaler for PID controller operating frequency 000 : Ramp generator frequency / 1 001 : ''/2 010 : ''/3 011 : ''/4 100 : ''/8 101 : ''/16 110 : ''/32 111 : ''/64 Note: At least 10 system clocks are needed for internal calculations of the PID |
| 3-5 | DIFF_PID_CLK | Controls the clock divider for the calculation of the differential part. 000: PID clock /1 100: PID clock /32 001: PID clock /4 101: PID clock /64 010: PID clock /8 110: PID clock /128 011: PID clock /16 111: PID clock /256 The position error is sampled with the divided clock to get the difference. |
| 6-8 | V_CALC_PID | Controls the clock divider for the calculation of the velocity from the encoder position. 000 : PID clock /1 100 : PID clock /32 001 : PID clock /4 101 : PID clock /64 010 : PID clock /8 110 : PID clock /128 011 : PID clock /16 111 : PID clock /256 Note: At least 48 system clocks are needed for internal calculations . |

| pid_vcalc_factor: 12 bit (address: 0xA2h) | pid_vcalc_factor: 12 bit (address: 0xA2h) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 11 | V_CALCULATE_FACTOR | Defines the factor for the calculated velocity value. The factor can be calculated as follows: V_CALCULATE_FACTOR = V_NOM / V_ACT The factor always has to match the system configuration, because it is dependant on the resolution of the incremental encoder and the clock frequency settings. V_calculate = V_calc * V_CALCULATE_FACTOR |

| pid_pcof: 8 bit (address: 0xA4h) | pid_pcof: 8 bit (address: 0xA4h) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 7 | PROPORTIONAL_COEFFICIENT | Controls the influence of the proportional part of the PID controller. The position error is multiplied with this coefficient. |

<!-- image -->

| pid_icof: 8 bit (address: 0xA8h) | pid_icof: 8 bit (address: 0xA8h) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 8 | INTEGRAL_COEFFICIENT | Controls the influence of the integral part of the PID controller. The contents of the scaled integral register is multiplied with this coefficient and then divided by 8. |

| pid_i_range: 4 bit (address: 0xA9h) | pid_i_range: 4 bit (address: 0xA9h) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 3 | INTEGRAL_ RANGE | Scales the 20 bit integral part by selecting an 8 bit range. Allowed values: 0..11. Divides by 2^x. 0=no division, select bits 0..7. (compare schematic for proportional part) |

| pid_dcof: 8 bit (address: 0xACh) | pid_dcof: 8 bit (address: 0xACh) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 7 | DIFFERENTIAL_COEFFICIENT | Controls the influence of the differential part of the PID controller. The scaled diffe- rence between the last two errors is multiplied with this value and then divided by 8. |

| pid_d_range: 3 bit (address: 0xADh) | pid_d_range: 3 bit (address: 0xADh) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 2 | DIFFERENTIAL_ RANGE | Scales the 16 bit weighed differential part by selecting an 8 bit range. Allowed values: 0..5. Divides by 2^x. 0=no division (advised value is 0). (compare schematic for proportional part) |

| pid_clip_i: 8 bit (address: 0xB0h) | pid_clip_i: 8 bit (address: 0xB0h) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 7 | CLIPPING_ INTEGRATION_VALUE | Sets the clipping for the integration part (upper 8 bits of absolute value). |

## pid\_clip\_p: 8 bit (address: 0xB4h)

| Bit | Term | Description |
| - | - | - |
| 0- | CLIPPING_ | Sets the clipping for the proportional part (upper 8 bits of absolute value). |

| pid_clip_d: 8 bit (address: 0xB8h) | pid_clip_d: 8 bit (address: 0xB8h) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 7 | CLIPPING_ DIFFERENTIAL_VALUE | Sets the clipping for the differential part (upper 8 bits of absolute value). |

| pid_clip_int_sum: 8 bit (address: 0xB9h) | pid_clip_int_sum: 8 bit (address: 0xB9h) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 7 | CLIPPING_ INTEGRAL _SUM | Sets the clipping for the 20 bit signed integration register (upper 8 bits of absolute value). |

| pid_clip_int_input: 8 bit (address: 0xBAh) | pid_clip_int_input: 8 bit (address: 0xBAh) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 7 | CLIPPING_ INTEGRAL_INPUT | Sets the clipping for the integrator input (upper 8 bits of absolute value). |

| pid_clip_sum: 13 bit (address: 0xBCh) | pid_clip_sum: 13 bit (address: 0xBCh) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 12 | CLIPPING_ REGULATOR_SUM | Sets the clipping for the PID controller output (maximum influence on velocity). |

| pid_int_sum_reg: 20 bit (address: 0xC0h) | pid_int_sum_reg: 20 bit (address: 0xC0h) |  |
| - | - | - |
| Bit | Term | Description |
| 0- 19 | INTEGRATION_SUM | Integration register, 20 bit signed |

pid\_error\_n: 14 bit r

(address: 0xC4h)

Bit

Term

0-

13

Description

Actual input value of the PID controller (Error: Difference between

RAMP\_POS\_ACT

), 14 bit signed

| pid_error_pre: 14 bit r (address: 0xC6h) | pid_error_pre: 14 bit r (address: 0xC6h) |  |
| - | - | - |
| Bit | Term | Description |
| 0- | ERROR_PRE | Previous position error for calculation of differential part, 14 bit signed |
| 13 |  |  |

| pid_v_diff_out: 14 bit r (address: 0xC8h) | pid_v_diff_out: 14 bit r (address: 0xC8h) |  |
| - | - | - |
| Bit | Term | Description |
| 0- | VELOCITY_DIFFERENCE | Velocity difference calculated by PID controller, 14 bit signed |
| 13 |  |  |

| pid_v_calc: 14 bit r (address: 0xCAh) | pid_v_calc: 14 bit r (address: 0xCAh) |  |
| - | - | - |
| Bit | Term | Description |
| 0- | VELOCITY _CALCULATED | Velocity calculated from the incremental encoder, 14 bit signed |

ERROR\_ACT

ENC\_COUNT

and

The following schematic shows the functions and the control registers of the PID module.

Figure 10-2: PID controller and registers

<!-- image -->

## Note on programming the PID coefficients:

When  programming  the  PID  proportional  coefficient  register  and  range  register,  always  set  the  coefficient between 128 and 255 to achieve the highest possible resolution. A coefficient below 128 should be programmed with the double value for the coefficient register and the corresponding range register increased by one. This is necessary, because the multiplication is done before the division.

When programming the PID integral and differential registers, always minimize the values in the range registers, because division here is done before multiplication!

## 11 Interrupt control and Interrupt Sources

The interrupt  controller  supports  11  interrupt  sources.  The  interrupt  is  edge  controlled  and  the  polarity  of  the interrupt  signal  can  be  programmed.  The  interrupt  output  polarity  is  positive  active  by  default.  Setting  the IRQ\_POLARITY bit, makes the output negative active.

## Table of interrupt signals

| Interrupt | Source | Description |
| - | - | - |
| Left/right stop switch | external signal | Activation/deactivation of left/right stop switch. (The motor can be stopped on switch activation when the direction corresponds to the switch.) |
| Left/right slowdown switch | external signal | Activation/deactivation of left/right slowdown switch. (The motor can be slowed down on switch activation when the direction corresponds to the switch.) |
| Channel N | external signal | Activation/deactivation of the incremental encoder null signal. |
| FIFO empty | internal signal | FIFO is empty. |
| Stop condition | internal signal | The TMC453 has accepted a stop condition. |
| FIFO interrupt set | internal signal | Execution of a FIFO command with a set interrupt bit has started. |
| Overflow of encoder position counter | internal signal | The incremental encoder counter has had an overflow. |
| Time out | internal signal | The programmed time limit has been reached. (The timer has exceeded the programmed compare value.) |
| Position deviation exceeded | internal signal | The deviation between encoder counter and ramp position has exceeded the programmed maximum. |

| irq_polarity 2 bit rw (address: 0xD0h) | irq_polarity 2 bit rw (address: 0xD0h) |  |
| - | - | - |
| Bit | Term | Description |
| 0 | STOPL_POLARITY | Polarity of NSTOPL input for interrupt generation |
| 1 | STOPR_POLARITY | Polarity of NSTOPR input for interrupt generation |
| 2 | SLDL_POLARITY | Polarity of NSLDL input for interrupt generation |
| 3 | SLDR_POLARITY | Polarity of NSLDR input for interrupt generation |
| 4 | CHN_POLARITY | Polarity of CHN input for interrupt generation |
| 5 | IRQ_POLARITY | Polarity of the INT output (Interrupt signal to host CPU) |

| irq_enable 11 bit rw (address: 0xD2h) | irq_enable 11 bit rw (address: 0xD2h) |  |
| - | - | - |
| Bit | Term | Description |
| 0 | EN_STOPL_INTERRUPT | Enable NSTOPL interrupt |
| 1 | EN_STOPR_INTERRUPT | Enable NSTOPR interrupt |
| 2 | EN_SLDL_INTERRUPT | Enable NSLDL interrupt |
| 3 | EN_SLDR_INTERRUPT | Enable NSLDR interrupt |
| 4 | EN_CHN_INTERRUPT | Enable CHN interrupt |
| 5 | EN_FIFO_EMPTY_INTERRUPT | Enable FIFO empty interrupt |
| 6 | EN_STOP_INTERRUPT | Enable stop condition interrupt |
| 7 | EN_FIFO_INTERRUPT | Enable FIFO command interrupt |
| 8 | EN_INCENC_OVERFLOW_INTERRUPT | Enable incremental encoder overflow interrupt |
| 9 | EN_TIMER_INTERRUPT | Enable timeout interrupt |
| 10 | EN_DEVIATION_INTERRUPT | Enable position deviation interrupt for incremental encoder |

| irq_status 11 bit rw(*) (address: 0xD4h) | irq_status 11 bit rw(*) (address: 0xD4h) |  |
| - | - | - |
| Bit | Term | Description |
| 0 | STATUS_STOPL_INTERRUPT | Interrupt status for NSTOPL |
| 1 | STATUS _STOPR_INTERRUPT | Interrupt status for NSTOPR |
| 2 | STATUS _SLDL_INTERRUPT | Interrupt status for SLDL |
| 3 | STATUS _SLDR_INTERRUPT | Interrupt status for SLDR |
| 4 | STATUS _CHN_INTERRUPT | Interrupt status for CHN |
| 5 | STATUS _FIFO_EMPTY_INTERRUPT | Interrupt status for FIFO empty |
| 6 | STATUS _STOP_INTERRUPT | Interrupt status for stop condition |
| 7 | STATUS _FIFO_INTERRUPT | Interrupt status for FIFO command interrupt |
| 8 | STATUS_INCENC_OVERFLOW_INTERR UPT | Interrupt status for incremental encoder overflow |
| 9 | STATUS _TIMER_INTERRUPT | Interrupt status for timeout |
| 10 | STATUS _DEVIATION_INTERRUPT | Interrupt status for position deviation |

## 12 TMC453 Register Overview

The TMC453 has an extensive set of functions controlled by different kinds of registers. There are status registers (usually  read  only),  command  registers  (usually  write  only),  control  registers,  configuration  registers  (usually unchanged during operation) and registers for values. Each register belongs to a specific module in the TMC453. The term for the register begins with an abbreviation for the register name as detailed in the following table.

| Prefix | Module name |
| - | - |
| fifo | Command FIFO |
| enc | Incremental Encoder Interface |
| seq | Sequencer |
| ramp | Ramp Generator |
| pmap | Portmapper |
| pid | PID Controller |
| Iiq | Interrupt Controller |
| mstep | Microstep RAM |

| ADR (hex) | Term | width (read / write) | Description |
| - | - | - | - |
| 0x0 | fifo_command | 32 (rw) | Command register of the command FIFO Write: Set new command Read: Read command in execution |
| 0x4 | fifo_status | 14 (r) | Status register of the command FIFO |
| 0x6 | fifo_input_status | 5 (r) | Status register for the command FIFO input signals State of the digital inputs (NSLDR, NSLDL,NSTOPL,NSTOPR,SYNCIN) |
| 0x7 | fifo_port_func | 2 (rw) | Control register Activates the digital inputs for slowdown and stop switches |
| 0x10 | enc_control | 7 (rw) | Configuration register of the incremental encoder |
| 0x11 | enc_portstat | 3 (r) | Status register Actual status of the digital inputs (CHA,CHB,CHC) |
| 0x14 | enc_count | 24 (rw) | Status register Actual incremental encoder position |
| 0x18 | enc_holdreg | 24 (r) | Holding register for enc_count |
| 0x1C | enc_prediv_cnt | 8 (rw) | Status register Encoder pre-divider counter |
| 0x1D | enc_prediv_ratio | 8 (rw) | Encoder pre-divider ratio |
| 0x1E | enc_deviation | 12 (rw) | Maximum deviation of encoder position from the actual ramp generator position for interrupt generation |
| 0x24 | seq_sig_sin | 16 (rw) | Actual sine value of the sine generator / Amplitude control |
| 0x26 | seq_sig_cos | 16 (rw) | Actual cosine value of the sine generator / Amplitude control |
| 0x28 | seq_phase1_index | 5 (rw) | Configuration register for motor type Index pointer 1 for the programmable phase pattern Used for 2-,3- and 5-phase motors |
| 0x29 | seq_phase2_index | 5 (rw) | Configuration register for motor type Index pointer 2 for the programmable phase pattern Used for 2-,3- and 5-phase motors |
| 0x2A | seq_phase3_index | 5 (rw) | Configuration register for motor type Index pointer 3 for the programmable phase pattern Used for 3- and 5-phase motors |
| 0X2B | seq_phase4_index | 5 (rw) | Configuration register for motor type Index pointer 4 for the programmable phase pattern Used for 5-phase motors |
| 0x2C | seq_phase5_index | 5 (rw) | Configuration register for motor type Index pointer 5 for the programmable phase pattern Used for 5-phase motors |

| 0x2D | Seq_sot_output_select | 2(rw) | Configuration register for motor type Source select for digital outputs SO0-SO9 |
| - | - | - | - |
| 0x2E | seq_reg_shift | 4 (rw) | Configuration register for step resolution Controls the resolution of the sine wave |
| 0x30 | seq_phase_pattern | 20 (rw) | Configuration register for motor type Defines the phase pattern for fullstep generation |
| 0x34 | seq_dis_current | 20 (rw) | Configuration register for motor type Defines the phase-disable pattern for halfstep generation |
| 0x38 | seq_config | 12 (rw) | Configuration register of the sequencer Defines the operation mode |
| 0x3A | seq_sine_offset | 8 (rw) | Optional offset for the sine wave in microstep operation |
| 0x40 | latch_ramp_params | 0 (w) | Control register Any write access latches all ramp generator parameters into the holding registers |
| 0x41 | ramp_status | 8 (r) | Status holding register of the ramp generator |
| 0x44 | ramp_time_cnt | 24 (rw) | Holding register Internal timer (Read Access: Value of the holding register) |
| 0x48 | ramp_actvel | 22 (r) | Holding register for the actual velocity |
| 0x4C | ramp_actaccel | 22 (r) | Holding register for the actual acceleration |
| 0x50 | ramp_pos_act | 24 (r) | Holding register for the position counter |
| 0x60 | fifo_a_nom | 14 (r) | Status register Nominal acceleration |
| 0x62 | fifo_v_nom | 14 (r) | Status register Nominal velocity |
| 0x64 | fifo_a_sld | 13 (r) | Status register Acceleration for slowdown |
| 0x66 | fifo_v_sld | 13 (r) | Status register Maximum velocity after slowdown |
| 0x68 | fifo_bow14 | 14 (r) | Status register Bow parameter |
| 0x6A | fifo_a_comp1 | 13 (r) | Status register Acceleration compare value for current control |
| 0x6C | fifo_v_comp1 | 13 (r) | Status register Velocity compare value for current control |
| 0x6E | fifo_a_comp2 | 13 (r) | Status register Acceleration compare value for current control |
| 0x70 | fifo_v_comp2 | 13 (r) | Status register Velocity compare value for current control |
| 0x74 | fifo_pre_div4 | 4 (r) | Status register Configuration of clock prescaler |
| 0x75 | fifo_imot0 | 8 (r) | Status register Output value 0 for AOUT2 automatic current control |
| 0x76 | fifo_imot1 | 8 (r) | Status register Output value 1 for AOUT2 automatic current control |
| 0x77 | fifo_imot2 | 8 (r) | Status register Output value 2 for AOUT2 automatic current control |
| 0x78 | fifo_imot3 | 8 (r) | Status register Output value 3 for AOUT2 automatic current control |
| 0x79 | fifo_misc_ctrl | 2 (r) | Status register Flag for PID unit and evaluation of measured velocity |
| 0x7C | fifo_t_lim | 24 (r) | Status register Time limit for command execution / interrupt generation |
| 0x80 | fifo_pos_end | 24 (r) | Status register End position for ramp segment |
| 0x90 | pmap_dac0 | 8 (rw) | Direct output value for DAC0 |
| 0x91 | pmap_dac1 | 8 (rw) | Direct output value for DAC1 |
| 0x92 | pmap_dac2 | 8 (rw) | Direct output value for DAC2 |

| 0x94 | pmap_conf | 6 (rw) | Configuration register for the analog motor controller Source selection for analog and digital outputs (AOUT0, AOUT1, AOUT2,MC0,MC1) |
| - | - | - | - |
| 0xA0 | pid_control | 1 9 (rw) | Configuration register for the PID controller Control of the PID regulator operating frequencies |
| 0xA2 | pid_vcalc_factor | 12 (rw) | Factor for internal velocity calculation |
| 0xA4 | pid_pcof | 8 (rw) | Proportional part coefficient for PID regulator |
| 0xA5 | pid_p_range | 3 (rw) | Proportional part scaling (1/2 n ) |
| 0xA8 | pid_icof | 8 (rw) | Integral part coefficient for PID regulator |
| 0xA9 | pid_i_range | 4 (rw) | Integral part scaling (1/2 n ) |
| 0xAC | pid_dcof | 8 (rw) | Differential part coefficient for PID regulator |
| 0xAD | pid_d_range | 3 (rw) | Differential part scaling (1/2 n ) |
| 0xB0 | pid_clip_i | 8 (rw) | Integral part clipping |
| 0xB4 | pid_clip_p | 8 (rw) | Proportional part clipping |
| 0xB8 | pid_clip_d | 8 (rw) | Differential part clipping |
| 0xB9 | pid_clip_int_sum | 8 (rw) | Clipping for integration register |
| 0xBA | pid_clip_int_input | 8 (rw) | Clipping for input value of integrator |
| 0xBC | pid_clip_sum | 13 (rw) | Clipping for total sum of PID regulator |
| 0xC0 | pid_int_sum_reg | 20 (rw) | Actual integration sum of the PID regulator |
| 0xC4 | pid_error_n | 14 (r) | Status register Actual input value of the PID regulator (Error: Difference between ENC_COUNT and RAMP_POS_ACT ) |
| 0xC6 | pid_error_pre | 14 (r) | Status register Previous error for calculation of differential part |
| 0xC8 | pid_v_diff_out | 14 (r) | Status register Velocity difference calculated by PID regulator |
| 0xCA | pid_v_calc | 14 (r) | Status register Velocity calculated from incremental encoder |
| 0xD0 | irq_polarity | 1 6 (rw) | Configuration register of the interrupt controller Programmable polarity of the inputs (STOPL, STOPR, SLDL, SLDR, CHN) and interrupt output |
| 0xD2 | irq_enable | 1 11 (rw) | Configuration register Interrupt enable |
| 0xD4 | irq_status | 1 11 (rw) | Status register Status / Reset of the interrupt sources |
| 0xE0 | mstep_ram_adr | 7 (w) | Microstep RAM address register |
| 0xE1 | mstep_ram_data | 8 (rw) | Microstep RAM data register |
| 0xE4 | mstep_table_end | 7 (rw) | Configuration register End of microstep table |
| 0xE5 | mstep_phase0_cnt | 7 (rw) | Pointer 0 for microstep RAM |
| 0xE6 | mstep_phase1_cnt | 7 (rw) | Pointer 1 for microstep RAM |
| 0xE7 | mstep_phase2_cnt | 7 (rw) | Pointer 2 for microstep RAM |
| 0xE8 | mstep_full_step_dist | 7 (rw) | Configuration register Fullstep distance in microstep RAM for clocking of the sequencer |
| 0xE9 | mstep_cnt_full_step_dist | 7 (rw) | Counter for fullstep distance |
| 0xEA | mstep_conf | 1 (rw) | Configuration of microstep RAM for one or two resp. three tables |