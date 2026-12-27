<!-- lastmod 2016-11-07 -->
<!-- image -->

## Enhanced Product

## FEATURES

High relative accuracy (INL): ±4 LSB maximum at 16 bits Low drift 2.5 V reference: 4 ppm/°C typical Tiny package: 3 mm × 3 mm, 16-lead LFCSP Total unadjusted error (TUE): ±0.1% of FSR maximum Offset error: ±1.5 mV maximum Gain error: ±0.1% of FSR maximum High drive capability: 15 mA, 0.5 V from supply rails User selectable gain of 1 or 2 (GAIN pin) Reset to zero scale or midscale (RSTSEL pin) 1.8 V logic compatibility 50 MHz SPI with readback or daisy chain Low glitch: 0.5 nV-sec Low power: 3.3 mW at 3 V 2.7 V to 5.5 V power supply

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications (AQEC) Temperature range: -55°C to +125°C Controlled manufacturing baseline 1 assembly/test site 1 fabrication site Enhanced product change notification Qualification data available on request

## APPLICATIONS

Optical transceivers Base-station power amplifiers Process control (PLC input/output cards) Industrial automation Data acquisition systems

## GENERAL DESCRIPTION

The AD5686R-EP, a member of the nano DAC+® family, is a low power, quad, 16-bit buffered voltage output digital-to-analog converter (DAC). The device includes a 2.5 V , 4 ppm/°C internal reference (enabled by default) and a gain select pin giving a fullscale output of 2.5 V (gain = 1) or 5 V (gain = 2). The device operates from a single 2.7 V to 5.5 V supply, is guaranteed monotonic by design, and exhibits less than 0.1% FSR gain error and 1.5 mV offset error performance. The device is available in a 3 mm × 3 mm LFCSP package.

The AD5686R-EP also incorporates a power-on reset circuit and a RSTSEL pin that ensures that the DAC outputs power up to zero scale or midscale and remains there until a valid write occurs. The device contains a per-channel power-down feature that

Rev. A Document Feedback Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However ,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

## Quad, 16-Bit nanoDAC+

## with 4 ppm/°C Reference, SPI Interface

[AD5686R-EP](http://www.analog.com/AD5686R?doc=AD5686R-EP.pdf)

<!-- image -->

reduces the current consumption of the device to 4 µA at 3 V while in power-down mode.

The AD5686R-EP employs a versatile serial peripheral interface (SPI) that operates at clock rates up to 50 MHz, and contains a VLOGIC pin that is intended for 1.8 V/3 V/5 V logic.

Additional application and technical information can be found in the AD5686R/AD5685R/AD5684R data sheet.

## PRODUCT HIGHLIGHTS

1. High Relative Accuracy (INL). ±4 LSB maximum.
2. Low Drift 2.5 V On-Chip Reference. 4 ppm/°C typical temperature coefficient. 13 ppm/°C maximum temperature coefficient.

## AD5686R-EP

| TABLE OF CONTENTS |
| - |
| Features .............................................................................................. 1 |
| Enhanced Product Features ............................................................ 1 |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Product Highlights....................................................................... 1 |
| Revision History........................................................................... 2 |
| Specifications..................................................................................... 3 |
| AC Characteristics........................................................................ 5 |
| REVISION HISTORY 11/2016-Rev. 0 to Rev.A Changed 1.8V≤V LOGIC ≤ 5.5 Vto |
| Changes to Features Section............................................................ 1 ChangestoV LOGIC Parameter, Table 1......................................................4 Changes to Output Noise Spectral Density (NSD) Parameter, Test Conditions/Comments Column, Table 2.............................. 5 6 |
| Changes to Table 3............................................................................ |
| to Table 4 and Figure 4..................................................... 8 |
| 7 |
| Changes |
| Changes to Figure 5.......................................................................... |
| Description Column, Table 6........................................................ 10 11 |
| Changes to Figure 9........................................................................ |
| Changes to Figure 15 to Figure 18................................................ 12 |
| Changes to Figure 19 to Figure 23................................................ 13 14 |
| Changes to Figure 25, Figure 26, and Figure 29......................... Changes to Figure 31 and Figure 36............................................. 16 |
| Changes to Figure 37...................................................................... 16 |

7/2015-Revision 0: Initial Version

| Timing Characteristics .................................................................6 |
| - |
| Daisy-Chain and Readback Timing Characteristics ................7 |
| Absolute Maximum Ratings ............................................................9 |
| ESD Caution...................................................................................9 |
| Pin Configuration and Function Descriptions........................... 10 |
| Typical Performance Characteristics ........................................... 11 |
| Outline Dimensions....................................................................... 17 |
| Ordering Guide .......................................................................... 17 |

## SPECIFICATIONS

VDD = 2.7 V to 5.5 V, 1.62 V ≤ VLOGIC ≤ 5.5 V , all specifications TMIN to TMAX, unless otherwise noted. RL = 2 kΩ; CL = 200 pF.

Table 1.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| STATIC PERFORMANCE 1 |  |  |  |  |  |
| Resolution | 16 |  |  | Bits |  |
| Relative Accuracy |  | ±1 | ±4 | LSB | Gain = 2 |
|  |  | ±1 | ±5 | LSB | Gain = 1 |
| Differential Nonlinearity (DNL) |  |  | ±1 | LSB | Guaranteed monotonic by design |
| Zero-Code Error |  | 0.4 | 1.5 | mV | All zeros loaded to DAC register |
| Offset Error |  | +0.1 | ±1.5 | mV |  |
| Full-Scale Error |  | +0.01 | ±0.1 | %of FSR | All ones loaded to DAC register |
| Gain Error |  | ±0.02 | ±0.1 | %of FSR | Gain = 2 |
|  |  | ±0.02 | ±0.15 | %of FSR | Gain = 1 |
| Total Unadjusted Error |  | ±0.01 | ±0.1 | %of FSR | External reference; gain = 2 |
|  |  |  | ±0.2 | %of FSR | Internal reference; gain = 1 |
| Offset Error Drift 2 |  | ±1 |  | µV/°C |  |
| GainTemperature Coefficient (TC) 2 |  | ±1 |  | ppm | Of FSR/°C |
| DC Power Supply Rejection Ratio 2 DC Crosstalk 2 |  | 0.15 |  | mV/V | DACcode=midscale;V DD =5V±10% |
|  |  | ±2 |  | µV | Due to single channel, full-scale output change |
|  |  | ±3 |  | µV/mA | Due to load current change |
|  |  | ±2 |  | µV | Due topowering down(perchannel) |
| OUTPUT CHARACTERISTICS 2 |  |  |  |  |  |
| Output Voltage Range | 0 |  | V REF | V | Gain = 1 |
|  | 0 |  | 2×V REF | V | Gain = 2, see Figure 27 |
| Capacitive Load Stability |  | 2 |  | nF | R L =∞ |
|  |  | 10 |  | nF | R L = 1 kΩ |
| Resistive Load 3 | 1 |  |  | kΩ |  |
| Load Regulation |  | 80 |  | µV/mA | 5V±10%,DACcode=midscale;-30mA≤I OUT ≤30mA |
|  |  | 80 |  | µV/mA | 3V±10%,DACcode=midscale;-20mA≤I OUT ≤20mA |
| Short-Circuit Current 4 |  | 40 |  | mA |  |
| Load Impedance at Rails 5 |  | 25 |  | Ω | See Figure 27 |
| Power-Up Time |  | 2.5 |  | µs | Coming out of power-down mode;V DD = 5V |
| REFERENCE OUTPUT |  |  |  |  |  |
| Output Voltage 6 | 2.4975 |  | 2.5025 | V | At ambient |
| Reference TC 7, 8 |  | 4 | 13 | ppm/°C |  |
| Output Impedance 2 |  | 0.04 |  | Ω |  |
| Output Voltage Noise 2 |  | 12 |  | µV p-p | 0.1 Hz to 10 Hz |
| Output Voltage Noise Density 2 |  | 240 |  | nV/√Hz | At ambient; f = 10 kHz, C L = 10 nF |
| Load Regulation Sourcing 2 |  | 20 |  | µV/mA | At ambient |
| Load Regulation Sinking 2 |  | 40 |  | µV/mA | At ambient |
| Output Current Load Capability 2 |  | ±5 |  | mA | V DD ≥ 3V |
| Line Regulation 2 |  | 100 |  | µV/V | At ambient |
| Thermal Hysteresis 2 |  | 125 |  | ppm | First cycle |
|  |  | 25 |  | ppm | Additional cycles |
| LOGIC INPUTS 2 |  |  |  |  |  |
| Input Current |  |  | ±2 | µA | Per pin |
| Input Voltage |  |  |  |  |  |
| Low (V INL ) |  |  | 0.3×V |  |  |
| High (V ) |  |  | LOGIC | V |  |
| INH Pin Capacitance | 0.7×V LOGIC | 2 |  | V pF |  |

## AD5686R-EP

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| LOGIC OUTPUTS (SDO) 2 |  |  |  |  |  |
| Output Voltage |  |  |  |  |  |
| Low (V OL ) |  |  | 0.4 | V | I SINK = 200 μA |
| High (V OH ) | V LOGIC - 0.4 |  |  | V | I SOURCE = 200 μA |
| Floating State Output |  | 4 |  | pF |  |
| POWER REQUIREMENTS |  |  |  |  |  |
| V LOGIC | 1.62 |  | 5.5 | V |  |
| I LOGIC |  |  | 3 | µA |  |
| V DD | 2.7 |  | 5.5 | V | Gain = 1 |
| V DD | V REF + 1.5 |  | 5.5 | V | Gain = 2 |
| I DD |  |  |  |  | V IH =V DD ,V IL =GND,V DD =2.7Vto5.5V |
| Normal Mode 9 |  | 0.59 | 0.7 | mA | Internal reference off |
|  |  | 1.1 | 1.3 | mA | Internal reference on, at full scale |
| All Power-DownModes 10 |  | 1 | 4 | µA | -40°C to +85°C |
|  |  |  | 6 | µA | -55°C to +125°C |

## AC CHARACTERISTICS

VDD = 2.7 V to 5.5 V , RL = 2 kΩ to GND, CL = 200 pF to GND, 1.62 V ≤ VLOGIC ≤ 5.5 V , and all specifications TMIN to TMAX, unless otherwise noted. Guaranteed by design and characterization, not production tested.

## Table 2.

| Parameter 1 | Min | Typ | Max | Unit | Test Conditions/Comments 2 |
| - | - | - | - | - | - |
| Output Voltage Settling Time |  | 5 | 8 | µs | ¼to ¾scale settling to ±2 LSB |
| Slew Rate |  | 0.8 |  | V/µs |  |
| Digital-to-Analog Glitch Impulse |  | 0.5 |  | nV-sec | 1 LSB change around major carry |
| Digital Feedthrough |  | 0.13 |  | nV-sec |  |
| Digital Crosstalk |  | 0.1 |  | nV-sec |  |
| Analog Crosstalk |  | 0.2 |  | nV-sec |  |
| DAC-to-DAC Crosstalk |  | 0.3 |  | nV-sec |  |
| Total Harmonic Distortion (THD) 3 |  | -80 |  | dB | At ambient,bandwidth(BW)=20kHz,V DD =5V,f OUT =1kHz |
| Output Noise Spectral Density (NSD) |  | 300 |  | nV/√Hz | DAC code = midscale, 10 kHz; gain = 2, internal reference |
| Output Noise |  | 6 |  | µV p-p | 0.1 Hz to 10 Hz |
| Signal-to-Noise Ratio (SNR) |  | 90 |  | dB | At ambient, BW=20kHz,V DD = 5 V, f OUT = 1 kHz |
| Spurious Free Dynamic Range (SFDR) |  | 83 |  | dB | At ambient, BW=20kHz,V DD = 5 V, f OUT = 1 kHz |
| Signal-to-Noise-and-Distortion Ratio (SINAD) |  | 80 |  | dB | At ambient, BW=20kHz,V DD = 5 V, f OUT = 1 kHz |

## TIMING CHARACTERISTICS

All input signals are specified with tR = tF = 1 ns/V (10% to 90% of VDD) and timed from a voltage level of (VIL + VIH)/2. See Figure 2. VDD = 2.7 V to 5.5 V , 1.62 V ≤ VLOGIC ≤ 5.5 V , and VREF = 2.5 V . All specifications TMIN to TMAX, unless otherwise noted.

## Table 3

|  |  | 1.62V≤V LOGIC <2.7V | 1.62V≤V LOGIC <2.7V | 2.7V≤V LOGIC ≤5.5V | 2.7V≤V LOGIC ≤5.5V |
| - | - | - | - | - | - |
| Parameter 1 | Symbol | Min | Max | Min | Unit |
| SCLK Cycle Time | t 1 | 20 |  | 20 | ns |
| SCLK High Time | t 2 | 10 |  | 10 | ns |
| SCLK LowTime | t 3 | 10 |  | 10 | ns |
| SYNC E to SCLK Falling Edge Setup Time | t 4 | 15 |  | 10 | ns |
| Data Setup Time | t 5 | 5 |  | 5 | ns |
| Data Hold Time | t 6 | 5 |  | 5 | ns |
| SCLK Falling Edge to SYNC E Rising Edge | t 7 | 10 |  | 10 | ns |
| Minimum SYNC E HighTime | t 8 | 20 |  | 20 | ns |
| SYNC E RisingEdgetoSYNC E Rising Edge(DACRegister Update/s) | t 9 | 870 |  | 830 | ns |
| SYNC E Falling Edge to SCLK Fall Ignore | t 10 | 16 |  | 10 | ns |
| LDAC E Pulse Width Low | t 11 | 15 |  | 15 | ns |
| SYNC E Rising Edge to LDAC E Rising Edge | t 12 | 20 |  | 20 | ns |
| SYNC E Rising Edge to LDAC E Falling Edge | t 13 | 30 |  | 30 | ns |
| LDAC E Falling Edge to SYNC E Rising Edge | t 14 | 840 |  | 800 | ns |
| Minimum Pulse Width Low | t 15 | 30 |  | 30 | ns |
| Pulse Activation Time | t 16 | 30 |  | 30 | ns |
| Power-Up Time 2 |  | 4.5 |  | 4.5 | µs |

1 Guaranteed by design and characterization; not production tested.

- 2  Time to exit power-down to normal mode of AD5686R-EP operation, SYNC E rising edge to 90% of DAC midscale value, with output unloaded.

Figure 2. Serial Write Operation

<!-- image -->

## DAISY-CHAIN AND READBACK TIMING CHARACTERISTICS

All input signals are specified with tR = tF = 1 ns/V (10% to 90% of VDD) and timed from a voltage level of (VIL + VIH)/2. See Figure 4 and Figure 5. VDD = 2.7 V to 5.5 V , 1.62 V ≤ VLOGIC ≤ 5.5 V , and VREF = 2.5 V . All specifications TMIN to TMAX, unless otherwise noted.

Table 4.

|  |  | 1.62V≤V LOGIC <2.7V | 1.62V≤V LOGIC <2.7V | 2.7V≤V LOGIC ≤5.5V | 2.7V≤V LOGIC ≤5.5V |  |
| - | - | - | - | - | - | - |
| Parameter 1 | Symbol | Min | Max | Min | Max | Unit |
| SCLK Cycle Time | t 1 | 66 |  | 40 |  | ns |
| SCLK High Time | t 2 | 33 |  | 20 |  | ns |
| SCLK LowTime | t 3 | 33 |  | 20 |  | ns |
| SYNC E to SCLK Falling Edge | t 4 | 33 |  | 20 |  | ns |
| Data Setup Time | t 5 | 5 |  | 5 |  | ns |
| Data Hold Time | t 6 | 5 |  | 5 |  | ns |
| SCLK Falling Edge to SYNC E Rising Edge | t 7 | 15 |  | 10 |  | ns |
| Minimum SYNC E HighTime | t 8 | 60 |  | 30 |  | ns |
| SDO Data Valid from SCLK Rising Edge | t 9 |  | 45 |  | 30 | ns |
| SYNC E Rising Edge to SCLK Rising Edge | t 10 | 15 |  | 10 |  | ns |
| SYNC E Rising Edge to SDO Disable | t 11 | 60 |  | 60 |  | ns |

## Circuit and Timing Diagrams

<!-- image -->

12975-003

Figure 3. Load Circuit for Digital Output (SDO) Timing Specifications

<!-- image -->

Figure 4. Daisy-Chain Timing Diagram

Figure 5. Readback Timing Diagram

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 5.

| Parameter | Rating |
| - | - |
| V DD toGND | -0.3V to +7V |
| V LOGIC toGND | -0.3V to +7V |
| V OUT toGND | -0.3V toV DD + 0.3V |
| V REF toGND | -0.3V toV DD + 0.3V |
| Digital Input Voltage toGND | -0.3V toV LOGIC + 0.3V |
| Operating Temperature Range | -55°Cto+125°C |
| Storage Temperature Range | -65°Cto+150°C |
| Junction Temperature | 135°C |
| 16-Lead LFCSP, θ JA Thermal Impedance, θ JA Airflow (4-Layer Board) | 70°C/W |
| Reflow Soldering Peak Temperature, Pb Free (J-STD-020) | 260°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

12975-006

<!-- image -->

Table 6. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | V OUT A | Analog Output Voltage from DAC A. The output amplifier has rail-to-rail operation. |
| 2 | GND | Ground Reference Point for All Circuitry on the Device. |
| 3 | V DD | Power Supply Input. The AD5686R-EP can be operated from 2.7V to 5.5 V, and the supply must be decoupled with a 10 µF capacitor in parallel with a 0.1 µF capacitor to GND. |
| 4 | V OUT C | Analog Output Voltage from DAC C. The output amplifier has rail-to-rail operation. |
| 5 | V OUT D | Analog Output Voltage from DAC D.The output amplifier has rail-to-rail operation. |
| 6 | SDO | Serial Data Output. SDO can be used to daisy-chain a number of AD5686R-EP devices together, or it canbeused for readback. The serial data is transferred on the rising edge of SCLK and is valid onthefalling edgeoftheclock. |
| 7 | LDAC E | LDAC E can be operated in two modes, asynchronously and synchronously. Pulsing this pin low allows any or all DACregisters to be updated if the input registers have newdata.This allows all DACoutputs to update simultaneously. This pin can also be tied permanently low. |
| 8 | GAIN | Span Set Pin.When this pin is tied to GND, all four DAC outputs have a span from 0V to V REF . If this pin is tied to V LOGIC , all four DACs output a span of 0V to 2 × V REF . |
| 9 | V LOGIC | Digital Power Supply. Voltage ranges from 1.62V to 5.5 V. |
| 10 | SCLK | Serial Clock Input. Data is clocked into the input shift register on the falling edge of the serial clock input. Data can be transferred at rates of up to 50 MHz. |
| 11 | SYNC E | Active Low Control Input. This is the frame synchronization signal for the input data.When SYNC E goes low, data is transferred in on the falling edges of the next 24 clocks. |
| 12 | SDIN | Serial Data Input. This device has a 24-bit input shift register. Data is clocked into the register on the falling edge of the serial clock input. |
| 13 | RESET E | Asynchronous Reset Input.The RESET E input is falling edge sensitive.WhenRESET E is low, all LDAC E pulses are ignored.WhenRESET E is activated, the input register and the DACregister are updated with zero scale or midscale, depending on the state of the RSTSEL pin. If this pin is forced low at power-up, the power-on reset (POR) circuit will not initialize the device correctly until this pin is released. |
| 14 | RSTSEL | Power-On Reset Pin. Tying this pin to GNDpowers up all four DACs to zero scale. Tying this pin toV LOGIC powers up all four DACs to midscale. |
| 15 | V REF | Reference Voltage. The AD5686R-EP has a common reference pin.When using the internal reference, this is the reference output pin.When using an external reference, this is the reference input pin. The default for this pin is as a reference output. |
| 16 | V OUT B | Analog Output Voltage from DAC B. The output amplifier has rail-to-rail operation. |
| 17 | EPAD | Exposed Pad. The exposed pad must be tied to GND. |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 7. Internal Reference Voltage (VREF) vs. Temperature

<!-- image -->

Figure 8. Reference Output Temperature Drift Histogram

Figure 9. Internal Reference Noise Spectral Density (NSD) vs. Frequency

<!-- image -->

Figure 10. Internal Reference Noise, 0.1 Hz to 10 Hz

<!-- image -->

12975-113

Figure 11. VREF vs. Load Current (ILOAD)

<!-- image -->

Figure 12. VREF vs. Supply Voltage (VDD)

<!-- image -->

<!-- image -->

Figure 13. Integral Nonlinearity (INL) vs. Code

<!-- image -->

Figure 14. Differential Nonlinearity (DNL) vs. Code

<!-- image -->

Figure 15. INL Error and DNL Error vs. Temperature

<!-- image -->

Figure 16. INL Error and DNL Error vs. VREF

Figure 17. INL Error and DNL Error vs. Supply Voltage

<!-- image -->

Figure 18. Gain Error and Full-Scale Error vs. Temperature

<!-- image -->

## Enhanced Product

<!-- image -->

Figure 19. Zero-Code Error and Offset Error vs. Temperature

<!-- image -->

Figure 20. Gain Error and Full-Scale Error vs. Supply Voltage

<!-- image -->

Figure 21. Zero-Code Error and Offset Error vs. Supply Voltage

Figure 22. Total Unadjusted Error (TUE) vs. Temperature

<!-- image -->

Figure 23. Total Unadjusted Error (TUE) vs. Supply Voltage, Gain = 1

<!-- image -->

12975-133

Figure 24. Total Unadjusted Error (TUE) vs. Code

<!-- image -->

## AD5686R-EP

<!-- image -->

Figure 27. Headroom/Footroom vs. Load Current

<!-- image -->

Figure 28. Source and Sink Capability at 5 V

Figure 29. Source and Sink Capability at 3 V

<!-- image -->

Figure 30. Supply Current vs. Temperature

<!-- image -->

## Enhanced Product

<!-- image -->

Figure 31. Settling Time

<!-- image -->

Figure 32. Power-On Reset to 0 V

<!-- image -->

Figure 33. Exiting Power-Down to Midscale

<!-- image -->

Figure 34. Digital-to-Analog Glitch Impulse

Figure 35. Analog Crosstalk, Channel A

<!-- image -->

Figure 36. 0.1 Hz to 10 Hz Output Noise Plot, External Reference

<!-- image -->

<!-- image -->

Figure 37. 0.1 Hz to 10 Hz Output Noise Plot, 2.5 V Internal Reference

<!-- image -->

Figure 38. Noise Spectral Density (NSD)

<!-- image -->

Figure 39. Total Harmonic Distortion at 1 kHz

Figure 40. Settling Time for Various Capacitive Loads

<!-- image -->

Figure 41. Multiplying Bandwidth, External Reference = 2.5 V, ±0.1 V p-p, 10 kHz to 10 MHz

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

08-16-2010-E

## COMPLIANT TOJEDEC STANDARDS MO-220-WEED-6.

Figure 42. 16-Lead Lead Frame Chip Scale Package [LFCSP\_WQ]

3 mm × 3 mm Body, Very Very Thin Quad (CP-16-22)

Dimensions shown in millimeters

| Model 1 | Resolution | Temperature Range | Package Description | Package Option | Branding |
| - | - | - | - | - | - |
| AD5686RTCPZ-EP-RL7 | 16 Bits | -55°C to +125°C | 16-Lead LFCSP_WQ | CP-16-22 | DNG |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

<!-- image -->