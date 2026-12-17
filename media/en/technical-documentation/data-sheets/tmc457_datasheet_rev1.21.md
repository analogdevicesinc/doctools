<!-- lastmod 2023-08-03 -->
## TMC457 - DATA SHEET

S-profile  motion  controller  with  PID  feedback  control  and  high-resolution microstepping sequencer for stepper motors and piezo motors

## 1 Features

The TMC457 is a single axis micro-stepping motion controller offering a  jerk-free  S-shaped  motion  profile  and tailored  to  work  with TMC246/TMC249 stepper motor drivers, stepping piezo motors, or any  Step/Direction driver. Add  an  encoder  for  precise positioning using  the  internal  PID  regulator  or  to  increase  reliability by  fault detection. The high-resolution microstep sequencer directly controls stepper motors and piezo motors.

For  designs using ADITrinamic TMC26x, TMC2xxx or later  motor drivers, please  consider the TMC4361A S-Ramp motion controller, offering an adapted feature set.

## Highlights

- S-shaped and linear ramps
- On-the-fly alteration of all parameters
- 12 bit, 8192 entry microstep look-up table
- Incremental encoder interface with scaling
- Fast and stable easyPID TM  PID controller
- 32 bit registers - from mHz to MHz / from nanometer to meter
- SPI interface to microcontroller
- Reference switch &amp; virtual stop switches
- Step / direction output
- Position pulse output
- Scalable step / direction input
- Direct interface TMC246/TMC249 family stepper motor drivers w.StallGuard™
- ChopSync™ built in for best motor velocity range with TMC24x drivers
- Analog high resolution motor driver control via external dual 12 bit DAC

<!-- image -->

## Types of Motors

- Two phase stepper motors
- PiezoMotors (direct sequencer support for PiezoMotor's PiezoLEGS ®  motor)
- Any type of motor via STEP/DIR interface

## Applications

- Medical and laboratory equipment with high-speed motion e.g., for liquid handling
- High end placement and positioning systems / High reliability drives
- Sub-micrometer positioning (piezo motors)
- Active stabilization with incremental encoder and fast PID regulator

<!-- image -->

<!-- image -->

<!-- image -->

## ORDER CODES

| Order code | Description | Size |
| - | - | - |
| TMC457-BC | Stepper and Piezo Motor Controller IC, SPI, Step/Dir, FBGA144, Tray | 13 x 13mm 2 |

## Life support policy

TRINAMIC Motion Control GmbH &amp; Co. KG does not authorize or warrant any of its products for use in life support systems, without the specific written consent of TRINAMIC Motion Control GmbH &amp; Co. KG.

Life  support  systems  are  equipment  intended  to support or sustain life, and whose failure to perform, when  properly used in accordance with instructions provided,  can  be  reasonably  expected  to  result in personal injury or death.

## © TRINAMIC Motion Control GmbH &amp; Co. KG 2008

Information given in this data sheet is believed to be accurate and  reliable. However, no responsibility is assumed for the consequences of its use nor for any infringement of patents or other rights of third parties which may result from its use.

Specification is subject to change without notice.

| 2 | Contents | Contents | Contents |
| - | - | - | - |
| 1 | FEATURES ........................................................................................................................... 1 | FEATURES ........................................................................................................................... 1 | FEATURES ........................................................................................................................... 1 |
| 2 CONTENTS........................................................................................................................... 3 | 2 CONTENTS........................................................................................................................... 3 | 2 CONTENTS........................................................................................................................... 3 | 2 CONTENTS........................................................................................................................... 3 |
| 2.1 | Figures ........................................................................................................................... 4 | Figures ........................................................................................................................... 4 | Figures ........................................................................................................................... 4 |
| 2.2 |  | Tables............................................................................................................................. | 4 |
| 3 | GENERAL DESCRIPTION..................................................................................................... 5 | GENERAL DESCRIPTION..................................................................................................... 5 | GENERAL DESCRIPTION..................................................................................................... 5 |
| 4 TMC457 BLOCK DIAGRAM ANDINTERFACES..................................................................... 5 | 4 TMC457 BLOCK DIAGRAM ANDINTERFACES..................................................................... 5 | 4 TMC457 BLOCK DIAGRAM ANDINTERFACES..................................................................... 5 | 4 TMC457 BLOCK DIAGRAM ANDINTERFACES..................................................................... 5 |
| 4.1 |  |  |  |
|  | Microcontroller Interface (SPI TM ) ....................................................................................... 6 | Microcontroller Interface (SPI TM ) ....................................................................................... 6 | Microcontroller Interface (SPI TM ) ....................................................................................... 6 |
| 4.2 | Step Direction Inputs........................................................................................................ 6 | Step Direction Inputs........................................................................................................ 6 | Step Direction Inputs........................................................................................................ 6 |
| 4.3 | DAC (LTC2602) Interface................................................................................................. 6 | DAC (LTC2602) Interface................................................................................................. 6 | DAC (LTC2602) Interface................................................................................................. 6 |
| 4.3.1 | Piezo Motor Driver .................................................................................................... 6 | Piezo Motor Driver .................................................................................................... 6 | Piezo Motor Driver .................................................................................................... 6 |
| 4.4 | Stepper Motor Driver Interface (TMC236, TMC239, TMC246, TMC249).............................. 6 | Stepper Motor Driver Interface (TMC236, TMC239, TMC246, TMC249).............................. 6 | Stepper Motor Driver Interface (TMC236, TMC239, TMC246, TMC249).............................. 6 |
| 4.4.1 | Stepper Motor Driver (high resolution micro stepping).................................................. 6 | Stepper Motor Driver (high resolution micro stepping).................................................. 6 | Stepper Motor Driver (high resolution micro stepping).................................................. 6 |
| 4.4.2 | Stepper Motor Driver (low resolution micro stepping)................................................... 7 | Stepper Motor Driver (low resolution micro stepping)................................................... 7 | Stepper Motor Driver (low resolution micro stepping)................................................... 7 |
| 5.1 | Ramp Generator.............................................................................................................. 8 | Ramp Generator.............................................................................................................. 8 | Ramp Generator.............................................................................................................. 8 |
| 5.2 | ABN Incremental Encoder Interface.................................................................................. 9 | ABN Incremental Encoder Interface.................................................................................. 9 | ABN Incremental Encoder Interface.................................................................................. 9 |
| 5.2.1 | Setting the encoder to match the motor resolution: ...................................................... 9 | Setting the encoder to match the motor resolution: ...................................................... 9 | Setting the encoder to match the motor resolution: ...................................................... 9 |
| 5.3 | Vector control.................................................................................................................. 9 | Vector control.................................................................................................................. 9 | Vector control.................................................................................................................. 9 |
| 5.3.1 | Initialization of vector control mode............................................................................10 | Initialization of vector control mode............................................................................10 | Initialization of vector control mode............................................................................10 |
| 5.4 | PID Controller - easyPID TM ..............................................................................................10 | PID Controller - easyPID TM ..............................................................................................10 | PID Controller - easyPID TM ..............................................................................................10 |
| 5.5 5.6 | Step Direction Output Interface........................................................................................11 | Step Direction Output Interface........................................................................................11 | Step Direction Output Interface........................................................................................11 |
|  | Step Direction Input Interface for multi axis interpolation....................................................11 | Step Direction Input Interface for multi axis interpolation....................................................11 | Step Direction Input Interface for multi axis interpolation....................................................11 |
| 5.7 | Reference Switch and Stop Switch Interface.....................................................................11 Micro Step Sequencer.....................................................................................................11 | Reference Switch and Stop Switch Interface.....................................................................11 Micro Step Sequencer.....................................................................................................11 | Reference Switch and Stop Switch Interface.....................................................................11 Micro Step Sequencer.....................................................................................................11 |
| 5.8 |  |  |  |
| 5.8.1 | ChopSync TM CHOPCLK...........................................................................................11 | ChopSync TM CHOPCLK...........................................................................................11 | ChopSync TM CHOPCLK...........................................................................................11 |
| 5.9 | Type and Version Register / Version specific notes and known bugs..................................12 | Type and Version Register / Version specific notes and known bugs..................................12 | Type and Version Register / Version specific notes and known bugs..................................12 |
| 5.10 | Interrupt Controller.......................................................................................................12 | Interrupt Controller.......................................................................................................12 | Interrupt Controller.......................................................................................................12 |
| 5.11 | Sine Wave Look-up Table (SIN-LUT) Access and Parameterization................................13 | Sine Wave Look-up Table (SIN-LUT) Access and Parameterization................................13 | Sine Wave Look-up Table (SIN-LUT) Access and Parameterization................................13 |
| 5.11.1 | Calculation of the Sine Wave Look-Up-Table to drive a Piezo Motor............................13 5.11.2 Calculation of the Sine Wave Look-Up-Table to drive a Stepper Motor.........................13 REGISTER MAPPING...........................................................................................................14 | Calculation of the Sine Wave Look-Up-Table to drive a Piezo Motor............................13 5.11.2 Calculation of the Sine Wave Look-Up-Table to drive a Stepper Motor.........................13 REGISTER MAPPING...........................................................................................................14 | Calculation of the Sine Wave Look-Up-Table to drive a Piezo Motor............................13 5.11.2 Calculation of the Sine Wave Look-Up-Table to drive a Stepper Motor.........................13 REGISTER MAPPING...........................................................................................................14 |
| 6 |  |  |  |
| Selection of Write / Read |  |  |  |
| 6.1 SPI | Datagram Structure..................................................................................................14 | Datagram Structure..................................................................................................14 | Datagram Structure..................................................................................................14 |
| 6.1.1 | (WRITE_notREAD).............................................................14 | (WRITE_notREAD).............................................................14 | (WRITE_notREAD).............................................................14 |
| 6.1.2 Data 6.2 Register Block Structure - Register | Mapping....................................................................14 | Mapping....................................................................14 | Mapping....................................................................14 |
| 6.2.1 Nomenclature of Read / Write | / Clear Read / Clear on Write of Registers ................15 | on | / Clear Read / Clear on Write of Registers ................15 |
| 6.2.2 Time Scaling by Clock Frequency | .............................................................................15 .................................................................26 | .............................................................................15 .................................................................26 | .............................................................................15 .................................................................26 |
| 6.2.3 Real World Units vs. Units of | the EXAMPLES..........................................................................................................................27 | TMC457 | the EXAMPLES..........................................................................................................................27 |
| 7.1 How | ...........................................................................................27 | ...........................................................................................27 | ...........................................................................................27 |
| 7.2 Set | to Get a Motor Running | to Get a Motor Running | to Get a Motor Running |
|  | Incremental Encoder Interface Parameters.................................................................27 OFNUMBER SYSTEMS.....................................................................................28 | Incremental Encoder Interface Parameters.................................................................27 OFNUMBER SYSTEMS.....................................................................................28 | Incremental Encoder Interface Parameters.................................................................27 OFNUMBER SYSTEMS.....................................................................................28 |
|  | NOTATION | NOTATION | NOTATION |
| 9 | PINNING, PACKAGE, AND ELECTRICAL DATA OFTHETMC457........................................29 | PINNING, PACKAGE, AND ELECTRICAL DATA OFTHETMC457........................................29 | PINNING, PACKAGE, AND ELECTRICAL DATA OFTHETMC457........................................29 |
| 9.1 |  |  |  |
|  | Pinning of TMC457.........................................................................................................29 9.1.1 Pull-Up / Pull-Down Resistances...............................................................................32 9.1.2 Blocking Capacitors..................................................................................................32 Package Outlines and Dimensions...................................................................................33 | Pinning of TMC457.........................................................................................................29 9.1.1 Pull-Up / Pull-Down Resistances...............................................................................32 9.1.2 Blocking Capacitors..................................................................................................32 Package Outlines and Dimensions...................................................................................33 | Pinning of TMC457.........................................................................................................29 9.1.1 Pull-Up / Pull-Down Resistances...............................................................................32 9.1.2 Blocking Capacitors..................................................................................................32 Package Outlines and Dimensions...................................................................................33 |
| 9.2 | Fine Pitch BGA Package with 144 Balls (FBGA144) of | Fine Pitch BGA Package with 144 Balls (FBGA144) of | Fine Pitch BGA Package with 144 Balls (FBGA144) of |
|  | MICRO CONTROLLER INTERFACE (SPI) | MICRO CONTROLLER INTERFACE (SPI) | MICRO CONTROLLER INTERFACE (SPI) |
| 10 |  |  |  |
|  | .........................................................................34 | .........................................................................34 | .........................................................................34 |
| 9.2.1 |  |  |  |
| TMC457-BC............................33 | TMC457-BC............................33 | TMC457-BC............................33 | TMC457-BC............................33 |

| 11 | CHARACTERISTICS.........................................................................................................35 |  |
| - | - | - |
| 12 | LITERATURE....................................................................................................................36 |  |
| 13 | REVISION HISTORY.........................................................................................................36 |  |
| 2.1 | Figures |  |
| Figure 1 : Functional Block Diagram of the TMC457........................................................................ | Figure 1 : Functional Block Diagram of the TMC457........................................................................ | 5 |
| Figure 2 : TMC457 with Piezo Motor Interface................................................................................. | Figure 2 : TMC457 with Piezo Motor Interface................................................................................. | 6 |
| Figure 3 : High Resolution Micro Stepping Configuration.................................................................. | Figure 3 : High Resolution Micro Stepping Configuration.................................................................. | 7 |
| Figure 4 : Stepper Motor Driver Configuration (SPI)......................................................................... | Figure 4 : Stepper Motor Driver Configuration (SPI)......................................................................... | 7 |
| Figure 5 : Outline of ABN Signals of an Incremental Encoder ........................................................... | Figure 5 : Outline of ABN Signals of an Incremental Encoder ........................................................... | 8 |
| Figure 6 : Incremental Encoder Signals Outline (AB w/o clear pulse N)............................................28 | Figure 6 : Incremental Encoder Signals Outline (AB w/o clear pulse N)............................................28 |  |
| Figure 7 : Package Outline Drawing FBGA144 - (JEDEC MO-192 VAR DAD-1) ..............................33 | Figure 7 : Package Outline Drawing FBGA144 - (JEDEC MO-192 VAR DAD-1) ..............................33 |  |
| Figure 8 : Timing Diagram of the Serial Micro Controller Interface ...................................................34 | Figure 8 : Timing Diagram of the Serial Micro Controller Interface ...................................................34 |  |
| Figure 9 - General IO Timing Parameters ......................................................................................35 | Figure 9 - General IO Timing Parameters ......................................................................................35 |  |
| 2.2 | Tables |  |
| Table 1 : PWMfrequency calculation for ChopSync TM ....................................................................12 | Table 1 : PWMfrequency calculation for ChopSync TM ....................................................................12 |  |
| Table 2: TMC457-BC Pin Out .......................................................................................................32 | Table 2: TMC457-BC Pin Out .......................................................................................................32 |  |
| Table 3 : Dimensions of FBGA144 (Note: BSC = Basis Spacing Between Centers) ..........................33 | Table 3 : Dimensions of FBGA144 (Note: BSC = Basis Spacing Between Centers) ..........................33 |  |
| Table 4: Timing Characteristics of the Micro Controller Serial Peripheral Interface (SPI) ...................34 | Table 4: Timing Characteristics of the Micro Controller Serial Peripheral Interface (SPI) ...................34 |  |
| Table 5 - Absolute Maximum Ratings ............................................................................................35 | Table 5 - Absolute Maximum Ratings ............................................................................................35 |  |
| Table 6 - DC Ccharacteristics Operating Conditions.......................................................................35 | Table 6 - DC Ccharacteristics Operating Conditions.......................................................................35 |  |
| Table 7 - Power Dissipation ..........................................................................................................35 | Table 7 - Power Dissipation ..........................................................................................................35 |  |
| Table 8 - General IO Timing Parameters........................................................................................35 | Table 8 - General IO Timing Parameters........................................................................................35 |  |

## 3 General Description

The TMC457 has been designed with Trinamic's background of more than 10 years of dedicated motion control ICs for stepper motors, like the former 6 axis controller TMC406, the low cost 3 axis controller TMC428 with its compatible successor TMC429, and the high-end controller TMC453 with its compatible successor TMC454. While there lie 10 years of development and experience between the TMC453 and the TMC457, the basic features look similar, but a lot of ideas, application know-how and customer feedback have been evaluated, sorted, and flown into the design. The intention in creating the TMC457 was to provide a motion controller that provides superior performance, which can hardly be achieved by software in a processor system, while providing a very easy-to-use interface to the programmer, which looks like the peripherals found in a microcontroller. The electronic gear shift / pre-scaling found in our other motion controllers was eliminated by extending position and velocity registers to 32 bits. This direct control makes it easy to use the full range and precision of parameter setting. The easyPID™ closed loop  PID  regulator  eases  the  achievement  of  control  loop  stability by  providing a  programmable hysteresis. Some features found in the TMC453 and TMC428 have been streamlined, to make them easier to  use  and  some  options  have  been  removed, like the  programmable  sequencer for many different motor types, bearing in mind the most common applications.

Figure 1 : Functional Block Diagram of the TMC457

<!-- image -->

## 4 TMC457 Block Diagram and Interfaces

Figure 1 shows the block diagram of the TMC457 motion controller. The TMC457 is equipped with a SPI interface for communication with the microcontroller. It uses a fixed data length of 40 bit - 8 bit

address and 32 data. The TMC457 has a driver SPI to directly control the TRINAMIC stepper motor drivers TMC236, TMC239, TMC246, and TMC249. It supports processing of StallGuard information to emulate a reference switch, when using TMC246 or TMC249. The TMC457 has step direction input and step direction outputs as well to allow the control of step direction power stages (like the TMC332) or for external monitoring of motion by step pulse counting. For high precision micro stepping the TMC457 is equipped with a DAC interface for LTC2602. This allows control of the TMC236 family with extended microstep resolution or control of external power drivers with the classical analog control. An incremental encoder interface is added for processing incremental encoders with digital quadrature signal outputs (ABN). The position available from the quadrature signal decoder is directly available as an input for the PID  position regulator. The  PID  regulator is for position  stabilization also  during motion.  The  PID regulator runs at an update rate of 100kHz and thus provides fastest response times.

## 4.1 Microcontroller Interface (SPI TM )

The  SPI  for  communication  with  the  microcontroller to  set  motion  control  parameters  (velocity, acceleration, bow, …) of the TMC457 and to send motion command for positioning (set target position) and continuous motion applications (set velocity).

## 4.2 Step Direction Inputs

In addition to the SPI for micro controller communication with the TMC457, the motion can be controlled externally via the step direction inputs STEP\_IN and DIR\_IN.

## 4.3 DAC (LTC2602) Interface

The  DAC interface directly controls LTC2602  from Linear  Technologies to  generate  analog  output signals (two channels for micro stepping of bipolar two-phase stepper motors) and four channels as required for PiezoLEGS motors from the company Piezo-Motors.

## 4.3.1 Piezo Motor Driver

The power four required power stages of the driver for the piezoelectric motor (PiezoLEGS) must be able to drive a 100nF capacitance at 3kHz with an amplitude of 48V each. A power stage with these capabilities is realized for the TMC457 evaluation board.

Figure 2 : TMC457 with Piezo Motor Interface

<!-- image -->

## 4.4 Stepper Motor Driver Interface (TMC236, TMC239, TMC246, TMC249)

The direct TRINAMIC driver interface of the TMC457 allows the TRINAMIC drivers to be controlled by the TMC457.

## 4.4.1 Stepper Motor Driver (high resolution micro stepping)

For high resolution micro stepping the TMC457 has an interface for dual SPI DAC LTC2602.

Figure 3 : High Resolution Micro Stepping Configuration

<!-- image -->

## 4.4.2 Stepper Motor Driver (low resolution micro stepping)

For low resolution micro stepping, a TRINAMIC driver can be  connected directly via SPI without an additional DAC. With this, one can drive with 16 times micro stepping.

Figure 4 : Stepper Motor Driver Configuration (SPI)

<!-- image -->

## 5 Functional Blocks and Registers

## 5.1 Ramp Generator

The ramp generator is the heart of the motion controller. It runs either ramp with linear velocity profile or ramp with s-shape velocity profile. The selection is done by the bow parameter. Setting bow to 0 selects linear  velocity profile.  Linear  ramps  perform  the  quickest motion,  by using the  maximum available acceleration at all times. But, since the acceleration becomes switched on and  off abruptly, system resonances can occur. They appear like an additional load on the motor, thus reducing the available useful portion of motor torque. Further, system resonances need some time to fade away, and this can costs valuable system time, if a complete stand still is required, before other actions can start. With the S-shaped ramp, resonances can be reduced. However, it is advised to choose the bow parameter as high as possible, in order to optimize positioning time.

The ramp generator provides different modes of operation:

1. A simple target-positioning based on  trapezoidal  ramps. This mode  uses a straight-forward algorithm to move the motor, and thus the resulting travel time is easily predictable and can be calculated based on start velocity, acceleration and target velocity. To enable this mode, set bow\_index =0.
2. For fully featured S-shaped ramps, select the bow\_index to smoothen the transition between the acceleration segments.
3. Hold mode is a simple mode, where the velocity is directly controlled by a register ( v\_target ). The motion controller does not limit acceleration.
4. Velocity  mode  provides  an  intermediate  mode  of  operation,  where  the  motion  controller approaches the target velocity based on the acceleration settings.

It should be  noted that the choice of the microstep resolution directly influences the complete  ramp generator parameter  settings, because  a  higher microstep resolution means  a  higher end  velocity setting, and thus a higher acceleration and a higher bow parameter to yield the same results. This way, the settings are scaled in a huge range, e.g., when changing between fullstep and highest resolution microstep.

## Attention:

At all times, all parameters may be changed, but it should be noted, that unexpected results may occur, when changing the bow parameter to a lower value during an acceleration phase, or when changing the acceleration or  deceleration parameter  to a  lower  value. In these  cases, the  maximum positioning velocity, respectively the  target position  could  be  exceeded,  in  case  the  new  values  do  not  allow decelerating quickly enough. Even an overrun of the register value could occur and lead to unexpected results. Under normal circumstances, the bow parameter will be fixed in an application.

Figure 5 : Outline of ABN Signals of an Incremental Encoder

<!-- image -->

## 5.2 ABN Incremental Encoder Interface

The TMC457 is equipped with an incremental encoder interface for ABN encoders that gives positions via digital incremental quadrature signals (usually named A and B) and a clear signal (usually named N for null of Z for zero). The N signal can be used to clear a position. It might be necessary to disable the clearing of the encoder position after the first N signal event because the encoder gives this signal once for each revolution and for most applications a motor turns more than one revolution.

The  encoder  constant  named enc\_const is  added  or  subtracted  on  each  position  change  of  the quadrature signals AB  of the incremental encoder. The encoder  constant enc\_const represents an unsigned fixed-point number (16.16) to facilitate the generic adaption between motors and encoders. In decimal mode, the lower 16 bit represent a number between 0 and 9999. This is especially important for piezo motors (PiezoLEGS) because they do not have a fixed step length. These motors achieve their very high positioning precision in the range of nanometers via closed loop control together with a position encoder.  For stepper  motors equipped  with incremental encoders the  fixed number  representation allows very comfortable parameterization. Additionally, gear can easily be taken into account.

The encoder counter named x\_enc holds the current determined encoder position. Different modes concerning handling  of  the  signals A,  B,  and  N  take  active low  and  active high  signals of  usual incremental encoders into account. For details, please refer to the register mapping section 6 Register Mapping, page 14 ff.

The register enc\_status holds the status concerning event of the ABN signals. The register enc\_latch stores the actual encoder position on an N signal event. The register x\_latch stores the position while a reference switch event occurs.

A register named enc\_warn\_dist (encoder warning distance) is used to generate an interrupt via the TMC457 interrupt controller if the distance between encoder position and actual position is larger than enc\_warn\_dist . The calculated error pid\_e is available from the PID controller unit. Therefore, the PID controller needs to be enabled.

## 5.2.1 Setting the encoder to match the motor resolution:

Encoder example settings for motor parameters: 2048 µsteps, 200FS → 409600 / U Factor = FS*µS / encoder resolution

| Encoder example settings for a 200 fullstep motor with2048 microsteps | Encoder example settings for a 200 fullstep motor with2048 microsteps | Encoder example settings for a 200 fullstep motor with2048 microsteps |
| - | - | - |
| Encoder resolution | required encoder factor | comment |
| 200 | 2048 |  |
| 360 | 1137,7778 = 74565404,4444 / 2^16 = 11377777,7778 / 10000 | No exact match possible! |
| 500 | 819,2 = 53687091,2 / 2^16 = 8192000 / 10000 | exact match with decimal setting |
| 1000 | 409,6 | exact match with decimal setting |
| 1024 | 400 |  |
| 3600 | 113,7778 | No exact match possible! |
| 4000 | 102,4 | exact match with decimal setting |
| 4096 | 100 |  |
| 8192 | 50 |  |
| 16384 | 25 |  |
| 32768 | 12.5 |  |

## 5.3 Vector control

The vector control unit allows a load angle based motor control. This makes the motor behave like a servo motor, i.e. it can  be  overloaded  or stopped, and  will later on  catch up  again, using the  PID regulator. Therefore, be careful to also activate the PID regulator!

Vector control is only possible using binary encoder resolutions, because no decimal setting is available. Low resolution decimal encoders still give a match.

| Vector control example settings for a 200 fullstepmotor | Vector control example settings for a 200 fullstepmotor | Vector control example settings for a 200 fullstepmotor |
| - | - | - |
| Encoder resolution | required vector encoder factor | venc_us_const |
| 512 | 25 | 1600 |
| 1024 | 12.5 | 800 |
| 2048 | 6.25 | 400 |
| 4096 | 3.125 = 3 1/8 | 200 |
| 8192 | 1.5625 = 1 9/16 | 100 |
| 16384 | 0.78125 = 25/32 | 50 |
| 32768 | 0.390625 = 25/64 | 25 |

A 400 fullstep motor needs the double setting

Different load angle limits above 90° allow for field weakening operation, which gives a faster motor operation.

## 5.3.1 Initialization of vector control mode

A precise initialization of the vector control mode is critical for best functionality. Also, the encoder needs to have an absolute precision, which is at least ½ fullstep of the motor.

For a newly assembled drive, an initial initialization is necessary. This initialization requires that the motor  does  not  see  any  mechanical  load  during  initialization.  Later  on,  the  vector  control  can  be initialized  with  a  stored  offset  from  the  initial  initialization,  using  absolute  position  information,  for example based on the encoder N channel.

For initial initialization, the following procedure can be followed:

The actual encoder position venc\_us\_pos needs to be initialized for vector control. The position must match selected microstep\_adr bits, when the motor is unloaded in its exact position. This for example can be accomplished, by switching the motor to a high standby torque after power on.  Directly after a power on, all microstep\_adr bits are zero. Now, the motor will be in the exact zero position, as long as it sees no mechanical load. Therefore, now the venc\_us\_pos can be initialized with zero, in order to match the encoder angle to the electrical angle of the motor.

When the absolute position of the encoder is known, the vector control register venc\_us\_pos can be initialized based on this information. Therefore, the encoder needs to be read out, or the N channel needs to be found, and afterwards the stored offset can be added to the absolute position and be written to venc\_us\_pos .  Be sure to do this in a high priority procedure, because the encoder should not advance a step in the meantime. If this cannot be guaranteed, a check and iteration should be done.

## 5.4 PID Controller - easyPID TM

The  PID  (Proportional  Integral Differential)  controller calculates a  velocity v  based  on  a  position difference error pid\_e = enc\_x - x\_actual where enc\_x is the actual position- the real mechanical position -determined by the incremental encoder interface and x\_actual is the actual position of the micro step sequencer -the position the TMC457 assumes to be the actual one. With this, the TMC457 moves with this (signed) velocity v until  the  actual position- measured by the incremental encoder  -match. The velocity v to minimize the error e is calculated by

<!-- formula-not-decoded -->

The motor moves with this velocity v = pid\_v\_actual until the error e(t) vanishes resp.  falls below a programmed limit - the hysteresis pid\_tolerance. Primary, the PID regulator is parameterized  by its basic parameter P, I, D represented by registers pid\_p,  pid\_i, pid\_d.  Setting pid\_d  = 0 makes a PI regulator, additionally  setting pid\_i  =  0  makes  a  P  regulator. For  micro controller interaction,  the

parameter pid\_dv\_cpu is added to the pid\_v\_actual. The readable register pid\_dv\_clip holds the actual value of clipping done by the PID controller of the TMC457.

Due to constraints of practical real word application, the integer part of the PID regulator can be clipped to a limit named pid\_iclip. Without this, the integral part of the PID regulator pid\_isum increases with each time step by pid\_i*pid\_e as long as the motor does not follow. The actual error can be read out from register pid\_e. The integration over time of the error e  is done  with a fixed clock frequency of fPID\_INTEGRAL[Hz] = fCLK[Hz] / 128. The time scaling for the deviation with respect to time of the error is controlled by the register named pid\_clk\_div.

A stabilization of the  target position by programmable hysteresis is integrated to avoid oscillations of regulation when the actual position is close to the real mechanical position. The PID controller of the TMC457 is fast -  programmable up  to  approximate 100kHz update  rate at fCLK  = 16  MHz of  the TMC457 - so that it can be used during motion to stabilize the motion. The parameterization of the PID controller of the TMC457 occurs in a direct way. Due to this, it is named easyPID TM . Nevertheless, the parameterization of a PID controller might need a detailed knowledge of the application and the dynamic of the mechanics that is controlled by the PID controller. Additionally, a special control register allows software interaction for additional feedback control algorithms that can be implemented within the micro controller used to parameterize the TMC457.

## 5.5 Step Direction Output Interface

The TMC457 is equipped with step direction outputs (STEP, OUT). In Addition, it is equipped with a socalled X\_STEP output. A pulse on this output represents a number of (micro) steps. It is configured by the register named pulse\_xstep\_div. The TMC457 is able to generate step pulses with up to its clock frequency fCLK[Hz]. Because a step frequency in the range of the clock frequency of the TMC457 might be too high for usual step direction drivers, an additional step output named X\_STEP (extended step) is available. The X\_STEP represents a number of steps to be done at a lower frequency. The threshold that selects between step pulses and extended step pulses is programmable. This can be parameterized to give full steps on the XSTEP output of the TMC457.

## 5.6 Step Direction Input Interface for multi axis interpolation

The TMC457 is equipped with step direction inputs (STEP\_IN, DIR\_IN). This allows using the TMC457 with an external ramp generator. A number of TMC457 can be synchronized by interconnecting the step direction inputs and  outputs via a  switch matrix. One TMC457  is used as master and  its step  and direction output is fed to the other TMC457. They can be programmed to follow the master pulses scaled by the 15-bit factor sd\_scale (and sign). This way, multi-axis interpolation can be realized. The slave motion  thus  always is equal  or  slower  than  the  master. When  programming the  master axis, the maximum allowed acceleration and velocity values of the slave axis have to be considered.

The step input is sampled once per system clock. Thus, the maximum input frequency is equal to the half system clock frequency. Please remark, that this also limits the master velocity during interpolated moves.

## 5.7 Reference Switch and Stop Switch Interface

The TMC457 is equipped with reference switch that can be programmed for automatic actions. For details, please refer to the register mapping section 6 Register Mapping, page 14 ff. The reference switch inputs are available to store a position on a reference switch event. Additionally, these inputs can be enabled to force a stop.

## 5.8 Micro Step Sequencer

The micro step sequencer can be programmed for different micro step resolutions. The sequencer controls the mixed decay feature of TRINAMIC stepper motor drivers. Current scaling is also done under control of the sequencer. When using TMC246 or TMC249 the StallGuard TM  threshold is under control of the sequencer. A readable register holds the TRINAMIC stepper motor driver status bits and diagnosis bits.

## 5.8.1 ChopSync TM  CHOPCLK

To use the ChopSync TM  feature together with a TRINAMIC stepper motor driver the output CHOPCLK of the TMC457 has to be connected to the PWM oscillator input OSC of the TRINAMIC stepper

motor driver (TMC236, TMC239, TMC246, or TMC249) - without a capacitor at the OSC input. The recommended chopper frequency fOSC for the TRINAMIC stepper motor driver is 36kHz. The chopper frequency should  not  be  below  25kHz  and  must be  lower  than  50kHz.  The chopper  frequency is programmed via the register chop\_clk\_div.

Warning: A chopper clock signal with a too high frequency might damage the stepper motor driver due to dynamic power dissipation overload.

Table 1 : PWM frequency calculation for ChopSync TM

| fCLK[Hz] | fOSC[Hz] | chop_clk_div | chop_clk_div |
| - | - | - | - |
| 16.000.000 | 36.000 | 0x1BC | (=444) |
| 16.000.000 | 25.000 | 0x280 | (=640) |
| 8.000.000 | 36.000 | 0x0DE | (=222) |
| 8.000.000 | 25.000 | 0x140 | (=320) |
| fCLK[Hz] | fOSC[Hz] | fCLK[Hz] / fOSC[Hz] |  |

## 5.9 Type and Version Register / Version specific notes and known bugs

The type of the controller and its version can be read out from a register. For the TMC457 version 1.02 one gets 0x00457102 reading the type and version register. This allows hardware detection. Reading the version allows handling of different version by a single software version.

| Version | Bug | Description and workaround |
| - | - | - |
| 1.02 | AMAX lower limit with linear ramps | When using linear ramps, settingAMAXto a value lower than 128 results in a strangepositioning behavior, when AMAX and DMAX differ. This is due to an internal rounding which resultsinAMAX being used for deceleration rather than DMAXor viceversa. This bug will be corrected in future versions. Workaround: UseAMAX values above 128, when AMAX and DMAXare required to be different. AMAXvalues below 128 are typically only required,when working with low microstepping resolutions. Alternative:Use S-shaped ramps. |
| -1.03 | Stop switches do not become disabled at move in opposite direction while actual velocity is zero | When the motor becomes stopped by a stop switch, a movement into the opposite direction is not possible without disabling the stop switch. The reason is that the stop switches are active in any direction when velocity is zero. This bug will be corrected in future versions. Workaround: Disable stop switchwhen moving into opposite direction. |
| 1.04 | - | Actual Version |

## 5.10  Interrupt Controller

The interrupt controller is programmable for different conditions. If an interrupt condition occurs the open drain  output  nINT is pulled  to  low  (activated) if  the  interrupt  mask  for  the  corresponding  interrupt condition is enabled.

## 5.11  Sine Wave Look-up Table (SIN-LUT) Access and Parameterization

The TMC457 is equipped with an internal RAM (8192 addresses x 12-bit data) to hold a sine wave lookup table for micro stepping. This look-up table must be initialized first after power up of the TMC457. Depending on the type of motor, a dedicated sine wave table has to be written into the internal RAM of the TMC457. For both, 8192  values of  12-bit integer have to  be calculated. The sine LUT RAM  is accesses via two register addresses, one for read and one for write.

Important Hint: When reading data from RAM, the read data are valid with the next read access. So, the read data are pipelined with a delay of one SPI datagram.

## 5.11.1 Calculation of the Sine Wave Look-Up-Table to drive a Piezo Motor

```
y(x) = 4096 + 4095 * sin(2  * x/8192 - 2*  /8)  with x = 0, 1, 2, 3, …, 8189, 8190, 8191.
```

## 5.11.2 Calculation of the Sine Wave Look-Up-Table to drive a Stepper Motor

```
y(x) = abs( 4095 * sin(2  * x/8192) )  with x = 0, 1, 2, 3, …, 8189, 8190, 8191.
```

With offset, to adjust current zero crossing, the formula becomes

```
y(x) = offset + abs( (4095 - offset) * sin(2  * x/8192) )  with x = 0, 1, 2, 3, …, 8189, 8190, 8191.
```

The offset has a theoretical range of 0 to 4094. For a practical application, the offset will lie between 0 and 100. When using current scaling, the offset also becomes scaled down - this may be needed to be taken into account!

## 6 Register Mapping

## 6.1 SPI Datagram Structure

The TMC457 uses 40 Bit SPI TM  (Serial Peripheral Interface, SPI is Trademark of Motorola) datagrams for communication with a microcontroller. Microcontrollers which are equipped with hardware SPI are typically able to communicate with integer multiples of 8 bit.

Each datagram sent to the TMC457 is composed of an address byte followed by four data bytes. This allows direct 32 bit data word communication with the register set of the TMC457.  Each register is accessed via 32 data bits even if it uses less than 32 data bits.

For simplification, each register is specified by a one-byte address, where the reading address is given with the most significant bit = '0'. For a write access, the most significant bit of the address byte is '1'. Most registers are write-only registers, some can be read additionally, and there are also some read only registers.

## 6.1.1 Selection of Write / Read (WRITE\_notREAD)

The read and write selection is controlled by the MSB of the address byte (bit 39 of the SPI datagram). This bit is '0' for read access and '1' for write access. So, the bit named W is a WRITE\_notREAD control bit. The active high write bit is the MSB of the address byte. So, 0x80 has to be added to the address for a write access.

Example: For a read access to the register (x\_actual) with the address 0x01, the address byte has to be set to 0x01. For a write access to the register (x\_actual) with the address 0x01, the address byte has to be set to 0x80 + 0x01 = 0x81. For read access, the data bit might have any value ('-'). So, one can set them to '0'.

READ   x\_actual

datagram  0x01000000000;

WRITE x\_actual := 0x89ABCDEF;

datagram  0x8189ABCDEF;

| TMC457 SPI Datagram Structure |
| - |

## 6.1.2 Data Alignment

All data are right aligned. Some registers represent unsigned (positive) values, some represent integer values (signed) as two's complement numbers, single bits or groups of bits are represented as single bits respectively as integer groups.

## 6.2 Register Block Structure - Register Mapping

All parameterizations take place by register writes. The access to the registers is via SPI. The ramp generator register set enfolds  basic motion  control  parameters, a  ramp  generator  register set,  an incremental encoder register set, a PID controller register set - named  easyPID TM , a step direction output configuration register set, a reference switch configuration register set, a micro step sequencer configuration register, a type &amp; version register, an interrupt configuration register, and a sine wave lookup table (LUT) RAM port register.

## 6.2.1 Nomenclature of Read / Write / Clear on Read / Clear on Write of Registers

Units are written in are given in brackets, e.g. [micro steps]. Read only registers are designated by R. Read only registers with automatic clear (C) on read are designated by R+C. Registers that are cleared on write are designated by W+C. Write only registers are designated by W.

## 6.2.2 Time Scaling by Clock Frequency

Time is scaled by the the clock frequency of the TMC457. This scales velocity, acceleration, and bow. So, velocity is given in unit [micro steps per time] and not as [micro steps per second], acceleration is given in  unit  [micro  steps  per  time^2]  and  not  unit  [micro  steps  per  second^2].  Formulas  for  the conversion into units based on time in seconds is given in section 0, page 26.

| Ramp Generator Register Set - Basic Motion Control Parameters | Ramp Generator Register Set - Basic Motion Control Parameters | Ramp Generator Register Set - Basic Motion Control Parameters | Ramp Generator Register Set - Basic Motion Control Parameters | Ramp Generator Register Set - Basic Motion Control Parameters | Ramp Generator Register Set - Basic Motion Control Parameters |
| - | - | - | - | - | - |
| R/W | Addr | Bits | Register | Description | Range [Unit] |
| RW | 0x00 | 9…0 | mode | bit 1,0: ramp_mode 00 = positioning mode 01 = reserved 10 = velocity mode 11 = hold mode bit 2: step_dir_enable bit 4: shaft bit 8: PID_on bit 9: PID_base v_actual | default = %0000000010 |
| RW | 0x01 | 31…0 | x_actual | Actual position | ± [µsteps] |
| R | 0x02 | 31…0 | v_actual | Actual velocity | ± [µsteps / t] |
| W | 0x03 | 30…0 | v_max | Maximum velocity for positioning mode | 0 to $7FFF0000 for any a_max [µsteps / t] |
| W | 0x04 | 31…0 | v_target | Target velocity The signdetermines the direction in velocity mode and hold mode. | ± $7FFF0000 for any a_max [µsteps / t] |
| W | 0x05 | 23…0 | a_max | Acceleration, unsigned fixed point 16.8 representation | 0 to $FFFFFD [µsteps / t^2] |
| W | 0x06 | 23…0 | d_max | Deceleration parameter, unsigned Fixed point 16.8 representation The effective deceleration with s-ramp enabled is 15/16 of d_max . | 0 to $FFFFFD [µsteps / t^2] |
| W | 0x07 | 23…0 | d_stop | Deceleration for stop event, for security reason it is with bow = 0 | [µsteps / t^2] |
| W | 0x08 | 4…0 | bow_max | S-Ramp configuration 0=linear ramp (trapezoid) bow_index = 1, 2, 3, …, 18  bow_value = 1, 2, 4, …, 262144 | bow_value [µsteps / t^3] |
| W | 0x09 | 31…0 | x_target | Target position for automatic ramp in unit microsteps | ± [µsteps] |
| W | 0x0A | 31…0 | x_compare | POSCOMP output function: The position x_compare is compared either with x_actual or with the encoder position enc_x. (Selection bit: enc_clr_mode .12.) POSCOMP becomes 0 : for x_actual ≤ x_compare 1 : for x_actual > x_compare | ± [µsteps] |
| R | 0x0B | 4…0 | status | bit 0: target_pos_reached bit 1: target_v_reached bit 2: v_is_zero bit 3: - (reserved) bit 4: enc_warn_dist |  |
| R | 0x0C | 31…0 | a_actual | Actual accelerationvalue Important note: a_max resp. d_max can be exceeded by up to 1/1024 of the bow_value if 1/1024*bow_value is not an integer divider of a_max resp. d_max | 0, …,± a_max resp. d_max resp. d_stop; [µsteps / t^2] |
| W | 0x0D | 15…0 | sd_scale | Step Direction input control: bit 14…0: sd_scaler | dir & c (c  accumulatio n constant-1) |
|  | 0x0E | - | - | bit 15: sd_scale_sign reserved |  |
| W | 0X0F | 23…0 | a_max_ d_max | Sets a_max and d_max to the same value with a single write access to register a_max_d_max | [µsteps / t^2] |

| 0x00: mode - Ramp Generator Register | 0x00: mode - Ramp Generator Register | 0x00: mode - Ramp Generator Register | 0x00: mode - Ramp Generator Register | 0x00: mode - Ramp Generator Register |
| - | - | - | - | - |
| R/W | Bit | Function | Valu e | Description |
| RW | 1,0 | ramp_ mode | 00 | positioning mode |
| RW | 1,0 | ramp_ mode | 01 | reserved |
| RW | 1,0 | ramp_ mode | 10 | velocity mode (default mode on RESET) |
| RW | 1,0 | ramp_ mode | 11 | hold mode (sets v_actual equal to v_target) |
| RW | 2 | step_dir_ enable | 0 | step direction inputs are ignored |
| RW | 2 | step_dir_ enable | 1 | The step and direction inputs (STEP_IN, DIR_IN) become scaled by sd_scale . In this mode, x_target becomes directly controlled by the scaled step inputs. In order to allow the motor to directly follow the control signals, set to positioning mode and set a high accelerationvalue a_max_d_max with bow set to zero. |
| RW | 4 | shaft | 0 | Normal direction of the output pulse generator |
| RW | 4 | shaft | 1 | Inverts the direction of the output pulse generator |
| RW | 8 | PID_on | 0 | PID controller is completely off, all values are frozen. The output pulse generator is fed by v_actual directly. |
| RW | 8 | PID_on | 1 | PIDcontroller is on. This mode alsoallows access tothePID error pid_e , which is required for a number of other functions. For normal operation, also set PID_base flag to v_actual base. |
| RW | 9 | PID_base | 0 | The pulse generator output is controlled by the PID calculation result only. The motor will not move, if PID result is zero. |
| RW | 9 | PID_base | 1 | PID output base is v_actual . The PID result is added to the velocity output generated by the ramp generator and becomes clipped to 2^31-1. |

| 0x08: bow_max - Ramp Generator Register | 0x08: bow_max - Ramp Generator Register | 0x08: bow_max - Ramp Generator Register | 0x08: bow_max - Ramp Generator Register | 0x08: bow_max - Ramp Generator Register |
| - | - | - | - | - |
| R/W | Bit | Function | Valu e | Description |
| W | 4…0 | bow_index | 0 | The ramp generator uses trapezoid ramps. This corresponds to an infinite bow value. |
| W | 4…0 | bow_index | 1 to 18 | Bow for s-shaped ramps in logarithmic representation.Ahighbow value leads to a shorterbow phase. The bow_value is added with 1/1024 f CLK [Hz] to acceleration a_actual up to the value set by a_max for acceleration resp. d_max for deceleration. bow_value = 2^( bow_index-1) bow_index = 1, 2, 3, …, 18  bow_value = 1, 2, 4, …, 262144 Attention on bow setting : The resulting bow_value must not exceed A_MAX or D_MAX setting. Otherwiseoscillations may result. |

| 0x0b: status - Ramp Generator Register | 0x0b: status - Ramp Generator Register | 0x0b: status - Ramp Generator Register | 0x0b: status - Ramp Generator Register | 0x0b: status - Ramp Generator Register |
| - | - | - | - | - |
| R/W | Bit | Function | Valu e | Description |
| R | 0 | target_pos _reached | 1 | Signals that the motor has stopped at the target position ( x_actual = x_target ), or at a position determined by PositionLimit_L or PositionLimit_R. |
|  | 1 | target_v_ reached | 1 | Signals that v_actual has reached v_target , respectively v_max during an automatic ramp. |
|  | 2 | v_is_zero | 1 | Signals that the motor has stopped. |
|  | 3 | - | - | Unused (reserved) |
|  | 4 | enc_warn_ dist_status | 1 | Signals that the deviation between encoder position and actual ramp position exceeds the warning threshold enc_warn_dist . |

| 0x0D: sd_scale - Ramp Generator Register | 0x0D: sd_scale - Ramp Generator Register | 0x0D: sd_scale - Ramp Generator Register | 0x0D: sd_scale - Ramp Generator Register | 0x0D: sd_scale - Ramp Generator Register |
| - | - | - | - | - |
| R/W | Bit | Function | Valu e | Description |
| W | 14...0 | sd_scaler | x | Each step input pulse counts up resp.down x_target by (x+1) / (2^15) |
| W | 15 | sd_scale_ | 0 | Count up, when direction input is positive |
| W | 15 | sign | 1 | Count down, when direction input is positive |

| Encoder Register Set | Encoder Register Set | Encoder Register Set | Encoder Register Set | Encoder Register Set | Encoder Register Set |
| - | - | - | - | - | - |
| R/W | Addr | Bits | Register | Description | Range [Unit] |
| W | 0x10 | 31…0 | enc_const | Accumulation constant, 16 bit integer part, 16 bit fractional part enc_x accumulates +/- enc_const / (2^16* enc_x) (binary) or +/- enc_const / (10^4* enc_x) (decimal) To switch between decimal and binary setting, see enc_mode bit 13. Use the sign, to match rotation direction! | binary: ± [µsteps/2^16] ±(0…32767.0… 65535) decimal: ±(0…32767.0… 9999) default = 1.0 (=65536) |
| RW | 0x11 | 31…0 | enc_x | Actual encoder position | ± [µsteps] |
| W | 0x12 | 12…0 | enc_mode | bit 0 : pol_A bit 1 : pol_B bit 2 : pol_N bit 3 : ignore_AB bit 4 : clr_cont bit 5 : clr_once |  |

| 0x12: enc_mode - Encoder Register | 0x12: enc_mode - Encoder Register | 0x12: enc_mode - Encoder Register | 0x12: enc_mode - Encoder Register | 0x12: enc_mode - Encoder Register |
| - | - | - | - | - |
| R/W | Bit | Function | Valu e | Description |
|  | 0 | pol_A | x | A polarity when Nis active |
|  | 1 | pol_B | x | B polarity when Nis active |
|  | 2 | pol_N | x | defines polarity of N |
|  | 3 | ignore_AB | x | IgnoreA and B polarity |
|  | 4 | clr_cont | 1 | continuous clear while Nis active (clear once per revolution) |
|  | 5 | clr_once | 1 | N event enable, clear on next N event |
|  | 6 | pos_edge | 1 | N positiveedge trigger(whenN becomes active) Disables Nlevel control |
|  | 7 | neg_edge | 1 | N negativeedge trigger (when Nbecomes inactive) Disables Nlevel control |
|  | 8 | clr_enc_x | 0 | Upon N event, the enc_x becomes latched to enc_latch only |
|  | 8 | clr_enc_x | 1 | Additionally clear encoder counter enc_x at N-event |
|  | 9 | - |  | - (reserved) |
|  | 10 | - |  | - (reserved) |
|  | 11 | - |  | - (reserved) |
|  | 12 | x_comp_ sel_enc | 0 | Source for POSCOMP: x_compare is compared to x_actual |
|  | 12 | x_comp_ sel_enc | 1 | x_compare is compared to enc_x |
|  | 13 | enc_sel_ decimal | 0 | Encoder divisor binary: Counts in n/65536 |
|  | 13 | enc_sel_ decimal | 1 | Encoder divisor decimal: Counts in n/10000 |

| Vector Control Register Set | Vector Control Register Set | Vector Control Register Set | Vector Control Register Set | Vector Control Register Set | Vector Control Register Set |
| - | - | - | - | - | - |
| R/W | Addr | Bits | Register | Description | Range [Unit] |
| W | 0x17 | 11…0 | venc_us_ const | Accumulation constant, 6 integer part, 6 bit fractional part venc_us_const = 64*(motor full steps per rotation) / encoder resolution 0.0: vector control off Use the sign, to match rotation direction! | ± [µsteps/64] default = 0 (off) |
| RW | 0x18 | 7…0 | venc_us_ pos | Actual encoder position (use for initialization of function - position must match selected microstep_adr bits) | [256 / electrical period] |
| W | 0x19 | 9…8, 1…0 | venc_us_ sel | bit 0,1 : venc_microstep_resolution 00 = 2048 microsteps 01 = 1024 microsteps 10 = 256 microsteps 11 = 64 microsteps selects bits from microstep_adr (0x33) to match one electrical period |  |
| W | 0x19 | 9…8, 1…0 | venc_us_ sel | bit 8, 9 : venc_phi_load_sel 00 = 90° 01 = 101,25° 10 = 112,5 ° 11 = 121,75° selects maximummotor load angle |  |

| 0x19: venc_us_sel - Vector Control Register | 0x19: venc_us_sel - Vector Control Register | 0x19: venc_us_sel - Vector Control Register | 0x19: venc_us_sel - Vector Control Register | 0x19: venc_us_sel - Vector Control Register |
| - | - | - | - | - |
| R/W | Bit | Function | Valu e | Description |
| W | 1, 0 | venc_us_ sel | 00 | 2048 microsteps: microstep_adr bits 12 downto 5 are used to determine angle within one electrical period |
| W | 1, 0 | venc_us_ sel | 01 | 1024 microsteps: microstep_adr bits 11 downto 4 are used to determine angle within one electrical period |
| W | 1, 0 | venc_us_ sel | 10 | 256 microsteps: microstep_adr bits 9 downto 2 are used to determine angle within one electrical period |
| W | 1, 0 | venc_us_ sel | 11 | 64 microsteps: microstep_adr bits 7 downto 0 are used to determine angle within one electrical period |
| W | 9, 8 | venc_phi_ load_sel | 00 | vector encoder function load angle limit to +/- 90° (64/256 of an electrical period) (max. torque) |
| W | 9, 8 | venc_phi_ load_sel | 01 | +/- 101.25° (72/256 of an electrical period) |
| W | 9, 8 | venc_phi_ load_sel | 10 | +/- 112,5° (80/256 of an electrical period) |
| W | 9, 8 | venc_phi_ load_sel | 11 | +/- 123,75° (88/256 of an electrical period) (max. velocity) |

| PID Register Set - easyPID TM | PID Register Set - easyPID TM | PID Register Set - easyPID TM | PID Register Set - easyPID TM | PID Register Set - easyPID TM | PID Register Set - easyPID TM |
| - | - | - | - | - | - |
| R/W | Addr | Bits | Register | Description | Range |
| W | 0x20 | 23…0 | pid_p | P parameter (unsigned) update frequency f CLK /128; Result: pid_e * pid_p /256 (becomes clipped to +/-2^31) | (0: disable) |
| W | 0x21 | 23…0 | pid_i | I parameter (unsigned) Result: ( pid_isum /256)* pid_i /256 (becomes clipped to +/-2^31) | (0: disable) |
| W | 0x22 | 23…0 | pid_d | D parameter (unsigned), pid_e is sampled with a frequency of (f CLK [Hz]/128/ pid_d_clkdiv ). Result: ( pid_e _last- pid_e _now) * pid_d (The delta-error ( pid_e _last- pid_e _now) becomes clipped to +/-127) | (0: disable) |
| W | 0x23 | 14…0 | pid_iclip | Clipping parameter for pid_isum Clipping of ( pid_isum *2^16* pid_iclip ) | 0…$7F80 |
| R W+C | 0x24 | 31…0 | pid_isum | PID integratorsum (signed) Updated with f CLK [Hz]/128 Cleared to zero upon write access | ± |
| W | 0x25 | 7…0 | pid_d_ clkdiv | Clock divider for D part calculation D-part is calculated with a frequency of: f CLK / ( pid_d_clkdiv *128) ( Attention : pid_d_clkdiv =0results in 256) | 1…255, 0 = 1…256 |
| W | 0x26 | - | - | - | - |
| W | 0x27 | 30…0 | pid_dv_clip | Clipping parameter for PID calculation result pid_v_actual pid_v_actual = v_actual + clip(PID_result, pid_dv_clip ) | bits 7…0are always 0 (0: disable PID) |
| R | 0x28 | 23…0 (31… 0) | pid_e | Position deviation (for monitoring) pid_e = enc_x - x_actual (clipped to +/-2^23) | ±2^23 |
| R | 0x29 | 31…0 | pid_v_actual | PID calculation result (with PID_base =0) resp. PID_result+ v_actual ( PID_base =1) (clipped to +/-2^31) | ± |
| W | 0x2A | 19…0 | pid_tolerance | Tolerance for PID regulation If the absolute value of the error pid_e is below pid_tolerance after an exact hit, then the pid_error_in becomes 0 and |  |

| pid_i_sum is set to zero, until the tolerance zone is left again. |
| - |

## Step Direction Output Configuration Register Set

| R/W | Addr | Bits | Register | Description | Range |
| - | - | - | - | - | - |
| W | 0x30 28…0 | pulse_max |  | Velocity threshold for resolution indication output HIRES_OUT If v_actual ≥ pulse_max then output HIRES = 1 The driver stagecando extended steps based on XSTEP_OUT | bits 20…0 are always 0 |
| W | 0x31 | 15…0 | pulse_xstep_div | Pulse divisor for XSTEP_OUT output control One XSTEP_OUT pulse is generated after each pulse_xstep_div steps | 1…65535 default=16 |
| W | 0x32 | 0 | step_dir_mode | 0: disableSTEP_OUT delay 1: enable STEP_OUT delay after a change of the direction(DIR_OUT) (It is recommendedto disablethe delay, unless a step / direction drive is used) |  |
| RW | 0x33 | 12…0 | microstep_adr | Actual micro step position within look- up table |  |
| W | 0x34 | 11…0 | stdby_delay | Stand-by delay, time is given in 1/f CLK / 2^16 |  |
| W | 0x35 | 7…0 | pulse_length | Pulse length in clock periods for STEP_OUT and XSTEP_OUT outputs (DIR_OUT remains stable during STEP_OUT active, XSTEP_OUT occurs 2 clock periods later) |  |

| Reference Switch ConfigurationRegister Set | Reference Switch ConfigurationRegister Set | Reference Switch ConfigurationRegister Set | Reference Switch ConfigurationRegister Set | Reference Switch ConfigurationRegister Set | Reference Switch ConfigurationRegister Set |
| - | - | - | - | - | - |
| R/W | Addr | Bits | Register | Description | Range |
| RW | 0x40 |  | switch_mode | bit 0: stop_L |  |
| RW | 0x40 |  | switch_mode | bit 1: stop_R |  |
| RW | 0x40 |  | switch_mode | bit 2: pol_stop_L |  |
| RW | 0x40 |  | switch_mode | bit 3: pol_stop_R |  |
| RW | 0x40 |  | switch_mode | bit 4: swap_LR |  |
| RW | 0x40 |  | switch_mode | bit 5: soft_stop |  |
| RW | 0x40 | 13…0 | switch_mode | bit 6: en_lim_L |  |
| RW | 0x40 |  | switch_mode | bit 7: en_lim_R |  |
| RW | 0x40 |  | switch_mode | bit 8: latch_L_act |  |
| RW | 0x40 |  | switch_mode | bit 9: latch_L_inact |  |
| RW | 0x40 |  | switch_mode | bit 10: latch_R_act |  |
| RW | 0x40 |  | switch_mode | bit 11: latch_R_inact |  |
| RW | 0x40 |  | switch_mode | bit 12: en_latch_enc |  |
| RW | 0x40 |  | switch_mode | bit 13: SG_stop |  |
| R, R+C | 0x41 | 6…0 | switch_status | bit 0 : status_stop_L |  |
| R, R+C | 0x41 | 6…0 | switch_status | bit 1 : status_stop_R |  |
| R, R+C | 0x41 | 6…0 | switch_status | bit 2 : status_latch_L |  |
| R, R+C | 0x41 | 6…0 | switch_status | bit 3: status_latch_R |  |
| R, R+C | 0x41 | 6…0 | switch_status | bit 4: event_stop_L |  |
| R, R+C | 0x41 | 6…0 | switch_status | bit 5: event_stop_R |  |
| R, R+C | 0x41 | 6…0 | switch_status | bit 6: event_stop_SG |  |
| W | 0x42 | 31…0 | pos_limit_L | Software controlled stop position, programmable virtual stop switch If enabled, the motor will automatically slow down and come to a stop at the pos_limit rather than crossing it. |  |
| W | 0x43 | 31…0 | pos_limit_R | Software controlled stop position, programmable virtual stop switch If enabled, the motor will automatically slow down and come to a stop at the pos_limit rather than crossing it. |  |

| 0x40: switch_mode - Reference Switch Configuration Register | 0x40: switch_mode - Reference Switch Configuration Register | 0x40: switch_mode - Reference Switch Configuration Register | 0x40: switch_mode - Reference Switch Configuration Register | 0x40: switch_mode - Reference Switch Configuration Register |
| - | - | - | - | - |
| R/W | Bit | Function | Valu e | Description |
| R/W | 0 | stop_L | 1 | Enable stop switchleft |
| R/W | 1 | stop_R | 1 | Enable stop switchright |
| R/W | 2 | pol_stop_L | 0 | Left stop switchis positiveactive(STOP_L=1 stops motor) |
| R/W | 2 | pol_stop_L | 1 | Left stop switchis negative active(STOP_L=0 stops motor) |
| R/W | 3 | pol_stop_R | 0 | Right stop switchis positiveactive(STOP_R=1 stops motor) |
| R/W | 3 | pol_stop_R | 1 | Right stop switchis negative active(STOP_R=0 stops motor) |
| R/W | 4 | swap_LR | 0 | STOP_L stops motor when driving in negative direction, STOP_R stops motor when driving in positive direction |
| R/W | 4 | swap_LR | 1 | Stop inputs are swapped: STOP_R stops motor when driving in negativedirection, STOP_L stops motor when driving in positive direction |
| R/W | 5 | soft_stop | 0 | The motor velocity is switched to 0 when hitting a stop switch (hard stop). |
| R/W | 5 | soft_stop | 1 | SoftStop enable: The motor is slowed down to 0 using a linear ramp using acceleration d_stop when hitting a stop switch. |
| R/W | 6 | en_lim_L | 1 | Position limit L pos_limit_L enable (virtual stopswitch) |
| R/W | 7 | en_lim_R | 1 | Position limitR pos_limit_R enable (virtual stop switch) |
| R/W | 8 | latch_L_act | 1 | Latchramp position to x_act_latch onstopswitchleft going active. |
| R/W | 9 | latch_L_inact | 1 | Latch ramp position to x_act_latch on stop switch left going inactive. |
| R/W | 10 | latch_R_act | 1 | Latch ramp position to x_act_latch on stop switch right going active. |
| R/W | 11 | latch_R_inact | 1 | Latch ramp position to x_act_latch on stop switch right going inactive. |
| R/W | 12 | en_latch_enc | 0 | Encoder position is not latched upon stop switchevent. |
| R/W | 12 | en_latch_enc | 1 | Also latch encoder position together with ramp position to enc_latch . |
| R/W | 13 | stop_SG | 1 | Stop motor on StallGuard event signaled by TMC246/ TMC249 |

| 0x41: switch_status - Reference SwitchConfiguration Register | 0x41: switch_status - Reference SwitchConfiguration Register | 0x41: switch_status - Reference SwitchConfiguration Register | 0x41: switch_status - Reference SwitchConfiguration Register | 0x41: switch_status - Reference SwitchConfiguration Register |
| - | - | - | - | - |
| R/W | Bit | Function | Valu e | Description |
| R | 0 | status_stop_L | 1 | Stop switchleft status (1=active) |
| R | 1 | status_stop_R | 1 | Stop switchright status (1=active) |
| R+C | 2 | status_latch_L | 1 | Latch left ready (corresponding to switch_mode latch_L_act or latch_L_inact ) (Flag is cleared upon reading) |
| R+C | 3 | status_latch_R | 1 | Latch right ready (corresponding to switch_mode latch_R_act or latch_R_inact ) (Flag is cleared upon reading) |
| R | 4 | event_stop_L | 1 | Signals an active stop left condition due to stop switch |
| R | 5 | event_stop_R | 1 | Signals an active stop right condition due to stop switch |
| R+C | 6 | event_stop_ SG | 1 | Signals an active StallGuard stop event (Flag is cleared upon reading) |

| Sequencer Configuration Register | Sequencer Configuration Register | Sequencer Configuration Register | Sequencer Configuration Register | Sequencer Configuration Register | Sequencer Configuration Register |
| - | - | - | - | - | - |
| R/W | Addr | Bits | Register | Description | Range |
|  | 0x50 |  | - (reserved) |  |  |
|  | 0x51 |  | - (reserved) |  |  |
|  | 0x52 |  | - (reserved) |  |  |
|  | 0x53 |  | - (reserved) |  |  |
| RW | 0x54 | 8…0 | seq_mode | bit 3…0: microsteptable length Controls the number of microsteps per electrical period. For a stepper motor, the resulting microstep rate is¼ of the table length. Values: 0: 8192 entries (Default), 1: 4096 entries,… 10: 8 entries, 11: 4 entries (full stepping) |  |
|  |  |  |  | bit 8: sequencer stop |  |
| W | 0x55 | 23…0 | dacscale_icntl | bit 0..4: current_op bit 8..12: current_sb | default=% 00000000 00000000 10010000 |
|  |  |  |  | bit 7: mixdecay_op |  |
| W |  | 2…0 | stallguard_thrs | bit 15: mixdecay_sb StallGuard threshold | 0…7 |
| R | 0x56 | 2…0 | stallguard_ value | actual StallGuard value reported by TMC249 | 0…7 |
| R | 0x57 | 2…0 | driver_status | Driver status read back information: bit 0 : tmcdrv_error (OT, UV, OCHS, OCB, OCA. i.e. all driver shutdown conditions) |  |
|  |  |  |  | bit 1 : tmcdrv_otpw (over temperature pre-warning) |  |
|  |  |  |  | bit 2 : tmcdrv_stall (StallGuard) |  |
|  | 0x58 |  | - (reserved) |  |  |
| W | 0x59 | 11…0 | chop_clk_div | chopper clock frequency register (for safety reasons a value below 96 cannot be set) | 96…818 default = 640 |

| 0x55: dacscale_icntl - Sequencer Configuration Register | 0x55: dacscale_icntl - Sequencer Configuration Register | 0x55: dacscale_icntl - Sequencer Configuration Register | 0x55: dacscale_icntl - Sequencer Configuration Register | 0x55: dacscale_icntl - Sequencer Configuration Register |
| - | - | - | - | - |
| R/W | Bit | Function | Value | Description |
| W | 4…0 | current_op | 0…16 | Motor current scaleduring operation (Default=16) Allows a current scaling by scaling thesinetableentries before sending to theDACs or to the SPI stepper drivers. This function is available only for stepper motors. 16 = 100% 15...1 = 15 / 16 ... 1 / 16 0 = DAC disable / stepper driver disable |
|  | 7 | mixdecay_op | 1 | Mixed Decay Enable Operation (Default = 1) Enables the TMC23X / TMC24X mixed decay feature during motor operation. |
|  | 12…8 | current_sb | 0…16 | Standby current scale (Default=0) The motor is switchedto the standby current after a delay time controller by stdby_delay . Same values as for current_op . |
|  | 15 | mixdecay_sb | 1 | Mixed Decay Enable Standby (Default=0) Enables the TMC23X / TMC24X mixed decay feature during motor stand still. |

| Type &Version Register | Type &Version Register | Type &Version Register | Type &Version Register | Type &Version Register | Type &Version Register |
| - | - | - | - | - | - |
| R/W | Addr | Bits | Register | Description | Range |
| R | 0x60 | 23…0 | version | TMC457 v. 1.00  0x457100 |  |

| Interrupt Configuration Register | Interrupt Configuration Register | Interrupt Configuration Register | Interrupt Configuration Register | Interrupt Configuration Register | Interrupt Configuration Register |
| - | - | - | - | - | - |
| R/W | Addr | Bits | Register | Description | Range |
| W | 0x61 | 7…0 | int_mask | bit 0: int_target |  |
| W | 0x61 | 7…0 | int_mask | bit 1: int_deviation |  |
| W | 0x61 | 7…0 | int_mask | bit 2: int_N |  |
| W | 0x61 | 7…0 | int_mask | bit 3: int_stop |  |
| W | 0x61 | 7…0 | int_mask | bit 4: int_drvstatus |  |
| W | 0x61 | 7…0 | int_mask | bit 5: int_ref_L |  |
| W | 0x61 | 7…0 | int_mask | bit 6: int_ref_R |  |
| W | 0x61 | 7…0 | int_mask | bit 7: int_x_comp |  |
| R W+C | 0x62 | 7…0 | int_flag | Same assignments as int_mask register.An active interrupt bit reads out as '1'. Writing a 1 to an active bit resets the interrupt flag. The interrupt output becomes active (low) as soon as at least one bit is set. |  |

| 0x61: int_mask - Interrupt Configuration Register | 0x61: int_mask - Interrupt Configuration Register | 0x61: int_mask - Interrupt Configuration Register | 0x61: int_mask - Interrupt Configuration Register | 0x61: int_mask - Interrupt Configuration Register |
| - | - | - | - | - |
| R/W | Bit | Function | Valu e | Description |
| W | 0 | int_target | 1 | Target position reached interrupt: If set, an interrupt is issued when the motor comes to a standstill at x_target |
| W | 1 | int_deviation | 1 | Encoder position mismatchinterrupt: If set, an interrupt is issued, when pid_e exceeds the tolerance value pid_tolerance . |
| W | 2 | int_N | 1 | Encoder Nevent interrupt: If set, an interrupt is issued upon an encoder N event, as defined by enc_clr_mode . |
| W | 3 | int_stop | 1 | Stop condition interrupt: If set, an interrupt is issued upon a motor stop condition, as defined by switch_mode . |
| W | 4 | int_drvstatus | 1 | Driver status interrupt: If set, an interrupt is issued upon a driver error detected in the driver_status bits. |
| W | 5 | int_ref_L | 1 | Reference switchleft interrupt: If set, an interrupt becomes issued upon activation of the left reference switch. |
| W | 6 | int_ref_R | 1 | Reference switchright interrupt: If set, an interrupt is issued upon activation of the right reference switch. |
| W | 7 | int_x_comp | 1 | POSCOMP ( x_compare ) change interrupt: If set, an interrupt is issued,when the polarity of the POSCOMP output changes. Attention: For a move right, this is when x_actual (resp. enc_x ) becomes larger than x_compare , i.e., reaches x_compare +1. For a move left, it is upon position match! Attention: Modifying the compare position also will trigger the interrupt flag and will togglethe output, when the comparison result differs. |

| Sine Wave Look-Up Table (LUT) Port Register | Sine Wave Look-Up Table (LUT) Port Register | Sine Wave Look-Up Table (LUT) Port Register | Sine Wave Look-Up Table (LUT) Port Register | Sine Wave Look-Up Table (LUT) Port Register | Sine Wave Look-Up Table (LUT) Port Register |
| - | - | - | - | - | - |
| R/W | Addr | Bits | Register | Description | Range |
| R | 0x7F | 31…16 15…0 | RAM | READ (data Dof last A) | xxxAAAAAAAAAAAAA xxxxDDDDDDDDDDDD (data of this address come on next read) |
| W | 0xFF | 31…16 15…0 | RAM | WRITE | xxxAAAAAAAAAAAAA xxxxDDDDDDDDDDDD |

## 6.2.3 Real World Units vs. Units of the TMC457

The units of a TMC457 register content are written as register[457].

| Parameter vs. Units | Parameter vs. Units | Parameter vs. Units |
| - | - | - |
| Parameter / Symbol | Unit | calculation / description / comment |
| f CLK [Hz] | [Hz] | clock frequency of the TMC457in [Hz] |
| s | [s] | second |
| US | microstep |  |
| FS | fullstep |  |
| velocity v[Hz] | microsteps / s | v[Hz] = v[457] * ( 2 * f CLK [Hz] / 2^31 ) |
| acceleration a[Hz/s] | microsteps / s^2 | a[Hz/s]= a[457] * f CLK [Hz]^2 / (16*256) / 2^30 |
| microstep resolutionUSR (usedU instead of µ for micro) | counts | micro step resolution in number of microsteps (i.e. the number of microsteps between two fullsteps) |
| v[FS]@USR | US/s | v[FS/s]= v[US/2] / USR USR  microstepresolution |
| a[FS/^2]@USR | US/s^2 | a[FS/s^2]= a[US/s] / USR |
| ramp_steps[457] = rs | [457] | rs = 2 * (v[457])^2 / (a[457]) / 2^18 microsteps during linear acceleration ramp (if v_max is really reached during acceleration) |

## 7 Examples

Following, some examples are given how to program the TMC457 to do a desired task. The examples are given as sequences of SPI datagram as 40 bit hexadecimal number with an additional comment.

```
$89 12 34 56 78 // set  x_target := $12 34 56 78
```

So, for this example the datagram is $89 12 34 56 78. That datagram sets the register x\_target to the hexadecimal value $12345678.

## 7.1 How to Get a Motor Running

// initialize the sine wave look-up table once (either for stepper motor or for piezo motor).

```
for (x=0; x<8192; x++) { y = abs( 4095 * sin(2.0 * 3.141592652 * x / 8192) ); // stepper motor datagram = ( 0x7F << 32 ) | ( x << 16 ) | ( y );              // compose datagram }
```

This results in a sequence of datagramms for initializing the sine wave look-up table as:

```
$FF $00 $00 $00 $00     // ram[   0] := 0x0000; $FF $00 $01 $00 $03     // ram[   1] := 0x0003; $FF $00 $02 $00 $06     // ram[   2] := 0x0006; . . . $FF $1F $FD $00 $09     // ram[8189] := 0x0009; $FF $1F $FE $00 $06     // ram[8190] := 0x0006; $FF $1F $FF $00 $03     // ram[8191] := 0x0003; // now the motion //
```

```
$80 xx xx xx xx $83 xx xx xx xx // v_max := $xx xx xx xx $88 00 00 00 00 // bow_max := 0 = linear ramp $8F xx xx xx xx // a_max_d_max := $xx xx xx xx $89 00 BC 61 4E
```

```
// mode := %00 = ramp_mode positioning mode with linear ramps // x_target := 12345678;  => move to target position x_target
```

## 7.2 Set Incremental Encoder Interface Parameters

For this example, we assume to have an incremental encoder with a resolution of 16384  steps per revolution. For the quadrature signals A and B this means that they toggle 8192 tomes per revolution with a phase shift of quarter period.

A  stepper motor is assumed to  have  200  full steps per  revolution and  is driven with a  micro step revolution of 256 micro steps per full step. So, for this example, the stepper motor has 200 * 256 = 51200 micro steps per revolution.

The axis of the incremental encoder is assumed to be directly connected to the axis of the stepper motor with a gear. With this, a number of 16384 positions of the incremental encoder are equal to 51200 micro steps of the stepper motor.

So, each position count of the encoder is equal to 51200 / 16384 = 3.125 micro steps.

Figure 6 : Incremental Encoder Signals Outline (AB w/o clear pulse N)

<!-- image -->

So, the accumulation constant enc\_const of the incremental encoder interface of the TMC457 has to be set that each encoder step represents 3.15. This is achieved by setting enc\_const = 3.125 * 65536 = 204800 = $00 03 20 00. The datagram sequence doing the initialization of the encoder interface is:

```
$90 00 03 20 00 // set enc_const := $00 03 20 00 $91 00 03 20 00 // set x_enc := $00 00 00 00 $92 00 03 20 00
```

// set enc\_clr\_mode := $00 00 00 00, ignore N pulse

## 8 Notation of Number Systems

Decimal numbers are used as usual without additional identification. Binary numbers are identified by a prefixed % character. Hexadecimal numbers are  identified by a  prefixed $  character. Alternatively, hexadecimal numbers are identified similar to C language with a prefixed 0x. For better readability of long number spaces are inserted. So, for example the decimal number 42 in the decimal system is written as %101010 in the binary number system, and it is written as $2A or 0x2A in the hexadecimal number system.

## 9 Pinning, Package, and Electrical data of the TMC457

## 9.1 Pinning of TMC457

The TMC457-BC is available within a 144 ball fine pitch (1 mm) BGA package.

## Important Hints:

All pins specified as (n.c. = not connect) must be left unconnected (open). All power supply pins (named V33 for +3.3V and named V15 for +1.5V) and all ground pins must be connected.

All inputs and all outputs have 3.3V CMOS level. Level shifters are required when using 5V devices (e.g. micro controller with 5V IO, incremental encoder with 5V ABN outputs, …).

Other unnamed pins have to be left open. Pins with comment "do not connect (must not be connected)" must be left open because these are unused but driving outputs.

| # | BGA Ball | Signal Name | In/Out | Description / Comment |
| - | - | - | - | - |
| 1 | A1 | GND |  | ground |
| 2 | A2 | V33 |  | +3.3V supply voltage |
| 3 | A3 | - | n.c. | do not connect (must not be connected) |
| 4 | A4 | - | n.c. | do not connect (must not be connected) |
| 5 | A5 | DIR_IN | I | direction input |
| 6 | A6 | GND |  | ground |
| 7 | A7 | - |  |  |
| 8 | A8 | V15 |  | +1.5V supply voltage |
| 9 | A9 | - | n.c. | do not connect (must not be connected) |
| 10 | A10 | STEP_IN | I | step input |
| 11 | A11 |  |  |  |
| 12 | A12 | GND |  | ground |
| 13 | B1 | CLK | I | clock input |
| 14 | B2 | GND |  | ground |
| 15 | B3 |  |  |  |
| 16 | B4 | POSCOMP | O | position comparator output signal (pls. refer x_compare) |
| 17 | B5 | ENC_A | I | A signal from incremental encoder (ABN) for 3.3V level |
| 18 | B6 |  |  |  |
| 19 | B7 |  |  |  |
| 20 | B8 | - | n.c. | do not connect (must not be connected) |
| 21 | B9 | - | n.c. | do not connect (must not be connected) |
| 22 | B10 |  |  |  |
| 23 | B11 | GND |  | ground |
| 24 | B12 | V33 |  | +3.3V supply voltage |
| 25 | C1 | nEN | I | clock gating input, logical ored with CLK, must be connected to ground |
| 26 | C2 | RES | I | activehigh reset input |
| 27 | C3 |  |  |  |
| 28 | C4 | V15 |  | +1.5V supply voltage |
| 29 | C5 | ENC_B |  | B signal from incremental encoder (ABN) for 3.3V level |
| 30 | C6 |  |  |  |
| 31 | C7 |  |  |  |
| 32 | C8 | - | n.c. | do not connect (must not be connected) |
| 33 | C9 | - | n.c. | do not connect (must not be connected) |

| 34 | C10 | PZO_EN | I | piezo motor enable (0:stepper motor / 1:piezo motor) |
| - | - | - | - | - |
| 35 | C11 | SDO_DAC_A | O | SDO for LTC2602 DAC A input SDI |
| 36 | C12 | SDO_DAC_B | O | SDO for LTC2602 DAC B input SDI |
| 37 | D1 | SCK | I | SPI clock input from microcontroller |
| 38 | D2 | nINT | o.C./O | activelow interrupt output (open drain) |
| 39 | D3 |  |  |  |
| 40 | D4 |  |  |  |
| 41 | D5 | ENC_N | I | N signal from incremental encoder (ABN) for 3.3V level |
| 42 | D6 |  |  |  |
| 43 | D7 |  |  |  |
| 44 | D8 | - | n.c. | do not connect (must not be connected) |
| 45 | D9 |  |  |  |
| 46 | D10 |  |  |  |
| 47 | D11 |  |  |  |
| 48 | D12 |  |  |  |
| 49 | E1 | V15 |  | +1.5V supply voltage |
| 50 | E2 |  |  |  |
| 51 | E3 |  |  |  |
| 52 | E4 | V33 |  | +3.3V supply voltage |
| 53 | E5 |  |  |  |
| 54 | E6 | V33 |  | +3.3V supply voltage |
| 55 | E7 | V33 |  | +3.3V supply voltage |
| 56 | E8 |  |  |  |
| 57 | E9 | V33 |  | +3.3V supply voltage |
| 58 | E10 | V15 |  | +1.5V supply voltage |
| 59 | E11 |  |  |  |
| 60 | E12 |  |  |  |
| 61 | F1 | nSCS | I | chip select input for microcontroller interface |
| 62 | F2 | GND |  | ground |
| 63 | F3 |  |  |  |
| 64 | F4 |  | n.c. | do not connect (must not be connected) |
| 65 | F5 | GND |  | ground |
| 66 | F6 | GND |  | ground |
| 67 | F7 | GND |  | ground |
| 68 | F8 |  |  |  |
| 69 | F9 |  |  |  |
| 70 | F10 | GND |  | ground |
| 71 | F11 |  |  |  |
| 72 | F12 | SCK_DAC | O | serial clock for LTC2602 DAC |
| 73 | G1 |  |  |  |
| 74 | G2 | GND |  | ground |
| 75 | G3 |  | n.c. | do not connect (must not be connected) |
| 76 | G4 |  |  |  |
| 77 | G5 | GND |  | ground |
| 78 | G6 | GND |  | ground |
| 79 | G7 | GND |  | ground |
| 80 | G8 |  |  |  |
| 81 | G9 |  |  |  |
| 82 | G10 |  |  |  |
| 83 84 | G11 G12 | NCS_DAC | O | chip select for LTC2602 DAC |

| 85 | H1 | V15 |  | +1.5V supply voltage |
| - | - | - | - | - |
| 86 | H2 |  |  |  |
| 87 | H3 |  |  |  |
| 88 | H4 |  |  |  |
| 89 | H5 | V15 |  | +1.5V supply voltage |
| 90 | H6 | unused output | O |  |
| 91 | H7 | unused output | O |  |
| 92 | H8 | unused output | O |  |
| 93 | H9 |  |  |  |
| 94 | H10 | V33 |  | +3.3V supply voltage |
| 95 | H11 |  |  |  |
| 96 | H12 | V15 |  | +1.5V supply voltage |
| 97 | J1 |  |  |  |
| 98 | J2 |  |  |  |
| 99 | J3 | V33 |  | +3.3V supply voltage |
| 100 | J4 |  |  |  |
| 101 | J5 | PHA | O | phase A polarity output (for stepper motors) |
| 102 | J6 | CHOPCLK | O | ChopSync TM PWMclocksignal output for TRINAMIC stepper motor driver OSCinput (TMC236, TMC239, TMC246, TMC249) |
| 103 | J7 | V15 |  | +1.5V supply voltage |
| 104 | J8 | (TCK) | I | can be left open withVJTAG tied to GND |
| 105 | J9 |  |  |  |
| 106 | J10 | (TDO) | TRST/O | can be left open withVJTAG tied to GND |
| 107 | J11 |  |  |  |
| 108 | J12 | STOPL | I | stop switchleft |
| 109 | K1 | SDI | I | serial data input, driven by microcontroller output MOSI |
| 110 | K2 | SDO | TRST/O | serial data output, drives microcontroller input MISO |
| 111 | K3 |  |  |  |
| 112 | K4 | HIRES_OUT | O | high resolution control output (optional use) 0 : low resolution (use higher step width mode, XSTEP or full step mode), 1 : high resolution (use microstepping) |
| 113 | K5 | PHB | O | phase B polarity output (for stepper motors) |
| 114 | K6 | SCK_DRV | O | serial data clock signal to stepper motor driver |
| 115 | K7 | GND |  | ground |
| 116 | K8 |  |  |  |
| 117 | K9 |  |  |  |
| 118 | K10 | GND |  | ground |
| 119 | K11 |  |  |  |
| 120 | K12 | STOPR | I | stop switchright |
| 121 | L1 | GND |  | ground |
| 122 | L2 | V33 |  | +3.3V supply voltage |
| 123 | L3 | DIR_OUT | O | direction output |
| 124 | L4 | STDBY_OUT | O | stand-by output signal to lower standby current of driver |
| 125 | L5 | V33 |  | +3.3V supply voltage |
| 126 | L6 | SDO_DRV | O | serial data output to stepper motor driver |
| 127 | L7 |  |  |  |
| 128 | L8 |  |  |  |
| 129 | L9 | (TMS) |  | can be left open withVJTAG tied to GND |
| 130 | L10 | (VJTAG) |  | ground to disableJTAG |
| 131 | L11 | V33 |  | +3.3V supply voltage |
| 132 | L12 | (TRST) | I | ground to disableJTAG |

Table 2: TMC457-BC Pin Out

| 133 | M1 | GND |  | ground |
| - | - | - | - | - |
| 134 | M2 | STEP_OUT | O | step output |
| 135 | M3 | XSTEP_OUT | O | extended step output (lower frequency) |
| 136 | M4 | nANA_SPI | I | SPI / not analog input selects type of stepper driver control (0: use externalDAC, 1: use TMC236internal DAC) |
| 137 | M5 | nCS_DRV | O | serial data selection signal to stepper driver |
| 138 | M6 | SDI_DRV | I | serial data input from stepper driver |
| 139 | M7 |  |  |  |
| 140 | M8 |  |  |  |
| 141 | M9 | (TDI) |  | can be left open withVJTAG tied to GND |
| 142 | M10 | V33 |  | +3.3V supply voltage |
| 143 | M11 | PDR | I | connect this input via 1K pull-down resistor to ground |
| 144 | M12 | GND |  | ground |

## 9.1.1 Pull-Up / Pull-Down Resistances

Some inputs have weak on-chip pull-up resp. weak pull-down resistors. The resistance of these is within the range of 10 kOhm (min.) … 45 kOhm (max.)

## 9.1.2 Blocking Capacitors

Ceramic capacitors of 100nF capacitance should be connected as close as possible at each 1V5 power supply pin and at each 3V3 power supply pin. Alternatively, two power planes  - one power plane for +1V5 (V15) and one power plane for +3V3 (V33) can be used.

## 9.2 Package Outlines and Dimensions

## 9.2.1 Fine Pitch BGA Package with 144 Balls (FBGA144) of TMC457-BC

Figure 7 : Package Outline Drawing FBGA144 - (JEDEC MO-192 VAR DAD-1)

<!-- image -->

Table 3 : Dimensions of FBGA144 (Note: BSC = Basis Spacing Between Centers)

| Symbol | Dimensions in MILLIMETERS | Dimensions in MILLIMETERS | Dimensions in MILLIMETERS | Dimensions in INCHES | Dimensions in INCHES | Dimensions in INCHES |
| - | - | - | - | - | - | - |
| Symbol | Min | Typ | Max | Min | Typ | Max |
| A | 1.35 | 1.45 | 1.55 |  |  |  |
| A1 | 0.35 | 0.40 | 0.45 |  |  |  |
| A2 | 0.65 | 0.70 | 0.75 |  |  |  |
| aaa | 0.12 | 0.12 | 0.12 |  |  |  |
| b | 0.45 | 0.50 | 0.55 |  |  |  |
| bbb | 0.25 | 0.25 | 0.25 |  |  |  |
| c | - | 0.35 | - |  |  |  |
| ccc | 0.35 | 0.35 | 0.35 |  |  |  |
| D | 12.80 | 13.00 | 13.20 |  |  |  |
| D1 | 11.00 BSC | 11.00 BSC | 11.00 BSC |  |  |  |
| D2 | 12.80 | 13.00 | 13.20 |  |  |  |
| E | 12.80 | 13.00 | 13.20 |  |  |  |
| E1 | 11.00 BSC | 11.00 BSC | 11.00 BSC |  |  |  |
| E2 | 12.80 | 13.00 | 13.20 |  |  |  |
| e | 1.00 | 1.00 | 1.00 |  |  |  |

## 10  Micro Controller Interface (SPI)

The communication between micro controller and TMC457 takes place via the four via serial interface, the Serial Peripheral Interface (SPI TM , SPI is trademark of Motorola). Many types of micro controllers of different vendors are equipped with SPI hardware.

Figure 8 : Timing Diagram of the Serial Micro Controller Interface

<!-- image -->

Table 4: Timing Characteristics of the Micro Controller Serial Peripheral Interface (SPI)

| Symbol | Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| tSUCSC | Setup Clocks fornSCS | 3 |  |  | CLK periods |
| tHDCSC | Hold Clocks fornSCS | 3 |  |  | CLK periods |
| tSCKCL | Serial Clock Low | 3 |  |  | CLK periods |
| tSCKCH | Serial Clock High | 3 |  |  | CLK periods |
| tSD | SDO valid afterSCK low | 2.5 |  | 3.5 | CLK periods |
| tSI | SDO valid afternSCS high |  |  | 4.5 | CLK periods |
| tDAMAGRAMuC | Datagram Length | 3+3 + 40*6 = 246 |  |  | CLK periods |
| tDAMAGRAMuC | Datagram Length | 12.3 |  |  | µs |
| fCLK | Clock Frequency | 0 |  | 20 | MHz |
| tCLK | Clock Period tCLK = 1 / fCLK | 50 |  |  | ns |
| tPD | CLK-rising-edge-to-Output Propagation Delay |  | 5 |  | ns |

## 11  Characteristics

| Symbol | Parameter | Conditions | Min | Max | Unit |
| - | - | - | - | - | - |
| VCORE_AMR | core supply voltage |  | -0.3 | 1.65 | V |
| VOI_AMR | IO supply voltage |  | -0.3 | 3.75 | V |
| VIN_AMR | input voltage | 3.3V IO supply voltage VIO | -0.3 | 3.6 | V |

Table 5 - Absolute Maximum Ratings

| Symbol | Parameter | Conditions | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| TCOM | commercial temperature range |  | 0 |  | 70 | °C |
| VCORE | nominal core voltage |  |  | 1.5 |  | V |
| VIO | nominal IO voltage |  |  | 3.3 |  | V |
| VIN | nominal input voltage |  | 0.0 |  | 3.3 | V |
| VINL input voltage low | level 85°C | (test condition) | -0.3 |  | 0.8 | V |
| VINH | input voltage high level | 85°C (test condition) | 2.0 |  | 3.6 | V |
| VOUTL output voltage low level | 85°C (test | condition) |  |  | 0.4 | V |
| VOUTH output voltage high level | 85°C (test | condition) | 2.4 |  |  | V |
| IOUTDRV output driver | strength 85°C (test | condition) |  | 12 |  | mA |

Table 6 - DC Ccharacteristics Operating Conditions

| Symbol | Parameter | Conditions | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| PDST | static power dissipation | 25°C |  | 15 |  | mW |
| PDDY | dynamic power dissipation | 25°C, 16 MHz |  | 75 |  | mW |
| PD | total power dissipation | 25°C, 16 MHz |  | 90 |  | mW |

Table 7 - Power Dissipation

Table 8 - General IO Timing Parameters

| Symbol | Parameter | Conditions | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| fCLK | Operation Frequency | fCLK = 1 / tCLK |  |  | 20 | MHz |
| tCLK | Clock Period | Raising Edge to Raising Edge of CLK |  |  | 50 | ns |
| tCLK_L | Clock Time Low |  | 25 |  |  | ns |
| tCLK_H | Clock Time High |  | 25 |  |  | ns |
| tRISE_I | Input Signal Rise Time | 10% to 90% |  | 5 |  | ns |
| tFALL_I | Input Signal Fall Time | 90% to 10% |  | 5 |  | ns |
| tRISE_O | Output Signal Rise Time | 10% to 90% |  | 5 |  | ns |
| tFALL_O | Output Signal Fall Time | 90% to 10% |  |  |  | ns |
| tSU | Setup Time | relative to falling clock edge at CLK |  | 5 |  | ns |
| tHD | Hold Time | relative to falling clock edge at CLK |  | 5 |  | ns |
| tPD | PropagationDelay Time | 50% of rising edge of the clock CLK to 50% of the output |  | 30 |  | ns |

Figure 9 - General IO Timing Parameters

<!-- image -->

## 12  Literature

LTC2602 Datasheet,  www.linear.com

TMC236 Datasheet,  www.trinamic.com

TMC239 Datasheet,  www.trinamic.com

TMC246 Datasheet,  www.trinamic.com

TMC249 Datasheet,  www.trinamic.com

PiezoMotor, www.piezomotor.se

PiezoLEGS ®  Technology Information, http://www.piezomotor.se/pages/PLtechnology.html

PiezoLEGS ®  Datasheets, http://www.piezomotor.se/pages/PLdownloads.html

## 13  Revision History

| Version | Date (LL=Dr. Lars Larsson BD=BernhardDwersteg) | Description |
| - | - | - |
| 1 | 25.08.2008 (LL) | First published version |
| 1.1 | 31.03.2009 (BD) | Changed documentation for Version 1.02 of TMC457 : • Added vector encoder registers (venc...) Attention: VENC functions are only available starting from V1.02 of TMC457! • Register PID_DV_CPU was removed; register bits current_scale and outputs LOAD_SCALE were removed, • Actual TMC249 stallguard value can be read now • Encoder constant can now be scaled in 1/10000 steps (enable via bit 13 of enc_mode) • enc_clr_mode register renamed to enc_mode |
| 1.11 | 22.04.2009 (BD) | Added bowrestrictions, corrected formula for bowvalue (Bernhard Dwersteg 40 th birthday version!) |
| 1.12 | 12.06.2009 (BD) | Improved some descriptions |
| 1.13 | 07.09.2009 (LL, BD) | Pin G3 (75) explicitly marked as n.c. / F1 is input / Corrected pinning table according names in Fig.1 |
| 1.14 | 09.09.2009 (BD) | C4 is GND, new method to disable JTAG by tying L10 and L12 to GND |
| 1.15 | 05.10.2009 (LL, BD) | C4 is a +1V5 (correct in pinning table, but comment in history 1.14 needed adaption) V1.02 of TMC457: linear ramp failure when AMAX<128 and AMAX/=DMAX Added known bugs section |
| 1.16 | 25.11.2009 (BD) | Documented wrong stop switch behavior, corrected in V1.04 of TMC457. |
| 1.17 | 06.01.2010 (BD) | Corrected x_compare interrupt functional description, wrong venc_us formula |
| 1.18 | 16.03.2010 (BD) | Minor changes in example code |
| 1.19 | 19.01.2011 (LL) | Example section 7.1 How to Get a Motor Running, p. 27 corrected according to correct calculation described in section 5.11.2 Calculation of the Sine Wave Look-Up-Table to drive a Stepper Motor, p. 13. |
| 1.21 | 01.03.2022 (BD) | Updated logo, added block diagram and order codes, minor wording |

Please refer to www.trinamic.com for  updated data sheets and application notes on this product and on other products.