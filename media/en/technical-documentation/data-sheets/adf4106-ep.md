<!-- lastmod 2018-10-31 -->
<!-- image -->

## Enhanced Product

## FEATURES

6.0 GHz bandwidth 2.7 V to 3.3 V power supply Separate charge pump supply (VP) allows extended tuning voltage in 3 V systems Programmable dual-modulus prescaler 8/9, 16/17, 32/33, 64/65 Programmable charge pump currents Programmable antibacklash pulse width 3-wire serial interface Analog and digital lock detect Hardware and software power-down mode Support defense and aerospace applications (AQEC) Military temperature range (-55 ° C to +125 ° C) Controlled manufacturing baseline One assembly/test site One fabrication site Product change notification Qualification data available upon request

## APPLICATIONS

Broadband wireless access Satellite systems Instrumentation Wireless LANS

Base stations for wireless radios

<!-- image -->

## GENERAL DESCRIPTION

The ADF4106-EP frequency synthesizer can be used to implement local oscillators in the up-conversion and downconversion sections of wireless receivers and transmitters. It consists of a low noise, digital phase frequency detector (PFD), a precision charge pump, a programmable reference divider, programmable A counter and B counter, and a dual-modulus prescaler (P/P + 1). The A (6-bit) counter and B (13-bit) counter, in conjunction with the dual-modulus prescaler (P/P + 1), implement an N divider (N = BP + A). In addition, the 14-bit reference counter (R counter) allows selectable REFIN frequencies at the PFD input. A complete phase-locked loop (PLL) can be implemented if the synthesizer is used with an external loop filter and voltage controlled oscillator (VCO). Its very high bandwidth means that frequency doublers can be eliminated in many high frequency systems, simplifying system architecture and reducing cost.

Additional application and technical information can be found in the ADF4106 data sheet.

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

## [Document Feedback](https://form.analog.com/Form_Pages/feedback/documentfeedback.aspx?doc=ADF4106-EP.pdf&product=ADF4106-EP&rev=D)

## PLL Frequency Synthesizer

[ADF4106-EP](https://www.analog.com/ADF4106?doc=ADF4106-EP.pdf)

09272-001

## ADF4106-EP

## TABLE OF CONTENTS

| Features .............................................................................................. 1 | ESD Caution...................................................................................5 |
| - | - |
| Applications....................................................................................... 1 | Pin Configurations and Function Descriptions............................6 |
| General Description......................................................................... 1 | Typical Performance Characteristics ..............................................7 |
| Functional Block Diagram .............................................................. 1 | Printed Circuit Board (PCB) Design Guidelines for Chip Scale |
| Revision History ............................................................................... 2 | Package................................................................................................9 |
| Specifications..................................................................................... 3 | Outline Dimensions....................................................................... 10 |
| Timing Characterisitics ............................................................... 4 | Ordering Guide .......................................................................... 10 |
| Absolute Maximum Ratings............................................................ 5 |  |
| REVISION HISTORY |  |
| 10/2018-Rev. Cto Rev.D | 11/2010-Rev. 0 to Rev.A |
| Change to Features Section ............................................................. 1 | Changes to Figure 6...........................................................................7 |
| Changes to Figure 6.......................................................................... 7 | Changes to Figure 11.........................................................................8 |
| Changes to Ordering Guide.......................................................... 10 | Changes to Ordering Guide.......................................................... 10 |
| 11/2014-Rev. B to Rev. C | 8/2010-Revision 0: Initial Version |
| Change to Table 1 ............................................................................. 3 4 |  |
| Change to Table 2 ............................................................................. |  |
| Changes to Table 3............................................................................ 5 |  |
| 8/2012-Rev. Ato Rev. B |  |
| Changes to Table 3............................................................................ 5 |  |
| Updated Outline Dimensions....................................................... 10 |  |
| Changes to Ordering Guide.......................................................... 10 |  |

## SPECIFICATIONS

AVDD = DVDD = 3 V ± 10%, AVDD ≤ VP ≤ 5.5 V, AGND = DGND = CPGND = 0 V, RSET = 5.1 kΩ, dBm referred to 50 Ω, TA = TMAX to TMIN, unless otherwise noted.

## Table 1.

| Parameter | SVersion 1 | Unit | Test Conditions/Comments |
| - | - | - | - |
| RF CHARACTERISTICS |  |  |  |
| RF Input Frequency (RF IN ) | 0.5/6.0 | GHzmin/max | For lower frequencies, ensure slew rate (SR)>320V/µs |
| RF Input Sensitivity | -10/0 | dBmmin/max |  |
| MaximumAllowablePrescaler Output Frequency | 300 | MHz max | P = 8 |
|  | 325 | MHz | P = 16 |
| REF IN CHARACTERISTICS |  |  |  |
| REF IN Input Frequency | 20/300 | MHzmin/max | For f < 20 MHz, ensure SR > 50V/µs |
| REF IN Input Sensitivity 3 | 0.8/V DD | Vp-pmin/max | Biased at AV DD /2 4 |
| REF IN Input Capacitance | 10 | pF max |  |
| REF IN Input Current | ±100 | µA max |  |
| PHASE DETECTOR |  |  |  |
| Phase Detector Frequency 5 | 104 | MHz max | ABP = 0, 0 (2.9 ns antibacklash pulse width) |
| CHARGE PUMP |  |  |  |
| I CP Sink/Source |  |  |  |
| HighValue | 5 | mAtyp | With R SET = 5.1 kΩ |
| LowValue | 625 | µA typ |  |
| Absolute Accuracy | 2.5 | %typ | With R SET = 5.1 kΩ |
| R SET Range | 3.0/11 | kΩ typ |  |
| I CP Three-State Leakage | 2 | nA max | 1 nA typical; T A = 25°C |
| Sink and Source Current Matching | 2 | %typ | 0.5V≤V CP ≤V P - 0.5V |
| I CP vs.V CP | 1.5 | %typ | 0.5V≤V CP ≤V P - 0.5V |
| I CP vs. Temperature | 2 | %typ | V CP =V P /2 |
| LOGIC INPUTS |  |  |  |
| V IH , Input HighVoltage | 1.4 | V min |  |
| V IL , Input LowVoltage | 0.6 | V max |  |
| I INH , I INL , Input Current | ±1 | µA max |  |
| C IN , Input Capacitance | 10 | pF max |  |
| LOGIC OUTPUTS |  |  |  |
| V OH , Output HighVoltage | 1.4 V DD - 0.4 | Vmin V min | Open-drain output chosen, 1kΩpull-up resistor to 1.8V CMOS output chosen |
| I OH | 100 | µA max |  |
| V OL , Output LowVoltage | 0.4 | V max | I OL = 500 µA |
| POWER SUPPLIES |  |  |  |
| AV DD | 2.7/3.3 | V min/V max |  |
| DV DD | AV DD |  |  |
| V P | AV DD /5.5 | V min/V max | AV DD ≤V P ≤ 5.5V |
| I DD 6 (AI DD + DI DD ) | 11 | mAmax | 9.0 mAtypical |
| I DD 7 (AI DD + DI DD ) | 11.5 | mAmax | 9.5 mAtypical |
| I DD 8 (AI DD + DI DD ) | 13 | mAmax | 10.5 mAtypical |
| I P | 0.4 | mAmax | T A = 25°C |

## ADF4106-EP

| Parameter | SVersion 1 | Unit | Test Conditions/Comments |
| - | - | - | - |
| NOISE CHARACTERISTICS |  |  |  |
| Normalized Phase Noise Floor (PN SYNTH ) 10 | -223 | dBc/Hz typ | PLL loop BW=500kHz |
| Normalized 1/f Noise (PN 1_f ) 11 | -122 | dBc/Hz typ | Measured at 10 kHz offset; normalized to 1 GHz |
| Phase Noise Performance 12 |  |  | VCO output |
| 900 MHz 13 | -92.5 | dBc/Hz typ | 1 kHz offset and 200 kHz PFD frequency |
| 5800MHz 14 | -76.5 | dBc/Hz typ | 1 kHz offset and 200 kHz PFD frequency |
| 5800MHz 15 | -83.5 | dBc/Hz typ | 1 kHz offset and1MHz PFD frequency |
| Spurious Signals |  |  |  |
| 900 MHz 13 | -90/-92 | dBc typ | 200 kHz/400 kHz and 200 kHz PFD frequency |
| 5800MHz 14 | -65/-70 | dBc typ | 200 kHz/400 kHz and 200 kHz PFD frequency |
| 5800MHz 15 | -70/-75 | dBc typ | 1 MHz/2MHz and1MHz PFD frequency |

- 1  Operating temperature range is -55°C to +125°C.

2  This is the maximum operating frequency of the CMOS counters. The prescaler value should be chosen to ensure that the RF input is divided down to a frequency that is less than this value.

3 AVDD = DVDD = 3 V.

4  AC coupling ensures AVDD/2 bias.

- 5  Guaranteed by design. Sample tested to ensure compliance.
- 6 TA = 25°C; AVDD = DVDD = 3 V; P = 16; RFIN = 900 MHz.
- 7 TA = 25°C; AVDD = DVDD = 3 V; P = 16; RFIN = 2.0 GHz.
- 8 TA = 25°C; AVDD = DVDD = 3 V; P = 32; RFIN = 6.0 GHz.
- 9 TA = 25°C; AVDD = DVDD = 3.3 V; R = 16383; A = 63; B = 891; P = 32; RFIN = 6.0 GHz.
- 10  The synthesizer phase noise floor is estimated by measuring the in-band phase noise at the output of the VCO and subtracting 20 log N (where N is the N divider value) and 10 log FPFD. PNSYNTH = PNTOT - 10 log FPFD - 20 log N.
- 11 The PLL phase noise is composed of 1/f (flicker) noise plus the normalized PLL noise floor. The formula for calculating the 1/f noise contribution at an RF frequency, fRF, and at a frequency offset, f, is given by PN = P1\_f + 10log(10 kHz/f) + 20log(fRF/1 GHz). Both the normalized phase noise floor and flicker noise are modeled in ADIsimPLL.
- 12  The phase noise is measured with the EVAL-ADF4106-EB1 evaluation board and the Agilent E4440A spectrum analyzer. The spectrum analyzer provides the REFIN for the synthesizer (fREFOUT = 10 MHz at 0 dBm).
- 13 fREFIN = 10 MHz; fPFD = 200 kHz; offset frequency = 1 kHz; fRF = 900 MHz; N = 4500; loop B/W = 20 kHz.
- 14 fREFIN = 10 MHz; fPFD = 200 kHz; offset frequency = 1 kHz; fRF = 5800 MHz; N = 29,000; loop B/W = 20 kHz.
- 15 fREFIN = 10 MHz; fPFD = 1 MHz; offset frequency = 1 kHz; fRF = 5800 MHz; N = 5800; loop B/W = 100 kHz.

## TIMING CHARACTERISITICS

AVDD = DVDD = 3 V ± 10%, AVDD ≤ VP ≤ 5.5 V, AGND = DGND = CPGND = 0 V, RSET = 5.1 kΩ, dBm referred to 50 Ω, TA = TMAX to TMIN, unless otherwise noted.

## Table 2.

| Parameter | Limit 1 (B Version) | Unit | Test Conditions/Comments |
| - | - | - | - |
| t 1 | 10 | ns min | DATA to CLOCK Setup Time |
| t 2 | 10 | ns min | DATA to CLOCK HoldTime |
| t 3 | 25 | ns min | CLOCK High Duration |
| t 4 | 25 | ns min | CLOCK Low Duration |
| t 5 | 10 | ns min | CLOCK to LE Setup Time |
| t 6 | 20 | ns min | LE Pulse Width |

- 1  Operating temperature range (S Version) is -55°C to +125°C.

## Timing Diagram

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 3.

| Parameter | Rating |
| - | - |
| AV DD toGND 1 AV DD to DV DD V P toGND | -0.3V to + 3.6V -0.3V to + 0.3V |
|  | -0.3V to + 5.8V |
| V P to AV DD | -0.3V to + 5.8V |
| Digital I/O Voltage toGND | -0.3V toV DD + 0.3V |
| Analog I/O Voltage toGND | -0.3V toV P + 0.3V |
| REF IN , RF IN A, RF IN B toGND | -0.3V toV DD + 0.3V |
| RF IN A to RF IN B | ±320mV |
| Operating Temperature Range Industrial (S Version) | -55°C to +125°C |
| Storage Temperature Range | -65°C to +125°C |
| Maximum Junction Temperature | 150°C |
| θ JA Thermal Impedance 16-LeadTSSOP | 112°C/W |
| 20-Lead LFCSP (Paddle Soldered) | 30.4°C/W |
| Reflow Soldering Peak Temperature | 260°C |
| Time at Peak Temperature | 40 sec |
| Transistor Count CMOS | 6425 |
| Bipolar | 303 |

1 GND = AGND = DGND = 0 V.

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

This device is a high performance RF integrated circuit with an ESD rating of &lt;2 kV, and it is ESD sensitive. Take proper precautions for handling and assembly.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATIONS AND FUNCTION DESCRIPTIONS

Figure 3. 16-Lead TSSOP Pin Configuration

<!-- image -->

## Table 4. Pin Function Descriptions

<!-- image -->

Figure 4. 20-Lead LFCSP Pin Configuration

| Pin No. TSSOP | Pin No. LFCSP | Mnemonic | Description |
| - | - | - | - |
| 1 | 19 | R SET | Connecting a resistor between this pin and CPGND sets the maximum charge pump output current. The nominal voltage potential at the R SET pin is 0.66 V. The relationship between I CP and R SET is SET CPMAX R I 25.5 = So, with R = 5.1 kΩ, I = 5 mA. |
| 2 | 20 | CP | Charge Pump Output.When enabled, this provides ±I CP to the external loop filter, which in turn drives the external VCO. |
| 3 | 1 | CPGND | Charge Pump Ground. This is the ground return path for the charge pump. |
| 4 | 2, 3 | AGND | Analog Ground. This is the ground return path of the prescaler. |
| 5 | 4 | RF IN B | Complementary Input to the RF Prescaler. This point must be decoupled to the ground plane with a small bypass capacitor, typically 100 pF. |
| 6 | 5 | RF IN A | Input to the RF Prescaler. This small signal input is ac-coupled to the external VCO. |
| 7 | 6, 7 | AV DD | Analog Power Supply. This can range from 2.7V to 3.3 V. Decoupling capacitors to the analog ground plane should be placed as close as possible to this pin. AV DD must be the same value as DV DD . |
| 8 | 8 | REF IN | Reference Input. This is a CMOSinput with a nominal threshold ofV DD /2 and a dc equivalent input resistance of 100kΩ.This input can bedriven from aTTLorCMOScrystal oscillator or it can beac-coupled. |
| 9 | 9, 10 | DGND | Digital Ground. |
| 10 | 11 | CE | Chip Enable. A logic low on this pin powers down the device and puts the charge pump output into three-state mode. Taking the pin high powers up the device, depending on the status of the power- down bit, F2. |
| 11 | 12 | CLK | Serial Clock Input. This serial clock is used to clock in the serial data to the registers. The data is latched into the 24-bit shift register on the CLK rising edge. This input is a high impedance CMOS input. |
| 12 | 13 | DATA | Serial Data Input. The serial data is loaded MSB first with the two LSBs being the control bits. This input is a high impedance CMOSinput. |
| 13 | 14 | LE | Load Enable, CMOSInput.When LE goes high, the data stored in the shift registers is loaded into one of the four latches with the latch being selected using the control bits. |
| 14 | 15 | MUXOUT | This multiplexer output allows either the lock detect, the scaled RF, or the scaled reference frequency to be accessed externally. |
| 15 | 16, 17 | DV DD | Digital Power Supply. This can range from 2.7V to 3.3 V. Decoupling capacitors to the digital ground plane should be placed as close as possible to this pin. DV DD must be the same value as AV DD . |
| 16 | 18 | V P | Charge Pump Power Supply. This should be greater than or equal toV DD . In systems whereV DD is 3V, it can be set to 5.5V and used to drive aVCO with a tuning range of up to 5V. |
| Not applicable |  | EP | Exposed Pad. The exposed pad must be connected to AGND. |

## TYPICAL PERFORMANCE CHARACTERISTICS

09272-005

<!-- image -->

Figure 5. S-Parameter Data for the RF Input

<!-- image -->

Figure 6. Input Sensitivity

<!-- image -->

Figure 7. Phase Noise (900 MHz, 200 kHz, and 20 kHz)

<!-- image -->

Figure 8. Integrated Phase Noise (900 MHz, 200 kHz, and 20 kHz)

Figure 9. Reference Spurs (900 MHz, 200 kHz, and 20 kHz)

<!-- image -->

Figure 10. Phase Noise (5.8 GHz,1 MHz, and 100 kHz)

<!-- image -->

<!-- image -->

Figure 11. Integrated Phase Noise (5.8 GHz,1 MHz, and 100 kHz)

<!-- image -->

Figure 12. Reference Spurs (5.8 GHz,1 MHz, and 100 kHz)

Figure 13. Phase Noise (5.8 GHz,1 MHz, and 100 kHz) vs. Temperature

<!-- image -->

Figure 14. Reference Spurs vs. VTUNE (5.8 GHz,1 MHz, and 100 kHz)

<!-- image -->

09272-015

Figure 15. Phase Noise (Referred to CP Output) vs. PFD Frequency

<!-- image -->

Figure 16. Charge Pump Output Characteristics

<!-- image -->

## PRINTED CIRCUIT BOARD (PCB) DESIGN GUIDELINES FOR CHIP SCALE PACKAGE

The lands on the 20-lead LFCSP (CP-20-6) are rectangular. The PCB pad for these should be 0.1 mm longer than the package land length and 0.05 mm wider than the package land width. The land should be centered on the pad. This ensures that the solder joint size is maximized. The bottom of the LFCSP has a central thermal pad.

The thermal pad on the PCB should be at least as large as this exposed pad. On the PCB, there should be a clearance of at least 0.25 mm between the thermal pad and the inner edges of the pad pattern. This ensures that shorting is avoided.

Thermal vias may be used on the PCB thermal pad to improve thermal performance of the package. If vias are used, they should be incorporated in the thermal pad at 1.2 mm pitch grid. The via diameter should be between 0.3 mm and 0.33 mm, and the via barrel should be plated with 1 oz. copper to plug the via.

The user should connect the PCB thermal pad to AGND.

## OUTLINE DIMENSIONS

## ORDERING GUIDE

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADF4106SRU-EP | -55°C to +125°C | 16-Lead Thin Shrink Small Outline Package [TSSOP] | RU-16 |
| ADF4106SRU-EP-R7 | -55°C to +125°C | 16-Lead Thin Shrink Small Outline Package [TSSOP] | RU-16 |
| ADF4106SRUZ-EP | -55°C to +125°C | 16-Lead Thin Shrink Small Outline Package [TSSOP] | RU-16 |
| ADF4106SRUZ-EP-R7 | -55°C to +125°C | 16-Lead Thin Shrink Small Outline Package [TSSOP] | RU-16 |
| ADF4106SCPZ-EP | -55°C to +125°C | 20-Lead Lead Frame Chip Scale Package [LFCSP_VQ] | CP-20-6 |
| ADF4106SCPZ-EP-R7 | -55°C to +125°C | 20-Lead Lead Frame Chip Scale Package [LFCSP_VQ] | CP-20-6 |

<!-- image -->

## COMPLIANT TO JEDEC STANDARDS MO-153-AB

Figure 17. 16-Lead Thin Shrink Small Outline Package [TSSOP]

(RU-16) Dimensions shown in millimeters

<!-- image -->

## COMPLIANT TOJEDEC STANDARDS MO-220-VGGD-1

Figure 18. 20-Lead Lead Frame Chip Scale Package [LFCSP\_VQ] 4 mm × 4 mm Body, Very Thin Quad (CP-20-6)

Dimensions shown in millimeters

<!-- image -->

04-09-2012-B