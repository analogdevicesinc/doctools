<!-- lastmod 2018-02-22 -->
<!-- image -->

## ADE9153A Technical Reference Manual UG-1247

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Functionality and Features of the ADE9153A Energy Metering IC with Autocalibration

## SCOPE

This reference manual provides a detailed description of the ADE9153A functionality and features. This reference manual must be used in conjunction with the ADE9153A data sheet.

Note that, throughout this reference manual, multifunction pins, such as ZX/DREADY/CF2, are referred to either by the entire pin name or by a single function of the pin, for example, CF2, when only that function is relevant.

## FUNCTIONAL BLOCK DIAGRAM AND APPLICATION CIRCUIT

Figure 1.

<!-- image -->

## [UG-1247](http://www.analog.com/ADE9153A?doc=ADE9153A-Technical-Reference-Manual-UG-1247.pdf)

## TABLE OF CONTENTS

| Scope .................................................................................................. | 1 |
| - | - |
| Functional Block Diagram and Application Circuit.................... | 1 |
| Revision History ............................................................................... | 2 |
| Analog-to-Digital Converter (ADC)............................................. | 3 |
| Overview........................................................................................ | 3 |
| Analog Input Configuration ....................................................... | 3 |
| Internal RF Immunity Filter ....................................................... | 5 |
| Output Data Rates and Format................................................... | 5 |
| Voltage Reference ......................................................................... | 5 |
| Crystal Oscillator and External Clock........................................... | 6 |
| Power Management.......................................................................... | 7 |
| Power-On Sequence..................................................................... | 7 |
| Brownout Detection..................................................................... | 7 |
| Reset ............................................................................................... | 7 |
| m Sure Enabled Features................................................................... | 8 |
| m Sure Terminology...................................................................... | 8 |
| Autocalibration Using m Sure...................................................... | 8 |
| Measurements................................................................................... | 9 |
| Current Channel Measurement Update Rates ......................... | 9 |
| Full-Scale Codes ......................................................................... | 11 |

## REVISION HISTORY

2/2018-Revision 0: Initial Version

## Technical Reference Manual

| Power and Filter-Based RMS Measurement Algorithms...... | 11 |
| - | - |
| Energy Measurements Overview............................................. | 14 |
| Energy Accumulation................................................................ | 15 |
| Power Accumulation.................................................................. | 20 |
| Power Quality Measurements................................................... | 21 |
| Temperature................................................................................ | 25 |
| Accessing On-Chip Data............................................................... | 26 |
| SPI Protocol Overview .............................................................. | 26 |
| SPI Write...................................................................................... | 27 |
| SPI Read....................................................................................... | 27 |
| SPI Burst Read............................................................................ | 27 |
| SPI Protocol CRC....................................................................... | 27 |
| Additional Communication Verification Registers............... | 28 |
| CRC of Configuration Registers............................................... | 29 |
| UART Protocol Overview......................................................... | 29 |
| Interrupts......................................................................................... | 31 |
| Interrupts (IRQ) ......................................................................... | 31 |
| Status Bits in Additional Registers ........................................... | 31 |
| Quick Start Procedure ................................................................... | 32 |

## ANALOG-TO-DIGITAL CONVERTER (ADC) OVERVIEW

The ADE9153A incorporates three independent, second-order, sigma delta (Σ-Δ) ADCs that sample simultaneously. Each ADC is 24 bits; Current Channel A supports a pseudo differential input with the signal on the IAP pin, Current Channel B supports a fully differential signal, and the voltage channel supports a pseudo differential signal. The ADE9153A includes a low noise, low drift, internal band gap reference. Set EXT\_REF (Bit 15 in the CONFIG1 register) if using an external voltage reference. The Current Channel A ADC contains a programmable gain amplifier (PGA) that allows gain values of 16, 24, 32, or 38.4. Current Channel B allows gain values of 1, 2, or 4.

## ANALOG INPUT CONFIGURATION

## Current Channel A Inputs

Current Channel A supports a pseudo differential input with the signal on the IAP pin. If, for layout purposes, it is easier to have the signal on the IAN pin, clear the AI\_SWAP bit in the AI\_PGAGAIN register to 0. The input signals on the IAP pin and the IAN pin must not exceed 0.1125 V , relative to the analog ground reference (AGND). The maximum allowed common-mode voltage at the IAP pin and the IAN pin must not exceed ±0.05 V .

Figure 3 shows the maximum input signal with pseudo differential signals, similar to those obtained when sensing the mains current signal through a shunt current sensor.

The following conditions must be met for the input signals with a gain value of 16:

-  |IAP and IAN| ≤ 0.1125 V .
-  |IAP - IPN| ≤ (1/AI\_PGAGAIN) V peak = 0.0625 V peak (where AI\_PGAGAIN is 16×).

## Voltage Channel Inputs

The voltage channel is a pseudo differential input with the signal on the VAP pin. Short the VAMS pin directly to the VAN pin; this creates a common-mode voltage of 0.8 V on VAN, which is necessary for m Sure® functionality on the voltage channel. The voltage on the V AP pin has a full-scale level of ±0.5 V , with a 0.8 V common-mode voltage on this channel, resulting in a maximum value of 1.3 V. Do not connect the VAP pin or the VAN pin to AGND or DGND.

Figure 5 shows the maximum input signal with pseudo differential signals, similar to those obtained when sensing the mains voltage signal through potential divider.

The following conditions must be met for the input signals with a gain value of 1:

-  0 V ≤ |VAP and VAN | ≤ +1.35 V .
-  |VAP - VAN| ≤ +0.5 V peak.

## Current Channel B Inputs

Current Channel B has fully differential inputs. The input signals on the IBP pin and the IBN pin must not exceed 1.45 V or go below 0.35 V , relative to AGND.

The differential full-scale input range of the ADC is ±1 V peak (0.707 V rms), and the common-mode voltage on Current Channel B is set internally by the IC. Do not connect the IBP pin or the IBN pin to AGND or DGND.

Figure 2 and Figure 3 show two common types of input signals for an energy metering application. Figure 2 shows the maximum input allowed with differential antiphase signals. A current transformer with burden resistors generates differential, antiphase signals. Current Channel B is connected in such a configuration. Figure 3 shows the maximum input signal with pseudo differential signals, similar to those obtained when sensing the neutral current using a Rogowski coil current sensor.

The following conditions must be met for the input signals with a gain value of 1:

-  0.3 V ≤ |IBP and IBN | ≤ +1.5 V .
-  |IBP - IBN| ≤ +1 V peak.

Current Channel B contains a PGA that allows a gain value of 1, 2, or 4. The ADC produces full-scale output codes with an input of ±1 V . With a gain of 1, this full-scale output corresponds to a differential antiphase input of 0.707 V rms, as shown in Figure 2. At a gain of 2, full-scale output codes are produced with an input of 0.353 V rms, as shown in Figure 3. At a gain of 4, fullscale output codes are generated with a 0.1765 V rms input signal. Note that the voltages on the IBP pin and the IBN pin must be within 0.35 V and 1.45 V , as specified in the ADE9153A data sheet.

Write to the BI\_PGAGAIN register to configure the PGA gain for Current Channel B.

<!-- image -->

NOTES

1. x\_PCF IS THE INSTANTANEOUS WAVEFORM OBTAINED

AFTER GAINAND PHASE COMPENSATION.

16535-002

Figure 2. Maximum Input Signal with Differential Antiphase Input, Internal Common-Mode Voltage = 0.9 V, Gain = 1

<!-- image -->

Figure 3. Maximum Input Signal with Pseudo Differential Input, Common-Mode Voltage = 0.05 V, Gain = 1

Figure 4. Maximum Input Signal with Pseudo Differential Input, Internal Common-Mode Voltage = 0.8 V, Gain = 1

<!-- image -->

The ADC on Current Channel A contains a PGA that allows gain values of 16, 24, 32, or 38.4. The ADC produces full-scale output codes with an input of ±0.707 V rms. With a gain of 16, this full-scale input corresponds to a pseudo differential input of 0.044 V rms. At a gain of 38.4, full-scale output codes are produced with an input of 0.018 V rms. Write the AI\_GAIN bits in the AI\_PGAGAIN register to configure the gain for each channel.

## Interfacing to Current and Voltage Sensors

Figure 5 and Figure 6 show the typical circuits to connect to shunt and current transformer sensors. Figure 7 shows the typical interface circuit to measure the mains voltage. The antialiasing filter is not shown.

The antialiasing filter corner is chosen around 10 kHz to provide sufficient attenuation of out of band signals near the modulator clock frequency. The same RC filter corner is also used on voltage channels to avoid phase errors between the current and voltage signals.

<!-- image -->

Figure 5. Application Circuit with a Shunt Current Sensor on Current Channel A

Figure 6. Application Circuit with a Current Transformer Current Sensor on Current Channel B

<!-- image -->

Figure 7. Application Circuit with Voltage Sensed Through a Resistor Divider

<!-- image -->

For proper function of the m Sure features on Current Channel A and Current Channel B, the resistance of the traces, wires, and shunt must be less than 2 Ω. For proper function of the m Sure features on the voltage channel, the total resistance of the voltage divider must be greater than 900 kΩ. The m Sure feature is only accurate when the line voltage is less than 440 V rms; therefore, if this voltage is exceeded, do not run m Sure on the voltage channel.

## INTERNAL RF IMMUNITY FILTER

Energy metering applications require the meter to be immune to external radio frequency fields of 30 V/m, from 80 MHz up to 10 GHz, according to IEC 61000-4-3. The ADE9153A has internal antialiasing filters to improve performance in this testing because it is difficult to filter these signals externally. The secondorder, internal low-pass filter has a corner frequency of 10 MHz. Note that external antialiasing filters are required to attenuate frequencies above 10 kHz, as described in the Interfacing to Current and Voltage Sensors section.

## OUTPUT DATA RATES AND FORMAT

When a conversion is complete, the DREADY bit of the status register is set to 1. For the ADE9153A, the modulator sampling rate (MODCLK) is fixed at 1.024 MHz (CLKIN/12 = 12.288 MHz/12). The output data rate of the sinc4 filter is 16 kHz (SINC\_ODR = MODCLK/64), whereas the low-pass filter/decimator stage yields an output rate four times slower than the sinc4 filter output rate. Figure 8 shows the digital filtering, which takes the 1.024 MHz ADC samples and creates waveform information at a decimated rate of 16 kHz or 4 kHz.

Figure 8. Datapath Following the ADC Stage

<!-- image -->

The output data rates are summarized in Table 1.

Table 1. Output Data Rates

| Parameter | Output Data Rate |
| - | - |
| CLKIN Frequency | 12.288 MHz |
| ADC Modulator Clock, MODCLK | 1.024 MHz |
| Sinc Output Data Rate, SINC_ODR | 16 kHz |
| Low-Pass Filter Output Data Rate | 4 kHz |
| 3 dB Bandwidth | 0.672 kHz |

## VOLTAGE REFERENCE

The ADE9153A supports a 1.25 V internal reference. The temperature drift of the reference voltage is ±5 ppm/°C typical, ±30 ppm/°C maximum. An external reference can be connected between the REFIN pin and the AGND pin. To disable the internal reference buffer, set the EXT\_REF bit of the CONFIG1 register when using an external voltage reference.

## CRYSTAL OSCILLATOR AND EXTERNAL CLOCK

The ADE9153A contains a crystal oscillator. Alternatively, a digital clock signal can be applied at the CLKIN pin of the ADE9153A.

When a crystal is used as the clock source for the ADE9153A, attach the crystal and the ceramic capacitors, with capacitances of CL1 and CL2, as shown in Figure 9. It is not recommended to attach an external feedback resistor in parallel to the crystal.

When a digital clock signal is applied at the CLKIN pin, the inverted output is available at the CLKOUT pin. This output is not buffered internally and cannot drive any other external devices directly.

Figure 9. Crystal Application Circuit

<!-- image -->

## Crystal Selection

The transconductance of the crystal oscillator circuit in the ADE9153A, gm, is provided in the ADE9153A data sheet. It is recommended to have three to five times more gm than the calculated critical value, gm CRITICAL, for the crystal.

The following equation shows how to calculate gm CRITICAL for the crystal from information given in the crystal data sheet:

<!-- formula-not-decoded -->

gmCRITICAL is the minimum gain required to start the crystal, expressed in mA/V.

ESRMAX is the maximum effective series resistance (ESR), expressed in ohms.

fCLK = 12.288 MHz, expressed in Hz as 12.288 × 10 6 .

C0 is the maximum shunt capacitance, expressed in farads. CL is the load capacitance, expressed in farads.

Crystals with low ESR and smaller load capacitance have a lower gm CRITICAL value and are easier to drive.

The evaluation board of the ADE9153A uses a crystal manufactured by Abracon (ABLS2-12.288MHZ-D4Y-T), which has a maximum ESR of 50 Ω, a load capacitance of 18 pF, and a maximum shunt capacitance of 7 pF, resulting in gmCRITICAL = 0.75 mA/V, as follows:

```
gm CRITICAL = 4 × ESRMAX × 1000 × (2 × π × fCLK ) 2 × ( C0 + CL ) 2 gm CRITICAL = 4 × 40 × 1000 × (2 × π × 12.288 × 10 6 ) 2 × (7 × 10 -12 + 8 × 10 -12 ) 2 = 0.86
```

The gain of the crystal oscillator circuit in the ADE9153A (gm) provided in the data sheet is more than 5× gm CRITICAL; therefore, there is sufficient margin to start up this crystal.

## Load Capacitor Calculation

Crystal manufacturers specify the combined load capacitance across the crystal, CL. The capacitances in Figure 9 are described as follows:

-  CP1 and CP2 are parasitic capacitances on the clock pins formed due to printed circuit board (PCB) traces.
-  CIN1 and CIN2 are internal capacitances of the CLKIN pin and CLKOUT pin, respectively.
-  CL1 and CL2 are selected load capacitors to obtain the correct combined CL value for the crystal.

CIN1 and CIN2 are 4 pF each, as shown in the ADE9153A data sheet. To find the values of CP1 and CP2, measure the capacitance on each of the clock pins of the PCB, CLKIN and CLKOUT, respectively, with respect to the AGND pin. If the measurement is performed after soldering the IC to the PCB, subtract the 4 pF internal capacitance of the clock pins to find the actual value of the parasitic capacitance on each crystal pin.

To select the appropriate capacitance value for the ceramic capacitors, calculate CL1 and CL2 from the following equation:

<!-- formula-not-decoded -->

Select CL1 and CL2 such that the total capacitance on each clock pins is

<!-- formula-not-decoded -->

Calculate the values of CL1 and CL2 using Equation 1 and Equation 2.

## Load Capacitor Calculation Example

If a crystal with a load capacitance specification of 18 pF is selected and the measured parasitic capacitances from the PCB traces are CP1 = CP2 = 2 pF, Equation 1 implies that

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Assuming that CL1 = CL2, to satisfy Equation 2,

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Based on this example, 30 pF ceramic capacitors are selected for CL1 and CL2.

## POWER MANAGEMENT

## POWER-ON SEQUENCE

After power is applied to the VDD pin of the ADE9153A, the power-on sequence is initiated. If the RESET pin is high, the AVDD, DVDD, and VDDOUT2P5 low dropout regulators (LDOs) are turned on when VDD reaches 2.4 V to 2.6 V . If the RESET pin is low, the LDOs are not turned on. The LDOs are arranged sequentially and a clamp limits the current used to charge the AVDD, DVDD, and VDDOUT2P5 LDOs to 23 mA per LDO. The AVDD LDO powers up first, then the DVDD LDO powers up 1 ms later, and lastly, the VDDOUT2P5 LDO powers up 1 ms later.

When AVDD, DVDD, and VDDOUT2P5 are all above 1.3 V to 1.5 V , and VDD is above 2.4 V to 2.6 V , a 20 ms timer starts and allows additional time for the supplies to achieve their normal potentials (with VDD between 2.97 V and 3.63 V , AVDD at 1.9 V , DVDD at 1.7 V , and VDDOUT2P5 at 2.5 V). After this timer elapses, the crystal oscillator starts.

The RSTDONE interrupt is triggered 26 ms after the crystal oscillator starts, bringing the IRQ pin low and setting the RSTDONE bit in the status register. The RSTDONE bit being set indicates to the user that the ADE9153A finished the powerup sequence. The user can then configure the IC via the serial peripheral interface (SPI). After configuring the device, write the run register to start the DSP so that it starts making measure- ments. Note that Address 0x000 through Address 0x0FF and Address 0x200 through Address 0x61A are restored to their default values during power-on. Address 0x200 through Address 0x3FF are cleared within 500 µs from when the run register value changes from 0x0000 to 0x0001.

## BROWNOUT DETECTION

Power-on reset (POR) circuits monitor the VDD, AVDD, DVDD, and VDDOUT2P5 supplies. If AVDD, DVDD, or VDDOUT2P5 drops below 1.3 V to 1.5 V , or if VDD drops below 2.4 V to 2.6 V , the IC is held in reset and the power-on sequence begins again, waiting until AVDD, DVDD, and VDDOUT2P5 are above 1.3 V to 1.5 V and VDD is above 2.4 V to 2.6 V before starting the 20 ms POR timer. An RSTDONE interrupt on the IRQ pin indicates when the ADE9153A can be reinitialized via the SPI.

## RESET

If the RESET pin goes low for 1 µs, or if the SWRST bit is set in the CONFIG1 register to initiate a software reset, the AVDD, DVDD, and VDDOUT2P5 LDOs are turned off. The power-on sequence resumes from the point where the AVDD, DVDD, and VDDOUT2P5 LDOs are turned on (see the Power-On Sequence section for details).

Figure 10. ADE9153A Power-On Sequence

<!-- image -->

## m SURE ENABLED FEATURES

The ADE9153A offers m Sure autocalibration, enabling the meter to perform calibration on the currents and voltage channels automatically without the use of a reference meter. Autocalibration features two main components explained in this section that dictate the performance: absolute accuracy and the speed of convergence. Use the information in this section together with the information in the ADE9153A data sheet.

## m SURE TERMINOLOGY

## Speed of Convergence

The speed of convergence is the time it takes for m Sure to reach a certain level of accuracy. This speed, or time required, is logarithmically proportional to the required accuracy. In other words, if a greater accuracy is required in the m Sure autocalibration, the time required increases logarithmically.

Similarly, the speed is related to the power mode in which m Sure is being run; the lower the power mode, the slower the speed of convergence. The speed of convergence determines the time it takes to complete the autocalibration reaching a certain specified accuracy.

## Absolute Accuracy

Absolute accuracy takes into account the accuracy of the m Sure reference . The speed of convergence to reach this accuracy depends on the time of an m Sure autocalibration run. The longer the time of an m Sure autocalibration run, the greater the accuracy.

## Certainty of Estimation (CERT)

The certainty of the m Sure estimation, CERT, which is also referred to as certainty, is a metric of the precision of the m Sure measurement. This certainty is displayed as a percentage; the lower the value, the more confidence there is in the estimation value.

## Conversion Constant (CC)

The conversion constant (CC) is the value that m Sure returns when estimating the transfer function of the sensor and front end. This value is in units of A/code or V/code, depending on which channel the estimation occurs.

## AUTOCALIBRATION USING m SURE

The ADE9153A performs autocalibration of the meter when an accurate source or reference meter is not required. Because the m Sure technology is able to find the CC of each channel, the meter can be gain calibrated with the only requirement being that the meter is powered.

After the meter is powered, the autocalibration feature can be run on each channel sequentially using the MS\_ACAL\_

CFG register to enable a run on one channel at a time. Each channel can then be run for a set amount of time. After the runs on each channel are finished, the certainty of the measurements are confirmed with the MS\_ACAL\_xCERT registers. Then, the MS\_ACAL\_xCC register can be used to calculate an xGAIN value to calibrate the meter.

Use the following procedure to properly run m Sure autocalibration on a channel (ensure that the meter is properly set up with all default values before performing a run):

1. Check the MS\_SYSRDYP bit in the MS\_STATUS\_CURRENT register. This bit is set if the system is ready to run. Do not run the system if this bit is not set.
2. Configure the MS\_ACAL\_CFG register with the correct channel and power mode in which to run.
- a. Set only one bit from the AUTOCAL\_AI, AUTOCAL\_BI, or AUTOCAL\_AV registers, depending on the channel being checked.
- b. Set ACALMODE\_AI and ACALMODE\_BI based on the power mode being run; normal mode is recommended.
- c. Set ACAL\_RUN and ACAL\_MODE to tell the system to run with the settings previously described.
3. Either wait for a set amount of time based on the specifications in the ADE9153A data sheet, or monitor the appropriate MS\_ACAL\_xCERT register until it drops to an appropriate level. This CERT register gives a value in ppm based on the absolute uncertainty in the CC measurement. The MS\_READY bit in the MS\_STATUS\_IRQ register indicates when the CC and CERT registers update during a run of m Sure.
4. When the time or desired certainty is met, stop the run by writing MS\_ACAL\_CFG to 1.
5. Read the results from the MS\_ACAL\_xCC and MS\_ACAL\_ xCERT registers to obtain the CC of that channel and the certainty in that reading.
6. Repeat Step 1 through Step 5 for all channels that must be calibrated.
7. Before starting another run on any channel, ensure that either the MS\_SYSRDYP bit in the MS\_STATUS\_CURRENT register is set, or the MS\_SYSRDY bit in the MS\_STATUS\_ IRQ register is triggered to indicate that a new run is ready to start.
8. After autocalibration runs on the desired channels, take the MS\_ACAL\_AICC, MS\_ACAL\_BICC, and MS\_ACAL\_AVCC values and find the scale factor between the measured CC values and the target CC for the meter. Then, apply that scale factor to the xGAIN register for the appropriate channel.

## MEASUREMENTS CURRENT CHANNEL MEASUREMENT UPDATE RATES

Table 2 indicates the registers that hold current channel measurements and the rate at which they update.

Table 2. Current Channel Measurement Update Rates

| Register Name | Description | Update Rate |
| - | - | - |
| AI_WAV | Instantaneous current onCurrent ChannelA | f DSP =4kSPS |
| BI_WAV | Instantaneous current onCurrent ChannelB | f DSP =4kSPS |
| AIRMS | Filter-based totalrms of IA | f DSP =4kSPS |
| BIRMS | Filter-based totalrms of IB | f DSP =4kSPS |
| IPEAK | Peak current channel sample; see the Peak Detection section | f DSP =4kSPS |
| ANGL_x_x | Voltage to current or current to current phase angle; see the Angle Measurement section | CLKIN/24= 512 kSPS |

The current channel ADC waveforms can be sampled at 4 kSPS, following a sinc4 filter and an infinite impulse response (IIR), low-pass filter. Gain and phase compensation are applied, creating the AI\_WAV and BI\_WAV instantaneous current waveforms that update at 4 kSPS. The AI\_WAV and BI\_WAV waveforms are used for total active power, IRMS, VA, and fundamental VAR calculations. Angle measurements indicate the time between the current channel zero crossings and the voltage channel zero crossings, with the results being updated at 512 kHz in the ANGL\_AV\_AI and ANGL\_AI\_BI registers.

## Current Channel Gain, AIGAIN and BIGAIN

There are many sources of gain error in an energy metering system. The current sensor (current transformer, burden resistors, and shunts) may introduce some gain error. There is device to device gain error in the ADE9153A device itself and the voltage reference may have some variation (see the ADE9153A data sheet for the device specifications).

The ADE9153A provides a current gain calibration register so that each metering device has the same current channel scaling.

Table 3. HPF Corner Gain with 50 Hz Input Signal

The current channel gain varies with xIGAIN, as shown in the following equation:

<!-- formula-not-decoded -->

Use this equation to calculate the xIGAIN value for a given current channel gain:

<!-- formula-not-decoded -->

The current channel gain can be positive or negative.

For example, to gain the current channel up by 10% to 1.1,

<!-- formula-not-decoded -->

To gain the current channel down by 10% to 0.9,

<!-- formula-not-decoded -->

It is also possible to use the current channel gain register to change the sign of the current channel, which can be useful if the current sensor is installed backwards. To compensate for this backward installation, use a current channel gain value of -1.

xIGAIN = round((-1 - 1) × 2 27 = -268435456 = 0xF000\_0000

For a given phase,

| Current Channel Gain × Voltage Channel Gain × Power Gain | ≤ 3.75

## High-Pass Filter (HPF)

A high-pass filter (HPF) is provided to remove dc offsets for accurate rms and energy measurements.

The ADE9153A HPF on the current channel and voltage channel is enabled by default. Disable the filter by writing Bit 0 (HPFDIS) in the CONFIG0 register to one.

It is recommended to leave the HPF enabled to achieve the metering performance listed in the specifications in the ADE9153A data sheet.

The HPF corner is selectable using the HPF\_CRN bits in the CONFIG2 register (see Table 3).

| HPF_CRN | f -3 dB (Hz) | HPF Gain | SettlingTime to 1%for DCStep (sec) | SettlingTime to 0.1% for DCStep (sec) |
| - | - | - | - | - |
| 0 | 38.695 | 0.8 | 0.0178 | 0.0268 |
| 1 | 19.6375 | 0.94 | 0.0363 | 0.0544 |
| 2 | 9.895 | 0.99 | 0.0731 | 0.1097 |
| 3 | 4.9675 | 1.00 | 0.1468 | 0.2202 |
| 4 | 2.49 | 1.00 | 0.2942 | 0.4412 |
| 5 | 1.2475 | 1.00 | 0.5889 | 0.8833 |
| 6 (Default) | 0.625 | 1.00 | 1.1784 | 1.7675 |
| 7 | 0.3125 | 1.00 | 2.3573 | 3.5359 |

## [UG-1247](http://www.analog.com/ADE9153A?doc=ADE9153A-Technical-Reference-Manual-UG-1247.pdf)

## Digital Integrator

A digital integrator is included to allow interfacing to a di/dt current sensor, also known as a Rogowski coil. The integrator is only available on Current Channel B and no m Sure features are available for use with a Rogowski coil as the current sensor.

The di/dt sensor output increases by 20 dB/decade over the frequency range. To compensate for this increase, the digital integrator applies -20 dB/decade gain with a phase shift of approximately -90°.

A second-order antialiasing filter is required to avoid noise aliasing back in the band of interest when the ADC is sampling.

To enable the digital integrator on Current Channel B, set the INTEN\_BI bit in the CONFIG0 register.

## Phase Compensation

The ADE9153A phase compensation uses a digital filter to achieve a phase adjustment of ±0.001°. This high resolution improves the total active energy and reactive energy performance at low power factors. Both Current Channel A and Current Channel B have a phase compensation register to correct for phase error.

The phase calibration range is -15° to +4.5° at 50 Hz.

To achieve this phase compensation, the voltage channel is delayed by one 4 kSPS sample, 4.5° at 50 Hz.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The current channel is then delayed by a digital filter, according to the value programmed in the APHASECAL register. The resulting phase correction depends on the value in the APHASECAL register. The following equation gives the phase correction between the input current and voltage after the combined voltage and current delays. In the following formula, phase correction is positive to correct a current that lags the voltage, and phase correction is negative to correct a situation in which the current leads the voltage, a scenario commonly seen with a current transformer:

Phase Correction (Degrees) =

<!-- formula-not-decoded -->

where ω = 2 × π × f LINE / fDSP .

Calculate the xPHASECAL register value from the desired phase correction according to the following equation:

<!-- formula-not-decoded -->

For example, if fLINE = 50 Hz, fDSP = 4 kHz, and the current leads the voltage by 0.1°, then phase correction = -0.1°. Write xPHASECAL = 0xFFE9 7889 to correct for this phase difference.

<!-- formula-not-decoded -->

-1476471 = 0xFFE9\_7889

<!-- image -->

CURRENT LEADS VOLTAGE BY UP TO 15°

PHASE COMPENSATION = -15°

16535-010

Figure 11. Phase Compensation Example for a Current Transformer Where the Current Leads the Voltage

<!-- image -->

Figure 12. Phase Compensation Example for a Current Transformer Where the Current Lags the Voltage

Using the following equation, it can be seen that at 60 Hz, the voltage channel delay is 5.4°:

<!-- formula-not-decoded -->

This result leads to a phase calibration range of -15° to +5.4° at 60 Hz.

## Voltage Channel Measurements

Table 4 indicates the registers that hold voltage channel measurements and the rate at which they update.

Table 4. Voltage Channel Measurement Update Rates

| RegisterName | Description | UpdateRate |
| - | - | - |
| AV_WAV | Instantaneous voltageonthe voltage channel | f DSP =4kSPS |
| AVRMS | Filtered-based totalrmsof the voltage channel | f DSP =4kSPS |
| VPEAK | Peak current channel sample; see the Peak Detection section | f DSP =4kSPS |
| APERIOD | Line period measurement onthe voltage channel | f DSP =4kSPS |
| ANGL_Ax_xI | Voltage to current or current to current phase angle; see the AngleMeasurement section | CLKIN/24= 512 kSPS |

## Voltage Channel Gain

The AVGAIN register calibrates the voltage channel of each phase. The AVGAIN register has the same scaling as the AIGAIN register. See the Current Channel Gain, AIGAIN and BIGAIN section for the relevant equation.

## FULL-SCALE CODES

Table 5 provides the expected codes when the ADC inputs are at full scale with the PGA gain set to 1.

Table 5. Full-Scale ADC Codes

| Parameter | Output Code |
| - | - |
| AV_WAV at 4 kSPS | 74,565,404 |
| IRMS | 52,725,703 |
| VRMS | 26,362,852 |
| TotalWATT andVA | 10,356,306 |
| FundamentalVAR | 10,356,306 |
| Fast IRMS½ | 52,725,703 |
| FastVRMS½ | 26,362,852 |

## POWER AND FILTER-BASED RMS MEASUREMENT ALGORITHMS

## Filter-Based Total RMS

The ADE9153A offers current and voltage rms measurements calculated by squaring the input signal, low-pass filtering, and then taking the square root of the result.

The low-pass filter, LPF2, extracts the rms value, attenuating harmonics of a 50 Hz or 60 Hz fundamental by at least 64 dB so that, at full scale, the variation in the calculated rms value is small (±0.064% error). The rms reading variation increases as the input signal decreases because the noise in the measurement increases.

Note that the xRMS register does not read 0 with the IAx, IBx, and VAx inputs shorted together.

The filter-based rms has a bandwidth of 1.6 kHz.

The rms calculations, one for each channel (AIRMS, BIRMS, and AVRMS) are updated every 4 kSPS.

The xIRMS value at full scale is 52,725,703 (decimal). The AVRMS value at full scale is 26,362,852 (decimal). The full scale is a function of the PGA gain on the current channels.

<!-- formula-not-decoded -->

For high performance at small input signals below 3000:1, it is recommended to calibrate the offset of this measurement using the xRMS\_OS register. It is recommended to calibrate the offset at the smallest input signal that requires good performance; do not calibrate this measurement with zero input signal.

The following equation indicates how the xRMS\_OS register value modifies the result in the xRMS register.

<!-- formula-not-decoded -->

where xxRMS0 is the initial xRMS register value before offset calibration.

For example, if the expected AIRMS at 1000:1 is 52,725,703/ 1000 = 52,725 (decimal), and the AIRMS register reading is 53280 (decimal), the offset calibration register is

<!-- formula-not-decoded -->

Table 6 shows the rms settling time to 99% of full scale for a 50 Hz signal.

## Table 6. RMS Settling Time

| Configuration | RMSSettlingTime,Full Scale=99%(sec) |
| - | - |
| Integrator On(Current Channel B), HPF On, and LPF2 On | 1.09 |
| IntegratorOff,HPFOn,andLPF2On | 0.96 |

## Total Active Power

Total active power is commonly used for billing purposes and includes power on the fundamental and on the harmonics.

The total active power on each phase is calculated by first multiplying the xI\_WAV and xV\_WAV waveforms. Then, the result is low-pass filtered, unless the DISAPLPF bit in the CONFIG0 register is equal to 1. Finally, the APGAIN is applied to perform a gain correction and the AWATT\_OS value is applied to correct the watt offset.

Figure 13 shows the relationship between the current (I) and voltage (V) input signals, as well as the instantaneous active power and low-pass filtered active power, assuming that I and V are at full scale with only the fundamental present and a power factor of 1.

If the DISAPLPF bit in the CONFIG0 register is equal to 1, AWATT reflects the instantaneous active power; if DISAPLPF is equal to 0, AWATT reflects the low-pass filtered active power, assuming APGAIN = 0 and AWATTOS = 0 (see Figure 13).

Figure 13. Instantaneous Active Power and Low-Pass Filtered Active Power at a Power Factor of 1

<!-- image -->

The low-pass filter, LPF2, extracts the total active power, attenuating harmonics of a 50 Hz or 60 Hz fundamental by 64 dB so that, at full scale, the variation in the low-pass filtered active power is very small, ±0.062%.

The resulting AWATT signal has an update rate of 4 kSPS and a bandwidth of 1.6 kHz.

The APGAIN register has the same scaling as the AIGAIN register. AWATT\_OS has the same scaling as AWATT. AWATT can be calibrated using the energy or power registers. When using the power registers, AWATT\_OS is calculated using the following equation:

<!-- formula-not-decoded -->

The AWATT value with full-scale inputs and no gain is 10,356,306. Note that AFVAR and AVA have the same scaling; therefore, the same equation can be used for all three offsets.

<!-- formula-not-decoded -->

where:

AWATT\_FULL\_SCALE is the nominal AW ATT value with fullscale inputs, 10,356,306.

x is the smallest power level to calibrate. For example, to calibrate the energy at 10,000 from full scale, x = 10,000.

<!-- formula-not-decoded -->

## Technical Reference Manual

Then, each bit in the AWATTOS register can correct an error of 0.05% at 10,000:1. In most applications, the total active power performance with small inputs is sufficient with AW ATTOS at zero.

Table 7 shows the settling times for total active power for a 50 Hz signal.

Table 7. Total Active Power Settling Time

|  | Total Active PowerSettlingTime(sec) | Total Active PowerSettlingTime(sec) |
| - | - | - |
| Configuration | FullScale=99% | FullScale=99.90% |
| HPFOnandLPF2On | 0.85 | 1.2 |
| HPFOnandLPF2Off | 0.06 | 0.66 |

## Fundamental Reactive Power

Fundamental reactive power gives only the reactive power at the fundamental frequency of the signal. The current channel, AI\_WAV, is shifted by 90° at the fundamental. This signal is then multiplied by the voltage waveform, AV\_WAV . The result is then low-pass filtered, unless the DISRPLPF bit in the CONFIG0 register is set to 1. Finally, the APGAIN value is applied to perform a gain correction, and the AFVAR\_OS value is applied to correct the VAR offset. In most applications, the fundamental reactive power performance with small inputs is sufficient with AFVAR\_OS at zero. AFVAR\_OS has the same scaling as AFVAR; see the Total Active Power section to understand how to calculate this register value. Table 8 shows the settling times for total reactive power for a 50 Hz signal.

16535-013

Figure 14. Fundamental Reactive Power, AFVAR

<!-- image -->

Table 8. Fundamental Reactive Power Settling Time

|  | Total Reactive PowerSettlingTime(sec) | Total Reactive PowerSettlingTime(sec) |
| - | - | - |
| Configuration | Full Scale=99% | FullScale=99.90% |
| HPFOnandLPF2On | 0.86 | 1.11 |

For this fundamental measurement to work correctly, initialization of the network frequency and of the nominal voltage measured in the voltage channel is required. The SELFREQ bit in the ACCMODE register selects whether the system is 50 Hz or 60 Hz. For a 50 Hz system, clear the SELFREQ bit; for a 60 Hz system, set the SELFREQ bit to 1. The SELFREQ selection must be made prior to writing the run register to 1.

The VLEVEL register indicates the nominal value of the voltage channel. Calculate VLEVEL according to the following equation:

<!-- formula-not-decoded -->

where x is the dynamic range of the nominal input signal with respect to full scale.

After configuring these two parameters, SELFREQ and VLEVEL, the ADE9153A tracks the fundamental line frequency within ±5 Hz of the 50 Hz or 60 Hz frequency selected in SELFREQ. If a larger frequency range than ±5 Hz is required in the application, monitor the line period, xPERIOD, and change the SELFREQ selection accordingly. The run register must be set to zero before changing the SELFREQ setting and must then be set to one again.

The fundamental reactive power at a power factor of 0 has a similar ripple to the total active power at a power factor of 1 (see Figure 13).

The resulting AFVAR signal has an update rate of 4 kSPS and a bandwidth of 1.6 kHz.

## Total Apparent Power

Apparent power is generated by multiplying the current rms measurement, AIRMS, by the corresponding voltage rms, AVRMS, and then applying a gain correction, APGAIN. The result is stored in the AVA register. Note that the offset of the total apparent power calculation is performed by calibrating the AIRMS and AVRMS measurements, using the AIRMS\_OS and AVRMS\_OS registers; see the Filter-Based Total RMS section for more information on the rms calculation.

The resulting AVA signal has an update rate of 4 kSPS and a bandwidth of 1.6 kHz.

In some applications, if there is a tamper detected on the voltage channel inputs, it is desirable to accumulate the apparent energy assuming that the voltage is at a nominal level. The ADE9153A offers a register, VNOM, that can be set to a value to correspond to, for example, 240 V rms. If the VNOMA\_EN bit in the CONFIG0 register is set, VNOM is multiplied by AIRMS when calculating AVA.

Table 9 shows the settling times for total apparent power for a 50 Hz signal.

Table 9. Total Apparent Power Settling Time

| Configuration | TotalApparentPowerSettlingTime, FullScale=99%(sec) |
| - | - |
| HPFOnandLPF2On | 0.96 |

## ENERGY MEASUREMENTS OVERVIEW

Figure 15. Power and Energy Calculations from the AI\_WAV and AV\_WAV Waveforms

<!-- image -->

Figure 15 shows how AI\_WAV and AV\_WAV are used to calculate rms and power calculations and how these results are accumulated into the AWATTHR and AWATT\_ACC registers, as well as the CFx pulse outputs.

## Energy Measurements Update Rate

Instantaneous power measurements, including AW ATT, AV A, and AFVAR, update at a rate of fDSP = 4 kSPS.

These measurements are accumulated into power measurements in the AWATT\_ACC register, which updates at a user defined interval of up to 1 sec, depending on the selection in the PWR\_TIME register.

Energy measurements update every fDSP = 4 kSPS by default and can store up to 106 sec of accumulation at full scale. Alternatively, these registers can be set into a different accumulation mode in which they update after a user defined number of line cycles or samples.

The power factor measurement updates every 4096/4 kSPS = 1.024 sec.

The RMS\_OC measurements update every ½ line cycle (10 ms at 50 Hz).

The SELFREQ bit in the ACCMODE register defines the network being used.

Table 10. Watt Related Register Update Rates

| RegisterName | Description | UpdateRate |
| - | - | - |
| AWATT | Low-pass filtered total active power | 4 kSPS |
| AWATT_ACC | Accumulated total activepower | AfterthePWR_TIME4kSPS samples, from 500 µs to 2.048 sec |
| AWATTHR | Accumulated total active energy | According to the settings in EP_CFG and EP_TIME; holds up to 211 sec of energy at full scale |
| APF | Power factor 1 | Every 1.024 sec |

## ENERGY ACCUMULATION

Figure 16. AWATT Accumulation into Energy and Power, Using No Load Threshold and with Signed Accumulation Mode

<!-- image -->

Figure 16 shows how AWATT is accumulated in the AWATTHR\_ HI, AWATTHR\_LO, and AWATT\_ACC registers. A no load threshold is applied and the energy is checked to determine whether to accumulate the AWATT sample into the internal energy accumulator. The internal energy accumulator is either added to the AWATTHR register or overwrites it at a EGYRDY rate. Set the EGY\_PWR\_EN bit in the EP\_CFG register to run the energy and power accumulator.

## Signed Energy Accumulation Modes

## Total Active Energy Accumulation Modes

In some installations, it is desirable to bill for only positive total active energy. The ADE9153A offers a way to do this using the WATTACC[1:0] bits in the ACCMODE register. To set the total active energy accumulation and any corresponding CFx pulse output for positive energy only, write W ATTACC, Bits[1:0], to 10.

If WATTACC, Bits[1:0], is equal to zero, the energy accumulation is signed. The MSB of the AWATTHR\_HI register indicates whether the accumulated energy is negative or positive.

Other accumulation modes include absolute accumulation mode with WATTACC, Bits[1:0], equal to 01 (where the absolute value of AWATT is accumulated), and negative only accumulation mode with WATTACC, Bits[1:0], equal to 11 (where only negative active energy is accumulated).

## Reactive Energy Accumulation Modes

In some applications, because reactive energy can change frequently between positive and negative values with inductive and capacitive loads, it is desirable to bill for the absolute value of reactive energy. The ADE9153A offers a way to do this using the VARACC[1:0] bits in the ACCMODE register. To set the fundamental reactive energy register and any corresponding CFx pulse output to accumulate the absolute value of reactive energy, write VARACC[1:0] to 01.

If VARACC[1:0] is equal to zero, the fundamental reactive energy accumulation is signed. The MSB of the AFVARHR\_ HI register indicates whether the energy is negative or positive.

16535-015

Other accumulation modes offered include positive only accumulation mode with VARACC[1:0] equal to 10 and negative only accumulation mode (where only negative reactive energy is accumulated) with VARACC[1:0] equal to 11.

## No Load Detection

No load detection prevents energy accumulation due to noise when the input currents are below a given meter start current.

To determine if a no load condition is present, the ADE9153A evaluates if the accumulated energy is below a user defined threshold over a user defined time period. This no load detection is performed on a per datapath and per energy basis.

The NOLOAD\_TMR bits, Bits[7:5] in the EP\_CFG register, determine whether to evaluate the no load condition over 64 samples to 4096 samples, 64/4 kSPS= 16 ms to 1024 ms, by writing to the bits in the EP\_CFG register (see Table 11). No load detection is enabled by default, over the minimum time of 64/4 kSPS = 16 ms. No load detection is disabled when the NOLOAD\_TMR bits, Bits[7:5] in the EP\_CFG register, are equal to 111 (binary).

Table 11. No Load Condition Evaluation Time

| NOLOAD_TMR, Bits[7:5] | Samples Over Which to EvaluateaNo Load Condition | Time OverWhichNo Load Detection is Evaluated |
| - | - | - |
| 0 | 64 | 16 ms |
| 1 | 128 | 32 ms |
| 2 | 256 | 64 ms |
| 3 | 512 | 128 ms |
| 4 | 1024 | 256 ms |
| 5 | 2048 | 512 ms |
| 6 | 4096 | 1024 ms |
| 7 | No load disabled | No load disabled |

The user defined no load thresholds are written to the ACT\_ NL\_LVL, REACT\_NL\_LVL, and APP\_NL\_LVL registers. The ACT\_NL\_LVL register sets the no load threshold for the total active energy. Correspondingly, the REACT\_NL\_LVL register sets the no load threshold for the fundamental reactive energy, and the APP\_NL\_LVL register sets the no load threshold for the total apparent energy.

The no load thresholds are calculated according to the following equation:

<!-- formula-not-decoded -->

## where:

AWATT\_FULL\_SCALE is the nominal AWATT value with fullscale inputs, 10,356,306. Note that FV AR and V A have the same scaling; therefore, the same value can be used for all three thresholds.

x is the desired no load input power level. For example, to set the no load threshold to zero out energy below 50,000 from full scale, x = 50,000 in the previous equation.

Then, for a 50,000:1 no load threshold level, x\_NL\_LVL is 0x6790.

<!-- formula-not-decoded -->

When a phase is in no load, every fDSP = 4 kSPS, and zero energy is accumulated into the energy registers and CFx accumulation.

Note that the x\_ACC registers are not affected by no load detection. Even when in no load, any power calculated in the respective AWATT, AFVAR, and AVA registers is accumulated into the corresponding x\_ACC register every fDSP = 4 kSPS.

## No Load Indications

The PHNOLOAD register indicates whether each phase of energy is in no load. For example, the AW ATTNL (Bit 0), AV ANL (Bit 1), and AFVARNL (Bit 2) bits in the PHNOLOAD register indicate whether the total active energy, total apparent energy, or fundamental reactive energy are in no load. If a bit is set, it indicates that the energy is in no load; if it is clear, the phase is not in no load.

The user can enable an interrupt to occur when one of the energy no load status changes, either going into or out of no load. There is an interrupt enable bit for each type of energy. Set the FVARNL bit, VANL bit, and WATTNL bit in the status register to enable an interrupt on IRQ when fundamental VAR, total VA, and total watt no load changes status.

Figure 17 shows what occurs when the AWATT, low-pass filtered watt value goes above the user configured no load threshold and then back down below it again. The same concept applies to all of the energy values (fundamental VAR and total VA) with the corresponding REACT\_NL\_LVL and APP\_NL\_LVL no load thresholds.

Figure 17. No Load Detection and Indication

<!-- image -->

## Energy Accumulation Details

## Internal Energy Register Overflow Rate

There are 42-bit, internal signed energy accumulators for each energy accumulation, as shown in Figure 16. These accumulators update at a rate of fDSP = 4 kSPS. The following equation shows how to calculate the time until the internal accumulator overflows with full-scale inputs and all digital gain and offset factors at zero, where AWATT\_AT\_FULL\_SCALE refers to the nominal AWATT value with full-scale inputs.

Maximum Internal Energy Accumulator Time (sec) =

<!-- formula-not-decoded -->

For example, with AIGAIN, AVGAIN, APGAIN, and AWATTOS all equal to zero, the Phase A total active energy has a digital gain of 1. Then, the Phase A total active energy accumulated in the internal accumulator overflows in 26.5 sec with the nominal full-scale AWATT value of 10,356,306.

Maximum Internal Energy Accumulator Time (sec) = 26.5 sec 4000 20,712,612 2 41          

## User Energy Register Update Rate, EGYRDY

As shown in Figure 16, the internal energy accumulator is latched onto a user accessible energy register, or is added to the user accessible register at a rate of EGYRDY. Figure 18 further describes how the EGYRDY update rate is generated.

The EGYRDY update rate occurs after EGY\_TIME + 1 fDSP samples or EGY\_TIME + 1 half line cycles, according to the EGY\_TMR\_MODE bit in the EP\_CFG register.

If EGY\_TMR\_MODE is zero, the internal energy register accumulates for EGY\_TIME + 1 samples at 4 kSPS. This mode is called sample-based accumulation.

<!-- formula-not-decoded -->

The EGY\_TIME[12:0] register allows up to (8191 + 1) = 8192 samples to be accumulated, which corresponds to 8192/ 4000 = 2.048 sec if EGY\_TMR\_MODE is equal to zero.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

If EGY\_TMR\_MODE is 1, the internal energy register accumulates for EGY\_TIME + 1 half line cycles at 4 kSPS. This mode is called half line cycle-based accumulation. In this mode, the zero-crossing source to monitor is set by the ZX\_SEL bits in the ZX\_LP\_SEL register, as shown in Figure 18.

Internal Energy Accumulation Time (sec) =

<!-- formula-not-decoded -->

With a 50 Hz line frequency, the zero-crossing interrupt rate is 100 Hz; therefore, the maximum accumulation time is 81.92 sec with EGY\_TIME equal to 0x1FFF, 8191 (decimal):

<!-- formula-not-decoded -->

Note that the internal energy register overflows in 13.3 sec with full-scale inputs; therefore, EGY\_TIME must be set lower than 1329 (decimal) to prevent overflow when EGY\_TMR\_MODE is 1.

Figure 18. EGYRDY and PWRRDY Update Rate

<!-- image -->

16535-017

## Reloading or Accumulating the User Energy Register

When the EGYRDY event occurs, the internal energy accumulation is either directly loaded into the AW ATTHR\_x register or is added to the existing accumulation based on the state of the EGY\_LD\_ACCUM bit in the EP\_CFG register. The internal energy register is reset and starts counting again from zero.

If EGY\_LD\_ACCUM = 0, the internal energy register is added to the user accessible energy register. If EGY\_LD\_ACCUM = 1, the internal energy register overwrites the user accessible energy register.

## User Energy Register Overflow Rate

The energy registers in the ADE9153A are signed and 45 bits wide, split between two 32-bit registers, as shown in Figure 19. These accumulators update at a rate according to EGYRDY, as described in the User Energy Register Use Models section. The following equation shows how to calculate the time until the user accessible accumulator overflows with full-scale inputs and all digital gain and offset factors at zero, where AWATT\_ AT\_FULL\_SCALE refers to the nominal AWATT value with full-scale inputs. For this example, assume that the internal energy register is updating at every fDSP = 4 kSPS sample.

Maximum Internal Energy Accumulator Time (sec) =

<!-- formula-not-decoded -->

For example, with AIGAIN, AVGAIN, APGAIN, and AWATTOS all equal to zero, the Phase A total active energy has a digital gain of 1. Then, the total active energy accumulated in the user accessible accumulator overflows in 212 sec with the nominal full-scale AWATT value of 10,356,306.

Maximum Internal Energy Accumulator Time (sec) =

<!-- formula-not-decoded -->

## Accessing the User Energy Registers

Each 45-bit user accessible signed energy accumulator is divided into two registers: a register containing the 32 most significant bits, AWATTHR\_HI, and a register containing the 13 least significant bits, AWATTHR\_LO, as shown in Figure 19.

Figure 19. Internal Energy Register to AWATTHR\_HI and AWATTHR\_LO

<!-- image -->

The expected user energy accumulation can be calculated according to the following equation, based on the average AWATT value:

User Energy Accumulation = AWATT × ( EGY\_TIME + 1)

Then, AWATTHR\_HI contains the 32 most significant bits, which can be calculated by rounding the following equation down to the nearest whole number:

AWATTHR\_HI = round down( User Energy Accumulation × 2 -13 )

The 13 LSBs of the user energy accumulation are stored in the AWATTHR\_LO register.

## Read User Energy Register with Reset

If the RD\_RST\_EN bit is set in the EP\_CFG register, its contents are reset when a user accessible energy register is read.

For example, if AW ATTHR\_HI is read, the AW ATTHR\_HI register value goes to zero. The AWATTHR\_LO register contents are not modified.

## User Energy Register Use Models

There are three main use models for energy accumulation:

-  Read energy register with reset.
-  Accumulate energy over a defined number of line cycles.
-  Accumulate energy over a defined number of samples.

To read the energy register with reset, use the following settings:

-  Configuration register settings:
-  EP\_CFG register, EGY\_LD\_ACCUM bit = 0.
-  EP\_CFG register, EGY\_TMR\_MODE bit = 0.
-  EP\_CFG register, RD\_RST\_EN bit = 1.
-  EP\_CFG register, EGY\_PWR\_EN bit = 1.
-  EGY\_TIME register = 1.
-  For the output, use only the AWATTHR\_HI register, which has enough resolution for most applications. The AWATTHR\_LO register is maintained and accumulated and does not need to be read by the user.
-  The maximum time before reading AWATTHR\_HI to prevent overflow with full-scale inputs is 212 sec.

To accumulate energy over a defined number of half line cycles, use the following configuration register settings:

-  EP\_CFG register, EGY\_LD\_ACCUM bit = 1.
-  EP\_CFG register, EGY\_TMR\_MODE bit = 1.
-  EP\_CFG register, RD\_RST\_EN bit = 0.
-  EP\_CFG register, EGY\_PWR\_EN bit = 1.
-  EGY\_TIME register = desired number of half line cycles.

To accumulate energy over a defined number of half line cycles, use the following output settings:

-  The AWATTHR\_HI register has enough resolution for most applications.
-  To maintain perfect synchronization with the CFx pulse output, the AWATTHR\_LO register must be read as well, because it is cleared at every EGYRDY cycle.

The maximum time before reading AWATTHR\_HI to prevent overflow with full-scale inputs is 26.5 sec.

To accumulate energy over a defined number of samples, use the following configuration register settings:

-  EP\_CFG register, EGY\_LD\_ACCUM bit = 1.
-  EP\_CFG register, EGY\_TMR\_MODE bit = 0.
-  EP\_CFG register, RD\_RST\_EN bit = 0.
-  EP\_CFG register, EGY\_PWR\_EN bit = 1.
-  EGY\_TIME register = desired number of samples.

To accumulate energy over a defined number of samples, use the following output settings:

-  The AWATTHR\_HI register has enough resolution for most applications.
-  To maintain perfect synchronization with the CFx pulse output, the AWATTHR\_LO register must be read as well, because it is cleared at every EGYRDY cycle.

The maximum time before reading AWATTHR\_HI to prevent overflow with full-scale inputs is 26.5 sec.

## Digital to Frequency Conversion-CFx Output

Many electricity meters are required to provide a pulse output proportional to the energy being accumulated, with a given pulse per kW meter constant.

The ADE9153A includes two pulse outputs that are proportional to the energy accumulation, in the CF1 and CF2 output pins.

## Energy and Phase Selection

The CFxSEL[2:0] bits in the CFMODE register select the type of energy to output on the CFx pins, including total watt, fundamental VAR, and total VA. Then, the TERMSELx bits in the COMPMODE register select which energies to include in the CF output.

For example, with the CFMODE register, CF1SEL[2:0] bits = 000 and the COMPMODE register, TERMSEL1[2:0] bits = 111, CF1 indicates the total watt output.

## Configuring the Maximum CFx Pulse Output Frequency

It is recommended to leave xTHR at the default value of 0x0010\_0000. CFxDEN can range from 2 to 65535. Configure CFxDEN to tune the CFx frequency output. The relationship between the xTHR, CFxDEN, and AWATT values is given in the following equation:

<!-- formula-not-decoded -->

Then, the maximum recommended CFx pulse output frequency is 79.012 kHz.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

## where:

fDTOF is 4.096 MHz. AWATT is the value at full scale, 10,356,306. xTHR is 0x0010\_0000. CFDEN is 2.

## Configuring the CFx Pulse Width

The pulse width is determined by the CFx\_LT bit in the CF\_LCFG register and the CF\_LTMR register value.

With CFx\_LT = 0, the active low pulse width is set at 80 ms for frequencies lower than 1/(2 × 80 ms) = 6.25 Hz. For higher frequencies, the duty cycle is 50% if CFxDEN is even or (1 + 1/CFxDEN) × 50% if CFxDEN is odd.

If CFx\_LT is set to 1, the CF active low pulse width is CF\_LTMR × 6/CLKIN. The maximum CF\_LTMR is 327680 = 0x0005\_0000, which results in a 327,680/(6/CLKIN) = 80 ms pulse. CF\_LTMR must be greater than zero.

Table 12. CF Active Low Pulse Width and Duty Cycle Based on CFx\_LT and CF\_LTMR

| CFx_LT | ActiveLowPulseWidth forLowFrequencies(ms) | ActiveLowPulseWidthfor HighFrequenciesWhen CFxDENIsEven | ActiveLowPulseWidthfor HighFrequenciesWhen CFxDENIsOdd | BehaviorWhenEnteringNoLoad |
| - | - | - | - | - |
| 0 | 80 | 50% | (1+1/CFxDEN)× 50% | If CFx is low, finish current pulse, then return high |
| 1 | CF_LTMR× 6/CLKIN× 1000 | 50% | (1+1/CFxDEN)× 50% | If CFx is low, keep CFxlowuntil noload state is finished |

## CFx Pulse Sign

Some applications must record positive and negative energy usage separately. To facilitate this requirement, the CFxSIGN bits in the PHSIGN register indicate whether the sum of the energy in the last CFx pulse is positive or negative. CFxSIGN = 0 if the sum of the energy in the CFx pulse is positive, and CFxSIGN = 1 if the sum of the energy is negative.

Furthermore, the REVPCFx bits in the status register and the EVENT\_STATUS register indicate if the CFx polarity changed sign. For example, if the last CF2 pulse represents positive reactive energy, and the next CF2 pulse represents negative reactive energy, the REVPCF2 bit in the status and EVENT\_STATUS registers is set. This event can be enabled to generate an interrupt on IRQ.

## Clearing the CFx Accumulator

It may be desirable to clear out a partial CFx accumulation, for example, during the power-up and initialization process. To clear the accumulation in the digital to frequency converter and CFDEN counter, write the CF\_ACC\_CLR bit in the CONFIG1 register to 1. The CF\_ACC\_CLR bit automatically clears itself.

## Disabling the CFx Pulse Output and CFx Interrupt

To disable the CFx pulse output and keep the CFx output high, write a 1 to the CFx\_DIS bit in the CFMODE register. If the CFx output is disabled, the CFx bit in the status register is not set when a new CFx pulse is ready. Note that the REVPCFx bits, which indicate if CF pulses were positive or negative, are not affected by the CFx\_DIS setting.

## POWER ACCUMULATION

Figure 16 shows how AWATT, low-pass filtered, active power samples are accumulated to provide an accurate active power value in the AWATT\_ACC register. The sign of the total active power accumulation is monitored in the REVAPA status bit, and interrupts can be enabled if the power changes sign. There are corresponding x\_ACC accumulations for each power on each phase and REVx status bits in the status register to indicate if the power changes sign.

## Power Accumulation Details

Figure 16 shows how AWATT values are accumulated into an internal power accumulator and then are latched into the xWATT\_ACC register at a rate of PWRRDY.

PWRRDY is set after PWR\_TIME + 1 samples at 4 kSPS accumulate. Calculate the power accumulation time according to the following equation:

<!-- formula-not-decoded -->

The PWR\_TIME[12:0] register allows up to (8191 + 1) = 8192 samples to be accumulated, which corresponds to 8192/4000 = 2.048 sec:

Internal Energy Accumulation Time

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The internal power accumulator overflows at the same rate as the internal energy accumulator (see the Internal Energy Register Overflow Rate section).

## Accessing the User Power Registers

Each 42-bit, user accessible, signed power accumulator is divided into a register containing the 32 most significant bits, x\_ACC, as shown in Figure 20.

Figure 20. Internal Power Register to AWATT\_ACC

<!-- image -->

The expected user power accumulation can be calculated according to this formula, based on the average AWATT value:

User Power Accumulation = AWATT × ( PWR\_TIME + 1)

Then, expected data in the 32-bit power accumulation registers (xWATT\_ACC, xVAR\_ACC, and xVA\_ACC) can be calculated as follows:

Power accumulation register = round down( User Power Accumulation × 2 -13 )

For example, if 4000 samples of AWATT are accumulated at 4 kSPS with full-scale inputs, the expected value of AW ATT\_ACC is 0x009B\_0003:

User Power Accumulation = 20,712,612 × (3999 + 1) = 41425224691

AWATT\_ACC = round down(41425224691 × 2 -13 ) = 5056790 = 0x004D\_2916

To determine the consumption in watts, multiply xWATT\_ACC by the W/code constant: xWATT\_ACC × W/code.

Note that W/code varies with the PWR\_TIME accumulation time.

## Power Sign Detection

The REVRPA bit and REVAPA bit in the status register allow the user to monitor if the active or reactive power on any phase changed sign.

The AWSIGN and AVARSIGN bits in the PHSIGN register indicate whether the total WATT and fundamental VAR are positive or negative.

The power signs are updated at the same time as the xWATT\_ ACC register and xFVAR\_ACC register and correspond to the sign of these registers. Note that the power registers and signs are updated after the number of fDSP = 4 kSPS samples configured in the PWR\_TIME register elapses, from 500 µs to 2 sec. The power sign change indication in the REVxPx bits are updated at the same time; see the Power Accumulation Details section for more information.

The ADE9153A allows the user to accumulate total watt and fundamental VAR powers into separate positive and negative registers: PWATT\_ACC and NWATT\_ACC, PVAR\_ACC and NVAR\_ACC. This accumulation is performed by evaluating the AWATT, low-pass filtered, active power every 4 kSPS. If the AWATT value is positive, it is added to the PWATT\_ACC accumulation. If the AWATT value is negative, the absolute value is added to the NWATT\_ACC accumulation. A new accumulation from zero begins when the power update interval set in PWR\_TIMER elapses. The positive and negative total watt and total VAR from all three phases are added into the positive/negative watt and VAR accumulations.

16535-020

Figure 21. Power Accumulation and Power Sign

<!-- image -->

## POWER QUALITY MEASUREMENTS

## Zero-Crossing Detection

The ADE9153A offers zero-crossing detection on the VA, IA, and IB input signals. The zero-crossing circuit is used as the time base for line period, angle measurements, and energy accumulation using line cycle accumulation mode. AV\_WAV and xI\_WAV are the voltage and current channel waveforms processed by the DSP .

The ZX\_SRC\_SEL bit in the CONFIG0 register sets whether data going into the zero-crossing detection circuit arrives before or after the high-pass filter and phase compensation. By default, the data after phase compensation is used. Note that the highpass filter has a settling time (see Table 3) with a step change in the input; therefore, for a fast response, it is recommended to set ZX\_SRC\_SEL to search for a zero crossing before the highpass filter. If a high-pass filter is disabled with the HPFDIS bit in the CONFIG0 register equal to 1, or if the ZX\_SRC\_SEL bit in the CONFIG0 register is equal to 1, a dc offset on the input may cause the time between the negative to positive and positive to negative zero crossings (and positive to negative and negative to positive zero-crossings) to change, indicating that the zerocrossing detection does not have a 50% duty cycle.

The current and voltage signals are low-pass filtered to remove harmonics. The low-pass filter, LPF1, has a corner frequency of 85 Hz and the equation is as follows:

<!-- formula-not-decoded -->

The low-pass filter settling time is 51 samples, 51/4 kSPS, which equals 12.75 ms.

Figure 22 shows the delay between the detected zero-crossing signal and the input. Note that there is a 4.3 ms delay between the input signal zero-crossing and the zero-crossing indication, with a 50 Hz input signal. Zero crossings are generated on both negative to positive and positive to negative transitions.

Figure 22. Zero-Crossing Detection on the Voltage and Current Channels

<!-- image -->

To provide protection from noise, the voltage channel zerocrossing events (ZXVA) are not generated if the absolute value of the LPF1 output voltage is smaller than the threshold, ZXTHRSH. The current channel zero-crossing detection outputs (ZXIA and ZXIB) are active for all input signals levels.

The zero-crossing threshold, ZXTHRSH, can be calculated from the following equation:

<!-- image -->

where:

AV\_WAV at Full Scale is ±74,565,404 (decimal).

x is the dynamic range that the zero-crossing under which the zero crossing must be blocked.

LPF1\_ATTENUATION is 0.86 at 50 Hz and 0.81 at 60 Hz, the gain attenuation of the LPF1 filter.

For example, to prevent signals 100 times lower than full scale from generating a zero-crossing output, set ZXTHRSH to 78 (decimal):

<!-- formula-not-decoded -->

Additionally, to prevent false zero crossings, after a zero crossing is generated, 1 ms must elapse before the next zero crossing can be output.

## Zero-Crossing Output Rates

There are three zero-crossing detection circuits that monitor IA, IB, and V A. The zero-crossing detection circuits have two different output rates: 4 kSPS and 512 kSPS. The 4 kSPS zero-crossing signal is used to calculate the line period, sent to the ZXx bits in the status register, and is monitored by the zero-crossing timeout, phase sequence error detection, resampling, and energy accumulation functions. The 512 kSPS signal is used for angle measurements and is output on the ZX/DREADY/CF2 pin if the ZX\_OUT\_OE bit in the CONFIG1 register is equal to 1.

Table 13 indicates which zero-crossing edges (negative to positive and positive to negative) are used for each function and indicates what happens if a zero crossing is blocked because the input signal is below the user configured ZXTHRSH threshold.

The ZX/DREADY/CF2 output pin goes from low to high when a negative to positive transition is detected and from high to low when a positive to negative transition occurs. The ZX\_SEL[1:0] bits in the ZX\_LP\_SEL register select the zerocrossing output used for line cycle energy accumulation and the ZX output pin.

Figure 23. Zero-Crossing Output Rates

<!-- image -->

Table 13. Zero-Crossing Use in Other Functions

| Functions UsingZero-Crossing | Zero-Crossing TransitionsUsed | Corresponding Status Register Bits | EffectifZeroCrossingDoesNotOccur |
| - | - | - | - |
| Zero-Crossing Indication in the Status Register | Negative to positiveand positive to negative | ZXIA,ZXIB,ZXVA | ZXxbit is latched in the status register. If cleared, it is not set again. ZXxinterrupt does not occur. |
| Zero-Crossing Timeout | Negative to positiveand positive to negative | ZXTOVA | Zero-crossing timeout is indicatedbytheZXTOUTbitin the status register andaninterrupt can beenabledtooccur. |
| Energy Accumulation | Negative to positiveand positive to negative | Not applicable | Line cycle accumulation does not update. |
| Line Period Measurement | Negative to positive | Not applicable | Coerced to default value:0x00A0_0000 if the SELFREQbit in the ACCMODEregister =0,for a 50Hznetwork;0x0085_5554 if the SELFREQbitintheACCMODEregister=1, fora60Hznetwork. |
| RMS½ | None | Not applicable | If the selected line period is invalid because zero crossings are not detected, or if the calculation results in a value outside the 40 Hz to 70 Hz range, the line period used for the calculation is coerced to the default line period: 0x00A0_0000 if the SELFREQ bit in the ACCMODE register = 0, for a 50 Hz network; 0x0085_5554 if the SELFREQ bit in the ACCMODEregister = 1, for a 60 Hz network. |
| AngleMeasurements | Negative to positive | Not applicable | Doesnotupdate; keeps last value. |
| ZXOutputonZX/DREADY/ CF2Pin | Negative to positiveand positive to negative | Not applicable | Remains at current state (high or low). |

## Zero-Crossing Timeout

The zero-crossing timeout feature alerts the user if a zero-crossing event is not generated after a user configured amount of time. If a zero-crossing on is not received after ZXTOUT 4 kSPS clocks, the corresponding ZXTOx bit in the status register is set. For example, if ZXTOUT is equal to 4000, if a zero crossing is not then received on Phase A for 4000/4 kSPS = 1 sec, the ZXTOA bit is set in the status register. The maximum value that can be written to the ZXTOUT register is 0xFFFF/4000 = 16.38 sec.

## Line Period Calculation

The ADE9153A line period measurement is performed by taking the values low-pass filtered by LPF1, as described in the ZeroCrossing Detection section, and then using the two values (POS1 and POS 2 in Figure 24) near the positive to negative zero crossing to calculate the exact zero crossing point using linear interpolation. This information is used to precisely calculate the line period, which is stored in the APERIOD register.

Figure 24. Line Period Calculation Using Zero-Crossing Detection and Linear Interpolation

<!-- image -->

Calculate the line period (TL) the xPERIOD register according to the following equation:

<!-- formula-not-decoded -->

Similarly, calculate the line frequency from the APERIOD register using the following equation:

<!-- formula-not-decoded -->

With a 50 Hz input, the APERIOD register is 0x0050\_0000, 5242880 (decimal), and with 60 Hz, it is 0x0042\_AAAA, 4369066 (decimal).

If the calculated period value is outside the range of 40 Hz to 70 Hz, or if the negative to positive zero crossings for that phase are not detected, the APERIOD register is coerced to correspond to 50 Hz or 60 Hz, according to the setting of the SELFREQ bit in the ACCMODE register. With SELFREQ equal to 0 for a 50 Hz network, the APERIOD register is coerced to 0x0050\_0000. If SELFREQ is 1, indicating a 60 Hz network, the APERIOD register is coerced to 0x0042\_AAAA.

The line period is calculated for the voltage channel and stored in the APERIOD register.

The user period selection can help in applications in which the user has another algorithm to determine the line frequency, or if it is preferred to always assume a certain line frequency when resampling or calculating a fast rms measurement. USER\_ PERIOD, Bits[31:0] has the same scaling as the APERIOD register. Write USER\_PERIOD, Bits[31:0] to 0x0050\_0000 for 50 Hz and 0x0042\_AAAA for 60 Hz.

## Angle Measurement

The ADE9153A measures the time between zero crossings on each phase.

The times between positive to negative zero crossings are measured using a CLKIN/12 = 12.288/24 = 512 kHz clock. The time between the zero crossing on the Phase A voltage and current is stored in the ANGL\_Ax\_xI registers. The resolution of the ANGL\_Ax\_ xI register is (1/(512 × 1000))/20 ms × 360° = 0.03515625° at 50 Hz.

The angle in degrees can be calculated from the following equation with a 50 Hz line period:

Angle (degrees) = ANGL\_Ax\_xI × 0.03515625/LSB

The current to current zero crossings are also measured. The time between the zero crossing on Phase A and Phase B is stored in the ANGL\_AI\_BI register.

The voltage to current phase angles are measured as well. These angles can be used to determine the power factor at the fundamental. ANGL\_AV\_AI reflects the phase angle between the Phase A voltage and current, as shown in Figure 25.

Figure 25. Voltage to Current Phase Angles

<!-- image -->

If the magnitude of the voltage channel is below the user configured zero-crossing threshold, the zero-crossing output for that phase is not generated. In this event, the corresponding ANGL\_Ax\_xI measurements are not updated; the last value remains in the register. The current channel does not have these thresholds. With a low input signal level, spurious zero-crossing events may be generated on the current channel, which results in ANGL\_Ax\_xI readings that are not meaningful.

## Fast RMS½ Measurements

RMS½ is an rms measurement done over one line cycle, updated every half cycle.

This measurement is provided for voltage and current on all phases plus the neutral current. All the half cycle rms measurements are performed over the same time interval and update at the same time, as indicated by the RMS\_OC\_RDY bit in the status register. The results are stored in the AIRMS\_OC, BIRMS\_OC, and AVRMS\_OC registers.

By default, the number of samples used in the calculation varies with measured line frequency. The voltage channel zero crossing is used to set the number of samples used in the rms½ measurement.

Alternatively, the user can set the number of samples used in the calculation by setting the UPERIOD\_SEL bit in CONFIG2; where the user configured the USER\_PERIOD register is used instead of the selected line period measurement. For more information about USER\_PERIOD and the line period measurements, see the Line Period Calculation section.

The samples used for the rms½ calculation can come before the high-pass filter or after the high-pass filter, as selected in the RMS\_OC\_SEL bit in the CONFIG0 register.

Because the high-pass filter has a significant settling time associated with it, it is recommended to use the data from before the high-pass filter for the fastest response time.

An offset correction register is provided for even better performance with small input signal levels, xRMS\_OC\_OS.

The xIRMS\_OC register reading with full-scale inputs is 52,725,703 (decimal). The AVRMS\_OC register reading with full-scale inputs is 26,362,852 (decimal).

## Dip/Swell Indication

Dip indicates if the voltage goes below a specified threshold for a user configured number of cycles. Conversely, swell indicates if the voltage goes above a threshold for a specified number of cycles.

Set the DIP\_LVL register to correspond to the rms½ value to trigger the dip event, according to this equation:

<!-- formula-not-decoded -->

Configure the number of cycles to observe the rms½ value over in the DIP\_CYC register.

The rms½ voltage on Phase A is compared to the DIP\_LVL over the specified DIP\_CYC. If the rms½ voltage is low for the specified number of DIP\_CYC, the dip event occurred on that phase and the corresponding DIPA bit is set in the EVENT\_STATUS register. The dip event can be configured to generate an interrupt on the IRQ pin.

The dip event can be configured to generate an event on the IRQ pin, if the corresponding bits are set in the mask register.

The minimum rms½ value measured during the dip is stored in the DIPA register.

Similarly, the swell indication has a SWELL\_LVL register to set the swell threshold, according to this equation:

SWELL\_LVL = AVRMS\_OC × 2 -5

There is also a SWELL\_CYC register. The maximum rms½ voltage value measured during the swell is stored in the SWELLA register. If the DIP\_SWELL\_IRQ\_MODE bit is set to 0 in the CONFIG1 register, an interrupt is generated every DIP\_CYC/SWELL\_CYC cycles. If DIP\_SWELL\_IRQ\_MODE is set to 1, one interrupt is generated when dip/swell mode is entered and another interrupt is generated on exit. The mode is changed after DIP\_CYC cycles. Note that if DIP\_CYC/SWELL\_CYC = 1, an extra interrupt is generated on exit of the dip/swell condition, and the dip/swell value, DIPx/SWELLx, is updated at that time, which exceeds the DIP\_LVL/SWELL\_LVL value.

## Overcurrent Indication

Overcurrent indication monitors the rms½ current measurements. If an RMS½ current is greater than the user configured OI\_ LVL, the overcurrent threshold, this is indicated in the OI bit in the EVENT\_STATUS register.

OI\_LVL = xIRMS\_OC × 2 -5

The OCx\_EN bits in the CONFIG3 register select which phases to monitor for overcurrent events.

The OIx bits in the EVENT\_STATUS register indicate which current channels had rms½ measurements greater than the threshold.

If a phase is enabled with the corresponding OIx\_EN bit set in the CONFIG3 register and rms½ is current greater than the threshold, the OIx status bit is set, and the rms½ value is stored in the corresponding OIx register. If a phase is disabled, or an overcurrent event does not occur on that phase, the OIx register keeps the last value.

## Peak Detection

The ADE9153A records the peak value measured on the current and voltage channels, from the xI\_W AV and AV\_W AV waveforms. The PEAKSEL bits, Bits[1:0] in the CONFIG3 register, allow the user to select which phases to monitor. Set PEAKSEL (Bit 1) for Current Channel B, and PEAKSEL (Bit 0) for Current Channel A and the voltage channel. Set PEAKSEL (Bits[1:0]) = 11 (binary) to monitor all channels.

The IPEAK register stores the peak current value in IPEAKV AL, Bits[23:0], and indicates which phase current(s) reached the value in the IPPHASE bits, Bits[2:0]. IPEAKVAL is equal to xI\_WAV/2 5 .

IPPHASE (Bit 1) indicates Phase B, and IPPHASE (Bit 0) indicates Phase A.

Similarly, VPEAK stores the peak voltage value in VPEAKVAL, Bits[23:0]. VPEAKVAL is equal to xV\_WAV/2 5 .

When the user reads the IPEAK register, its value is reset. The same is true for reading VPEAK.

## Power Factor

The total active power and total apparent power are accumulated over 1.024 sec. Then, the power factor is calculated on each phase according to this equation:

<!-- image -->

The sign of the Channel A power factor (APF) calculation follows the sign of the AWATT register.

To determine which quadrant the energy is in, look at the sign of the total or fundamental reactive energy in that phase along with the sign of the APF or AWATT value, as indicated in the ADE9153A data sheet. Quadrant I and Quadrant III have capacitive power factors, and Quadrant II and Quadrant IV have inductive power factors. Note that, for most applications, the watts are received (imported) from the grid, and therefore, the watt and VAR stay within Quadrant I and Quadrant IV.

<!-- image -->

WATT(+) INDICATES POWER RECEIVED (IMPORTED FROM GRID)

WATT(-) INDICATES POWER DELIVERED (EXPORTED TO GRID)

Figure 26. Watt and VAR Sign for Capacitive and Inductive Loads

16535-025

The power factor results are stored in 5.27 format. The highest power factor value is 0x07FF\_FFFF, which corresponds to a power factor of 1. A power factor of -1 is stored as 0xF800\_0000. To determine the power factor from the xPF register value, use this equation:

Power Factor = APF × 2 -27

## TEMPERATURE

The ADE9153A includes a temperature measurement unit that uses a temperature sensor in conjunction with a 12-bit successive approximation register (SAR) ADC.

Figure 27. Temperature Measurement Block Diagram

<!-- image -->

Enable the temperature sensor by setting the TEMP\_EN bit in the TEMP\_CFG register. TEMP\_TIME, Bits[1:0], allow 1, 256, 512, or 1024 temperature readings to be averaged, producing a result after 1.25 ms to 1.3 sec. A temperature acquisition cycle is started by setting the TEMP\_START bit in the TEMP\_CFG register. The result is available in the TEMP\_RSLT register. The TEMP\_START bit is self clearing. Set the TEMP\_START bit to obtain a new reading. Set the TEMP\_RDY bit in the MASK0 register to receive an interrupt when a new temperature measurement is available.

The temperature reading offset and gain is measured during production test and stored in the TEMP\_TRIM register. To convert the temperature readings in TEMP\_RSLT into a temperature in degrees Celsius, use this equation:

Temperature (°C) = TEMP\_RSLT × (-TEMP\_GAIN/ 2 17 ) + ( TEMP\_OFFSET/ 2 5 )

## ACCESSING ON-CHIP DATA SPI PROTOCOL OVERVIEW

The ADE9153A has a serial peripheral interface (SPI)compatible interface, consisting of four pins: SCLK, MOSI, MISO, and SS. The ADE9153A is always an SPI slave; it never initiates SPI communication. The SPI interface is compatible with 16-bit and 32-bit read/write operations.

Figure 28 shows the connection between the ADE9153A SPI and a master device that contains an SPI interface.

Figure 28. Connecting the ADE9153A Slave SPI Port to a Master SPI Device

<!-- image -->

The SS pin is the chip select input. It is used to start the SPI communication with the ADE9153A.

There are three parts to the ADE9153A SPI protocol. First, a 16-bit command is sent, which indicates whether a read or write operation is to be performed and which register to access. This command is followed by the 16-bit or 32-bit data to be written, in the case of an SPI write, or the data read from the register, in the case of an SPI read operation. Finally, in the case of an SPI read operation, a cyclic redundancy check (CRC) of the register data follows, unless the address is in a region that supports burst reading, in which case, the data from the next register follows (see the SPI Burst Read section for more information).

The SS input must stay low for the entire SPI transaction. Bringing SS high during a data transfer operation aborts the transfer. A new transfer can be initiated by returning the SS logic input low. It is not recommended to tie SS to ground because the high to low transition on SS starts the ADE9153A SPI transaction.

Data shifts into the device at the MOSI logic input on the falling edge of SCLK, and the device samples the input data on the rising edge of SCLK. Data shifts out of the ADE9153A at the MISO logic output on the falling edge of SCLK and must be sampled by the master device on the rising edge of SCLK. The most significant bit of the word is shifted in and out first.

MISO has an internal weak pull-up resistor of 100 kΩ, making the default state of the MISO pin high. It is possible to share the SPI bus with multiple devices, including multiple ADE9153A devices, if desired.

The ADE9153A is compatible with the following microcontroller SPI port clock polarity and phase settings: CPOL = 0 and CPHA = 0 (typically Mode 0), or CPOL = 1 and CPHA = 1 (typically Mode 3).

Figure 29. SPI Read Protocol Example-CRC or Next Data Can Follow

<!-- image -->

The default state of the MOSI pin depends on the master SPI device. Here, it is assumed to be high (Logic 1).

Figure 30. SPI Write Protocol Example

<!-- image -->

The maximum serial clock frequency supported by this interface is 10 MHz.

The SPI read/write operation starts with a 16-bit command (CMD\_HDR), which contains the following information:

-  CMD\_HDR[15:4], the 12 most significant bits of the command header, contains the address of the register (ADDR[11:0]) to be read or written.
-  CMD\_HDR[3] is the bit that specifies if the current operation is read/write. Set this bit to 1 for read and 0 for write.
-  CMD\_HDR[2:0] are bits that are required for internal chip timing and can be 1s or 0s. Note that these bits are read back as 000 in the LAST\_CMD register.

Figure 31 shows the information contained in the command header.

Figure 31. Command Header, CMD\_HDR [15:0]

<!-- image -->

## SPI WRITE

A write operation using the SPI interface of the ADE9153A is initiated when the SS pin goes low and the ADE9153A receives a 16-bit command header (CMD\_HDR) with CMD\_HDR[3] equal to 0.

The 16-bit or 32-bit data to be written follows the command header, with the most significant bit first.

After the last bit of data has been clocked out, the master must bring the SS line high to release the SPI bus. It is recommended to have the SCLK line idle high.

## SPI READ

A read operation using the SPI interface of the ADE9153A is initiated when the SS pin goes low and the ADE9153A receives a 16-bit command header (CMD\_HDR) with CMD\_HDR[3] equal to 1.

The 16-bit or 32-bit data from the register follows the command header, with the most significant bit first.

The CRC of the register data is appended if

-  BURST\_EN = 0 and the address is within the range of 0x000 to 0x6FF.

The ADE9153A provides an SPI burst read functionality: instead of sending the CRC, the following data is from the next address if the following conditions apply (see the SPI Burst Read section for more information):

-  BURST\_EN = 1, and the address is within the range of 0x600 to 0x61A.

If none of these cases apply and extra clocks are sent, the original read data is resent.

Table 14 summarizes the data that is sent after the data from the register addressed in the CMD\_HDR; it varies based on the address being accessed and the BURST\_EN selection.

Table 14. Data Clocked Out After Addressed Data in SPI Read Operation

| Address | BURST_EN=0 | BURST_EN=1 |
| - | - | - |
| 0x000to 0x4FF | CRC | Samedataisresent |
| 0x600to 0x6FF | CRC | Next address |

The SS line can be brought high before clocking out the CRC if this information is not needed in the application.

After the last bit of data, or CRC, has been clocked out, the master must bring the SS line high to release the SPI bus. Then the ADE9153A stops driving MISO and enables a 100 kΩ weak pull-up. It is recommended to have the SCLK line idle high.

An example of what happens when reading the AVGAIN register, Address 0x002, when BURST\_EN = 0 and 1, is shown in Figure 32.

Figure 32. SPI Read Protocol Example Where the Following Data Is the CRC or the Initial Data Is Repeated

<!-- image -->

## SPI BURST READ

SPI burst read allows multiple registers to be read after sending one CMD\_HDR. After the register data is clocked out, the ADE9153A auto-increments the address and starts clocking out the data from the next register address.

SPI burst read access is available on registers with addresses ranging from 0x600 to 0x6FF. SPI burst read is not available on other register addresses. An SPI burst read operation occurs for the options in Table 14 where next address is shown.

To enable burst read functionality on the registers from 0x600 to 0x6FF, set the BURST\_EN bit in the CONFIG1 register to 1.

A burst read operation using the SPI interface of the ADE9153A is initiated when the SS pin goes low and the ADE9153A receives a 16-bit command header (CMD\_HDR) with CMD\_HDR[3] equal to 1, which meets the criteria in Table 14 where the next address is shown.

Following the command header, ADE9153A sends the register data for the register addressed in the command. After the last bit of the first register value is received, the ADE9153A autoincrements the address and starts clocking out the data from the next register address. If the initial address is in the Address 0x600 to Address 0x61A and the SPI is clocked beyond Address 0x61A, the address wraps back to the initial address. This process continues until the master sets the SS line high. Then, the ADE9153A stops driving MISO and enables a 100 kΩ weak pull-up. It is recommended to have the SCLK line idle high. An example of an SPI burst read operation is shown in Figure 29, when BURST\_EN = 1.

## SPI PROTOCOL CRC

The ADE9153A SPI port calculates a CRC of the data sent out on its MOSI pin so that the integrity of the data received by the master can be checked. The CRC of the data sent out on the MOSI pin during the last register read is offered in a 16-bit register, CRC\_SPI, and can be appended to the SPI read data as part of the SPI transaction.

The CRC\_SPI register value is appended to the 16-bit/32-bit data read from the register addressed in the CMD\_HDR for the cases in Table 14 where CRC is written (see the SPI Read section for more information).

## [UG-1247](http://www.analog.com/ADE9153A?doc=ADE9153A-Technical-Reference-Manual-UG-1247.pdf)

The CRC result can always be read from the CRC\_SPI register directly.

There is no CRC checking as part of the SPI write register protocol. To ensure the data integrity of the SPI write operation, read the register back to verify that the value is written to the ADE9153A correctly.

## ADE9153A CRC Algorithm

The CRC algorithm implemented within the ADE9153A is based on the CRC-16-CCITT algorithm. The data output on MISO is introduced into a linear feedback shift register (LFSR)based generator one byte at a time, most significant byte first, without bit reversal, as shown in Figure 33 and Figure 34. The 16-bit result is written in the CRC\_SPI register.

Figure 35. LFSR Generator Used for CRC\_SPI Calculation

<!-- image -->

Figure 35 shows how the LFSR works. The MISO 32-bit data forms the [a31, a30, …, a0] bits used by the LFSR. Bit a0 is Bit 24 of the first MISO 32-bit data to enter the LFSR, and the last data to enter the LFSR, Bit a31, corresponds to Bit 7 transmitted on MISO. The formulas that govern the LFSR are as follows.

bi(0) = 1, where i = 0, 1, 2, …, 15, the initial state of the bits that form the CRC. Bit b0 is the least significant bit, and Bit b15 is the most significant bit.

## Technical Reference Manual

gi, where i = 0, 1, 2, …, 15 are the coefficients of the generating polynomial defined by the CRC-16-CCITT algorithm as follows:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

All other gi coefficients are equal to 0.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Equation 5, Equation 6, and Equation 7 must be repeated for j = 1, 2, …, 32. The value written into the CRC\_SPI register contains Bit bi(32), i = 0, 1, …, 15.

A similar process is followed for 16-bit data; see Figure 34 for information about how the bits are ordered into the LFSR.

## ADDITIONAL COMMUNICATION VERIFICATION REGISTERS

The ADE9153A includes three registers that allow SPI operations to be verified. The LAST\_CMD (Address 0x4AE), LAST\_DATA\_ 16 (Address 0x4AC), and LAST\_DATA\_32 (Address 0x423) registers record the received CMD\_HDR and last read/ transmitted data. The LAST\_DATA\_16 register contains the last data read or written during the last 16-bit transaction, and the LAST\_DATA\_32 register holds the data read or written during the last 32-bit transaction.

The LAST\_CMD register is updated after the CMD\_HDR is received. If a command to read the LAST\_CMD, LAST\_DATA\_16, or LAST\_DATA\_32 registers is received, these three registers are not updated. Note that LAST\_CMD[2:0] always reads back as 000.

During an SPI read operation, the LAST\_DATA\_16 and LAST\_ DATA\_32 registers are updated within two master clocks after the CMD\_HDR is received. If a command to read the LAST\_ CMD, LAST\_DATA\_16, or LAST\_DATA\_32 registers is received, these three registers are not updated.

Note that the LAST\_DATA\_16 and LAST\_DATA\_32 registers are not updated after an SPI burst read operation; these are the cases in Table 14 where next address is written.

On a write operation, LAST\_DATA\_16 and LAST\_DATA\_32 are not updated until all 16 bits or 32 bits of the write data are received. Note that, on a write register operation, the addressed register is not written until all 16 bits or 32 bits are received, depending on the length of the register.

When the LAST\_CMD, LAST\_DATA\_16, and LAST\_DATA\_32 registers are read, their values remain unchanged.

## CRC OF CONFIGURATION REGISTERS

The configuration register CRC feature in the ADE9153A monitors many register values.

This feature runs as a background task; it takes 10.8 ms to calculate the configuration register CRC. The result is stored in the CRC\_RSLT register. If any of the monitored registers change value, the CRC\_RSLT changes as well, and the CRC\_CHG bit in the status register is set; this can also be configured to generate an interrupt on IRQ.

After configuring the ADE9153A and writing the required registers to calibrate the measurements (such as xIGAIN or AVGAIN, for example), the configuration register CRC calculation can be started by writing the FORCE\_CRC\_UPDATE bit in the CRC\_ FORCE register. When the calculation is complete, the CRC\_DONE bit is set in the status register.

The method used for calculating the configuration register CRC is also based on the CRC-16-CCITT algorithm. The most significant byte of each register is introduced into the LFSR first, without bit reversal.

Each ADE9153A has a unique CRC.

The registers included in configuration register CRC are as follows:

-  AIGAIN
-  APHASECAL
-  AVGAIN
-  AIRMS\_OS
-  AVRMS\_OS
-  APGAIN
-  AWATT\_OS
-  AFVAR\_OS
-  AVRMS\_OC\_OS
-  AIRMS\_OC\_OS
-  BIGAIN
-  BPHASECAL
-  BIRMS\_OS
-  BIRMS\_OC\_OS
-  CONFIG0
-  VNOM
-  DICOEFF
-  MASK
-  DIP\_LVL
-  DIP\_CYC
-  SWELL\_LVL
-  SWELL\_CYC
-  ACT\_NL\_LVL
-  REACT\_NL\_LVL
-  APP\_NL\_LVL
-  ZXTOUT
-  ZX\_CFG
-  OI\_LVL
-  VLEVEL
-  WTHR
-  VARTHR
-  VATHR
-  TEMP\_TRIM
-  CHIP\_ID\_HI
-  CHIP\_ID\_LO
-  RUN
-  CONFIG1
-  CFMODE
-  COMPMODE
-  ACCMODE
-  CONFIG3
-  CF1DEN
-  CF2DEN
-  ZXTHRSH
-  CONFIG2
-  EP\_CFG
-  PWR\_TIME
-  EGY\_TIME
-  CF\_LCFG
-  AI\_PGAGAIN
-  TEMP\_CFG
-  WR\_LOCK
-  24 reserved registers

## UART PROTOCOL OVERVIEW

The ADE9153A has a universal asynchronous receiver transmitter (UART) interface consisting of two pins: RX and TX. This UART interface allows an isolated communication interface to be achieved using only two low cost opto-isolators. The UART interface is compatible with 16-bit and 32-bit read/write operations. When the UART is selected, the baud rate is 4800 Baud, but a faster communication rate of 115,200 Baud can also be selected. The ADE9153A baud rates are shown in Table 15.

Table 15. UART Baud Rate

| Ideal Rate (Baud) | ADE9153A Actual Rate (Baud) (CLKIN = 12.288 MHz) | Error |
| - | - | - |
| 4800 | CLKIN/2560 = 4800 | 0.00% |
| 115,200 | CLKIN/104 = 118153.8 | 2.56% |

If the UART is used at 4800 Baud, no action is required when the UART interface is chosen after a reset. The 115,200 Baud rate is chosen with a single write of 0x0052 to the UART\_ BAUD\_SWITCH register. The baud rate can be switched back to 4800 baud by writing 0x000 to the UART\_BAUD\_SWITCH register. UART\_BAUD\_SWITCH is a write only register.

The UART communication is made up of 11-bit frames with one start bit, eight data bits, one odd parity bit, and one stop bit.

<!-- image -->

## [UG-1247](http://www.analog.com/ADE9153A?doc=ADE9153A-Technical-Reference-Manual-UG-1247.pdf)

Every UART communication starts with two command frames that contain the ADE9153A address being accessed, a read or write bit, a bit indicating whether to include the checksum, and then 00b as the lower two bits (see Figure 37).

Figure 37. Command Header (CMD)

<!-- image -->

The frames are then organized with the two command header frames, followed by the data frames, and finally an optional checksum that is enabled in the command frames.

Figure 39. UART 16-Bit Read

<!-- image -->

## Technical Reference Manual

Figure 40. UART 32-Bit Write

<!-- image -->

## UART Reset

The master UART can reset the UART interface on the ADE9153A by holding the TX signal low for at least 10 ms but less than 20 ms. If communication is hung up, this action can be used to reset the interface and try communication again.

## UART Chip Reset

The master UART can reset the ADE9153A by holding the TX signal low for at least 20 ms; this causes a full chip reset, just like the SWRST bit in the CONFIG1 register or using the RESET pin. This way, the ADE9153A can be reset with just the UART lines crossing the isolation barrier, therefore reducing the number of isolators needed.

## INTERRUPTS

The ADE9153A has two pins (IRQ, and ZX/DREADY/CF2) that can be used as interrupts to the host processor. The IRQ pin goes low when an enabled interrupt occurs and stays low until the event is acknowledged by setting the corresponding status bit in the status register, respectively. The ZX/DREADY function, which is multiplexed with CF2, tracks the state of the enabled signals and goes low and high with these internal signals.

## INTERRUPTS (IRQ)

The IRQ pin is managed by a 32-bit interrupt mask register, mask. Each event that can generate an interrupt has a corresponding bit in the mask register and the status register.

To enable an interrupt, set the corresponding bit in the mask register to 1. To disable an interrupt, the corresponding bit in the mask register must be cleared to 0.

The status register indicates if an event that can generate an interrupt occurred. If the corresponding bit in the mask register is set, an interrupt is generated on the IRQ pin, and the pin goes low.

To determine the source of the interrupt, read the status register and identify which enabled bits are set to 1. To acknowledge the event and clear bits in the status register, write to the status register with the desired bit positions set to 1. Then, the IRQ pin goes high.

For example, if a zero crossing occurs on the Phase A voltage input, and the ZXVA bit is set in the mask register, the IRQ pin goes low, indicating that an enabled event occurred. To acknowledge the event, write a 1 to the ZXV A bit in the status register; then, the IRQ pin goes low. The ZXVA status bit is set regardless of whether the ZXVA bit is enabled in the mask register.

Interrupts on the ADE9153A are in a tiered system where it never takes more than two communications to clear an interrupt. The status register is a Tier 1 interrupt register and CHIP\_STATUS, EVENT\_STATUS, and MS\_STATUS\_IRQ are Tier 2 interrupt registers.

For the Tier 1 status register, Bits[25:0],

1. Read the status register to see which bit is set.
2. Write a 1 to the status bits that must be cleared.

For the Tier 2 status register, Bits[31:29].

1. Read the status register to see which Tier 2 register is set.
2. Read the Tier 2 register (CHIP\_STATUS, EVENT\_STATUS or MS\_STATUS\_IRQ) and the register is cleared on read.

There are a few interrupts that are nonmaskable, meaning that they are generated even if the corresponding bit in the mask register is 0. These nonmaskable interrupts include RSTDONE and CHIP\_STATUS.

The meanings of the interrupt sources are provided in the related data sheet section; refer to these sections in the ADE9153A data sheet for more information.

## STATUS BITS IN ADDITIONAL REGISTERS

Several interrupts are used in conjunction with other status registers.

## No Load

The RFNOLOAD, VANLOAD, and ANLOAD bits in the mask register work in conjunction with additional status bits in the PHNOLOAD register.

The following bits in the mask register work with the status bits in the PHSIGN register: REV APA, REVRPA, and REVPCFx.

Read the additional registers to obtain more information when the corresponding bits are set in the status register.

## QUICK START PROCEDURE

To set up the ADE9153A, use the following procedure:

1. Wait for the RSTDONE interrupt, indicated by the IRQ pin going low.
2. Configure the PGA gain on Current Channel A and Current Channel B using the AI\_PGAGAIN and BI\_PGAGAIN gain registers. The default gain is 16 and 1 for Current Channel A and Current Channel B, respectively.
3. Configure CT\_PHASE\_DELAY with the phase delay of the CT type, 5.27 format in units of degrees. Then, calculate CT\_CORNER as

tan(-CT\_PHASE\_DELAY /2 27 ) × f LINE × 2 27

4. Set VDIV\_RSMALL with the value of the small resistor in the voltage divider; for example, with a 1 MΩ to 1 kΩ divider, VDIV\_RSMALL = 1000 (decimal).
5. Set COMPMODE to 0x0005.
6. It is recommended to keep the high-pass filter enabled. Set the desired corner frequency for the high-pass filter using the HPF\_CRN bits in the CONFIG2 register. The default value for HPF\_CRN is 6 (0.625 Hz); this is suitable for a typical application.
7. Configure the expected fundamental frequency using the SELFREQ bit (50 Hz is SELFREQ = 0; 60 Hz is SELFREQ = 1) in the ACCMODE register, and program the nominal voltage in the VLEVEL register for fundamental calculations. VLEVEL = x × 1,144,084, where x is the dynamic range that the nominal signal is at with respect to full scale.
8. Configure the zero-crossing source for zero-crossing detection. If ZX\_SRC\_SEL = 1 in the CONFIG0 register, data before the high-pass filter, integrator (BI only), and phase compensation is used. If ZX\_SRC\_SEL = 0, data after the high-pass filter, and phase compensation is used. It is recommended to have ZX\_SRC\_SEL = 0.
9. If energy is monitored using the CF outputs, configure the following registers. Skip this section if the CF outputs are not used.
- a. Configure the CFxSEL bits in the CFMODE register to select the energy type to monitor.
- b. Program xTHR to 0x00100000.
- c. Compute and program the corresponding CFxDEN register based on the desired impulses per kilowatt hour.
- d. Configure the CFx pulse width using the CF\_LCFG register.

## Technical Reference Manual

10. If energy is monitored using energy registers, configure the following registers:
- a. Configure the WATTACC and VARACC bits in the ACCMODE register to select amongst available accumulation modes (for example, signed, absolute, positive, or negative accumulation mode). The default accumulation mode is signed.
- b. Configure the NOLOAD\_TMR bits in the EP\_CFG register and set the ACT\_NL\_LVL, REACT\_NL\_LVL, and APP\_NL\_LVL level registers to detect no load and prevent energy accumulation of noise.
- c. Configure the EGY\_TMR\_MODE bit in the EP\_CFG register to select sample (EGY\_TMR\_MODE = 0) or line cycle (EGY\_TMR\_MODE = 1) accumulation. Set the desired samples or half line cycles in the EGY\_TIME register.
- d. Configure the EGY\_LD\_ACCUM bit in the EP\_CFG register to add the internal energy register to the user energy register on EGYRDY (EGY\_LD\_ACCUM = 0), or to overwrite the user energy register with the internal energy register value (EGY\_LD\_ACCUM = 1).
- e. Configure the RD\_RST\_EN bit in the EP\_CFG register to enable reset of user energy registers on read (RD\_ RST\_EN = 1) or to disable reset of user energy registers on read (RD\_RST\_EN = 0).
11. The ADE9153A can provide interrupts for a variety of events on the IRQ pin. The mask and status registers manage the respective interrupt pins.
12. See the Power Quality Measurements section to configure the power quality parameters.
13. Enable the DSP by setting the run register to 1, and enable energy accumulation by setting the EGY\_PWR\_EN bit in the EP\_CFG register to 1.
14. Note that calibration is performed once at typical operating conditions. When the calibration values are computed, write the constants to registers before enabling the DSP .
15. To prevent any changes to the ADE9153A configuration, enable write protection by writing 0x3C64 to the WR\_LOCK register.

## NOTES

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer  agrees  to  return  to  ADI  the  Evaluation  Board  at  that  time.  LIMITATION  OF  LIABILITY . THE  EVALUATION  BOARD  PROVIDED  HEREUNDER  IS  PROVIDED 'AS  IS'  AND  ADI  MAKES  NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2018  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks are the property  of their respective owners. UG16535-0-2/18(0)

<!-- image -->