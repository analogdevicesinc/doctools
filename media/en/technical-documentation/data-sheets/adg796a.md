<!-- lastmod 2018-06-22 -->
<!-- image -->

## FEATURES

Bandwidth: 325 MHz Low insertion loss and on resistance: 2.6 Ω typical On resistance flatness: 0.3 Ω typical Single 3 V/5 V supply operation 3.3 V analog signal range (5 V supply, 75 Ω load) Low quiescent supply current: 1 nA typical Fast switching times: tON = 186 ns, tOFF = 177 ns I 2 C-compatible interface Compact 24-lead LFCSP ESD protection 4 kV human body model 200 V machine model 1 kV field-induced charged device model

## APPLICATIONS

S-Video RGB/YPbPr video switches HDTV Projection TV DVD-R/RW

AV receivers

## GENERAL DESCRIPTION

The ADG796A is a monolithic CMOS device comprising six 2:1 multiplexer/demultiplexers controlled by a standard I 2 C serial interface. The CMOS process provides ultralow power dissipation, yet offers high switching speed and low on resistance.

The on resistance profile is very flat over the full analog input range, and wide bandwidth ensures excellent linearity and low distortion. These features, combined with a wide input signal range, make the ADG796A the ideal switching solution for a wide range of TV applications including S-Video, YPbPr, and RGB video switches.

The switches conduct equally well in both directions when on. In the off condition, signal levels up to the supplies are blocked. The ADG796A switches exhibit break-before-make switching action.

The integrated I 2 C interface provides a large degree of flexibility in the system design. It has two user adjustable I 2 C address pins that allow up to four devices on the same bus. This allows the user to expand the capability of the device by increasing the size of the switching array.

## I 2 C ® -Compatible, Wide Bandwidth,

## Hex 2:1 Multiplexer

ADG796A

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

The ADG796A operates from a single 3 V or 5 V supply voltage and is available in a compact 4 mm × 4 mm body, 24-lead, Pb-free LFCSP.

## PRODUCT HIGHLIGHTS

1. Wide bandwidth: 325 MHz.
2. Ultralow power dissipation.
3. Extended input signal range.
4. Integrated I 2 C serial interface.
5. Compact 4 mm × 4 mm, 24-lead, Pb-free LFCSP.
6. ESD protection tested as per ESD Association standards:
- 4 kV HBM (ANSI/ESD STM5.1-2001)
- 200 V MM (ANSI/ESD STM5.2-1999)
- 1 kV FICDM (ANSI/ESD STM5.3.1-1999)

One Technology Way, P.O. Box 9106, Norwood, MA 02062-9106, U.S.A.

## ADG796A

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| Applications....................................................................................... | 1 |
| Functional Block Diagram .............................................................. | 1 |
| General Description......................................................................... | 1 |
| Product Highlights ........................................................................... | 1 |
| Revision History ............................................................................... | 2 |
| Specifications..................................................................................... | 3 |
| I 2 C Timing Specifications............................................................ | 7 |
| Absolute Maximum Ratings............................................................ | 9 |
| ESD Caution.................................................................................. | 9 |
| Pin Configuration and Function Descriptions........................... | 10 |
| Typical Performance Characteristics ........................................... | 11 |
| Test Circuits..................................................................................... | 14 |

## REVISION HISTORY

7/06-Revision 0: Initial Version

| Terminology.................................................................................... | 16 |
| - | - |
| Theory of Operation ...................................................................... | 17 |
| I 2 C Serial Interface ..................................................................... | 17 |
| I 2 C Address.................................................................................. | 17 |
| Write Operation.......................................................................... | 17 |
| LDSW Bit..................................................................................... | 19 |
| Power On/Software Reset.......................................................... | 19 |
| Read Operation........................................................................... | 19 |
| Evaluation Board............................................................................ | 20 |
| Using the ADG796A Evaluation Board .................................. | 20 |
| Outline Dimensions....................................................................... | 23 |
| Ordering Guide .......................................................................... | 23 |

## SPECIFICATIONS

VDD = 5 V ± 10%, GND = 0 V, TA = -40°C to +85°C, unless otherwise noted.

Table 1.

| Parameter | Conditions | Min | Typ 1 | Max | Unit |
| - | - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |  |
| Analog Signal Range 2 | V S =V DD , R L =1MΩ | 0 |  | 4 | V |
|  | V S =V DD , R L = 75Ω | 0 |  | 3.3 | V |
| On Resistance, R ON | V D = 0 V, I DS = -10 mA, see Figure 18 |  | 2.2 | 3.5 | Ω |
|  | V D =0Vto1V,I DS =-10mA,seeFigure 18 |  |  | 4 | Ω |
| OnResistance Matching BetweenChannels,∆R ON | V D = 0VI DS =-10mA |  | 0.15 | 0.5 | Ω |
|  | V D = 1VI DS =-10mA |  |  | 0.6 | Ω |
| On Resistance Flatness, R FLAT(ON) | V D = 0Vto 1 V, I DS =-10mA |  | 0.3 | 0.55 | Ω |
| LEAKAGE CURRENTS |  |  |  |  |  |
| Source Off Leakage (I S(OFF) ) | V D = 4 V/1 V,V S = 1 V/4 V, see Figure 19 |  | ±0.25 |  | nA |
| Drain Off Leakage (I D(OFF) ) | V D = 4 V/1 V,V S = 1 V/4 V, see Figure 19 |  | ±0.25 |  | nA |
| Channel On Leakage (I D(ON) , I S(ON) ) | V D =V S = 4 V/1 V, see Figure 20 |  | ±0.25 |  | nA |
| DYNAMIC CHARACTERISTICS 3 |  |  |  |  |  |
| t ON , t ENABLE | C L =35pF,R L =50Ω,V S =2V,seeFigure 24 |  | 186 | 250 | ns |
| t OFF , t DISABLE | C L =35pF,R L =50Ω,V S =2V,seeFigure 24 |  | 177 | 240 | ns |
| Break-Before-Make Time Delay, t D | C L = 35 pF, R L = 50 Ω,V S1 =V S2 = 2 V, see Figure 25 | 1 | 3 |  | ns |
| Off Isolation | f = 10 MHz, R L = 50 Ω, see Figure 22 |  | -60 |  | dB |
| Channel-to-Channel Crosstalk | f = 10 MHz, R L = 50 Ω, see Figure 23 |  |  |  |  |
| Same Multiplexer |  |  | -55 |  | dB |
| Different Multiplexer |  |  | -70 |  | dB |
| -3 dB Bandwidth | R L = 50 Ω, see Figure 21 |  | 325 |  | MHz |
| THD+N | R L = 100Ω |  | 0.14 |  | % |
| Charge Injection | C L = 1 nF,V S = 0 V, see Figure 26 |  | 5 |  | pC |
| C S(OFF) |  |  | 10 |  | pF |
| C D(OFF) |  |  | 13 |  | pF |
| C D(ON) , C S(ON) |  |  | 27 |  | pF |
| Power Supply Rejection Ratio, PSRR | f = 20 kHz |  | 70 |  | dB |
| Differential Gain Error | CCIR330 test signal |  | 0.32 |  | % |
| Differential Phase Error | CCIR330 test signal |  | 0.44 |  | Degrees |
| LOGIC INPUTS (A0, A1, A2) 3 |  |  |  |  |  |
| Input High Voltage,V INH |  | 2.0 |  |  | V |
| Input LowVoltage,V INL |  |  |  | 0.8 | V |
| Input Current, I INL or I INH | V IN = 0VtoV DD |  | 0.005 | ±1 | µA |
| Input Capacitance, C IN |  |  | 3 |  | pF |
| LOGIC INPUTS (SCL, SDA) 3 |  |  |  |  |  |
| Input High Voltage,V INH |  | 0.7×V DD |  | V DD + 0.3 | V |
| Input LowVoltage,V INL |  | -0.3 |  | +0.3×V DD | V |
| Input Leakage Current, I IN | V IN = 0VtoV DD |  | +0.005 | ±1 | µA |
| Input Hysteresis |  |  | 0.05×V DD |  | V |
| Input Capacitance, C IN |  |  | 3 |  | pF |
| LOGIC OUTPUTS 3 |  |  |  |  |  |
| SDA Pin |  |  |  |  |  |
| Output LowVoltage,V OL | I SINK =3mA |  |  | 0.4 | V |
|  | I SINK =6mA |  |  | 0.6 | V |
| Floating State Leakage Current |  |  |  | ±1 | µA |
| Floating State Output Capacitance |  |  |  | 10 | pF |

## ADG796A

| Parameter | Conditions | Min | Typ 1 | Max | Unit |
| - | - | - | - | - | - |
| POWER REQUIREMENTS |  |  |  |  |  |
| I DD | Digital inputs = 0V orV DD , I 2 C interface inactive |  | 0.001 | 1 | µA |
|  | I 2 C interface active, f SCL = 400 kHz |  |  | 0.2 | mA |
|  | I 2 C interface active, f SCL = 3.4 MHz |  |  | 0.7 | mA |

VDD = 3 V ± 10%, GND = 0 V, TA = -40°C to +85°C, unless otherwise noted.

## Table 2.

| Parameter | Conditions | Min | Typ 1 | Max | Unit |
| - | - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |  |
| Analog Signal Range 2 | V S =V DD , R L =1MΩ | 0 |  | 2.2 | V |
|  | V S =V DD , R L = 75Ω | 0 |  | 1.7 | V |
| On Resistance, R ON | V D = 0 V, I DS = -10 mA, see Figure 18 |  | 2.2 | 4 | Ω |
|  | V D =0Vto1V,I DS =-10mA,seeFigure 18 |  |  | 6 | Ω |
| OnResistance Matching BetweenChannels,∆R ON | V D = 0VI DS =-10mA |  | 0.15 | 0.6 | Ω |
|  | V D = 1VI DS =-10mA |  |  | 1.1 | Ω |
| On Resistance Flatness, R FLAT(ON) | V D = 0Vto 1 V, I DS =-10mA |  | 0.3 | 2.8 | Ω |
| LEAKAGE CURRENTS |  |  |  |  |  |
| Source Off Leakage (I S(OFF) ) | V D = 2 V/1 V,V S = 1 V/2 V, see Figure 19 |  | ±0.25 |  | nA |
| Drain Off Leakage (I D(OFF) ) | V D = 2 V/1 V,V S = 1 V/2 V, see Figure 19 |  | ±0.25 |  | nA |
| Channel On Leakage (I D(ON) , I S(ON) ) | V D =V S = 2 V/1 V, see Figure 20 |  | ±0.25 |  | nA |
| DYNAMIC CHARACTERISTICS 3 |  |  |  |  |  |
| t ON , t ENABLE | C L =35pF,R L =50Ω,V S =2V,seeFigure 24 |  | 198 | 270 | ns |
| t OFF , t DISABLE | C L =35pF,R L =50Ω,V S =2V,seeFigure 24 |  | 195 | 260 | ns |
| Break-Before-Make Time Delay, t D | C L = 35 pF, R L = 50 Ω,V S1 =V S2 = 2 V, see Figure 25 | 1 | 3 |  | ns |
| Off Isolation | f = 10 MHz, R L = 50 Ω, see Figure 22 |  | -60 |  | dB |
| Channel-to-Channel Crosstalk Same Multiplexer | f = 10 MHz, R L = 50 Ω, see Figure 23 |  | -55 |  | dB |
| Different Multiplexer |  |  | -70 |  | dB |
| -3 dB Bandwidth | R L = 50 Ω, see Figure 21 |  | 310 |  | MHz |
| THD+N | R L = 100Ω |  | 0.14 |  | % |
| Charge Injection | C L = 1 nF,V S = 0 V, see Figure 26 |  | 2.5 |  | pC |
| C S(OFF) |  |  | 10 |  | pF |
| C D(OFF) |  |  | 13 |  | pF |
| C D(ON) , C S(ON) |  |  | 27 |  | pF |
| Power Supply Rejection Ratio, PSRR | f = 20 kHz |  | 70 |  | dB |
| Differential Gain Error | CCIR330 test signal |  | 0.28 |  | % |
| Differential Phase Error | CCIR330 test signal |  | 0.28 |  | Degrees |
| LOGIC INPUTS (A0, A1, A2) 3 |  |  |  |  |  |
| Input High Voltage,V INH |  | 2.0 |  |  | V |
| Input LowVoltage,V INL |  |  |  | 0.8 | V |
| Input Current, I INL or I INH | V IN = 0VtoV DD |  | 0.005 | ±1 | µA |
| Input Capacitance, C IN |  |  | 3 |  | pF |
| LOGIC INPUTS (SCL, SDA) 3 |  |  |  |  |  |
| Input High Voltage,V INH |  | 0.7×V DD |  | V DD + 0.3 | V |
| Input LowVoltage,V INL |  | -0.3 |  | +0.3×V DD | V |
| Input Leakage Current, I IN | V IN = 0VtoV DD |  | +0.005 | ±1 | µA |
| Input Hysteresis |  |  | 0.05×V DD |  | V |
| Input Capacitance, C IN |  |  | 3 |  | pF |
| LOGIC OUTPUTS 3 |  |  |  |  |  |
| SDA Pin |  |  |  |  |  |
| Output LowVoltage,V OL | I SINK =3mA |  |  | 0.4 | V |
|  | I SINK =6mA |  |  | 0.6 | V |
| Floating State Output Capacitance |  |  | 3 |  | pF |

## ADG796A

| Parameter | Conditions | Min | Typ 1 | Max | Unit |
| - | - | - | - | - | - |
| POWER REQUIREMENTS |  |  |  |  |  |
| I DD | Digital inputs = 0V orV DD , I 2 C interface inactive |  | 0.001 | 1 | µA |
|  | I 2 C interface active, f SCL = 400kHz |  |  | 0.1 | mA |
|  | I 2 C interface active, f SCL = 3.4MHz |  |  | 0.2 | mA |

## I 2 C TIMING SPECIFICATIONS

VDD = 2.7 V to 5.5 V; GND = 0 V; TA = -40°C to +85°C, unless otherwise noted (see Figure 2 for timing diagram).

## Table 3.

| Parameter 1 | Conditions | Min | Max | Unit | Description |
| - | - | - | - | - | - |
| f SCL | Standard mode Fast mode High speed mode C B = 100 pF max C B = 400 pF max |  | 100 400 3.4 1.7 | kHz kHz MHz | Serial clock frequency |
| t 1 | Standard mode Fast mode High speed mode C B = 100 pF max | 4 0.6 60 |  | MHz µs µs ns | t HIGH , SCL high time |
| t 2 | Standard mode Fast mode High speed mode C B = 100 pF max C B = 400 pF max | 4.7 1.3 160 320 |  | µs µs ns ns | t LOW , SCL low time |
| t 3 | Standard mode Fast mode High speed mode | 250 100 10 | 3.45 | ns ns ns | t SU;DAT , data setup time |
| t 4 2 | Standard mode Fast mode High speed mode C B = 100 pF max C B = 400 pF max | 0 0 0 0 | 0.9 703 150 | µs µs ns ns | t HD;DAT , data hold time |
| t 5 | Standard mode Fast mode High speed mode | 4.7 0.6 160 |  | µs µs ns | t SU;STA , setup time for a repeated start condition |
| t 6 | Standard mode Fast mode High speed mode | 4 0.6 160 |  | µs µs ns | t HD;STA , hold time (repeated) start condition |
| t 7 | Standard mode Fast mode | 4.7 1.3 |  | µs µs | t BUF , bus free time between a stop and a start condition |
| t 8 | Standard mode Fast mode High speed mode | 4 0.6 160 |  | µs µs ns | t SU;STO , setup time for stop condition |
| t 9 | Standard mode Fast mode High speed mode C B = 100 pF max | 20 + 0.1 C B 10 | 1000 300 80 | ns ns ns | t RDA , rise time of SDA signal |
| t 10 | C B = 400 pF max Standard mode Fast mode High speed mode C B = 100 pF max | 20 20 + 0.1 C | 160 300 | ns ns ns | t FDA , fall time of SDA signal |
|  | C B = 400 pF max | B 10 20 | 300 80 160 | ns ns |  |
| t 11 | Standard mode Fast mode High speed mode C = 100 pF max | 20 + 0.1 C B 10 | 1000 300 40 | ns ns ns | t RCL , rise time of SCL signal |

## ADG796A

| Parameter 1 | Conditions | Min | Max | Unit | Description |
| - | - | - | - | - | - |
| t 11A | Standard mode |  | 1000 | ns | t RCL1 , rise time of SCL signal after a repeated start condition and after |
|  | Fast mode | 20 + 0.1 C B | 300 | ns | an acknowledge bit |
|  | High speed mode |  |  |  |  |
|  | C B = 100 pF max | 10 | 80 | ns |  |
|  | C B = 400 pF max | 20 | 160 | ns |  |
| t 12 | Standard mode |  | 300 | ns | t FCL , fall time of SCL signal |
|  | Fast mode | 20 + 0.1 C B | 300 | ns |  |
|  | High speed mode |  |  |  |  |
|  | C B = 100 pF max | 10 | 40 | ns |  |
|  | C B = 400 pF max | 20 | 80 | ns |  |
| t SP | Fast mode | 0 | 50 | ns | Pulse width of suppressed spike |
|  | High speed mode | 0 | 10 | ns |  |

- 1 Guaranteed by initial characterization. CB refers to capacitive load on the bus line, tr and tf measured between 0.3 VDD and 0.7 VDD.
- 2 A device must provide a data hold time for SDA in order to bridge the undefined region of the SCL falling edge.

## Timing Diagram

Figure 2. Timing Diagram for 2-Wire Serial Interface

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS

TA = 25 ° C, unless otherwise noted.

## Table 4.

| Parameter | Rating |
| - | - |
| V DD toGND | -0.3V to +6V |
| Analog, Digital Inputs | -0.3V toV DD + 0.3V or 30 mA, whichever occurs first |
| Continuous Current, S or DPins | 100mA |
| Peak Current, S or DPins | 300 mA(pulsed at 1 ms, 10% duty cycle max) |
| Operating Temperature Range Industrial (B Version) | -40°C to +85°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature | 150°C |
| θ JA Thermal Impedance 24-Lead LFCSP | 30°C/W |
| Lead Temperature, Soldering (10 sec) | 300°C |
| IR Reflow, Peak Temperature (<20 sec) | 260°C |

## ESD CAUTION

ESD  (electrostatic  discharge)  sensitive  device.  Electrostatic  charges  as  high  as  4000 V  readily  accumulate  on the human  body  and  test  equipment  and  can  discharge  without  detection.  Although  this  product  features proprietary  ESD  protection  circuitry,  permanent  damage  may  occur  on  devices  subjected  to  high  energy electrostatic discharges. Therefore, proper ESD precautions are recommended  to  avoid performance degradation or loss of functionality.

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

Only one absolute maximum rating can be applied at any one time.

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

Figure 3. Pin Configuration

| Pin No. | Mnemonic | Function |
| - | - | - |
| 1 | S1A | A-Side Source Terminal for Mux 1. Can be an input or output. |
| 2 | S1B | B-Side Source Terminal for Mux 1. Can be an input or output. |
| 3 | D1 | Drain Terminal for Mux 1. Can be an input or output. |
| 4 | D2 | Drain Terminal for Mux 2. Can be an input or output. |
| 5 | S2B | B-Side Source Terminal for Mux 2. Can be an input or output. |
| 6 | S2A | A-Side Source Terminal for Mux 2. Can be an input or output. |
| 7 | S3A | A-Side Source Terminal for Mux 3. Can be an input or output. |
| 8 | S3B | B-Side Source Terminal for Mux 3. Can be an input or output. |
| 9 | D3 | Drain Terminal for Mux 3. Can be an input or output. |
| 10 | D4 | Drain Terminal for Mux 4. Can be an input or output. |
| 11 | S4B | B-Side Source Terminal for Mux 4. Can be an input or output. |
| 12 | S4A | A-Side Source Terminal for Mux 4. Can be an input or output. |
| 13 | S5A | A-Side Source Terminal for Mux 5. Can be an input or output. |
| 14 | S5B | B-Side Source Terminal for Mux 5. Can be an input or output. |
| 15 | D5 | Drain Terminal for Mux 5. Can be an input or output. |
| 16 | D6 | Drain Terminal for Mux 6. Can be an input or output. |
| 17 | S6B | B-Side Source Terminal for Mux 6. Can be an input or output. |
| 18 | S6A | A-Side Source Terminal for Mux 6. Can be an input or output. |
| 19 | A1 | Logic Input. Sets Bit A1 from the least significant bits of the 7-bit slave address. |
| 20 | A0 | Logic Input. Sets Bit A0 from the least significant bits of the 7-bit slave address. |
| 21 | SCL | Digital Input, Serial Clock Line. Open drain input used in conjunction with SDA to clock data into the device. External pull-up resistor required. |
| 22 | SDA | Digital I/O. Bidirectional open drain data line. External pull-up resistor required. |
| 23 | V DD | Positive Power Supply Input. |
| 24 | GND | Ground (0 V) Reference. |

## Table 5. Pin Function Descriptions

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 4. Analog Signal Range with 3 V Supply

<!-- image -->

Figure 5. Analog Signal Range with 5 V Supply

<!-- image -->

Figure 6. On Resistance vs. VD (VS) with 3 V Supply

<!-- image -->

Figure 7. On Resistance vs. VD (VS) with 5 V Supply

Figure 8. On Resistance vs. VD (VS) for Various Temperatures with 3 V Supply

<!-- image -->

Figure 9. On Resistance vs. VD (VS) for Various Temperatures with 5 V Supply

<!-- image -->

## ADG796A

<!-- image -->

Figure 10. Charge Injection vs. Source Voltage

<!-- image -->

Figure 11. tON/tOFF vs. Temperature

<!-- image -->

Figure 12. Off Isolation vs. Frequency

<!-- image -->

Figure 13. Crosstalk vs. Frequency

Figure 14. Bandwidth

<!-- image -->

Figure 15. PSRR vs. Frequency

<!-- image -->

Figure 16. IDD vs. fCLK Frequency

<!-- image -->

## ADG796A

Figure 17 IDD vs. I 2 C Logic Input Voltage (SDA, SCL)

<!-- image -->

## ADG796A

## TEST CIRCUITS

<!-- image -->

Figure 18. On Resistance

<!-- image -->

Figure 19. Off Leakage

<!-- image -->

Figure 20. On Leakage

<!-- image -->

Figure 21. Bandwidth

Figure 22. Off Isolation

<!-- image -->

Figure 23. Channel-to-Channel Crosstalk

<!-- image -->

## ADG796A

<!-- image -->

Figure 24. Switching Times

Figure 25. Break-Before-Make Time Delay

<!-- image -->

Figure 26. Charge Injection

<!-- image -->

## TERMINOLOGY

## On Resistance (RON)

The series on-channel resistance measured between the S pin and D pin.

## On Resistance Match (∆RON)

The channel-to-channel matching of on resistance when channels are operated under identical conditions.

## On Resistance Flatness (RFLAT(ON))

The variation of on resistance over the specified range produced by the specified analog input voltage change with a constant load current.

## Channel Off Leakage (IOFF)

The sum of leakage currents into or out of an off channel input.

## Channel On Leakage (ION)

The current loss/gain through an on-channel resistance, creating a voltage offset across the device.

## Input Leakage Current (IIN, IINL, IINH)

The current flowing into a digital input when a specified low level or high level voltage is applied to that input.

## Input/Output Off Capacitance (COFF)

The capacitance between an analog input and ground when the switch channel is off.

## Input/Output On Capacitance (CON)

The capacitance between the inputs or outputs and ground when the switch channel is on.

## Digital Input Capacitance (CIN)

The capacitance between a digital input and ground.

## Output On Switching Time (tON)

The time required for the switch channel to close. The time is measured from 50% of the falling edge of the LDSW bit to the time the output reaches 90% of the final value.

## Output Off Switching Time (tOFF)

The time required for the switch to open. The time is measured from 50% of the falling edge of the LDSW bit to the time the output reaches 10% of the final value.

## Total Harmonic Distortion + Noise (THD + N)

The ratio of the harmonic amplitudes plus noise of a signal to the fundamental.

## -3 dB Bandwidth

The frequency at which the output is attenuated by 3 dB.

## Off Isolation

The measure of unwanted signal coupling through an off switch.

## Crosstalk

The measure of unwanted signal that is coupled through from one channel to another because of parasitic capacitance.

## Charge Injection

The measure of the glitch impulse transferred from the digital input to the analog output during on/off switching.

## Differential Gain Error

The measure of how much color saturation shift occurs when the luminance level changes. Both attenuation and amplification can occur; therefore, the largest amplitude change between any two levels is specified and expressed in %.

## Differential Phase Error

The measure of how much hue shift occurs when the luminance level changes. It can be a negative or positive value and is expressed in degrees of subcarrier phase.

## Input High Voltage (VINH)

The minimum input voltage for Logic 1.

## Input Low Voltage (VINL)

The maximum input voltage for Logic 0.

## Output Low Voltage (VOL)

The maximum output voltage for Logic 0.

## IDD

Positive supply current.

## THEORY OF OPERATION

The ADG796A is a monolithic CMOS device comprising six 2:1 multiplexer/demultiplexers controllable via a standard I 2 C serial interface. The CMOS process provides ultralow power dissipation, yet offers high switching speed and low on resistance.

The on resistance profile is very flat over the full analog input range, and wide bandwidth ensures excellent linearity and low distortion. These features, combined with a wide input signal range, make the ADG796A the ideal switching solution for a wide range of TV applications.

The switches conduct equally well in both directions when on. In the off condition, signal levels up to the supplies are blocked. The integrated serial I 2 C interface controls the operation of the multiplexers.

The ADG796A has many attractive features, such as the ability to individually control each multiplexer and the option of reading back the status of any switch through the I 2 C interface. The following sections describe these features in more detail.

## I 2 C SERIAL INTERFACE

The ADG796A is controlled via an I 2 C-compatible serial bus interface (refer to the I 2 C-Bus Specification available from Philips Semiconductor) that allows the part to operate as a slave device (no clock is generated by the ADG796A). The communication protocol between the I 2 C master and the device operates as follows:

1. The master initiates data transfer by establishing a start condition defined as a high-to-low transition on the SDA line while SCL is high. This indicates that an address/data stream follows. All slave devices connected to the bus respond to the start condition and shift in the next eight bits, consisting of a seven bit address (MSB first) plus an R/W bit. This bit determines the direction of the data flow during the communication between the master and the addressed slave device.
2. The slave device whose address corresponds to the transmitted address responds by pulling the SDA line low during the ninth clock pulse (this is called the acknowledge bit). At this stage, all other devices on the bus remain idle while the selected device waits for data to be written to, or
3. read from, its serial register. If the R/W bit is set high, the master reads from the slave device. However, if the R/W bit is set low, the master writes to the slave device.
3. Data transmits over the serial bus in sequences of nine clock pulses (eight data bits followed by an acknowledge bit). The transitions on the SDA line must occur during the low period of the clock signal (SCL) and remain stable during the high period (SCL). This is because a low-tohigh transition when the clock signal is high can be interpreted as a stop event, which ends the communication between the master and the addressed slave device.
4. After transferring all data bytes, the master establishes a stop condition, defined as a low-to-high transition on the SDA line while SCL is high. In write mode, the master pulls the SDA line high during the 10 th clock pulse to establish a stop condition. In read mode, the master issues a no acknowledge for the ninth clock pulse (the SDA line remains high). The master then brings the SDA line low before the 10 th clock pulse, and then high during the 10 th clock pulse to establish a stop condition.

## I 2 C ADDRESS

The ADG796A has a seven-bit I 2 C address. The five most significant bits are internally hardwired while the last two bits, A0 and A1, are user adjustable. This allows the user to connect up to four ADG796As to the same bus. The I 2 C bit map shows the configuration of the seven-bit address.

## Seven-Bit I 2 C Address Bit Configuration MSB

1

0

1

## WRITE OPERATION

When writing to the ADG796A, the user must begin with an address byte and R/W bit. Next, the switch acknowledges that it is prepared to receive data by pulling SDA low. Data is loaded into the device as a 16-bit word under the control of a serial clock input, SCL. Figure 27 illustrates the entire write sequence for the ADG796A. The first data byte (AX7 to AX0) controls the status of the switches, while the LDSW and RESETB bits from the second byte control the operation mode of the device.

<!-- image -->

0

0

A1

LSB

A0

1. X = LOGIC STATE DOES NOT MATTER.

## ADG796A

Table 6 shows a list of all commands supported by the ADG796A with the corresponding byte that needs to be loaded during a write operation.

To achieve the desired configuration, one or more commands can be loaded into the device. Any combination of the commands listed in Table 6 can be used with the following restrictions:

## Table 6. ADG796A Command List

- Only one switch from a given multiplexer can be on at any given time.
- When a sequence of successive commands affects the same switch, only the last command is executed.

| AX7 | AX6 | AX5 | AX4 | AX3 | AX2 | AX1 | AX0 Addressed Switch |
| - | - | - | - | - | - | - | - |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 S1A/D1, S2A/D2, S3A/D3, S4A/D4, S5A/D5, S6A/D6 off |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 S1A/D1, S2A/D2, S3A/D3, S4A/D4, S5A/D5, S6A/D6 on |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 S1B/D1, S2B/D2, S3B/D3, S4B/D4, S5B/D5, S6B/D6 off |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 S1B/D1, S2B/D2, S3B/D3, S4B/D4, S5B/D5, S6B/D6 on |
| 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 S1A/D1 off |
| 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 S1A/D1 on |
| 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 S1B/D1 off |
| 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 S1B/D1 on |
| 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 S2A/D2 off |
| 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 S2A/D2 on |
| 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 S2B/D2 off |
| 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 S2B/D2 on |
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 S3A/D3 off |
| 1 | 0 | 0 | 0 | 0 | 1 | 1 | 0 S3A/D3 on |
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 S3B/D3 off |
| 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 S3B/D3 on |
| 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 S4A/D4 off |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 S4A/D4 on |
| 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 S4B/D4 off |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 S4B/D4 on |
| 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 S5A/D5 off |
| 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 S5A/D5 on |
| 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 S5B/D5 off |
| 1 | 0 | 0 | 0 | 1 | 0 | 1 | 1 S5B/D5 on |
| 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 S6A/D6 off |
| 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 S6A/D6 on |
| 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 S6B/D6 off |
| 1 | 0 | 0 | 0 | 1 | 1 | 0 | 1 S6B/D6 on |
| X 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 Mux 1 disabled (All switches connected to D1 are off) |
| X 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 Mux 2 disabled (All switches connected to D2 are off) |
| X 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 Mux 3 disabled (All switches connected to D3 are off) |
| X 1 | 0 | 0 | 1 | 0 | 0 | 0 | 1 Mux 4 disabled (All switches connected to D4 are off) |
| X 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 Mux 5 disabled (All switches connected to D5 are off) |
| X 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 Mux 6 disabled (All switches connected to D6 are off) |
| X 1 | 0 | 0 | 1 | 0 | 1 | 0 | 0 Reserved |
| 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 All muxes disabled |

## LDSW BIT

The LDSW bit allows the user to control the way the device executes the commands loaded during write operations. The ADG796A executes all commands loaded between two successive write operations that have set the LDSW bit high.

Setting the LDSW high for every write cycle ensures that the device executes the command immediately after the LDSW bit is loaded into the device. This setting can be used when the desired configuration is achieved by sending a single command or when the switches are not required to be updated at the same time. When the desired configuration requires multiple commands with simultaneous updates, the LDSW bit should be set low while loading the commands, except for the last one when the LDSW bit should be set high. Once the last command with LDSW = high is loaded, the device simultaneously executes all commands received since the last update.

## ADG796 Bit Map

## POWER ON/SOFTWARE RESET

The ADG796A has a software reset function implemented by the RESETB bit from the second data byte loaded into the device during a write operation. For normal operation of the multiplexers, this bit should be set high. When RESETB = low or after power-up, the switches from all multiplexers are turned off (open).

## READ OPERATION

When reading data back from the ADG796A, the user must begin with an address byte and R/W bit. Then, the switch acknowledges that it is prepared to transmit data by pulling SDA low. Following this acknowledgement, the ADG796A transmits two bytes on the next clock edges. These bytes contain the status of the switches, and each byte is followed by an acknowledge bit. A logic high bit represents a switch in the on (close) state while a low represents a switch in the off (open) state. Figure 28 illustrates the entire read sequence.

The bit map accompanying Figure 28 shows the relationship between the elements of the ADG796A and the bits that represent their status after a completed read operation.

Figure 28. Read Operation

| RB15 | RB14 | RB13 | RB12 | RB11 | RB10 | RB9 | RB8 | RB7 | RB6 | RB5 | RB4 | RB3 | RB2 | RB1 | RB0 |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| S1A/D1 | S1B/D1 | S2A/D2 | S2B/D2 | S3A/D3 | S3B/D3 | S4A/D4 | S4B/D4 | S5A/D5 | S5B/D5 | S6A/D6 | S6B/D6 | - | - | - | - |

<!-- image -->

## ADG796A

## EVALUATION BOARD

The EVAL-ADG796AEB allows designers to evaluate the high performance of the device with a minimum of effort.

This evaluation kit includes a printed circuit board populated with the ADG796A. The evaluation board interfaces to the USB port of a PC or can be used as a standalone evaluation board. Software is available with the evaluation board that allows the user to easily program the ADG796A through the USB port. Schematics of the evaluation board are shown in Figure 29 and Figure 30. The software runs on any PC that has Microsoft® Windows® 2000 or Windows XP installed with a minimum screen resolution of 1200 × 768.

## USING THE ADG796A EVALUATION BOARD

The ADG796A evaluation kit is a test system designed to simplify the evaluation of the device. Each input/output of the part comes with a socket specifically chosen for easy audio/video evaluation. A data sheet is also available with the evaluation board offering full information on how to operate the evaluation board.

## ADG796A

Figure 29. EVAL-ADG796AEB Schematic, USB Controller Section

<!-- image -->

## ADG796A

Figure 30. EVAL-ADG796AEB Schematic, Chip Section

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

* COMPLIANT TO JEDEC STANDARDS MO-220-VGGD-2 EXCEPT FOR EXPOSED PAD DIMENSION

Figure 31. 24-Lead Lead Frame Chip Scale Package [LFCSP\_VQ] 4 mm × 4 mm Body, Very Thin Quad (CP-24-2)

Dimensions shown in millimeters

## ORDERING GUIDE

| Model | Temperature Range | I 2 C Speed | Package Description | Package Option |
| - | - | - | - | - |
| ADG796ABCPZ-REEL 1 ADG796ABCPZ-500RL7 1 ADG796ACCPZ-REEL 1 ADG796ACCPZ-500RL7 1 EVAL-ADG796AEB 2 | -40°C to +85°C -40°C to +85°C -40°C to +85°C -40°C to +85°C | 100 kHz, 400 kHz 100 kHz, 400 kHz 100 kHz, 400 kHz, 3.4 MHz 100 kHz, 400 kHz, 3.4 MHz | 24-Lead LFCSP_VQ 24-Lead LFCSP_VQ 24-Lead LFCSP_VQ 24-Lead LFCSP_VQ Evaluation Board | CP-24-2 CP-24-2 CP-24-2 CP-24-2 |

1 Z = Pb-free part.

2  Evaluation board is RoHS compliant.

## ADG796A

NOTES

Purchase of licensed I 2 C components of Analog Devices or one of its sublicensed Associated Companies conveys a license for the purchaser under the Philips I 2 C Patent Rights to use these components in an I 2 C system, provided that the system conforms to the I 2 C Standard Specification as defined by Philips.

©2006  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks  are  the  property  of  their  respective  owners. D06036-0-7/06(0)

<!-- image -->