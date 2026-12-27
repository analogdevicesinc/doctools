<!-- lastmod 2021-04-07 -->
## QUICK START GUIDE FOR DEMONSTRATION CIRCUIT 616 4MHZ, POLYPHASE HIGH EFFICIENCY SYNCHRONOUS BOOST CONVERTER

LTC3425EUH

## DESCRIPTION

Demonstration  Circuit  616  is  a  synchronous,  4-phase boost converter using the LTC3425. It is capable of operating below 1V input.  DC616A is set for 3.3V output. DC616B is set for 5V output.  On each demo board, the left  circuit  gives  higher  efficiency  and  current  rating; while the right circuit has smaller size and lower cost.

Long wires run from input sources (such as wall adaptors)  can  cause large  voltage  spikes  during initial plugin.  C5 and C15 are installed on DC616 to damp the possible voltage spikes.  They are not required for applications where  input  source  is  close  to  the regulator. Please refer to Application Note 88 for details.

The  switching  frequency  is  set  at  1MHz  per  phase, minimizing inductor and capacitor size. A single resistor at  RT  pin  sets  the  frequency.    If  desired,  the  LTC3425 can be synchronized to an external clock.

Design  files  for  this  circuit  board  are  available.  Call the LTC factory.

Table 1. DC616A Performance Summary (T A  = 25°C unless otherwise noted)

| PARAMETER | CONDITION | VALUE |
| - | - | - |
| Minimum Input Voltage (Start-Up) |  | 1V |
| Output Voltage V OUT1 (High Efficiency Circuit) | V IN = 2V to 3V, I OUT1 = 0A to 2.25A | 3.3V ±4% |
| Output Voltage V OUT2 (Low Cost Circuit) | V IN = 2V to 3V, I OUT2 = 0A to 1.8A | 3.3V ±4% |
| Maximum Output Current (High Efficiency Circuit) | V IN = 2V to 3V | 2.25A |
| Maximum Output Current (Low Cost Circuit) | V IN = 2V to 3V | 1.8A |
| Typical Output Ripple V OUT | V IN = 2.4V, I OUT = 1.8A (20MHz BW) | 28mV P-P |
| Typical Switching Frequency (each phase) |  | 1MHz |
| Efficiency (High Efficiency Circuit) | V IN = 2.4V, I OUT1 = 0.5A V IN = 2.4V, I OUT1 = 2A | 93.0% Typical 88.6% Typical |
| On/Off Control | Logic Low Voltage-Off, -40 ° C to 85 ° C | 0.25V MAX |
| On/Off Control | Logic High Voltage-On (Initial Start-Up), -40 ° C to 85 ° C | 1V MIN |
| On/Off Control | Logic High Voltage-On (V OUT >2.4V), -40 ° C to 85 ° C | 0.65V MIN |

<!-- image -->

<!-- image -->

Demo Circuit 616A = 3.3Vout@2.25A or 1.8A

<!-- image -->

Demo Circuit 616B = 5Vout@2.0A or 1.5A

<!-- image -->

## QUICK START GUIDE FOR DEMONSTRATION CIRCUIT 616

## 4MHZ, POLYPHASE HIGH EFFICIENCY SYNCHRONOUS BOOST CONVERTER

Table 2. DC616B Performance Summary (T A  = 25°C unless otherwise noted)

| PARAMETER | CONDITION | VALUE |
| - | - | - |
| Minimum Input Voltage (Start-Up) |  | 1V |
| Output Voltage V OUT1 (High Efficiency Circuit) | V IN = 2.5V to 4.5V, I OUT1 = 0A to 2A | 5V ±4% |
| Output Voltage V OUT2 (Low Cost Circuit) | V IN = 2.5V to 4.5V, I OUT2 = 0A to 1.5A | 5V ±4% |
| Maximum Output Current (High Efficiency Circuit) | V IN = 2.5V to 4.5V | 2A |
| Maximum Output Current (Low Cost Circuit) | V IN = 2.5V to 4.5V | 1.5A |
| Typical Output Ripple V OUT | V IN = 3.3V, I OUT = 1.5A (20MHz BW) | 33mV P-P |
| Typical Switching Frequency (each phase) |  | 1MHz |
| Efficiency (High Efficiency Circuit) | V IN = 3.3V, I OUT1 = 0.5A V IN = 3.3V, I OUT1 = 2A | 93.0% Typical 92.3% Typical |
| On/Off Control | Logic Low Voltage-Off, -40 ° C to 85 ° C | 0.25V MAX |
| On/Off Control | Logic High Voltage-On (Initial Start-Up), -40 ° C to 85 ° C | 1V MIN |
| On/Off Control | Logic High Voltage-On (V OUT >2.4V), -40 ° C to 85 ° C | 0.65V MIN |

## QUICK START PROCEDURE

Demonstration circuit 616 is easy to set up to evaluate the performance of the LTC3425. Refer to Figure 1 for proper measurement equipment setup and follow the procedure below:

NOTE: When measuring the input or output voltage ripple, care must be taken to avoid a long ground lead on the oscilloscope probe. Measure the input or output voltage ripple by touching the probe tip directly across the Vin or Vout and GND terminals. See Figure 2 for proper scope probe technique.

1. Place jumpers in the following positions:
2. With power off, connect the input power supply to VIN1 and GND or VIN2 and GND.
3. Turn on the power at the input.

JP1, JP5

RUN

ON JP2, JP7

JP4, JP6 DCM

JP3, JP8 AUTO ON.

NOTE: Make sure that the input voltage does not exceed 4.5V.

4. Check for the proper output voltage.
5. If there is no output, temporarily disconnect the load to make sure that the load is not set too high.

<!-- image -->

## QUICK START GUIDE FOR DEMONSTRATION CIRCUIT 616

## 4MHZ, POLYPHASE HIGH EFFICIENCY SYNCHRONOUS BOOST CONVERTER

6. Once the proper output voltage is established, adjust the load within the operating range and observe the output voltage regulation, ripple voltage, efficiency and other parameters.
7. Different operating modes can be selected according to the following table:
8. The active clamping circuits are installed on DC616B to prevent the voltages at switch nodes from exceeding the maximum  rating  (refer  to  data  sheet  'Applications  Where  VOUT  &gt;  4.3V'  section  for  details).    If  there  is any momentary short-circuit condition, please add a 10 Ω in series with Q1.

Table 3. LTC3425 Operating Modes

| OPERATING MODE | JP3, JP8 POSITION | JP4, JP6 POSITION |
| - | - | - |
| Forced Burst | BURST MODE | DCM |
| Automatic Burst (Operating Mode is Load Dependent) | AUTO ON | DCM |
| Forced Fixed Frequency with Pulse Skipping at light load | FIXED FREQ | DCM |
| Forced Fixed Frequency, Low Noise (No Pulse Skipping) | FIXED FREQ | CCM |

<!-- image -->

<!-- image -->

## 4MHZ, POLYPHASE HIGH EFFICIENCY SYNCHRONOUS BOOST CONVERTER

<!-- image -->

Figure 2. Measuring Input or Output Ripple

<!-- image -->

Figure 3. Maximum Output Current vs Input Voltage for 3.3V Output (DC616A)

<!-- image -->

<!-- image -->

Figure 4. Maximum Output Current vs Input Voltage  for 5V Output (DC616B)

<!-- image -->

Figure 5. DC616A Load Transient Response (Vin=2.4V;Channel 1: Vout1; Channel 2: Iout: load step from 0.2A to 2.25A)

<!-- image -->

<!-- image -->

Figure 6. DC616B Load Transient Response (Vin=4.2V;Channel 1: Vout1; Channel 2: Iout1: load step from 0.2A to 2A)

<!-- image -->

## QUICK START GUIDE FOR DEMONSTRATION CIRCUIT 616 4MHZ, POLYPHASE HIGH EFFICIENCY SYNCHRONOUS BOOST CONVERTER

<!-- image -->

## Vin=1V to 3V Vout=3.3V@2.25A

| Item | Qty | Ref - Des | Part Description | Manufacturer'sPartNumber |
| - | - | - | - | - |
| 1 | 2 | CB1,CSS1 | Cap.,X5R0.047uF16V20% | AVX0402YD473MAT2A |
| 2 | 1 | CIN1 | Cap.,X5R2.2uF6.3V10% | TAIYOYUDENJMK107BJ225KA-T |
| 3 | 4 | COUT1,COUT2,COUT3,COUT4 | Cap.,X5R4.7uF6.3V20% | TAIYOYUDENJMK212ABJ475MG-T |
| 4 | 1 | COUT5 | Cap,SP-CAP220uF 4V.009ohm,CasesizeD2 | PANASONICEEFSX0G221ER |
| 5 | 1 | C1 | Cap.,NPO330pF25V10% | AVX04023A331KAT2A |
| 6 | 2 | C2,C8 | Cap.,X5R0.1uF10V10% | TDKC1005X5R1A104K |
| 7 | 1 | C3 | Cap.,NPO10pF25V10% | AVX04023A100KAT2A |
| 8 | 1 | C4 | Cap.,NPO18pF25V10% | AVX04023A180KAT2A |
| 9 | 1 | C5 | Cap.,Tant.47uF10V20% | AVXTAJB476M010RNJ |
| 10 | 0 | C6,C7 (Opt) | Cap.,X5R0.47uF10V10% | TaiyoYudenLMK107BJ474KA-T |
| 11 | 0 | D1,D2,D3,D4 (Opt) | SchottkyDiode,UPS5817 | MicrosemiUPS5817 |
| 12 | 3 | JP1,JP2,JP4 | Headers,3Pins 2mmCtrs | SULLINS NRPN031PAEN-RC |
| 13 | 1 | JP3 | Headers,Commcon2802s04g2 | SULLINSNRPNO41PAEN-RC |
| 14 | 1 | J | BNCConnector | Connex112404 |
| 15 | 0 | J2 (Opt) | TestJacks，Shielded | JohnsonComponents129-0701-201 |
| 16 | 4 | L1,L2,L3,L4 | Inductor, 2.2uH | COILCRAFTXAL5030-222MEC |
| 17 | 0 | Q1 (Opt) | P-Channel, 20V | ZETEX ZXM61P02F |
| 18 | 1 | RB1 | Res.,Chip30.1K0.06W1% | VISHAYCRCW040230K1FKED |
| 19 | 1 | RILIM1 | Res.,Chip 69.8K 0.06W 1% | VISHAYCRCW040269K8FKED |
| 20 | 1 | RT1 | Res.,Chip 15K 0.06W 1% | VISHAYCRCW040215K0FKED |
| 21 | 3 | R1,R3,R6 | Res.,Chip1.0M1/16W5% | VISHAYCRCW04021M00JNED |
| 22 | 2 | R5,R2 | Res.,Chip10K0.06W5% | VISHAYCRCW040210K0JNED |
| 23 | 1 | R4 | Res., Chip1M 1/16w 1% | VISHAYCRCW04021M00FKED |
| 24 | 1 | R7 | Res.,Chip100K 0.06W5% | VISHAYCRCW0402100KJNED |
| 25 | 1 | R8 | Res.,Chip590K 0.06W1% | VISHAYCRCW0402590KFKED |
| 26 | 1 | R9 | Res.,Chip200K0.06W5% | VISHAYCRCW0402200KJNED |
| 27 | 0 | R10 (Opt) | Res.,Chip51 0.06W5% | VISHAYCRCW040251R0JNED |
|  | 4 | TP1,TP2,TP6,TP7 |  | MILL-MAX 2501-2-00-80-00-00-07-0 |
| 28 | 4 | TP4,TP5,TP8,TP9 | Turret,Testpoint Turret,Testpoint | MILL-MAX2308-2-00-80-00-00-07-0 |
| 29 30 | 1 | U1 | 1.C.,PolyphaseSwitching Reg. | LINEARTECH.CORP.LTC3425EUH#PBF |

<!-- image -->

## QUICK START GUIDE FOR DEMONSTRATION CIRCUIT 616 4MHZ, POLYPHASE HIGH EFFICIENCY SYNCHRONOUS BOOST CONVERTER

<!-- image -->

## Vin=1V to 3V Vout=3.3V@1.8A

| Item | Qty | Ref- Des | Part Description | Manufacturer'sPartNumber |
| - | - | - | - | - |
| 1 | 2 | CSS2,CB2 | Cap.,X5R0.047uF16V20% | AVX0402YD473MAT2A |
| 2 | 1 | CIN2 | Cap.,X5R2.2uF6.3V10% | aiyoYudenJMK107BJ225KA-T |
| 3 | 4 | COUT6,COUT7,COUT8,COUT9 | Cap.,X5R 4.7uF6.3V20% | TAIYOYUDENJMK212ABJ475MG-T |
| 4 | 1 | COUT10 | Cap,SP-CAP 220uF 4V.009ohm,Case size D2 | PANASONICEEFSX0G221ER |
| 5 | 2 | C17,C9 | Cap.,X5R 0.1uF 10V 10% | TDKC1005X5R1A104K |
| 6 | 1 | C10 | Cap.,NPO220pF25V10% | AVX04023A221KAT2A |
| 7 | 1 | C11 | Cap.,NPO18pF25V10% | AVX04023A180KAT2A |
| 8 | 1 | C12 | Cap.,NPO10pF25V10% | AVX04023A100KAT2A |
| 9 | 0 | C16,C14 (Opt) | Cap.,X5R 0.47uF 10V 10% | TaiyoYudenLMK107BJ474KA-T |
| 10 | 1 | C15 | Cap.,Tant.47uF10V20% | AVXTAJB476M010RNJ |
| 11 | 4 | D5,D6,D7,D8 (Opt) | SchottkyDiode，UPS5817 | MicrosemiUPS5817 |
| 12 | 3 | JP5,JP6,JP7 | Headers,3 Pins 2mm Ctrs. | SULLINS NRPN031PAEN-RC |
| 13 | 1 | JP8 | Headers,Commcon2802s04g2 | SULLINS NRPNO41PAEN-RC |
| 14 | 1 | J3 | BNC Connector | Connex112404 |
| 15 | 0 | J4 (Opt) | TestJacks,Shielded | JohnsonComponents129-0701-201 |
| 16 | 4 | L5,L6,L7,L8 | Inductor, 2.2uH | muRataLQH32CN2R2M53 |
| 17 | 0 | Q2 (Opt) | P-Channel, 20V | ZETEX ZXM61P02F |
| 18 | 1 | RB2 | Res.,Chip30.1K0.06w1% | VISHAYCRCW040230K1FKED |
| 19 | 1 | RILIM2 | Res.,Chip80.6K0.06w1% | VISHAYCRCW040269K8FKED |
| 20 |  | RT2 | Res., Chip 15K 0.06W 1% | VISHAYCRCW040215K0FKED |
| 21 | 一 | R11 | Res., Chip1M 1/16W1% | VISHAYCRCW04021M00FKED |
| 22 | 1 | R12 | Res.,Chip200K 0.06W 5% | VISHAYCRCW0402200KJNED |
| 23 | 1 | R13 | Res., Chip 590K 0.06W 1% | VISHAYCRCW0402590KFKED |
| 24 | 3 | R14,R15,R20 | Res., Chip1.0M1/16W 5% | VISHAYCRCW04021M00JNED |
| 25 | 1 | R16 | Res.,Chip100K 0.06W5% | VISHAYCRCW0402100KJNED |
| 26 | 2 | R21,R19 | Res.,Chip 10K 0.06W 5% | VISHAYCRCW040210K0JNED |
| 27 | 0 | R22 (Opt) | Res.,Chip510.06w5% | VISHAYCRCW040251R0JNED |
| 28 | 4 | TP10,TP13,TP14,TP15 | Turret, Testpoint | MILL-MAX2501-2-00-80-00-00-07-0 |
| 29 | 4 | TP11,TP12,TP16,TP17 | Turret,Testpoint | MILL-MAX 2308-2-00-80-00-00-07-0 |
| 30 | 1 | [U2 | 1.C.,Polyphase Switching Reg | LINEAR TECH.CORP.LTC3425EUH#PBF |

<!-- image -->

## QUICK START GUIDE FOR DEMONSTRATION CIRCUIT 616 4MHZ, POLYPHASE HIGH EFFICIENCY SYNCHRONOUS BOOST CONVERTER

<!-- image -->

TECHNOLOGY

## Vin=2.5V to 4.5V Vout=5V@2A

| Item | Qty | Ref-Des | PartDescription | Manufacfure'sParfNumber |
| - | - | - | - | - |
| 1 | 2 | CB1,CSS1 | Cap.,X5R0.047uF16V20% | AVX0402YD473MAT2A |
| 2 | 1 | CIN1 | Cap.,X5R2.2uF6.3V10% | TaiyoYudenJMK107BJ225KA-T |
| 3 | 4 | COUT1,COUT2,COUT3,COUT4 | Cap.,X5R 4.7uF6.3V20% | TAIYOYUDENJMK212ABJ475MG-T |
| 4 | 1 | COUT5 | Cap.,POSCAP150uF6.3V20% | PANASONIC6TPE150M |
| 5 | 1 | C1 | Cap.,NPO100pF25V10% | AVX04023A101KAT2A |
| 6 | 2 | C8,C2 | Cap.,X5R 0.1uF 10V 10% | TDKC1005X5R1A104K |
| 7 | 1 | C3 | Cap.,NPO10pF25V10% | AVX04023A100KAT2A |
| 8 | 1 | C4 | Cap.,NPO27pF25V10% | AVX04023A270KAT2A |
| 9 | 1 | C5 | Cap.,Tant.47uF10V20% | AVXTAJB476M010RNJ |
| 10 | 2 | C6,C7 | Cap.,X5R0.47uF10V10% | TAIYOYUDENLMK107BJ474KA-T |
| 11 | 4 | D1,D2,D3,D4 | SchottkyDiode，UPS5817 | MICROSEMI.UPS5817E3/TR7 |
| 12 | 3 | JP1,JP2,JP4 | Headers,3Pins2mmCtrs. | SULLINSNRPNO31PAEN-RC |
| 13 | 1 | JP3 | Headers,4Pins2mmCtrs. | SULLINSNRPNO41PAEN-RC |
| 14 | 1 |  | BNCConnector | Connex112404 |
| 15 | 0 | J2 (Opt) | TestJacks,Shielded | JohnsonComponents129-0701-201 |
| 16 | 4 | L1,L2,L3,L4 | Inductor, 2.2μH | COILCRAFTXAL5030-222MEC |
| 17 | 1 | Q1 | P-Channel, 20V | ZETEXZXM61P02FTA |
| 18 | 1 | RB1 | Res., Chip 30.1K 0.06W 1% | VISHAYCRCW040230K1FKED |
| 19 | 1 | RILIM1 | Res., Chip 69.8K 0.06W 1% | VISHAYCRCW040269K8FKED |
| 20 | 1 | RT1 | Res.,Chip 15K 0.06W 1% | VISHAYCRCW040215K0FKED |
| 21 | 3 | R1,R3,R6 | Res.,Chip 1.0M 1/16w 5% | VISHAYCRCW04021M00JNED |
| 22 | 2 | R5,R2 | Res.,Chip10K 0.06W 5% | VISHAYCRCW040210K0JNED |
| 23 | 1 | R4 | Res.,Chip1M1/16w1% | VISHAYCRCW04021M00FKED |
| 24 | 2 | R7,R9 | Res.,Chip100K0.06W5% | VISHAYCRCW0402100KJNED |
| 25 | 1 | R8 | Res.,Chip324K1/16W1% | VISHAYCRCW0402324KFKED |
| 26 | 0 | R10 (Opt) | Res., Chip51 0.06W 5% | VISHAYCRCW040251R0JNED |
| 27 | 4 | TP1,TP2,TP6,TP7 | Turret,Testpoint | MILL-MAX2501-2-00-80-00-00-07-0 |
| 28 | 4 | TP4,TP5,TP8,TP9 | Turret,Testpoint | MILL-MAX2308-2-00-80-00-00-07-0 |
| 29 | 1 | U1 | 1.C.,Polyphase Switching Reg. | LINEARTECH.CORP.LTC3425EUH#PBF |

<!-- image -->

## QUICK START GUIDE FOR DEMONSTRATION CIRCUIT 616 4MHZ, POLYPHASE HIGH EFFICIENCY SYNCHRONOUS BOOST CONVERTER

<!-- image -->

<!-- image -->

Vin=2.5V to 4.5V Vout=5V@1.5A

| Item | Qty | Ref- Des | Part Description | Manufacturer'sPartNumber |
| - | - | - | - | - |
| 1 | 2 | CSS2,CB2 | Cap.,X5R 0.047uF 16V 20% | AVX0402YD473MAT2A |
| 2 | 1 | CIN2 | Cap.,X5R2.2uF6.3V10% | aiyoYudenJMK107BJ225KA-T |
| 3 | 4 | COUT6.COUT7,COUT8,COUT9 | Cap.,X5R 4.7uF 6.3V 20% | TAIYOYUDENJMK212ABJ475MG-T |
| 4 | 1 | COUT10 | Cap,SP-CAP 220uF 4V.009 ohm,Case size D2 | PANASONICEEFSX0G221ER |
| 5 | 2 | C17,C9 | Cap.,X5R0.1uF10V10% | TDKC1005X5R1A104K |
| 6 | 1 | C10 | Cap.,NPO220pF25V10% | AVX 04023A221KAT2A |
| 7 | 1 | C11 | Cap.,NPO18pF 25V 10% | AVX04023A180KAT2A |
| 8 | 1 | C12 | Cap.,NPO10pF 25V 10% | AVX04023A100KAT2A |
| 9 | 0 | C16,C14 (Opt) | Cap.,X5R0.47uF10V10% | TaiyoYudenLMK107BJ474KA-T |
| 10 | 1 | C15 | Cap.,Tant.47uF10V20% | AVXTAJB476M010RNJ |
| 11 | 4 | D5,D6,D7,D8 (Opt) | SchottkyDiode，UPS5817 | MicrosemiUPS5817 |
| 12 | 3 | JP5,JP6,JP7 | Headers,3Pins 2mm Ctrs. | SULLINS NRPN031PAEN-RC |
| 13 | 1 | JP8 | Headers,Commcon2802s04g2 | SULLINSNRPNO41PAEN-RC |
| 14 | 1 | J3 | BNC Connector | Connex112404 |
| 15 | 0 | J4 (Opt) | TestJacks,Shielded | JohnsonComponents129-0701-201 |
| 16 | 4 | L5,L6,L7,L8 | Inductor, 2.2uH | muRataLQH32CN2R2M53 |
| 17 | 0 | Q2 (Opt) | P-Channel, 20V | ZETEX ZXM61P02F |
| 18 | 1 | RB2 | Res., Chip 30.1K 0.06w 1% | VISHAYCRCW040230K1FKED |
| 19 | 1 | RILIM2 | Res.,Chip 80.6K 0.06W 1% | VISHAYCRCW040269K8FKED |
| 20 | 1 | RT2 | Res.,Chip 15K 0.06w 1% | VISHAYCRCW040215K0FKED |
| 21 | 1 | R11 | Res.,Chip1M 1/16W 1% | VISHAYCRCW04021M00FKED |
| 22 | 1 | R12 | Res.,Chip200K 0.06W5% | VISHAYCRCW0402200KJNED |
| 23 | 1 | R13 | Res., Chip 590K 0.06W 1% | VISHAYCRCW0402590KFKED |
| 24 | 3 | R14,R15,R20 | Res.,Chip 1.0M 1/16W5% | VISHAYCRCW04021M00JNED |
| 25 | 1 | R16 | Res.,Chip100K 0.06W5% | VISHAYCRCW0402100KJNED |
| 26 | 2 | R21,R19 | Res.,Chip10K 0.06W5% | VISHAYCRCW040210K0JNED |
| 27 | 0 | R22 (Opt) | Res.,Chip510.06w5% | VISHAYCRCW040251R0JNED |
|  | 4 | TP10,TP13,TP14,TP15 | Turret,Testpoint | MILL-MAX2501-2-00-80-00-00-07-0 |
| 28 | 4 | TP11,TP12,TP16,TP17 |  | MILL-MAX2308-2-00-80-00-00-07-0 |
| 29 30 | 1 | U2 | Turret,Testpoint 1.C., Polyphase Switching Reg. | LINEARTECH.CORP.LTC3425EUH#PBF |

<!-- image -->