<!-- lastmod 2021-04-07 -->
## DESCRIPTION

Demonstration  circuit  DC439A-B  is  a  step-down  converter  featuring  the  LTC1929/LTC4350.  LTC1929  is  a dual phase synchronous buck regulator and LTC4350 is a hot swappable load share controller. The Input voltage is from 5V to 14V and output is 3.3V at 40A max.

Table 1. Performance Summary

| PARAMETER | CONDITION | VALUE |
| - | - | - |
| Minimum Input Voltage |  | 5V |
| Maximum Input Voltage |  | 14V |
| V OUT_BUS | V IN = 5V to 14V, I OUT1 = 0A to 40A | 3.3V ±1% |
| Nominal Switching Frequency | Jumper Selectable | 150kHz to 300kHz |

## QUICK START PROCEDURE

Demonstration  circuit  DC439A-B  is  easy  to  set  up  to evaluate  the  performance  of  the  LTC1929/LTC4350  for high  current  applications.  Refer  to  Figure  1  for  proper measurement equipment setup and follow the procedure below:

NOTE: Figure  2  shows  the  minimum  connection  of  two paralleling  LTC1929/LTC4350  supply  modules.  For  detailed operations, contact the LTC factory.

NOTE: A cooling fan is required when the output current is higher than 35A.

<!-- image -->

## LTC1929/LTC4350

The  LTC1929  operates  at  switching  frequencies  from 150kHz to 300kHz. For high-density applications requiring  higher  switching  frequencies,  the  LTC3729  is  a  pin compatible part which operates from 250kHz to 550kHz.

Design  files  for  this  circuit  board  are  available.  Call the LTC factory.

1. Place the jumpers as shown in the Figure 1.
2. Connect the  desired  load  at  Vout\_bus.  The  load  can be up to 40A for 3.3V Vout. Pre-set the load to 0A.
3. Connect the input power supply to Vin and GND. The rated input voltage range is from 5V to 14V. The recommended  Vin  to  start  is  12V.  The  output  voltage should be within 3.3V ±0.1V.
4. Increase load to 40A (a cooling fan is required above 35A). At 12V input voltage, the input current should be less than 13A.

<!-- image -->

Figure 1. Proper Measurement Equipment Setup for Efficiency Test

<!-- image -->

Figure 2. Minimum Setup for Paralleling Two Modules with Load Sharing

<!-- image -->

<!-- image -->

<!-- image -->