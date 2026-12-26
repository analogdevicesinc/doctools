<!-- lastmod 2017-11-09 -->
<!-- image -->

## Enhanced Product

## FEATURES

Fully certified DO-160G EMC protection on RS-485 bus pins: Section 22 lightning protection Waveform 3, Waveform 4/ Waveform 1, and Waveform 5A pin injection, Level 4 protection

DO-160G Section 25 ESD protection: ±15 kV air discharge RS-485 A Pin and RS-485 B pin and HBM ESD protection: &gt;±30 kV

±42 V ac/dc peak fault protection on RS-485 bus pins TIA/EIA RS-485 compliant over full supply range

3.0 V to 5.5 V operating voltage range on VCC

1.62 V to 5.5 V VIO logic supply

Common-mode input range: -25 V to +25 V

2.5 Mbps data rate, maximum Half duplex

Enhanced 2.1 V driver output strength at 4.5 V VCC

Receiver short-circuit, open circuit, and floating input fail-safe Supports 256 bus nodes (96 kΩ receiver input resistance)

Glitch free power-up and power-down (hot swap)

- -55°C to +125°C temperature option 16-lead, narrow body SOIC package

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications

(AQEC standard) Military -55°C to +125°C operating temperature range Controlled manufacturing baseline 1 assembly/test site Enhanced product change notification

Qualification data available on request

## APPLICATIONS

Military and aerospace (MILA) avionics for sensors, actuators, and engine control

## Level 4 DO-160G EMC Protected RS-485 Transceiver with Full ± 42 V Fault Protection

[ADM3095E-EP](http://www.analog.com/ADM3095E?doc=ADM3095E.pdf)

## GENERAL DESCRIPTION

The ADM3095E-EP is a 3.0 V to 5.5 V , 2.5 Mbps, RS-485 transceiver that features up to ±42 V ac/dc peak bus overvoltage fault protection on the RS-485 bus pins. This device is designed to withstand overvoltage faults, such as short circuits directly to power supplies, and overvoltage faults, such as ±24 V ac supplies connected in error to the RS-485 A and B bus pins. The ADM3095E-EP integrates fully certified DO-160G electromagnetic capability (EMC) protection on the RS-485 bus pins, with Section 22 lightning protection. The ADM3095E-EP also provides Section 25 ±15 kV electrostatic discharge (ESD) air discharge protection. For Section 22 lightning, the ADM3095E-EP provides protection for Waveform 3, Waveform 4/Waveform 1, and Waveform 5A to Level 4 connecting 33 Ω or 47 Ω current limiting resistors to GND.

This device has an extended common-mode input voltage (VCM) range of ±25 V to improve data communication reliability in noisy environments over long cable lengths where ground loop voltages are possible. The combination of extended common-mode input voltage range, overvoltage fault protection, and DO-160 EMC protection make the ADM3095E-EP a completely integrated EMC protected RS-485 transceiver.

The ADM3095E-EP also features a logic supply pin, VIO, for a flexible digital interface, operational to voltages as low as 1.62 V . The ADM3095E-EP features a high driver differential output voltage, VOD, of 2.1 V minimum at power supply voltages greater than 4.5 V . The device is fully characterized over extended operating temperature ranges, with options of -55°C to +125°C, and is available in a 16-lead, narrow body SOIC package.

Additional information and technical information can be found in the ADM3095E data sheet.

## [ADM3095E-EP](http://www.analog.com/ADM3095E?doc=ADM3095E.pdf)

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Enhanced Product Features ............................................................ 1 |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Functional Block Diagram .............................................................. 3 |
| Specifications..................................................................................... 4 |
| Timing Specifications .................................................................. 5 |
| Timing Diagrams.......................................................................... 5 |
| Absolute Maximum Ratings............................................................ 6 |
| Thermal Resistance ...................................................................... 6 |

## REVISION HISTORY

9/2017-Revision 0: Initial Version

| ESD Caution...................................................................................6 |
| - |
| Pin Configuration and Function Descriptions..............................7 |
| Typical Performance Characteristics ..............................................8 |
| Test Circuits..................................................................................... 11 |
| Theory of Operation ...................................................................... 12 |
| Certified DO-160GEMC Protection ...................................... 12 |
| DO-160G ADM3095E-EP Test Details.................................... 12 |
| Outline Dimensions....................................................................... 14 |
| Ordering Guide .......................................................................... 14 |

## FUNCTIONAL BLOCK DIAGRAM

Figure 1. Functional Block Diagram

<!-- image -->

## SPECIFICATIONS

VCC = 3.0 V to 5.5 V , TA = -55°C (TMIN) to 125°C (TMAX), unless otherwise noted.

Table 1.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| DRIVER |  |  |  |  |  |
| Differential OutputVoltage (V OD ) |  |  |  |  |  |
|  | 1.5 |  | 5.0 | V | V CC ≥ 3.0 V, R = 27 Ωor 50 Ω; see Figure 25 |
|  | 2.1 |  | 5.0 | V | V CC ≥ 4.5 V, R = 27 Ωor 50 Ω; see Figure 25 |
| Differential OutputVoltage overCommon Mode Range &#124;V OD3 &#124; | 1.5 |  | 5.0 | V | V CC ≥ 3.0 V,V CM = -25V to +25V; see Figure 26 |
|  | 2.1 |  | 5.0 | V | V CC ≥ +4.5 V,V CM = -25V to +25V; see Figure 26 |
| ∆&#124;V OD &#124; for Complementary Output States |  |  | 0.2 | V | R = 27 Ωor 50 Ω; see Figure 25 |
| Common-Mode Output Voltage (V OC ) |  |  | 3 | V | R = 27 Ωor 50 Ω; see Figure 25 |
| ∆&#124;V OC &#124; for Complementary Output States |  |  | 0.2 | V | R = 27 Ωor 50 Ω; see Figure 25 |
| Output Short-Circuit Current (V OUT ) |  |  |  |  |  |
| High | -250 |  | +250 | mA | -42V≤V SC 1 ≤ +42V |
| Low | -250 |  | +250 | mA | -42V≤V SC 1 ≤+42V |
| DRIVER INPUT LOGIC |  |  |  |  |  |
| Input Logic Threshold Low |  |  | 0.33V IO | V | 1.62V≤V IO ≤ 5.5V |
| Input Logic Threshold High | 0.7V IO |  |  | V | 1.62V≤V IO ≤ 5.5V |
| Logic Input Current |  |  | ±1 | µA | 0≤V IN ≤V IO |
| RECEIVER |  |  |  |  |  |
| Differential Input Threshold Voltage (V TH ) | -200 | -125 | -30 | mV | -25V≤V CM ≤ +25V |
| Input Hysteresis (∆V TH ) |  | 30 |  | mV | -25V≤V CM ≤ +25V |
| Input Resistance (A, B) | 96 |  |  | kΩ | -25V≤V CM ≤ +25V |
| Input Capacitance (A, B) |  | 150 |  | pF | T A = 25 o C |
| Input Current (A, B) | -1.0 |  | +1.0 | mA | DE = 0V,V CC = 0V or +5V,V IN = ±25V |
|  | -1.0 |  | +1.0 | mA | DE = 0V,V CC = 0V or +5V,V IN = ±42V |
| CMOS Logic Input Current (RE) |  |  | ±1 | µA |  |
| Output Voltage |  |  |  |  |  |
| Low (V OL ) |  |  | 0.2 | V | I OUT = 300 µA |
| High (V OH ) | V IO - 0.2 |  |  | V | V IO ≥ +1.62 V, I OUT = -300 µA |
| Output Short-Circuit Current | 4 |  | 85 | mA | V OUT = GNDorV IO , RE = 0V,V IO ≥ 3.0V |
|  |  |  | 85 | mA | V OUT = GND/V IO , RE = 0V,V IO < 3.0V |
| Three-State Output Leakage Current |  |  | ±2 | µA | RE=V IO , RxD = 0V orV IO |
| POWER SUPPLY |  |  |  |  |  |
| V IO | 1.62 |  | V CC | V |  |
| Supply Current (I CC ) |  |  |  |  |  |
|  |  |  | 8 | mA | No load,DE=V CC =V IO , RE = 0V |
| TxD Data Rate = 2.5 Mbps |  |  | 50 | mA | No load,DE=V CC =V IO ,RE=V CC =V IO |
| RxD Data Rate = 2.5 Mbps |  |  | 6 | mA | No load, DE = 0V, RE = 0V |
| TxD/RxD Data Rate = 2.5 Mbps |  |  | 90 | mA | No load,DE=V CC =V IO , RE = 0V |
| TxD/RxD Data Rate = 2.5 Mbps |  |  |  |  |  |
|  |  |  | 130 | mA | R L = 54Ω,DE=V CC =V IO , RE = 0V |
|  |  | 90 |  | mA | R L =54Ω,DE=V CC =V IO ,RE=0V,V CC =5.5V |
|  |  | 45 |  | mA | R L =54Ω,DE=V CC =V IO ,RE=0V,V CC =3.0V |
| Supply Current in Shutdown Mode |  |  | 5 | µA | DE = 0V,RE=V CC =V IO |

## TIMING SPECIFICATIONS

VCC = 3.0 V to 5.5 V , VIO = 1.62 V to VCC, TA = -55°C (TMIN) to 125°C (TMAX), unless otherwise noted.

## Table 2.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| DRIVER |  |  |  |  |  |
| Data Rate |  |  | 2.5 | Mbps |  |
| Propagation Delay (t PLH , t PHL ) |  | 35 | 500 | ns | R LDIFF = 54 Ω, C L1 = C L2 = 100 pF; see Figure 2 and Figure 27 |
| Differential Skew (t SKEW ) |  | 10 | 50 | ns | R LDIFF = 54 Ω, C L1 = C L2 = 100 pF; see Figure 2 and Figure 27 |
| Rise/Fall Times (t R , t F ) |  | 40 | 130 | ns | R LDIFF = 54 Ω, C L1 = C L2 = 100 pF; see Figure 2 and Figure 27 |
| EnableTime (t ZH , t ZL ) |  | 500 | 2500 | ns | R L = 110 Ω, C L = 50 pF, see Figure 4 and Figure 28 |
| Disable Time (t HZ , t LZ ) |  | 500 | 2500 | ns | R L = 110 Ω, C L = 50 pF, see Figure 4 and Figure 28 |
| EnableTime from Shutdown |  | 4000 | 5500 | ns | R L = 110 Ω, C L = 50 pF, see Figure 4 and Figure 28 |
| RECEIVER |  |  |  |  |  |
| Propagation Delay (t PLH , t PHL ) |  | 120 | 200 | ns | C L = +15 pF,V ID 1 ≥ ±1.5 V; see Figure 3 and Figure 29 |
|  |  | 140 | 220 | ns | C L = +15 pF,V ID 1 ≥ ±600 mV; see Figure 3 and Figure 29 |
| Skew (t SKEW ) |  | 4 | 40 | ns | C L = +15 pF,V ID 1 ≥ ±1.5 V; see Figure 3 and Figure 29 |
| EnableTime (t ZH , t ZL ) |  | 12 | 55 | ns | R L = 1 kΩ, C L = 15 pF; see Figure 5 and Figure 30 |
| Disable Time (t HZ , t LZ ) |  | 12 | 55 | ns | R L = 1 kΩ, C L = 15 pF; see Figure 5 and Figure 30 |
| EnableTime from Shutdown |  | 3000 | 4500 | ns | R L = 1 kΩ, C L = 15 pF; see Figure 5 and Figure 30 |
| Time to Shutdown | 50 | 330 | 3000 | ns | R L = 1 kΩ, C L = 15 pF; see Figure 5 and Figure 30 |
| Rx, Pulse Width Distortion |  |  | 40 | ns | C L = +15 pF,V ID 1 ≥ ±1.5 V; see Figure 3 and Figure 29 |

1 VID is the input differential voltage to the RS-485 receiver.

<!-- image -->

Figure 3. Receiver Propagation Delay Timing Diagram

Figure 4. Driver Enable/Disable Timing Diagram

<!-- image -->

Figure 5. Receiver Enable/Disable Timing Diagram

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 3.

| Parameter | Rating |
| - | - |
| V CC toGND | -0.5V to +7V |
| V IO toGND | -0.5V to +7V |
| Digital Input/Output Voltage (DE, RE, TxD, RxD) | -0.3V toV IO + 0.3V |
| Driver Output/Receiver Input Voltage | ±48V |
| Military Operating Temperature Range | -55°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |
| Maximum Junction Temperature | 150°C |
| Continuous Total Power Dissipation | 400mW |
| Lead Temperature |  |
| Soldering (10 sec) | 300°C |
| Vapor Phase (60 sec) | 215°C |
| Infrared (15 sec) | 220°C |
| ESD (A and B pins only) |  |
| IEC 61000-4-2 Contact Discharge | ±8 kV |
| IEC 61000-4-2 Air Discharge | ±15 kV |
| Electrical Fast Transients (EFT) |  |
| (A and B Pins Only) IEC 61000-4-4 Level 4 EFT | ±2 kV |
| Surge (A and B pins only) |  |
| IEC 61000-4-5 Level 4 Surge | ±4 kV |
| HumanBodyModel(HBM)ESDProtection |  |
| All Pins | ±4 kV |
| A and B Pins Only | >±30 kV |
| Field Induced Charged Device Model (FICDM) ESD | ±1.25 kV |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

Thermal performance is directly linked to printed circuit board (PCB) design and operating environment. Careful attention to PCB thermal design is required.

## Table 4. Thermal Resistance

| PackageType | θ JA 1 | θ JC 1 | Unit |
| - | - | - | - |
| R-16 | 50.9 | 18.9 | °C/W |

1  Thermal impedance simulated values are based on JEDEC 2S2P thermal test board with no vias. See JEDEC JESD51.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 6. ADM3095E-EP Pin Configuration

<!-- image -->

Table 5. ADM3095E-EP Pin Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 8 to 10, 12, 13, 15, 16 | GND | Ground. |
| 2 | V CC | 3.0V to 5.5V Power Supply. It is recommended that a 0.1 µF decoupling capacitor is added between PinV CC and Pin GND. |
| 3 | V IO | 1.62V to 5.5VV IO Logic Supply. It is recommended that a 0.1 µF decoupling capacitor is added between PinV IO and Pin GND. |
| 4 | TxD | Transmit Data Input. Data transmitted by the driver is applied to this input. |
| 5 | DE | Driver Output Enable. Ahigh level on this pin enables the A and B driver differential outputs. A low level places them into a high impedance state. |
| 6 | RE | Receiver Enable Input. This is an active low input. Driving this input low enables the receiver and driving the input high disables the receiver. |
| 7 | RxD | Receiver Output Data. This output is high when (A - B) > -30 mVandlow when (A - B) < -200 mV. |
| 11 | A | Noninverting Driver Output/Receiver Input.When the driver is disabled, or whenV CC is powered down, Pin A is put into a high impedance state to avoid overloading the bus. |
| 14 | B | Inverting Driver Output/Receiver Input.When the driver is disabled, or whenV CC is powered down, Pin B is put into a high impedance state to avoid overloading the bus. |

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 7. Supply Current vs. Temperature, Data Rate = 2.5 Mbps VIO = VCC = 5.5 V

<!-- image -->

Figure 8. Supply Current vs. Temperature, Data Rate = 2.5 Mbps VIO = VCC = 3.0 V

<!-- image -->

Figure 9. Driver Output Current vs. Differential Output Voltage

<!-- image -->

Figure 10. Driver Differential Output Voltage vs. Temperature

Figure 11. Driver Output Current vs. Driver Output High Voltage

<!-- image -->

Figure 12. Driver Output Current vs. Driver Output Low Voltage

<!-- image -->

<!-- image -->

Figure 13. Driver Differential Propagation Delay vs. Temperature

Figure 14. Driver Propagation Delay

<!-- image -->

Figure 15. Receiver Output Current vs. Receiver Output High Voltage

<!-- image -->

## [ADM3095E-EP](http://www.analog.com/ADM3095E?doc=ADM3095E.pdf)

<!-- image -->

Figure 16. Receiver Output Current vs. Receiver Output Low Voltage

Figure 17. Receiver Output High Voltage vs. Temperature

<!-- image -->

Figure 18. Receiver Output Low Voltage vs. Temperature

<!-- image -->

<!-- image -->

Figure 19. Receiver Propagation Delay

<!-- image -->

Figure 20. Receiver Propagation Delay vs. Temperature

<!-- image -->

15680-017

Figure 21. Receiver Performance with Input Common-Mode Voltage of 25 V

<!-- image -->

Figure 22. Short-Circuit Current vs. Pin Voltage

Figure 23. Input Capacitance, A or B Pin vs. Junction Temperature

<!-- image -->

15680-020

Figure 24. Receiver Input Differential Voltage (VID) vs. Signaling Rate

<!-- image -->

## TEST CIRCUITS

<!-- image -->

Figure 25. Driver Voltage Measurement

Figure 26. Driver Voltage Measurement over Common-Mode Voltage Range

<!-- image -->

Figure 27. Driver Propagation Delay

<!-- image -->

## [ADM3095E-EP](http://www.analog.com/ADM3095E?doc=ADM3095E.pdf)

<!-- image -->

Figure 28. Driver Enable/Disable

Figure 29. Receiver Propagation Delay

<!-- image -->

Figure 30. Receiver Enable/Disable

<!-- image -->

## THEORY OF OPERATION

## RS-485 WITH ADDED DO-160G EMC ROBUSTNESS

The ADM3095E-EP is a 3.0 V to 5.5 V RS-485 transceiver with added robustness that reduces system failures when operating in harsh application environments, such as MILA avionics for sensors, actuators, and engine control.

Lightning strikes to jet airliners are common-about once every 1000 flight hours. The DO-160G standard, Environmental Conditions and Test Procedures for Airborne Equipment , is a standard for the environmental testing of avionics hardware. Many airplane manufacturers specify DO-160G, Section 22, lightning induced transient susceptibility, as a requirement for critical systems, like guidance, radars, communications, engine controls, heat controls, and air controls. Aircraft radome, wing tips, fin tips, nacelles, and landing gear are areas most likely to be hit by lightning strikes.

The ADM3095E-EP integrates fully certified DO-160G EMC protection on RS-485 bus pins, with Section 22 lightning protection. The ADM3095E-EP also provides Section 25 ±15 kV ESD air discharge protection. For Section 22 lightning, the ADM3095E-EP provides protection against Waveform 3, Waveform 4/Waveform 1, and Waveform 5A to Level 4 using 33 Ω or 47 Ω current limiting resistors to GND.

## CERTIFIED DO-160G EMC PROTECTION

Table 6 details the open circuit voltage (VOC) and short-circuit current (ISC) as specified in the DO-160G Section 22 lightning transient susceptibility standard for Waveform 3, Waveform 4/ Waveform 1, and Waveform 5A for pin injection testing. The peak currents for the DO-160G Level 4 tests are much greater than the standard industrial surge IEC 61000-4-5 peak currents.

The waveform shape with rise and decay times for the DO160G standard are significantly longer than those specified by the IEC 61000-4-5 standard, as shown in Figure 31. Due to the high amounts of energy associated with the DO-160G Section 22 lightning standard, the ADM3095E-EP is tested using external 33 Ω or 47 Ω A pin and B pin bus current limiting resistors for testing to GND. These resisters are required in addition to the ADM3095E-EP integrated EMC protection circuitry.

Figure 31. DO-160G Section 22 Waveform 1 and Waveform 5A, and IEC 61000-4-5 Surge Waveform

<!-- image -->

## DO-160G ADM3095E-EP TEST DETAILS

Figure 32 and Figure 33 show the Waveform 3 test setup coupling and decoupling network (CDN), the Waveform 5A, and Waveform 4/Waveform 1 CDN. For testing to the RS-485 bus side, GND, an additional 33 Ω or 47 Ω current limiting resistance is added on the A and B bus pins. DO-160G Section 22 testing is performed on one pin at a time. The test is not performed in common mode. Table 7 and Table 8 show a summary of the ADM3095E-EP certified test results.

Table 6. DO-160G Section 22 Pin Injection Level 4 Compared to IEC 61000-4-5 Lightning Level 4

| Level | DO-160GWaveform 3 | DO-160GWaveform 4/Waveform 1 | DO-160GWaveform5A | IEC 61000-4-5 |
| - | - | - | - | - |
| 4 | 1500V, 60 A | 750 V, 150 A | 750 V, 750 A | 4000V, 49 A |
| 3 | 600 V, 24 A | 300 V, 60 A | 300 V, 300 A | 2000V, 24.5 A |

Table 7. DO-160G Section 22 Pin Injection Level 4 Certified Test Results

| Testing to | Current Limiting Resistor | DO-160Waveform 3; 1500V,60A | DO-160Waveform 4/ Waveform 1; 750V,150A | DO-160Waveform 5A; 750V,750A |
| - | - | - | - | - |
| GND | 47 Ωor 33Ω | Pass with 47Ω | Pass with 33Ω | Pass with 33Ω |

## Table 8. DO-160G Section 22 Pin Injection Level 3 Certified Test Results

| Testing to | Current Limiting Resistor | DO-160Waveform 3; 600V,24A | DO-160Waveform 4/ Waveform 1; 300V,60A | DO-160Waveform 5A; 300V,300A |
| - | - | - | - | - |
| GND | 33Ω | Pass | Pass | Pass |

Figure 32. DO-160G Section 22 Waveform, 3 Test Setup and CDN Network

<!-- image -->

Figure 33. DO-160G Section 22 Waveform 5A and Waveform 4/Waveform 1 Test Setup and CDN Network

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MS-012-AC

CONTROLLING DIMENSIONSARE IN MILLIMETERS; INCH DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF MILLIMETER EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 34. 16-Lead Standard Small Outline Package [SOIC\_N] Narrow Body (R-16)

Dimensions shown in millimeters and (inches)

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADM3095ETRZ-EP | -55°C to +125°C | 16-Lead Standard Small Outline Package [SOIC_N] | R-16 |
| ADM3095ETRZ-EP-R7 | -55°C to +125°C | 16-Lead Standard Small Outline Package [SOIC_N] | R-16 |
| EVAL-ADM3095EEPBZ |  | Evaluation Board |  |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

<!-- image -->

060606-A