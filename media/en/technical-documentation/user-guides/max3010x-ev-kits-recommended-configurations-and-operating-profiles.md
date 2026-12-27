<!-- lastmod 2025-09-05 -->
<!-- image -->

## Recommended Configurations and Operating Profiles for MAX30101/MAX30102 EV Kits

UG6409; Rev 0; 3/18

## Abstract

This user guide was developed to help users quickly configure the MAX30101 and MAX30102 devices for pulse-ox  and/or  heart-rate  monitoring  use  using  the  MAX30101ACCEVKIT  and  MAX30102ACCEVKIT. Recommended operating profiles are offered as well as a suggested methodology for determining signal optimization and associated power-supply requirements. In addition, heart-rate and pulse-ox calculation examples are given that are representative of basic post-processing operations.

| Table of Contents Introduction ......................................................................................................................................4 |
| - |
| Pulse Oximetry and Heart Rate.................................................................................................................4 |
| Transmissive Pulse Oximetry ................................................................................................................4 |
| Reflective Pulse Oximetry.....................................................................................................................4 |
| Primary Applications.............................................................................................................................4 |
| Discussion..........................................................................................................................................5 |
| Heart Rate.................................................................................................................................................5 |
| SpO2..........................................................................................................................................................6 |
| Default EV Kit ....................................................................................................................................6 |
| Flowchart for General EV Kit Operation ...................................................................................................8 |
| Implementing Specific Configurations......................................................................................................9 |
| Expected Heart-Rate (HR) Signals .....................................................................................................10 |
| Expected SpO2 Signals .....................................................................................................................13 |
| General Recommendations..............................................................................................................14 |
| SPO2 Register-Level Operation:........................................................................................................16 |
| Register Map and General Guidelines ....................................................................................................16 |
| LED-Pulse Amplitude and Current Control .............................................................................................17 |
| SpO2 Recommended Configuration .......................................................................................................19 |
| Heart Rate Monitoring for Wrist Application:....................................................................................21 |
| Increasing the Green LED Signal: ............................................................................................................23 |
| Register Map...................................................................................................................................25 |
| Interrupts ................................................................................................................................................25 |
| Data Streaming and FIFO Operation.......................................................................................................25 |
| Recommended Practices: .......................................................................................................................27 |
| Proximity Detection.........................................................................................................................28 |
| Post-Processing................................................................................................................................29 |
| Heart-Rate Post-Processing Using ADC Code .........................................................................................29 |
| SpO2 Post-Processing Using ADC Code...................................................................................................30 |
| Enclosure Consideration...................................................................................................................32 |
| Troubleshooting ..............................................................................................................................33 |
| Ambient Light..........................................................................................................................................35 |

| References.......................................................................................................................................36 |  |
| - | - |
| Figures.....................................................................................................................................................36 |  |
| Trademarks .....................................................................................................................................36 |  |
| List of Figures |  |
| Figure 1. DC and AC components of a PPG signal.........................................................................................5 |  |
| Figure 2. Default EV Kit GUI screen...............................................................................................................7 |  |
| Figure 3. General setup for using MAX30101...............................................................................................8 |  |
| Figure 4. Accessing registers while the EV kit GUI is in operation..............................................................10 |  |
| Figure 5. Data recorded by the GUI when a Green LED is used at 0.04mA................................................11 |  |
| Figure 6. Data recorded by the GUI when a Green LED is used at 0.13mA................................................11 |  |
| Figure 7. Data recorded by the GUI when a Green LED is used at 0.20mA................................................12 |  |
| Figure 8. Data recorded by the GUI when a Green LED is used at 0.41mA................................................12 |  |
| Figure 9. Data recorded by the GUI when Red and IR LEDs are used at 0.41mA.......................................13 |  |
| Figure 10. Pulse width example..................................................................................................................14 |  |
| Figure 11. Allowed settings for heart rate configuration. ..........................................................................14 |  |
| Figure 12. Allowed settings for SpO2 configuration...................................................................................15 |  |
| Figure 13. Mode register, available modes, and SpO2 registers................................................................16 |  |
| Figure 14. LED pulse-width control.............................................................................................................17 |  |
| Figure 15. LED-pulse amplitude register and multi-LED mode control registers. ......................................18 |  |
| Figure 16. Red and IR showing SpO2 signals in sync ..................................................................................20 |  |
| Figure 17a and 17b. SpO2 mode and LED mode (for wrist HR applications) .............................................21 |  |
| Figure 18. LED-mode timing slots. | ..............................................................................................................21 |
| Figure 19. LED mode timing slots for wrist HR measurements..................................................................22 |  |
| Figure 20. Changing the Green LED current. ..............................................................................................22 |  |
| Figure 21. Wrist HR measurement using the MAX30101 EV kit.................................................................22 |  |
| Figure 22. Register access while the GUI is operating................................................................................23 |  |
| Figure 23. GUI register access.....................................................................................................................24 |  |
| Figure 24. Input values in LED4GreenPulseAmp register. ..........................................................................24 |  |
| Figure 25. Interrupt status and interrupt enable registers.........................................................................25 |  |
| Figure 26. FIFO registers. ............................................................................................................................26 |  |
| Figure 27. FIFO_A_FULL registers and how they correspond to number of samples in FIFO. | ...................27 |
| Figure 28. General guidelines for setting up and verifying the proximity detection function...................28 |  |
| Figure 29. ADC code plotted with respect to time. ....................................................................................29 |  |
| Figure 30. One period of the ADC code plotted with respect to time........................................................29 |  |
| Figure 31. IR and Red Raw data for SpO2 processing.................................................................................30 |  |
| Figure 32. Hand calculations needed for SpO2. .........................................................................................31 |  |
| Figure 33. Where the USB Debut Adapter should be connected for reflashing.........................................33 |  |
| Figure 34. Silicon Laboratories Flash Utility................................................................................................34 |  |
| Figure 35. Regularity in spikes indicating possible ambient light...............................................................35 |  |
| Figure 36. No spikes and low-ADC code indicating a dark room................................................................35 |  |

## Introduction

This user guide presents heart-rate and SpO2 configurations for the MAX30101/MAX30102 (MAX3010x) product family evaluation kits. The MAX3010x provides a complete optical-module solution to ease the design-in process for mobile and wearable devices for both fitness and health. Because the MAX30101 and MAX30102 work similarly, with the only difference being the LEDs present (see Table 1), this user guide focuses on the MAX30101 device throughout. The user should be aware that the same settings can be applied to MAX30102 devices. Additionally, MAX3010x EV kit boards (MAX30101ACCEVKIT and MAX30102ACCEVIT)  also  feature  an  ultra-low-power  linear  accelerometer  that  can  be  used  to implement motion detection or compensation algorithms.

Table 1. MAX3010x Product Family and Their Available Modes

| DEVICE | LEDs PRESENT | AVAILABLE MODES |
| - | - | - |
| MAX30101 | Green, Red, Infrared | HR, SpO2 |
| MAX30102 | Red, Infrared | HR, SpO2 |

## Pulse Oximetry and Heart Rate

Pulse  oximetry  is  a  noninvasive  method  of  measuring  an  individual's  blood  oxygen  saturation  levels. Oxygen saturation levels, referring to the ratio of oxygenated hemoglobin to total hemoglobin in the blood,  can  aid  in  detection  of  hypoxemia,  deteriorating  organ  function  and  even  cardiac  arrest. Therefore, a noninvasive solution to measure oxygen saturation levels, as provided by MAX3010x, is of medical importance. Additionally, there is an inherent heart-rate signal associated with pulse-oximetry measurement, allowing the MAX30101 users to obtain this as well.

## Transmissive Pulse Oximetry

LEDs transmit light of specific wavelengths through tissue, which is absorbed by photodetectors on the other  end.  The  change  in  absorbance  of  each  wavelength  determines  oxygen  saturation  levels.  This application  requires  use of  a  thin  test  site  with  adequate  blood  perfusion  like  a  finger  or  ear  lobe  to maximize the transmission of light.

## Reflective Pulse Oximetry

In this case, the setup is like the one used for transmissive pulse oximetry except the photodiodes are placed on the same side of the test site as the LEDs. The LED light illuminates the skin while the reflected signal is monitored for changes in light absorption. This is known as photoplethysmography (PPG): the optical measurement of organ volume changes. In the same way, the MAX30101 monitors the perfusion of  blood to the dermis and subcutaneous tissue of the skin. Reflective pulse oximeters work well for many  mobile  fitness  applications  as  the  technology  is  independent  of  tissue  depth,  unlike  the transmissive  method.  The  MAX3010x  product  family  uses  reflective  pulse-oximetry  technology  to determine HR, and SpO2.

Note: Each type of pulse oximetry method relies on the idea that the light reflected or transmitted from the  tissue  is  a  signal  strong  enough  to  be  captured  by  the  photodiode.  Thus,  depending  on  the application  MAX3010x is used for, the LED signal strength, pulse width, or sampling rate needs to be changed by the user to optimize its performance.

## Primary Applications

- SpO2 Operation
- Heart-Rate Monitoring
- Proximity Detection

## Discussion

## Heart Rate

While there are various kinds of hemoglobin compounds present in blood, for SpO2 calculations it is assumed that oxygenated hemoglobin and deoxygenated hemoglobin are the only significant factors. In a reflective pulse-oximetry set up, LEDs illuminate skin tissue and the reflected signal is detected by the photodiode.  This  reflected  signal  contains  the  light  that  was  optically  modulated  by  the  volumetric changes of the arteries and capillaries. This photoplethysmography (PPG) signal is extremely important in  determining  heart  rate and  SpO2  levels.  PPG  signals  have  a DC  component and  an  AC  component combined with it, as can be seen below in Figure 1 .

Figure 1. DC and AC components of a PPG signal.

<!-- image -->

The  DC  component  is  attributed  to  the  light  absorption  of  nonpulsatile  tissue:  venous  capillary  and arterial blood. [1] The AC component, on the other hand, is due to the pulsatile nature of arterial blood. Since arteries have a direct connection to the heart, the arterial blood pulsates as the heart pulsates. Instantaneous heart rate can be calculated by measuring the time between consecutive systolic peaks.

It is important to note here that heart rate can be measured by using just one LED, red for instance, as the AC component is the only signal needed.

time

## SpO2

MAX3010x  SpO2  measurements  employ  two  different  wavelength  LEDs  to  identify  the  ratio  of oxygenated  hemoglobin  to  the  deoxygenated  hemoglobin.  Red  and  IR  LEDs  are  used  to  determine separate  PPG  signals.  As  the  DC  components  and  AC  components  of  the  two  LEDS  have  different amplitudes, they must be normalized to make useful comparisons. For this comparison, a ratio 'R' is determined, which is directly proportional to SpO2. Before the equations for R and SpO2 are introduced, it should be noted that SpO2 approximates arterial oxygen saturation (SaO2). SpO2 measurements are commonly found in fitness/medical applications due to its good approximation of SaO2. [2] The following equation for R is known as 'ratio of ratios:'

<!-- image -->

Once R is determined, a curvilinear approximation or a lookup table can be used to determine the SpO2 estimate. This data is typically collected by empirical methods where numerous subjects are used. Age, skin  tone,  overall  health,  and  medical  conditions  can  affect  the  accuracy  of  the  SpO2  measurement. Below is a linear approximation example derived from a best-fit straight-line approximation of SpO2 vs. R data (S. Prahl [3] ) between the R-range of 0.4 to 3.4:

<!-- formula-not-decoded -->

Note: The  MAX30101  EV  kit  GUI  can  log  data  in  CSV  format,  but  post-processing  is  required  when MAX30101  is  used  in  an  application  to  determine  HR  and/or  SpO2.  This  user  guide  provides  a  brief mention  of  the  challenges  associated  with  post  processing  and  how  a  user  can  make  sense  of  the graphical data.

## Default EV Kit

When the user initiates the MAX30101 EV kit GUI, Figure 2 shows what the GUI should look like. Two very basic example algorithms are provided with the GUI. These simple algorithms provide numerical estimates of HR and SpO2.

The GUI allows the user to log raw data from the ADC. While the Maxim Integrated user interface can be used  to  visually  determine  functionality  of  the  MAX3010x  device,  post  processing  is  required  to determine the numerical values of HR and SpO2.

The  main  GUI  window,  on  the  left,  has  graphical  plots  for  optical  measurements  and  accelerometer measurements.  The  optical  measurements  show  data  corresponding  to  the  LED  mode  selected.  For example, if LED slot 1 has '3 LED3(Green)' selected and LED slots 2 to 4 have '0 Disabled' selected, then optical measurements only show green measurements when the GUI is operational. The accelerometer measurement plot shows three axes of linear acceleration.

On the left, Mode Configuration, Settings, LED currents, Proximity, and LED Mode Timing slot settings are provided for the user to configure the MAX30101 device.

Figure 2. Default EV Kit GUI screen.

<!-- image -->

## Flowchart for General EV Kit Operation

The  flowchart  below  ( Figure  3 )  shows  a  general  setup  for  getting  started  with  MAX30101.  The  user should make sure that the sensor board and microcontroller are connected properly.

Figure 3. General setup for using MAX30101.

<!-- image -->

## Implementing Specific Configurations

Changing the GUI settings is intuitive and allows the user to experiment with them before use. However, it is important to note that if the user wants to read or write new register values, the MAX30101 GUI needs to  be  operational.  This  can  be  extremely  useful  as  this  provides  direct  access  to  the  registers  of  the operational MAX30101. The user should study the MAX30101 data sheet in depth and use this user guide to optimize MAX30101 use. Figure 4 shows how the registers can be accessed during operation followed by a recommended way of using the MAX30101 EV kit for heart rate (HR) and SpO2.

<!-- image -->

Figure 4. Accessing registers while the EV kit GUI is in operation.

<!-- image -->

## Expected Heart-Rate (HR) Signals

Before discussing the recommended register configurations, Figure 5 , Figure 6 , Figure 7 ,  and Figure 8 show what the expected heart-rate signal should look like and what happens when LED-current settings are  changed.  Ideally, applications  requiring  a  good HR  signal  require  a  higher  LED current.  But  if  low power consumption is desired, then the user should consider lowering the LED current. The issue with this is that the SNR lowers when reducing pulse width and sample rate. To resolve this issue, the user should try different LED currents to determine an optimal setting. Figure 5 through Figure 8 show HR signals when captured at average currents of 0.04mA (peak = 1), 0.13mA (peak = 3.125), 0.20mA (peak = 5.078125), and 0.41mA (peak = 10.15625). The peak value refers to the peak current level for the LEDs in mA.

Note: Green LEDs are typically used for wrist HR monitoring instead of Red or IR LEDs, sensing blood pulsations where perfusion is reduced. The Green PPG is influenced by DC to a smaller degree. [4]

Figure 5. Data recorded by the GUI when a Green LED is used at 0.04mA.

<!-- image -->

Figure 6. Data recorded by the GUI when a Green LED is used at 0.13mA.

<!-- image -->

<!-- image -->

Figure 7. Data recorded by the GUI when a Green LED is used at 0.20mA.

<!-- image -->

Onfedev1.1 (2015Apr2)

Figure 8. Data recorded by the GUI when a Green LED is used at 0.41mA.

The  MAX3010x  digitizes  the  photo-diode  signal  using  an  internal  ADC.  As  can  be  seen  in  the  figures above, Red and IR-ADC code 'flatlined' at 0 as these LEDs were disabled. The motion was kept to a minimum, as can be seen by the flat line on the accelerometer axes. While keeping all settings the same in  each  configuration  (Figure  5  to  Figure  8),  only  the  LED  currents  were  changed.  As  the  GUI  was designed to auto-scale the ADC output signal, the y-axis range changes as displayed in the above figures. The  ADC  count  (on  the  y  axis  of  Green  ADC  code)  shows  the  peak-to-peak  counts  increased  as  the current was increased. Higher LED current results in a brighter LED. These figures illustrate that no HR signal was captured at 0.04mA (peak = 1). The current had to be about 0.20mA (peak = 5.078125) for MAX30101 to capture the signal.

L82DH.032

MA130101

Note: The user can change settings to measure an improved HR signal if necessary.

## Expected SpO2 Signals

Using the same procedure mentioned above for the Expected Heart-Rate Signals ,  LED currents can be minimized, but need to be kept high enough so that a good SpO2 signal is captured. Since Red and IR LEDs  are  being  used,  the  user  can  configure  each  LED  amplitude  (i.e.,  current)  to  find  the  optimal configuration for their application. Figure 9 shows a possible configuration when SpO2 mode is being used. A 0.41mA (peak = 10.15625) average signal setting is used for both LEDs. The user should note that  the  two  signals  (Red  and  IR)  are  in  sync  while  their  amplitudes  have  different  strengths.  Post processing requires the user to first normalize the data, as mentioned in the In-Depth Discussion , and then use the normalized Red and IR to find a ratio corresponding to the SpO2.

Figure 9. Data recorded by the GUI when Red and IR LEDs are used at 0.41mA.

<!-- image -->

## General Recommendations

Before proceeding, it should be noted that a pulse width tells how long in time a signal is active for. In terms  of  power  consumption,  the  longer  a  signal  is  active,  the  more  energy  it  consumes.  The  drive frequency for the LEDs is selected by the sample rate. Correspondingly, a higher sample rate results in a higher drive frequency, thereby consuming more energy.

The  ideal  option  for  a  wearable  application  is  to  choose  lower  pulse  width  combined  with  a  lower sample rate to minimize energy consumption. However, this does not work since pulse width has an inverse  relationship  with  the  sample  rate.  This  follows  from  the  reasoning  that  a  higher  pulse  width corresponds to a lower drive frequency and vice versa.

Figure 10. Pulse width example.

<!-- image -->

Figure 11 and Figure 12 show what the allowed settings are for HR (single LED mode), and SpO2 (dual LED mode). The shaded boxes correspond to settings that are not allowed. The user should adjust the pulse width and samples per second to determine the best settings for their application.

Figure 11. Allowed settings for heart rate configuration.

<!-- image -->

| SAMPLES | PULSE WIDTH (μS) | PULSE WIDTH (μS) | PULSE WIDTH (μS) | PULSE WIDTH (μS) |
| - | - | - | - | - |
| PER SECOND | 69 | 118 | 215 | 411 |
| 50 | 0 | 0 | 0 | 0 |
| 100 | 0 | 0 | 0 | 0 |
| 200 | 0 | 0 | 0 | 0 |
| 400 | 0 | 0 | 0 | 0 |
| 800 | 0 | 0 | 0 | 0 |
| 1000 | 0 | 0 | 0 | 0 |
| 1600 | 0 | 0 | 0 |  |
| 3200 | 0 |  |  |  |
| Resolution (bits) | 15 | 16 | 17 | 18 |

Figure 12. Allowed settings for SpO2 configuration.

<!-- image -->

## SPO2 Register-Level Operation

The  default  mode  is  for  pulse-oximetry  (SpO2)  measurements  using  Red  and  IR  LEDs  only.  These selections are bolded on the GUI screen.

## Register Map and General Guidelines

Figure 13 is also provided in the MAX30101 data sheet. The different registers are grouped together for convenience.

The Mode Configuration (0x09) register is used for shutdown control (SHDN), reset control (RESET), HR mode, SpO2 mode, and multi-LED mode. Shutdown control allows the user to put MAX30101 in powersaving mode. When the reset bit is set to one, all configuration, threshold, and data registers are reset to their power-on state through a power-on reset. Mode [3:0] allows the user to choose the modes such as HR, SpO2, or Multi-LED.

## Mode Configuration (0x09)

| MODE[2:0] | MODE | ACTIVELEDCHANNELS |
| - | - | - |
| 000 | Do not use | Do not use |
| 001 | Do not use | Do not use |
| 010 | Heart Ratemode | Red only |
| 011 | SpO2mode | Red and IR |
| 100-110 | Do not use | Do not use |
| 111 | Multi-LEDmode | Green,Red,and/or IR |

SpO2 Configuration (OxOA)

<!-- image -->

<!-- image -->

| REGISTER | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 | REG ADDR | POR STATE | R/W |
| - | - | - | - | - | - | - | - | - | - | - | - |
| SpO2 Configuration |  | SPO2_ADC_RGE<1:0> | SPO2_ADC_RGE<1:0> | SPO2_SR[2:0] | SPO2_SR[2:0] | SPO2_SR[2:0] | LED_PW[2:0] | LED_PW[2:0] | 0xOA | 0x00 | R/W |

| SPO2_ADC_RGE[1:0] | LSB SIZE (pA) | FULL SCALE (nA) |
| - | - | - |
| 00 | 7.81 | 2048 |
| 01 | 15.63 | 4096 |
| 02 | 31.25 | 8192 |
| 03 | 62.5 | 16384 |

Figure 13. Mode register, available modes, and SpO2 registers.

| Figure 12. | SpO2 registers |
| - | - |

SpO2\_ADC\_RGE corresponds to SpO2 ADC Range Control where bits can set the SPO2 sensor ADC's fullscale range from 2048nA to 16384nA. The default full-scale range is 8192nA.

SPO2\_SR corresponds to SpO2 Sample Rate Control where bits can set the effective sampling rate with one sample consisting of one IR pulse/conversion and one Red pulse/conversion. The default sampling rate is 100 samples per second (Hz).

LED\_PW corresponds to LED pulse width. IR, Red, and Green have the same pulse width, but this pulse width can be varied from 69µs to 411µs. ADC resolution is proportional to the pulse width. As pulse width is increased, ADC resolution is also increased. This is shown in Figure 14 .

Figure 14. LED pulse-width control.

| LED_PW[1:0] | PULSE WIDTH (μS) | ADC RESOLUTION (bits) |
| - | - | - |
| 00 | 69 (68.95) | 15 |
| 01 | 118 (117.78) | 16 |
| 10 | 215 (215.44) | 17 |
| 11 | 411 (410.75) | 18 |

In  SpO2 mode, each sample consists of 6 bytes of data and each byte requires an I 2 C read to read a sample. Refer to FIFO section for a detailed discussion on FIFO operation.

## LED-Pulse Amplitude and Current Control

As SpO2 mode and Heart rate mode both employ LEDs, the following section applies to both modes. It provides register level insight into LED pulse control.

Figure  15 is  provided  in  the  MAX30101  data  sheet.  The  different  registers  are  grouped  together  for convenience.

LED-pulse amplitude registers (0x0C to 0x10) allow the user to set the typical LED current in milliamps (mA). This can be adjusted from 0.0mA to 50mA peak amplitude.

Multi-LED  mode  allows  the  user  to  determine  which  LEDs  are  active.  This  mode  is  divided  into  a maximum of four FIFO time slots which can be modified using SLOT bits (i.e., SLOT 2 [2:0], SLOT 1 [2:0]). The slots also determine the size of the sample. For example, if one slot is being used, then one sample is 3 bytes long. If two slots are being used, then the sample size becomes 6 bytes long, and so on. The figure below also shows which bit configuration should be used for the LED being used. For instance, to turn on Green LED, the SLOT bit setting should be 011.

Multi-LED mode can also be used in proximity mode. Here the PILOT\_PA bits set LED power and SLOT settings 101, 110, and 111 allow the user to choose active LEDs during proximity mode.

LED PulseAmplitude(0x0C-0x10)

Figure 15. LED-pulse amplitude register and multi-LED mode control registers.

<!-- image -->

## SpO2 Recommended Configuration

A  recommended  methodology  is  presented  here  for  determining  an  appropriate  configuration  and operating  profile  for  the  use  of  Maxim  Integrated's  MAX30101  SpO2  sensor  device.  While  differing applications (e.g., fingertip, forehead, ear, etc.) influence corresponding settings, the basic procedure is similar for most use cases.

Disclaimer: This document addresses only the signals that are derived from the MAX30101 device. That is, only the ADC outputs from the Red LED and Infrared LED channels are considered. Thus, settings are recommended  that  maximize  signal-to-noise  ratios,  while  preserving  dynamic  range  and  minimizing operating power. The ultimate test of performance vs. settings should be evaluated using an algorithm designed to process pulse oximeter digital data.

1. Set  the  SPO2\_ADC\_RGE[1:0]  to  00  to  place  the  ADC  in  its  highest  gain  setting  (full  scale  = 2.048µA). Leave the Pulse Amplitude setting at the default value for now (approximately 10mA). Both the Red and IR channels should be set to the same value.

If the channel is saturated, adjust the gain setting to the next lower setting (SPO2\_ADC\_RGE[1:0] = 01). Adjust the gain setting (SPO2\_ADC\_RGE[1:0]) until the signal is somewhere between ¼ full scale (FS) and ¾ FS. The user should be looking at the average level of the DC + pulsatile signal.

Note: A pulsatile signal is typically less than 1% of the FS range.

Note: A user can use a setting level where operation is outside the ¼ to ¾ FS range. The above procedure is meant as a general guide to make a user aware of the dynamic range available. The use  case  needs  to  be  fully  characterized  with  multiple  test  subjects  and  appropriate  ambient conditions. The gain setting (along with the pulse amplitude, width, sample rate, etc.) must be selected so that the sensor has appropriate dynamic range for the use case.

2. Next set the SpO2 LED current settings (LED1\_PA [7:0] and LED2\_PA[7:0]). The default value is approximately  10mA.  This  value  can  typically  be  reduced  to  save  power.  The  amplitude  and pulse-width settings can be adjusted to lower power. However, this sets signal-strength level. The user must make the decision of acceptable signal strength vs. power level.

If  the  signal  strength  is  low  enough,  the  gain  setting  can  be  lowered,  adjusting  the  dynamic range. If  low  power operation is desired, an iterative process between adjusting the dynamic range and the LED amplitude occurs until desired settings are found.

Figure 16 shows the MAX30101 SpO2 signals. Distinct and synchronized pulsatile signals must exist on both the Red and IR channels for further SpO2 processing. This graph is in our EV kit data sheet.

Figure 16. Red and IR showing SpO2 signals in sync.

<!-- image -->

Using  the  EV  kit,  a  user  can  lower  the  current  amplitudes  until  the  synchronized  signals  disappear (visually). Putting some margin on this setting (e.g., double the current setting) can give a user a starting point for use case evaluations.

Note: This  setting  level  should not be  used  for  determining  the  final  setting  configuration.  It  is  highly recommended that a user collect data and set the performance level with the use of an SpO2 algorithm. In  this  manner,  a  user  can  optimize  the  power  setting  vs.  performance  metric  of  choice  (e.g.,  SNR, perfusion index, PPG var, etc.).

## Heart Rate Monitoring for Wrist Application:

As mentioned previously, Red and IR LEDs can be used to measure heart rate. However, they are not as effective for wrist measurements. The wrist is generally not a convenient place for capturing HR and/or SpO2 signals. A higher energy signal (Green LED) is used for wrist applications because of diminished blood perfusion in the wrist. To configure the EV kit for wrist HR measurements, several settings must be changed. The first is to change the Mode Configuration selection to 'LED.' Figure 17 shows the initial SpO2 screen and the screen when the LED is selected.

Figure 17a and 17b. SpO2 mode and LED mode (for wrist HR applications).

<!-- image -->

When the 'LED' Mode Configuration is selected, the LED Mode: Timing Slots window is highlighted. This mode implements all three LEDs in operation. Figure 18 shows this default configuration.

Figure 18. LED-mode timing slots.

<!-- image -->

Two Maxim Integrated example algorithms are included in the EV kit GUI. These basic algorithms are supplied  for  demonstration  purposes  only  and  Maxim  Integrated  does  not  guarantee  their  accuracy. Further,  these  algorithms  do  not  provide  motion  compensation.  To  use  the  algorithms  for  wrist  HR measurements, the following modifications are required:

1. Change LED slot 1 to '3LED3 (Green).'
2. Disable LED slot 2.
3. Disable LED slot 3 (automatically disables when slot 2 is disabled).

After these changes are made, the GUI screen looks like Figure 19 .

Figure 19. LED mode timing slots for wrist HR measurements.

<!-- image -->

Wrist HR measurements generally require higher signal levels. This can be accomplished by adjusting the ADC FS range to 4096nA and/or adjusting the LED currents ( Figure 20 ).

Figure 20. Changing the Green LED current.

<!-- image -->

While the GUI is not operating, all three plots (Red, IR, and Green) are visible on the GUI screen. As soon as Start Monitor is engaged, only the Green LED measurement is active ( Figure 21 ).

Figure 21. Wrist HR measurement using the MAX30101 EV kit.

<!-- image -->

The configuration of the LED3 (Green) through LED slot 1 allows the computation of the heart rate using the  simple  algorithms  that  are  supplied  with  the  EV  kit  GUI.  The  next  section  shows  how  a  user  can increase the Green LED signal.

## Increasing the Green LED Signal

Within the Integrated Circuit, Channel 3 (i.e., Green LED) is tied internally to Channel 4. Thus, a user can configure the drive signal to a  higher  level. While  the  GUI  is  running,  select 'Options'  from  the  pulldown tab. Next, select 'Register Access' ( Figure 22 ).

Figure 22. Register access while the GUI is operating.

<!-- image -->

Four new windows appear showing a 'Registers' selection, value, Read Command ('Rd') button, and a Write Command ('Wr') button ( Figure 23 ).

The  changing  of  register  values  can  only  occur  while  the  GUI  is  operational.  As  soon  as  the  GUI  is stopped, the S/W returns to its default setup configuration.

Figure 23. GUI register access.

<!-- image -->

Next, select the 'LED4GreenPulseAmp' register, fill in the value of '0xFF,' and hit 'Wr.' The Green LED is configured to its maximum level of approximately 80mA. Any value between '0x00' and '0xFF' can be selected ( Figure 24 ).

Figure 24. Input values in LED4GreenPulseAmp register.

<!-- image -->

## Register Map

## Interrupts

Figure 25 is provided in the MAX30101 data sheet.

## Interrupt Status (0x00-0x01)

Figure 25. Interrupt status and interrupt enable registers.

<!-- image -->

The interrupts triggered by Interrupt status 1 and Interrupt status 2 are as follows: FIFO almost full flag (A\_FULL),  new  FIFO  data  ready  (PPG\_RDY),  ambient  light  cancellation  overflow  (ALC\_OVF),  proximity threshold triggered (PROX\_INT), power ready flag (PWR\_RDY).

As ambient light can easily introduce error into the HR and SpO2 measurement, MAX30101 incorporates an Ambient Light Correction (ALC) feature that removes ambient light. Generally, the goal is to minimize the  ambient  light  to  isolate  the  desired  signal.  As  such,  ambient  light  should  be  kept  in  mind  when designing enclosures and spacing of the photodiodes from the skin. In terms of the register map, it is important to note the ALC\_OVF interrupt indicates that ambient light cancellation function has reached its maximum light and is affecting the output of ADC.

## Data Streaming and FIFO Operation

Figures 26 and 27 are provided in the MAX30101 data sheet.

FIFO (0x04-0x07)

Figure 26. FIFO registers.

<!-- image -->

Figure 27. FIFO\_A\_FULL registers and how they correspond to number of samples in FIFO.

<!-- image -->

| FIFO_A_FULL[3:0] | ALMOST FULLINTERRUPT TRIGGER (NO. OF SAMPLESIN THE FIFO) |
| - | - |
| 0x0h | 0 |
| 0x1h | 1 |
| 0x2h | 2 |
| 0x3h | 3 |
| OxFh | 15 |

FIFO\_WR\_PTR (FIFO write pointer) points to where MAX30101 writes the next sample. Every time a new sample  is  pushed  onto  the  FIFO,  this  pointer  advances.  FIFO\_RD\_PTR  (FIFO  read  pointer)  points  to where the processor gets the next sample from FIFO. Every time a sample is pushed from the FIFO, this pointer advances. OVF\_COUNTER (FIFO overflow counter) counts number of samples lost when the FIFO can no longer accept new samples. It is reset to zero when a complete sample is pushed from the FIFO.

Note: Often in applications, the user might want to reread their samples from FIFO in case their data gets corrupted. Decrease the value of FIFO\_RD\_PTR by one to reread the FIFO\_DATA register.

While the FIFO can hold up to 32 samples of data, the FIFO depth can be adjusted depending on the number of (LED) channels used. FIFO can store Green, IR, and Red ADC data. Since each sample consists of three channels and each channel signal is stored as a 3-byte data signal, this equates to 9 bytes of data per sample.

Note: Reading  or  burst  reading  the  FIFO\_DATA  register  does  not  automatically  advance  it.  Similarly, reading bytes after 0xFF does not reset the address pointer to 0x00.

SMP\_AVE (bits 7:5 in 0x08) are used to select number of samples averaged per FIFO sample. Adjacent samples in each channel can be averaged by writing to this.

FIFO\_ROLLOVER\_EN bit allows the user to update the FIFO. When the FIFO is completely full, room for new  data  can  only  be  made  if  FIFO\_DATA  is  read  or  if  FIFO\_WR\_PTR/FIFO\_RD\_PTR  positions  are changed. In this case, the purpose of the FIFO\_ROLLOVER\_EN bit is that when it is set, the FIFO address rolls to zero and allows new data to fill the FIFO.

FIFO\_A\_FULL bits allow the user to determine the number of samples in the FIFO by adjusting when to trigger A\_FULL interrupt (bit 7 in Interrupt Status 1 register).

## Recommended Practices:

- Reset (0x00) FIFO\_WR\_PTR, FIFO\_RD\_PTR, and OVF\_COUNTER when starting a new heart rate or SpO2 conversion.
- Try  to  avoid  writing  to  FIFO\_WR\_PTR,  OVF\_COUNTER,  and  FIFO\_DATA.  They  automatically advance when data is inputted by MAX30101. Only FIFO\_RD\_PTR should be written if needed (to reread samples for instance).

## Proximity Detection

Note: Entering or exiting the proximity mode clears the FIFO. A flowchart ( Figure 28 ) is provided for setting up  proximity  detection.  This  provides  a  general  guideline  and  the  user  should  use  their  own  code  for implementing proximity  detection  while  keeping  this  in  mind.  Although  the  flowchart  stops  at  'end,'  it should be noted that 'end' means that proximity detection has been verified.

Figure 28. General guidelines for setting up and verifying the proximity detection function.

<!-- image -->

Note: Proximity detection usually uses IR for detection, thereby avoiding visual detection of visible light.

## Post-Processing

Post-processing  requires  several  steps  which  include  filtering,  peak-to-peak  detection,  normalization, and digital signal processing. Many users usually want a simpler way of understanding the raw data that they are capturing. A basic method shows the use of the ADC code that is visible in the GUI ( Figure 29 ).

Note: For useful measurements, use the appropriate post-processing techniques.

## Heart-Rate Post-Processing Using ADC Code

Go to the file, choose 'log,' and save the file. Then, with your finger touching the sensor, click on 'start monitor.' The heart-rate signal can then be verified visually from the graphical plot on the GUI. Collect the data for a few seconds, then go back to file and click on 'log' to finish saving it. Next, open the file in Microsoft Excel, or any spreadsheet software, and graph 'Raw data' on the y axis and the time on the x axis. The user should get a graph like the one in Figure 29 .

Figure 29. ADC code plotted with respect to time.

<!-- image -->

One period is shown in Figure 30 . The numbers 1 and 2 identify the two peaks (1 = systolic, 2 = diastolic) in the signal. Heart rate is found by measuring the time between consecutive systolic peaks and then multiplying it by 60. It should be noted that often the time (on the horizontal axis) is not in seconds which is why the user should convert it before calculating their heart rate. For this example, HR was calculated to be 53 bpm.

Figure 30. One period of the ADC code plotted with respect to time.

<!-- image -->

## SpO2 Post-Processing Using ADC Code

A  similar  procedure  was  followed  to  log  Red  and  IR  data  from  the  GUI. Figure  31 was  plotted  in Microsoft® Excel®.

Figure 31. IR and Red Raw data for SpO2 processing.

<!-- image -->

As mentioned in the In-Depth Discussion , DC and AC components should be verified first. The next step is to normalize the two (by taking the ratio of AC to DC) and then finding a value 'R,' which is the ratio of normalized Red to normalized IR data. Finally, a linear approximation can be used to find SpO2.

In Figure 31, the DC component was found by using a straight-line approximation between two valleys. Let's label the points first. Call the valley between 50 to 100 '1' and the valley between 150 to 200 '3.' The peak between 150 and 200 is called '2.'

The DC component is the offset of the AC signal, which can be found by first drawing a line between 1 and 3 and then drawing a line parallel to the y axis from 2 to the line connecting 1 and 3. The DC value is the point where the two lines intersect.

The AC component on the other hand is the distance between the peak ('2') and the DC value. These calculations are shown in Figure 32 .

Figure 32. Hand calculations needed for SpO2.

<!-- image -->

The AC and DC components are labeled above each graph. The following equations were used to first find 'R' and then SpO2.

SpO2 = 104 - 17R = 104 - 17 (0.43) = 96.8%

<!-- image -->

## Enclosure Consideration

Since  the  MAX3010x is used for optical applications, the user must minimize the amount of ambient light exposure to maximize its performance. Ambient light consists of all the light that is not part of the intended signal (i.e., sunlight, room lights, etc.). Additionally, as the enclosure can be in contact with human skin  for  long  periods  of  time  (e.g.,  fitness  applications),  an  enclosure  made  of  biocompatible material should be used. It should be kept in mind that while MAX30101 works the best when it is in direct contact with human skin. The enclosure typically incorporates some distance between MAX30101 and skin which causes measurement degradation.

With these factors in mind, the following recommendations are given:

- 1) Use optical walls to minimize crosstalk between LEDs and photodiodes.
- 2) Create enclosure designs that minimize ambient light.
- 3) Use biocompatible materials for the enclosure.
- 4) Use optical computer simulations to help guide the design of the sensor-tissue interface. The use of optical resins or optical-grade lens films (with air gaps) for water (i.e., sweat) resistance can greatly affect the optical system performance.

## Troubleshooting

## Firmware

If  MAX30101 is disconnected without first exiting the GUI, the firmware on the microcontroller might get corrupted. This can be confirmed by disconnecting and then connecting the microcontroller. If the two  lights  (green  and  red)  on  the  microcontroller  do  not  turn  on  or  if  they  keep  flashing  without stopping, then the firmware might be corrupted. In this scenario, the firmware must be reflashed and tested again using the GUI. The suggested software for this operation is Silicon Labs Flash Programming Utility. It is not provided with the EV kit but can be found on the Silicon Labs website.

A step-by-step procedure is shown in Figure 33 for reflashing firmware by connecting a Silicon Labs USB Debug Adapter to pins (J2) and PC. It should be noted, however, that if the pins (J2) are not provided, as they are removed sometimes when packaging the microcontroller in an enclosure, the user cannot flash new firmware.

Figure 33. Where the USB Debut Adapter should be connected for reflashing.

<!-- image -->

Download Silicon Laboratories Flash Utility ( Figure 34 ).

Figure 34. Silicon Laboratories Flash Utility.

<!-- image -->

The following steps flash the firmware on the microcontrollers:

- Enumerate USB (since Silicon Labs USB Debug Adapter is being used).
- Select USB Debut Adapter .
- Select Connect .
- Click on the tab Download HEX File/Go/Stop .
- Browse and select the hex file for firmware.
- Select Download .
- Go back to the tab Connect/Disconnect .
- Select Disconnect .

## Ambient Light

Sometimes the ambient light in the room can also affect the HR-SpO2 measurements. The flickering of lights  in  a  room  or  light  coming  from  a  monitor  or  laptop  can  contribute  noise  to  the  intended measurement.

The 'spikes' that can be seen below are characteristic of flickering lights. As such, if the user notices a regularity in spikes in the intended signal ( Figure 35 ),  they should try to go in a darker room or cover MAX30101 to minimize the ambient light. For comparison, Figure 36 shows what the signal would look like if MAX30101 was used in a completely dark room.

Figure 35. Regularity in spikes indicating possible ambient light.

<!-- image -->

Figure 36. No spikes and low-ADC code indicating a dark room.

<!-- image -->

## References

- [1] Wukitsch, M. W., Petterson, M. M. T., Tobler, D. R., &amp; Pologe, J. A. (1988). Pulse oximetry: analysis of theory, technology, and practice. Journal of Clinical Monitoring , 4 (4), 290-301.
- [2] Rusch, T. L., Sankar, R., &amp; Scharf, J. E. (1996). Signal processing methods for pulse oximetry. Computers in biology and medicine , 26 (2), 143-159.
- [3] Tabulated Molar Extinction Coefficient for Hemoglobin in Water, Scott Prahl, http://omlc.org/spectra/hemoglobin/summary.html

[4]  Vizbara,  V.,  Solosenko,  A.,  Stankevicius,  D.,  Marozas,  V.  (2013)  Comparison  of  green,  blue,  and infrared light in wrist and forehead photoplethysmography.

## Figures

Figure  1:  J.  G.  Webster,  "Design  of  Pulse  Oximeters",  Series  in  Medical  Physics  and  Biomedical Engineering, Taylor &amp; Francis, New York, USA, 1997.

## Trademarks

Excel and Microsoft are a registered trademarks and Microsoft is a registered service mark of Microsoft Corporation.

©2018 by Maxim Integrated Products, Inc. All rights reserved. Information in this publication concerning the devices, applications, or technology described is intended to suggest possible uses and may be superseded. MAXIM INTEGRATED PRODUCTS, INC. DOES NOT ASSUME LIABILITY FOR OR PROVIDE A REPRESENTATION OF ACCURACY OF THE INFORMATION, DEVICES, OR TECHNOLOGY DESCRIBED IN  THIS  DOCUMENT.  MAXIM  ALSO  DOES  NOT  ASSUME  LIABILITY  FOR  INTELLECTUAL  PROPERTY  INFRINGEMENT  RELATED  IN  ANY MANNER TO USE OF INFORMATION, DEVICES, OR TECHNOLOGY DESCRIBED HEREIN OR OTHERWISE. The information contained within this document has been verified according to the general principles of electrical and mechanical engineering or registered trademarks of Maxim Integrated Products, Inc. All other product or service names are the property of their respective owners.