<!-- lastmod 2018-10-03 -->
<!-- image -->

## Enhanced Product

## FEATURES

400 MHz bandwidth

2.7 V to 3.3 V power supply Separate charge pump supply (VP) allows extended tuning voltage in 3 V systems Programmable charge pump currents 3-wire serial interface Analog and digital lock detect Hardware and software power-down mode 104 MHz phase frequency detector

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications

(AQEC standard)

Military temperature range: -55°C to +125°C Controlled manufacturing baseline One assembly/test site One fabrication site Product change notification Qualification data available on request

## APPLICATIONS

Clock conditioning

Clock generation IF LO generation

## Phase Detector/Frequency Synthesizer

[ADF4002-EP](http://www.analog.com/ADF4002)

## [Document Feedback](https://form.analog.com/Form_Pages/feedback/documentfeedback.aspx?doc=ADF4002-EP.pdf&product=ADF4002-EP&rev=A)

## GENERAL DESCRIPTION

The ADF4002-EP frequency synthesizer is used to implement local oscillators in the upconversion and downconversion sections of wireless receivers and transmitters. It consists of a low noise digital phase frequency detector (PFD), a precision charge pump, a programmable reference divider, and a programmable N divider. The 14-bit reference counter (R counter) allows selectable REFIN frequencies at the PFD input. A complete phase-locked loop (PLL) can be implemented if the synthesizer is used with an external loop filter and voltage controlled oscillator (VCO). In addition, by programming R and N to 1, the part can be used as a standalone PFD and charge pump.

Additional application and technical information can be found in the ADF4002 data sheet.

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

09187-001

## [ADF4002-EP](http://www.analog.com/ADF4002)

| TABLE OF CONTENTS |
| - |
| Features .............................................................................................. 1 |
| Enhanced Product Features ............................................................ 1 |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Timing Characteristics ................................................................ 4 |
| REVISION HISTORY |
| Changes to Features Section............................................................ 1 1 |
| Added Enhanced Product Features Section.................................. |
| Changes to Figure 4 and Figure 5................................................... 7 |
| Changes to Ordering Guide............................................................ 9 |

11/2010-Revision 0: Initial Version

## Enhanced Product

| Absolute Maximum Ratings ............................................................5 |
| - |
| Thermal Characteristics ...............................................................5 |
| ESD Caution...................................................................................5 |
| Pin Configuration and Function Descriptions..............................6 |
| Typical Performance Characteristics ..............................................7 |
| Outline Dimensions..........................................................................8 |
| Ordering Guide .............................................................................8 |

## SPECIFICATIONS

AVDD = DVDD = 3 V ± 10%, AVDD ≤ VP ≤ 5.5 V, AGND = DGND = CPGND = 0 V, RSET = 5.1 kΩ, dBm referred to 50 Ω, TA = TMAX to TMIN, unless otherwise noted. Operating temperature range is -55°C to +125°C.

| Table 1. Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| RF CHARACTERISTICS |  |  |  |  |  |
| RF Input Sensitivity | -10 |  | 0 | dBm |  |
| RF Input Frequency (RF IN ) | 5 |  | 400 | MHz | For RF IN < 5 MHz, ensure slew rate (SR) > 4 V/µs |
| REF IN CHARACTERISTICS |  |  |  |  |  |
| REF IN Input Frequency | 20 |  | 300 | MHz | For REF IN < 20 MHz, ensure SR > 50 V/µs |
| REF IN Input Sensitivity 1 | 0.8 |  | AV DD | V p-p | Biased at AV DD /2 (ac coupling ensures AV DD /2 bias) |
| REF IN Input Capacitance |  |  | 10 | pF |  |
| REF IN Input Current |  |  | ±100 | µA |  |
| PHASE FREQUENCY DETECTOR (PFD) |  |  |  |  |  |
| Phase Detector Frequency 2 |  |  | 104 | MHz | ABP[2:1] = 00 (2.9 ns antibacklash pulse width) |
| CHARGE PUMP |  |  |  |  | Programmable |
| I CP Sink/Source |  |  |  |  |  |
| High Value |  | 5 |  | mA | R SET = 5.1 kΩ |
| Low Value |  | 625 |  | µA |  |
| Absolute Accuracy |  | 2.5 |  | % | R SET = 5.1 kΩ |
| R SET Range | 3.0 |  | 11 | kΩ |  |
| I CP Three-State Leakage |  | 1 |  | nA | T A = 25°C |
| I CP vs. V CP |  | 1.5 |  | % | 0.5 V ≤ V CP ≤ (V P - 0.5 V) |
| Sink and Source Current Matching |  | 2 |  | % | 0.5 V ≤ V CP ≤ (V P - 0.5 V) |
| I CP vs. Temperature |  | 2 |  | % | V CP = V P /2 |
| LOGIC INPUTS |  |  |  |  |  |
| Input High Voltage, V IH | 1.4 |  |  | V |  |
| Input Low Voltage, V IL |  |  | 0.6 | V |  |
| Input Current, I INH , I INL |  |  | ±1 | µA |  |
| Input Capacitance, C IN |  |  | 10 | pF |  |
| LOGIC OUTPUTS |  |  |  |  |  |
| Output High Voltage, V OH | 1.4 DV DD - |  |  | V V | Open-drain output, 1 kΩ pull-up resistor to 1.8 V CMOSoutput |
| Output High Current, I OH |  |  | 100 | µA |  |
| Output Low Voltage, V OL |  |  | 0.4 | V | I OL = 500 µA |
| POWER SUPPLIES |  |  |  |  |  |
| AV DD | 2.7 |  | 3.3 | V |  |
| DV DD | AV DD |  |  | V |  |
| V P | AV DD |  | 5.5 | V | AV DD ≤ V P ≤ 5.5 V |
| I DD 3 (AI DD + DI DD ) |  | 5.0 | 6.0 | mA |  |
| I P |  |  | 0.4 | mA | T A = 25°C |
| Power-Down Mode |  | 1 |  | µA | AI DD + DI DD |
| NOISE CHARACTERISTICS |  |  |  |  |  |
| Normalized Phase Noise Floor (PN SYNTH ) 4, 5 |  | -222 |  | dBc/Hz | PLL loop bandwidth = 500 kHz |
| Normalized 1/f Noise (PN 1_f ) 4, 6 |  | -119 |  | dBc/Hz | Measured at 10 kHz offset; normalized to 1 GHz |

1 AVDD = DVDD = 3 V.

2  Guaranteed by design. Sample tested to ensure compliance.

3 TA = 25°C; AVDD = DVDD = 3 V; RFIN = 350 MHz. The current for any other setup (25°C, 3.0 V) in mA is given by 2.35 + 0.0046 (REFIN) + 0.0062 (RF); RF frequency and REFIN frequency in MHz.

4  All phase noise measurements were performed with a Rohde &amp; Schwarz FSUP26 phase noise test system using the EVAL-ADF4002EBZ1 evaluation board and the ultralow noise, 100 MHz OCXO from Wenzel (Part No. 501-16843) as the PLL reference.

- 5  The synthesizer phase noise floor is estimated by measuring the in-band phase noise at the output of the VCO and subtracting 20logN (where N is the N divider value) and 10logfPFD. PNSYNTH = PNTOT - 10logfPFD - 20logN.

6 The PLL phase noise is composed of 1/f (flicker) noise plus the normalized PLL noise floor. The formula for calculating the 1/f noise contribution at an RF frequency (fRF) and at a frequency offset (f) is given by PN = P1\_f + 10log(10 kHz/f) + 20log(fRF/1 GHz). Both the normalized phase noise floor and the flicker noise are modeled in ADIsimPLL.

## [ADF4002-EP](http://www.analog.com/ADF4002)

## TIMING CHARACTERISTICS

AVDD = DVDD = 3 V ± 10%, AVDD ≤ VP ≤ 5.5 V, AGND = DGND = CPGND = 0 V, RSET = 5.1 kΩ, dBm referred to 50 Ω, TA = TMAX to TMIN, unless otherwise noted. Operating temperature range is -55°C to +125°C.

Table 2.

| Parameter | Limit 1 | Unit | Description |
| - | - | - | - |
| t 1 | 10 | ns min | DATA to CLK setup time |
| t 2 | 10 | ns min | DATA to CLK hold time |
| t 3 | 25 | ns min | CLK high duration |
| t 4 | 25 | ns min | CLK low duration |
| t 5 | 10 | ns min | CLK to LE setup time |
| t 6 | 20 | ns min | LE pulse width |

## Timing Diagram

Figure 2. Timing Diagram

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 3.

| Parameter | Rating |
| - | - |
| AV DD toGND 1 | -0.3V to +3.6V |
| AV DD to DV DD | -0.3V to +0.3V |
| V P toGND 1 | -0.3V to +5.8V |
| V P to AV DD | -0.3V to +5.8V |
| Digital I/O Voltage toGND 1 | -0.3V to DV DD + 0.3V |
| Analog I/O Voltage toGND 1 | -0.3V toV P + 0.3V |
| REF IN , RF IN A, RF IN B toGND 1 | -0.3V to AV DD + 0.3V |
| Operating Temperature Range Industrial | -55°C to +125°C |
| Storage Temperature Range | -65°C to +125°C |
| Maximum Junction Temperature | 150°C |
| Lead Temperature, Soldering Vapor Phase (60 sec) | 215°C |
| Infrared (15 sec) Count | 220°C |
| Transistor CMOS | 6425 |

- 1  GND = AGND = DGND = CPGND = 0 V.

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

This device is a high performance RF integrated circuit with an ESD rating of &lt;2 kV, and it is ESD sensitive. Proper precautions should be taken for handling and assembly.

## THERMAL CHARACTERISTICS

## Table 4. Thermal Impedance

| PackageType | θ JA | Unit |
| - | - | - |
| TSSOP (RU-16) | 150.4 | °C/W |

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

Figure 3. Pin Configuration (Top View)

Table 5. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | R SET | Connecting a resistor between this pin and CPGND sets the maximum charge pump output current. The nominal voltage potential at the R SET pin is 0.66 V.The relationship betweenI CP and R SET is MAX CP R I 25.5  |
| 2 | CP | Charge Pump Output.When enabled, this output provides ±I CP to the external loop filter that, in turn, drives the external VCO. |
| 3 | CPGND | Charge Pump Ground. This is the ground return path for the charge pump. |
| 4 | AGND | Analog Ground. This is the ground return path of the RF input. |
| 5 | RF IN B | Complementary Input to the RF Input. This pin must be decoupled to the ground plane with a small bypass capacitor, typically 100 pF. |
| 6 | RF IN A | Input to the RF Input. This small-signal input is ac-coupled to the external VCO. |
| 7 | AV DD | Analog Power Supply. This can range from 2.7V to 3.3 V. Decoupling capacitors to the analog ground plane should be placed as close as possible to the AV DD pin. AV DD must be the same value as DV DD . |
| 8 | REF IN | Reference Input. This CMOS input has a nominal threshold of AV DD /2 and a dc equivalent input resistance of 100 kΩ. This input can be driven from a TTL orCMOS crystal oscillator or it can be ac-coupled. |
| 9 | DGND | Digital Ground. |
| 10 | CE | Chip Enable. A logic low on this pin powers down the device and puts the charge pump output into three- state mode.Taking this pin high powers up the device, depending on the status of the Power-Down Bit PD1. |
| 11 | CLK | Serial Clock Input.The serial clock is used to clock in the serial data to the registers. The data is latched into the 24-bit shift register on the CLK rising edge. This input is a high impedance CMOS input. |
| 12 | DATA | Serial Data Input. The serial data is loaded MSB first; the two LSBs are the control bits. This input is a high impedance CMOS input. |
| 13 | LE | Load Enable.When LE goes high, the data stored in the shift registers is loaded into one of the four latches; the latch is selected using the control bits. This input is a high impedance CMOS input. |
| 14 | MUXOUT | Multiplexer Output. This output allows the lock detect, the scaled RF, or the scaled reference frequency to be accessed externally. |
| 15 | DV DD | Digital Power Supply. This can range from 2.7V to 3.3 V. Decoupling capacitors to the digital ground plane should be placed as close as possible to the DV DD pin. DV DD must be the same value as AV DD . |
| 16 | V P | Charge Pump Power Supply. This should be greater than or equal to AV DD . In systems where AV DD is 3 V, V P can be set to 5.5V and used to drive aVCO with a tuning voltage of up to 5 V. |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 4. RF Input Sensitivity

<!-- image -->

Figure 5. RF Input Sensitivity, Low Frequency

<!-- image -->

Figure 6. Integrated Phase Noise (400 MHz, 1 MHz, 50 kHz)

Figure 7. Phase Noise (Referred to CP Output) vs. PFD Frequency

<!-- image -->

Figure 8. Reference Spurs (400 MHz, 1 MHz, 7 kHz)

<!-- image -->

## OUTLINE DIMENSIONS

## ORDERING GUIDE

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MO-153-AB

Figure 9. 16-Lead Thin Shrink Small Outline Package [TSSOP] (RU-16) Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADF4002SRU-EP | -55°C to +125°C | 16-LeadTSSOP | RU-16 |
| ADF4002SRU-EP-RL7 | -55°C to +125°C | 16-LeadTSSOP | RU-16 |
| ADF4002SRUZ-EP | -55°C to +125°C | 16-LeadTSSOP | RU-16 |
| ADF4002SRUZ-EP-RL7 | -55°C to +125°C | 16-LeadTSSOP | RU-16 |

<!-- image -->