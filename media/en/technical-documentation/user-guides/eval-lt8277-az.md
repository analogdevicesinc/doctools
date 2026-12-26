<!-- lastmod 2023-12-06 -->
<!-- image -->

## General Description

Evaluation circuit EVAL-LT8277-AZ is a dual-phase nonsynchronous  high-power  step-up  converter  featuring  the LT8277.  It  regulates  the  output  voltage  up  to  60V  and drives up to a 3A load at 60V when the V IN  is between 9V and 36V. The EVAL-LT8277-AZ runs at 200kHz switching frequency  with  the  ability  to  turn  on  spread  spectrum frequency modulation (SSFM) for reduced EMI emission. It  can  run  with  or  without  SPI  communications.  Multiple EVAL-LT8277-AZ can be paralleled to deliver more output power. A graphic user interface (GUI) is available when connected to a DC2026C Linduino One demo circuit.

The  LT8277  is  a  dual-phase  interleaved  current  mode boost  and  SEPIC  controller.  It  has  a  wide  input  voltage range  from  3V  to  40V  and  an  adjustable  switching frequency between 100kHz and  2MHz.  The  EVALLT8277AZ  enables  users  to  easily  evaluate  LT8277's features,  like  the  SPI  interface,  PGOOD  output  status reporting, frequency synchronization, clock output for 4- or 8-phase operation, etc. Users could change the R T  resistor to set the circuit's switching frequency, change ENABLE resistors to set the minimum input voltage when the circuit starts operation and change V C  pin components to adjust loop compensation.

With  SPI  control,  EVAL-LT8277-AZ  can  set  the  output voltage from 9V to 60V in a 0.5V step. The SPI interface also configures on/off of the clock output (CLKOUT pin), clock output phase shift, speed of soft start, and keep/drop

## Performance Summary (TA = 25°C)

| PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - |
| Input Voltage PV IN Range | Operating | 9 |  | 36 | V |
| Switching Frequency | R8 = 200k Ω |  | 200 |  | kHz |
| Output Voltage Range V OUT | Set by SPI Interface | 9 |  | 60 | V |
| Max. Output Current I OUT | V IN = 9V, V OUT = 60V |  |  | 3 | A |
| PV IN Undervoltage Lockout (Falling) | R9 = 383k Ω , R12 = 82.5k Ω |  | 7.1 |  | V |
| PV IN Turn-On Voltage (Rising) | R9 = 383k Ω , R12 = 82.5k Ω |  | 8.4 |  | V |
| Efficiency | V IN = 12V, V OUT = 60V, I OUT = 3A |  | 92 |  | % |

## EVAL-LT8277-AZ

## High Power Multiphase Step-Up Controller

phase two at light load conditions. The MODE pin controls the watchdog timer of the SPI interface. The JP3 jumper sets the MODE pin voltage or enables GUI control of the MODE pin. For a detailed way of using the SPI interface and MODE pin, refer to the EVAL-LT8277-AZ GUI manual.

The EVAL-LT8277-AZ features an input EMI filter for low emissions. Inductor current is sensed by sensing resistors, while DCR sensing is available. Power-stage MOSFETs and diodes are optimized to achieve high efficiency. The PCB  has  large  copper  planes  and  extensive  vias  for excellent high-power thermal performance.

The LT8277 data sheet gives a complete description of the device, operation, and applications information. The data sheet must be read in conjunction with this user guide for EVAL-LT8277-AZ. The LT8277RUDCM#WPBF is assembled in a 3mm x 4mm, Plastic Side-solderable QFN package with a thermally enhanced ground pad. A proper board layout is essential for maximum thermal performance. Refer to the data sheet layout considerations section.

Windows ® -based graphical user interface (GUI) software is available for use with the EV kit and can be downloaded from  the  LT8277  website.  Follow  the  EVAL-LT8277-AZ GUI  manual  for software installation and evaluation guidance.

Design  files  for  this  circuit  board  are  available  at www.analog.com .

## Quick Start Procedure

## How to Operate in Non-SPI Mode

The EVAL-LT8277-AZ is easy to set up to evaluate the performance of the LT8277. Follow the steps below:

1. With the power off, connect the load between the V OUT  and GND terminals. Connect the ENABLE terminal to GND to keep the circuit shut down. With the power off, connect the input power supply to the PV IN  and GND terminals. Make sure that the input voltage does not exceed 36V.
2. Set JP1 to NO SYNC/SSFM or SSFM position.
3. Set JP3 to 60V or 36V.
4. Turn the input power supply on and make sure the voltage is between 9V and 36V to start the operation.
5. Release the connection between ENABLE and GND.
6. Observe the output voltage at 60V or 36V, depending on JP3 selection, with an output current ranging from 0A to 3A.

## How to Operate in SPI Mode

1. Follow the EVAL-LT8277-AZ GUI manual to download, install, and setup the SPI GUI interface.
2. With the power off, connect the load between the V OUT  and GND terminals. Connect the ENABLE terminal to GND to keep the circuit shut down. With power off, connect the input power supply to the PV IN  and GND terminals. Make sure the input voltage does not exceed 36V.
3. Set JP1 to the 'NO SYNC/SSFM' or 'SSFM' position.
4. Set JP3 to the 'EXT\_CTRL' position to enable GUI control of the MODE pin.
5. Connect a ribbon cable (CA2440) between the J5 communication connection and a Linduino One (DC2026C) demo circuit.
6. Connect a USB cable between a PC and the DC2026C.
7. Start the GUI program.
8. Turn the input power supply on between the PV IN  and GND terminals and make sure the voltage is between 9V and 36V to start operation.
9. Release the connection between ENABLE and GND.
10. Use the GUI to evaluate the performance of the EVAL-LT8277-AZ.

## Setup Diagram

Figure 1. Setup Diagram for EVAL-LT8277-AZ

<!-- image -->

## Performance

Conditions: PV IN  = 12V, V OUT  = 60V, I OUT  = 3A, f SW  = 200kHz, T A  = +25°C

<!-- image -->

Figure 2. EVAL-LT8277-AZ Thermal Image

Figure 3. Efficiency vs. Input Voltage

<!-- image -->

Figure 4. Transient Response

<!-- image -->

## Schematic

<!-- image -->

## Revision History

| Revision Number | Revision Date | Nature of Change | Page Number |
| - | - | - | - |
| Rev 0 | 10/23 | Initial Release | - |

ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY RESULT FROM ITS USE. SPECIFICATIONS ARE SUBJECT TO CHANGE WITHOUT NOTICE. NO LICENCE, EITHER EXPRESSED OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS WHICH ADI PRODUCTS ALL INFORMATION CONTAINED HEREIN IS PROVIDED 'AS IS' WITHOUT REPRESENTATION OR WARRANTY. NO RESPONSIBILITY IS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS.