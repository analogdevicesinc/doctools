<!-- lastmod 2018-07-02 -->
<!-- image -->

## Known Good Die

## FEATURES

Throughput: 2 MSPS INL: ±1.0 LSB (±3.8 ppm) maximum Guaranteed 18-bit no missing codes Low power

9.5 mW at 2 MSPS, 4.9 mW at 1 MSPS, 2.4 mW at 500 kSPS (VDD only) 80 µW at 10 kSPS, 16 mW at 2 MSPS (total) SNR: 100.5 dB typical at 1 kHz, VREF = 5 V; 99 dB typical at 100 kHz THD: -123 dB typical at 1 kHz, VREF = 5 V; -100 dB typical at 100 kHz Ease of use features reduce system power and complexity Input overvoltage clamp circuit Reduced nonlinear input charge kickback High-Z mode Long acquisition phase Input span compression Fast conversion time allows low SPI clock rates

SPI-programmable modes, read/write capability, status word Differential analog input range: ±VREF

0 V to VREF with VREF from 2.4 V to 5.1 V SAR architecture: no latency/pipeline delay, valid first conversion

Single 1.8 V supply operation with 1.71 V to 5.5 V logic interface First conversion accurate

Guaranteed operation: -40°C to +125°C SPI-/QSPI-/MICROWIRE-/DSP-compatible serial interface

Ability to daisy chain multiple ADCs and busy indicator

## APPLICATIONS

Automatic test equipment Machine automation Medical equipment Battery-powered equipment

Precision data acquisition systems

## GENERAL DESCRIPTION

The AD4003-KGD is a low noise, low power, high speed, 18-bit, precision successive approximation register (SAR) analog-to-digital converter (ADC). The AD4003-KGD offers a 2 MSPS throughput. The AD4003-KGD incorporates ease of use features that reduce signal chain power consumption and complexity, and enable higher channel density. The high-Z mode, coupled with a long acquisition phase, eliminates the need for a dedicated high power, high speed ADC driver. Eliminating this ADC driver broadens the range of low power, precision amplifiers that can drive this ADC directly, while still achieving optimum performance. The input span compression feature enables the ADC driver amplifier and the ADC to operate off common supply rails without a negative supply, yet preserves the full ADC code range. The low serial peripheral interface (SPI) clock rate requirement reduces the digital input/ output power consumption, broadens processor options, and simplifies the task of sending data across digital isolation.

Operating from a 1.8 V supply, the AD4003-KGD has a ±VREF fully differential input range, with VREF ranging from 2.4 V to 5.1 V , and consumes 16 mW at 2 MSPS with a minimum SCK rate of 75 MHz in turbo mode. The AD4003-KGD achieves ±1.0 LSB integral nonlinearty (INL) error maximum and guarantees no missing codes at 18 bits with 100.5 dB typical signal-to-noise ratio (SNR) for 1 kHz inputs. The reference voltage is applied externally and can be set independently of the supply voltage.

The SPI-compatible, serial interface features seven modes, including the ability, using the SDI input, to daisy-chain several ADCs on a single 3-wire bus and provides an optional busy indicator. The AD4003-KGD uses a simple SPI interface for writing to the configuration register and receiving conversion results. The SPI interface uses a separate supply, VIO, set to the host logic level. By using the VIO supply, the AD4003-KGD is compatible with 1.8 V , 2.5 V , 3 V , and 5 V logic.

Additional application and technical information can be found in the AD4003/AD4007/AD4011 data sheet. Known Good Die (KGD): these die are fully guaranteed to data sheet specifications.

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

## [Document Feedback](https://form.analog.com/Form_Pages/feedback/documentfeedback.aspx?doc=AD4003-KGD.pdf&product=AD4003-KGD&rev=0)

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However ,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

## 18-Bit, 2 MSPS

## Precision, Differential SAR ADC

[AD4003-KGD](http://www.analog.com/AD4003?doc=AD4003-KGD.pdf)

## [AD4003-KGD](http://www.analog.com/AD4003?doc=AD4003-KGD.pdf)

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Timing Specifications .................................................................. 5 |

## REVISION HISTORY

6/2018-Revision 0: Initial Version

## Known Good Die

| Absolute Maximum Ratings ............................................................7 |
| - |
| ESD Caution...................................................................................7 |
| Pin Configuration and Function Description ...............................8 |
| Outline Dimensions..........................................................................9 |
| Die Specifications and Assembly Recommendations ..............9 |
| Ordering Guide .............................................................................9 |

## SPECIFICATIONS

VDD = 1.71 V to 1.89 V; VIO = 1.71 V to 5.5 V; VREF = 5 V; all specifications TMIN to TMAX, high-Z mode disabled, span compression disabled, turbo mode enabled, and sampling frequency (fS) = 2 MSPS, unless otherwise noted.

Table 1.

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| RESOLUTION |  | 18 |  |  | Bits |
| ANALOG INPUT |  |  |  |  |  |
| Voltage Range | IN+ voltage (V IN+ ) - IN- voltage (V IN- ) | -V REF -V REF × |  | +V REF | V |
|  | Span compression enabled | 0.8 |  | +V REF × 0.8 | V |
| Operating Input Voltage | V IN+ , V IN- toGND | -0.1 |  | V REF + 0.1 | V |
|  |  |  |  | 0.9 × V REF | V |
| Common-Mode Input Range | Span compression enabled | 0.1 × V REF V REF /2 -0.125 | V REF /2 | V REF /2 +0.125 | V |
| Common-Mode Rejection Ratio (CMRR) | f IN = 500 kHz |  | 68 0.3 |  | dB nA |
| Analog Input Current | Acquisition phase, T = 25°C High-Z mode enabled, converting dc input at 2 MSPS |  | 1 |  | µA |
| THROUGHPUT |  |  |  |  |  |
| Complete Cycle |  | 500 |  |  | ns |
| Conversion Time |  | 270 | 290 | 320 | ns |
| Acquisition Phase 1 |  | 290 |  |  | ns |
| Throughput Rate 2 |  | 0 |  | 2 | MSPS |
| Transient Response 3 |  |  | 250 |  | ns |
| DC ACCURACY |  |  |  |  |  |
| No Missing Codes |  | 18 |  |  | Bits |
| Integral Nonlinearity Error |  | -1.0 | ±0.4 | +1.0 | LSB |
|  |  | -3.8 | ±1.52 | +3.8 | ppm |
| Differential Nonlinearity (DNL) Error |  | -0.75 | ±0.3 | +0.75 | LSB |
| Transition Noise |  |  | 0.8 |  | LSB |
| Zero Error |  | -7 |  | +7 | LSB |
| Zero Error Drift 4 |  | -0.21 |  | +0.21 | ppm/ |
| Gain Error |  | -26 | ±3 | +26 | LSB |
| Gain Error Drift 4 |  | -1.23 |  | +1.23 | ppm/ |
| Power Supply Sensitivity | VDD=1.8V±5% |  | 1.5 |  | LSB |
| 1/f Noise | Bandwidth = 0.1 Hz to 10 Hz |  | 6 |  | µV p-p |
| AC ACCURACY |  |  |  |  |  |
| Dynamic Range |  |  | 101 |  | dB |
| Total RMS Noise |  |  | 31.5 |  | µV rms |
| f IN = 1 kHz, -0.5 dBFS, V REF = 5 V |  |  |  |  |  |
| SNR |  | 99 | 100.5 |  | dB |
| Spurious-Free Dynamic Range (SFDR) |  |  | 122 |  | dB |
| Total Harmonic Distortion (THD) |  |  | -123 |  | dB |
| Signal-to-Noise-and-Distortion Ratio (SINAD) |  | 98.5 | 100 |  | dB |
| Oversampled Dynamic Range | Oversampling ratio (OSR) = 256, V REF = 5 V |  | 122 |  | dB |
| f IN = 1 kHz, -0.5 dBFS, V REF = 2.5 V |  |  |  |  |  |
| SNR |  | 93.5 | 94.5 |  | dB |
| SFDR |  |  | 122 |  | dB |
| THD |  |  | -119 |  | dB |
| SINAD |  | 93 | 94 |  | dB |
| f IN = 100 kHz, -0.5 dBFS, V REF = 5 V |  |  |  |  |  |
| SNR |  |  | 99 |  | dB |
| THD |  |  | -100 |  | dB |
| SINAD |  |  | 96.5 |  | dB |

## [AD4003-KGD](http://www.analog.com/AD4003?doc=AD4003-KGD.pdf)

## Known Good Die

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| f IN = 400 kHz, -0.5 dBFS, V REF = 5 V |  |  |  |  |  |
| SNR |  |  | 91.5 |  | dB |
| THD |  |  | -94 |  | dB |
| SINAD |  |  | 90 |  | dB |
| -3 dB Input Bandwidth |  |  | 10 |  | MHz |
| Aperture Delay |  |  | 1 |  | ns |
| Aperture Jitter |  |  | 1 |  | ps rms |
| REFERENCE |  |  |  |  |  |
| Voltage Range, V REF |  | 2.4 |  | 5.1 | V |
| Current | 2 MSPS |  | 1.1 |  | mA |
| INPUT OVERVOLTAGE CLAMP |  |  |  |  |  |
| IN+/IN- Current, I IN+ /I IN- | V REF = 5 V |  |  | 50 | mA |
|  | V REF = 2.5 V |  |  | 50 | mA |
| V IN+ /V IN- at Maximum I IN+ /I IN- | V REF = 5 V |  | 5.4 |  | V |
|  | V REF = 2.5 V |  | 3.1 |  | V |
| V IN+ /V IN- Clamp On/Off Threshold | V REF = 5 V | 5.25 | 5.4 |  | V |
|  | V REF = 2.5 V | 2.68 | 2.8 |  | V |
| Deactivation Time |  |  | 360 |  | ns |
| REF Current at Maximum I IN+ /I IN- | V IN+ /V IN- > V REF |  | 100 |  | µA |
| DIGITAL INPUTS |  |  |  |  |  |
| Logic Levels |  |  |  |  |  |
| Input Low Voltage, V IL | VIO > 2.7 V | -0.3 |  | +0.3 × VIO | V |
|  | VIO ≤ 2.7 V | -0.3 |  | +0.2 × VIO | V |
| Input High Voltage, V IH | VIO > 2.7 V | 0.7 × VIO |  | VIO + 0.3 | V |
|  | VIO ≤ 2.7 V | 0.8 × VIO |  | VIO + 0.3 | V |
| Input Low Current, I IL |  | -1 |  | +1 | µA |
| Input High Current, I IH |  | -1 |  | +1 | µA |
| Input Pin Capacitance |  |  | 6 |  | pF |
| DIGITAL OUTPUTS |  |  |  |  |  |
| Data Format |  | Serial | 18 bits, twos | complement |  |
| Pipeline Delay |  | Conversion results | available completed | immediately conversion |  |
| Output Low Voltage, V OL | I SINK = 500 µA | after |  | 0.4 | V |
| Output High Voltage, V OH | I SOURCE = -500 µA | VIO - 0.3 |  |  | V |
| POWER SUPPLIES |  |  |  |  |  |
| VDD |  | 1.71 | 1.8 | 1.89 | V |
| VIO |  | 1.71 |  | 5.5 | V |
| Standby Current Power Dissipation, P | VDD=1.8 V, VIO = 1.8 V, T = 25°C VDD=1.8 V, VIO = 1.8 V, V REF = 5 V |  | 1.6 |  | µA |
| DISS | 10 kSPS, high-Z mode disabled |  | 80 |  | µW |
|  | 500 kSPS, high-Z mode disabled |  | 4 | 4.7 | mW |
|  | 1 MSPS, high-Z mode disabled |  | 8 | 9.3 | mW |
|  | 2 MSPS, high-Z mode disabled |  | 16 | 18.5 | mW |
|  | 500 kSPS, high-Z mode enabled |  | 5 | 6.2 | mW |
|  | 1 MSPS, high-Z mode enabled |  | 10 | 12.3 | mW |
|  | 2 MSPS, high-Z mode enabled |  | 20 | 24.5 | mW |
| VDDOnly | 500 kSPS, high-Z mode disabled |  | 2.4 |  | mW |
|  | 1 MSPS, high-Z mode disabled |  | 4.9 |  | mW |
|  | 2 MSPS, high-Z mode disabled |  | 9.5 |  | mW |
| REF Only | 500 kSPS, high-Z mode disabled |  | 1.4 |  | mW |
|  | 1 MSPS, high-Z mode disabled |  | 2.8 |  | mW |
|  | 2 MSPS, high-Z mode disabled |  | 5.5 |  | mW |
| VIO Only | 500 kSPS, high-Z mode disabled 1 MSPS, high-Z mode disabled |  | 0.1 0.4 |  | mW mW |
|  | 2 MSPS, high-Z mode disabled |  | 1.0 |  |  |
|  |  |  |  |  | mW |

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| Energy per Conversion |  |  | 8 |  | nJ/ sample |
| TEMPERATURE RANGE Specified Performance | T MIN to T MAX | -40 |  | +125 | °C |

## TIMING SPECIFICATIONS

VDD = 1.71 V to 1.89 V; VIO = 1.71 V to 5.5 V; VREF = 5 V; all specifications TMIN to TMAX, high-Z mode disabled, span compression disabled, turbo mode enabled, and sampling frequency fS = 2 MSPS.

Table 2. Digital Interface Timing

| Parameter | Symbol | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| CONVERSIONTIME-CNV RISING EDGETO DATA AVAILABLE | t CONV | 270 | 290 | 320 | ns |
| ACQUISITION PHASE 1 | t ACQ | 290 |  |  | ns |
| TIME BETWEEN CONVERSIONS | t CYC | 500 |  |  | ns |
| CNV PULSEWIDTH (CS MODE) 2 | t CNVH | 10 |  |  | ns |
| SCK PERIOD (CS MODE) 3 VIO > 2.7V VIO > 1.7V | t SCK | 9.8 12.3 |  |  | ns ns |
| SCK PERIOD (DAISY-CHAIN MODE) 4 VIO > 2.7V VIO > 1.7V | t SCK | 20 25 |  |  | ns ns |
| SCK LOWTIME | t SCKL | 3 |  |  | ns |
| SCK HIGHTIME | t SCKH | 3 |  |  | ns |
| SCK FALLING EDGETO DATA REMAINSVALID DELAY | t HSDO | 1.5 |  |  | ns |
| SCK FALLING EDGETO DATAVALID DELAY VIO > 2.7V VIO > 1.7V | t DSDO |  |  | 7.5 10.5 | ns ns |
| CNV OR SDI LOWTOSDOD17MOSTSIGNIFICANT BIT (MSB) VALID DELAY (CS MODE) VIO > 2.7V VIO > 1.7V | t EN |  |  | 10 13 | ns ns |
| CNV RISING EDGETO FIRST SCK RISING EDGE DELAY | t QUIET1 | 190 |  |  | ns |
| LAST SCK FALLING EDGETO CNV RISING EDGE DELAY 5 | t QUIET2 | 60 |  |  | ns |
| CNV OR SDI HIGH OR LAST SCK FALLING EDGETO SDO HIGH IMPEDANCE (CS MODE) SDI VALID SETUPTIME FROM CNV RISING EDGE | t DIS t SSDICNV | 2 |  | 20 | ns ns |
| SDI VALID HOLDTIME FROM CNV RISING EDGE (CS MODE) | t HSDICNV | 2 |  |  | ns |
| SCKVALID HOLDTIME FROMCNV RISING EDGE (DAISY-CHAIN MODE) | t HSCKCNV |  |  |  | ns |
| SDI VALID SETUPTIME FROM SCK RISING EDGE (DAISY-CHAIN MODE) |  | 12 |  |  |  |
|  | t SSDISCK | 2 |  |  | ns |
| SDI VALID HOLDTIME FROM SCK RISING EDGE (DAISY-CHAIN MODE) | t HSDISCK | 2 |  |  |  |
|  |  |  |  |  | ns |

Table 3. Register Read/Write Timing

| Parameter | Symbol | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| READ/WRITE OPERATION |  |  |  |  |  |
| CNV Pulse Width 1 | t CNVH | 10 |  |  | ns |
| SCK Period | t SCK |  |  |  |  |
| VIO > 2.7V |  | 9.8 |  |  | ns |
| VIO > 1.7V |  | 12.3 |  |  | ns |
| SCK LowTime | t SCKL | 3 |  |  | ns |
| SCK High Time | t SCKH | 3 |  |  | ns |
| READ OPERATION |  |  |  |  |  |
| CNV Low to SDO D17 MSBValid Delay | t EN |  |  |  |  |
| VIO > 2.7V |  |  |  | 10 | ns |
| VIO > 1.7V |  |  |  | 13 | ns |
| SCK Falling Edge to Data Remains Valid | t HSDO | 1.5 |  |  | ns |
| SCK Falling Edge to Data Valid Delay | t DSDO |  |  |  |  |
| VIO > 2.7V |  |  |  | 7.5 | ns |
| VIO > 1.7V |  |  |  | 10.5 | ns |
| CNV Rising Edge to SDO High Impedance | t DIS |  |  | 20 | ns |
| CNV RISING EDGETO FIRST SCK RISING EDGE DELAY | t QUIET1 | 190 |  |  | ns |
| WRITE OPERATION |  |  |  |  |  |
| SDI Valid Setup Time from SCK Rising Edge | t SSDISCK | 2 |  |  | ns |
| SDI Valid Hold Time from SCK Rising Edge | t HSDISCK | 2 |  |  | ns |
| CNV Rising Edge to SCK Edge HoldTime | t HCNVSCK | 0 |  |  | ns |
| CNV Falling Edge to SCK Active Edge Setup Time | t SCNVSCK | 6 |  |  | ns |

<!-- image -->

Figure 2. Voltage Levels for Timing

Table 4. Achievable Throughput for Different Modes of Operation

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| THROUGHPUT, CS MODE |  |  |  |  |  |
| 3-Wire and 4-Wire Turbo Mode | f SCK = 100 MHz, VIO ≥ 2.7V |  |  | 2 | MSPS |
|  | f SCK = 80 MHz, VIO < 2.7V |  |  | 2 | MSPS |
| 3-Wire and 4-Wire Turbo Mode | f SCK = 100 MHz, VIO ≥ 2.7V f SCK = 80 MHz, VIO < 2.7V |  |  | 2 1.78 | MSPS MSPS |
| 3-Wire and 4-Wire Mode | f SCK = 100 MHz, VIO ≥ 2.7V f = 80 MHz, VIO < 2.7V |  |  | 1.75 | MSPS |
| 3-Wire and 4-Wire Mode and Six Status Bits | SCK f SCK = 100 MHz, VIO ≥ 2.7V |  |  | 1.62 | MSPS |
|  |  |  |  | 1.59 | MSPS |
|  | f SCK = 80 MHz, VIO < 2.7V |  |  | 1.44 | MSPS |

## ABSOLUTE MAXIMUM RATINGS

Note that the input overvoltage clamp cannot sustain the overvoltage condition for an indefinite amount of time.

## Table 5.

| Parameter | Rating |
| - | - |
| Analog Inputs IN+, IN- toGND | -0.3V toV REF + 0.4V or ± 130mA 1 |
| Supply Voltage REF, VIO toGND | -0.3V to +6.0V |
| VDD toGND | -0.3V to +2.1V |
| VDD to VIO | -6V to +2.4V |
| Digital Inputs toGND | -0.3V to VIO + 0.3V |
| Digital Outputs toGND | -0.3V to VIO + 0.3V |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature | -40°C to +125°C |
| Junction Temperature | 150°C |
| Electrostatic Discharge (ESD) Ratings Human Body Model (HBM) | 4 kV |
| Machine Model | 200V |
| Field Induced Charged Device Model | 1.25 kV |

1 Current condition tested over a 10 ms time interval.

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTION

<!-- image -->

Figure 3. Pad Configuration

| Pad No. | X-Axis (µm) | Y-Axis (µm) | Mnemonic | Description |
| - | - | - | - | - |
| 1 | -747.675 | +996.855 | REF | Reference Input Voltage. The VREF range is 2.4V to 5.1 V. This pin is referred to the GNDpin and must be decoupled closely to the GNDpin with a 10 μF X7R ceramic capacitor. |
| 2 | -747.675 | +823.805 | REF | Reference Input Voltage. The VREF range is 2.4V to 5.1 V. This pin is referred to the GNDpin and must be decoupled closely to the GNDpin with a 10 μF X7R ceramic capacitor. |
| 3 | -750 | +607.545 | VDD | 1.8V Power Supply.TheVDD range is 1.71V to 1.89 V. BypassVDD to GNDwith a 0.1 μF ceramic capacitor. |
| 4 | -750 | +442.715 | VDD | 1.8V Power Supply.TheVDD range is 1.71V to 1.89 V. BypassVDD to GNDwith a 0.1 μF ceramic capacitor. |
| 5 | -744.365 | +272.19 | IN+ | Differential Positive Analog Input. |
| 6 | -744.365 | -260.63 | IN- | Differential Negative Analog Input. |
| 7 | -745.845 | -382.055 | GND | Power Supply Ground. |
| 8 | -745.845 | -546.885 | GND | Power Supply Ground. |
| 9 | -745.845 | -702.35 | GND | Power Supply Ground. |
| 10 | +747.78 | -942.43 | CNV | Convert Input. This input has multiple functions. On its leading edge, this input initiates the conversions and selects the interface mode of the device: daisy-chain mode or CS mode. In CS mode, the SDO pin is enabled when CNV is low. In daisy-chain mode, the data is read when CNV is high. |
| 11 | +747.78 | -733.54 | SDO | Serial Data Output.The conversion result is output on this pin. It is synchronized to SCK. |
| 12 | +747.78 | -345.685 | SCK | Serial Data Clock Input.When the device is selected, the conversion result is shifted out by this clock. |
| 13 | +747.78 | -132.405 | SDI | Serial Data Input. This input provides multiple features. This input selects the interface mode of the ADC as follows: daisy-chain mode is selected if SDI is low during the CNV rising edge. In daisy-chain mode, SDI is used as a data input to daisy-chain the conversion results of two or more ADCs onto a single SDO line. The digital data level on SDI is output on SDO with a delay of 18 SCK cycles. CS mode is selected if SDI is high during the CNV rising edge. In this mode, either SDI or CNV can enable the serial output signals when low. If SDI or CNV is low when the conversion is complete, the busy indicator feature is enabled. With CNV low, the device can be programmed by clocking in a 16-bit word on SDI on the rising edge of SCK. |
| 14 | +747.675 | +832.805 | VIO | Input/Output Interface Digital Power. Nominally, this pin is at the same supply as the host interface (1.8 V, 2.5 V, 3V, or 5 V). Bypass VIO to GNDwith a 0.1 μF ceramic capacitor. |
| 15 | +747.675 | +996.855 | VIO | Input/Output Interface Digital Power. Nominally, this pin is at the same supply as the host interface (1.8 V, 2.5 V, 3V, or 5 V). Bypass VIO to GNDwith a 0.1 μF ceramic capacitor. |

## Table 6. Pad Function Descriptions

## OUTLINE DIMENSIONS

Figure 4. 15-Pad Bare Die [CHIP] (C-15-1)

<!-- image -->

Dimensions shown in millimeters

## DIE SPECIFICATIONS AND ASSEMBLY RECOMMENDATIONS

Table 7. Die Specifications

| Parameter | Value | Unit |
| - | - | - |
| Chip Size | 1695 × 2205 | µm |
| Scribe Line Width | 80 × 80 | µm |
| Die Size | 1695 × 2285 | µmmaximum |
| Thickness | 410 | µm |
| Bond Pad | 70 × 70 | µmmaximum |
| Bond Pad Composition | AlCu (0.5%) | % |
| Backside | Standard assembly die attach | N/A |
| Passivation | Oxynitride | N/A |

## Table 8. Assembly Recommendations

| Assembly Component | Recommendation |
| - | - |
| Die Attach | Epoxy adhesive |
| Bonding Method | Gold ball or aluminum wedge |
| Bonding Sequence | Bond pin five first |

## ORDERING GUIDE

| Model | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| AD4003-KGD-WP | -40°C to +125°C | 15-Pad Bare Die [CHIP] | C-15-1 |

<!-- image -->