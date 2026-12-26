<!-- lastmod 2016-04-22 -->
<!-- image -->

## FEATURES

Monolithic Design for Reliability and Low Cost High Slew Rate: 0.5 V/ 𝛍 s

Low Droop Rate TA = 25 ° C: 0.1 mV/ms TA = 125 ° C: 10 mV/ms

Low Zero-Scale Error:  4 mV Digitally Selected Hold and Reset Modes Reset to Positive or Negative Voltage Levels Logic Signals TTL and CMOS Compatible Uncommitted Comparator On-Chip Available in Die Form

## GENERAL DESCRIPTION

The PKD01 tracks an analog input signal until a maximum amplitude is reached. The maximum value is then retained as a peak voltage on a hold capacitor. Being a monolithic circuit, the PKD01 offers significant performance and package density advantages over hybrid modules and discrete designs without sacrificing system versatility. The matching characteristics attained in a monolithic circuit provide inherent advantages when charge injection and droop rate error reduction are primary goals.

Innovative design techniques maximize the advantages of monolithic technology. Transconductance (gm) amplifiers were chosen over conventional voltage amplifier circuit building blocks. The gm amplifiers simplify internal frequency compensation, minimize acquisition time and maximize circuit accuracy. Their outputs are easily switched by low glitch current steering circuits. The steered outputs are clamped to reduce charge injection errors upon entering the hold mode or exiting the reset mode. The inherently low zero-scale error is further reduced by active Zener-Zap trimming to optimize overall accuracy.

## Monolithic Peak Detector with Reset-and-Hold Mode

## PKD01

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

The output buffer amplifier features an FET input stage to reduce droop rate error during lengthy peak hold periods. A bias current cancellation circuit minimizes droop error at high ambient temperatures.

Through the DET control pin, new peaks may either be detected or ignored. Detected peaks are presented as positive output levels. Positive or negative peaks may be detected without additional active circuits, since Amplifier A can operate as an inverting or noninverting gain stage.

An uncommitted comparator provides many application options. Status indication and logic shaping/shifting are typical examples.

## PKD01-SPECIFICATIONS

## ELECTRICAL CHARACTERISTICS (@ VS = ± 15 V, C H = 1000 pF, T A = 25 ° C, unless otherwise noted.)

|  |  |  | PKD01A/E | PKD01A/E | PKD01A/E | PKD01F Max | PKD01F Max | PKD01F Max |  |
| - | - | - | - | - | - | - | - | - | - |
| Parameter | Symbol | Conditions | Min | Typ | Max | Min | Typ |  | Unit |
| g m AMPLIFIERS A, B |  |  |  |  |  |  |  |  |  |
| Zero-Scale Error | V ZS |  |  | 2 | 4 |  |  | 7 | mV |
| Input Offset Voltage | V OS |  |  | 2 | 3 | 3 3 |  | 6 | mV |
| Input Bias Current | I B |  |  | 80 | 150 |  | 80 | 250 | nA |
| Input Offset Current | I OS |  |  | 20 | 40 |  | 20 | 75 | nA |
| Voltage Gain | A V | R L = 10 k Ω , V O = ± 10 V | 18 | 25 |  | 10 | 25 |  | V/mV |
| Open-Loop Bandwidth | BW | A V = 1 |  | 0.4 |  |  | 0.4 |  | MHz |
| Common-Mode Rejection Ratio | CMRR | -10 V ≤ V CM ≤ +10 V | 80 | 90 |  | 74 | 90 |  | dB |
| Power Supply Rejection Ratio | PSRR | ± 9 V ≤ V S ≤ ± 18 V | 86 | 96 |  | 76 | 96 |  | dB |
| Input Voltage Range 1 | V CM |  | ± 10 | ± 11 |  | ± 10 | ± 11 |  | V |
| Slew Rate | SR |  |  | 0.5 |  |  | 0.5 |  | V/ µ s |
| Feedthrough Error 1 |  | ∆ V IN = 20 V, DET = 1, RST = 0 | 66 | 80 |  | 66 | 80 |  | dB |
| Acquisition Time to |  |  |  |  |  |  |  |  |  |
| 0.1% Accuracy 1 | t AQ | 20 V Step, A VCL = +1 |  | 41 | 70 |  | 41 | 70 | µ s |
| Acquisition Time to 0.01% Accuracy 1 | t AQ | 20 V Step, A VCL = +1 |  | 45 |  |  | 45 |  | µ s |
| COMPARATOR |  |  |  |  |  |  |  |  |  |
| Input Offset Voltage | V OS |  |  | 0.5 | 1.5 |  | 1 | 3 | mV |
| Input Bias Current | I B |  |  | 700 | 1000 |  | 700 | 1000 | nA |
| Input Offset Current | I OS |  |  | 75 | 300 |  | 75 | 300 | nA |
| Voltage Gain | A V | 2 k Ω Pull-Up Resistor to 5 V | 5 | 7.5 |  | 3.5 | 7.5 |  | V/mV |
| Common-Mode Rejection Ratio | CMRR | -10 V ≤ V CM ≤ +10 V | 82 | 106 |  | 82 | 106 |  | dB |
| Power Supply Rejection Ratio | PSRR | ± 9 V ≤ V ≤ ± 18 V | 76 | 90 |  | 76 | 90 |  | dB |
| Input Voltage Range 1 | V CM | S | ± 11.5 | ± 12.5 |  | ± 11.5 | ± 12.5 |  | V |
| Low Output Voltage | V OL | I SINK ≤ 5 mA, Logic GND = 0 V |  | +0.15 | +0.4 | -0.2 | +0.15 | +0.4 | V |
| 'OFF' Output Leakage Current | I | V OUT = 5 V | -0.2 | 25 | 80 |  | 25 | 80 | µ A |
| Output Short-Circuit Current | L I SC | V OUT = 5 V | 7 | 12 | 45 | 7 | 12 | 45 | mA |
| Response Time 2 | t S | 5 mV Overdrive, 2 k Ω Pull-Up Resistor to 5 V |  | 150 |  |  | 150 |  | ns |
| DIGITAL INPUTS - RST, DET 2 |  |  |  |  |  |  |  |  |  |
| Logic '1' Input Voltage | V H |  | 2 |  |  | 2 |  |  | V |
| Logic '0' Input Voltage | V L |  |  |  | 0.8 |  |  | 0.8 | V |
| Logic '1' Input Current | I INH | V H = 3.5 V |  | 0.02 | 1 |  | 0.02 | 1 | µ A |
| Logic '0' Input Current | I INL | V L = 0.4 V |  | 1.6 | 10 |  | 1.6 | 10 | µ A |
| MISCELLANEOUS |  |  |  |  |  |  |  |  |  |
| Droop Rate 3 | V DR | T J = 25 ° C |  | 0.01 | 0.07 |  | 0.01 | 0.1 | mV/ms |
|  |  | T A = 25 ° C |  | 0.02 | 0.15 |  | 0.03 | 0.20 | mV/ms |
| Output Voltage Swing: Amplifier C | V OP | DET = 1 R L = 2.5 k Ω | ± 11.5 | ± 12.5 |  | ± | ± |  | V |
| Short-Circuit Current: |  |  |  |  |  | 11 | 12 |  |  |
| Amplifier C Switch Aperture Time | I SC t |  | 7 | 15 75 | 40 | 7 | 15 75 | 40 | mA ns |
| Switch Switching Time | AP ts |  |  | 50 |  |  | 50 |  | ns |
| Slew Rate: Amplifier C | SR | R L = 2.5 k Ω |  | 2.5 |  |  | 2.5 |  | V/ µ s |
| Power Supply Current | I SY | No Load |  | 5 | 7 |  | 6 | 9 | mA |

NOTES

1 Guaranteed by design.

2 DET = 1, RST = 0.

3 Due to limited production test times, the droop current corresponds to junction temperature (TJ). The droop current vs. time (after power-on) curve clarified this point. Since most devices (in use) are on for more than 1 second, ADI specifies droop rate for ambient temperature (TA) also. The warmed-up (TA) droop current specification is correlated to the junction temperature (TJ) value. ADI has a droop current cancellation circuit that minimizes droop current at high temperature. Ambient (TA) temperature specifications are not subject to production testing.

Specifications subject to change without notice.

PKD01 ≤ ≤ ≤ ≤

## ELECTRICAL CHARACTERISTICS (@ VS = ± 15 V, C H = 1000 pF, -55 ° C T A +125 ° C for PKD01AY, -25 ° C T A +85 ° C for PKD01EY, PKD01FY and 0 ° C ≤ T A ≤ +70 ° C for PKD01EP, PKD01FP, unless otherwise noted.)

|  |  | Conditions | PKD01A/E | PKD01A/E | PKD01A/E | PKD01F | PKD01F | PKD01F |  |
| - | - | - | - | - | - | - | - | - | - |
| Parameter | Symbol |  | Min | Typ | Max | Min | Typ | Max | Unit |
| 'g m ' AMPLIFIERS A, B |  |  |  |  |  |  |  |  |  |
| Zero-Scale Error | V ZS |  |  | 4 | 7 |  | 6 | 12 | mV |
| Input Offset Voltage | V OS |  |  | 3 | 6 |  | 5 | 10 | mV |
| Average Input Offset Drift 1 | TCV OS |  |  | -9 | -24 |  | -9 | -24 | µ V/ ° C |
| Input Bias Current | I B |  |  | 160 | 250 |  | 160 | 500 | nA |
| Input Offset Current | I OS |  |  | 30 | 100 |  | 30 | 150 | nA |
| Voltage Gain | A V | R L = 10 k Ω , V O = ± 10 V | 7.5 | 9 |  | 5 | 9 |  | V/mV |
| Common-Mode Rejection Ratio | CMRR | -10 V ≤ V CM ≤ +10 V | 74 | 82 |  | 72 | 80 |  | dB |
| Power Supply Rejection Ratio | PSRR | ± 9 V ≤ V S ≤ ± 18 V | 80 | 90 |  | 70 | 90 |  | dB |
| Input Voltage Range 1 | V CM |  | ± 10 | ± 11 |  | ± 10 | ± 11 |  | V |
| Slew Rate | SR |  |  | 0.4 |  |  | 0.4 |  | V/ µ s |
| Acquisition Time to 0.1% Accuracy 1 | t AQ | 20 V Step, A VCL = +1 |  | 60 |  |  | 60 |  | µ s |
| COMPARATOR |  |  |  |  |  |  |  |  |  |
| Input Offset Voltage | V OS |  |  | 2 | 2.5 |  | 2 | 5 | mV |
| Average Input Offset Drift 1 | TCV OS |  |  | -4 | -6 |  | -4 | -6 | µ V/ ° C |
| Input Bias Current | I B |  |  | 1000 | 2000 |  | 1100 | 2000 | nA |
| Input Offset Current | I OS |  |  | 100 | 600 |  | 100 | 600 | nA |
| Voltage Gain | A V | 2 k Ω Pull-Up Resistor to 5 V | 4 | 6.5 |  | 2.5 | 6.5 |  | V/mV |
| Common-Mode Rejection Ratio | CMRR | -10 V ≤ V CM ≤ +10 V | 80 | 100 |  | 80 | 92 |  | dB |
| Power Supply Rejection Ratio | PSRR | ± 9 V ≤ V S ≤ ± 18 V | 72 | 82 |  | 72 | 86 |  | dB |
| Input Voltage Range 1 | V CM |  | ± 11 |  |  | ± 11 |  |  | V |
| Low Output Voltage | V OL | I SINK ≤ 5 mA, LogicGND=0V | -0.2 | +0.15 | +0.4 | -0.2 | +0.15 | +0.4 | V |
| OFF Output Leakage Current | I L | V OUT = 5 V |  | 25 | 100 |  | 100 | 180 | µ A |
| Output Short-Circuit Current | I SC | OUT = 5 V | 6 | 10 | 45 | 6 | 10 | 45 | mA |
| Response Time | t S | V 5 mV Overdrive, 2 k Ω Pull-Up |  |  |  |  |  |  |  |
|  |  | Resistor to 5 V |  | 200 |  |  | 200 |  | ns |
| DIGITAL INPUTS - RST, DET 2 |  |  |  |  |  |  |  |  |  |
| Logic '1' Input Voltage | V H |  | 2 |  |  | 2 |  |  | V |
| Logic '0' Input Voltage | V L |  |  |  | 0.8 |  |  | 0.8 | V |
| Logic '1' Input Current | I INH | V H = 3.5 V |  | 0.02 | 1 |  | 0.02 | 1 | µ A |
| Logic '0' Input Current | I INL | V L = 0.4 V |  | 2.5 | 15 |  | 2.5 | 15 | µ A |
| MISCELLANEOUS |  |  |  |  |  |  |  |  |  |
| Droop Rate 3 | V DR | T J = Max Operating Temp. T A = Max Operating Temp. |  | 1.2 | 10 |  | 3 | 15 | mV/ms |
|  |  | DET = 1 |  | 2.4 | 20 |  | 6 | 20 | mV/ms |
| Output Voltage Swing Amplifier C | V OP | R L = 2.5 k Ω | ± 11 | ± 12 |  | ± 10.5 ± | 12 |  | V |
| Short-Circuit Current |  |  |  |  |  |  |  |  |  |
| Amplifier C | I SC |  | 6 | 12 | 40 | 6 | 12 75 | 40 | mA |
| Switch Aperture Time Slew Rate: Amplifier C | t AP SR | R L = 2.5 k Ω |  | 75 2 |  |  | 2 |  | ns V/ µ s |
| Power Supply Current | I SY | No Load |  | 5.5 | 8 |  | 6.5 | 10 | mA |

NOTES

1 Guaranteed by design.

2 DET = 1, RST = 0.

3 Due to limited production test times, the droop current corresponds to junction temperature (T J ). The droop current vs. time (after power-on) curve clarifies this point. Since most devices (in use) are on for more than 1 second,  ADI specifies droop rate for ambient temperature (T A) also. The warmed-up (TA) droop current specification is correlated to the junction temperature (T J) value. ADI has a droop current cancellation circuit that minimizes droop current at high temperature. Ambient (TA) temperature specifications are not subject to production testing.

Specifications subject to change without notice.

## PKD01

## ABSOLUTE MAXIMUM RATINGS 1, 2

| ABSOLUTE MAXIMUM RATINGS Supply Voltage . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . ± 18 V |
| - | - |
| Input Voltage . . . . . . . . . . . . . . . . . . . | Equal to Supply Voltage |
| Logic and Logic Ground |  |
| Voltage . . . . . . . . . . . . . . . . . . . . . . | Equal to Supply Voltage |
| Output Short-Circuit Duration . . . . . | . . . . . . . . . . . Indefinite |
| Amplifier A or B Differential Input Voltage | . . . . . . . . . . ± 24 V |
| Comparator Differential Input Voltage | . . . . . . . . . . . . . ± 24 V |
| Comparator Output Voltage . . . . . . . . . . . . . . . . . . . . . . Equal | to Positive Supply Voltage |
| Hold Capacitor Short-Circuit Duration | . . . . . . . . . . Indefinite |
| Lead Temperature (Soldering, 60 sec) | . . . . . . . . . . . . . 300 ° C |
| Storage Temperature Range PKD01AY, PKD01EY, PKD01FY . . . . . . . . . | . . . . . -65 ° C to +150 ° C |
| PKD01EP, PKD01FP . | . . . . . -65 ° C to +125 ° C |
| Operating Temperature Range PKD01AY . . . . . . . . . . . . . . . . . . . | . . . . . -55 ° C to +125 ° C |
| PKD01EY, PKD01FY . . . . . . . . . . | . . . . . . -25 ° C to +85 ° C |
| PKD01EP, PKD01FP . . . . . . . . . . | . . . . . . . . . 0 ° C to 70 ° C |
| Junction Temperature . . . . . . . . . . . . | . . . . . -65 ° C to +150 ° C |

NOTES

1 Absolute  maximum  ratings  apply  to  both  DICE  and  packaged  parts,  unless otherwise noted.

2 Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device  at  these  or  any  other  conditions  above  those  listed  in  the  operational sections of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## THERMAL CHARACTERISTICS

| Package Type | 𝛉 JA * | 𝛉 JC | Unit |
| - | - | - | - |
| 14-Lead Hermetic DIP (Y) | 99 | 12 | ° C/W |
| 14-Lead Plastic DIP (P) | 76 | 33 | ° C/W |

## CAUTION

ESD (electrostatic  discharge)  sensitive  device.  Electrostatic  charges  as  high  as  4000 V  readily accumulate on the human body and test equipment and can discharge without detection. Although the PKD01 features proprietary ESD protection circuitry, permanent damage may occur on devices subjected  to  high-energy  electrostatic  discharges.  Therefore,  proper  ESD  precautions  are recommended to avoid performance degradation or loss of functionality.

## DICE CHARACTERISTICS

<!-- image -->

- 1.RST(RESETCONTROL)

- 9.INVERTINGINPUT(B)

- 2.V+

- 10.COMPARATORNONINVERTINGINPUT

- 3.OUTPUT

- 11.COMPARATORINVERTINGINPUT

- 4.CH(HOLDCAPACITOR)

- 12.COMPARATOROUTPUT

- 5.INVERTINGINPUT(A)

- 13.LOGICGROUND

- 6.NONINVERTINGINPUT(A)

- 14.DET(PEAKDETECTCONTROL)

7. V-

A, B (A) NULL

- 8.NONINVERTINGINPUT(B)

C,D (B)NULL

DIESIZE0.090X0.100INCH,9000SQ.MILS (2.286×2.54mm,5.8SQ.mm)

FORADDITIONALDICEINFORMATIONREFERTO 1986DATABOOK,SECTION2.

## ORDERING GUIDE 1

| Model 2 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| PKD01AY | -55 ° C to +85 ° C | Cerdip | Q-14 |
| PKD01EY | -25 ° C to +85 ° C | Cerdip | Q-14 |
| PKD01FY | -25 ° C to +85 ° C | Cerdip | Q-14 |
| PKD01EP | 0 ° C to 70 ° C | Plastic DIP | N-14 |
| PKD01FP | 0 ° C to 70 ° C | Plastic DIP | N-14 |

## NOTES

1 Burn-in is available on commercial and industrial temperature range parts in cerdip, plastic DIP, and TO-can packages.

2 For devices processed in total compliance to MIL-STD-883, add /883 after part number. Consult factory for 883 data sheet.

## PIN CONFIGURATION

- [x] DET

LOGIC GND

COMP OUT

-IN C

+IN C

-IN B

+IN B

RST

V+

OUTPUT

C H

-IN A

+IN A

V-

PKD01

<!-- image -->

<!-- image -->

## WAFER TEST LIMITS (@ VS = ± 15 V, C H = 1000 pF, T A = 25 ° C, unless otherwise noted.)

| Parameter | Symbol | Conditions | PKD01N Limit | Unit |
| - | - | - | - | - |
| 'g m ' AMPLIFIERS A, B |  |  |  |  |
| Zero-Scale Error | V ZS |  | 7 | mV max |
| Input Offset Voltage | V OS |  | 6 | mV max |
| Input Bias Current | I B |  | 250 | nA max |
| Input Offset Current | I OS |  | 75 | nA max |
| Voltage Gain | A V | R L = 10 k Ω , V O = ± 10 V | 10 | V/mV min |
| Common-Mode Rejection Ratio | CMRR | -10 V ≤ V CM ≤ +10 V | 74 | dB min |
| Power Supply Rejection Ratio | PSRR | ± 9 V ≤ V S ≤ ± 18 V | 76 | dB min |
| Input Voltage Range 1 | V CM |  | ± 11.5 | V min |
| Feedthrough Error |  | ∆ V IN = 20 V, DET = 1, RST = 0 | 66 | dB min |
| COMPARATOR |  |  |  |  |
| Input Offset Voltage | V OS |  | 3 | mV max |
| Input Bias Current | I B |  | 1000 | nA max |
| Input Offset Current | I OS |  | 300 | nA max |
| Voltage Gain 1 | A V | 2 k Ω Pull-Up Resistor to 5 V | 3.5 | V/mV min |
| Common-Mode Rejection Ratio | CMRR | -10 V ≤ V CM ≤ +10 V | 82 | dB min |
| Power Supply Rejection Ratio | PSRR | ± 9 V ≤ V S ≤ ± 18 V | 76 | dB min |
| Input Voltage Range 1 | V CM |  | ± 11.5 | V min |
| Low Output Voltage | V OL | I SINK ≤ 5 mA, Logic GND = 5 V | 0.4 -0.2 | V max V min |
| 'OFF' Output Leakage Current | I L | V OUT = 5 V | 80 | µ A max |
| Output Short-Circuit Current | I SC | V OUT = 5 V | 45 | mA min |
|  |  |  | 7 | mA min |
| DIGITAL INPUTS-RST, DET 2 |  |  |  |  |
| Logic '1' Input Voltage | V H |  | 2 | V min |
| Logic '0' Input Voltage | V L |  | 0.8 | V max |
|  |  | V |  |  |
| Logic '1' Input Current | I INH | V H = 3.5 | 1 | µ A max |
| Logic '0' Input Current | I INL | V L = 0.4 V | 10 | µ A max |
| MISCELLANEOUS |  |  |  |  |
| Droop Rate 3 | V DR | T J = 25 ° C, | 0.1 | mV/ms max |
|  |  | T A = 25 ° C | 0.20 | mV/ms max |
| Output Voltage Swing Amplifier C C | V OP | R L = 2.5 k Ω | ± 11 | V min |
| Short-Circuit Current Amplifier Power Supply Current | I SC I SY | No Load | 40 7 9 | mA max mA min mA max |
| g m AMPLIFIERS A, B |  |  |  |  |
| Slew Rate | SR |  | 0.5 | V/ µ s |
| Acquisition Time 1 | t A | 0.1% Accuracy, 20 V Step, A VCL = 1 | 41 | µ s |
|  | t A | 0.01% Accuracy, 20 V Step, A VCL = 1 | 45 | µ s |
| COMPARATOR |  |  |  |  |
| Response Time |  | 5 mV Overdrive, 2 k Ω Pull-Up Resistor to 5 V | 150 | ns |
| MISCELLANEOUS |  |  |  |  |
| Switch Aperture Time | t AP |  | 75 | ns |
| Switching Time | t S |  | 50 | ns |
| Buffer Slew Rate | SR | R L = 2.5 k Ω | 2.5 | V/ µ s |

NOTES

1 Guaranteed by design.

2 DET = 1, RST = 0.

3 Due to limited production test times, the droop current corresponds to junction temperature (T J ). The droop current vs. time (after power-on) curve clarifies this point. Since most devices (in use) are on for more than 1 second, ADI specifies droop rate for ambient temperature (T A) also. The warmed-up (TA) droop current specification is correlated to the junction temperature (T J) value. ADI has a droop current cancellation circuit that minimizes droop current at high temperature. Ambient (TA) temperature specifications are not subject to production testing.

## PKD01 -Typical Performance Characteristics

<!-- image -->

TPC 1. A and B Input Range vs. Supply Voltage

<!-- image -->

TPC 4. Input Spot Noise vs. Frequency

<!-- image -->

TPC 7. Amplifier A Charge Injection Error vs. Input Voltage and Temperature

<!-- image -->

TPC 2. A and B Amplifiers Offset Voltage vs. Temperature

<!-- image -->

TPC 5. Wideband Noise vs. Bandwidth

<!-- image -->

TPC 8. Output Voltage Swing vs. Supply Voltage (Dual Supply Operation)

<!-- image -->

TPC 3. A, B IOS vs. Temperature

TPC 6. Amplifier B Charge Injection  Error vs. Input Voltage and Temperature

<!-- image -->

TPC 9. Output Voltage vs. Load Resistance

<!-- image -->

<!-- image -->

TPC 10. Output Error vs. Frequency and Input Voltage

<!-- image -->

TPC 13. Large-Signal Inverting Response

<!-- image -->

TPC 16. Settling Time for +10 V to 0 V Step Input

<!-- image -->

TPC 11. Settling Response

TPC 14. Large-Signal Noninverting Response

<!-- image -->

TPC 17. Small-Signal Open-Loop Gain/Phase vs. Frequency

<!-- image -->

## PKD01

<!-- image -->

TPC 12. Settling Response

TPC 15. Settling Time for -10 V to 0 V Step Input

<!-- image -->

TPC 18. Channel-to-Channel Isolation vs. Frequency

<!-- image -->

## PKD01

TPC 19. Off Isolation vs. Frequency

<!-- image -->

TPC 22. Acquisition Time vs. Input Voltage Step Size

<!-- image -->

5V

CH = 1000pF

3kHz

SINEWAVE

100

90

10

0%

INPUT

DETECTED

PEAK

RESET

50

𝛍

s

5V

TPC 25. Acquisition of Sine Wave Peak

+10V

0V

-10V

TPC 20. Droop Rate vs. Time after Power On

<!-- image -->

TPC 23. Droop Rate vs. Temperature

<!-- image -->

1V

1V

5mV

5mV

100

90

10

0%

COMPARATOR OUTPUT

COMPARATOR OUTPUT

TIME - 50ns/DIV

TPC 26. Comparator Output Response Time (2 k Ω Pull-Up Resistor, TA = 25 ° C)

50ns

50ns

OUTPUT VOLTAGE - V

5

4

3

2

1

0

+5

0

-5

INPUT VOLTAGE - mV

<!-- image -->

TPC 21. Acquisition Time vs. External Hold Capacitor and Acquisition Step

TPC 24. Acquisition of Step Input

<!-- image -->

TPC 27. Comparator Output Response Time (2 k Ω Pull-Up Resistor, TA = 25 ° C)

<!-- image -->

OUTPUT VOLTAGE - V

<!-- image -->

TPC 28. Input Logic Range vs. Supply Voltage

<!-- image -->

TPC 31. Supply Current vs. Supply Voltage

<!-- image -->

TPC 34. Comparator Offset Voltage vs. Temperature

<!-- image -->

TPC 29. Input Range of Logic Ground vs. Supply Voltage

TPC 32. Hold Mode Power Supply Rejection vs. Frequency

<!-- image -->

TPC 35. Comparator IOS vs. Temperature

<!-- image -->

## PKD01

<!-- image -->

TPC 30. Logic Input Current vs. Logic Input Voltage

TPC 33. Comparator Input Bias Current vs. Differential Input Voltage

<!-- image -->

TPC 36. Comparator IB  vs. Temperature

<!-- image -->

## PKD01

<!-- image -->

TPC 37. Output Swing of  Comparator vs. Supply Voltage

<!-- image -->

TPC 40. Comparator Output Voltage vs. Output Current and Temperature

<!-- image -->

TPC 38. Comparator Response Time vs. Temperature

TPC 41. Comparator Response Time vs. Temperature

<!-- image -->

TPC 39. Comparator Transfer Characteristic

<!-- image -->

## THEORY OF OPERATION

The typical peak detector uses voltage amplifiers and a diode or an emitter follower to charge the hold capacitor, CH, indirectionally (see Figure 1). The output impedance of A plus D1's dynamic impedance, rd, make up the resistance which determines the feedback loop pole. The dynamic impedance is

<!-- formula-not-decoded -->

The pole moves toward the origin of the S plane as Id goes to zero. The pole movement in itself will not significantly lengthen the acquisition time since the pole is enclosed in the system feedback loop.

Figure 1. Conventional Voltage Amplifier Peak Detector

<!-- image -->

When the moving pole is considered with the typical frequency compensation of voltage amplifiers however, there is a loop stability problem. The necessary compensation can increase the required acquisition time. ADI's approach replaces the input voltage amplifier with a transconductance amplifier (see Figure 2).

The PKD01 transfer function can be reduced to:

<!-- formula-not-decoded -->

where: g m ≈ 1 µ A/mV, ROUT ≈ 20 M Ω .

The diode in series with A's output (see Figure 2) has no effect because it is a resistance in series with a current source. In addition to simplifying the system compensation, the input transconductance amplifier output current is switched by current steering. The steered output is clamped to reduce and match any charge injection.

Figure 2. Transconductance Amplifier Peak Detector

<!-- image -->

Figure 3 shows a simplified schematic of the reset gm amplifier, B. In the track mode, Q1 and Q4 are ON and Q2 and Q3 are OFF. A current of 2I passes through D1, I is summed at B and passes through Q1, and is summed with gmVIN. The current sink can absorb only 3I, thus the current passing through D2 can only be: 2K - gm VIN. The net current into the hold capacitor node then, is gmVIN [IH = 2I - (2I - gmVIN)]. In the hold mode, Q2 and Q3 are ON while Q1 and Q4 are OFF. The net current into the top of D1 is -I until D3 turns ON. With Q1 OFF, the bottom of D2 is pulled up with a current I until D4 turns ON, thus, D1 and D2 are reverse biased by &lt;0.6 V, and charge injection is independent of input level.

The monolithic layout results in points A and B having equal nodal capacitance. In addition, matched diodes D1 and D2 have equal diffusion capacitance. When the transconductance amplifier outputs are switched open, points A and B are ramped equally, but in opposite phase. Diode clamps D3 and D4 cause the swings to have equal amplitudes. The net charge injection (voltage change) at node C is therefore zero.

Figure 3. Transconductance Amplifier with Low Glitch Current Switch

<!-- image -->

The peak transconductance amplifier, A is shown in Figure 4. Unidirectional hold capacitor charging requires diode D1 to be connected in series with the output. Upon entering the peak hold mode D1 is reverse-biased. The voltage clamp limits charge injection to approximately 1 pC and the hold step to 0.6 mV.

Minimizing acquisition time dictates a small CH capacitance. A 1000 pF value was selected. Droop rate was also minimized by providing the output buffer with an FET input stage. A current cancellation circuit further reduces droop current and minimizes the gate current's tendency to double for every 10 ° temperature change.

Figure 4. Peak Detecting Transconductance Amplifier with Switched Output

<!-- image -->

## PKD01

## APPLICATIONS INFORMATION

## Optional Offset Voltage Adjustment

Offset voltage is the primary zero scale error component since a variable voltage clamp limits voltage excursions at D1's anode and reduces charge injection. The PKD01 circuit gain and operational mode (positive or negative peak detection) determine the applicable null circuit. Figures 5 through 8 are suggested circuits. Each circuit also corrects amplifier C offset voltage error.

<!-- image -->

R2

2.  DISCONNECT R C  FROM C H  AFTER AMPLIFIER A ADJUSTMENT.
3.  REPEAT NULL CIRCUIT FOR RESET BUFFER AMPLIFIER B IF REQUIRED. RA, R B  AND R C  NOT NECESSARY FOR AMPLIFIER B ADJUSTMENT.
2.  DISCONNECT R C  FROM C H  AFTER AMPLIFIER A ADJUSTMENT.
3.  REPEAT NULL CIRCUIT FOR RESET BUFFER AMPLIFIER B IF REQUIRED.

Figure 5. VOS Null Circuit for Unity Gain Positive Peak Detector

<!-- image -->

Figure 6. VOS Null Circuit for Differential Peak Detector

A. Nulling Gated Output gm Amplifier A . Diode D1 must be conducting to close the feedback circuit during amplifier A VOS adjustment. Resistor network RA - RC cause D1 to conduct slightly. With DET = 0 and VIN = 0 V, monitor the PKD01 output. Adjust the null potentiometer until VOUT = 0 V. After adjustment, disconnect RC from CH.

B. Nulling Gated gm Amplifier B. Set Amplifier B signal input to VIN = 0 V and monitor the PKD01 output. Set DET = 1, RST = 1 and adjust the null potentiometer for VOUT = 0 V. The circuit gain-inverting or noninverting-will determine which null circuit illustrated in Figures 5 through 8 is applicable.

<!-- image -->

R3

2.  DISCONNECT R C  FROM C H  AFTER AMPLIFIER A ADJUSTMENT.
3.  REPEAT NULL CIRCUIT FOR RESET BUFFER AMPLIFIER B IF REQUIRED.

Figure 7. VOS Null Circuit for Negative Peak Detector

<!-- image -->

R5

2.  DISCONNECT R C  FROM C H  AFTER AMPLIFIER A ADJUSTMENT.
3.  REPEAT NULL CIRCUIT FOR RESET BUFFER AMPLIFIER B IF REQUIRED.

Figure 8. VOS Null Circuit for Positive Peak Detector with Gain

## PEAK HOLD CAPACITOR RECOMMENDATIONS

The hold capacitor (CH) serves as the peak memory element and compensating capacitor. Stable operation requires a minimum value of 1000 pF. Larger capacitors may be used to lower droop rate errors, but acquisition time will increase.

Zero scale error is internally trimmed for CH = 1000 pF. Other CH values will cause a zero scale shift which can be approximated with the following equation.

<!-- formula-not-decoded -->

The peak hold capacitor should have very high insulation resistance and low dielectric absorption. For temperatures below 85 ° C, a polystyrene capacitor is recommended, while a Teflon capacitor is recommended for high temperature environments.

## CAPACITOR GUARDING AND GROUND LAYOUT

Ground planes are recommended to minimize ground path resistance. Separate analog and digital grounds should be used. The two ground systems are tied together only at the common system ground. This avoids digital currents returning to the system ground through the analog ground path.

Figure 9. CH Terminal (Pin 4) Guarding. See Text.

<!-- image -->

The CH terminal (Pin 4) is a high impedance point. To minimize gain errors and maintain the PKD01's inherently low droop rate, guarding Pin 4 as shown in Figure 9 is recommended.

## COMPARATOR

The comparator output high level (VOH) is set by external resistors. It is possible to optimize noise immunity while interfacing to all standard logic families-TTL, DTL, and CMOS. Figure 10 shows the comparator output with external level-setting resistors. Table I gives typical R1 and R2 values for common circuit conditions.

The maximum comparator high output voltage (VOH) should be limited to:

<!-- formula-not-decoded -->

With the comparator in the low state (VOL), the output stage will be required to sink a current approximately equal to VC/R1.

## PKD01

Figure 10. Comparator Output with External Level-Setting Resistors

<!-- image -->

## Table I.

| V C | V OH | R1 | R2 |  |
| - | - | - | - | - |
| 5 | 3.5 | 2.7 k Ω | 6.2 k Ω | V V C OH 1 1 -         |
| 5 | 5.0 | 2.7 k Ω | ∞ | V V C OH 1 1 -         |
| 15 | 3.5 | 4.7 k Ω | 1.5 k Ω | V V C OH 1 1 -         |
| 15 | 5.0 | 4.7 k Ω | 2.4 k Ω | V V C OH 1 1 -         |
| 15 | 7.5 | 7.5 k Ω | 7.5 k Ω | V V C OH 1 1 -         |
| 15 | 10.0 | 7.5 k Ω | 15 k Ω | V V C OH 1 1 -         |

## PEAK DETECTOR LOGIC CONTROL (RST, DET )

The transconductance amplifier outputs are controlled by the digital logic signals RST and DET . The PKD01 operational mode is selected by steering the current (I1) through Q1 and Q2, thus providing high-speed switching and a predictable logic threshold. The logic threshold voltage is 1.4 V when digital ground is at zero volts.

Other threshold voltages (VTH) may be selected by applying the formula:

<!-- formula-not-decoded -->

For proper operation, digital ground must always be at least 3.5 V below the positive supply and 2.5 V above the negative supply. The RST or DET signal must always be at least 2.8 V above the negative supply.

Operating the digital ground at other than zero volts does influence the comparator output low voltage. The VOL level is referenced to digital ground and will follow any changes in digital ground potential:

<!-- formula-not-decoded -->

## PKD01

Figure 11. Logic Control

<!-- image -->

## Typical  Circuit  Configurations

<!-- image -->

<!-- image -->

Figure 13. Unity Gain Positive Peak Detector

<!-- image -->

<!-- image -->

Figure 14. Positive Peak Detector with Gain

<!-- image -->

-18V

Figure 12. Burn-In Circuit

<!-- image -->

## PKD01

<!-- image -->

Figure 15. Negative Peak Detector with Gain

<!-- image -->

<!-- image -->

Figure 16. Unity Gain Negative Peak Detector

<!-- image -->

R1

R2

Figure 17. Alternate Gain Configuration

IF BOTH INPUT SIGNAL (AMPLIFIER A INPUT) AND THE RESET VOLTAGE (AMPLIFIER B INPUT) HAVE THE SAME POSITIVE VOLTAGE GAIN, THE GAIN CAN BE SET BY A SINGLE VOLTAGE DIVIDER FOR BOTH INPUT AMPLIFIERS.

NOTE:

R1, R2, R3 AND R4 &gt; 5k

𝛀

## PKD01

<!-- image -->

Figure 18. Peak-to-Peak Detector

<!-- image -->

1.  DEVICE IS RESET TO 0 VOLTS.
2.  DETECTED PEAKS ARE PRESENTED AS POSITIVE OUTPUT LEVELS.
3.  R = 10k 𝛀 .

Figure 19. Logic Selectable Positive or Negative Peak Detector

<!-- image -->

Figure 20. Peak Reading A/D Converter

## PKD01

Figure 21. Positive Peak Detector with Selectable Reset Voltage

<!-- image -->

Figure 22. Programmable Low Frequency Ramp Generator

<!-- image -->

## OUTLINE DIMENSIONS

Dimensions shown in inches and (mm).

14-Lead Plastic DIP (PDIP) (N-14)

<!-- image -->