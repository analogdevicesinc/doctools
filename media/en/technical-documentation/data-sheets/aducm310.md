<!-- lastmod 2017-07-31 -->
<!-- image -->

Data Sheet

## FEATURES

## Analog input/output

22-channel, 14-bit, 800 kSPS analog-to-digital converter (ADC)

10 external channels

1 on-chip die temperature monitor

6 current output digital-to-analog converter (IDAC) monitor channels

3 power monitor channels

2 buffered reference output channels

Fully differential and single-ended modes

0 V to 2.5 V analog input range

6 low noise, 12-/14-bit IDAC outputs

1× 250 mA, 1× 200 mA, 2× 100 mA, and 2× 20 mA

Semiconductor optical amplifier (SOA) IDAC pull-down

to -3.0 V for fast current sink

Eight 12-bit voltage output DACs (VDACs)

Channel 0 and Channel 1: 0 V to 3 V, 75 Ω load

Channel 2 and Channel 3: -5 V to 0 V, 500 Ω load

Channel 4 and Channel 5: 0 V to 3 V, 300 Ω load

Channel 6: 0 V to 5 V, 500 Ω load

Channel 7: 0 V to 5 V, 100 Ω load

2.5 V, on-chip voltage reference

- 2 buffered 2.5 V outputs

## Microcontroller

ARM Cortex-M3 processor, 32-bit RISC architecture

Serial wire port supports code download and debugging Clocking options

Trimmed on-chip oscillator (±3%)

80 MHz phase-locked loop (PLL)

External 16 MHz crystal option

External clock source

## Memory

2× 128 kB Flash/EE memories, 32 kB SRAM

In-circuit download, SW-DP-based debugging

Software triggered in-circuit reprogrammability

## On-chip peripherals

UART, 2× I 2 C and 2× SPI serial input/output

28-pin general-purpose input/output (GPIO) port

3 general-purpose timers

Wake-up (W/U) timer

Watchdog timer (WDT)

32-element programmable logic array (PLA)

Vectored interrupt controller

Interrupt on edge or level external pin inputs

9× external interrupts

## Power

Multiple supplies

5 V for VDAC6 and VDAC7

3.3 V for digital and analog inputs/outputs

1.8 V to 2.7 V for IDACs

-5 V supply for IDAC3 and VDAC2/VDAC3

## Package and temperature range

6 mm × 6 mm, 112-ball CSP\_BGA package

Fully specified for -40°C to +85°C ambient operation

## Tools

QuickStart™ development system

Full third party support

## APPLICATIONS

Optical modules-tunable laser modules

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

## [Document Feedback](https://form.analog.com/Form_Pages/feedback/documentfeedback.aspx?doc=ADuCM310.pdf&product=ADuCM310&rev=C)

## Precision Analog Microcontroller, Tunable

## Optical Control Microcontroller

[ADuCM310](https://www.analog.com/ADuCM310?doc=ADuCM310.pdf)

## [ADuCM310](https://www.analog.com/ADuCM310?doc=ADuCM310.pdf)

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| Applications....................................................................................... | 1 |
| Functional Block Diagram .............................................................. | 1 |
| Revision History ............................................................................... | 2 |
| General Description......................................................................... | 3 |
| Specifications..................................................................................... | 4 |
| Timing Specifications ................................................................ | 12 |
| Absolute Maximum Ratings.......................................................... | 17 |
| REVISION HISTORY |  |
| 2/2019-Rev. B to Rev.C Changes to IDAC0 and IDAC1 Parameter, Table 1 ..................... Added Allowed Power-Up Time forDV DD Supply Parameter, | 7 |
| Table 1 .............................................................................................. | 10 |
| Changes to Ordering Guide.......................................................... | 27 |
| 7/2017-Rev. Ato Rev. B |  |
| Change to Features ........................................................................... | 1 |
| Change to General Description...................................................... | 3 |
| Changes to Specifications Section and Table 1............................. Added Endnote 1, Table 1; Renumbered Sequentially .............. | 4 12 |

| Thermal Resistance.................................................................... | 17 |
| - | - |
| ESD Caution................................................................................ | 17 |
| Pin Configuration and Function Descriptions........................... | 18 |
| Typical Performance Characteristics ........................................... | 22 |
| Recommended Circuit and Component Values ........................ | 25 |
| Outline Dimensions....................................................................... | 27 |
| Ordering Guide .......................................................................... | 27 |
| 11/2015-Rev. 0 to Rev.A |  |
| Change to Features Section..............................................................1 |  |
| Changes to Specifications Section and Table 1..............................4 |  |
| Changes to Table 6 and Figure 5................................................... | 15 |
| Changes to Table 7 and Figure 6................................................... | 16 |
| Changes to Figure 7........................................................................ | 18 |
| 5/2015-Revision 0: Initial Version |  |

## GENERAL DESCRIPTION

The ADuCM310 is a multidie stack, on-chip system designed for diagnostic control of tunable laser optical module applications. The ADuCM310 features a 16-bit (14-bit accurate) multichannel successive approximation register (SAR) ADC, an ARM Cortex™-M3 processor, eight voltage DACs (VDACs), six current output DACs, and Flash/EE memory packaged in a 6 mm × 6 mm, 112-ball CSP\_BGA package.

The bottom die in the stack supports the bulk of the low voltage analog circuitry and is the largest of the three die. It contains the ADC, VDACs, main IDAC circuits, as well as other analog support circuits, such as the low drift precision 2.5 V voltage reference source.

The middle die in the stack supports the bulk of the digital circuitry, including the ARM Cortex-M3 processor, the flash and SRAM blocks, and all of the digital communication peripherals. In addition, this die provides the clock sources for the whole chip. A 16 MHz internal oscillator is the source of the internal PLL that outputs an 80 MHz system clock.

The top die, which is the smallest die, was developed on a high voltage process, and this die supports the -5 V and +5 V VDAC outputs. It also implements the SOA IDAC current sink circuit that allows the external SOA diode to pull to a -3.0 V level to implement the fast shutdown of the laser output.

Regarding the individual blocks, the ADC is capable of operating at conversion rates up to 800 kSPS. There are 10 external inputs to the ADC, which can be single ended or differential. Several internal channels are included, such as the supply monitor channels, an on-chip temperature sensor, and internal voltage reference monitors.

The VDACs are 12-bit string DACs with output buffers capable of sourcing between 10 mA and 50 mA, and these DACs are all capable of driving 10 nF capacitive loads.

The low drift current DACs have 14-bit resolution and varied full-scale output ranges from 0 mA to 20 mA to 0 mA to 250 mA on the SOA IDAC (IDAC3). The SOA IDAC also comes with a 0 mA to -80 mA current sink capability.

A precision 2.5 V on-chip reference source is available. The internal ADC, IDACs, and VDAC circuits use this on-chip reference source to ensure low drift performance for all of these peripherals The ADuCM310 also provides 2× buffered reference outputs capable of sourcing up to 1.2 mA. These outputs can be used externally to the chip.

The ADuCM310 integrates an 80 MHz ARM Cortex-M3 processor. It is a 32-bit reduced instruction set computer (RISC) machine, offering up to 100 DMIPS peak performance. The ARM Cortex-M3 processor also has a flexible 14-channel direct memory access (DMA) controller supporting serial peripheral interface (SPI), UART, and I 2 C communication peripherals. The ADuCM310 has 256 kB of nonvolatile Flash/EE memory and 32 kB of SRAM integrated on-chip.

A 16 MHz on-chip oscillator generates the 80 MHz system clock. This clock internally divides to allow the processor to operate at lower frequency, thus saving power. A low power internal 32 kHz oscillator is available and can clock the timers. The ADuCM310 includes three general-purpose timers, a wake-up timer (which can be used as a general-purpose timer), and a system watchdog timer.

A range of communication peripherals can be configured as required in a specific application. These peripherals include UART, 2 × I 2 C, 2 × SPI, GPIO ports, and pulse-width modulation (PWM).

On-chip factory firmware supports in-circuit serial download via the UART, while nonintrusive emulation and program download are supported via the serial wire debug port (SW-DP) interface. These features are supported on the EVAL-ADuCM310QSPZ development system.

The ADuCM310 operates from 2.9 V to 3.6 V and is specified over a temperature range of -40°C to +85°C.

Note that, throughout this data sheet, multifunction pins, such as P1.0/SIN/ECLKIN/PLAI[4], are referred to either by the entire pin name or by a single function of the pin, for example, P1.0, when only that function is relevant.

For additional information on the ADuCM310, see the ADuCM310 reference manual, How to Set Up and Use the ADuCM310 .

## [ADuCM310](https://www.analog.com/ADuCM310?doc=ADuCM310.pdf)

## SPECIFICATIONS

AVDD = IOVDD = DVDD = 2.9 V to 3.6 V (the input supply voltages). The difference between AVDD, IOVDD, and DVDD must be ≤0.3 V . AVNEG (the supply voltage) = -5.5 V to -4.65 V . VDACVDD (the VDAC supply voltage) = 3.07 V to 5.35 V (for VDAC6 and VDAC7), and VDACVDD must be ≥ AVDD. PVDD (the IDAC supply voltage) for the IDACs = 1.8 V to 2.7 V . AVDD ≥ PVDD + 0.4V . VREF = 2.5 V internal reference, fCORE = 80 MHz, TA = -40°C to +85°C, unless otherwise noted.

For power sequencing, connect the AGND, DGND, PGND, and IOGND pins to ground before applying power to the AVNEG or VDACVDD pins. For register and bit information, see the ADuCM310 reference manual, How to Set Up and Use the ADuCM310 .

Table 1.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| ADC CHANNEL SPECIFICATIONS |  |  |  |  | All measurements in single-ended mode, unless otherwise stated |
| ADC Power-Up Time |  | 5 |  | µs | f SAMPLE ≥500 kSPS |
| DC Accuracy |  |  |  |  |  |
| Resolution | 14 |  |  | Bits |  |
| Integral Nonlinearity |  |  |  |  |  |
| Input Buffer |  |  |  |  |  |
| Disabled |  | ±2 |  | LSB | 2.5V internal reference |
|  |  | ±1.5 1 |  | LSB | 2.5V internal reference |
| Enabled |  | ±2.5 |  | LSB |  |
| Disabled |  | ±2 |  | LSB | External reference |
|  |  | ±1.5 1 |  | LSB | External reference |
| Differential Nonlinearity | -0.99 | ±0.7 | +1.5 1 | LSB | 2.5V external reference; nomissing codes |
|  | -0.99 | ±0.7 | +2.0 | LSB | 2.5V external reference; no missing codes |
| DC Code Distribution |  | ±3 |  | LSB | ADC input voltage = 1.25V dc |
| ENDPOINT ERRORS |  |  |  |  |  |
| Offset Error (All Channels Except the Internal Channels) |  |  |  |  | ADC update rate up to 800 kSPS |
| Buffer On or Buffer Off | -0.8 | ±0.2 | +0.8 | mV | Buffer on, chop mode on and automatic zero or buffer off |
|  | -0.6 1 | ±0.2 | +0.6 1 | mV | Buffer on, chop mode on and automatic zero or buffer off |
| Offset Error Drift 2 |  |  |  |  |  |
| Buffer On or Buffer Off |  | ±3.2 |  | µV/°C | Buffer on, chop mode on and automatic zero or buffer off |
|  |  | ±2.5 1 |  | µV/°C | Buffer on, chop mode on and automatic zero or buffer off |
| Full-Scale Error |  |  |  |  | ADC update rate up to 800 kSPS |
| Buffer On or Buffer Off | -0.75 | ±0.2 | +0.75 | mV | Excluding internal channels |
|  | -0.7 1 | ±0.2 | +0.6 1 | mV | Excluding internal channels |
| Internal Channels |  | ±0.2 | +1 | %offull scale | Input buffer on; AV DD /2, IOV DD /2, PV DD voltage on PVDD_IDAC2 pin |
|  |  | ±0.2 | ±0.6 1 | %offull scale | Input buffer on; AV DD /2, IOV DD /2, PV DD voltage on PVDD_IDAC2 pin |
|  |  | 0.75 | 2 | %offull scale | Input buffer on; IDAC0 to IDAC5; measured with 1.5V on the IDAC0 to IDAC5 pins |
|  |  | 0.75 | 1.5 1 | %offull scale | Input buffer on; IDAC0 to IDAC5; measured with 1.5V on the IDAC0 to IDAC5 pins |
| Gain Error Drift 2 |  | 2 |  | µV/°C | Full-scale error drift minus offset error drift; all modes; internal reference |

## Data Sheet

<!-- image -->

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| DYNAMIC PERFORMANCE 2 |  |  |  |  | f IN = 665.283 Hz sine wave; f SAMPLE = 100 kSPS; internally unbuffered channels; the filter on the analog inputs is a 15 Ωresistor and a 2 nF capacitor |
| Signal-to-Noise Ratio (SNR) |  |  |  |  |  |
| Input Buffer |  |  |  |  |  |
| Disabled |  | 80 |  | dB | Includes distortion and noise components |
| Enabled |  | 78 |  | dB | Chop mode on |
|  |  | 74 |  | dB | Automatic zero |
| Total Harmonic Distortion (THD) |  |  |  |  |  |
| Input Buffer |  |  |  |  |  |
| Disabled |  | -86 |  | dB |  |
| Enabled |  | -86 |  | dB | Chop mode on and automatic zero |
| Peak Harmonic or Spurious Noise |  | -88 |  | dB | Buffer on and off |
| Channel-to-Channel Crosstalk |  | -95 |  | dB | Measured onadjacent channels; f IN = 25 kHz sine wave; buffer on and off |
| ANALOG INPUT |  |  |  |  |  |
| Absolute Input Voltage Range |  |  |  |  |  |
| Unbuffered Mode | AGND |  | AV DD | V | Voltage level on AINx pin |
| Buffered Mode | AGND + 0.15 |  | 2.5 | V | Voltage level on AINx pin |
| Input Voltage Ranges |  |  |  |  |  |
| Differential Mode | -V REF |  | +V REF | V | Voltage difference between AIN+ (positive input) and AIN- (negative input) |
| Common-ModeVoltage Range | 0.9 |  | 1.6 | V |  |
| Single-Ended Mode | AGND |  | V REF | V | Voltage difference between AIN+ and AIN- |
| Input Current 3 |  |  |  |  |  |
| Buffered Mode |  |  |  |  | V IN = 0.15V to 2.5V |
| AIN0, AIN1, AIN2, and AIN3 | -10 2 | ±5 | +13 2 | nA | ADC sampling rate ≤ 100 kSPS |
|  | -40 | ±15 | +60 | nA | ADC sampling rate ≤ 500 kSPS |
|  | -60 2 | ±25 | +90 2 | nA | ADC sampling rate ≤ 800 kSPS |
| Input Current Drift |  | ±20 |  | pA/°C | Input buffer on,ADCsampling rate≤ 500 kSPS |
|  |  | ±10 1 |  | pA/°C | Input buffer on,ADCsampling rate≤ 500 kSPS |
|  |  | ±34 |  | pA/°C | Input bufferon,ADCsampling rate≤ 800 kSPS |
|  |  | ±20 1 |  | pA/°C | Input bufferon,ADCsampling rate≤ 800 kSPS |
| AIN4 to AIN9 | -50 2 | ±20 | +50 2 | nA | AIN4 to AIN9 ≤ 100 kSPS |
|  | -215 2 | ±50 | +110 2 | nA | ADC sampling rate ≤ 500 kSPS |
|  | -350 2 | -90 | +90 2 | nA | ADC sampling rate ≤ 800 kSPS |
| Unbuffered Mode | -1100 2 | +750 | +1700 2 | nA | V IN = 0Vto 2.5 V, all channels, all sampling rates |
| Input Current Drift |  | ±140 1 |  | pA/°C | V IN = 1V |
|  |  | ±530 |  | pA/°C | V IN = 1V |
| Input Capacitance Input Leakage Current | -1.6 2 | 20 +1 | +3.5 2 | pF nA | During ADC acquisition, buffer on ADC off, buffer off or buffer on, AINx connected 2.5V |

## [ADuCM310](https://www.analog.com/ADuCM310?doc=ADuCM310.pdf)

## Data Sheet

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| ON-CHIP VOLTAGE REFERENCE |  |  |  |  | 0.47 µF from VREF_1.2 toAGND |
| Output Voltage |  |  |  |  |  |
| 4 |  | 2.505 |  | V |  |
| Accuracy |  |  | ±5 | mV | T A = 25°C |
| ReferenceTemperature Coefficient 2, 5 |  | 15 | 30 1 | ppm/°C |  |
|  |  | 15 | 44 | ppm/°C |  |
| Power Supply Rejection Ratio |  | 70 |  | dB |  |
| Output Impedance |  | 3 |  | Ω | For ADC_CAPP,T A = 25°C |
| InternalV REF Power-On Time 2 |  | 38 | 50 | ms | Turned on by default |
| EXTERNAL REFERENCE INPUT 2 |  |  |  |  |  |
| Input Voltage Range 2 | 1.8 |  | 2.5 | V | ADC maximum reference voltage = 2.5V |
| Switching Time |  |  |  |  |  |
| External to Internal Reference |  | 2.5 |  | ms |  |
| Internal to External Reference |  | 1 |  | ms |  |
| BUFFERED VREF OUTPUTS |  |  |  |  |  |
| (BUF_VREF2.5x PINS) |  |  |  |  |  |
| Output Voltage |  | 2.5 |  | V |  |
| Accuracy |  |  |  |  |  |
| Reference Temperature Coefficient |  |  | ±5 | mV | T A = 25°C, load = 0.4mA |
| 2 |  | 15 | 30 1 | ppm/°C | 100 nF capacitor required on both outputs |
|  |  | 15 | 50 | ppm/°C |  |
| Load Regulation Output Impedance |  | 2.5 3 |  | mV/mA Ω | T A = 25°C |
| Load Current |  |  | 1.2 | mA |  |
| Power Supply Rejection Ratio |  | 70 |  | dB |  |
| IDAC 7 |  |  |  |  |  |
| CHANNEL SPECIFICATIONS 6, |  |  |  |  |  |
| Voltage Compliance Range 2 |  |  |  |  | Output voltage compliance; minimumcompliance if IDACx set to full scale, see Figure 15 to Figure 20 |
| IDAC0, IDAC1, and IDAC2 | 0.4 | PV DD - | PV DD - | V |  |
| IDAC4 and IDAC5 | 0.4 |  | PV DD - 200mV | V |  |
|  | 0.5 |  | PV DD - 450mV |  |  |
| IDAC3 |  |  |  | V |  |
|  | -3.7 | -3.0 |  | V | At -3.5 V, maximum sink current is 80 mA; pin voltage clamped to -3.5 V, tolerance of clamping voltage is ±200mV |
| Reference Current Generator |  |  |  |  |  |
| Reference Current |  | 0.38 |  | mA | Using internal reference, 0.1%, ≤5 ppm, 3.16 kΩ external resistor |
| IDAC Reference Current Shutdown Threshold |  | 0.76 |  | mA | If the external resistor (R EXT ) value drops below 1.580 kΩ, IDAC output currents disable |
| Temperature Coefficient 2, 5 |  | 7 | 25 | ppm/°C | Using internal reference; |
| Over Heat Shutdown |  | 135 |  | °C | Junction temperature |
| Resolution |  |  |  |  |  |
| IDAC0, IDAC1, IDAC4,and IDAC5 |  | 14 |  | Bits | 11-bit MSBs and 5-bit LSBs are |
| IDAC2 |  | 14 |  | Bits | 11-bit MSBs and 5-bit LSBs are guaranteed monotonic |
| IDAC3 |  | 14 |  | Bits | 0Vto2Vcompliant range, 11-bit MSBsand 5-bit LSBs are guaranteed monotonic |
| IDAC3 | 8 |  |  | Bits | -4.5V to 0V compliant range |

## Data Sheet

<!-- image -->

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| Full-Scale Output |  |  |  |  |  |
| IDAC0 and IDAC1 |  | 100 |  | mA |  |
| IDAC4 and IDAC5 |  | 20 |  | mA |  |
| IDAC2 |  | 200 |  | mA |  |
|  |  | 250 |  | mA |  |
| IDAC3 | -90 |  |  |  | Current source Current sink |
|  | -80 1 |  |  |  | Current sink |
| Integral Nonlinearity | -3 | ±1.5 | +4 | LSB | 11-bit |
|  | -2.5 1 | ±1.5 | +4 | LSB | 11-bit |
| Noise Current |  |  |  |  | RMS noise; maximum bandwidth setting, IDACxCON[5:2] = 0000b |
| IDAC0 and IDAC1 |  | 1.5 |  | µA | Measured driving10Ω |
| IDAC4 and IDAC5 |  | 0.3 |  | µA | Measured driving 100Ω |
| IDAC2 |  | 4 |  | µA | Measured driving5Ω |
| IDAC3 |  | 5 |  | µA | Measured driving5Ω |
| Full-Scale Error |  |  |  |  |  |
| IDAC0 and IDAC1 | -2.3 1 | ±0.25 | +1 1 | % |  |
|  | -3.0 | ±0.25 | +1.3 | % |  |
| IDAC4 and IDAC 5 | -0.7 1 | ±0.25 | ±0.7 | % |  |
|  | -1 | ±0.25 | +0.7 | % |  |
| IDAC2 | -1.75 1 | ±0.25 | ±0.65 | % |  |
|  | -1.77 | ±0.25 |  | % |  |
| IDAC3 | -2 1 | ±0.25 | ±1.4 1 | % |  |
|  | -2.4 | ±0.25 | +1.6 | % |  |
| Full-Scale Error Drift vs.Temperature |  |  |  |  | Including internal reference drift and 5 ppmexternal resistor |
| IDAC4 and IDAC5 | -40 1 | -12 | +30 1 | ppm/°C |  |
|  | -58 | -12 | +58 | ppm/°C |  |
| IDAC2 and IDAC3 |  | +55 |  | ppm/°C | Full temperature range |
| IDAC2 and IDAC3 |  | +40 |  | ppm/°C | Reduced 25°C to 85°C range |
| IDAC0 and IDAC1 | -145 1 | +55 1 | +145 1 | ppm/°C |  |
|  | -205 | +90 | +205 | ppm/°C | Full temperature range |
| IDAC0 and IDAC1 | -100 | +40 | +100 | ppm/°C | Reduced 25°C to 85°C range |
| Full-Scale Error Drift vs. Time 8 |  |  |  |  | Long-term stability |
| IDAC0 |  | 200 |  | µA/ 1000 hours |  |
| IDAC1 |  | 450 |  | µA/ 1000 hours |  |
| IDAC2 |  | 500 |  | µA/ 1000 hours |  |
| IDAC3 |  | 2250 |  | µA/ 1000 hours |  |
| IDAC4 and IDAC5 |  | 40 |  | µA/ |  |
| Zero-Scale Error |  |  |  |  | Pull-down current off |
| IDAC0 and IDAC1 | -120 1 |  | +75 1 | µA | Reduced -10°C to +85°C range |
|  | -180 |  | +115 | µA |  |
| Pull-Down Current | -135 | -115 | -100 | µA |  |
| IDAC4 and IDAC5 | -25 1 |  | +15 | µA |  |
|  | -31 |  | +15 | µA |  |
| Pull-Down Current | -30 | -24 | -22 | µA |  |

## [ADuCM310](https://www.analog.com/ADuCM310?doc=ADuCM310.pdf)

## Data Sheet

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| IDAC2 and IDAC3 | -350 1 |  | +280 1 | µA |  |
|  | -460 |  | +300 | µA |  |
| Pull-Down Current for IDAC2 | -300 | -288 | -160 | µA |  |
| Zero-Scale Error Drift 2 |  |  |  |  |  |
| IDAC0 and IDAC1 | -850 1 | ±300 | +1200 1 | nA/°C |  |
|  | -1400 | ±300 | +1400 | nA/°C |  |
| IDAC4 and IDAC5 | -120 | ±50 | +205 1 | nA/°C |  |
|  | -120 | ±50 | +230 | nA/°C |  |
| IDAC2 and IDAC3 |  | ±1 |  | µA/°C |  |
| Settling Time |  |  |  |  |  |
| IDAC0, IDAC1, IDAC2, and IDAC3 |  | 1 |  | ms | To 0.1%, IDACxCON[5:2] = 0101b, ±1 mAchange in output current |
| IDAC4 and IDAC5 |  | 2 |  | ms |  |
| IDAC0, IDAC1, IDAC2, and IDAC3 |  | 250 |  | µs | To 1%, IDACxCON[5:2] = 0101b, |
| IDAC4 and IDAC5 |  | 1.2 |  | ms |  |
| IDAC0, IDAC1, IDAC2, and IDAC3 |  | 50 |  | µs | To 1%, IDACxCON[5:2] = 0000b, ±1 mAchange in output current |
| IDAC4 and IDAC5 |  | 1.1 |  | ms |  |
| IDAC3 Switching Time 2 |  |  | 1 | µs | Time to switch from current source |
| Transconductance |  |  |  |  | to current sink Analog input signal coupled on to CDAMP_IDACxpinvia1nFcapacitor; frequency range = 100 kHz to 1000 kHz; voltage is the peak to peak voltage on the CDAMP_IDACx pin of the associated IDAC; current is peak-to-peak current change |
| IDAC0 and IDAC1 |  | 7.99/100 |  |  |  |
|  |  |  |  | mA/mV |  |
| IDAC2 |  | 12.6/100 |  | mA/mV |  |
| IDAC3 |  | 18.6/100 |  | mA/mV |  |
| IDAC4 and IDAC5 |  | 1.16/100 |  | mA/mV |  |
| IDAC ShutdownTemperature |  | 125 |  | °C | Die temperature; enabled via IDACxCON[6] |
| VDAC CHANNEL SPECIFICATIONS 6, 9, 10 |  |  |  |  |  |
| DC Accuracy |  |  |  |  |  |
| Resolution | 12 |  |  | Bits |  |
| Relative Accuracy |  |  |  |  |  |
| VDAC0, VDAC1, andVDAC2 | -6.3 | ±1 | +10 | LSB |  |
| VDAC4 andVDAC5 | -7.3 | ±2 | +11 | LSB |  |
| VDAC3, VDAC6, andVDAC7 | -7 | ±2 | +8.5 | LSB |  |
| Differential Nonlinearity | -0.99 | ±0.6 | +1 | LSB | Guaranteed monotonic |
| Offset Error |  |  |  |  |  |
| Calculated |  | ±5 |  | mV | 2.5V internal reference |
| Actual |  |  |  |  |  |
| VDAC0, VDAC1, VDAC4, and |  | 4 | 7 | mV | Measured at Code 0 |
| VDAC5 VDAC6 andVDAC7 |  | 15 | 22 | mV |  |
| VDAC2 andVDAC3 | -30 | -20 | ±0.7 1 | mV %offull scale | For VDAC2, VDAC3, VDAC4, VDAC5, |
| Full-Scale Error |  |  | ±0.9 | scale | andVDAC6 For VDAC2, VDAC3, VDAC4, VDAC5, andVDAC6 |
| 2 |  |  |  | %offull |  |
| VDAC0, VDAC1, andVDAC7 |  |  | ±0.7 1 | % | With 500 Ωload |
|  |  |  | ±0.9 | % | With 500 Ωload |

## Data Sheet

<!-- image -->

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| VDAC0 andVDAC1 |  | ±0.5 |  | % | With 75 Ωload, over full |
| VDAC7 |  | ±0.5 |  | % | temperature range With 100 Ωload, over full temperature range |
| Gain Mismatch Error |  | 0.1 |  | % | VDAC0 relative toVDAC1 |
|  |  | 0.2 |  | % | VDAC2 relative toVDAC3 |
|  |  | 0.1 |  | % | VDAC4 relative toVDAC5 |
|  |  | 0.35 |  | % | VDAC6 relative to VDAC7; both driving a 500 Ωload |
| Offset Error Drift |  |  |  |  |  |
| Calculated |  |  |  |  |  |
| VDAC0, VDAC1, VDAC4, and VDAC5 |  | ±5 |  | µV/°C |  |
| VDAC2, VDAC3, VDAC6, and VDAC7 |  | ±25 |  | µV/°C |  |
| Actual |  |  |  |  | Measured at Code 0 |
| VDAC0, VDAC1, VDAC4, and VDAC5 |  | ±13 |  | µV/°C |  |
| VDAC2, VDAC3, VDAC6, and VDAC7 |  | ±75 |  | µV/°C |  |
| Gain Error Drift |  |  |  |  | Excluding internal reference drift |
| VDAC0, VDAC1, VDAC4, and VDAC5 |  | 5 |  | ppm/°C |  |
| VDAC2, VDAC3, VDAC6, and VDAC7 |  | 10 |  | ppm/°C |  |
| Output Impedance |  |  |  |  |  |
| VDAC0, VDAC1, VDAC4, VDAC5,VDAC6,andVDAC7 |  | 1 |  | Ω |  |
| VDAC2 andVDAC3 |  | 1.5 |  | Ω |  |
| Short-Circuit Current |  |  |  |  | Measured withVDAC shorted to ground and to associated power supply |
| VDAC0 andVDAC1 |  | ±200 |  | mA |  |
| VDAC2 andVDAC3 |  | ±170 |  | mA |  |
| VDAC4 andVDAC5 |  | ±200 |  | mA |  |
| VDAC6 andVDAC7 |  | ±200 |  | mA |  |
| VDAC Outputs |  |  |  |  | Capacitive load up to 0.01 µF |
| Output Impedance |  |  |  |  |  |
| VDAC0, VDAC1, andVDAC4 toVDAC7 |  | 1.8 |  | Ω |  |
| VDAC2 andVDAC3 |  | 1.2 |  | Ω |  |
| Output Range |  |  |  |  | Buffer on |
| VDAC0 andVDAC1 | 0 +Actual Offset 1 |  | AV DD - 600mV | V | R L = 75 Ω, 40 mAmaximum,V OUT maximum = 3V |
| VDAC2 andVDAC3 | AV NEG + |  | -0.15 | V | R L = 500 Ω, 10 mAmaximum,V OUT |
| VDAC4 andVDAC5 | 250mV 0 +Actual Offset 1 |  | AV DD - 300mV | V | maximum=-5V,gain = -2.25V R L = 300 Ω, 10 mAmaximum,V OUT maximum=3V |
| VDAC6 | 0 +Actual Offset 1 |  | VDACV DD - 250mV | V | R L = 500 Ω, 10 mAmaximum,V OUT maximum=5V |
| VDAC7 | 0 +Actual Offset 1 |  | VDACV DD - 700mV | V | R L = 100 Ω, 50 mAmaximum,V OUT maximum=5V |

## [ADuCM310](https://www.analog.com/ADuCM310?doc=ADuCM310.pdf)

## Data Sheet

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| DAC AC CHARACTERISTICS |  |  |  |  |  |
| Slew Rate |  |  |  |  |  |
| VDAC0, VDAC1, VDAC4, and VDAC5 |  | 3 |  | V/µs |  |
| VDAC2, VDAC3, andVDAC6 |  | 1.1 |  | V/µs |  |
| Voltage Output Settling Time |  | 10 |  | µs | Load =100 pF |
|  |  | 0.05 |  | ms | Load = 0.01 µF |
| Digital-to-Analog Glitch Energy |  | 20 |  | nV/sec | 1 LSB change at major carry (DACxDAT register change from 0x07FF0000 to 0x08000000) |
| AC PSRR 100 Hz |  |  |  |  |  |
| VDAC0, VDAC1, VDAC4, and VDAC5 |  | 72 |  | dB |  |
| VDAC2 andVDAC3 |  | 67 |  | dB |  |
| VDAC6 andVDAC7 |  | 64 |  | dB |  |
| AC PSRR 1 kHz |  |  |  |  |  |
| VDAC0, VDAC1, VDAC4, and VDAC5 |  | 56 |  | dB |  |
| VDAC2 andVDAC3 |  | 53 |  | dB |  |
| VDAC6 andVDAC7 |  | 50 |  | dB |  |
| POWER-ON RESET (POR) |  |  |  |  | Refers to voltage at DVDD pin |
| PORTrip Level | 2.80 | 2.85 | 2.9 | V | Power-on level |
|  | 2.74 | 2.79 | 2.83 | V | Power-down level |
| POR Hysteresis |  | 65 |  | mV |  |
| Allowed Power-Up Time for DV DD Supply | 0.2 |  | 100 | ms |  |
| EXTERNAL RESET |  |  |  |  |  |
| External Reset Minimum Pulse Width 2 | 1.5 |  |  | µs | Minimum pulse width required on external RESET pin to trigger a reset |
| 2 |  |  |  |  | sequence |
| Reset Pin Glitch Immunity |  |  | 50 | ns | MaximumlowpulsewidthonRESET pin that does not generate a reset |
| TEMPERATURE SENSOR |  |  |  |  |  |
| Accuracy 2 | 1.25 | 1.37 | 1.494 | V | Indicates die temperature;ADC measured voltage for temperature sensor channel without calibration,T A =25°C |
| FLASH/EE MEMORY |  |  |  |  |  |
| Endurance | 10,000 |  |  | Cycles |  |
| Data Retention | 20 |  |  | Years | T J = 85°C |
| INTERNAL HIGH POWER OSCILLATOR |  | 16 |  | MHz | Used as input to PLL to generate 80 MHz clock |
| Accuracy | -2.25 1 |  | +2.25 1 | % |  |
|  | -3.0 |  | +3 | % |  |
| INTERNAL LOWPOWEROSCILLATOR |  | 32.768 |  | kHz |  |
| Accuracy | -12 1 | ±8 | +12 | % |  |
|  | -22 | ±8 | +12 |  |  |
| LOGIC INPUTS |  |  |  |  |  |
| Input LowVoltage (V INL ) Input High Voltage (V INH ) |  |  | 0.2 × IOV | V |  |
| Short-Circuit Current 2 | 0.7 × IOV DD |  | 12 | V mA |  |
| LOGIC OUTPUTS |  |  |  |  |  |
| Output High Voltage (V OH ) 11 | IOV DD - 0.4 |  |  | V | I SOURCE =2mA |
| Output LowVoltage (V OL ) 11 |  |  | 0.4 | V | I SINK =2mA |
| Short-Circuit Current 2 |  |  | 12 | mA |  |

## Data Sheet

<!-- image -->

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| INPUT LEAKAGE CURRENT |  |  |  |  |  |
| Logic 1 |  | 80 |  | µA | V INH = 3.6V |
| Internal Pull-Up Disabled | -22 | +6 | +22 | nA |  |
| Logic 0 |  | 80 |  | µA | V INH = 0V |
| Internal Pull-Up Disabled | -22 | +6 | +22 | nA |  |
| Pull-Up | 30 | 40 | 72 | kΩ | If not disabled, disabled at reset; pull-up can be described as an 80 µA (typical) current source |
| CRYSTAL INPUTS XCLKI ANDXCLKO (16 MHz) |  |  |  |  |  |
| Logic Inputs, XCLKI Only Input LowVoltage (V INL ) |  | 1.1 |  | V |  |
| Input High Voltage (V INH ) |  | 1.7 |  | V |  |
| XCLKI Input Capacitance |  | 8 |  | pF |  |
| XCLKO Output Capacitance |  | 8 |  | pF |  |
| MICROCONTROLLERUNITCLOCKRATE |  |  |  |  |  |
| Using PLL Output 2 | 0.05 |  | 80 | MHz |  |
| PROCESSOR START-UP TIME |  |  |  |  |  |
| At Power-On 2 |  | 38 | 50 | ms | Includes kernel power-on execution time |
| After Reset Event |  | 1.44 |  | ms | Includes kernel power-on execution time |
| After Processor Power Down Mode 1, Mode 2, or Mode 3 |  | 3 to 5 |  | f CLK |  |
| POWER REQUIREMENTS |  |  |  |  |  |
| Power Supply Voltage Range |  |  |  |  |  |
| AV DD | 2.9 | 3.3 | 3.6 | V | Measured between AVDDx and AGND |
| IOV DD | 2.9 | 3.3 | 3.6 | V | Measured between IOVDDxand AGND |
| Analog Power Supply Currents AV DD Current |  | 6.5 | 7.2 | mA | ADC, VDACs, IDACs off |
| Digital Power Supply Current |  |  |  |  |  |
| Current in Normal Mode |  |  |  |  |  |
| DV DD |  | 29 | 32 | mA | CLKCON1[2:0] = [000b] |
| IOV DD |  | 2.7 | 5.1 | mA | All GPIO pull-ups enabled |
| Additional Power Supply Currents |  |  |  |  |  |
| ADC 2 |  | 3.1 | 3.6 | mA | ADC continuously converting at 100 kSPS |
| ADC Input Buffer 2 |  | 4.1 | 4.8 | mA | Both buffers enabled |
| IDAC 2 |  | 26.5 | 30 | mA |  |
| DAC 2 |  | 2.7 | 3.1 | mA | Total for allVDACs driving maximum allowed load with DACxDAT = 0 |
| VDAC2 andVDAC3 2 |  | -1.7 |  | mA | I DD whenVDAC2 andVDAC3 are driving maximum allowed load with DACxDAT set to 0 |
| VDAC6 andVDAC7 2 |  | 1 |  | mA | I DD sourced from theVDACV DD supply whenVDAC6 andVDAC7 are driving the maximum allowed load with DACxDAT set to 0 |

## [ADuCM310](https://www.analog.com/ADuCM310?doc=ADuCM310.pdf)

4  The internal reference calibration and trimming are performed when the processor operates in normal mode with CD = 0, when ADC is enabled and converting, when IDACs are all on, and when VDACs are on. VREF accuracy can vary under other operating conditions.

5  Measured using the following box method:

  2.5   Temperature Minimum Temperature Maximum

      Minimum at Any Temperature V Maximum at Any Temperature V REF REF

6 VDAC linearity specifications are calculated with following ranges:

VDAC0 and VDAC1 = +150 mV to +2.699 V

VDAC2 and VDAC3: -150 mV to -4.22 V

VDAC4 and VDAC5: +150 mV to +2.98 V

VDAC6: +150 mV to +4.747 V

VDAC7: +150 mV to +4.297 V

7 Analog Devices, Inc., production IDAC full-scale trimming conditions include PVDD\_IDACx pin voltage = 0.7 V, all IDACs on.

8 The long-term stability specifications is noncumulative. The drift in subsequent 1000 hour periods is significantly lower than in the first 1000 hour period.

9  For all VDAC specifications for VDAC0, VDAC1, VDAC4, and VDAC5, DACxCON[10:9] = 11.

10  VDACx minimum and maximum limits apply to the internal reference only (DACxCON[1:0] = 00b). AVDDx supply valid only with typical specifications.

11  The average current from the GPIO pins must not exceed 3 mA per pin. See Figure 22.

## TIMING SPECIFICATIONS

## I 2 C Timing

Table 2. I 2 C Timing in Standard Mode (100 kHz)

| Parameter | Description | Min | Slave Typ | Max | Unit |
| - | - | - | - | - | - |
| t L | SCLx low pulse width | 4.7 |  |  | µs |
| t H | SCLx high pulse width | 4.0 |  |  | ns |
| t SHD | Start condition hold time | 4.0 |  |  | µs |
| t DSU | Data setup time | 250 |  |  | ns |
| t DHD | Data hold time (SDAx held internally for 300 ns after falling edge of SCLx) | 0 |  | 3.45 | µs |
| t RSU | Setup time for repeated start | 4.7 |  |  | µs |
| t PSU | Stop condition setup time | 4.0 |  |  | µs |
| t BUF | Bus free time between a stop condition and a start condition | 4.7 |  |  | µs |
| t R | Rise time for both SCLx and SDAx |  |  | 1 | µs |
| t F | Fall time for both SCLx and SDAx |  | 15 | 300 | ns |
| t VD;DAT | Data valid time |  |  | 3.45 | µs |
| t VD;ACK | Data valid acknowledge time |  |  | 3.45 | µs |

Table 3. I 2 C Timing in Fast Mode (400 kHz)

| Parameter | Description | Min | Slave Typ | Max | Unit |
| - | - | - | - | - | - |
| t L | SCLx low pulse width | 1.3 |  |  | µs |
| t H | SCLx high pulse width | 0.6 |  |  | ns |
| t SHD | Start condition hold time | 0.3 |  |  | µs |
| t DSU | Data setup time | 100 |  |  | ns |
| t DHD | Data hold time (SDAx held internally for 300 ns after falling edge of SCLx) | 0 |  |  | µs |
| t RSU | Setup time for repeated start | 0.6 |  |  | µs |
| t PSU | Stop condition setup time | 0. 3 |  |  | µs |
| t BUF | Bus free time between a stop condition and a start condition | 1.3 |  |  | µs |
| t R | Rise time for both SCLx and SDAx | 20 |  | 300 | ns |
| t F | Fall time for both SCLx and SDAx |  | 15 | 300 | ns |
| t VD;DAT | Data valid time |  |  | 0.9 | µs |
| t VD;ACK | Data valid acknowledge time |  |  | 0.9 | µs |

6

1

## SPI Timing

Table 4. SPI Master Mode Timing (Phase Mode = 1)

| Parameter | Description | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| t SL | SCLKx low pulse width |  | (SPIxDIV 1 + 1) × t HCLK 2 /2 |  | ns |
| t SH | SCLKx high pulse width |  | (SPIxDIV 1 + 1) × t HCLK 2 /2 |  | ns |
| t DAV | Data output valid after SCLKx edge | 0 | 3 |  | ns |
| t DSU | Data input setup time before SCLKx edge |  | ½SCLKx |  | ns |
| t DHD | Data input hold time after SCLKx edge |  | SCLKx |  | ns |
| t DF | Data output fall time |  | SCLKx |  | ns |
| t DR | Data output rise time |  | 25 |  | ns |
| t SR | SCLKx rise time |  | 25 |  | ns |
| t SF | SCLKx fall time |  | 20 |  | ns |

- 1 For SPI0, x is 0, and for SPI1, x is 1.

2 tHCLK is the divided system clock, UCLK/CLKCON1[2:0].

Figure 3. SPI Master Mode Timing (Phase Mode = 1)

<!-- image -->

Figure 2. I 2 C Compatible Interface Timing

<!-- image -->

<!-- image -->

## [ADuCM310](https://www.analog.com/ADuCM310?doc=ADuCM310.pdf)

Table 5. SPI Master Mode Timing (Phase Mode = 0)

## Data Sheet

| Parameter | Description | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| t SL | SCLKx low pulse width |  | (SPIxDIV 1 + 1) × t HCLK 2 /2 |  | ns |
| t SH | SCLKx high pulse width |  | (SPIxDIV 1 + 1) × t HCLK 2 /2 |  | ns |
| t DAV | Data output valid after SCLKx edge | 0 | 3 |  | ns |
| t DOSU | Data output setup before SCLKx edge |  | ½SCLKx |  | ns |
| t DSU | Data input setup time before SCLKx edge |  | SCLKx |  | ns |
| t DHD | Data input hold time after SCLKx edge |  | SCLKx |  | ns |
| t DF | Data output fall time |  | 25 |  | ns |
| t DR | Data output rise time |  | 25 |  | ns |
| t SR | SCLKx rise time |  | 20 |  | ns |
| t SF | SCLKx fall time |  | 20 |  | ns |

Figure 4. SPI Master Mode Timing (Phase Mode = 0)

<!-- image -->

## Data Sheet

## Table 6. SPI Slave Mode Timing (Phase Mode = 1)

<!-- image -->

| Parameter | Description | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| t CS0 /t CS1 | CS0/CS1 to SCLKx edge | 10 |  |  | ns |
| t CSM | CS0/CS1 high time between active periods | SCLKx |  |  | ns |
| t SL | SCLKx low pulse width |  | (SPIxDIV 1 + 1) × t HCLK 2 |  | ns |
| t SH | SCLKx high pulse width |  | (SPIxDIV 1 + 1) × t HCLK 2 |  | ns |
| t DAV | Data output valid after SCLKx edge |  | 20 |  | ns |
| t DSU | Data input setup time before SCLKx edge | 10 |  |  | ns |
| t DHD | Data input hold time after SCLKx edge | 10 |  |  | ns |
| t DF | Data output fall time |  | 25 |  | ns |
| t DR | Data output rise time |  | 25 |  | ns |
| t SR | SCLKx rise time | 1 |  |  | ns |
| t SF | SCLKx fall time | 1 |  |  | ns |
| t SFS | CS0/CS1 high after SCLKx edge | 20 |  |  | ns |

Figure 5. SPI Slave Mode Timing (Phase Mode = 1)

<!-- image -->

## [ADuCM310](https://www.analog.com/ADuCM310?doc=ADuCM310.pdf)

Table 7. SPI Slave Mode Timing (Phase Mode = 0)

## Data Sheet

| Parameter | Description | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| t CS0 /t CS1 | CS0/CS1 to SCLKx edge | 10 |  |  | ns |
| t CSM | CS0/CS1 high time between active periods | SCLKx |  |  | ns |
| t SL | SCLKx low pulse width |  | (SPIxDIV 1 + 1) × t HCLK 2 |  | ns |
| t SH | SCLKx high pulse width |  | (SPIxDIV 1 + 1) × t HCLK 2 |  | ns |
| t DAV | Data output valid after SCLKx edge |  | 20 |  | ns |
| t DSU | Data input setup time before SCLKx edge | 10 |  |  | ns |
| t DHD | Data input hold time after SCLKx edge | 10 |  |  | ns |
| t DF | Data output fall time |  | 25 |  | ns |
| t DR | Data output rise time |  | 25 |  | ns |
| t SR | SCLKx rise time | 1 |  |  | ns |
| t SF | SCLKx fall time | 1 |  |  | ns |
| t DOCS | Data output valid after CS0/CS1 edge | 20 |  |  | ns |
| t SFS | CS0/CS1 high after SCLKx edge | 10 |  |  | ns |

Figure 6. SPI Slave Mode Timing (Phase Mode = 0)

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 8.

| Parameter AV DD to AGNDx AV NEG to AGNDx VDACV DD to AGNDx IOVDDx to DGNDx Digital Input Voltage to DGNDx Digital Output Voltage to DGNDx Analog Inputs to AGNDx Total Positive GPIO Pins Current Total Negative GPIO Pins Current IDAC3 Pull-Down Voltage IDAC3 Pull-Down Current Operating Temperature Range | Rating -0.3V to +3.96V -5.5V to +0.3V -0.3V to +5.5V -0.3V to +3.96V -0.3V to IOVDDx + 0.3V -0.3V to IOVDDx + 0.3V -0.3V to AV DD + 0.3V 0mAto30mA -30mAto0mA AV NEG - 0.3V -100mA -40°C to +85°C |
| - | - |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

θJA is specified for the worst-case conditions, that is, a device soldered in a circuit board for surface-mount packages.

## Table 9. Thermal Resistance

| PackageType | θ JA | θ JC | Unit |
| - | - | - | - |
| 112-Ball CSP_BGA | 44.5 | 11 | °C/W |

## ESD CAUTION

<!-- image -->

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |  |
| - | - | - | - | - | - | - | - | - | - | - | - |
| RESERVED A | IDAC0 | PVDD_ IDAC0 | IDAC2 | PVDD_ IDAC2 | IDAC3 | PGND | PVDD_ IDAC3 | PVDD_ IDAC1 | IDAC1 | RESERVED | A |
| IDAC4 B | CDAMP_ IDAC0 | CDAMP_ IDAC2 | IDAC2 | PVDD_ IDAC2 | IDAC3 | PGND | PVDD_ IDAC3 | CDAMP_ IDAC3 | CDAMP_ IDAC1 | IDAC5 | B |
| PVDD_ IDAC4 C | CDAMP_ IDAC4 | P2.3/BM | P1.0/ SIN/ ECLKIN/ PLAI[4] | P1.2/ PWM0/ PLAI[6] | P1.3/ PWM1/ PLAI[7] | P1.4/ PWM2/ SCLK1/ PLAO[10] | P1.5/ PWM3/ MISO1/ PLAO[11] | P1.6/ PWM4/ MOSI1/ PLAO[12] | CDAMP_ IDAC5 | PVDD_ IDAC5 | C |
| RESERVED D | RESET | P3.2/ PLAI[14] | P2.0/IRQ2/ PWMTRIP/ PLACLK2/ PLAI[8] | P1.1/SOUT/ PLACLK1/ PLAI[5] | RESERVED | P2.4/IRQ5/ ADCCONV/ PWM6/ PLAO[18] | P2.5/IRQ6/ PWM7/ PLAO[19] | P1.7/IRQ1/ PWM5/CS1/ PLAO[13] | DGND2 | IREF | D |
| IOVDD1 E | P0.1/ MISO0/ PLAI[1] | P0.0/ SCLK0/ PLAI[0] | P2.2/IRQ4/ MRST/ CLKOUT/ PLAI[10] |  |  |  | P2.1/IRQ3/ PWMSYNC/ PLAI[9] | SWDIO | SWCLK | IOVDD2 | E |
| IOGND1 F | P0.3/ IRQ0/CS0/ PLAI[3] | P0.2/ MOSI0/ PLAI[2] | RESERVED |  | ADuCM310 TOP VIEW (Not to Scale) | ADuCM310 TOP VIEW (Not to Scale) | RESERVED | VDACV DD | AVDD_REG1 | IOGND2 | F |
| P0.7/ SDA1/ PLAO[5] G | P0.6/ SCL1/ PLAO[4] | P0.5/ SDA0/ PLAO[3] | P.04/ SCL0/ | PLAO[2] | PLAO[2] | PLAO[2] | AIN4 | AGND2 | AVDD_REG2 | VREF_1.2 | G |
| P2.6/ IRQ7/ PLAO[20] H | P2.7/ IRQ8/ PLAO[21] | P3.0/ PLAI[12] | AGND5 | VDAC5 | RESERVED | AIN1 | AIN5 | VDAC6 | VDAC7 | AVDD4 | H |
| P3.4/ PLAO[26] J | XTALO | P3.1/ PLAI[13] | VDAC4 | DVDD | AIN0 | AIN2 | AIN6 | VDAC2 | BUF_ VREF2.5A | AGND4 | J |
| IOVDD3 K | XTALI | DVDD_REG1 | VDAC1 | AGND1 | AV NEG | AIN3 | AIN7 | VDAC3 | ADC_CAPN | BUF_ VREF2.5B | K |
| IOGND3 L | DGND1 | DVDD_REG2 | VDAC0 | AVDD3 | AGND3 | AGND6 | AIN8 | AIN9 | ADC_CAPN | ADC_CAPP | L |
| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |  |
| IDAC RELATED DIGITAL PINS ANALOG PINS | IDAC RELATED DIGITAL PINS ANALOG PINS | IDAC RELATED DIGITAL PINS ANALOG PINS | IDAC RELATED DIGITAL PINS ANALOG PINS | IDAC RELATED DIGITAL PINS ANALOG PINS | IDAC RELATED DIGITAL PINS ANALOG PINS | IDAC RELATED DIGITAL PINS ANALOG PINS | IDAC RELATED DIGITAL PINS ANALOG PINS | RESERVED | RESERVED | RESERVED | RESERVED |

Figure 7. Pin Configuration

## Table 10. Pin Function Descriptions

| Pin No. | Mnemonic | Type 1 | Description |
| - | - | - | - |
| D2 | RESET | I | Reset Input (Active Low). An internal pull-up is included on this pin. |
| E3 | P0.0/SCLK0/PLAI[0] | I/O | General-Purpose Input and Output Port 0.0/SPI0 Clock/Input to PLA Element 0. This pin defaults as an input with the internal pull-up resistor disabled. |
| E2 | P0.1/MISO0/PLAI[1] | I/O | General-Purpose Input and Output Port 0.1/SPI0 Data Master Input-Slave Output/Input to PLA Element 1. This pin defaults as an input with the internal pull-up disabled. |
| F3 | P0.2/MOSI0/PLAI[2] | I/O | General-Purpose Input and Output Port 0.2/SPI0 Data Master Output- Slave Input/Input of PLA Element 2. This pin defaults as an input with the internal pull-up disabled. |
| F2 | P0.3/IRQ0/CS0/PLAI[3] | I/O | General-Purpose Input and Output Port 0.3/External Interrupt Request 0/ SPI0 Chip Select Input/Input of PLA Element 3. This pin defaults as an input with the internal pull-up disabled. If SPI0 is used, configure this pin as CS0. |
| G4 | P0.4/SCL0/PLAO[2] | I/O | General-Purpose Input and Output Port 0.4/I 2 C Interface Clock for I2C0/Output of PLA Element 2. This pin defaults as an input with the internal pull-up disabled. |

13040-007

## Data Sheet

<!-- image -->

| Pin No. | Mnemonic | Type 1 | Description |
| - | - | - | - |
| G3 | P0.5/SDA0/PLAO[3] | I/O | General-Purpose Input and Output Port 0.5/I 2 C Interface Data for I2C0/Output of PLA Element 3. This pin defaults as an input with internal pull-up disabled. |
| G2 | P0.6/SCL1/PLAO[4] | I/O | General-Purpose Input and Output Port 0.6/I 2 C Interface Clock for I2C1/Output of PLA Element 4. This pin defaults as an input with internal pull-up disabled. |
| G1 | P0.7/SDA1/PLAO[5] | I/O | General-Purpose Input and Output Port 0.7/I 2 C Interface Data for I2C1/Output of PLA Element 5. This pin defaults as an input with internal pull-up disabled. |
| C4 | P1.0/SIN/ECLKIN/PLAI[4] | I/O | General-Purpose Input and Output Port 1.0/UART Input Pin/External Input Clock/Input to PLA Element 4. The ECLKIN pin is used for the UART downloader. This pin defaults as an input with internal pull-up disabled. |
| D5 | P1.1/SOUT/PLACLK1/PLAI[5] | I/O | General-Purpose Input and Output Port 1.1/UART Output Pin/PLA Input Clock/Input to PLA Element 5. The PLACLK1 pin is used for the UART downloader. This pin defaults as an input with internal pull-up disabled. |
| C5 | P1.2/PWM0/PLAI[6] | I/O | General-Purpose Input and Output Port 1.2/PWM0 Output/Input to PLA Element 6. This pin defaults as an input with internal pull-up disabled. |
| C6 | P1.3/PWM1/PLAI[7] | I/O | General-Purpose Input and Output Port 1.3/PWM1 Output/Input to PLA Element 7. This pin defaults as an input with internal pull-up disabled. |
| C7 | P1.4/PWM2/SCLK1/PLAO[10] | I/O | General-Purpose Input and Output Port 1.4/PWM2 Output/SPI1 Clock/Output of PLA Element 10. This pin defaults as an input with internal pull-up disabled. |
| C8 | P1.5/PWM3/MISO1/PLAO[11] | I/O | General-Purpose Input and Output Port 1.5/PWM3 Output/SPI1 Data Master Input-Slave Output/Output of PLA Element 11. This pin defaults as an input with internal pull-up disabled. |
| C9 | P1.6/PWM4/MOSI1/PLAO[12] | I/O | General-Purpose Input and Output Port 1.6/PWM4 Output/SPI1 Data Master Output-Slave Input/Output of PLA Element 12. This pin defaults as an input with internal pull-up disabled. |
| D9 | P1.7/IRQ1/PWM5/CS1/PLAO[13] | I/O | General-Purpose Input and Output Port 1.7/External Interrupt Request 1/ PWM5Output/SPI1 Chip Select Input/Output of PLA Element 13. This pin defaults as an input with internal pull-up disabled. If SPI1 is used, configure this pin as CS1. |
| D4 | P2.0/IRQ2/PWMTRIP/PLACLK2/PLAI[8] | I/O | General-Purpose Input and Output Port 2.0/External Interrupt Request 2/ PWMTrip Input Source/PLA Input Clock/Input to PLA Element 8.This pin defaults as aninput with the internal pull-up disabled. |
| E8 | P2.1/IRQ3/PWMSYNC/PLAI[9] | I/O | General-Purpose Input and Output Port 2.1/External Interrupt Request 3/ PWMSync Input/Input to PLA Element 9. This pin defaults as an input with the internal pull-up disabled. |
| E4 | P2.2/IRQ4/MRST/CLKOUT/PLAI[10] | I/O | General-Purpose Input andOutputPort 2.2/External Interrupt Request 4/ Reset Out Pin/Clock Output/Input to PLA Element 10. This pin defaults as an input with the internal pull-up disabled. |
| C3 | P2.3/BM | I/O | General-Purpose Input and Output Port 2.3/BM pin. If this pin is low, then the device enters UART download after the next rest sequence. This pin defaults as an input with the internal pull-up disabled. |
| D7 | P2.4/IRQ5/ADCCONV/PWM6/PLAO[18] | I/O | General-Purpose Input andOutputPort 2.4/External Interrupt Request 5/ External Input to Start ADC Conversions/PWM6 Output/Output of PLA Element 18. This pin defaults as an input with the internal pull-up disabled. |
| D8 | P2.5/IRQ6/PWM7/PLAO[19] | I/O | General-Purpose Input andOutputPort 2.5/External Interrupt Request 6/ PWM7Output/Output of PLA Element 19. This pin defaults as an input with the internal pull-up disabled. |
| H1 | P2.6/IRQ7/PLAO[20] | I/O | General-Purpose Input andOutputPort 2.6/External Interrupt Request 7/ Output of PLA Element 20. This pin defaults as an input with the internal |
| H2 | P2.7/IRQ8/PLAO[21] | I/O | General-Purpose Input andOutputPort 2.7/External Interrupt Request 8/ Output of PLA Element 21. This pin defaults as an input with the internal pull-up disabled. |
| H3 | P3.0/PLAI[12] | I/O | General-Purpose Input and Output Port 3.0/Input to PLA Element 12. This pin defaults as an input with the internal pull-up disabled. |

## [ADuCM310](https://www.analog.com/ADuCM310?doc=ADuCM310.pdf)

| Pin No. | Mnemonic | Type | Description |
| - | - | - | - |
| J3 | P3.1/PLAI[13] | I/O | General-Purpose Input and Output Port 3.1/Input to PLA Element 13. This pin defaults as an input with the internal pull-up disabled. |
| D3 | P3.2/PLAI[14] | I/O | General-Purpose Input and Output Port 3.2/Input to PLA Element 14. This pin defaults as an input with the internal pull-up disabled. |
| J1 | P3.4/PLAO[26] | I/O | General-Purpose Input andOutputPort 3.4/Output of PLAElement26.This pin defaults as an input with the internal pull-up disabled. |
| E10 | SWCLK | I | Serial Wire Debug Clock Input Pin. |
| E9 | SWDIO | I/O | Serial Wire Debug Data Input/Output Input Pin. |
| G11 | VREF_1.2 | AO | 1.2V Reference Output. This pin cannot be used to source current externally. Connect this pin to AGND via a 470 nF capacitor. |
| D11 | IREF | AI | This pin generates the reference current for the IDACs. Connect this pin to analog ground via a 5 ppm, 3.16 kΩ external resistor (R EXT ). |
| J6 | AIN0 | AI | Single-Ended or Differential Analog Input 0. |
| H7 | AIN1 | AI | Single-Ended or Differential Analog Input 1. |
| J7 | AIN2 | AI | Single-Ended or Differential Analog Input 2. |
| K7 | AIN3 | AI | Single-Ended or Differential Analog Input 3. |
| G8 | AIN4 | AI | Single-Ended or Differential Analog Input 4. This is also the input for the digital comparator. |
| H8 | AIN5 | AI | Single-Ended or Differential Analog Input 5. |
| J8 | AIN6 | AI | Single-Ended or Differential Analog Input 6. |
| K8 | AIN7 | AI | Single-Ended or Differential Analog Input 7. |
| L8 | AIN8 | AI | Single-Ended or Differential Analog Input 8. |
| L9 | AIN9 | AI | Single-Ended or Differential Analog Input 9. |
| L4 | VDAC0 | AO | 12-BitVDAC Output 0, 0V to 3V Range. |
| K4 | VDAC1 | AO | 12-BitVDAC Output 1, 0V to 3V Range. |
| J9 | VDAC2 | AO | 12-BitVDAC Output 2, -5V to 0V Range. |
| K9 | VDAC3 | AO | 12-BitVDAC Output 3, -5V to 0V Range. |
| J4 | VDAC4 VDAC5 | AO | 12-BitVDAC Output 4, 0V to 3V Range. |
| H5 |  | AO | 12-BitVDAC Output 5, 0V to 3V Range. |
| H9 H10 | VDAC6 | AO | 12-BitVDAC Output 6, 0V to 5V Range. 12-BitVDAC Output 7, 0V to 5V Range. |
| A2 | VDAC7 IDAC0 | AO AO | IDAC0 (100 mA). |
| A3 B2 | PVDD_IDAC0 | S | Power for IDAC0. |
| A10 | CDAMP_IDAC0 | AI AO | Damping Capacitor Pin for IDAC0. Connect this pin to the PVDDsupply. |
| A9 | IDAC1 PVDD_IDAC1 | S | IDAC1 (100 mA). Power for IDAC1. |
| B10 |  | AI |  |
|  | CDAMP_IDAC1 |  | Damping capacitor pin for IDAC1. Connect this pin to the PVDDsupply. |
| B11 C11 | IDAC5 PVDD_IDAC5 | AO S | IDAC5 (20 mA). Power for IDAC5. |
| C10 | CDAMP_IDAC5 | AI |  |
| B1 | IDAC4 |  | Damping capacitor pin for IDAC5. Connect this pin to the PVDDsupply. |
|  |  | AO | IDAC4 (20 mA). |
| C1 | PVDD_IDAC4 | S | Power for IDAC4. |
| C2 | CDAMP_IDAC4 | AI | Dampingcapacitor pin for IDAC4. Connect this pin to the PVDDsupply. |
| A4, B4 | IDAC2 | AO | IDAC2 (200 mA). |
| A5, B5 | PVDD_IDAC2 | S | Power for IDAC2. |
| B3 | CDAMP_IDAC2 | AI | Damping Capacitor for IDAC2. Connect this pin to the PVDDsupply. |
| A6, B6 | IDAC3 | AO | IDAC3 (250 mA). |
| A8, B8 | PVDD_IDAC3 | S | Power for IDAC3. |
| B9 | CDAMP_IDAC3 | AI | Damping Capacitor Pin for IDAC3. Connect this pin to the PVDDsupply. Power Supply Ground of the IDACs. |
| A7, B7 | PGND | S |  |
| K5, G9, L6, J11, | AGND1, AGND2, AGND3, AGND4, |  | Analog |
| H4, L7 |  | S | Ground Pins. |
|  | AGND5, AGND6 |  |  |

## Data Sheet

<!-- image -->

| Pin No. | Mnemonic | Type 1 | Description |
| - | - | - | - |
| J5 | DVDD | S | Digital Supply Pin. This pin is the supply for the 16 MHz oscillator, PLL, POR, and digital core, including the flash that requires a regulated 1.8V supply and a 3V supply. |
| F9 | VDACV DD | S | 5V Analog Supply Pin. |
| L5, H11 | AVDD3, AVDD4 | S | Analog Supply Pin (3.3 V). |
| K3 | DVDD_REG1 | S | Output of 2.5V on Chip Low Dropout (LDO) Regulator. Connect a 470 nF capacitor to this pin andDGND.This regulator supplies the inter-die digital interface. |
| L3 | DVDD_REG2 | S | Output of 1.8V on chip LDO regulator. Connect a 470 nF capacitor to this pin and DGND.This regulator supplies flash and the Cortex-M3 processor. |
| F10 | AVDD_REG1 | S | Output of 2.5V on chip LDO regulator. Connect a 470 nF capacitor to this pin and DGND.This regulator supplies the ADC. |
| G10 | AVDD_REG2 | S | Output of 2.5V on chip LDO regulator. Connect a 470 nF capacitor to this pin and DGND.This regulator supplies the IDACs. |
| K6 | AV NEG | S | -5V Supply Pin. |
| E1 | IOVDD1 | S | 3.3V GPIO Supply Pin. |
| L2, D10 | DGND1, DGND2 | S | Digital Ground Pins. |
| E11, K1 | IOVDD2, IOVDD3 | S | 3.3V GPIO Supply Pins. |
| F1, F11, L1 | IOGND1, IOGND2, IOGND3 | S | GPIO Ground Pins. |
| J2 | XTALO | DO | Output from the Crystal Oscillator Inverter. If an external crystal is not used, leave this pin unconnected. |
| K2 | XTALI | DI | Input to the Crystal Oscillator Inverter and Input to the Internal Clock Generator Circuits. If an external crystal is not used, connect this pin to the DGNDsystem ground. |
| J10 | BUF_VREF2.5A | AO | Buffered 2.5V Bias, Maximum Load = 1.2 mA. Connect this pin to AGND via a 100 nF capacitor. |
| K11 | BUF_VREF2.5B | AO | Buffered 2.5V Bias, Maximum Load = 1.2 mA. Connect this pin to AGND via a 100 nF capacitor. |
| K10, L10 | ADC_CAPN | S | Decoupling Capacitor Connection for ADC Reference Buffer. Connect this pin to AGND. |
| L11 | ADC_CAPP | S | Decoupling Capacitor Connection for ADC Reference Buffer. Connect this pin to a 4.7 µF capacitor and connect the other side of the capacitor to the AGND and the ADC_CAPN pins. |
| A1, A11, D1, F4, F8, D6, H6 | RESERVED |  | Reserved. Do not connect to this pin. |

## TYPICAL PERFORMANCE CHARACTERISTICS

13040-008

<!-- image -->

Figure 8. Typical Headroom Voltage vs. Load Resistance for VDAC7, VDACVDD = 3 V; Headroom = VDACVDD - VDAC Output Voltage

<!-- image -->

Figure 9. Typical Headroom Voltage vs. Load Resistance for VDAC7, VDACVDD = 5 V; Headroom = VDACVDD - VDAC Output Voltage

<!-- image -->

Figure 10. Typical Headroom Voltage vs. Load Resistance for VDAC2, AVNEG = -5 V; Headroom = AVNEG - VDAC Output Voltage

<!-- image -->

Figure 11. Typical Headroom Voltage vs. Load Resistance for VDAC0, AVDD = 3 V; Headroom = AVDD - VDAC Output Voltage

Figure 12. Typical Headroom Voltage vs. Load Resistance for VDAC4, AVDD = 3 V; Headroom = AVDD - VDAC Output Voltage

<!-- image -->

Figure 13. Input Current vs. VIN, VDD = 3.3 V, TA = 25°C, Unbuffered Mode, 100 kSPS

<!-- image -->

<!-- image -->

Figure 14. Input Current vs. VIN, VDD = 3.3 V, TA = 25°C, Buffered Mode, 100 kSPS

<!-- image -->

Figure 15. Typical IDAC0 PVDD\_IDAC0 Pin Voltage Headroom vs. Output Current for Different Temperatures; PVDD = 1.8 V

Figure 16. Typical IDAC1 PVDD\_IDAC1 Pin Voltage Headroom vs. Output Current for Different Temperatures; PVDD = 1.8 V

<!-- image -->

Figure 17. Typical IDAC2 PVDD\_IDAC2 Pin Voltage Headroom vs. Output Current for Different Temperatures; PVDD = 1.8 V

<!-- image -->

<!-- image -->

13040-018

Figure 18. Typical IDAC3 PVDD\_IDAC3 Pin Voltage Headroom vs. Output Current for Different Temperatures; PVDD = 1.8 V

<!-- image -->

13040-019

Figure 19. Typical IDAC4 PVDD\_IDAC4 Pin Voltage Headroom vs. Output Current for Different Temperatures; PVDD = 1.8 V

<!-- image -->

## [ADuCM310](https://www.analog.com/ADuCM310?doc=ADuCM310.pdf)

<!-- image -->

Figure 20. Typical IDAC5 PVDD\_IDAC5 Pin Voltage Headroom vs. Output Current for Different Temperatures, PVDD = 1.8 V

<!-- image -->

Figure 21. ADC SNR vs. External Reference Voltage (EXT VREF)

Figure 22. Typical Output Voltage vs. Load Current

<!-- image -->

Figure 23. DVDD Power-On Requirements

<!-- image -->

## RECOMMENDED CIRCUIT AND COMPONENT VALUES

Figure 24 shows a typical connection diagram for the ADuCM310.

There are four digital supply balls: IOVDD1, IOVDD2, IOVDD3, and DVDD. Decouple these balls with a 0.1 µF capacitor placed as close as possible to each of the four balls and a 10 µF capacitor at the supply source. Similarly, the analog supply pins, AVDD3 and AVDD4, each require a 0.1 µF capacitor placed as close as possible to each ball with a 10 µF capacitor at the supply source.

The IDACs source their output currents from the PVDD supply balls, PVDD\_IDACx. Connect a 100 nF capacitor close to each PVDD supply ball. Place at least one 10 µF capacitor at the source of the PVDD supply (PVDD\_IDACx balls).

The IDAC output filters depend on a 10 nF capacitor placed between the CDAMP\_IDACx ball and the PVDD\_IDACx ball.

The ADC reference requires a 4.7 µF capacitor between the ADC\_CAPN and ADC\_CAPP balls. Directly connect ADC\_CAPN to the analog ground (AGND).

The ADuCM310 contains four internal regulators. These regulators require external decoupling capacitors. The DVDD\_REG1 and DVDD\_REG2 balls each requires a 0.47 µF capacitor to the digital ground (DGND). The AVDD\_REG1 and AVDD\_REG2 balls each requires a decoupling capacitor to the AGND.

To generate an accurate and low drift reference current, connect the IREF ball to the analog ground via a low parts per million (ppm) 3.16 kΩ resistor.

Connect the VREF\_1.2 ball to AGND via a 0.47 µF capacitor. See Figure 24 for more details.

Figure 24. Typical Connection Diagram

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

6.10

Figure 25. 112-Ball Chip Scale Package Ball Grid Array [CSP\_BGA] (BC-112-4) Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADuCM310BBCZ | -40°C to +85°C | 112-Ball Chip Scale Package Ball Grid Array [CSP_BGA] | BC-112-4 |
| ADuCM310BBCZ-RL | -40°C to +85°C | 112-Ball Chip Scale Package Ball Grid Array [CSP_BGA] | BC-112-4 |
| EVAL-ADuCM310QSPZ |  | Evaluation Board with QuickStart Development System |  |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

I 2 C refers to a communications protocol originally developed by Philips Semiconductors (now NXP Semiconductors).

<!-- image -->

04-02-2013-A

<!-- image -->