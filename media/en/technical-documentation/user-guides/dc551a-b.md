<!-- lastmod 2021-04-07 -->
## QUICK START GUIDE FOR DEMONSTRATION CIRCUIT 551A-B LITHIUM-ION BATTERY CHARGER WITH CHARGE TERMINATION

## LTC4002-8.4

10k resistor (R3) is used instead of a thermistor on this board.

The LTC ® 4002 on this board is in a tiny 3 X 3 mm 10 pin DFN package. All surface mount components are used to minimize board space and height with the  circuitry  occupying  approximately  0.5  square inches of board space although additional pc-board copper is needed for heat dissipation.

Design  files  for  this  circuit  board  are  available. Call the LTC factory.

LTC is a registered trademark of Linear Technology Corporation

## DESCRIPTION

Demonstration circuit 551A-B is a complete constant-current/constant-  voltage  battery  charger designed to charge a two cell Lithium-Ion Battery. Programmed  for  3A  charge  current,  this  board features  a  500kHz  step  down  switching  regulator controller  driving  a  P-channel  MOSFET.  A  fixed  3 hour  timer  is  included  for  charge  termination  in addition to a charge status LED to indicate a nearfull-charge  condition  and  a  thermistor  connection for battery temperature charge qualification. Because  of  the  heat  generated  by  the  circuit,  the thermistor  must  not  be  mounted  on  this  board.  A

## Other Features include:

- Preset float voltages of 8.4V ±1%
- 3A Constant Current (can be programmed for other charge currents)
- 3 Hour charge termination timer
- NTC Thermistor input for sensing battery temperature
- Undervoltage Lockout
- Manual Shutdown
- Low battery drain current when input supply is removed
- C/10 Trickle charge for deeply discharged batteries
- Auto recharge when battery voltage drops below preset threshold
- C/5 Charge LED indicator (CHRG)

<!-- image -->

## Typical Demo Board Specifications

| Input Voltage Range (V IN ) | 9.3V to 24V |
| - | - |
| Charge Voltage (V BAT ) (constant voltage mode) | 8.4V ±1% |
| Charge Current I BAT (constant current mode) | 3A ±8% |
| Charge Current I BAT (trickle current mode) | 300mA ± 25% |
| C/5 CHRG LED Threshold Level | 300mA ± 25% |
| Trickle Charge Threshold Voltage | 6V |
| Battery Drain Current with V IN Removed | <40µA * |

## Figure 1. Test Setup

<!-- image -->

## Test Equipment Required for Demo Board Evaluation

| Lab power supply for input power | 0 to 25V @3A |
| - | - |
| Digital multimeter for measuring input voltage (V IN ) | 3-1/2 digits |
| Digital multimeter for measuring battery voltage(V BAT ) | 4-1/2 digits |
| Digital multimeter for measuring charge current | 3-1/2 digits |
| Li-Ion cell or *Battery Simulator | 8.4V Rechargeable Li-Ion Battery |

<!-- image -->

## QUICK START GUIDE FOR DEMONSTRATION CIRCUIT 551A-B LITHIUM-ION BATTERY CHARGER WITH CHARGE TERMINATION

## *Battery Simulator consists of;

| Power supply with coarse and fine output voltage adjust controls | 0 to 10V @6A |
| - | - |
| Power resistors (preload for power supply) | 1.5 Ω 50W |

## Battery Simulator

A battery simulator can be very useful for evaluating  a  battery  charger.    A  simple  battery simulator  consists  of  a  lab  power  supply  with coarse  and  fine  (or  a  multi-turn)  voltage  adjust controls  and  a  power  resistor  connected  to  the power  supply  output  terminals.  With  the  resistor load connected, the power supply can source and sink current, similar to an actual battery. Any level of charge from a fully discharged to fully charged battery can be quickly simulated by simply

## QUICK START PROCEDURE

With  both  power  supplies  set  to  0V,  connect  the demo  circuit  to  power  supplies  and  meters  as shown  in  Figure 1. The  electrical connections between the charger output and the battery simulator  must  be  high  quality  and  a  0.1 Ω sense resistor  is  recommended  for  the  charge  current measurement.  The  dc  resistance  in  the  charge current path should be kept to a minimum.

Undervoltage  Lockout  and  Trickle  Charge  After placing  jumper  (JP1)  in  the  'RUN'  position,  begin increasing  the  input  power  supply  voltage.    At approximately 8V, the LTC4002 undervoltage lockout  will  allow  the  charger  to  start  and  the charge  current  will  abruptly  rise  to  approximately 300mA  (30mV  on  the  meter).  This  is  the  trickle charge current for a deeply discharged battery (V BAT &lt;  5V).    Adjust  the  input  supply  to  approximately 10V.

Trickle  Charge  Threshold  and  Constant  Current Charge  Begin  increasing  the  battery  simulator changing the battery simulator power supply voltage. A fully discharged Li-Ion cell will be approx.  5V  to  6V  and  a  fully  charged  cell  will  be 8.4V.    When  the  cell  is  near  fully  charged,  small changes  in  battery  voltage  will result in large changes in charge current.

<!-- image -->

Of course, there are times when an actual battery is  needed, for example when plotting a complete charge cycle from start to finish.

power  supply  (VBAT),  observing  the  charger  output voltage  on  the  DVM.  When  the  voltage  exceeds approximately 5V, the charger will suddenly enter the Constant Current portion of the charge cycle resulting in an abrupt increase in charge current to the programmed value of approximately 3A (300mV on  the  charge  current  DVM).  This  is  the  constant current mode. The CHRG LED will also turn on.

## Constant Voltage Charge and CHRG LED Indicator -

Continue  slowly  increasing  the  battery  simulator power  supply,  thus  simulating  a  battery  accepting charge.  The  charge  current  should  remain  at  the programmed  value  of  3A  until  the  charger  output voltage is  within  approximately  10mV of the preset charge voltage (8.4V ±1%), at which time the charge current will begin to decrease. This is the beginning of the Constant Voltage portion of the charge cycle.

Continue very slowly increasing the battery simulator  power  supply  until  the  CHRG  LED  turns off,  and  note  the  charge  current  level  when  it  went off. The current level should be approximately

## QUICK START GUIDE FOR DEMONSTRATION CIRCUIT 551A-B LITHIUM-ION BATTERY CHARGER WITH CHARGE TERMINATION

300mA  ±25%.  The  LED  is  an  indicator  that  the battery is approaching full charge. It is not a charge complete  indication.  The  charge  cycle  will  continue until  the  3  hour  timer  ends.  (Note:  when  the  LED turns  off, it  remains  off  until  a  new  battery  is installed, the input power is cycled, or the charger is momentarily shut down).

Continue  increasing  the  battery  simulator  power supply until the charge current drops to approximately 300mA (30mV on the charge current DVM), then read the charger output voltage on the DVM.  This  reading  is  the  charger  float  voltage  of 8.4V  ±  84mV.    Note:  small  changes  in  battery simulator  voltage  will  result  in  large  changes  in charge current. Adjusting the simulator power supply to 8.4V will drop the charge current to 0mA.

Sleep Mode To verify battery drain current in the sleep mode, remove the input supply voltage or shut the supply off, replace the  0.1 Ω current  sense resistor  with  a  1k Ω ,  and  set  the  battery  simulator power  supply to approximately 8V. The charge current DVM will now read battery drain current with 1mV/µA.

<!-- image -->

Misc The input voltage can range from 9.3V to 24V with  negligible  effect  on  charge  current  or  charge voltage  specs.  When  applying  input  voltage  greater than 20V, a solid tantalum capacitor is recommended  in  parallel  with  the  existing  ceramic input bypass capacitor to minimize voltage transients due to ringing when the input power is hot switched.  Install  a  10µF  or  larger,  35V  tantalum capacitor at location C2 on the demo board.

The charger can be shutdown by moving the jumper (J1) from the 'RUN' position to the 'SHDN' position.

To verify the temperature qualification feature, remove the 10k resistor  R3  and  connect  a  resistor substitution  box  to  the  'EXT  NTC'  terminals.  Refer to  the  LTC4002  data  sheet  for  resistor  values  that will either allow the charger to provide  charge current  or  stop  charging  because  of  temperature extremes. If an actual thermistor is used, it must be mounted near the battery, not on the board.

<!-- image -->

<!-- image -->