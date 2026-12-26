<!-- lastmod 2021-04-07 -->
<!-- image -->

## DESCRIPTION

Demonstration circuit 879 is a Micropower Synchronous Step-Up Converter with Output Disconnect featuring the LTC3525-3.3 and LTC3525-5. The LTC3525 is a high performance Burst Mode operation only, synchronous boost converter. The LTC3525  incorporates a feature that maximizes efficiency by adjusting the peak and valley of the  inductor  current  as  a  function  of  load.  The  demo board has two assembly versions: DC879A-A and DC879A-B. The DC879A-A offers fixed 3.3V output. The DC879A-B offers fixed 5V output. They offer a compact, high efficiency solution in single cell or dual cell alkaline

## PERFORMANCE SUMMARY

Specification s are at TA = 25°C

| SYMBOL | PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - |
| V IN | Input Supply Range | DC879A-A | 1 |  | 3.2 | V |
| V IN | Input Supply Range | DC879A-B | 1 |  | 4.5 | V |
| V OUT | Output Voltage Range | 1.8V < V IN < 3.2V , I LOAD < 140mA (DC879A-A) | 3.168 | 3.3 | 3.432 | V |
| V OUT | Output Voltage Range | 1V < V IN < 3.2V , I LOAD < 60mA(DC879A-A) | 3.168 | 3.3 | 3.432 | V |
| V OUT | Output Voltage Range | 3V < V IN < 4.5V , I LOAD < 175mA (DC879A- B) | 4.8 | 5 | 5.2 | V |
| V OUT | Output Voltage Range | 1V < V IN < 4.5V , I LOAD < 40mA(DC879A-B) | 4.8 | 5 | 5.2 | V |
| I Q | Quiescent Current at No Load | V IN = 2.4V (DC879A-A) | 16 | 16 | 16 | µA |
| I Q | Quiescent Current at No Load | V IN = 3V (DC879A-B) | 21 | 21 | 21 | µA |
| η | Efficiency | V IN = 2.4V , I LOAD = 100mA | 83 | 83 | 83 | % |
| η | Efficiency | V IN = 3V , I LOAD = 175mA | 86 | 86 | 86 | % |

## QUICK START PROCEDURE

Demonstration circuit  879  is  easy  to  set  up  to  evaluate the  performance  of  the  LTC3525-3.3  and  LTC3525-5. Refer  to  Figure  1  for  proper  measurement  equipment setup and follow the procedure below:

<!-- image -->

## LTC3525-3.3 and LTC3525-5 Micropower Synchronous Step-Up Converter with Output Disconnect

or Li-ion applications. Only three small external components are required.

The LTC3525 datasheet gives a complete description of the part, operation and application information. The datasheet  must  be  read  in  conjunction  with  this  quick  start guide for demo circuit 879.

Design  files  for  this  circuit  board  are  available.  Call the LTC factory.

, LTC and LT are registered trademarks of Linear Technology Corporation. ThinSOT and PowerPath are trademarks of Linear Technology Corporation.

NOTE. When measuring the input or output voltage ripple, care must be taken to avoid a long ground lead on the oscilloscope probe. Measure the input or output voltage ripple by touching the probe tip directly across the V IN  or V OUT  and GND terminals. See Figure 2 for proper scope probe technique.

1. Verify the jumper in the following position:

JP1

ON

## LTC3525-3.3 AND LTC3525-5

2. With power off, connect the input power supply to Vin and GND.
3. Turn on the power at the input. NOTE.

Make sure that the input voltage does not exceed 6V.

4. Check for the proper output voltages. V OUT  = 3.3V for DC879A-A and V OUT  = 5V for DC879A-B.
2. NOTE. If there is no output, temporarily disconnect the load to make sure that the load is not set too high.
5. Once the proper output voltages are established, adjust the loads within the operating range and observe the output voltage regulation, ripple voltage, efficiency and other parameters.

<!-- image -->

Figure 1. Proper Measurement Equipment Setup

<!-- image -->

Figure 2. Measuring Input or Output Ripple

<!-- image -->

## LTC3525-3.3 AND LTC3525-5

<!-- image -->

<!-- image -->