<!-- lastmod 2016-04-22 -->
<!-- image -->

<!-- image -->

## SMP04-SPECIFICATIONS

ELECTRICAL CHARACTERISTICS (@ VDD = +12.0 V, V SS = DGND = 0 V, R L =  No Load, T A = Operating Temperature Range

specified in Absolute Maximum Ratings, unless otherwise noted.)

| Parameter | Symbol | Conditions | Min | Typ | Max | Units |
| - | - | - | - | - | - | - |
| Linearity Error |  |  |  | 0.01 |  | % |
| Buffer Offset Voltage | V OS | V IN = 6 V | -10 | ± 2.5 | +10 | mV |
| Hold Step | V HS | V IN = 6 V, T A = +25 ° C to +85 ° C V = 6 V, T = -40 ° C |  | 2.5 | 4 5 | mV mV |
| Droop Rate | ∆ V/ ∆ t | IN A V IN = 6 V, T A = +25 ° C |  | 2 | 25 | mV/s |
| Output Source Current 1 | I SOURCE | V IN = 6 V | 1.2 |  |  | mA |
| Output Sink Current 1 | I SINK | V IN = 6 V | 0.5 |  |  | mA |
| Output Voltage Range | OVR | R L = 20 k Ω | 0.06 |  | 10.0 | V |
|  |  | R L = 10 k Ω | 0.06 |  | 9.5 | V |
| LOGIC CHARACTERISTICS |  |  |  |  |  |  |
| Logic Input High Voltage | V INH |  | 2.4 |  |  | V |
| Logic Input Low Voltage | V INL |  |  |  | 0.8 | V |
| Logic Input Current | I IN |  |  | 0.5 | 1 | µ A |
| DYNAMIC PERFORMANCE 2 |  |  |  |  |  |  |
| Acquisition Time 3 | t AQ | T A = +25 ° C, 0 V to 10 V Step to 0.1% ° ≤ ≤ ° |  | 3.5 | 4.25 | µ s µ |
| Acquisition Time 3 | t AQ | -40 C T A +85 C T A = +25 ° C, 0 V to 10 V Step to 0.01% |  | 3.75 9 | 5.25 | s µ s |
| Hold Mode Settling Time | t H | To 1 mV |  | 1 |  | µ s |
| Slew Rate 4 | SR | R L = 20 k Ω | 3 | 4 |  | V/ µ s |
| Capacitive Load Stability | C L | <30% Overshoot |  | 500 |  | pF |
| Analog Crosstalk |  | 0 V to 10 V Step |  | -80 |  | dB |
| SUPPLY CHARACTERISTICS |  |  |  |  |  |  |
| Power Supply Rejection Ratio | PSRR | 10.8 V ≤ V DD ≤ 13.2 V | 60 | 75 |  | dB |
| Supply Current | I DD |  |  | 4 | 7 | mA |
| Power Dissipation | P DIS |  |  |  | 84 | mW |

## ELECTRICAL CHARACTERISTICS

## (@ VDD = +5.0 V, V SS = -5.0 V, DGND = 0.0 V, R L =  No Load, T A = Operating Temperature

Range specified in Absolute Maximum Ratings, unless otherwise noted.)

| Parameter | Symbol | Conditions | Min | Typ | Max | Units |
| - | - | - | - | - | - | - |
| Linearity Error |  |  |  | 0.01 |  | % |
| Buffer Offset Voltage | V OS | V IN = 0 V | -10 | ± 2.5 | +10 | mV |
| Hold Step | V HS | V IN = 0 V, T A = +25 ° C to +85 ° V = 0 V, T = -40 ° C |  | 2.5 | 4 5 | mV mV |
| Droop Rate | ∆ V/ ∆ t | IN A V IN = 0 V, T A = +25 ° C |  | 2 | 25 | mV/s |
| Output Resistance | R OUT |  |  | 1 |  | Ω |
| Output Source Current 1 | I SOURCE | V IN = 0 V | 1.2 |  |  | mA |
| Output Sink Current 1 | I SINK | V IN = 0 V | 0.5 |  |  | mA |
| Output Voltage Range |  | R L = 20 k Ω | -3.0 |  | +3.0 | V |
| LOGIC CHARACTERISTICS | OVR |  | 2.4 |  |  | V |
| Logic Input High Voltage Logic Input Low Voltage | V INH V INL |  |  | 0.5 | 0.8 | V |
| Logic Input Current | I IN |  |  |  | 1 | µ A |
| DYNAMIC PERFORMANCE 2 |  |  |  |  |  |  |
| Acquisition Time 3 | t AQ | -3 V to +3 V Step to 0.1% |  | 3.6 | 11 | µ s |
| Acquisition Time 3 | t AQ | -3 V to +3 V Step to 0.01% |  | 9 |  | µ s |
| Hold Mode Settling Time | t H | To 1 mV |  | 1 |  | µ s |
| Slew Rate 5 | SR | R L = 20 k Ω |  | 3 |  | V/ µ s |
| Capacitive Load Stability | C L | <30% Overshoot | 500 |  |  | pF |
| SUPPLY CHARACTERISTICS |  |  |  |  |  |  |
| Power Supply Rejection Ratio | PSRR | ± 5 V ≤ V DD ≤ ± 6 V | 60 | 75 |  | dB |
| Supply Current | I DD |  |  | 3.5 | 5.5 | mA |
| Power Dissipation | P DIS |  |  |  | 55 | mW |

NOTES

1 Outputs are capable of sinking and sourcing over 20 mA, but linearity and offset are guaranteed at specified load levels.

2 All input control signals are specified with tR = tF = 5 ns (10% to 90% of +5 V) and timed from a voltage level of 1.6 V.

3 This parameter is guaranteed without test.

4 Slew rate is measured in the sample mode with a 0 V to 10 V step from 20% to 80%.

5 Slew rate is measured in the sample mode with a -3 V to +3 V step from 20% to 80%.

Specifications are subject to change without notice.

## ABSOLUTE MAXIMUM RATINGS

| (T A = +25 ° C unless otherwise noted) |  |
| - | - |
| V DD to DGND . . . . . . . . . . . . . . . . . | . . . . . . -0.3 V, 17 V |
| V DD to V SS . . . . . . . . . . . . . . . . . . . | . . . . . . -0.7 V, 17 V |
| V LOGIC to DGND . . . . . . . . . . . . . . | . . . . . . -0.3 V, V DD |
| V IN to DGND . . . . . . . . . . . . . . . . . | . . . . . . . . . V SS , V DD |
| V OUT to DGND . . . . . . . . . . . . . . . . | . . . . . . . . . V SS , V DD |
| Analog Output Current . . . . . . . . . . (Not Short-Circuit | . . . . . . . . . ± 20 mA |
| Protected) Digital Input Voltage to DGND . . . | -0.3 V, V DD + 0.3 V |
| Operating Temperature Range EQ, EP, ES . . . . . . . . . . . . . . . . . | . . . -40 ° C to +85 ° C |
| Junction Temperature . . . . . . . . . . . | . . . . . . . . . .+150 ° C |
| Storage Temperature . . . . . . . . . . . . | . . -65 ° C to +150 ° C |
| Lead Temperature (Soldering, 60 sec) | . . . . . . . . . .+300 ° C |

## PIN CONNECTIONS

16-Lead Cerdip 16-Lead Plastic DIP 16-Lead SO

<!-- image -->

## CAUTION

ESD (electrostatic discharge) sensitive device. Electrostatic charges as high as 4000 V readily accumulate  on  the  human  body  and  test  equipment  and  can  discharge  without  detection. Although the SMP04 features proprietary ESD protection circuitry, permanent damage may occur  on  devices  subjected  to  high  energy  electrostatic  discharges.  Therefore,  proper  ESD precautions are recommended to avoid performance degradation or loss of functionality.

## SMP04

| Package Type | u JA * | u JC | Units |
| - | - | - | - |
| 16-Lead Cerdip | 94 | 12 | ° C/W |
| 16-Lead Plastic DIP | 76 | 33 | ° C/W |
| 16-Lead SO | 92 | 27 | ° C/W |

## CAUTION

1. Stresses  above  those  listed  under  Absolute  Maximum  Ratings  may  cause permanent damage to the device. This is a stress rating only; function operation at or above this specification is not implied. Exposure to the above maximum rating conditions for extended periods may affect device reliability.
2. Digital  inputs  and  outputs  are  protected;  however,  permanent  damage  may occur on unprotected units from high energy electrostatic fields. Keep units in conductive foam or packaging at all times until ready to use. Use proper antistatic handling procedures.
3. Remove power before inserting or removing units from their sockets.

## ORDERING GUIDE

| Model | Temperature Range | Package Description | Package Options* |
| - | - | - | - |
| SMP04EQ | -40 ° C to +85 ° C | Cerdip-16 | Q-16 |
| SMP04EP | -40 ° C to +85 ° C | PDIP-16 | N-16 |
| SMP04ES | -40 ° C to +85 ° C | SO-16 | R-16A |

<!-- image -->

## SMP04

Dice Characteristics Die Size: 0.80 x 0.120 mil = 9,600 sq. mil (2.032 x 3.048mm = 6.193 sq. mm)

<!-- image -->

## WAFER TEST LIMITS (@ VDD = +12 V, V SS = DGND = 0 V, R L = No Load, TA = +25 8 C, unless otherwise noted.)

| Parameter | Symbol | Conditions | SMP04G Limits | Units |
| - | - | - | - | - |
| Buffer Offset Voltage Hold Step Droop Rate Output Source Current Output Sink Current Output Voltage Range | V OS V HS ∆ V/ ∆ t I SOURCE I SINK OVR | V IN = +6 V V IN = +6 V V IN = +6 V V IN = +6 V V IN = +6 V R L = 20 k Ω R L = 10 k Ω | ± 10 ± 4 25 1.2 0.5 0.06/10.0 0.06/9.5 | mV max mV max mV/s max mA min mA min V min/max V min/max |
| LOGIC CHARACTERISTICS Logic Input High Voltage Logic Input Low Voltage Logic Input Current | V INH V INL I IN |  | 2.4 0.8 1 | V min V max µ A max |
| SUPPLY CHARACTERISTICS Power Supply Rejection Ratio Supply Current Power Dissipation | PSRR I DD P DIS | 10.8 V ≤ V DD ≤ 13.2 V | 60 7 84 | dB min mA max mWmax |

## NOTE

Electrical tests are performed at wafer probe to the limits shown. Due to variations in assembly methods and normal yield loss, yield after packaging is not guaranteed for standard product dice. Consult factory to negotiate specifications based on dice lot qualifications through sample lot assembly and testing.

<!-- image -->

Figure 1. Droop Rate vs. Temperature

Figure 4. Hold Step vs. Input Voltage

<!-- image -->

Figure 7. Offset Voltage vs. Input Voltage (TA = +25 ° C)

<!-- image -->

## Typical Performance Characteristics-SMP04

Figure 2. Droop Rate vs. Input Voltage (TA = +25 ° C)

<!-- image -->

125

<!-- image -->

Figure 5. Hold Step vs. Temperature

<!-- image -->

Figure 8. Offset Voltage vs. Input Voltage (TA = +125 ° C)

<!-- image -->

Figure 3. Droop Rate vs. Input Voltage (TA = +125 ° C)

Figure 6. Slew Rate vs. VDD

<!-- image -->

Figure 9. Offset Voltage vs. Input Voltage (TA = -55 ° C)

<!-- image -->

## SMP04

<!-- image -->

125

Figure 10. Offset Voltage vs. Temperature

<!-- image -->

Figure 13. Gain, Phase Shift vs. Frequency

<!-- image -->

Figure 11. Supply Current vs. VDD

<!-- image -->

Figure 14. Output Impedance vs. Frequency

Figure 12. Sample Mode Power Supply Rejection

<!-- image -->

Figure 15. Maximum Output Voltage vs. Frequency

<!-- image -->

## GENERAL INFORMATION

The SMP04 is a quad sample-and-hold with each track-andhold having its own input, output, control, and on-chip hold capacitor. The combination of four high performance track-andhold capacitors on a single chip greatly reduces board space and design time while increasing reliability.

After the device selection, the primary considerations in using track-and-holds are the hold capacitor and layout. The SMP04 eliminates most of these problems by having the hold capacitors internal, eliminating the problems of leakage, feedthrough, guard ring layout and dielectric absorption.

## POWER SUPPLIES

The SMP04 is capable of operating with either single or dual supplies over a voltage range of 7 to 15 volts. Based on the supply voltages chosen, VDD and VSS establish the output voltage range, which is:

<!-- formula-not-decoded -->

Note that several specifications, including acquisition time, offset and output voltage compliance will degrade for a total supply voltage of less than 7 V. Positive supply current is typically 4 mA with the outputs unloaded. The SMP04 has an internally regulated TTL supply so that TTL/CMOS compatibility will be maintained over the full supply range.

## Single Supply Operation Grounding Considerations

In single supply applications, it is extremely important that the VSS (negative supply) pin be connected to a clean ground. This is because the hold capacitor is internally tied to VSS. Any noise or disturbance in the ground will directly couple to the output of the sample-and-hold, degrading the signal-to-noise performance. It is advisable that the analog and digital ground traces on the circuit board be physically separated to reduce digital switching noise from entering the analog circuitry.

## Power Supply Bypassing

For optimum performance, the VDD supply pin must also be bypassed with a good quality, high  frequency ceramic capacitor. The recommended value is 0.1 µ F. In the case where dual supplies are used, VSS (negative supply) bypassing is particularly important. Again this is because the internal hold capacitor is tied to VSS. Good bypassing prevents high frequency noise from entering the sample-and-hold amplifier. A 0.1 µ F ceramic bypass capacitor is generally sufficient. For high noise environments, adding a 10 µ F tantalum capacitor in parallel with the 0.1 µ F provides additional protection.

## Power Supply Sequencing

It may be advisable to have the V DD turn on prior to having logic levels on the inputs. The SMP04 has been designed to be resistant to latch-up, but standard precautions should still be taken.

## OUTPUT BUFFERS (Pins 1, 2, 14 and 15)

The buffer offset specification is ± 10 mV; this is less than 1/2 LSB of an 8-bit DAC with 10 V full scale. Change in offset over the output range is typically 3 mV. The hold step is the magnitude of the voltage step caused when switching from sample-to-hold mode. This error is sometimes referred to as the pedestal error or sample-to-hold offset, and is about 2 mV with little variation. The droop rate of a held channel is 2 µ V/ms typical and ± 25 µ V/ ms maximum.

The buffers are designed primarily to drive loads connected to ground. The outputs can source more than 1.2 mA each, over the full voltage range and maintain specified accuracy. In split supply operation, symmetrical output swings can be obtained by restricting the output range to 2 V from either supply.

On-chip SMP04 buffers eliminate potential stability problems associated with external buffers; outputs are stable with capacitive loads up to 500 pF. However, since the SMP04's buffer outputs are not short-circuit protected, care should be taken to avoid shorting any output to the supplies or ground.

## SIGNAL INPUT (Pins 3, 5, 11 and 12)

The signal inputs should be driven from a low impedance voltage source such as the output of an op amp. The op amp should have a high slew rate and fast settling time if the SMP04's fast acquisition time characteristics are to be maintained. As with all CMOS devices, all input voltages should be kept within range of the supply rails (V SS ≤ VIN ≤ VDD) to avoid the possibility of setting up a latch-up condition.

The internal hold capacitance is typically 60 pF and the internal switch ON resistance is 2 k Ω .

If single supply operation is desired, op amps such as the OP183 or AD820, that have input and output voltage compliances including ground, can be used to drive the inputs. Split supplies, such as ± 7.5 V, can be used with the SMP04 and the above mentioned op amps.

## APPLICATION TIPS

All unused digital inputs should be connected to logic LOW and the analog inputs connected to analog ground. For connectors or driven analog inputs that may become temporarily disconnected, a resistor to VSS or analog ground should be used with a value ranging from 0.2 M Ω to 1 M Ω .

Do not apply signals to the SMP04 with power off unless the input current's value is limited to less than 10 mA.

Track-and-holds are sensitive to layout and physical connections. For the best performance, the SMP04 should not be socketed.

## SMP04

## FREQUENCY DOMAIN PERFORMANCE

The SMP04 has been characterized in the frequency domain for those applications that require capture of dynamic signals. See Figure 16a for typical 86.1 kHz sample rate and an 8 kHz input signal. Typically, the SMP04 can sample at rates up to 85 kHz. In addition to the maximum sample rate, a minimum sample pulsewidth will also be acceptable for a given design. Our testing shows a drop in performance as the sample pulsewidth becomes less than 4 µ s.

<!-- image -->

a.

Figure 16. Spectral Response at a Sampling Frequency of 86 kHz. Photo (a) Shows a 20 kHz Carrier Frequency and Photo (b) Shows an 8 kHz Frequency.

<!-- image -->

## Optimizing Dynamic Performance of the SMP04

Various operating parameters such as input voltage amplitude, sampling pulsewidth and, as mentioned before, supply bypassing and grounding all have an effect on the signal-to-noise ratio. Table I shows the SNR versus input level for the SMP04.

Distortion of the SMP04 is reduced by increasing the supply voltage. This has the effect of increasing the positive slew rate. Table II shows data taken at 12.3 kHz sample rate and 2 kHz input frequency. Total harmonic distortion is dominated by the second and third harmonics.

Table III shows the effect of sampling pulsewidth on the SNR of the SMP04. The recommended operating pulsewidth should be a minimum of 5 µ s to achieve a good balance between acquisition time and SNR for the 1.4 V p-p signal shown. For larger swings the pulsewidth will need to be larger to account for the time required for the signal to slew the additional voltage. This could be used as a method of measuring acquisition time indirectly.

| Table I. SNR vs. V IN | Table I. SNR vs. V IN |
| - | - |
| Input Voltage | SNR |
| (V p-p) | (dB) |
| 1 | -61 |
| 2 | -53 |
| 3 | -50 |
| 4 | -47 |
| 5 | -45 |
| 6 | -44 |

Conditions: VS = ± 6 V, fS = 14.4 kHz, fIN = 1.8 kHz, tPW = 10 µ s.

Table II. SNR vs. Supply Voltage

| Supply Voltage (V) | 2nd (dB) | 3rd (dB) |
| - | - | - |
| 10 | -49 | -62 |
| 12 | -55 | -71 |
| 14 | -60 | -80 |
| 15 | -62 | <-80 |
| 16 | -63 | <-83 |
| 17 | -65 | <-85 |

Table III. SNR vs. Sample Pulsewidth

| Sample Pulsewidth ( m s) | SNR (dB) |
| - | - |
| 1 | -37 |
| 2 | -44 |
| 3 | -50 |
| 4 | -54 |
| 5 | -54.9 |
| 6 | -55 |
| 7 | -55.3 |

Conditions: VS = ± 6 V, VIN = 1.4 V p-p, fS = 14.4 kHz, fIN = 1.8 kHz.

## Sample-Mode Distortion Characteristics

Although designed as a sample-and-hold, the SMP04 may be used as a straight buffer amplifier by configuring it in a continuous sample mode. This is done by connecting the S /H control pin to a logic LOW. Its buffer bandwidth is primarily limited by the distortion content as the signal frequency increases. Figure 17 shows the distortion characteristics of the SMP04 versus frequency. It maintains less than 1% total harmonic distortion over a voiceband of 8 kHz. Output spot noise voltage measures 4 nV/ √ Hz at f = 1 kHz.

Figure 17. THD+N vs. Frequency

<!-- image -->

## Sampled Data Dynamic Performance

In continuous sampled data applications such as voice digitization or communication circuits, it is important to analyze the spectral response of a sample-and-hold. Figures 16a and 16b show the SMP04 sampling at a frequency of 86 kHz with a 1.4 V p-p pure sine wave input of 20 kHz and 8 kHz respectively. The photos include the sampling carrier frequency as well as its multiplying frequencies. In the case of the 20 kHz carrier frequency, the second harmonic measures 41 dB down from the fundamental, because the second is dominant, the signal-to-noise ratio is -40.9 dB. The 8 kHz case produces an improved S/N performance of -48 dB.

In the V.32 and V.33 modem environment, where a 1.8 kHz carrier signal frequency is applied to the SMP04, Figure 18 compares the spectral responses of the SMP04 under three

<!-- image -->

## SMP04

different sampling frequencies of 14.4 kHz, 9.6 kHz and 7.2 kHz. The signal-to-noise ratios measure 58.2 dB, 59.3 dB and 60 dB respectively.

Figure 19 depicts SMP04's spectral response operating with voice frequency of 3 kHz sampling at a 15.7 kHz rate. Under this condition, the signal-to-noise measures 53 dB.

Figure 19. SMP04 Spectral Response with an Input Carrier Frequency of 3 kHz and the Sampling Frequency of 15.7 kHz

<!-- image -->

## Sampled Data Dynamic Performance

In continuous sampled data applications such as voice digitization or communication circuits, it is important to analyze the spectral response of a sample-and-hold. Figures 16a and 16b show the SMP04 sampling at a frequency of 86 kHz with a 1.4 V p-p pure sine wave input of 20 kHz and 8 kHz respectively. The photos include the sampling carrier frequency as well as its multiplying frequencies. In the case of the 20 kHz carrier frequency, the second harmonic measures 41 dB down from the fundamental, because the second is dominant, the signal-tonoise ratio is -40.9 dB. The 8 kHz case produces an improved S/N performance of -48 dB.

In the V.32 and V.33 modem environment, where a 1.8 kHz carrier signal frequency is applied to the SMP04, Figure 18 compares the spectral responses of the SMP04 under three different sampling frequencies of 14.4 kHz, 9.6 kHz and 7.2 kHz. The signal-to-noise ratios measure 58.2 dB, 59.3 dB and 60 dB respectively.

Figure 18. SMP04 Spectral Response with a 1.8 kHz Carrier Frequency. (a) Shows the Sampling Frequency at 14.4 kHz; it Exhibits a S/N Ratio of 58.2 dB. (b) Shows a 59.3 dB S/N at a Sampling Frequency of 8.6 kHz. (c) Shows a 60 dB S/N at 7.2 kHz.

<!-- image -->

<!-- image -->

## SMP04

## APPLICATIONS

## MULTIPLEXED QUAD DAC (Figure 20)

The SMP04 can be used to demultiplex a single DAC converter's output into four separate analog outputs. The circuit is greatly simplified  by using a voltage output DAC such as the DAC8228. To minimize output voltage perturbation, 5 µ s should be allowed to settle to its final voltage before a sample signal is asserted. Each sample-and-hold amplifier must be refreshed every second or less in order to assure the droop does not exceed 10 mV or 1/2 LSB.

Figure 20. Multiplexed Quad DAC

<!-- image -->

## SMP04

Figure 21. Positive and Negative Peak Detector with Hold Control

<!-- image -->

## POSITIVE AND NEGATIVE PEAK DETECTOR WITH HOLD CONTROL (Figure 21)

In this application the top amplifier (Amplifier A) is the positive peak detector and the bottom amplifier (Amplifier B) is the negative peak detector. Operation can be analyzed as follows: Assume that the S /H switch is closed. As a positive increasing voltage is applied to VIN, D2 turns on, and D1 turns off, closing the feedback loop around Amplifier A and the SMP04, causing the output to track the input. Conversely, in the negative peak detector circuit at the bottom, D4 turns off and D3 turns on, holding the last most negative input voltage on the SMP04. This voltage is buffered to the VO(NEG) output.

As VIN falls in voltage the above conditions reverse, causing the most positive peak voltage to be held at VO(POS) output. This voltage will be held until the input has a more positive voltage than the previously held peak voltage, or a reset condition is applied.

An optional HOLD control can be used by applying a logic HIGH to the PD /H inputs. This HOLD mode further reduces leakage current through the reverse-biased diodes (D2 and D4) during peak hold.

## GAIN OF 10 SAMPLE-AND-HOLD (Figure 22)

This application places the SMP04 in a feedback loop of an amplifier. Because the SMP04 has no sign inversion and the amplifier has very high open-loop gain, the gain of the circuit is set by the ratio of the sum of the source and feedback resistances

Figure 22. Gain of 10 Sample-and-Hold Amplifier

<!-- image -->

to the source resistance. When a logic LOW is applied to the S /H control input, the loop is closed around the OP490, yielding a gain of 10 (in the example shown) amplifier. When the S /H control goes HIGH, the loop opens and the SMP04 holds the last sampled voltage. The loop remains open and the output is unaffected by the input until a logic LOW is reapplied to the S /H control. The pair of back-to-back diodes from the output of the op amp to the output of the track-and-hold prevents the op amp from saturating when the track-and-hold is in the hold mode and the loop is open.

Figure 23. Time Delta Sample-and-Difference Measurement

<!-- image -->

## SAMPLE AND DIFFERENCE AMPLIFIER (Figure 23)

This circuit uses two sample-and-holds to measure the voltage difference of a signal between two time points, t1 and t2. The sampled voltages are fed into the differential inputs of the AMP02 instrumentation amplifier. A single resistor RG sets the gain of this instrumentation amplifier. Using two channels of the SMP04 in this application has the advantage of matched sample-and-hold performance, since they are both on the same chip.

## SINGLE SUPPLY, SAMPLING, INSTRUMENTATION AMPLIFIER (Figure 24)

This application again uses two channels of the SMP04 and an instrumentation amplifier to provide a sampled difference signal. The sample-and-hold signals in this circuit are tied together to sample at the same point in time. The other two parts of the SMP04 are used as amplifiers by grounding their control lines so  they are always sampling. One section is used to drive a guard to the common-mode voltage and the other to generate a +6 V reference to serve as an offset for single supply operation.

Figure 24. +12 V Single Supply Sampling Instrumentation Amplifier with Guard Drive

<!-- image -->

<!-- image -->

Figure 25. DAC Deglitcher

<!-- image -->

b.

Figure 26. (a) Shows the Logic Timing of the Deglitcher. The Top Two Traces Are the Two Least Significant Bits, DB0 and DB1, Respectively. These Are Used to Generate the WR and S /H Signals Which Are Shown in the Bottom Two Traces. (b) Shows the Typical Glitch Amplitude of a DAC (Top Trace) and the Deglitched Output of the AMP04 (Bottom Trace).

## D/A CONVERTER DEGLITCHER

Most D/A converters output an appreciable amount of glitch energy during a transition from one code to another. The glitch amplitude can range from several millivolts to hundreds of millivolts. This may become unacceptable in many applications. By selectively delaying the DAC's output transition, the SMP04 can be used to smooth the output waveform. Figure 25 shows the schematic diagram of such a deglitcher circuit. Two simple logic gates (an OR and a NAND gate) provide the proper timing sequence for the DAC WR strobe and the S /H control signal to the SMP04. In this example a linear ramp signal is generated by feeding the most significant eight bits of the 10-bit binary counter to the DAC. The two least significant bits are used to produce the delayed WR strobe and the S /H control signals. Referring to Figure 26a, new data to the DAC input is set up at the S /H's falling edge, but the DAC output does not change until a WR strobe goes active. During this period, the SMP04 is in a sample mode whose output tracks the DAC output. When S /H goes HIGH, the current DAC output voltage is held by the SMP04. After 1.2 µ s settling, the WR strobe goes LOW to allow the DAC output to change. Any glitch that occurs at the DAC output is effectively blocked by the SMP04. As soon as the WR strobe goes HIGH, the digital data is latched; at the same time the S /H goes LOW, allowing the SMP04 to track to the new DAC output voltage.

Figure 26b shows the deglitching operation. The top trace shows the DAC output during a transition, while the bottom trace shows the deglitched output of the SMP04.

## SMP04

<!-- image -->

VSS

Figure 27. Simplified Schematic of One Channel

<!-- image -->

Figure 28. Burn-In Circuit

## OUTLINE DIMENSIONS

Dimensions shown in inches and (mm).

16-Lead Cerdip (Q-16)

<!-- image -->

16-Lead Plastic DIP (N-16)

<!-- image -->

16-Lead SO (R-16A)

<!-- image -->