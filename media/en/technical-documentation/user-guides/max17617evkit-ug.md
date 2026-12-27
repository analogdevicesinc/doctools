<!-- lastmod 2025-01-22 -->
<!-- image -->

## General Description

The MAX17617EVKIT# evaluation kit (EV kit) features the MAX17617 electronic fuse (eFuse) set up for 5V to 28V operation with a 7A auto-retry current limit. A 3.3V buck regulator provides a voltage for pull-ups and logic to run indicator LEDs on the board. The board also includes an additional external N-channel field-effect transistor (FET) for reverse conduction protection.

## MAX17617EVKIT#

3V to 80V, 7A, Power-Limiter with OV, UV, Reverse Polarity, Loss of Ground Protection, and Power Limit

## Features and Benefits

- 3V to 80V Input Range
- 3V to 75V if Reverse Protection FET is used
- 3% Accurate Current Monitoring
- Programmable Current-Limit Response
- Reverse Voltage/Current Protection
- Loss of GND Protection
- 6% Accurate Power Limiting (Input or Output)
- -40°C to +125°C Operation
- 23-Lead, 4.5mm x 5.75mm, FC2QFN Package

Design  files  for  this  circuit  board  are  available  at www.analog.com .

Ordering Information appears at end of data sheet.

## Quick Start

## Configuration Diagram

Figure 1. MAX17617EVKIT# Board Connections

<!-- image -->

## Required Equipment

- 30V DC Power Supply with 7A minimum capability
- Adjustable Load (0A -8A)
- Digital multimeters (DMMs)

## Procedure

The EV kit is fully assembled and tested. Use the following steps to verify the board operations.

## Caution: Do not turn on the power supply until all connections are completed.

1. Verify that all jumpers are in their default positions.
2.  Set the DC power supply to 12V and connect it between V IN  and GND. Verify that PGOOD, ENABLE, and FLAG LEDs are all green.
3.  Check OVLO by gradually increasing the DC power supply voltage and verify at approximately 27.7 V IN . V OUT  begins to drop PGOOD, and the FLAG LED turns red.
4.  Gradually decrease the DC power supply voltage and verify at approximately 27 V IN . V OUT  returns to approximately VIN,  and PG and FLAG LEDs turn green.
5.  Set the DC power supply voltage to 10V and slowly increase the adjustable load current. At approximately 7A, verify VOUT drops significantly, and both PGOOD and FLAG LEDs turn red.
6.  Reduce adjustable load current, verify V OUT  returns close to V IN , and both PGOOD and FLAG LEDs turn green.

## Table 1. Jumper Connection Guide

| JUMPER | DEFAULT CONNECTION | FEATURE |
| - | - | - |
| JP1 | ENABLE | Enable or Disable MAX17617 |
| JP2 | PGOOD | Select between PGOOD and TJ |

## Detailed Description of Hardware

The MAX17617EVKIT# EV kit can be configured to evaluate user-defined input undervoltage lockout (UVLO), output UV sensing,  and  input  overvoltage  lockout  (OVLO)  thresholds  using  resistor-dividers.  The  overcurrent  (OC)  threshold  is determined by an external resistor connected from the SETI pin to GND. OC response is set by the resistance value of R14 (connected between ISTART/CLMODE pin to GND). The EV kit is configured for Auto-Retry current-limit response. Refer to the MAX17617 data sheet to  configure  other  OC  responses.  JP2  allows  the  user  to  select  pin  20  between operating as PGOOD or monitoring the die temperature (TJ). A resistor divider connected to PLIM sets the Power Limit. Use R23 for input power limiting or use R27 for output power limiting. The EV kit is populated for an 84W input power limit.

## Input Power Supply

The EV kit is powered by a 5V to 48V power supply connected between V IN  and GND. The EV kit features a 77.4 V C TVS at the input terminals, which limits the surge voltages and enhances protection.

## Power Supply for Logic Pins

A 3.3V Buck Regulator provides a 3.3V rail to connect the PG pin to a pull-up resistor. The 3.3V Rail also supplies power for logic chips to operate LED indicators.

## Enable

The MAX17617 internally pulls up to 1.5V when left floating. Use Jumper JP1 to connect the EN pin to either a pull-up resistor in the EN position or to GND in the DISABLE position.

## Table 2. EN (JP1) Settings

| JUMPER | SHUNT POSITION | SWITCH STATUS |
| - | - | - |
| JP1 | ENABLE* | ON |
| JP1 | DISABLE | OFF |

*Default Position

## PGOOD/TJ Pin 20

MAX17617 pin 20 (PGOOD/TJ) can be configured to either operate as an open-drain power good indicator or monitor die temperature. The PGOOD position connects pin 20 through a 100kΩ resistor to the 3.3V rail. The TJ position connects Pin 20 through a 10kΩ resistor to GND. Connecting pin 20 to GND with a 10kΩ to 20kΩ will monitor the internal die temperature.  TJ provides 652mV at 25°C and 854mV at +125°C, with a temperature slope of 2mV/°C. Refer to the MAX17617 data sheet for more details.

## Table 3. PGOOD/TJ (JP2) Settings

| JUMPER | SHUNT POSITION | SWITCH STATUS |
| - | - | - |
| JP2 | PGOOD* | PGOOD indicator |
| JP2 | TJ | Die Temperature |

*Default Position

## Undervoltage Lockout Threshold (UVLO)

Input undervoltage lockout is set using a voltage divider (R12 and R13) connected to the UVLO pin. Output undervoltage sensing is set using a voltage divider (R19 and R20) connected to the OUTUV pin. The EV kit is set for approximately 5V input UVLO and 5V output UV sensing. Refer to the MAX17617 data sheet for more details.

## Overvoltage Lockout Threshold (OVLO)

The overvoltage lockout threshold is set using a voltage divider (R21 and R22). The EV kit OVLO is set for approximately 28V. Refer to the MAX17617 data sheet for more details.

## Current-Limit Threshold

The EV kit connects SETI to GND through a 2.10kΩ resistor (R1). The EV kit is set for approximately 7A current limit. Use the following equation to calculate R SETI  for a different current-limit threshold.

<!-- formula-not-decoded -->

Where I LIM  is the desired current limit in mA. Refer to the MAX17617 data sheet for more details.

## Current-Limit Type Select

The three modes of the current limit are continuous, auto-retry, and latch-off. Program the mode by using R14. Different values of resistors select both the current limit type as well as the startup inrush current level. Refer to the MAX17617 data sheet for more details.

## Power Limit

A resistor divider connected to PLIM sets the power limit. Use R23 for input power limiting or use R27 for output power limiting. The EV kit is populated for an 84W input power limit. The power limit feature is disabled by connecting the PLIM pin to GND. Refer to the MAX17617 data sheet for more details.

## Ordering Information

| PART | TYPE |
| - | - |
| MAX17617EVKIT# | EV kit |

#Denotes RoHS-compliant.

## MAX17617EVKIT# EV kit Schematic

<!-- image -->

## MAX17617EVKIT# EV kit Schematic (continued)

<!-- image -->

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 10/24 | Initial release | - |

## Notes

ALL  INFORMATION  CONTAINED  HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY  RESULT  FROM  ITS  USE.  SPECIFICATIONS  ARE  SUBJECT  TO  CHANGE  WITHOUT  NOTICE.  NO  LICENSE,  EITHER  EXPRESSED  OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS, IN WHICH ADI PRODUCTS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.