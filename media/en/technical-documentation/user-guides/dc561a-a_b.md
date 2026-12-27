<!-- lastmod 2021-04-07 -->
## QUICK START GUIDE FOR DEMONSTRATION CIRCUIT 561A 6-PHASE 90A / 12-PHASE 180A HIGH EFFIICENCY POWER SUPPLY

## LTC3731

with up to 90A output current. Optional 0.1% external voltage reference and external OP-AMP compensation circuits are also available on DC561A-A and DC561A B  for  accurate  voltage  regulation  and  best  transient response.  Additional  MOSFETs  can  be  populated  for higher output current.

## Design files for this circuit board are available. Call the LTC factory.

LTC is a trademark of Linear Technology Corporation

## DESCRIPTION

Demonstration  circuit  561  is  a  high  current  stepdown PolyPhase TM converter featuring the LTC ® 3731 three-phase  synchronous  buck  controller.  To  minimize the supply footprint size and improve the thermal  performance,  the  5mm  x  5mm  QFN  package LTC3731CUH  controller  is  used.  The  switching  frequency  of  the  LTC3731  is  in  the  250kHz  to  600kHz range. The input voltage is from 10V to 14V and output is 1.5V. An optional VID controller circuit is available on both DC561A-A and DC561A-B demo circuits for output voltage programming. DC561A-A can provide up to 180A output current with a 12-phase buck circuit,  while  DC561A-B is a 6-phase buck converter

Table 1. Performance Summary (T A  = 25 C)

| PARAMETER | CONDITION | VALUE |
| - | - | - |
| Minimum Input Voltage |  | 10V |
| Maximum Input Voltage |  | 14V |
| V OUT | DC561A-A: I OUT = 0A to 180A DC561A-B: I OUT = 0A to 90A | 1.5V-1% |
| Nominal Switching Frequency | Set by resistor divider on demo circuit | 450kHz |
| Typical Efficiency | DC561A-A: V IN = 12V, V OUT = 1.5V, I OUT = 180A DC561A-B: V IN = 12V, V OUT = 1.5V, I OUT = 90A | 83% 84% |

## QUICK START PROCEDURE

Demonstration circuit 561 is easy to set up to evaluate the performance of the LTC3731. Refer to Figure 2. For proper measurement equipment setup and follow the procedure below:

1. Preset the following jumpers on the demo circuit: JP1-Int Prog, JP2-Off, JP4-Off, JP9-Int. and JP10On.  With  above  jumper  setup,  the  supply  is  running at  about 450kHz phase frequency, and using the on board +5V bias supply.
2. Preset the voltage of the input power supply to be 12V.  Preset  the  current  limit  of  the  input  power supply to be greater than 30A for DC561A-A or 15A
3. for  DC561A-B.  With  power  off,  connect  the  input power supply to Vin and GND.
3. Connect  the  electronic  load  to  Vout+  and  Vout-. Preset the load current to be 0A.
4. Turn on the power at the input.
5. Check for the proper output voltages at no load and full load (180A for DC561A-A and 90A for DC561AB).  Vout  =  1.485V  to  1.515V.  A  cooling  fan  is needed  if  the  load  current  is  higher  than  50%  of the full rated load current.

<!-- image -->

6. Adjust  the  loads  within  the  operating  range  and observe  the  output  voltage  regulation,  efficiency and other parameters.
7. (Optional)  To  perform  the  load  transient  test,  set jumpers JP4-On and JP2-On. Use coaxial cables to

connect LOAD STEP and Vout+ coaxial outputs to oscilloscope  inputs.  Adjust  R81  and  R75  for  desired load current step and rising slope. Adjust R73 for desired load current falling slope.

<!-- image -->

Figure 1.  Scope Probe Placement for Measuring Input or Output Ripple

<!-- image -->

<!-- image -->

Figure 2. Proper Measurement Equipment Setup

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->