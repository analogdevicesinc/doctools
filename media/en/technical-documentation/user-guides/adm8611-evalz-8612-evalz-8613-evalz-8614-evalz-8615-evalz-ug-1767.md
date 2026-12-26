<!-- lastmod 2020-07-29 -->
<!-- image -->

## ADM8611-EVALZ to ADM8615-EVALZ User Guide UG-1767

One Technology Way • P .O. Box 9106 • Norwood, MA 02062-9106, U.S.A. • Tel: 781.329.4700 • Fax: 781.461.3113 • www.analog.com

## Evaluation Board for the ADM8611/ADM8612/ADM8613/ADM8614/ADM8615, Ultra Low Power Supervisory ICs with Watchdog Timer and Manual Reset

## FEATURES

Pretrimmed voltage monitoring threshold

2.63 V for ADM8611-EVALZ with ±1.3% accuracy

1.10 V for ADM8612-EVALZ with ±1.4% accuracy

2.32 V for ADM8613-EVALZ with ±1.3% accuracy

2.63 V for ADM8614-EVALZ with ±1.3% accuracy

1.00 V for ADM8615-EVALZ with ±1.6% accuracy

Manual reset (MR#) pin for input condition override (all boards except ADM8614-EVALZ)

Separate voltage supply (VCC) and input pin (INPUT) for low voltage monitoring (ADM8612-EVALZ/ADM8615-EVALZ) Watchdog timer input (WDI) pin for monitoring an external microprocessor (ADM8613-EVALZ/ADM8614-EVALZ/

ADM8615-EVALZ)

Watchdog disable input (WD\_DIS) pin (ADM8613-EVALZ/ ADM8614-EVALZ)

Watchdog timeout selection input (WDT\_SEL) pin for extending the timer period (ADM8614-EVALZ) Built in tact switch (JP1) for input condition override (all boards except ADM8614-EVALZ) Built in LED for output monitoring

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

Table 1. ADM8611-EVALZ/ADM8612-EVALZ/ADM8613-EVALZ/ADM8614-EVALZ/ADM8615-EVALZ Series Selection Table

| DeviceNumber | LowVoltage Programming | Manual Reset (MR#) | Watchdog Timer Input (WDI) | Watchdog Disable Input (WD_DIS) | WatchdogTimeout Selection Input (WDT_SEL) | Evaluation Board Photograph 1 |
| - | - | - | - | - | - | - |
| ADM8611-EVALZ | No | Yes | No | No | No | 23303-201 |
| ADM8612-EVALZ | Yes | Yes | No | No | No | 23303-202 |
| ADM8613-EVALZ | No | Yes | Yes | Yes | No | 23303-203 |
| ADM8614-EVALZ | No | No | Yes | Yes | Yes | 23303-204 |
| ADM8615-EVALZ | Yes | Yes | Yes | No | No | 23303-205 |

## GENERAL DESCRIPTION

The ADM8611-EVALZ/ADM8612-EVALZ/ADM8613-EVALZ/ ADM8614-EVALZ/ADM8615-EVALZ boards demonstrate the ADM8611/ADM8612/ADM8613/ADM8614/ADM8615 with the features summarized in Table 1. These ultra low power voltage supervisors monitor the input voltage level and compare it against an internal reference.

This user guide describes how to set up and use the boards to demonstrate the product functions. Full details about the ADM8611/ADM8612/ADM8613/ADM8614/ADM8615 are available in the product data sheet, which must be consulted in conjunction with this user guide when using the ADM8611-EVALZ/ ADM8612-EVALZ/ADM8613-EVALZ/ADM8614-EVALZ/ ADM8615-EVALZ.

## UG-1767

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Evaluation Board Photographs....................................................... 3 |
| ADM8611-EVALZ/ADM8612-EVALZ/ADM8613- EVALZ/ADM8614-EVALZ/ADM8615-EVALZ Series ............... 4 |
| Evaluation Board Connection Diagrams.................................. 5 |
| Using the Evaluation board............................................................. 8 |
| ADM8611-EVALZ ....................................................................... 8 |

## REVISION HISTORY

7 /2020-Revision 0: Initial Version

## ADM8611-EVALZ to ADM8615-EVALZ User Guide

| ADM8612-EVALZ........................................................................8 |
| - |
| ADM8613-EVALZ........................................................................9 |
| ADM8614-EVALZ........................................................................9 |
| ADM8615-EVALZ..................................................................... 10 |
| Evaluation Board Schematics and Artwork................................ 12 |
| Schematics................................................................................... 12 |
| PCB Layout ................................................................................. 14 |
| Bill of Materials............................................................................... 16 |

## EVALUATION BOARD PHOTOGRAPHS

23303-001

<!-- image -->

Figure 1. ADM8611-EVALZ

Figure 2. ADM8612-EVALZ

<!-- image -->

Figure 3. ADM8613-EVALZ

<!-- image -->

23303-004

Figure 4. ADM8614-EVALZ

<!-- image -->

23303-005

Figure 5. ADM8615-EVALZ

<!-- image -->

## ADM8611-EVALZ/ADM8612-EVALZ/ADM8613-EVALZ/ADM8614-EVALZ/ADM8615-EVALZ SERIES

The ADM8611-EVALZ/ADM8612-EVALZ/ADM8613-EVALZ/ ADM8614-EVALZ/ADM8615-EVALZ have a RESET# output pin that goes high or low when the monitored input voltage level is above or below the reference threshold.

The ADM8611-EVALZ/ADM8612-EVALZ/ADM8613-EVALZ/ ADM8615-EVALZ RESET# output pin can be held low regardless of the status of the monitored input voltage by pressing the built in tact switch, JP1, which shorts the ADM8611-EVALZ/ ADM8612-EVALZ/ADM8613-EVALZ/ADM8615-EVALZ MR# pin to ground.

A separate supply for the ADM8612-EVALZ/ADM8615-EVALZ INPUT pin can be used to achieve low voltage monitoring. The user can also place an external jumper on the ADM8612-EVALZ/ ADM8615-EVALZ VCC\_SEL pin to combine the voltage supply of the VCC pin and the monitoring INPUT pin of ADM8612EVALZ/ADM8615-EVALZ.

The ADM8613-EVALZ/ADM8614-EVALZ/ADM8615-EVALZ has a WDI pin that can be used to monitor the activity of an external microprocessor. After the timer counts the preset watchdog timeout period, tWD, the evaluation board RESET# output pin is held low regardless of the status of the monitored input voltage and then goes back to high again after the reset timeout period, tRP. The internal timer is cleared every time a logic transition of as short as 85 ns is detected on the ADM8613EVALZ/ADM8614-EVALZ/ADM8615-EVALZ WDI pin. The watchdog timer can be disabled by driving the ADM8613-EVALZ/ ADM8614-EVALZ WD\_DIS pin by a logic high. The preset watchdog timeout period, tWD, can be extended to 100 sec (typical) by driving the ADM8614-EV ALZ WDT\_SEL pin to a logic high.

## EVALUATION BOARD CONNECTION DIAGRAMS

POWER SUPPLY

Figure 6. ADM8611-EVALZ Connection Diagram

<!-- image -->

Figure 7. ADM8612-EVALZ Connection Diagram

OSCILLOSCOPE

CH1

CH2

+

-

+

-

23303-106

23303-107

## ADM8611-EVALZ to ADM8615-EVALZ User Guide

Figure 9. ADM8614-EVALZ Connection Diagram

<!-- image -->

23303-108

23303-109

23303-110

Figure 10. ADM8615-EVALZ Connection Diagram

<!-- image -->

## USING THE EVALUATION BOARD ADM8611-EVALZ

This section explains how to evaluate the performance of the ADM8611. Refer to Figure 1, Figure 6, Figure 11, Figure 16, and Figure 19 for proper setup, and use the following procedure:

1. Connect the power supply and the oscilloscope to the ADM8611-EVALZ, as shown in the connection diagram (see Figure 6).
2. Use Channel 1 and Channel 2 on the oscilloscope to monitor the ADM8611-EVALZ RESET# pin and VCC pin, respectively.
3. Use an external jumper to short the ADM8611-EVALZ LED pin and to monitor the RESET# pin with the built in LED.
4. Take the following steps to check the manual reset JP1 tact switch and the output:
- a. Set the ADM8611-EVALZ VCC pin to 3 V to turn on the built in LED and cause the ADM8611-EVALZ RESET# pin to go high.
- b. Press and hold the ADM8611-EVALZ JP1 tact switch to short the ADM8611 MR pin to ground. The built in LED turns off and the ADM8611-EVALZ RESET# pin goes low.
- c. Release the ADM8611-EVALZ JP1 tact switch. The built in LED turns from off to on and the ADM8611EVALZ RESET# pin goes from low to high.
5. Take the following steps to check the input:
- a. Vary the supply voltage of the ADM8611-EVALZ VCC pin slowly from 3 V to 2 V while monitoring the ADM8611-EVALZ RESET# pin waveform until the RESET# pin goes low. Record the VCC pin voltage at the point where the RESET# pin goes low. This falling reset threshold voltage of the VCC pin is called VCC\_RESET\_THRESH\_FALL.
- b. Vary the supply voltage of the ADM8611-EVALZ VCC pin slowly from 2 V to 3 V while monitoring the ADM8611-EVALZ RESET# pin waveform until the RESET# pin goes high. Record the VCC pin voltage at the point where the RESET# pin goes high. This rising reset threshold voltage of the VCC pin is called VCC\_RESET\_THRESH\_RISE.

The value of VCC\_RESET\_THRESH\_FALL and VCC\_RESET\_THRESH\_RISE on the ADM8611-EVALZ is about 2.63 V (2.596 V to 2.664 V).

## ADM8612-EVALZ

This section explains how to evaluate the performance of the ADM8612. Refer to Figure 2, Figure 7, Figure 12, Figure 17, and Figure 20 for proper setup, and use the following procedure:

1. Connect the power supply and the oscilloscope to the ADM8612-EVALZ, as shown in the connection diagram (see Figure 7).
2. Use Channel 1 and Channel 2 on the oscilloscope to monitor the ADM8612-EVALZ RESET# pin and VCC pin, respectively.
3. Use an external jumper to short the ADM8612-EV ALZ LED pin and to monitor the RESET# pin with the built in LED.
4. Use an external jumper to short the ADM8612-EVALZ VCC\_SEL pin and combine the ADM8612-EVALZ VCC pin and INPUT pin. This combination causes the low voltage monitoring level on the ADM8612-EVALZ INPUT pin to equal half of the voltage on the ADM8612-EVALZ VCC pin.
5. Take the following steps to check the output:
- a. Set the ADM8612-EVALZ VCC pin to 2.5 V to turn on the built in LED and cause the ADM8612-EVALZ RESET# pin to go high.
- b. Press and hold the ADM8612-EVALZ JP1 tact switch to short the ADM8612 MR pin to ground. The built in LED turns off and the ADM8612-EVALZ RESET# pin goes low.
- c. Release the ADM8612-EVALZ JP1 tact switch. The built in LED turns from off to on and the ADM8612EVALZ RESET# pin goes from low to high.
6. Take the following steps to check the input:
- a. Vary the supply voltage of the ADM8612-EVALZ VCC pin slowly from 2.5 V to 2 V while monitoring the ADM8612-EVALZ RESET# pin waveform until the RESET# pin goes low. Record the VCC\_RESET\_THRESH\_FALL voltage of the VCC pin at the point where the RESET# pin goes low.
- b. Vary the supply voltage of the ADM8612-EVALZ VCC pin slowly from 2 V to 2.5 V while monitoring the ADM8612-EVALZ RESET# pin waveform until the RESET# pin goes high. Record the VCC\_RESET\_THRESH\_RISE voltage of the VCC pin at the point where the RESET# pin goes high.

The value of VCC\_RESET\_THRESH\_FALL and VCC\_RESET\_THRESH\_RISE on the ADM8612-EVALZ is about 2.2 V (2.168 V to 2.232 V), and the actual threshold on the ADM8612 VIN device pin is about 1.10 V (1.084 V to 1.116 V). The ADM8612-EVALZ INPUT pin can be controlled separately if the jumper at the VCC\_SEL pin is not connected. To adjust the monitoring voltage level at the ADM8612-EVALZ INPUT pin, select a divider combination for R3 and R4 in the schematic in Figure 12.

## ADM8611-EVALZ to ADM8615-EVALZ User Guide

## ADM8613-EVALZ

This section explains how to evaluate the performance of the ADM8613. Refer to Figure 3, Figure 8, Figure 13, Figure 18, and Figure 21 for proper setup, and use the following procedure:

1. Connect the power supply and the oscilloscope to the ADM8613-EVALZ, as shown in the connection diagram (see Figure 8).
2. Use Channel 1 and Channel 2 on the oscilloscope to monitor the ADM8613-EVALZ RESET# pin and VCC pin, respectively.
3. Use an external jumper to short the ADM8613-EVALZ LED pin and to monitor the RESET# pin with the built in LED.
4. For the default configuration, set the ADM8613-EVALZ VCC pin voltage to 2.5 V and use an external jumper to short the middle pin of the ADM8613-EVALZ WD\_DIS pin to ground.
5. Take the following steps to check the watchdog timer and the output:
- a. During the default configuration, the ADM8613EVALZ RESET# pin output alternately goes from high to low and from low to high. The built in LED also turns from on to off and from off to on. The duration that the ADM8613-EVALZ RESET# pin is high and the built in LED is on is equivalent to the watchdog timeout period. The duration that the ADM8613EVALZ RESET# pin is low and the built in LED is off is equivalent to the reset timeout period.
- b. Change the configuration of the external jumper on the ADM8613-EVALZ WD\_DIS pin and use it to short the middle pin of the ADM8613-EVALZ WD\_DIS pin to VCC. This configuration disables the watchdog timer. The ADM8613-EVALZ RESET# pin maintains its output to high and the built in LED to the on state when the watchdog timer is disabled.
- c. Keep the external jumper on the ADM8613-EVALZ WD\_DIS pin to VCC.
6. Take the following steps to check the manual reset JP1 tact switch and the output:
- a. Press and hold the ADM8613-EVALZ JP1 tact switch to short the ADM8613 MR pin to ground. The built in LED turns off and the ADM8613-EVALZ RESET# pin goes low.
- b. Release the ADM8613-EVALZ JP1 tact switch. The built in LED turns from off to on and the ADM8613EVALZ RESET# pin goes from low to high.
7. Take the following steps to check the input:
- a. Vary the supply voltage of the ADM8613-EVALZ VCC pin slowly from 2.5 V to 2 V while monitoring the ADM8613-EVALZ RESET# pin waveform until the RESET# pin goes low. Record the VCC\_RESET\_THRESH\_FALL voltage of the VCC pin at the point where the RESET# pin goes low.
- b. Vary the supply voltage of the ADM8613-EVALZ VCC pin slowly from 2 V to 2.5 V while monitoring the ADM8613-EVALZ RESET# pin waveform until the RESET# pin goes high. Record the VCC\_RESET\_THRESH\_RISE voltage of the VCC pin at the point where the RESET# pin goes high.
15. The value of VCC\_RESET\_THRESH\_RISE and VCC\_RESET\_THRESH\_FALL on the ADM8613-EVALZ is about 2.32 V (2.290 V to 2.350 V).
8. Take the following steps to check the watchdog input and the output:
- a. Use the default configuration of the ADM8613-EV ALZ in Step 4.
- b. Apply a 1 kHz square wave with a logic high level of 2 V and logic low level of 0 V to the ADM8613-EV ALZ WDI pin. The ADM8613-EVALZ RESET# pin maintains its output to high and the built in LED remains in the on state.

## ADM8614-EVALZ

This section explains how to evaluate the performance of the ADM8614. Refer to Figure 4, Figure 9, Figure 14, Figure 22, and Figure 24 for proper setup, and use the following procedure:

1. Connect the power supply and the oscilloscope to the ADM8614-EVALZ, as shown in the connection diagram (see Figure 9).
2. Use Channel 1 and Channel 2 on the oscilloscope to monitor the ADM8614-EVALZ RESET# pin and VCC pin, respectively.
3. Use an external jumper to short the ADM8614-EVALZ LED pin and to monitor the RESET# pin with the built in LED.
4. Take the following steps for the default configuration:
- a. Set the ADM8614-EVALZ VCC pin voltage to 3 V.
- b. Use an external jumper to short the middle pin of the ADM8614-EVALZ WD\_DIS pin to ground.
- c. Use another external jumper to short the middle pin of the ADM8614-EVALZ WDT\_SEL pin to ground.
5. Take the following steps to check the watchdog timer and the output:
- a. During the default configuration, the ADM8614EVALZ RESET# pin output alternately goes from high to low and from low to high. The built in LED also turns from on to off and from off to on. The duration that the ADM8614-EVALZ RESET# pin is high and the built in LED is on is equivalent to the watchdog timeout period. The duration that the ADM8614EVALZ RESET# pin is low and the built in LED is off is equivalent to the reset timeout period.
- b. Change the external jumper connection on the ADM8614-EVALZ WD\_DIS pin from ground to VCC. This configuration disables the watchdog timer. The ADM8614-EVALZ RESET# pin maintain its output to high and the built in LED to the on state.

## ADM8611-EVALZ to ADM8615-EVALZ User Guide

- c. Keep the external jumper on the ADM8613-EVALZ WD\_DIS pin to VCC.
6. Take the following steps to check the input:
- a. Vary the supply voltage of the ADM8614-EVALZ VCC pin slowly from 3 V to 2.5 V while monitoring the ADM8614-EVALZ RESET# pin waveform until the RESET# pin goes low. Record the VCC\_RESET\_THRESH\_FALL voltage of the VCC pin at the point where the RESET# pin goes low.
- b. Vary the supply voltage of the ADM8614-EVALZ VCC pin slowly from 2.5 V to 3 V while monitoring the ADM8614-EVALZ RESET# pin waveform until the RESET# pin goes high. Record the VCC\_RESET\_THRESH\_RISE voltage of the VCC pin at the point where the RESET# pin goes high.

The value of VCC\_RESET\_THRESH\_FALL and VCC\_RESET\_THRESH\_RISE on the ADM8614-EVALZ is about 2.63 V (2.596 V to 2.664 V).

7. Take the following steps to check the watchdog timeout selection and the output:
- a. Change the external jumper connection on the ADM8614-EVALZ WDT\_SEL pin from ground to VCC.
- b. Change the external jumper connection on the ADM8614-EVALZ WD\_DIS pin from VCC to ground.
- c. The ADM8614-EVALZ RESET# pin output alternately goes from high to low and from low to high. The built in LED turns from on to off and from off to on. The duration that the ADM8614-EVALZ RESET# pin is high and the built in LED is on is equivalent to a longer watchdog timeout period of 100 sec (typical).
8. Take the following steps to check the watchdog input and the output:
- a. Change the external jumper connections to the default configuration in Step 4.
- b. Apply a 1 kHz square wave with a logic high level of 2 V and a logic low level of 0 V to the ADM8614-EV ALZ WDI pin. The ADM8613-EVALZ RESET# pin maintains its output to high and the built in LED remains in the on state.

## ADM8615-EVALZ

This section explains how to evaluate the performance of the ADM8615. Refer to Figure 5, Figure 10, Figure 15, Figure 23, and Figure 25 for proper setup, and use the following procedure:

1. Connect the power supply and the oscilloscope to the ADM8615-EVALZ, as shown in the connection diagram (see Figure 10).
2. Use Channel 1 and Channel 2 on the oscilloscope to monitor the ADM8615-EVALZ RESET# pin and VCC pin, respectively.
3. Use an external jumper to short the ADM8615-EVALZ LED pin and to monitor the RESET# pin with the built in LED.
4. Use an external jumper to short the ADM8615-EVALZ VCC\_SEL pin and to combine the ADM8615-EVALZ VCC pin and INPUT pin. This combination causes the low voltage monitoring level on the ADM8615-EVALZ INPUT pin to equal half of the voltage on the ADM8615-EVALZ VCC pin.
5. Check the watchdog timer and the output. During the default configuration, the ADM8615-EVALZ RESET# pin output alternately goes from high to low and from low to high. The built in LED also turns from on to off and from off to on. The duration that the ADM8615-EVALZ RESET# pin is high and the built in LED is on is equivalent to the watchdog timeout period. The duration that the ADM8615-EVALZ RESET# pin is low and the built in LED is off is equivalent to the reset timeout period.
6. Take the following steps to check the manual reset JP1 tact switch and the output:
- a. Press and hold the ADM8615-EVALZ JP1 tact switch to short the ADM8615 MR pin to ground. The built in LED turns off and the ADM8615-EVALZ RESET# pin goes low.
- b. Release the ADM8615-EVALZ JP1 tact switch. The built in LED turns from off to on and the ADM8615EVALZ RESET# pin goes from low to high.
7. Take the following steps to check the input:
- a. Vary the supply voltage of the ADM8615-EVALZ VCC pin slowly from 2.5 V to 1.5 V while monitoring the ADM8615-EVALZ RESET# pin waveform until the RESET# pin goes low. Record the VCC\_RESET\_THRESH\_FALL voltage of the VCC pin at the point where the RESET# pin goes low.
- b. Vary the supply voltage of the ADM8615-EVALZ VCC pin slowly from 1.5 V to 2.5 V while monitoring the ADM8615-EVALZ RESET# pin waveform until the RESET# pin goes high. Record the VCC\_RESET\_THRESH\_RISE voltage of the VCC pin at the point where the RESET# pin goes high.

## ADM8611-EVALZ to ADM8615-EVALZ User Guide

The value of VCC\_RESET\_THRESH\_FALL and VCC\_RESET\_THRESH\_RISE on the ADM8615-EVALZ is about 2 V (1.968 V to 2.032 V) and the actual threshold on the ADM8615 VIN device pin is about 1.00 V (0.984 V to 1.016 V). The ADM8615-EVALZ INPUT pin can be controlled separately if the jumper at the ADM8615EVALZ VCC\_SEL pin is not connected. To adjust the monitoring voltage level at the ADM8615-EVALZ INPUT pin, select a divider combination for R3 and R4 in the schematic shown in Figure 15.

To check the watchdog input and the output, apply a 1 kHz square wave with a logic high level of 2 V and a logic low level 0 V to the ADM8615-EVALZ WDI pin. The ADM8615-EVALZ RESET# pin maintains its output to high, and the built in LED remains in the on state.

## EVALUATION BOARD SCHEMATICS AND ARTWORK SCHEMATICS

Figure 13. ADM8613-EVALZ Schematic

<!-- image -->

23303-011

Figure 15. ADM8615-EVALZ Schematic

<!-- image -->

## PCB LAYOUT

<!-- image -->

Figure 16. ADM8611-EVALZ Top Assembly

Figure 17. ADM8612-EVALZ Top Assembly

<!-- image -->

Figure 18. ADM8613-EVALZ Top Assembly

<!-- image -->

## ADM8611-EVALZ to ADM8615-EVALZ User Guide

23303-116

<!-- image -->

Figure 19. ADM8611-EVALZ Bottom Assembly

Figure 20. ADM8612-EVALZ Bottom Assembly

<!-- image -->

Figure 21. ADM8613-EVALZ Bottom Assembly

<!-- image -->

## ADM8611-EVALZ to ADM8615-EVALZ User Guide

<!-- image -->

Figure 22. ADM8614-EVALZ Top Assembly

Figure 23. ADM8615-EVALZ Top Assembly

<!-- image -->

Figure 24. ADM8614-EVALZ Bottom Assembly

<!-- image -->

23303-120

Figure 25. ADM8615-EVALZ Top Bottom Assembly

<!-- image -->

## BILL OF MATERIALS

Table 2. ADM8611 Bill of Materials

| Qty | Reference | Description | PartNumber | Vendor |
| - | - | - | - | - |
| 1 | C1 | 0.1 µF capacitor, C0603 | GRM188R71H104KA93 | Murata |
| 1 | D1 | LED, R0805 | SML-LXT0805IW-TR | Lumex |
| 1 | J1 | GNDpin/test point | 61304011121 | Würth Elektronik |
| 1 | J2 | VCC pin/test point | 61304011121 | Würth Elektronik |
| 1 | J3 | Reset pin/test point | 61304011121 | Würth Elektronik |
| 1 | J4 | Manual reset pin/test point | 61304011121 | Würth Elektronik |
| 1 | J5 | LED pin/test point | 61304011121 | Würth Elektronik |
| 1 | JP1 | Tact switch | KT11P3JM34LFS | C&K |
| 1 | R1 | 10 kΩ, 1%resistor, R0603 | CRCW060310K0FKEA | Vishay Dale |
| 1 | R2 | 20 kΩ, 1%resistor, R0603 | CRCW060320K0FKEA | Vishay Dale |
| 1 | TP1 | GNDpin/test point | 61304011121 | Würth Elektronik |
| 1 | U1 | ADM8611, 6-ballWLCSP | ADM8611N263ACBZ-R7 | Analog Devices |

## Table 3. ADM8612 Bill of Materials

| Qty | Reference | Description | PartNumber | Vendor |
| - | - | - | - | - |
| 1 | C1 | 0.1 μF capacitor, C0603 | GRM188R71H104KA93 | Murata |
| 1 | D1 | LED, R0805 | SML-LXT0805IW-TR | Lumex |
| 1 | JP1 | Tact switch | KT11P3JM34LFS | C&K |
| 2 | TP1, J1 | GNDpin/test point | 61304011121 | Würth Elektronik |
| 1 | J2 | VCC pin/test point | 61304011121 | Würth Elektronik |
| 1 | J3 | Reset pin/test point | 61304011121 | Würth Elektronik |
| 1 | J4 | Manual reset pin/test point | 61304011121 | Würth Elektronik |
| 1 | J5 | LED pin/test point | 61304011121 | Würth Elektronik |
| 1 | J6 | VIN input selector pin/test point | 61304011121 | Würth Elektronik |
| 1 | J7 | VIN input pin/test point | 61304011121 | Würth Elektronik |
| 1 | R1 | 10 kΩ, 1%resistor, R0603 | CRCW060310K0FKEA | Vishay Dale |
| 1 | R2 | 20 kΩ, 1%resistor, R0603 | CRCW060320K0FKEA | Vishay Dale |
| 2 | R3, R4 | 100 kΩ, 1%resistor, R0603 | CRCW0603100KFKEA | Vishay Dale |
| 1 | U1 | ADM8612, 6-ballWLCSP | ADM8612N110ACBZ-R7 | Analog Devices |

## Table 4. ADM8613 Bill of Materials

| Qty | Reference | Description | PartNumber | Vendor |
| - | - | - | - | - |
| 1 | C1 | 0.1 μF capacitor, C0603 | GRM188R71H104KA93 | Murata |
| 1 | D1 | LED, R0805 | SML-LXT0805IW-TR | Lumex |
| 1 | JP1 | Tact switch | KT11P3JM34LFS | C&K |
| 2 | TP1, J1 | GNDpin/test point | 61304011121 | Würth Elektronik |
| 1 | J2 | VCC pin/test point | 61304011121 | Würth Elektronik |
| 1 | J3 | Reset pin/test point | 61304011121 | Würth Elektronik |
| 1 | J4 | Manual reset pin/test point | 61304011121 | Würth Elektronik |
| 1 | J5 | LED pin/test point | 61304011121 | Würth Elektronik |
| 1 | J6 | Watchdog timer input pin/test point | 61304011121 | Würth Elektronik |
| 1 | J7 | Watchdog disable input selector pin/test point | 61304011121 | Würth Elektronik |
| 1 | R1 | 20 kΩ, 1%resistor, R0603 | CRCW060320K0FKEA | Vishay Dale |
| 1 | R2 | 100 kΩ, 1%resistor, R0603 | CRCW0603100KFKEA | Vishay Dale |
| 1 | U1 | ADM8613, 6-ballWLCSP | ADM8613Y232ACBZ-R7 | Analog Devices |

Table 5. ADM8614 Bill of Materials.

| Qty | Reference | Description | PartNumber | Vendor |
| - | - | - | - | - |
| 1 | C1 | 0.1 μF capacitors, C0603 | GRM188R71H104KA93 | Murata |
| 1 | D1 | LED, R0805 | SML-LXT0805IW-TR | Lumex |
| 2 | TP1, J1 | GNDpin/test point | 61304011121 | Würth Elektronik |
| 1 | J2 | VCC pin/test point | 61304011121 | Würth Elektronik |
| 1 | J3 | Reset pin/test point | 61304011121 | Würth Elektronik |
| 1 | J5 | LED pin/test point | 61304011121 | Würth Elektronik |
| 1 | J6 | Watchdog timer input pin/test point | 61304011121 | Würth Elektronik |
| 1 | J9 | Watchdog timeout selector pin/test point | 61304011121 | Würth Elektronik |
| 1 | J10 | Watchdog disable input selector pin/test point | 61304011121 | Würth Elektronik |
| 1 | R1 | 10 kΩ, 1%resistor, R0603 | CRCW060310K0FKEA | Vishay Dale |
| 1 | R2 | 20 kΩ, 1%resistor, R0603 | CRCW060320K0FKEA | Vishay Dale |
| 1 | U1 | ADM8614, 6-ballWLCSP | ADM8614Y263ACBZ-R7 | Analog Devices |

Table 6. ADM8615 Bill of Materials.

| Qty | Reference | Description | PartNumber | Vendor |
| - | - | - | - | - |
| 1 | C1 | 0.1 μF capacitor, C0603 | GRM188R71H104KA93 | Murata |
| 1 | D1 | LED, R0805 | SML-LXT0805IW-TR | Lumex |
| 1 | JP1 | Tact switch | KT11P3JM34LFS | C&K |
| 1 | J1 | VCC pin/test point | 61304011121 | Würth Elektronik |
| 1 | J2 | Watchdog timer input pin/test point | 61304011121 | Würth Elektronik |
| 1 | J3 | Manual reset pin/test point | 61304011121 | Würth Elektronik |
| 1 | J4 | Reset pin/test point | 61304011121 | Würth Elektronik |
| 1 | J5 | LED pin/test point | 61304011121 | Würth Elektronik |
| 1 | J6 | VIN input selector pin/test point | 61304011121 | Würth Elektronik |
| 1 | J7 | VIN input pin/test point | 61304011121 | Würth Elektronik |
| 2 | TP1, J8 | GNDpin/test point | 61304011121 | Würth Elektronik |
| 1 | R1 | 10 kΩ, 1%resistor, R0603 | CRCW060310K0FKEA | Vishay Dale |
| 1 | R2 | 20 kΩ, 1%resistor, R0603 | CRCW060320K0FKEA | Vishay Dale |
| 2 | R3, R4 | 100 kΩ, 1%resistor, R0603 | CRCW0603100KFKEA | Vishay Dale |
| 1 | U1 | ADM8615, 6-ballWLCSP | ADM8615Y100ACBZ-R7 | Analog Devices |

UG-1767

NOTES

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer  agrees  to  return  to  ADI  the  Evaluation  Board  at  that  time.  LIMITATION  OF  LIABILITY . THE  EVALUATION  BOARD  PROVIDED  HEREUNDER  IS  PROVIDED 'AS  IS'  AND  ADI  MAKES  NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2020  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks are the property  of their respective  owners. UG233037 /20(0)

<!-- image -->

## ADM8611-EVALZ to ADM8615-EVALZ User Guide