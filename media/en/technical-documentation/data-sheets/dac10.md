<!-- lastmod 2016-04-22 -->
<!-- image -->

<!-- image -->

## DAC10-SPECIFICATIONS

(@ VS = 6 15 V; I = 2 mA; 0 8 C T +70 8 C for DAC10F and G, unless otherwise noted.

## ELECTRICAL CHARACTERISTICS REF ≤ A ≤ Output characteristics apply to both I OUT and I OUT .)

| Parameter | Symbol | Conditions | Min | DAC10F Typ | Max | Min | DAC10G Typ | Max | Units |
| - | - | - | - | - | - | - | - | - | - |
| MONOTONICITY |  |  | 10 |  |  | 10 |  |  | Bits |
| NONLINEARITY | NL |  |  | 0.3 | 0.5 |  | 0.6 | 1 | LSB |
| DIFFERENTIAL NONLINEARITY | DNL |  |  | 0.3 | 1 |  | 0.7 |  | LSB |
| SETTLING TIME | t S | All Bits Switched ON or OFF Settle to 0.05% of FS (See Note) |  | 85 | 135 |  | 85 | 150 | ns |
| OUTPUT CAPACITANCE | C O |  |  | 18 |  |  | 18 |  | pF |
| PROPAGATION DELAY | t PLH t PHL | All Bits Switched R L = 5 k Ω R L = 0 k Ω |  | 50 50 |  |  | 50 50 |  | ns ns |
| OUTPUT VOLTAGE COMPLIANCE | V OC | Full-Scale Current Change <1 LSB |  | -5.5 +10 |  |  | -5.5 +10 |  | V V |
| GAIN TEMPCO | TCI FS | (See Note) |  | ± 10 | ± 25 |  | ± 10 | ± 50 | ppm/ ° C |
| FULL-SCALE SYMMETRY | I FSS | I FR -I FR |  | 0.1 | 4 |  | 0.1 | 4 | µ A |
| ZERO-SCALE CURRENT | I ZS |  |  | 0.01 | 0.5 |  | 0.01 | 0.5 | µ A |
| FULL-SCALE CURRENT | I FR | (See Note) | 3.960 | 3.996 | 4.032 | 3.920 | 3.996 | 4.072 | mA |
| REFERENCE INPUT SLEW RATE | DI/dt |  |  | 6 |  |  | 6 |  | mA/ µ s |
| REFERENCE BIAS CURRENT | I B |  |  | -1 | -3 |  | -1 | -3 | µ A |
| POWER SUPPLY SENSITIVITY | PPS/ FS + PPS/ FS - | 4.5 V ≤ V+ ≤ -18 V -18 V ≤ V- ≤ -10 V |  | 0.001 0.0012 | 0.01 0.01 |  | 0.001 0.0012 | 0.01 0.01 | % ∆ I FS /% ∆ V % ∆ I FS /% ∆ V |
| POWER SUPPLY CURRENT | I+ I- I+ I- | V S = ± 15 V; I REF = 2 mA V S = +5 V; -7.5 V; I REF = 1 mA |  | 2.3 -9 1.8 -5.9 | 4 -15 4 -9 |  | 2.3 -9 1.8 -5.9 | 4 -15 4 -9 | mA mA mA mA |
| POWER DISSIPATION | P D P D | V S = ± 15 V; I REF = 2 mA V S = +5 V; -7.5 V; I REF = 1 mA |  | 231 85 | 285 88 |  | 231 85 | 285 88 | mW mW |
| LOGIC INPUT LEVELS | V IL V IH | V LC = 0 V LC = 0 | 2 |  | 0.8 | 2 |  | 0.8 | V V |
| LOGIC INPUT CURRENTS | I IL I IH | V LC = 0; V IN = 0.8 V V IN = 2.0 V | -10 | -5 0.001 | 10 | -10 | -5 0.001 | 10 | µ A µ A |

## ELECTRICAL CHARACTERISTICS (@ VS = 6 15 V; I REF = 2 mA; T A = +25 8 C, unless otherwise noted. Output characteristics apply to both I OUT and I OUT .)

|  |  | Conditions | DAC10F | DAC10F | DAC10F | DAC10G | DAC10G | DAC10G | Units |
| - | - | - | - | - | - | - | - | - | - |
| Parameter | Symbol |  | Min | Typ | Max | Min | Typ | Max |  |
| MONOTONICITY |  |  | 10 |  |  | 10 |  |  | Bits |
| NONLINEARITY | NL |  |  | 0.3 | 0.5 |  | 0.6 | 1 | LSB |
| DIFFERENTIAL NONLINEARITY | DNL |  |  | 0.3 | 1 |  | 0.7 |  | LSB |
| OUTPUT VOLTAGE COMPLIANCE | V OC | Full-Scale Current Change, <1 LSB | -5 | -6/+18 | +10 | -5 | -6/+15 | +10 | V |
| FULL-SCALE CURRENT | I FS | V REF = 10.000 V, R14 = R15 = 5.000 k Ω | 3.978 | 3.996 | 4.014 | 3.956 | 3.996 | 4.036 | mA |
| FULL-SCALE SYMMETRY | I FSS | I FR -I FR |  | 0.1 | 4 |  | 0.1 | 0.4 | µ A |
| ZERO-SCALE CURRENT | I ZS |  |  | 0.01 | 0.5 |  | 0.01 | 0.5 | µ A |

NOTE: Guaranteed by design.

<!-- image -->

## WAFER TEST LIMITS (@ VS = 6 15 V, I REF = 2 mA, TA = +25 8 C, unless otherwise noted. Output characteristics refer to both I OUT and I OUT ).

| Parameter | Symbol | Conditions | DAC10N Limit | Units |
| - | - | - | - | - |
| RESOLUTION |  |  | 10 | Bits min |
| MONOTONICITY |  |  | 10 | Bits min |
| NONLINEARITY | NL |  | ± 0.5 | LSB max |
| OUTPUT VOLTAGE COMPLIANCE | V OC | True 1 LSB | +10 -5 | V max V min |
| OUTPUT CURRENT RANGE |  | I FS ± 3.996 mA | ± 18 | µ A max |
| ZERO-SCALE CURRENT | I ZS | All Bits OFF | 0.5 | µ A max |
| LOGIC INPUT '1' | V IH | I IN = 100 nA | 2 | V min |
| LOGIC INPUT '0' | V IL | V LC @Ground I IN = -100 µ A | 0.8 | V max |
| POSITIVE SUPPLY CURRENT | I+ | V+ = 15 V | 4 | mA max |
| NEGATIVE SUPPLY CURRENT | I- | V+ = -15 V | -15 | mA max |

NOTE: Electrical tests are performed at wafer probe to the limits shown. Due to variations in assembly methods and normal yield loss, yield after packaging is not guaranteed for standard produce dice.

## TYPICAL ELECTRICAL CHARACTERISTICS (@ VS = 6 15 V, I REF = 2 mA, unless otherwise noted. Output characteristics refer to both I OUT and I OUT ).

| Parameter | Symbol | Conditions | DAC10F Typ | Units |
| - | - | - | - | - |
| SETTLING TIME | t S | To ± 1/2 LSB When Output Is Switched from 0 to FS | 85 | ns |
| GAIN TEMPERATURE COEFFICIENT (TC) |  | V REF Tempco Excluded | ± 10 | ppm FS/ ° C |
| OUTPUT CAPACITANCE |  |  | 18 | pF |
| OUTPUT RESISTANCE |  |  | 10 | M Ω |

## DICE CHARACTERISTICS

DIE SIZE 0.091 3 0.087 inch, 7,917 sq. mils (2.311 3 2.210 mm, 5.107 sq. mm)

<!-- image -->

## DAC10

## ABSOLUTE MAXIMUM RATINGS 1

| Operating Temperature DAC10FX, GX, GS, GP . . . . . . . . . . . . | . . . . 0 ° C to +70 ° C |
| - | - |
| Junction Temperature (T J ) . . . . . . . . . . . . | . -65 ° C to +150 ° C |
| Storage Temperature . . . . . . . . . . . . . . . . . | . -65 ° C to +150 ° C |
| Lead Temperature (Soldering, 60 sec) . . . | . . . . . . . . +300 ° C |
| V+ Supply to V- Supply . . . . . . . . . . . . . . | . . . . . . . . . . . 36 V |
| Logic Inputs . . . . . . . . . . . . . . . . . . . . . . | V- to V- plus 36 V |
| V LC . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . V- to V+ |
| Analog Current Outputs . . . . . . . . . . . . . . | . . +18 V to -18 V |
| Reference Inputs (V 16 to V 17 ) . . . . . . . . . . | . . . . . . . V- to V+ |
| Reference Input Differential Voltage (V 16 to V 17 ) | . . . . ± 18 V |
| Reference Input Current (I 16 ) . . . . . . . . . . | . . . . . . . . 2.5 mA |

| Package Type | u JA 2 | u JC | Units |
| - | - | - | - |
| 18-Lead Hermetic DIP (X) | 48 | 15 | ° C/W |
| 18-Lead SOIC (S) | 89 | 28 | ° C/W |
| 18-Lead Plastic DIP (P) | 74 | 33 | ° C/W |

## NOTES

1 Absolute  maximum  ratings  apply  to  both  DICE  and  packaged  parts,  unless otherwise noted.

2 θ JA is specified for worst case mounting conditions, i.e., θ JA is specified for device in socket for Cerdip packages.

## ORDERING GUIDE

| Model | INL (LSB) | Temperature Range | Package Description | Package Options |
| - | - | - | - | - |
| DAC10FX | 0.5 | 0 ° C to +70 ° C | Cerdip | Q-18 |
| DAC10GX | 1 | 0 ° C to +70 ° C | Cerdip | Q-18 |
| DAC10GS | 1 | 0 ° C to +70 ° C | SOIC | R-18 |
| DAC10GP | 1 | 0 ° C to +70 ° C | Plastic DIP | N-18 |

## PIN CONNECTIONS 18-Lead Hermetic DIP 18-Lead Plastic DIP

## 18-Lead SOIC

<!-- image -->

Figure 1. True and Complementary Output Operations

<!-- image -->

Figure 4. Power Supply Current vs. V+

<!-- image -->

## BASIC CONNECTIONS

Figure 7. Basic Positive Reference Operation

<!-- image -->

## CAUTION

ESD (electrostatic discharge) sensitive device. Electrostatic charges as high as 4000 V readily accumulate on the human body and test equipment and can discharge without detection.

## Typical Performance Characteristics-DAC10

18

<!-- image -->

Figure 2. Output Current vs. Output Voltage (Output Voltage Compliance)

<!-- image -->

Figure 5. Power Supply Current vs. V-

<!-- image -->

Figure 3. Output Voltage Compliance vs. Temperature

<!-- image -->

Figure 6. Power Supply Current vs. Temperature

<!-- image -->

+V REF  MUST BE ABOVE PEAK POSITIVE SWING OF V IN

Figure 8. Accommodating Bipolar References

<!-- image -->

## DAC10

<!-- image -->

Figure 9. Basic Negative Reference Operation

<!-- image -->

Figure 10. Recommended Full-Scale Adjustment Circuit

|  | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | I O mA | I O mA | E O | E O |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| FULL RANGE | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 3.996 | 0.000 | -4.995 | -0.000 |
| HALF-SCALE +LSB | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2.004 | 1.992 | -2.505 | -2.490 |
| HALF-SCALE | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.000 | 1.996 | -2.500 | -2.495 |
| HALF-SCALE -LSB | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1.996 | 2.000 | -2.495 | -2.500 |
| HALF-SCALE +LSB | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0.004 | 3.992 | -0.005 | -4.990 |
| ZERO SCALE +LSB | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.000 | 3.996 | 0.000 | -4.995 |

<!-- image -->

Figure 11. Basic Unipolar Negative Operation

Figure 12. Basic Bipolar Output Operation

<!-- image -->

|  | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | B 1 B 2 B 3 B 4 B 5 B 6 B 7 B 8 B 9 B 10 | E O | E O |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| POSITIVE FULL RANGE | 1 | 1 | 1 | 1 | 1 | 1 |  | 1 | 1 | 1 | 1 | -4.990 | +5.000 |
| POSITIVE FULL RANGE -LSB | 1 | 1 | 1 | 1 |  | 1 | 1 | 1 | 1 | 1 | 0 | -4.980 | +4.990 |
| ZERO-SCALE +LSB | 1 | 0 | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 1 | -0.010 | +0.020 |
| ZERO-SCALE | 1 | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.000 | +0.010 |
| ZERO-SCALE -LSB | 1 | 1 |  | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | +0.010 | 0.000 |
| NEGATIVE FULL-SCALE +LSB | 0 | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | +4.990 | -4.980 |
| NEGATIVE FULL-SCALE | 0 | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +5.000 | -4.990 |

|  | B 1 B 2 B |  | 3 | B 4 | B 5 | B 6 | B 7 B 8 | B | 9 B | 10 | E O |
| - | - | - | - | - | - | - | - | - | - | - | - |
| POSITIVE FULL RANGE | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | +4.990 |
| ZERO-SCALE | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.00 |
| NEGATIVE FULL-SCALE +LSB | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | -4.990 |
| NEGATIVE FULL-SCALE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -5.000 |

Figure 13. Offset Binary Operation

<!-- image -->

<!-- image -->

Figure 14. Settling Time Measurement

<!-- image -->

Figure 15. Positive Low Impedance Output Operation

Figure 16. Negative Low Impedance Output Operation

<!-- image -->

Figure 17. Interfacing with Various Logic Families

<!-- image -->

## DAC10

## APPLICATIONS

Figure 18. Pulsed Reference Operation

<!-- image -->

## Reference Amplifier Setup

The DAC10 is a multiplying D/A converter in which the output current is the product of a digital number and the input reference current. The reference current may be fixed or may vary from nearly zero to 2 mA. The full-scale output current is a linear function of the reference current and is given by:

<!-- formula-not-decoded -->

where IREF equals current flowing into Pin 16.

In positive reference applications, an external positive reference voltage forces current through R16 into the VREF (+) terminal (Pin 16) of the reference amplifier. Alternatively, a negative reference may be applied to VREF (-) at Pin 17; reference current flows from ground through R16 into V(+) as in the positive reference case. This negative reference connection has the advantage of a very high impedance presented at Pin 17. R17 (nominally equal to R16) is used to cancel bias current errors; R17 may be eliminated with only a minor increase in error.

Bipolar references may be accommodated by offsetting VREF or Pin 17. The negative common-mode range of the reference amplifier is given by: VCM- = V- plus (IREF × 2 k Ω ) plus 2 V. The positive common-mode range is V+ less 1.8 V.

When a dc reference is used, a reference bypass capacitor is recommended. A 5 V TTL logic supply is not recommended as a reference. If a regulated power supply is used as a reference, R16 should be split into two resistors with the junction bypassed to ground with a 0.1 µ F capacitor.

For most applications, the tight relationship between IREF and I FS will eliminate the need for trimming IREF. If required, fullscale trimming may be accomplished by adjusting the value of R16, or by using a potentiometer for R16. An improved method of full-scale trimming that eliminates potentiometer TC effect is shown in the Recommended Full-Scale Adjustment circuit.

The reference amplifier must be compensated by using a capacitor from Pin 18 to V-. For fixed reference operation, a 0.01 µ F capacitor is recommended. For variable reference applications, see section entitled Reference Amplifier Compensation for Multiplying Applications.

## Multiplying Operation

The DAC10 provides excellent multiplying performance with an extremely linear relationship between IFS and IREF over a range of 4 mA to 4 µ A. Monotonic operation is maintained over a typical range of IREF from 100 µ A to 2 mA.

## Reference Amplifier Compensation for Multiplying Applications

AC reference applications will require the reference amplifier to be compensated using a capacitor from Pin 18 to V-. The value of this capacitor depends on the impedance presented to Pin 16 for R16 values of 1.0 k Ω , 2.5 k Ω and 5.0 k Ω , minimum values of CC are 15 pF, 37 pF and 75 pF. Larger values of R16 require proportionately increased values of CC for proper phase margin.

For fastest response to a pulse, low values of R16 enabling small CC values should be used. If Pin 16 is driven by a high impedance such as a transistor current source, none of the above values will suffice and the amplifier must be heavily compensated, which will decrease overall bandwidth and slew rate. For R16 = 1 k Ω and CC = 15 pF, the reference amplifier slews at 4 mA/ µ s enabling a transition from IREF = 0 to IREF = 2 mA in 500 ns.

Operation with pulse inputs to the reference amplifier may be accommodated by an alternate compensation scheme. This technique provides lowest full-scale transition times. An internal clamp allows quick recovery of the reference amplifier from a cutoff (IREF = 0) condition. Full-scale transition (0 mA to 2 mA) occurs in 120 ns when the equivalent impedance at Pin 16 is 200 Ω and CC = 0. This yields a reference slew rate of 16 mA/ µ s, which is relatively independent of RIN and VIN values.

## LOGIC INPUTS

The DAC10 design incorporates a unique logic input circuit that enables direct interface to all popular logic families and provides maximum noise immunity. This feature is made possible by the large input swing capability, 2 µ A logic input current and completely adjustable logic threshold voltage. For V- = -15 V, the logic inputs may swing between -5 and +18 V. This enables direct interface with +15 V CMOS logic, even when the DAC10 is powered from a +5 V supply. Minimum input logic swing and minimum logic threshold voltage are given by: V- plus (lREF × 2 k Ω ) plus 3 V. The logic threshold may be adjusted over a wide range by placing an appropriate voltage at the logic threshold control Pin (Pin 1, VLC). The appropriate graph shows the relationship between VLC and VTH over the temperature range, with VTH nominally 1.4 V above VLC. For TTL interface, simply ground Pin 1. When interfacing ECL, an IREF = 1 mA is recommended. For interfacing other logic families, see Figure 17. For general setup of the logic control circuit, it should be noted that Pin 1 will sink 1.1 mA typical; external circuitry should be designed to accommodate this current.

Fastest settling times are obtained when Pin 1 sees a low impedance. If Pin 1 is connected to a 1 k Ω divider, for example, it should be bypassed to ground by a 0.01 µ F capacitor.

## ANALOG OUTPUT CURRENTS

Both true and complemented output sink currents are provided where IO + IO = I FS . Current appears at the 'true' output when a '1' is applied to each logic input. As the binary count increases, the sink current at Pin 4 increases proportionally, in the fashion of a 'positive logic' D/A converter. When a '0' is applied to any input bit, that current is turned off at Pin 4 and turned on at Pin 2. A decreasing logic count increases IO as in a negative or inverted logic D/A converter. Both outputs may be used simultaneously. If one of the outputs is not required, it must still be connected to ground or to a point capable of sourcing IFS. DO NOT LEAVE AN UNUSED OUTPUT PIN OPEN.

Both outputs have an extremely wide voltage compliance enabling fast direct current-to-voltage conversion through a resistor tied to ground or other voltage source. Positive compliance is 36 V above V- and is independent of the positive supply. Negative compliance is +10 V above V-.

The dual outputs enable double the usual peak-to-peak load swing when driving loads in quasi-differential fashion. This feature is especially useful in cable driving, CRT deflection and in other balanced applications such as driving center-tapped coils and transformers.

## POWER SUPPLIES

The DAC10 operates over a wide range of power supply voltages from a total supply of 9 V to 36 V. When operating with Vsupplies of -10 V or less, I REF ≤ 1 mA is recommended. Low reference current operation decreases power consumption and increases negative compliance, reference amplifier negative common-mode range, negative logic input range and negative logic threshold range; consult the various figures for guidance. For example, operation at -9 V with IREF = 2 mA is not recommended because negative output compliance would be reduced to near zero. Operation from lower supplies is possible, however at least 8 V total must be applied to ensure turn-on of the internal bias network.

Symmetrical supplies are not required, as the DAC10 is quite insensitive to variations in supply voltage. Battery operation is feasible as no ground connection is required; however, an artificial ground may be used to ensure that logic swings, etc., remain within acceptable limits.

## TEMPERATURE PERFORMANCE

The nonlinearity and monotonicity specifications of the DAC10 are guaranteed to apply over the entire rated operating temperature range. Full-scale output current drift is tight, typically +10 ppm/ ° C, with zero-scale output current and drift essentially negligible compared to 1/2 LSB.

The temperature coefficient of the reference resistor, R14, should match and track that of the output resistor for minimum overall full-scale drift. Settling times of the DAC10 decrease approximately 10% at -55 ° C; an increase of about 15% is typical at +125 ° C.

## SETTLING TIME

The DAC10 is capable of extremely fast settling times; typically 85 ns at IREF = 2 mA. Judicious circuit design and careful board layout must be employed to obtain full performance potential during testing and application. The logic switch design enables propagation delays of only 35 ns for each of the 10 bits. Settling time to within 1/2 LSB of the LSB is therefore 35 ns, with each progressively larger bit taking successively longer. The MSB settles in 85 ns, thus determining the overall settling time of 130 ns. Settling to 8-bit accuracy requires about 60 ns to 78 ns. The output capacitance of the DAC10, including the package, is approximately 18 pF; therefore, the output RC time constant dominates settling time if RL &gt; 500 Ω .

Settling time and propagation delay are relatively insensitive to logic input amplitude and rise and fall times, due to the high gain of the logic switches. Settling time also remains essentially constant for IREF values down to 1 mA, with gradual increases for lower IREF values. The principal advantage of higher IREF values lies in the ability to attain a given output level with lower load resistors, thus reducing the output RC time constant.

Measurement of settling time requires the ability to accurately resolve ± 2 µ A; therefore, a 4 k Ω load is needed to provide adequate drive for most oscilloscopes. The settling time fixture of schematic titled 'Settling Time Measurement' uses a cascode design to permit driving a 4 k Ω load with less than 5 pF of parasitic capacitance at the measurement node. At IREF values of less than 1 mA, excessive RC damping of the output is difficult to prevent while maintaining adequate sensitivity. However, the major carry from 0111111111 to 1000000000 provides an accurate indicator of settling time. This code change does not require the normal 6.2 time constants to settle to within ± 0.2% of the final value, and thus settling times may be observed at lower values of I REF.

DAC10 switching transients or 'glitches' are very low and may be further reduced by small capacitive loads at the output with a minor sacrifice in settling time.

Fastest operation can be obtained by using short leads, minimizing output capacitance and load resistor values, and by adequate bypassing at the supply, reference and VLC terminals. Supplies do not require large electrolytic bypass capacitors as the supply current drain is independent of input logic states; 0.1 µ F capacitors at the supply pins provide full transient protection.

## OUTLINE DIMENSIONS

Dimensions shown in inches and (mm).

18-Lead Cerdip (Q-18)

<!-- image -->

BSC

18-Lead Plastic DIP (N-18)

<!-- image -->

18-Lead Wide Body SOL (R-18)

<!-- image -->

0.0091 (0.23)