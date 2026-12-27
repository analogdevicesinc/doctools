<!-- lastmod 2021-12-07 -->
<!-- image -->

## DESCRIPTION

Demonstration circuit SCP-L T8604C-IEVALZ is a high efficiency  42V ,  120mA  synchronous  step-down  regulator configured as an inverting buck topology for positive to negative DC voltage conversion.

Like all boards in the Signal Chain Power series, this board is designed to be easily plugged into other SCP boards to form a complete signal chain power system, enabling fast evaluation  of  low  power  signal  chains.  To  evaluate  this board, some universal SCP hardware is required, namely:

SCP-INPUT-EVALZ SCP-OUTPUT-EVALZ SCP-FILTER-EVALZ SCP-THRUBRD-EVALZ

SCP-1X2BKOUT-EVALZ SCP-1X5BKOUT-EVALZ SCP-5X1-EVALZ

Table 1. Performance Summary

| SYMBOL | PARAMETER | NOTES | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - |
| V IN(MAX) | Max Input Voltage |  |  |  | 42 | V |
| V OUT(MAX) | Max Output Voltage |  |  |  | -34 | V |
| I SW(LIM) | Switch Current Limit |  |  |  | 185 | mA |

## BOARD IMAGE

Figure 1. SCP-LT8604C-IEVALZ Evaluation Board

<!-- image -->

## Signal Chain Power Series LT8604C Inverting Regulator

To  properly  evaluate  SCP  series  demo  boards,  you  will need  the  SCP  Configurator  companion  software.  SCP Configurator can help you choose the right board and topology for your design.

Note that this Demo Manual does not cover details important to the operation and configuration regarding the LT8604C. Please refer to the L T8604C datasheet for a complete description of the part.

## Design files for this circuit board are available.

All registered trademarks and trademarks are property of their respective owners.

## QUICK START PROCEDURE

Demonstration circuit SCP-LT8604C-IEVALZ is easy to set up to evaluate the performance of any SCP hardware configuration.

1. The SCP-LT8604C-IEVALZ ships with a default output voltage of -5V . To change the output voltage, see 'Configuration Settings' section, and modify the board accordingly. Be sure to check for open connections or solder shorts after making any modifications.
2. Connect  the  SCP-INPUT-EVALZ  and  SCP-OUTPUTEVALZ  boards  to  the  SCP-L T8604C-IEVALZ  (refer  to Figure  2)  and  connect  the  input  board  to  a  voltage source, V SOURCE . Connect the output board to a voltmeter or dynamic load. Slowly raise the input voltage until the SCP-L T8604C-IEVALZ powers up into regulation and sweep V SOURCE  through the desired range of operation.

NOTE: Make sure that the input voltage is always within spec. If using a dynamic load to measure output voltage, make sure the load is initially set to zero.

3. Check for proper output voltage. The output should be regulated at the programmed value (±5%).
4. Once the proper output voltage is established, power off V SOURCE  and similarly test other boards in the SCP system until all elements have been individually verified prior to assembling into the final circuit configuration.

NOTE: When measuring the input or output voltage ripple, use the optional SMA connector locations available on the input, output, 1 × 5, 1 × 2, and 5 × 1 breakout boards.  Avoid  using  the  test  point  connections  with long scope leads.

Figure 2. Proper Measurement Equipment Setup (Use SMA connectors for Measuring Input or Output Ripple)

<!-- image -->

## CONFIGURATION SETTINGS

Demonstration circuit SCP-L T8604C-IEVALZ is a high efficiency  42V ,  120mA  synchronous  step-down  regulator configured as an inverting buck topology for positive to negative DC voltage conversion.

The  output  of  the  SCP-L T8604C-IEVALZ  is  resistor-programmable from -0.8V to -34V .

## OUTPUT VOLTAGE PROGRAMMING

<!-- formula-not-decoded -->

For output voltage greater than 25V , disconnect BIAS pin from output by removing R9.

Table 2. Resistor Selection Guide for Common Output Voltages

| V OUT (V) | R4 (Ω) | R5 (Ω) |
| - | - | - |
| -0.8 | 3.24K | 115K |
| -0.9 | 3.83K | 137K |
| -1.0 | 102K | 357K |
| -1.1 | 42.2K | 102K |
| -1.2 | 102K | 187K |
| -1.25 | 162K | 267K |
| -1.5 | 205K | 221K |
| -1.8 | 1.00M | 768K |
| -2.0 | 1.15M | 732K |
| -2.5 | 1.47M | 665K |
| -3.0 | 1.02M | 357K |
| -3.3 | 590K | 182K |
| -3.5 | 357K | 102K |
| -4.0 | 422K | 102K |
| -4.5 | 511K | 107K |
| -5.0 | 1.02M | 187K |
| -5.5 | 698K | 115K |
| -6.0 | 1.13M | 169K |
| -6.5 | 787K | 107K |
| -7.0 | 1.50M | 187K |
| -7.5 | 1.27M | 147K |
| -8.0 | 1.30M | 140K |
| -12.0 | 1.47M | 102K |
| -16.0 | 1.50M | 76.8K |
| -20.0 | 1.50M | 60.4K |
| -24.0 | 1.50M | 49.9K |
| -25.0 | 1.62M | 52.3K |
| -28.0 | 1.62M | 46.4K |
| -30.0 | 1.62M | 43.2K |
| -34.0 | 1.33M | 30.9K |

## ENABLE PIN/UV PIN CONFIGURATION

The EN/UV pin is tied to the optional SCP Run/Sequence header P1. To create a harness for this function, use Molex part # 0510650300 with crimp pin # 50212-8000.

To use an active run signal, use the default 1.00M for either pull-up or pull-down resistors R1, R6 and R7, short R11 with 0 Ω , and use the drive signal from connector P1. Also, short R12 with 0 Ω for V OUT  monitoring.

If precision UVLO operation is desired, program enable divider R1, R6 and R7 such that:

R6 is 10k to 100k, nominal

<!-- formula-not-decoded -->

The  L T8604C  has  an  accurate  1.04V  threshold  which places the part into under voltage lockout. The hysteresis threshold on the rising edge is typically 40mV and scales by the factor:

<!-- formula-not-decoded -->

Additional hysteresis may be added with the use of the HYST pin (LT8604C only) by adding a pull-down resistor R7 in the HYST pin, forming voltage divider with R1 and R6.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Be aware that the HYST pin cannot be allowed to exceed its absolute maximum rating of 12V .

<!-- formula-not-decoded -->

## VOLTAGE INPUT-TO-OUTPUT CONTROL (VIOC) IMPLEMENTATION

VIOC cannot be implemented with the board in the inverting buck configuration. If using a VIOC-capable negative linear regulator , ensure R19 and R13 are open and independently  set  fixed  output  voltages  for  both  the  SCPLT8604C-IEVALZ board and the negative linear regulator board.

## FREQUENCY PIN CONFIGURATION

The LT8604C allows the user to program an operating frequency  by  a  single  resistor .  The  default  operating  frequency is 2.0MHz. Note that changing the switching frequency may affect other parameters and likely necessitates a change in inductor and compensation component values. Contact the SCP team for applications support if shifting the switching frequency greater than ±10%.

Table 3. Resistor Selection Guide for Switching Frequency Setting

| f SW | R2 (Ω) | f SW | R2 (Ω) |
| - | - | - | - |
| 200kHz | 221k | 1.30MHz | 30.1k |
| 300kHz | 143k | 1.40MHz | 27.4k |
| 400kHz | 110k | 1.50MHz | 25.5k |
| 500kHz | 86.6k | 1.60MHz | 23.7k |
| 600kHz | 71.5k | 1.70MHz | 22.1k |
| 700kHz | 60.4k | 1.80MHz | 20.5k |
| 800kHz | 52.3k | 1.90MHz | 19.1k |
| 900kHz | 46.4k | 2.00MHz | 18.2k |
| 1.00MHz | 40.2k | 2.10MHz | 16.9k |
| 1.10MHz | 36.5k | 2.20MHz | 16.2k |
| 1.20MHz | 33.2k |  |  |

## PARTS LIST

Note 1. These items are not stuffed (DNI).

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| 1 | 1 | PCB | PCB | ANALOG DEVICES 08_065090a |
| 2 | 1 | C1 | CAP ALUM ELECT 22uF 63V 20% 6.3X7.7mm | UNITED CHEMI CON EMVE630ADA220MF80G |
| 3 | 1 | C2 | CAP CER 1uF 50V 10% X7R 1206 | YAGEO CC1206KKX7R9BB105 |
| 4 | 1 | C3 | CAP CER 0.1uF 50V 10% X7R 0603 | SAMSUNG CL10B104KB8NNNC |
| 5 | 1 | C5 | CAP CER 10pF 50V 5% C0G 0603 | SAMSUNG CL10C100JB8NNNC |
| 6 | 1 | C6 | CAP CER 10uF 50V 20% X5R 1206 | SAMSUNG CL31A106MBHNNNE |
| 7 | 1 | C8 | CAP CER 0.01uF 50V 10% X7R 0603 | YAGEO CC0603KRX7R9BB103 |
| 8 | 1 | C9 | CAP CER 4.7uF 50V 10% X7R 1206 | SAMSUNG CL31B475KBHNNNE |
| 9 | 1 | INPUT | CONN-PCB MALE HEADER 3POS 2.54MM PITCH R/A GOLD | SULLINS PBC03SBAN |
| 10 | 1 | J1 | CONN-PCB STRAIGHT SMA PCB DIE CAST (Note 1) | TE CONNECTIVITY LTD 5-1814832-2 |
| 11 | 1 | L1 | IND SHIELDED POWER, 0.66OHM DCR 0.42A | WURTH ELEKTRONIK 744031330 |
| 12 | 1 | OUTPUT | CONN FEMALE 3POS 2.54MM PITCH R/A GOLD | SULLINS PPPC031LGBN-RC |
| 13 | 1 | P1 | CONN-PCB 3POS HEADER WIRE TO BRD WAFER ASSY STRAIGHT 2MM PITCH (Note 1) | MOLEX 53253-0370 |
| 14 | 1 | R1 | RES SMD 1MEG Ohm 5% 1/8W 0805 | YAGEO RC0805JR-071ML |
| 15 | 10 | R6, R7, R10, R11, R12, R13, R19, R20, R21, R22 | DO NOT INSTALL (Note 1) | TBD0805 |
| 16 | 3 | R14, R15, R16 | RES SMD 0 Ohm 3/4W 0612 (Note 1) | VISHAY RCL06120000Z0EA |
| 17 | 2 | R17, R18 | RES SMD 0 Ohm 3/4W 0612 | VISHAY RCL06120000Z0EA |
| 18 | 1 | R2 | RES SMD 18.2K Ohm 1% 1/8W 0805 | PANASONIC ERJ-6ENF1822V |
| 19 | 1 | R3 | RES SMD 49.9K Ohm 1% 1/10W 0603 | PANASONIC ERJ-3EKF4992V |
| 20 | 1 | R4 | RES SMD 1MEG Ohm 1% 1/8W 0805 | PANASONIC ERJ-6ENF1004V |
| 21 | 1 | R5 | RES SMD 187K Ohm 1%1/8W 0805 | PANASONIC ERJ-6ENF1873V |
| 22 | 2 | R8, R9 | RES SMD 0 Ohm JUMPER 1/8W 0805 | VISHAY CRCW08050000Z0EA |
| 23 | 1 | U1 | IC-ADI HIGH EFFICIENCY 42V/120MA SYNCHRONOUS BUCK | ANALOG DEVICES LT8604CEV#TRPBF |
| 24 | 1 | VIOC | CONN FEMALE 2POS 2.54MM PITCH R/A GOLD | SULLINS PPPC021LGBN-RC |

## SCHEMATIC DIAGRAM

<!-- image -->

## DEMO MANUAL SCP-LT8604C-IEVALZ

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->