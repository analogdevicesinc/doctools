<!-- lastmod 2015-01-26 -->
<!-- image -->

Data Sheet

## FEATURES

460 kbit/s Transmission Rate Single 5 V Power Supply Compatible with RS-232 Input/Output Levels 0.1 μF Charge Pump Capacitors One Driver and One Receiver On-Board DC-DC Converter ±4.2 V Output Swing with 5 V Supply Low Power BiCMOS: 500 μA ICC Ultralow Power (1 μA) Shutdown Mode 10-Lead MSOP Package

Qualified for Automotive Applications

## APPLICATIONS

Mobile Telephones Palmtop Computers PDAs Portable Instrumentation GPS Receivers

## GENERAL DESCRIPTION

The ADM101E is a single channel RS-232 driver and receiver in the Analog Devices Craft Port series, designed to operate from a single, 5 V supply. A highly efficient charge-pump voltage inverter generates an on-chip -5 V supply, which eliminates the need for a negative power supply for the driver and permits RS-232 compatible output levels to be developed using charge pump capacitors as small as 0.1 μF.

A shutdown input disables the charge pump and puts the device into a low power shutdown mode, in which the current consumption is typically less than 1 μA. The transmitter is disabled during shutdown but the receiver remains functional.

Craft Port is a trademark of Analog Devices, Inc.

## Craft Port™ Tiny RS-232 Transceiver for Portable Applications

[ADM101E](http://www.analog.com/ADM101E?doc=ADM101E.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

An epitaxial BiCMOS construction minimizes power consumption to 3 mW and also guards against latch-up. Overvoltage protection is provided allowing the receiver inputs to withstand continuous voltages in excess of ±30 V . In addition, all I-O pins have ESD protection to levels greater than 15 kV .

The ADM101E is available in a 10-lead MSOP package, which makes it ideal for serial communications in small, portable applications such as palmtop computers and mobile telephones, where a full, RS-232 serial interface is not required, but compact size and low power drain are paramount.

## ADM101E

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Absolute Maximum Ratings............................................................ 4 |
| ESD Caution.................................................................................. 4 |
| Pin Configuration and Function Descriptions............................. 5 |
| Typical Performance Characteristics ............................................. 6 |
| REVISION HISTORY 3/14-Rev. Ato Rev. B Added Automotive Model............................................Throughout Changed µSOIC Package to MSOP Updated Outline Changes to Ordering Added Automotive Products Section |
| Package..............Throughout Dimensions....................................................... 11 Guide.......................................................... 11 .......................................... 11 |
| 2/01-Rev. 0 to Rev.A |
| Changes made to Outline Dimensions (RM-10) ......................... |
| 6 |

| General Description..........................................................................8 |
| - |
| Circuit Description............................................................................9 |
| Charge Pump DC-DC Converter ...............................................9 |
| Charge Pump Capacitors and Supply Decoupling ...................9 |
| Transmitter (Driver) Section .......................................................9 |
| Receiver Section ............................................................................9 |
| Shutdown Input .............................................................................. 10 |
| Outline Dimensions....................................................................... 11 |
| Ordering Guide .......................................................................... 11 |
| Automotive Products................................................................. 11 |

## SPECIFICATIONS

VCC = 5 V ± 10%, C1 = C2 = 0.1 μF. All specifications TMIN to TMAX unless otherwise noted.

Table 1.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| Output Voltage Swing | ±3.5 ±3.25 | ±4.2 ±4.2 |  | V V V V μA V V V V | V CC = 5V ± 5%, T OUT Loaded with 3 kΩ toGND V CC = 5V ± 10%,T OUT Loaded with 3 kΩ toGND |
| V CC Power Supply Current (Unloaded) V CC Power Supply Current (Loaded) V CC Power Supply Current Input Logic Threshold Low,V |  | 0.5 | 1 | mA | No Load, T IN =V CC orGND |
|  |  | 1.85 | 2.5 | mA | T OUT Loaded with 3 kΩ toGND |
| (Shutdown) |  |  | 1 | μA | SD Input=V CC |
| INL |  |  | 0.8 |  |  |
| Input Logic Threshold High,V INH | 2.4 |  |  |  |  |
| Input Leakage Current |  |  | ±1 |  |  |
| RS-232 Input Voltage Range | -15 |  | +15 |  |  |
| RS-232 Input Threshold Low | 0.8 | 2.2 |  |  |  |
| RS-232 Input Threshold High |  | 2.4 | 2.6 |  |  |
| RS-232 Input Hysteresis |  | 0.2 |  |  |  |
| RS-232 Input Resistance | 3 | 5 | 7 | kΩ |  |
| TTL/CMOS Output Voltage Low,V OL |  |  | 0.4 | V | I OUT = 1.6mA |
| TTL/CMOS Output Voltage High,V OH | 3.5 |  |  | V | I OUT = -1.0mA |
| Propagation Delay |  | 0.25 |  | μs | RS-232 toTTL |
| Instantaneous Slew Rate 1 |  | 25 |  | V/μs | C L = 10 pF, R L = 3 kΩ - 7 kΩ, T A = 25°C |
| Transition Region Slew Rate |  | 11 |  | V/μs | R L = 3 kΩ, C L = 1000 pF |
|  |  |  |  |  | Measured from +3V to -3V or Vice Versa |
| Baud Rate | 460 |  |  | kB | R L = 3 kΩ, C L = 1 nF |
| Output Resistance | 300 |  |  | Ω | V CC = 0 V,V OUT = ±2V |
| RS-232 Output Short Circuit Current |  | ±25 | ±60 | mA |  |

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C unless otherwise noted.

## Table 2.

| Parameter | Rating |
| - | - |
| V CC V- Input Voltages Driver Input T IN Receiver Input R IN Output Voltages Driver Output T OUT Receiver Output R OUT Short Circuit Duration T OUT Power Dissipation RM-10 (Derate 12 mW/°C above 70°C) Thermal Impedance Operating Temperature Range | 6V +0.3V to -6V -0.3V to (V CC , +0.3 V) ±30V (V CC , +0.3 V) to (V-, -0.3 V) -0.3V to (V CC +0.3 V) Continuous 1488mW 135°C/W |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

## Table 3. Pin Function Descriptions

| Pin No. | Mnemonic | Function |
| - | - | - |
| 1 | GND | Ground Pin. Must be connected to 0 V. |
| 2 | C1- | Negative Terminal of C1 (if C1 is Polarized Capacitor). |
| 3 | V- | Internally Generated Negative Supply Voltage. |
| 4 | T IN | Driver Input (3V to 5VTTL/CMOS Logic Levels). |
| 5 | R OUT | Receiver Output (3V to 5VTTL/CMOS Logic Levels). |
| 6 | R IN | Receiver Input (EIA-232 Signal Levels). |
| 7 | T OUT | Driver Output (EIA-232 Signal Levels). |
| 8 | SD | Shutdown Input. Logic 1 on this input puts the ADM101E into low power shutdown mode. |
| 9 | C1+ | Positive Terminal of Charge Pump Capacitor (if C1 is Polarized Capacitor). |
| 10 | V CC | Positive Power Supply, Nominally 5 V. |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 3. Charge Pump Voltage vs. Current

<!-- image -->

Figure 4. IDD vs. Load Capacitance at 460 kbps

Figure 5. Transmitter Output Voltage vs. Load Capacitance at 460 kbps

<!-- image -->

Figure 6. Tx Output Voltage vs. Supply

<!-- image -->

## Data Sheet

Figure 7. Slew Rate vs. Data Rate

<!-- image -->

Figure 8. Transmitter Output Voltage vs. Load Current

<!-- image -->

## ADM101E

## GENERAL DESCRIPTION

The ADM101E is an RS-232 compatible line driver/receiver in the Analog Devices Craft Port series, containing one driver (transmitter) and one receiver. It is ideal for serial communication in small portable devices such as mobile telephones, palmtop personal computers and personal digital assistants, where a full, RS-232 serial interface is not required, and only Tx and Rx lines are required for low speed communication between devices. The ADM101E operates from a single, 5 V supply, and generates its own, on-chip, -5 V power supply, thus removing the need for a negative power supply for the driver.

## CIRCUIT DESCRIPTION

The internal circuitry consists of three main sections. These are:

1. A charge pump dc-to-dc converter.
2. 5 V logic to EIA-232 driver.
3. EIA-232 to 5 V logic receiver.

## CHARGE PUMP DC-DC CONVERTER

The dc-dc converter generates a negative supply voltage from the 5 V supply, thus removing the need for a separate -5 V rail. It consists of an on-chip 200 kHz oscillator, switching matrix and two external capacitors, as shown in Figure 9.

Figure 9. Charge Pump DC-DC Converter

<!-- image -->

When S1 and S2 are closed, S3 and S4 are open, and C1 charges to +VCC. S1 and S2 are then opened, while S3 and S4 are closed to connect C1 across C2, dumping charge into C2. Since the positive terminal of C2 is at ground, a negative voltage will be built up on its negative terminal with each cycle of the oscillator. This voltage depends on the current drawn from C2. If the current is small, the voltage will be close to -VCC, but will fall as the current drawn increases.

## CHARGE PUMP CAPACITORS AND SUPPLY DECOUPLING

For proper operation of the charge pump, the capacitors should have an equivalent series resistance (ESR) less than 1 Ω. As the charge pump draws current pulses from VCC, the VCC decoupling capacitor should also have low ESR. The VCC decoupling capacitor and V- reservoir capacitor should also have low ESR because they determine how effectively ESD pulses are clamped to VCC or V- by the on-chip clamp diodes. Tantalum or monolithic ceramic capacitors are suitable for these components. If using tantalum capacitors, do not forget to observe polarity.

## TRANSMITTER (DRIVER) SECTION

The driver converts 5 V logic input levels into RS-232 compatible output levels. With VCC = 5 V and driving an EIA-232 load, the output voltage swing is typically ±4.2 V .

## RECEIVER SECTION

The receivers are inverting level-shifters that accept EIA-232 input levels and translate them into 5 V logic output levels. The inputs have internal 5 kΩ pull-down resistors to ground and are also protected against overvoltages of up to ±25 V . The guaranteed switching thresholds are 0.8 V minimum and 2.8 V maximum. An unconnected receiver input is pulled to 0 V by the internal 5 kΩ pull-down resistor. This, therefore, results in a Logic 1 output level for unconnected inputs or for inputs connected to GND.

The receivers have Schmitt trigger input with a hysteresis level of 0.25 V . This ensures error-free reception for both noisy inputs and for inputs with slow transition times.

## ADM101E

## SHUTDOWN INPUT

The shutdown input allows the ADM101E to be put into an ultralow power mode where the dc-dc converter is switched off and the transmitter is disabled. The receiver remains active during shutdown. Logic 0 at this input enables the ADM101E, while a Logic 1 at this input shuts down the ADM101E.

## OUTLINE DIMENSIONS

## ORDERING GUIDE

| Model 1, 2 | Temperature Range | Package Description | Package Option | Branding Code |
| - | - | - | - | - |
| ADM101EARM ADM101EARM-REEL ADM101EARM-REEL7 ADM101EARMZ ADM101EARMZ-REEL ADM101EARMZ-REEL7 ADM101EWARMZ-REEL7 | -40°C to +85°C -40°C to +85°C -40°C to +85°C -40°C to +85°C -40°C to +85°C -40°C to +85°C -40°C to +85°C | 10-Lead Mini Small Outline Package [MSOP] 10-Lead Mini Small Outline Package [MSOP] 10-Lead Mini Small Outline Package [MSOP] 10-Lead Mini Small Outline Package [MSOP] 10-Lead Mini Small Outline Package [MSOP] 10-Lead Mini Small Outline Package [MSOP] 10-Lead Mini Small Outline Package [MSOP] | RM-10 RM-10 RM-10 RM-10 RM-10 RM-10 RM-10 | M01 M01 M01 M1 M1 M1 M1 |

## AUTOMOTIVE PRODUCTS

The ADM101EW models are available with controlled manufacturing to support the quality and reliability requirements of automotive applications. Note that these automotive models may have specifications that differ from the commercial models; therefore, designers should review the Specifications section of this data sheet carefully. Only the automotive grade products shown are available for use in automotive applications. Contact your local Analog Devices account representative for specific product ordering information and to obtain the specific Automotive Reliability reports for these models.

<!-- image -->

ADM101E

NOTES

<!-- image -->

Data Sheet