<!-- lastmod 2015-12-01 -->
<!-- image -->

## Enhanced Product

## FEATURES

Low power, smallest pin-compatible, dual nano DAC: 12 bits User-selectable external or internal reference External reference default On-chip 2.5 V, ±10 ppm/°C reference 10-lead MSOP 4.5 V to 5.5 V power supply Guaranteed monotonic by design Power-on reset to zero scale Per channel power-down Serial interface up to 50 MHz Hardware LDAC and CLR functions

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications (AQEC)

Extended temperature range: -55 ° C to +105°C Controlled manufacturing baseline One assembly/test site One fabrication site Enhanced product change notification Qualification data available on request

## APPLICATIONS

Process control Data acquisition systems

## GENERAL DESCRIPTION

The AD5623R-EP, a member of the nano DAC® family, is a low power, dual 12-bit buffered voltage output digital-to-analog converter (DAC) that operates from a single 4.5 V to 5.5 V supply and is guaranteed monotonic by design.

## Dual 12-Bit nano DAC with ±10 ppm/°C On-Chip Reference

[AD5623R-EP](http://www.analog.com/ad5623R?doc=ad5623R-ep.pdf)

The AD5623R-EP has an on-chip 2.5 V reference giving a maximum full-scale output of 5 V . The on-chip reference is off at power-up, allowing the use of an external reference.

The AD5623R-EP incorporates a power-on reset circuit that ensures that the output of the DACs powers up to 0 V and remains there until a valid write takes place. The AD5623R-EP contains a power-down feature that reduces the current consumption of the device to 0.48 µA at 5 V and provides software-selectable output loads while in power-down mode.

The low power consumption of this device in normal operation makes it ideally suited to portable, battery-operated equipment.

The AD5623R-EP uses a versatile, 3-wire serial interface that operates at clock rates of up to 50 MHz, and is compatible with standard SPI, QSPI™, MICROWIRE™, and DSP interface standards. The on-chip precision output amplifier enables railto-rail output swing to be achieved. Additional application and technical information can be found in the AD5623R data sheet.

## PRODUCT HIGHLIGHTS

1. Dual 12-Bit DAC.
2. On-Chip 2.5 V, ±10 ppm/°C Reference.
3. Available in 10-Lead MSOP.
4. Low Power. Typically consumes 1.25 mW at 5 V. 4.5 µs maximum settling time.

## Table 1. Related Device

| Part No. | Description |
| - | - |
| AD5623R | 2.7V to 5.5 V, dual 12-bit nano DAC, with external reference |

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

## [Document Feedback](https://form.analog.com/Form_Pages/feedback/documentfeedback.aspx?doc=AD5623R-EP.pdf&product=AD5623R-EP&rev=A)

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However ,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

## AD5623R-EP

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| Enhanced Product Features ............................................................ | 1 |
| Applications....................................................................................... | 1 |
| General Description......................................................................... | 1 |
| Product Highlights ........................................................................... | 1 |
| Functional Block Diagram .............................................................. | 1 |
| Revision History ............................................................................... | 2 |
| Specifications..................................................................................... | 3 |
| AC Characteristics........................................................................ | 4 |
| Timing Characteristics ................................................................ | 4 |
| REVISION HISTORY |  |
| 9/15-Rev. 0 to Rev.A Changes to Features Section............................................................ | 1 |
| Added Enhanced Product Features Section.................................. | 1 |
| Change to Table 5 ............................................................................. Changes to Using a Reference as a Power Supply Section and Figure 33 .......................................................................................... | 6 13 |
| Deleted Terminology Section ....................................................... Deleted Theory of Operation Section, Digital-to-Analog Architecture Section, Figure 33; Renumbered Sequentially, | 13 |
| Resistor String Section, Output Amplifier Section, Figure 34, Internal Reference Section, External Reference Section, and Serial Interface Section .................................................................. 15 Deleted Input Shift Register Section, Table 7; Renumbered Sequentially, Table 8, SYNC Interrupt Section, Power-On Reset Section, Software Reset Section, Table 9, Figure 35, and |  |
| Figure 36 .......................................................................................... | 16 |
| Deleted Power-Down Modes Section, Table 10 to Table 13, and Figure 37 .......................................................................................... 17 Deleted LDAC Function Section, Synchronous LDAC Section, LDAC Section, Table 14 to Table 16, and Setup Section................................................................. |  |
| Asynchronous Internal Reference 18 Deleted Microprocessor Interfacing Section, AD5623R-EP to ADSP-BF53x Interface Section, Figure 38, AD5623R-EP M68HC11/MC68L11Interface Section, Figure 39, AD5623R-EP |  |
| Blackfin® to to 80C51 Interface Section, Figure 40, AD5623R-EP to MICOWIRE Interface Section, and Figure 41............................ 19 | 20 |
| Deleted Power Supply Bypassing and Grounding Section ....... |  |

## 4/14-Revision 0: Initial Version

| Absolute Maximum Ratings ............................................................6 |
| - |
| ESD Caution...................................................................................6 |
| Pin Configuration and Function Descriptions..............................7 |
| Typical Performance Characteristics ..............................................8 |
| Applications Information.............................................................. 13 |
| Using a Reference as a Power Supply....................................... 13 |
| Outline Dimensions....................................................................... 14 |
| Ordering Guide .......................................................................... 14 |

## SPECIFICATIONS

VDD = 4.5 V to 5.5 V; RL = 2 kΩ to GND; CL = 200 pF to GND; VREFIN/VREFOUT = VDD; all specifications TMIN to TMAX, unless otherwise noted.

Table 2.

| Parameter 1 | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| STATIC PERFORMANCE 2 |  |  |  |  |  |
|  | 12 |  |  | Bits |  |
| Resolution |  |  | ±1.5 | LSB |  |
| Relative Accuracy, INL |  | ±1 |  |  |  |
| Differential Nonlinearity, DNL |  |  | ±1 | LSB | Guaranteed monotonic by design |
| Zero-Scale Error |  | +2 | +12 | mV | All 0s loaded to DAC register |
| Offset Error |  | ±1 | ±12 | mV |  |
| Full-Scale Error |  | -0.1 | ±1 | %ofFSR | All 1s loaded to DACregister |
| Gain Error |  |  | ±1.5 | %ofFSR |  |
| Zero-Scale Error Drift |  | ±2 |  | µV/°C |  |
| Gain Temperature Coefficient |  | ±2.5 |  | ppm | Of FSR/°C |
| DC Power Supply Rejection Ratio |  | -100 |  | dB | DAC code = midscale; V DD = 5 V ± 10% |
| DC Crosstalk |  |  |  |  |  |
| External Reference |  | 10 |  | µV | Due to full-scale output change; R L = 2 kΩ to GNDor V DD |
|  |  | 10 |  | µV/mA | Due to load current change |
|  |  | 5 |  | µV | Duetopoweringdown(perchannel) |
| Internal Reference |  | 25 |  | µV | Due to full-scale output change; R L = 2 kΩ to GNDor V DD |
|  |  | 20 |  | µV/mA | Due to load current change |
|  |  | 10 |  | µV | Duetopoweringdown(perchannel) |
| OUTPUT CHARACTERISTICS 3 |  |  |  |  |  |
| Output Voltage Range | 0 |  | V DD | V |  |
| Capacitive Load Stability |  | 2 |  | nF | R L =∞ |
|  |  | 10 |  | nF | R L = 2 kΩ |
| DC Output Impedance |  | 0.5 |  | Ω |  |
| Short-Circuit Current |  | 30 |  | mA | V DD = 5 V |
| Power-Up Time |  | 4 |  | μs | Coming out of power-down mode; V DD = 5 V |
| REFERENCE INPUTS |  |  |  |  |  |
| Reference Current |  | 170 | 200 | µA | V REFIN /V REFOUT =V DD = 5.5 V |
| Reference Input Range | 0.75 |  | V DD | V |  |
| Impedance |  |  |  | kΩ |  |
| Reference Input |  | 26 |  |  |  |
| REFERENCE OUTPUT |  |  |  |  |  |
| Output Voltage | 2.495 |  | 2.505 | V | At ambient |
| Reference Temperature Coefficient 3 |  | ±10 |  | ppm/°C |  |
| Output Impedance |  | 7.5 |  | kΩ |  |
| LOGIC INPUTS 3 |  |  |  |  |  |
| Input Current |  |  | ±2 | µA | All digital inputs |
| Input Low Voltage (V INL ) |  |  | 0.8 | V | V DD = 5 V |
| Input High Voltage (V INH ) | 2 |  |  | V | V DD = 5 V |
| Pin Capacitance |  | 3 19 |  | pF pF | DIN, SCLK, and SYNC LDAC and CLR |
| POWER REQUIREMENTS |  |  |  |  |  |
| V DD | 4.5 |  | 5.5 | V |  |
| I DD (Normal Mode) 4 |  |  |  |  | V INH = V DD and V INL =GND |
| Internal Reference Off |  | 0.25 | 0.45 | mA | V DD = 4.5 V to 5.5 V |
| Internal Reference On |  | 0.8 | 1 | mA | V DD = 4.5 V to 5.5 V |
| I DD (All Power-Down Modes) 5 |  | 0.48 | 1 | µA | V DD = 4.5 V to 5.5 V, V INH = V DD and V INL =GND |

4

Interface inactive. All DACs active. DAC outputs unloaded.

5  Both DACs powered down.

## AC CHARACTERISTICS

VDD = 4.5 V to 5.5 V; RL = 2 kΩ to GND; CL = 200 pF to GND; VREFIN/VREFOUT = VDD; all specifications TMIN to TMAX, unless otherwise noted.

## Table 3.

| Parameter 1, 2 | Min Typ | Max | Unit Test Conditions/Comments |
| - | - | - | - |
| SLEW RATE | 1.8 | V/µs |  |
| FEEDTHROUGH |  |  |  |
| Digital Feedthrough | 0.1 | nV-sec |  |
| Reference Feedthrough | -90 | dB | V REFIN /V REFOUT = 2V ± 0.1V p-p, frequency 10 Hz |
| CROSSTALK |  |  |  |
| Digital Crosstalk | 0.1 | nV-sec |  |
| Analog Crosstalk | 1 | nV-sec | External reference |
|  | 4 | nV-sec | Internal reference |
| DAC-to-DAC Crosstalk | 1 | nV-sec | External reference |
|  | 4 | nV-sec | Internal reference |
| MULTIPLYING BANDWIDTH | 340 | kHz | V REFIN /V REFOUT = 2V ± 0.1V p-p |
| TOTAL HARMONIC DISTORTION | -80 | dB | V REFIN /V REFOUT = 2V ± 0.1V p-p, frequency = 10 |
| OUTPUT CHARACTERISTICS |  |  |  |
| Digital-to-Analog Glitch Impulse | 10 | nV-sec | 1 LSB change around major carry |
| Output Voltage Settling Time | 3 | 4.5 µs | ¼to ¾scale settling to ±0.5 LSB |
| Output Noise Spectral Density | 120 | nV/√Hz | DAC code = midscale, 1 kHz |
|  | 100 | nV/√Hz | DAC code = midscale, 10 kHz |
| Output Noise | 15 | μV p-p | 0.1 Hz to 10 Hz |

1  Guaranteed by design and characterization, but not production tested.

2  Temperature range = -55°C to +105°C, typical at +25°C.

## TIMING CHARACTERISTICS

All input signals are specified with tR = tF = 1 ns/V (10% to 90% of VDD) and timed from a voltage level of (VINL + VINH)/2. VDD = 4.5 V to 5.5 V; all specifications TMIN to TMAX, unless otherwise noted.

## Table 4.

| Parameter 1 | Limit atT MIN ,T MAX | Unit | Description |
| - | - | - | - |
| t 1 2 | 20 | ns min | SCLK cycle time |
| t 2 | 9 | ns min | SCLK high time |
| t 3 | 9 | ns min | SCLK low time |
| t 4 | 13 | ns min | SYNC to SCLK falling edge setup time |
| t 5 | 5 | ns min | Data setup time |
| t 6 | 5 | ns min | Data hold time |
| t 7 | 0 | ns min | SCLK falling edge to SYNC rising edge |
| t 8 | 15 | ns min | Minimum SYNC high time |
| t 9 | 13 | ns min | SYNC rising edge to SCLK fall ignore |
| t 10 | 0 | ns min | SCLK falling edge to SYNC fall ignore |
| t 11 | 10 | ns min | LDAC pulse width low |
| t 12 | 15 | ns min | SCLK falling edge to LDAC rising edge |
| t 13 | 5 | ns min | CLR pulse width low |
| t 14 | 0 | ns min | SCLK falling edge to LDAC falling edge |
| t 15 | 300 | ns max | CLR pulse activation time |

## Enhanced Product

## Timing Diagram

Figure 2. Serial Write Operation

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 5.

| Parameter | Rating |
| - | - |
| V DD toGND | -0.3V to +7V |
| V OUTx toGND | -0.3V toV DD + 0.3V |
| V REFIN /V REFOUT toGND | -0.3V toV DD + 0.3V |
| Digital Input Voltage toGND | -0.3V toV DD + 0.3V |
| Operating Temperature Range Industrial | -55°C to +105°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature (T J max) | 150°C |
| Power Dissipation | (T J max -T A )/θ JA |
| MSOP Package (4-Layer Board) |  |
| θ JA Thermal Impedance | 142°C/W |
| θ JC Thermal Impedance | 43.7°C/W |
| Reflow Soldering PeakTemperature Pb-Free | 260 (+0/-5)°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

Figure 3. Pin Configuration

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | V OUT A | Analog Output Voltage from DAC A. The output amplifier has rail-to-rail operation. |
| 2 | V OUT B | Analog Output Voltage from DAC B.The output amplifier has rail-to-rail operation. |
| 3 | GND | Ground. Reference point for all circuitry on the device. |
| 4 | LDAC | Load DAC. Pulsing this pin low allows any or all DAC registers to be updated if the input registers have new data. This allows simultaneous update of all DAC outputs. Alternatively, this pin can be tied permanently low. |
| 5 | CLR | Asynchronous Clear Input. The CLR input is falling edge sensitive. While CLR is low, all LDAC pulses are ignored.When CLR is activated, zero scale is loaded to all input and DAC registers. This clears the output to 0V. The device exits clear code mode on the 24th falling edge of the next write to the device. If CLR is activated during a write sequence, the write is aborted. |
| 6 | SYNC | Level-Triggered Control Input (Active Low). This is the frame synchronization signal for the input data. When SYNC goes low, it enables the input shift register, and data is transferred in on the falling edges of the following clocks. The DAC is updated following the 24th clock cycle unless SYNC is taken high before this edge, in which case the rising edge of SYNC acts as an interrupt and the write sequence is ignored by the DAC. |
| 7 | SCLK | Serial Clock Input. Data is clocked into the input shift register on the falling edge of the serial clock input. Data can be transferred at rates of up to 50 MHz. |
| 8 | DIN | Serial Data Input. This device has a 24-bit input shift register. Data is clocked into the register on the falling edge of the serial clock input. |
| 9 | V DD | Power Supply Input. This device can be operated from 4.5V to 5.5 V. Decouple the supply with a 10 μF capacitor in parallel with a 0.1 μF capacitor to GND. |
| 10 | V REFIN /V REFOUT | Common Reference Input/Reference Output.When the internal reference is selected, this is the reference output pin.When using an external reference, this is the reference input pin. The default for this pin is a reference input. |

## Table 6. Pin Function Descriptions

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 4. INL, External Reference

Figure 5. DNL, External Reference

<!-- image -->

Figure 7. DNL, at 5 V VDD

<!-- image -->

<!-- image -->

12105-080

Figure 8. INL Error and DNL Error vs. Temperature

<!-- image -->

Figure 9. INL Error and DNL Error vs. VREF

<!-- image -->

<!-- image -->

Figure 10. INL Error and DNL Error vs. VDD

<!-- image -->

Figure 11. Gain Error and Full-Scale Error vs. Temperature

<!-- image -->

Figure 12. Gain Error and Full-Scale Error vs. VDD

Figure 13. Zero-Scale Error and Offset Error vs. Temperature

<!-- image -->

Figure 14. Zero-Scale Error and Offset Error vs. VDD

<!-- image -->

12105-090

Figure 15. IDD Histogram with External Reference

<!-- image -->

<!-- image -->

Figure 16. IDD Histogram with Internal Reference

<!-- image -->

Figure 17. Headroom at Rails vs. Source and Sink Current

<!-- image -->

Figure 18. 5 V VDD Source and Sink Capability

<!-- image -->

Figure 19. Supply Current vs. Temperature

Figure 20. Full-Scale Settling Time, 5 V

<!-- image -->

Figure 21. Power-On Reset to 0 V

<!-- image -->

<!-- image -->

Figure 22. Exiting Power-Down to Midscale

<!-- image -->

12105-058

Figure 23. Digital-to-Analog Glitch Impulse (Negative)

12105-059

<!-- image -->

Figure 24. Analog Crosstalk, External Reference

<!-- image -->

Figure 25. Analog Crosstalk, Internal Reference

Figure 26. 0.1 Hz to 10 Hz Output Noise Plot, External Reference

<!-- image -->

Figure 27. 0.1 Hz to 10 Hz Output Noise Plot, Internal Reference

<!-- image -->

<!-- image -->

Figure 28. Noise Spectral Density, Internal Reference

<!-- image -->

Figure 29. Total Harmonic Distortion

Figure 30. Settling Time vs. Capacitive Load

<!-- image -->

Figure 31. Multiplying Bandwidth

<!-- image -->

12105-050

Figure 32. CLR Pulse Activation Time

<!-- image -->

## APPLICATIONS INFORMATION USING A REFERENCE AS A POWER SUPPLY

Because the supply current required by the AD5623R-EP is extremely low, an alternative option is to use a voltage reference to supply the required voltage to the device (see Figure 33). This is especially useful if the power supply is quite noisy or if the system supply voltages are at some value other than 5 V or 3 V , for example, 15 V . The voltage reference outputs a steady supply voltage for the AD5623R-EP. If the ADR293-EP is used, it must supply ~500 μA of current to the AD5623R-EP , with no load on the output of the DAC. When the DAC output is loaded, the ADR293-EP also needs to supply the current to the load. The total current required (with a 5 kΩ load on the DAC output) is

500 μA + (5 V/5 kΩ) = 1.5 mA

The load regulation of the ADR293-EP is typically 30 ppm/mA, which results in a 45 ppm (225 μV) error for the 1.5 mA current drawn from it. This corresponds to a 0.184 LSB error.

Figure 33. ADR293-EP as Power Supply to the AD5623R-EP

<!-- image -->

## OUTLINE DIMENSIONS

## ORDERING GUIDE

| Model 1 | Temperature Range | Accuracy | Internal Reference | Package Description | Package Option | Branding |
| - | - | - | - | - | - | - |
| AD5623RSRMZ-EP-5R7 | -55°C to +105°C | ±1.5 LSB INL | 2.5V | 10-Lead MSOP | RM-10 | DN9 |

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MO-187-BA

Figure 34. 10-Lead Mini Small Outline Package [MSOP] (RM-10) Dimensions shown in millimeters

091709-A

## Enhanced Product

## NOTES

AD5623R-EP

NOTES

<!-- image -->