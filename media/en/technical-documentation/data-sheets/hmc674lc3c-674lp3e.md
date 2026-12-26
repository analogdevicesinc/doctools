<!-- lastmod 2016-12-13 -->
<!-- image -->

Data Sheet

## FEATURES

Equivalent input bandwidth: 9.3 GHz typical Propagation delay: 85 ps typical Overdrive and slew rate dispersion: 10 ps typical Input signal minimum pulse width: 60 ps typical Resistor programmable hysteresis Differential latch control Power dissipation: 140 mW typical 16-terminal, 3 mm × 3 mm, ceramic leadless chip carrier (LCC) 16-lead lead frame chip scale package (LFCSP)

## APPLICATIONS

Automatic test equipment (ATE) applications High speed instrumentation Digital receiver systems Pulse spectroscopy High speed trigger circuits Clock and data restoration

## GENERAL DESCRIPTION

The HMC674LC3C/HMC674LP3E are silicon germanium (SiGe), monolithic, ultrafast comparators that feature reduced swing positive emitter-coupled logic (RSPECL) output drivers and latch inputs. These comparators support 10 Gbps operation and provide 85 ps propagation delay and an input signal minimum pulse width of 60 ps with 0.2 ps rms of random jitter (RJ). Overdrive and slew rate dispersion is typically 10 ps, making the HMC674LC3C/HMC674LP3E ideal for a wide range of

## 9.3 GHz Latched Comparator with RSPECL Output Stage

HMC674LC3C/HMC674LP3E

## FUNCTIONAL BLOCK DIAGRAM

HMC674LC3C/HMC674LP3E

Figure 1. HMC674LC3C/HMC674LP3E Functional Block Diagram

<!-- image -->

applications from ATE to broadband communications. The RSPECL output stages directly drive 400 mV into a 50 Ω resistor terminated to VTT = (VCCO - 2.0 V), where VTT is the PECL termination voltage (see Figure 16). The HMC674LC3C/ HMC674LP3E feature a high speed latch and programmable hysteresis. These devices can operate in either latch mode or as a tracking comparator.

## HMC674LC3C/HMC674LP3E

## TABLE OF CONTENTS

| Features .............................................................................................. |
| - |
| Applications....................................................................................... |
| Functional Block Diagram .............................................................. |
| General Description......................................................................... |
| Revision History ............................................................................... |
| Specifications..................................................................................... |
| Latch Enable (LE/LE) Specifications ......................................... |
| DC Output Specifications ........................................................... |
| AC Specifications.......................................................................... |
| Power Supply Specifications........................................................ |
| Timing Descriptions .................................................................... |
| Absolute Maximum Ratings............................................................ |

## REVISION HISTORY

Two Hittite Mircrowave product data sheets have been reformatted to the styles and standards of Analog Devices, Inc., and combined into one data sheet.

## 12/2016-v12.0616 (HMC674LC3C and HMC674LP3E) to Rev. K

Updated Format  ..................................................................  Universal

Changes to Title, Features Section, and General Description

Section  ................................................................................................ 1

Changes to Table 7  ............................................................................ 6

Changes to Table 8  ............................................................................ 7

Changes to Figure 10  ........................................................................ 9

Changed Operational Description Section to Theory of

Operation Section  ........................................................................... 10

Changes to Figure 15 and Table 9  ................................................. 12

Updated Outline Dimensions ....................................................... 13

Changes to Ordering Guide .......................................................... 13

| ESD Caution...................................................................................6 |
| - |
| Pin Configurations and Function Descriptions............................7 |
| Interface Schematics .....................................................................8 |
| Typical Performance Characteristics ..............................................9 |
| Theory of Operation ...................................................................... 10 |
| Power Sequencing ...................................................................... 10 |
| Applications Information.............................................................. 11 |
| Evaluation Printed Circuit Board (PCB)................................. 11 |
| Application Circuits................................................................... 12 |
| Outline Dimensions....................................................................... 13 |
| Ordering Guide .......................................................................... 13 |

## SPECIFICATIONS

TA = 25°C, VCCI = 3.3 V, VCCO = 2.0 V , VEE = -3 V , VTT = 0 V , unless otherwise noted.

## Table 1.

| Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - |
| INPUT |  |  |  |  |
| Voltage Range | -2 |  | +2 | V |
| Differential Voltage | -1.75 |  | +1.75 | V |
| Offset Voltage (V OS ) |  | ±5 |  | mV |
| Temperature Coefficient |  | 15 |  | µV/°C |
| Bias Current |  | 15 |  | µA |
| Temperature Coefficient |  | 50 |  | nA/°C |
| Offset Current |  | 4 |  | µA |
| Impedance |  | 50 |  | Ω |
| Common-Mode |  | 350 |  | kΩ |
| Differential |  | 15 |  | kΩ |
| Active Gain |  | 48 |  | dB |
| Common-Mode Rejection Ratio (CMRR) |  | 80 |  | dB |
| Hysteresis, R HYS = Infinity |  | ±1 |  | mV |

## LATCH ENABLE (LE/LE) SPECIFICATIONS

## Table 2.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| LATCH ENABLE (LE/LE) Input Impedance | t PLOL , t PLOH | 1.6 | 8 85 20 |  | kΩ ps ps | Each pin Input overdrive voltage (V OD ) = 200mV V OD =200mV |
| To Output Delay Minimum Pulse Width | t PL |  |  | 2.4 |  |  |
| Input Range LATCH ENABLE (LE/LE) TIME Setup | t S |  |  |  | V | V OD =200mV |
|  |  |  | 45 |  | ps | V OD =200mV |
| Hold | t H |  | - 42 |  | ps |  |

## DC OUTPUT SPECIFICATIONS

VCCO = 2.00 V, VTT = 0 V, unless otherwise noted.

Table 3.

| Parameter | Symbol | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| OUTPUTVOLTAGE |  |  |  |  |  |
| High Level | V OH | 1.03 | 1.09 | 1.14 | V |
| Low Level | V OL | 0.65 | 0.71 | 0.81 | V |
| Differential Swing |  | 440 | 760 | 980 | mVp-p |

## HMC674LC3C/HMC674LP3E

## AC SPECIFICATIONS

Table 4.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| PROPAGATION DELAY (t PDL, t PD , t PDH ) | 80 | 85 | 110 | ps | V OD =500mV |
| Temperature Coefficient |  | 0.45 |  | ps/°C |  |
| Skew (Rising to Falling Transition) |  | 10 |  | ps | V OD =500mV |
| V OD 1 DISPERSION |  | 10 |  | ps | 50mV<V OD < 1V |
| PROPAGATION DELAY (t PD ) vs. INPUT COMMON-MODEVOLTAGE (V CM ) DISPERSION |  | 8 |  | ps | V OD = 500 mV, -1.75V<V CM < +1.75V |
| NOISE (RETURNTO INPUT, RTI) |  | 5.9 |  | nV/√Hz |  |
| EQUIVALENT INPUT BANDWIDTH (BW EQ ) 2 | 8.6 | 9.3 | 12 | GHz |  |
| JITTER |  |  |  |  | 10 Gbps with ±100 mVoverdrive |
| Deterministic |  | 2 |  | ps p-p |  |
| Random |  | 0.2 |  | ps rms |  |
| INPUT SIGNAL MINIMUM PULSEWIDTH |  | 60 |  | ps | V CM = 0V, ±100 mVoverdrive |
| Q/QTIME |  |  |  |  | From 20% to 80% |
| Rise |  | 24 |  | ps |  |
| Fall |  | 15 |  | ps |  |

<!-- formula-not-decoded -->

where:

TRIN is the 20%/80% transition time of a quasi Gaussian signal applied to the comparator input.

TRCOMP is the effective transition time digitized by the comparator.

## POWER SUPPLY SPECIFICATIONS

Table 5.

| Parameter | Symbol | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| VOLTAGE |  |  |  |  |  |
| Power Supply Voltage Input Stage | V CCI | 3.135 | 3.3 | 3.465 | V |
| Power Supply Voltage Output Stage | V CCO | 1.8 | 3.3 | 3.465 | V |
| Negative Power Supply (-3 V) | V EE | -3.15 | -3.0 | -2.85 | V |
| CURRENT |  |  |  |  |  |
| Supply Input | I CCI |  | 9 |  | mA |
| Supply Output | I CCO |  | 45 |  | mA |
| V EE | I EE |  | 19 |  | mA |
| POWER DISSIPATION | P D |  | 140 |  | mW |
| POWER SUPPLY REJECTION RATIO | PSRR |  |  |  |  |
| V CCI |  |  | 38 |  | dB |
| V EE |  |  | 38 |  | dB |

Data Sheet

## TIMING DESCRIPTIONS

Table 6.

| Parameter | Symbol | Description |
| - | - | - |
| Input to Output High Delay | t PDH | The propagation delaymeasured from the time the input signal crosses the reference (± the input offset voltage) to the 50% point of an output low to high transition. |
| Input to Output Low Delay | t PDL | The propagation delaymeasured from the time the input signal crosses the reference (± the input offset voltage) to the 50% point of an output high to low transition. |
| Latch Enable (LE/LE) to Output High Delay | t PLOH | The propagation delay measured from the 50% point of the latch enable (LE/LE) signal high to low transition to the 50% point of an output low to high transition. |
| Latch Enable (LE/LE) to Output Low Delay | t PLOL | The propagation delay measured from the 50% point of the latch enable (LE/LE) signal high to low transition to the 50% point of an output high to low transition. |
| Minimum Hold Time | t H | The minimum time after the positive transition of the latch enable (LE/LE) signal that the input signalmustremain unchangedtobe acquired andheldat the outputs. |
| Minimum Latch Enable (LE/LE) Pulse Width | t PL | The minimum time that the latch enable (LE/LE) signal must be low to acquire an input signal change. |
| Minimum Setup Time | t S | The minimum time before the positive transition of the latch enable (LE/LE) signal that aninput signalchangemust bepresenttobeacquiredandheldat the outputs. |
| Output Rise Time | t R | The amount of time required to transition from alowtoahigh output asmeasured at the 20% and 80% points. |
| Output Fall Time | t F | The amount of time required to transition from ahigh to alowoutput asmeasured at the 20% and 80% points. |
| Input Overdrive Voltage | V OD | The difference between the input voltages (V INP andV INN ). |

## Timing Diagram

<!-- image -->

## HMC674LC3C/HMC674LP3E

## ABSOLUTE MAXIMUM RATINGS

## Table 7.

| Parameter | Rating |
| - | - |
| Supply Voltage |  |
| Input (V CCI to GND) | -0.5V to +4V |
| Output (V CCO to GND) | -0.5V to +4V |
| Positive Differential (V CCI toV CCO ) | -0.5V to +3.3V |
| V EE SupplytoGND | -3.3V to +0.5V |
| Input Voltage | -2V to +2V |
| Differential | -2V to +2V |
| Latch Enable (LE/LE) | -0.5VtoV CCI +0.5V |
| AppliedVoltage (HYS) | V EE toGND |
| Current |  |
| Maximum Input | ±20mA |
| Output | 40mA |
| Continuous PowerDissipation (P DISS ),T A =85°C |  |
| Derate 43.5 mW/°C Above 85°C (HMC674LP3E) | 1.74W |
| Derate 20.4 mW/°C Above 85°C (HMC674LC3C) | 0.816W |
| Junction Temperature | 125°C |
| Maximum Peak Reflow Temperature 1 MSL1andMSL3 | 260°C |
| Thermal Resistance (θ JC ) |  |
| HMC674LP3E | 23°C/W |
| HMC674LC3C | 49°C/W |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature Range | -40°C to +85°C |
| ESDSensitivity,HumanBodyModel(HBM) | Class 1A |

1  See the Ordering Guide section.

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATIONS AND FUNCTION DESCRIPTIONS

<!-- image -->

## NOTES

1. NIC = NOT INTERNALLY CONNECTED. CONNECT THIS PIN TO GROUND FOR IMPROVED NOISE.
2. EXPOSED PAD. THE EXPOSED PAD MUST BE CONNECTED TO VEE.

14861-003

Figure 3. HMC674LC3C Pin Configuration

## Table 8. HMC674LC3C/HMC674LP3E Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 2 3 4 | VTP INP INN VTN | Termination Resistor Return Pin forV P Input. See Figure 5 for the interface schematic. Noninverting Analog Input. See Figure 5 for the interface schematic. Inverting Analog Input. See Figure 5 for the interface schematic. Termination Resistor Return Pin forV Input. See Figure 5 for the interface schematic. |

<!-- image -->

## NOTES

1. NIC = NOT INTERNALLY CONNECTED. CONNECT

THIS PIN TO GROUND FOR IMPROVED NOISE.

2. EXPOSED PAD. THE EXPOSED PAD MUST BE

CONNECTED TO VEE.

Figure 4. HMC674LP3E Pin Configuration

14861-004

## HMC674LC3C/HMC674LP3E

## INTERFACE SCHEMATICS

<!-- image -->

Figure 5. VTP, VTN and INP, INN Interface Schematic

<!-- image -->

Figure 6. LE, LE Interface Schematic

Figure 7. Q, Q Interface Schematic

<!-- image -->

Figure 8. HYS Interface Schematic

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 9. Dispersion vs. Overdrive Voltage

<!-- image -->

Figure 10. Output Voltage vs. Temperature

Figure 11. Normalized Propagation Delay (tPD) vs. Common-Mode Voltage

<!-- image -->

Figure 12. Comparator Hysteresis vs. RHYS Control Resistance

<!-- image -->

## THEORY OF OPERATION

The HMC674LC3C/HMC674LP3E are latched comparators with a 9.3 GHz equivalent input bandwidth. These devices are comprised of three blocks: an input amplifier, a latch, and an output buffer. The latching circuit is level sensitive and consists of a single, high speed latch. The HMC674LC3C/HMC674LP3E comparators support 10 Gbps operation. The input signal minimum pulse width is 60 ps.

The HMC674LC3C/HMC674LP3E operate in either track (transparent) mode, where the output follows the logical value of the input, or latch (hold) mode, where the output value is held to the logical value of the comparison result of the input just prior to (LE - LE) going high. Select track mode operation by either setting (LE - LE) low or by floating the LE and LE inputs. Select latch mode by setting (LE - LE) high. The input impedance of the LE and LE inputs is 8 kΩ; however, these inputs can be terminated with 50 Ω external resistors, if desired.

When the clock inputs are dc-coupled, they operate at an input common-mode voltage of 2 V. In this case, any termination resistors ideally return to 2 V . If the clock inputs are ac-coupled to the HMC674LC3C/HMC674LP3E, return the input termination resistors to ground.

## POWER SEQUENCING

As long as the input signal is not near the -2 V extreme, either VCC or VEE can be powered on first. However, if the input voltage is more negative than -1.8 V , use the following power-up sequence:

1. VEE
2. VCCI and VCCO (if VCCO = VCCI)
3. VCCO (if different than ground)

Note that the power-down sequence is the reverse of this sequence.

It is recommended to power up the HMC674LC3C or the HMC674LP3E before applying the input signal and to remove the input signal prior to powering either down. These recommendations are important if any of the inputs are more negative than -1.8 V .

## APPLICATIONS INFORMATION

## EVALUATION PRINTED CIRCUIT BOARD (PCB)

Figure 13 shows the front side of the evaluation PCB, and Figure 14 shows the back side of the evaluation PCB.

The evaluation PCB used in the application must use RF circuit design techniques. Signal lines must have 50 Ω impedance, and

## HMC674LC3C/HMC674LP3E

the package ground leads must be connected directly to the ground plane similar to that shown in Figure 15. Use a sufficient number of via holes to connect the top and bottom ground planes to provide good RF grounding to 10 GHz. The evaluation PCB shown in Figure 13 is available from Analog Devices, Inc., upon request.

Figure 13. Front Side of the Evaluation PCB

<!-- image -->

Figure 14. Back Side of the Evaluation PCB

<!-- image -->

14861-013

## APPLICATION CIRCUITS

See Figure 15 for the typical application circuit, Table 9 for the bill of materials, and Figure 16 for the output interfacing application circuit.

Figure 15. Typical Application Circuit

<!-- image -->

Table 9. Bill of Materials for the Evaluation PCB (125929-3)

| Item | Description |
| - | - |
| J1 | Eight position vertical header |
| J2 to J7 | 2.92mm, 40 GHz jacks |
| J8 | Terminal strip, single row, 3-pin surface mount (SMT) |
| JP1, JP2 | Two position vertical header |
| C1 to C3, C5, C6, C8 to C10 | 100 pF capacitors, 0402 package |
| C4, C7, C11 | 330 pF capacitors, 0402 package |
| C12 to C14 | 4.7 µF tantalum capacitors |
| TP1 to TP4 | DC pin, swage mount test points |
| U1 | HMC674LC3C/HMC674LP3E comparator |
| PCB | 125929-3 1 evaluation PCB, circuit board material is Rogers 4350 or Arlon 25FR |

Figure 16. Output Interfacing Application Circuit, Output to Oscilloscope

<!-- image -->

## OUTLINE DIMENSIONS

PKG-000000

<!-- image -->

04-25-2016-A

Figure 17. 16-Terminal Ceramic Leadless Chip Carrier [LCC]

(E-16-1)

Dimensions shown in millimeters

<!-- image -->

Figure 18. 16-Lead Lead Frame Chip Scale Package [LFCSP] 3 mm × 3 mm Body and 0.90 mm Package Height (HCP-16-1) Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Body Material | Lead Finish | MSL Rating 2 | Package Description | Package Option | Branding |
| - | - | - | - | - | - | - | - |
| HMC674LC3C | -40°C to +85°C | Alumina, White | Gold over Nickel | MSL3 | 16-Terminal LCC | E-16-1 | H674 XXXX |
| HMC674LC3CTR | -40°C to +85°C | Alumina, White | Gold over Nickel | MSL3 | 16-Terminal LCC | E-16-1 | H674 XXXX |
| HMC674LC3CTR-R5 | -40°C to +85°C | Alumina, White | Gold over Nickel | MSL3 | 16-Terminal LCC | E-16-1 | H674 XXXX |

## ORDERING GUIDE

PKG-000000

02-13-2015-A

## HMC674LC3C/HMC674LP3E

## Data Sheet

| Model 1 | Temperature Range | Package Body Material | Lead Finish | MSL Rating 2 | Package Description | Package Option | Branding |
| - | - | - | - | - | - | - | - |
| HMC674LP3E | -40°C to +85°C | Low Stress, Injection Molded Plastic | 100% Matte Sn | MSL1 | 16-Lead LFCSP | HCP-16-1 | H674 XXXX |
| HMC674LP3ETR | -40°C to +85°C | Low Stress, Injection Molded Plastic | 100% Matte Sn | MSL1 | 16-Lead LFCSP | HCP-16-1 | H674 XXXX |
| 125932-HMC674LC3C 125932-HMC674LP3E |  |  |  |  | HMC674LC3C Evaluation Board HMC674LP3E Evaluation Board |  |  |

<!-- image -->