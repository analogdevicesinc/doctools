<!-- lastmod 2022-08-02 -->
## MAX7037 Evaluation Kits

## General Description

The MAX7037 evaluation kits (EV kits) are fully assembled and tested to evaluate the MAX7037 sub-1GHz, ultra-lowpower, RF ISM transceiver. The EV kits are connected to the PC through a Siam Kitty board. The EV kits get power from the Siam Kitty board and run from a minimum supply voltage of only 2.1V.

A  particular  EV  kit  will  only  work  at  a  specific  carrier frequency.  The  frequencies  supported  are:  315MHz, 434MHz, 868MHz, 902MHz, 915MHz, and 928MHz. EV kits  are  shipped configured for 315MHz, 434MHz, 868MHz, 902MHz, 915MHz, or 928MHz operation. It is necessary to change the RF matching components to configure an EV kit to work at one of the other frequencies. Further details are  provided  in  the Changing  EV  Kit  for  Operation  at Other Frequencies section.

Note that, if an EV kit is used at a frequency other than that for which it is configured, it will likely either not work at all or display very poor performance. Ensure that both EV kits  match  the  frequency  for  which  they  are  configured. Furthermore, the MAX7037\_915MHz EV kit can be used for 902MHz, 915MHz, or 928MHz operation.

## MAX7037\_315MHz EV Kit Board Photo

<!-- image -->

<!-- image -->

## Features

- Easy Evaluation of the MAX7037
- Proven PCB Layout
- Fully Assembled and Tested

## EV Kit Contents

- Assembled circuit board including MAX7037.
- Assembled Siam Kitty Board.
- 14 POS Mini D Ribbon (MDR) Cable
- A Male-to-Micro B Male USB Cable

Note: For testing the MAX7037 EV kit, two sets of abovementioned packages of EV kits are required; one used as a transmitter and one as a receiver.

Ordering Information appears at end of data sheet.

Evaluate: MAX7037

## MAX7037 Evaluation Kit

## Quick Start

## Required Equipment and Accessories

- One PC or laptop
- Two A Male-to-Micro-B male USB cables
- Two 14 POS Mini-D Ribbon (MDR) cables
- One SMA cable and several attenuators, total 60dB
- Two MAX7037\_315MHz, MAX7037\_434MHz, MAX7037\_868MHz, or MAX7037\_915MHz EV kits
- Two Siam Kitty boards

Figure 1. MAX7037 EV Kit Photo Jumpers Location

<!-- image -->

Evaluates: MAX7037

## Jumper Configurations

Shunt J2, J3, J6, J10. J2 has three pins. The two that are shunted  are  the  left-most  two  pins.  J10  also  has  three pins. The two that are shunted are the top-most two pins. Any jumpers or headers not mentioned here should be left unshorted. Figure 1 shows the location of these jumpers.

│

## MAX7037 Evaluation Kit

## DIP Switch Settings

Four DIP switches on the EV kit should be configured as described below:

- The four-switch DIP labeled S22, S23, S17, and S18 should all be slid to the upper position, as displayed in Figure 1.
- The four-switch DIP labelled S24-S27 should all be slid to the left position, as shown in Figure 1.
- The 8-switch DIP labelled S0-S7 should all be slid to the right position, as shown in Figure 1.
- The 8-switch DIP labelled S8-S15 should have all but the top-most switch slid to the left, as shown in Figure 1. The top switch of this particular DIP (i.e., the S8 switch) should be slid to the right.

## Installing the Host Software

The host software is used to download the firmware to the MAX7037 IC.

Download the MAX7037host.exe file from Maxim .

- 1) Save the file to whatever working folder you wish. Note the location of the folder and make sure that the Siam Kitty Board is unplugged during install.
- 2) Download the FTDI drivers from Maxim.
- 3) Extract the drivers and install.
- 4) Connect the first Siam Kitty board to a USB port of the computer and wait at least 30 seconds. If the drivers are installed correctly, the yellow LED in the Siam Kitty board should be illuminated.
- 5) Open a DOS command window and navigate to the directory where the host software is located.  For example, if it is in C:\myfolder\MAX7037, then issue the command 'cd C:\myfolder\MAX7037'.
- 6) In the command window, type ' MAX7073host.exe' and hit enter. You should see all the options of the command line tool and their descriptions. Type ' MAX7037host.exe -scan' and hit ' Enter' .  If the device is connected, at the bottom of the screen you will see a line containing the serial number of the first Siam Kitty board, for example ' Device 0: SKZ8TKQZA '. Note the serial number obtained with the scan operation (e.g., ' SKZ8TKQZA '), and designate this Siam Kitty board as the transmitter.
- 7) Connect the second Siam Kitty board to the same computer and wait at least 30 seconds. Type 'MAX7037host.exe -scan' and hit enter. If both Siam Kitty boards are connected, you will see a screen that shows two lines containing the serial number of the first and second Siam Kitty boards, for example ' Device 0: SKZ8TKQZA ' and ' Device 1: SKZ8TN4TA '. Note the serial number of the Device

Evaluates: MAX7037

1 obtained with scan operation (e.g., ' SKZ8TN4TA ') and designate the second Siam Kitty board as the receiver.

## Connections

- 1) Connect the first MAX7037 EV kit, X12 connector, to the first Siam Kitty board (i.e., SKZ8TKQZA) through a Mini-D Ribbon (MDR) cable and consider it to be the transmitter. The power for the EV kit is provided by the Siam Kitty board.
- 2) Connect the second MAX7037 EV kit to the second Siam Kitty Board (i.e., SKZ8TN4TA) and consider it as the receiver.
- 3) Connect an SMA Cable to the Ant SMA connector (X16) of the EV kit designated as the transmitter. Then connect 60dB of attenuation at the other end of the SMA Cable and connect it to the Ant SMA connector (X16) of the EV kit designated as the receiver.

## Downloading Firmware

- 1) Download the MAX7037\_FW\_V1.0.hex firmware binary file from Maxim to the same folder the MAX7037host.exe file was downloaded.
- 2) To program MAX7037\_FW\_V1.0.hex to the MAX7037 IC of the transmitter EV kit, type the command 'MAX7037host.exe -sn SKZ8TKQZA -wprg MAX7037\_FW\_V1.0.hex' into the command line interface, then hit 'Enter'. Note that this is an example. Replace the serial number with the one obtained with the scan operation.
- 3) To program MAX7037\_FW\_V1.0.hex to MAX7037 IC of the receiver EV kit, type the command 'MAX7037host.exe -sn SKZ8TN4TA -wprg MAX7037\_FW\_V1.0.hex' into the command line interface, then hit 'Enter'. Note that this is an example. Replace the serial number with the one obtained with the scan operation.

## Downloading TeraTerm Program

This  program  can  be  downloaded  for  free  from  the TeraTerm  Homepage .  Since  it  is  known  that  TeraTerm works well with no issues, it is recommended for use with the MAX7037 EV kit.

- 1) Start TeraTerm. A dialog box will be opened along with a terminal window. Click on the Serial button. Then, click on the pull down menu for Port.  At this point, you have to select which COM port to use. Typically, the only way to find this out is by trial-anderror; that is, select each port in turn and see if it works. Once the port is known, it will not change, so it should just be noted. Then, on subsequent startups, you can just directly select the known COM port.

│

## MAX7037 Evaluation Kit

As an example, if COM1 is the first COM port indicated by the TeraTerm New Connection dialog box, select this, and click 'OK'. Then, in the terminal window, select Setup -&gt; Serial Port…  Click on Baud rate, and select 38400. All other serial port parameters should remain as default. The default settings are Data = 8 bit, Parity = none, Stop = 1 bit, Flow Control = none. Click on 'OK'.

Note: An important point is that the serial link only operates correctly at a baud rate of 38400 bits per second.

- 2) Press the RESET button on the transmitter EV kit and see if the following command prompt appears in the terminal window: ' Welcome to 7037 command line interface, type 'help' for available commands '. If no text appears, then the correct COM port is not selected, and you have to repeat the procedure with the next COM port in the list.  Select Setup -&gt; Serial Port…, then select the next COM port in the Serial Port Setup window.  Click OK, then press the EV kit's RESET button. Once you have found the correct COM port, the command prompt will appear. Note: When starting up the terminal display, it is common to forget to configure the Baud rate (defaults to 9600bps). In this case, when you press the EV kit RESET button, some strange characters

will be printed to the display.

- 3) Repeat the whole procedure to find and configure the COM port of the receiver EV kit. Open a second TeraTerm display, and find which COM port it is connected to.
- 4) In the typical usage case, where two EV kits are connected to the same PC, and where one EV kit is designated the transmitter and the other the receiver, it is recommended to put a label on the transmitter and receiver EV kits indicating which is the transmitter and which is the receiver. Make a note of which COM port number corresponds to the transmitter and which to the receiver.  Position the two terminal windows on the PC display with transmitter on left and receiver on right just so as to be able to keep track of which is which.  It is also possible to change the text at the top of the terminal window to indicate the transmitter or receiver. Select Setup -&gt; Window and type the desired header text into the Title field.

## Procedure

The EV kits are configured and controlled via the serial communication port of the MAX7037. The details of the commands  are  contained  in  the  MAX7037  data  sheet, Communication section.  Refer  to  that  document  for detailed information.

- 1) Configure the transmitter EV kit to the desired mode, e.g., FSK, 315MHz, 31.25Kbps operation: On the transmitter terminal window, type the command: &gt;&gt;config\_tx\_radio 3, for 315MHz, FSK, 31.25Kbps , &gt;&gt;config\_tx\_radio 4, for 434MHz, FSK, 31.25Kbps , &gt;&gt;config\_tx\_radio 6, for 868MHz, FSK, 31.25Kbps , &gt;&gt;config\_tx\_radio 1, for 902MHz, FSK, 31.25Kbps , &gt;&gt;config\_tx\_radio 2, for 915MHz, FSK, 125Kbps , &gt;&gt;config\_tx\_radio 5, for 928MHz, FSK, 125Kbps , then press Enter.
2. 2)
3. Configure the receiver EV kit to the same mode as transmitter: On the receiver terminal window, type the command: &gt;&gt;config\_rx\_radio 3, for 315MHz, FSK, 31.25Kbps , &gt;&gt;config\_rx\_radio 4, for 434MHz, FSK, 31.25Kbps , &gt;&gt;config\_rx\_radio 6, for 868MHz, FSK, 31.25Kbps , &gt;&gt;config\_rx\_radio 1, for 902MHz, FSK, 31.25Kbps , &gt;&gt;config\_rx\_radio 2, for 915MHz, FSK, 125Kbps , &gt;&gt;config\_rx\_radio 5, for 928MHz, FSK, 125Kbps , then press enter.
- 3) Load the packet to be used in the test to the transmitter EV kit:
5. On the transmitter terminal window, type the command: &gt;&gt;write\_tx\_pkt 3 , then press Enter.
- 4) Load the packet to be used in the test to the receiver EV kit: On the receiver terminal window, type the command: &gt;&gt;write\_rx\_pkt 3 , then press Enter.
- 5) Reset the BER value of the receiver EV kit: On the receiver terminal window, type the command: &gt;&gt;reset\_ber , then press Enter.
- 6) Enable BER measurement at the receiver EV kit: On the receiver terminal window, type the command: &gt;&gt;ber\_enable , then press Enter.
- 7) Set the interval of the transmitter EV kit: On the transmitter terminal window, type the command: &gt;&gt;tx\_interval 20 , then press Enter.
- 8) Configure transmitter EV kit to transmit the packet continuously:

On the transmitter terminal window, type the command: &gt;&gt;send\_pkt 0 , then hit enter. Once you press Enter , the D0 LED (located beside the S8 switch of the 8-switch DIP labelled S8-S15) on the transmitter EV kit will start blinking.

│

Evaluates: MAX7037

## MAX7037 Evaluation Kit

- 9) Configure receiver EV kit to receive packets: On the receiver terminal window, type the command: &gt;&gt;rx\_pkt\_start , then hit enter. Once you press Enter, the D0 LED on the receiver EV kit also will start blinking.
- 10)  Run the test until at least 100,000 bits have been received. For this purpose, the test should be run for at least 42 seconds. You can monitor the current Bit Error Rate (BER) value, and how many bits have been transmitted, by issuing command &gt;&gt;read\_ber , on the receiver terminal window. When you type the command, you may not see the command on the terminal window. In such a case, type the command and press Enter. If you mistype, you will receive the ' not a valid cmd ', then, retype the command and press Enter.
- 11)  After 100,000 bits have been received, stop transmission at transmitter EV kit: On the transmitter terminal window, type the command: &gt;&gt;q , then press Enter. Once you press Enter, the D0 LEDs on the transmitter and receiver EV kits will stop blinking.
- 12)  Stop reception at receiver EV kit: On the receiver terminal window, type the command: &gt;&gt;rx\_pkt\_stop , then press Enter. The numerator of the BER value should be 0.

## Table 1. RF Matching Components

| RF MATCHING COMPONENTS TO CONFIGURE AN EV KIT TO WORKAT ONE OF THE BELOW FREQUENCIES | RF MATCHING COMPONENTS TO CONFIGURE AN EV KIT TO WORKAT ONE OF THE BELOW FREQUENCIES | RF MATCHING COMPONENTS TO CONFIGURE AN EV KIT TO WORKAT ONE OF THE BELOW FREQUENCIES | RF MATCHING COMPONENTS TO CONFIGURE AN EV KIT TO WORKAT ONE OF THE BELOW FREQUENCIES | RF MATCHING COMPONENTS TO CONFIGURE AN EV KIT TO WORKAT ONE OF THE BELOW FREQUENCIES |
| - | - | - | - | - |
| COMPONENT FREQUENCY (MHz) | 315 | 434 | 868 | 902/915/928 |
| SAW Filter/Balun Option | SAW Filter | SAW Filter | SAW Filter | Balun |
| R24/R29/R30 | 0Ω | 0Ω | 0Ω | OPEN |
| R22/R23/R31/R32 | OPEN | OPEN | OPEN | 0Ω |
| C30/C31 | 220pF | 220pF | 8.2pF | OPEN |
| L2/L3 | 33nH | 27nH | 8.2nH | OPEN |
| FL1 | B3741 | B3743 | B3744 | OPEN |
| L1 | 68nH | 47nH | 22nH | OPEN |
| L4 | 120nH | 100nH | 100nH | 100nH |
| C33 | OPEN | OPEN | 2.7pF | OPEN |
| C34/C35 | OPEN | OPEN | OPEN | 1.8pF |
| L5/L6/L7/L8/L9 | OPEN | OPEN | OPEN | 18nH |
| C3 | OPEN | OPEN | OPEN | 1.5pF |
| C36 | OPEN | OPEN | OPEN | 220pF |

- 13)  Reset both EV kits by pressing the RESET button on the EV kit.
- 14)  Swap the role of transmit and receive EV kits by designating the transmitter terminal window as receiver and vice versa. Then repeat the above procedure from step 1.

Note that this procedure is testing two EV kits at a time. In  the  first  pass,  the  transmit  functionality  of  one  EV  kit and the receive functionality of the other EV kit is being tested.  In  the  second  pass,  the  roles  of  transmitter  and receiver are reversed. This two-pass procedure provides test coverage of both transmit and receive functionality of both EV kits.

## Changing EV Kit for Operation at Other Frequencies

In order to change the operating frequency of an EV kit, it is necessary to install the correct RF matching components between the IC and the antenna SMA connector. EV kits are shipped from Maxim with the components corresponding to the 315MHz, 434MHz, 868MHz, or 915MHz frequencies. Refer to Table 1 to determine how to modify the RF frontend circuitry to allow operation at other frequencies.

## Component Suppliers

| SUPPLIER | WEBSITE |
| - | - |
| Murata | http://www.murata.com/ |
| TDK | http://www.tdk.com/ |
| Taiyo Yuden | http://www.t-yuden.com/ |
| Vishay | http://www.vishay.com/ |
| Lite-On Inc. | http://www.us.liteon.com/ |
| Diodes Incorporated | http://www.diodes.com/ |
| Broadcom Limited (Avago) | http://www.avagotech.com/ |
| EPCOS (TDK) | http://en.tdk.eu/ |
| Samtec Inc. | https://www.samtec.com/ |
| Apem Inc. | http://www.apem.com/ |
| C&K Component | http://www.ck-components.com/ |
| 3M | http://www.3m.com/ |
| Johnson | http://www.cinch.com/ |
| NDK (Nihon Dempa Kogyo Co) | http://www.ndk.com/ |
| TXC Corporation | http://www.txccrystal.com/ |
| KEMET | http://www.kemet.com/ |
| Panasonic Electronic Components | https://na.industrial.panasonic.com/ |
| Sullins Connector Solutions | http://www.sullinscorp.com/ |

## MAX7037\_315MHz EV Kit Bill of Materials

| Manufacturer KEMET KEMET/ MURATA |  | MURATA/TDK | MURATA | KEMET/ MURATA MURATA TDK MURATA LITE-ON ELECTRONICS; INC. VISHAY GENERAL | SEMICONDUCTOR DIODES INCORPORATED AVAGO TECHNOLOGIES TDK SAMTEC | SAMTEC SAMTEC | SAMTEC |  | SAMTEC MURATA TAIYO YUDEN TAIYO YUDEN | DIODES INCORPORATED VISHAY DALE/PANASONIC VISHAY DALE/ROHM VISHAY DALE VISHAY DALE VISHAY DALE/PANASONIC VISHAY DALE | VISHAY DALE VISHAY DALE | VISHAY DALE VISHAY DRALORIC |  | PANASONIC VISHAY DALE |  | APEM | C&K COMPONENTS | SULLINS ELECTRONICS CORP. |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Part Number C0603C100K1GAC C0603C101J5GAC/ GRM1885C1H101JA01 |  | GRM188R72A104KA35/CC0603KRX7R0BB104 | GRM155R71H221KA01 | C0402C100J5GAC; GRM1555C1H100JA01 GRM31CR70J226K C5750X7R1C476M230KB GRM188R71H821KA01 LTST-C190KRKT | SMBJ36A-E3 BAS16-7-F HSMG-C190 | B39321B3741H110 TSM-102-01-L-SV | TSM-103-01-T-SV TSM-103-01-T-DV | TSM-102-01-T-DV | TSM-104-01-L-DV LQW15AN68NG00 HK100533NJ HK1005R12J | ZXMS6006DGTA CRCW060310K0FK/ERJ-3EKF1002 CRCW06031M00FK;MCR03EZPFX1004 CRA06P08310K0J CRA06P083100KJ | CRCW0603100RFK/ERJ-3EKF1000 CRCW0603270RFK CRA06P083330RJ | CRCW060333K0FK CRCW060356K0FK CRCW06030000Z0EAHP |  | ERJ-2GE0R00X CRCW06031M80FK | OHM; NK236 | KSR211GLFS |  | BLACK; PLATED TIN STC02SYAN |
| Tolerance Description 0603 CERAMIC CAPACITOR, SMT | 0603 CERAMIC CAPACITOR, SMT | 0603 CERAMIC CAPACITOR, SMT | 0402 CERAMIC CAPACITOR, SMT | ±5% 0402 CERAMIC CAPACITOR, SMT 1206 CERAMIC CAPACITOR, SMT 2220 CERAMIC CAPACITOR, SMT 0603 CERAMIC CAPACITOR, SMT DIODE; LED; ULTRA BRIGHT AlInCaP CHIP LED; RED; SMT; VF=2V; IF=0.025A | DIODE; TVS; SMB (DO-214AA); VRM=36V; IPP=10.3A DIODE; SWT; SMT (SOT-23); PIV=75V; IF=0.3A PIV=2.2V; | DIODE; LED; SURFACE MOUNT CHIP LED; GREEN; SMT (0603); IF=0.02A FILTER; SAW; B3741 SERIES; SMT; 315.0MHZ | CONNECTOR; MALE; SMT; SINGLE ROW; STRAIGHT THROUGH; 2PINS CONNECTOR; MALE; SMT; TSM SERIES; STRAIGHT; 3PINS | CONNECTOR; MALE; SMT; SMT .025IN SQ POST HEADER; STRAIGHT; 6PINS CONNECTOR; MALE; SMT; .025IN SQ POST HEADER; STRAIGHT; 4PINS | CONNECTOR; MALE; SMT; SMT .025IN SQ POST HEADER; STRAIGHT; 8PINS 0402 WIREWOUND INDUCTOR, SMT 0402 CERAMIC INDUCTOR, SMT 0402 CERAMIC INDUCTOR, SMT | ±5% TRAN; 60V N-CHANNEL SELF PROTECTED ENHANCEMENT MODE INTELLIFET MOSFET; NCH; SOT223-4; PD-(3W); I-(2.8A); V-(60V)) ±1% 0603 THICK FILM RESISTOR, 0.10W ±1% 0603 THICK FILM RESISTOR, 0.10W ±5% 1206 ARRAY RESISTOR, SMT, 0.063W | ±5% 1206 ARRAY RESISTOR, SMT, 0.063W ±1% 0603 THICK FILM RESISTOR, 0.10W ±1% 0603 THICK FILM RESISTOR, 0.10W ±5% 1206 ARRAY RESISTOR, SMT, 0.063W ±1% 0603 THICK FILM RESISTOR, 0.10W ±1% 0603 THICK FILM RESISTOR, 0.10W | 0%, 0603 THICK FILM RESISTOR, 0.25W | 0%, 0402 THICK FILM RESISTOR, 0.10W 0603 THICK FILM RESISTOR, 0.10W |  | SWITCH; SPDT; THROUGH HOLE; 12V; 0.5A; NK SERIES; RINSULATION= OHM; APEM | RCOIL= SWITCH, SPST, 32V, 0.05A, SUBMINIATURE TACT SWITCH, | RCOIL=10G OHM | TEST POINT; JUMPER; STR; TOTAL LENGTH=0.256IN; INSULATION=PBT CONTACT=PHOSPHOR BRONZE; COPPER OVERALL |
| ±10% ±5% |  | ±10% | ±10% | ±10% ±20% ±10% |  |  |  |  | ±2% ±5% |  |  | JUMPER |  | JUMPER ±1% |  |  |  |  |
| Value 10pF 100pF |  | Do not install 0.1μF | 220pF | 10pF 22μF 47μF 820pF LTST-C190KRKT | 36V BAS16-7-F | HSMG-C190 | 315.0MHZ TSM-102-01-L-SV | TSM-103-01-T-SV TSM-103-01-T-DV | TSM-102-01-T-DV TSM-104-01-L-DV | 68nH 33nH 120nH Do not install ZXMS6006DGTA | 10K OHM 1M OHM 10K OHM 100K OHM 100 OHM 270 OHM | 330 OHM 33K OHM 56K OHM 0 OHM |  | Do not install 0 OHM | 1.8M OHM Do not install | NK236 | KSR211GLFS Do not install | STC02SYAN |
| Qty 2 2 |  | 8 9 | 10 | 2 1 1 1 12 | 4 2 | 1 | 1 6 | 2 | 1 1 1 | 1 2 1 5 4 3 1 | 1 8 1 1 3 2 | 2 1 | 5 | 3 1 | 1 24 | 2 | 1 | 6 |
| Item Reference C1, C19 C2, C13 | C3, C9, C21, C28, C33-C35, | C36 C4, C6, C10, C12, C15-C18, | C20 C5, C22-C25, C27, C29, C30, C31, C32 | C7, C8 C11 C14 C26 D0-D7, D24-D27 | D8, D11-D13 D9, D10 | D15 | FL1 J1, J3, J5, J8, J9, X17 J2, | J10 J4 | J6 J7 L3 | L1 L2, L4 L5-L9 Q1-Q4 R1, R7, R18 R2 | R3 R4, R6, R10, R11, R15, R19, R20, R27 R5 R8 R9, R12, R21 R13, R26 | R14, R25 R16 |  | R17, R22-R23, R31-R32 R24, R29, R30 R28 | P1 S0-S15, S17, S18, S22-S27 | S19, S21 S20 |  | SH1-SH6 |

Evaluates: MAX7037

## MAX7037\_315MHz EV Kit Bill of Materials (continued)

<!-- image -->

| Manufacturer | MAXIM |  | 3M ELECTRONIC SOLUTIONS DIVISION | JOHNSON COMPONENTS | NIHON DEMPA KOGYO CO | TXC CORPORATION MAXIM |  |
| - | - | - | - | - | - | - | - |
| Part Number | MAX7037EGL+ |  | N10214-5212PC | 142-0701-201 | NX2520SA-16MHZ-STD-CSX-1 | 9HT10-32.768KEZF-T MAX7037315MHZ |  |
| Description | EVKIT PART-IC; TXRX; SUB-1GHZ; ULTRA LOW POWER; RF ISM TRANSCEIVER FOR CUSTOMER/INDUSTRIAL APPLICATION; TQFN40-EP |  | CONNECTOR; FEMALE; THROUGH HOLE; MINI D RIBBON; RIGHT ANGLE; 14PINS | CONNECTOR; FEMALE THREADED; THROUGH HOLE; SMA; STRAIGHT THROUGH; 5PINS | CRYSTAL; SMT 2.5MMX2MM; 8PF; 16MHZ; +/-10PPM; +/-10PPM | CRYSTAL; SMT 3.2MMX1.5MM; 12.5PF; 32.768KHZ; +/-20PPM PCB:MAX7037315MHZ |  |
| Value Tolerance | MAX7037EGL+ | Do not install Do not install | N10214-5212PC | 142-0701-201 | 16MHZ | 32.768KHZ PCB |  |
| Qty | 1 | 1 15 | 1 | 1 | 1 | 1 1 | 169 |
| Reference | U2 | VB1 X0-X11, X13-X15 | X12 | X16 | Z1 | Z2 PCB |  |
| Item | 44 | 45 46 | 47 | 48 | 49 | 50 51 | TOTAL |

Evaluates: MAX7037

## MAX7037\_434MHz EV Kit Bill of Materials

| Manufacturer KEMET | KEMET/ MURATA | MURATA/ | TDK | MURATA | KEMET/ MURATA | MURATA TDK MURATA | LITE-ON ELECTRONICS; INC. | VISHAY GENERAL SEMICONDUCTOR | DIODES INCORPORATED | AVAGO TECHNOLOGIES | TDK | SAMTEC | SAMTEC | SAMTEC | SAMTEC | SAMTEC | MURATA TAIYO YUDEN TAIYO YUDEN | DIODES INCORPORATED |  | VISHAY DALE/ PANASONIC VISHAY DALE/ | ROHM VISHAY DALE | VISHAY DALE VISHAY DALE/ PANASONIC |  |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Part Number C0603C100K1GAC | C0603C101J5GAC/ GRM1885C1H101JA01 | GRM188R72A104KA35/ CC0603KRX7R0BB104 | GRM155R71H221KA01 | C0402C100J5GAC; GRM1555C1H100JA01 | GRM31CR70J226K C5750X7R1C476M230KB | GRM188R71H821KA01 | LTST-C190KRKT | SMBJ36A-E3 | BAS16-7-F HSMG-C190 | B39431B3743H110 |  | TSM-102-01-L-SV | TSM-103-01-T-SV | TSM-103-01-T-DV | TSM-102-01-T-DV | TSM-104-01-L-DV | LQW15AN47NG00 HK100527NJ HK1005R10J | ZXMS6006DGTA | CRCW060310K0FK/ ERJ-3EKF1002 | CRCW06031M00FK; | MCR03EZPFX1004 CRA06P08310K0J | CRA06P083100KJ | CRCW0603100RFK/ ERJ-3EKF1000 |
| Description 0603 CERAMIC CAPACITOR, SMT | 0603 CERAMIC CAPACITOR, SMT | 0603 CERAMIC CAPACITOR, SMT | 0402 CERAMIC CAPACITOR, SMT | 0402 CERAMIC CAPACITOR, SMT | 1206 CERAMIC CAPACITOR, SMT 2220 CERAMIC CAPACITOR, SMT | 0603 CERAMIC CAPACITOR, SMT CHIP | DIODE; LED; ULTRA BRIGHT AlInCaP LED; RED; SMT; VF=2V; IF=0.025A | DIODE; TVS; SMB (DO-214AA); VRM=36V; IPP=10.3A | DIODE; SWT; SMT (SOT-23); PIV=75V; IF=0.3A DIODE; LED; SURFACE MOUNT CHIP LED; | GREEN; SMT (0603); PIV=2.2V; IF=0.02A FILTER; SAW; B3743 SERIES; SMT; | 433.92MHZ CONNECTOR; MALE; SMT; SINGLE ROW; | STRAIGHT THROUGH; 2PINS CONNECTOR; MALE; SMT; TSM SERIES; | STRAIGHT; 3PINS CONNECTOR; MALE; SMT; SMT .025IN SQ | POST HEADER; STRAIGHT; 6PINS | CONNECTOR; MALE; SMT; .025IN SQ POST HEADER; STRAIGHT; 4PINS | CONNECTOR; MALE; SMT; SMT .025IN SQ POST HEADER; STRAIGHT; 8PINS 0402 WIREWOUND INDUCTOR, SMT | 0402 CERAMIC INDUCTOR, SMT 0402 CERAMIC INDUCTOR, SMT | TRAN; 60V N-CHANNEL SELF PROTECTED ENHANCEMENT MODE INTELLIFET MOSFET; NCH; SOT223-4; PD-(3W); I-(2.8A); V-(60V)) |  | 0603 THICK FILM RESISTOR, 0.10W | 0603 THICK FILM RESISTOR, 0.10W 1206 ARRAY RESISTOR, SMT, 0.063W | 1206 ARRAY RESISTOR, SMT, 0.063W | 0603 THICK FILM RESISTOR, 0.10W |
| Tolerance ±10% | ±5% |  | ±10% | ±10% | ±5% | ±10% ±20% ±10% |  |  |  |  |  |  |  |  |  |  | ±2% ±5% ±5% |  |  | ±1% | ±1% ±5% | ±5% | ±1% |
| Value 10pF | 100pF | Do not install | 0.1μF | 220pF | 10pF | 22μF 47μF 820pF | LTST-C190KRKT | 36V | BAS16-7-F | HSMG-C190 | 433.92MHZ | TSM-102-01-L-SV | TSM-103-01-T-SV | TSM-103-01-T-DV | TSM-102-01-T-DV | TSM-104-01-L-DV | 47nH 27nH 100nH Do not install |  | ZXMS6006DGTA | 10K OHM | 1M OHM 10K OHM | 100K OHM | 100 OHM |
| Qty 2 | 2 | 8 | 9 | 10 | 2 | 1 1 1 | 12 | 4 | 2 | 1 | 1 | 6 | 2 | 1 | 1 | 1 | 1 2 1 5 | 4 |  | 3 | 1 1 | 8 | 1 |
| Reference C1, C19 | 2 C2, C13 | C3, C9, C21, C28, C33-C35, C36 C4, C6, C10, C12, C15-C18, | C20 C5, C22-C25, C27, C29, C30, | C31, C32 5 C7, C8 | C11 C14 | 6 7 C26 | D0-D7, D24-D27 | D8, D11-D13 | D9, D10 | D15 | FL1 | J1, J3, J5, J8, J9, X17 | J2, J10 | J4 | J6 | J7 | L1 L2, L3 L4 L5-L9 | Q1-Q4 | R1, R7, R18 | R2 | R3 | R4, R6, R10, R11, R15, R19, R20, R27 | R5 |
| Item 1 |  | 3 | 4 | 9 |  | 8 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 21 22 23 |  | 24 | 25 | 26 27 | 28 | 29 |

Evaluates: MAX7037

## MAX7037\_434MHz EV Kit Bill of Materials (continued)

| Manufacturer VISHAY DALE VISHAY DALE VISHAY DALE VISHAY DALE | VISHAY DRALORIC | PANASONIC | VISHAY DALE | APEM | C&K COMPONENTS |  | SULLINS ELECTRONICS CORP. |  | MAXIM | 3M | ELECTRONIC SOLUTIONS DIVISION | JOHNSON COMPONENTS | NIHON DEMPA KOGYO CO | TXC CORPORATION | MAXIM |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Part Number CRCW0603270RFK CRA06P083330RJ CRCW060333K0FK CRCW060356K0FK | CRCW06030000Z0EAHP | ERJ-2GE0R00X | CRCW06031M80FK | NK236 | KSR211GLFS |  | STC02SYAN | MAX7037EGL+ |  |  | N10214-5212PC | 142-0701-201 | +/- NX2520SA-16MHZ-STD-CSX-1 | 9HT10-32.768KEZF-T | MAX7037434MHZ |
| Description 0603 THICK FILM RESISTOR, 0.10W 1206 ARRAY RESISTOR, SMT, 0.063W 0603 THICK FILM RESISTOR, 0.10W 0603 THICK FILM RESISTOR, 0.10W | 0603 THICK FILM RESISTOR, 0.25W | 0402 THICK FILM RESISTOR, 0.10W | 0603 THICK FILM RESISTOR, 0.10W | SWITCH; SPDT; THROUGH HOLE; 12V; 0.5A; NK SERIES; RCOIL= OHM; RINSULATION= OHM; APEM | SWITCH, SPST, 32V, 0.05A, SUBMINIATURE TACT SWITCH, RCOIL=10G OHM | TEST POINT; JUMPER; STR; TOTAL | LENGTH=0.256IN; BLACK; INSULATION=PBT CONTACT=PHOSPHOR BRONZE; COPPER PLATED TIN OVERALL | EVKIT PART-IC; TXRX; SUB-1GHZ; ULTRA LOW POWER; RF ISM TRANSCEIVER FOR CUSTOMER/INDUSTRIAL APPLICATION; | TQFN40-EP 6X6 | CONNECTOR; FEMALE; THROUGH | HOLE; MINI D RIBBON; RIGHT ANGLE; 14PINS | CONNECTOR; FEMALE THREADED; THROUGH HOLE; SMA; STRAIGHT THROUGH; 5PINS | CRYSTAL; SMT 2.5MMX2MM; 8PF; 16MHZ; 10PPM; +/-10PPM | CRYSTAL; SMT 3.2MMX1.5MM; 12.5PF; 32.768KHZ; +/-20PPM | PCB:MAX7037434MHZ |
| Tolerance ±1% ±5% ±1% ±1% | 0%, JUMPER | 0%, | JUMPER ±1% |  |  |  |  |  |  |  |  |  |  |  |  |
| Value 270 OHM 330 OHM 33K OHM 56K OHM | 0 OHM Do not install | 0 OHM | 1.8M OHM Do not install | NK236 | KSR211GLFS | Do not install | STC02SYAN | Do not install | MAX7037EGL+ | Do not install Do not install | N10214-5212PC | 142-0701-201 | 16MHZ | 32.768KHZ | PCB |
| Qty 1 3 2 2 | 1 5 | 3 | 1 1 | 24 | 2 | 1 | 6 | 1 | 1 | 1 15 | 1 | 1 | 1 | 1 | 1 169 |
| Reference R8 R9, R12, R21 R13, R26 R14, R25 | R16 | R17, R22-R23, R31-R32 R24, R29, R30 | R28 P1 | S0-S15, S17, S18, S22-S27 | S19, S21 | S20 | SH1-SH6 | U1 U2 | 45 VB1 | X0-X11, X13-X15 | X12 | X16 | Z1 | Z2 | PCB |
| Item 30 31 32 33 | 34 | 35 36 | 37 38 | 39 | 40 | 41 | 42 | 43 | 44 | 46 | 47 | 48 | 49 | 50 | 51 TOTAL |

Evaluates: MAX7037

│

## MAX7037\_868MHz EV Kit Bill of Materials

| Manufacturer KEMET KEMET/ | MURATA | MURATA/ TDK MURATA KEMET/ | MURATA MURATA TDK MURATA | MURATA MURATA | LITE-ON ELECTRONICS; INC. | VISHAY GENERAL SEMICONDUCTOR | DIODES INCORPORATED | AVAGO TECHNOLOGIES TDK | SAMTEC | SAMTEC | SAMTEC | MURATA MURATA TAIYO YUDEN | SAMTEC INCORPORATED | DIODES | VISHAY DALE/ ROHM | VISHAY DALE VISHAY DALE | VISHAY DALE/ PANASONIC VISHAY DALE |  |  |  | VISHAY DALE/ |  | PANASONIC |  |  |  | SAMTEC |  |  |  |  |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Part Number C0603C100K1GAC C0603C101J5GAC/ | GRM1885C1H101JA01 | GRM188R72A104KA35/ CC0603KRX7R0BB104 GRM155R71H221KA01 C0402C100J5GAC; | GRM1555C1H100JA01 GRM31CR70J226K C5750X7R1C476M230KB GRM188R71H821KA01 | GRM1555C1H8R2CA01 GRM1555C1H2R7CA01 | LTST-C190KRKT |  | SMBJ36A-E3 BAS16-7-F | HSMG-C190 B39871B3744H110 | TSM-102-01-L-SV TSM-103-01-T-SV | TSM-103-01-T-DV | TSM-102-01-T-DV | LQW15AN22NG00 LQW15AN8N2G00 HK1005R10J | TSM-104-01-L-DV | ZXMS6006DGTA | ERJ-3EKF1002 CRCW06031M00FK; MCR03EZPFX1004 | CRA06P08310K0J | CRA06P083100KJ CRCW0603100RFK/ ERJ-3EKF1000 |  |  |  | CRCW060310K0FK/ | CRCW0603270RFK |  |  |  |  |  |  |  | HEADER; |  |
| Description 0603 CERAMIC CAPACITOR, SMT | 0603 CERAMIC CAPACITOR, SMT | ±10% 0603 CERAMIC CAPACITOR, SMT 0402 CERAMIC CAPACITOR, SMT | 0402 CERAMIC CAPACITOR, SMT 1206 CERAMIC CAPACITOR, SMT 2220 CERAMIC CAPACITOR, SMT | 0603 CERAMIC CAPACITOR, SMT 0402 CERAMIC CAPACITOR, SMT 0402 CERAMIC CAPACITOR, SMT | DIODE; LED; ULTRA BRIGHT AlInCaP CHIP LED; RED; SMT; VF=2V; IF=0.025A | DIODE; TVS; SMB (DO-214AA); VRM=36V; IPP=10.3A | DIODE; SWT; SMT (SOT-23); PIV=75V; IF=0.3A SMT | DIODE; LED; SURFACE MOUNT CHIP LED; GREEN; (0603); PIV=2.2V; IF=0.02A | FILTER; SAW; B3744 SERIES; SMT; 868.30MHZ CONNECTOR; MALE; SMT; SINGLE ROW; STRAIGHT THROUGH; 2PINS | CONNECTOR; MALE; SMT; TSM SERIES; STRAIGHT; 3PINS | CONNECTOR; MALE; SMT; SMT .025IN SQ POST HEADER; STRAIGHT; 6PINS | 0402 WIREWOUND INDUCTOR, SMT 0402 WIREWOUND INDUCTOR, SMT 0402 CERAMIC INDUCTOR, SMT | CONNECTOR; MALE; SMT; SMT .025IN SQ POST HEADER; STRAIGHT; 8PINS TRAN; 60V N-CHANNEL SELF PROTECTED ENHANCEMENT MODE INTELLIFET MOSFET; NCH; SOT223-4; PD-(3W); I-(2.8A); V-(60V)) | 0603 THICK FILM RESISTOR, 0.10W | 0603 THICK FILM RESISTOR, 0.10W | 1206 ARRAY RESISTOR, SMT, 0.063W 1206 ARRAY RESISTOR, SMT, 0.063W | 0603 THICK FILM RESISTOR, 0.10W |  |  |  |  | 0603 THICK FILM RESISTOR, 0.10W |  |  |  |  |  |  | STRAIGHT; 4PINS | CONNECTOR; MALE; SMT; .025IN SQ POST |  |
| Tolerance ±10% | ±5% | ±10% | ±5% | ±10% ±20% ±10% ±0.25pF | ±0.25pF |  |  |  |  |  |  | ±2% ±2% ±5% |  | ±1% | ±1% | ±5% ±5% | ±1% |  |  |  |  | ±1% |  |  |  |  |  |  |  |  |  |
| Value 10pF | 100pF Do not install | 0.1μF 220pF | 10pF | 22μF 47μF 820pF 8.2pF | 2.7pF LTST-C190KRKT | 36V | BAS16-7-F | HSMG-C190 | 868.30MHZ TSM-102-01-L-SV | TSM-103-01-T-SV | TSM-103-01-T-DV | 22nH 8.2nH 100nH Do not install | TSM-104-01-L-DV ZXMS6006DGTA |  | 1M OHM | 10K OHM 100K OHM | 100 OHM |  | 10K OHM |  |  | 270 OHM |  |  |  |  | TSM-102-01-T-DV |  |  |  |  |
| Qty 2 | 2 7 | 9 8 | 2 | 1 1 1 2 | 1 | 12 | 4 2 | 1 | 1 6 | 2 | 1 | 1 2 1 | 1 5 4 |  | 1 | 8 | 1 |  | 3 |  |  | 1 |  | 1 |  |  | 1 |  |  |  |  |
| Reference C1, C19 | C13 C3, C9, C21, C28, C34-C35, C36 | C6, C10, C12, C15-C18, C5, C22-C25, C27, C29, C32 | 6 C7, C8 | C11 8 C14 9 C26 10 C30, C31 | 11 C33 | D0-D7, D24-D27 | D11-D13 D9, D10 | D15 | J1, J3, J5, J8, J9, X17 | J2, J10 | J4 | L1 L2, L3 L4 | L5-L9 | Q1-Q4 | R1, R7, R18 | R3 R4, R6, R10, R11, | R20, R27 R5 |  |  |  |  |  |  |  |  |  |  | R15, R19, |  |  |  |
| Item | 3 | 5 |  |  | 12 |  | 14 |  | 17 | 18 | 19 | 23 24 25 |  | 26 | 27 |  | 31 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  | 21 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | 15 |  |  |  |  |  |  | 28 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  | 22 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  | 13 |  |  |  |  |  |  |  |  |  | 30 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 32 |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  | 16 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 29 |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  | 7 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | 4 |  |  |  |  | D8, |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | 2 C2, |  |  |  |  |  |  |  | FL1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | C4, C20 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | R8 |  |  | R2 | 20 |  |  | J6 |  | J7 |

Evaluates: MAX7037

## MAX7037\_868MHz EV Kit Bill of Materials (continued)

| Manufacturer | VISHAY DALE VISHAY DALE VISHAY DALE | VISHAY DRALORIC | PANASONIC VISHAY DALE | APEM |  | C&K COMPONENTS | SULLINS ELECTRONICS CORP. |  | MAXIM |  | 3M ELECTRONIC SOLUTIONS DIVISION | JOHNSON COMPONENTS | NIHON DEMPA KOGYO CO | TXC CORPORATION | MAXIM |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Part Number | CRA06P083330RJ CRCW060333K0FK CRCW060356K0FK | CRCW06030000Z0EAHP | ERJ-2GE0R00X CRCW06031M80FK | NK236 | KSR211GLFS |  | STC02SYAN |  | MAX7037EGL+ |  | N10214-5212PC | 142-0701-201 | NX2520SA-16MHZ-STD-CSX-1 | 9HT10-32.768KEZF-T | MAX7037868MHZ |
| Description | 1206 ARRAY RESISTOR, SMT, 0.063W THICK FILM RESISTOR, 0.10W | 0603 0603 THICK FILM RESISTOR, 0.10W 0603 THICK FILM RESISTOR, 0.25W | 0402 THICK FILM RESISTOR, 0.10W 0603 THICK FILM RESISTOR, 0.10W | SWITCH; SPDT; THROUGH HOLE; 12V; 0.5A; NK SERIES; RCOIL= OHM; RINSULATION= OHM; APEM | SWITCH, SPST, 32V, 0.05A, SUBMINIATURE TACT | SWITCH, RCOIL=10G OHM | TEST POINT; JUMPER; STR; TOTAL LENGTH=0.256IN; BLACK; INSULATION=PBT CONTACT=PHOSPHOR BRONZE; COPPER PLATED TIN OVERALL |  | EVKIT PART-IC; TXRX; SUB-1GHZ; ULTRA LOW POWER; RF ISM TRANSCEIVER FOR CUSTOMER/INDUSTRIAL APPLICATION; TQFN40-EP 6X6 |  | CONNECTOR; FEMALE; THROUGH HOLE; MINI D RIBBON; RIGHT ANGLE; 14PINS HOLE; | CONNECTOR; FEMALE THREADED; THROUGH SMA; STRAIGHT THROUGH; 5PINS | CRYSTAL; SMT 2.5MMX2MM; 8PF; 16MHZ; +/-10PPM | CRYSTAL; SMT 3.2MMX1.5MM; 12.5PF; 32.768KHZ; +/- 20PPM | PCB:MAX7037868MHZ |
| Tolerance | ±5% ±1% | ±1% 0%, JUMPER | 0%, JUMPER ±1% |  |  |  |  |  |  |  |  |  |  |  |  |
| Value | 330 OHM 33K OHM | 56K OHM 0 OHM | Do not install 0 OHM 1.8M OHM | Do not install NK236 | KSR211GLFS | Do not install | STC02SYAN | Do not install | MAX7037EGL+ | Do not install Do not install | N10214-5212PC | 142-0701-201 | 16MHZ | 32.768KHZ | PCB |
| Qty | 3 2 | 2 | 1 5 3 1 | 1 24 |  | 2 1 | 6 | 1 | 1 | 1 15 | 1 | 1 | 1 | 1 | 1 169 |
| Reference | R9, R12, R21 R13, R26 | R14, R25 R16 | R17, R22-R23, R31-R32 R24, R29, R30 | R28 P1 | S0-S15, S17, S18, S22-S27 | S19, S21 | S20 SH1-SH6 | U1 | U2 | VB1 X0-X11, X13-X15 | X12 | X16 | Z1 | Z2 | PCB |
| Item | 33 34 | 35 36 | 37 38 | 39 40 | 41 | 42 | 43 44 | 45 | 46 | 47 48 | 49 | 50 | 51 | 52 | 53 TOTAL |

Evaluates: MAX7037

│

## MAX7037\_915MHz EV Kit Bill of Materials

| Manufacturer KEMET KEMET/ | MURATA MURATA | MURATA/ TDK | MURATA KEMET/ MURATA |  | MURATA MURATA LITE-ON ELECTRONICS; INC. | VISHAY GENERAL SEMICONDUCTOR | DIODES INCORPORATED | AVAGO TECHNOLOGIES | SAMTEC | SAMTEC | SAMTEC | SAMTEC | SAMTEC DIODES INCORPORATED | TAIYO YUDEN TAIYO YUDEN |  | VISHAY DALE/ PANASONIC VISHAY DALE/ ROHM | VISHAY DALE | VISHAY DALE VISHAY DALE/ | PANASONIC | VISHAY DALE | VISHAY DALE |  |  |  | MURATA TDK |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| Part Number C0603C100K1GAC C0603C101J5GAC/ | GRM1885C1H101JA01 GRM1555C1H1R5BA01 GRM188R72A104KA35/ | CC0603KRX7R0BB104 | C0402C100J5GAC; GRM1555C1H100JA01 | GRM155R71H221KA01 | GRM188R71H821KA01 GRM1555C1H1R8BA01 LTST-C190KRKT |  | SMBJ36A-E3 | BAS16-7-F SMT | HSMG-C190 TSM-102-01-L-SV | TSM-103-01-T-SV | TSM-103-01-T-DV | TSM-102-01-T-DV | TSM-104-01-L-DV | HK1005R10J | HK100518NJ | ZXMS6006DGTA CRCW060310K0FK/ | ERJ-3EKF1002 CRCW06031M00FK; MCR03EZPFX1004 | CRA06P08310K0J | CRA06P083100KJ CRCW0603100RFK/ | ERJ-3EKF1000 CRCW0603270RFK | CRA06P083330RJ |  |  |  | GRM31CR70J226K C5750X7R1C476M230KB |
| Description 0603 CERAMIC CAPACITOR, SMT | 0603 CERAMIC CAPACITOR, SMT 0402 CERAMIC CAPACITOR, SMT | 0603 CERAMIC CAPACITOR, SMT | 0402 CERAMIC CAPACITOR, SMT | 0402 CERAMIC CAPACITOR, SMT | 1206 CERAMIC CAPACITOR, SMT 2220 CERAMIC CAPACITOR, SMT 0603 CERAMIC CAPACITOR, SMT 0402 CERAMIC CAPACITOR, SMT | DIODE; LED; ULTRA BRIGHT AlInCaP CHIP LED; RED; SMT; VF=2V; IF=0.025A | DIODE; TVS; SMB (DO-214AA); VRM=36V; IPP=10.3A | DIODE; SWT; SMT (SOT-23); PIV=75V; IF=0.3A DIODE; LED; SURFACE MOUNT CHIP LED; GREEN; | (0603); PIV=2.2V; IF=0.02A | CONNECTOR; MALE; SMT; SINGLE ROW; STRAIGHT THROUGH; 2PINS | CONNECTOR; MALE; SMT; TSM SERIES; STRAIGHT; 3PINS | CONNECTOR; MALE; SMT; SMT .025IN SQ POST HEADER; STRAIGHT; 6PINS | CONNECTOR; MALE; SMT; .025IN SQ POST HEADER; STRAIGHT; 4PINS ENHANCEMENT MODE INTELLIFET MOSFET; NCH; | 0402 CERAMIC INDUCTOR, SMT | HEADER; STRAIGHT; 8PINS 0402 CERAMIC INDUCTOR, SMT TRAN; 60V N-CHANNEL SELF PROTECTED | CONNECTOR; MALE; SMT; SMT .025IN SQ POST SOT223-4; PD-(3W); I-(2.8A); V-(60V)) 0603 THICK FILM RESISTOR, 0.10W | 0603 THICK FILM RESISTOR, 0.10W | 1206 ARRAY RESISTOR, SMT, 0.063W | 1206 ARRAY RESISTOR, SMT, 0.063W | 0603 THICK FILM RESISTOR, 0.10W 0603 THICK FILM RESISTOR, 0.10W | 1206 ARRAY RESISTOR, SMT, 0.063W |  |  |  |  |
| Tolerance ±10% | ±5% ±0.1pF | ±10% | ±10% | ±5% | ±10% ±20% ±10% ±0.1pF |  |  |  |  |  |  |  |  |  | ±5% ±5% | ±1% | ±1% | ±5% | ±5% | ±1% ±1% | ±5% |  |  |  |  |
| Value 10pF | 100pF 1.5pF | 0.1μF | 220pF | 10pF | Do not install 22μF 47μF 820pF 1.8pF | LTST-C190KRKT | 36V | BAS16-7-F HSMG-C190 |  | TSM-102-01-L-SV |  | TSM-103-01-T-DV | TSM-102-01-T-DV | Do not install | 100nH 18nH | 10K OHM |  | 10K OHM | 100K OHM | 100 OHM 270 OHM | 330 OHM | 1M OHM |  |  |  |
| Qty 2 | 2 1 | 9 | 9 | 2 | 6 1 1 1 2 | 12 | 4 | 2 1 | 6 | 2 TSM-103-01-T-SV |  | 1 | 1 | 1 TSM-104-01-L-DV | 3 1 5 | 4 ZXMS6006DGTA | 3 | 1 | 8 | 1 1 | 3 | 1 |  |  |  |
| Reference C1, C19 | C2, C13 | C3 C4, C6, C10, C12, C15-C18, | C20 C5, C22-C25, C27, C29, C36 | C7, C8 | C9, C21, C28, C30-C31 C11 C14 C26 C34, C35 | D0-D7, D24-D27 | D8, D11-D13 | D9, D10 | D15 X17 | J1, J3, J5, J8, J9, | J2, J10 | J4 |  | J6 J7 | L2-L3 L4 L5-L9 | R1, R7, R18 | Q1-Q4 | R2 | R3 R4, R6, R10, | R5 | R9, R12, R21 |  | R11, R15, | R27 |  |
| Item |  |  |  | 6 | 8 9 10 11 |  | 13 |  |  |  | 17 | 18 | 19 | 20 | 22 23 | 24 |  | 26 |  | R8 | 31 |  |  |  |  |
|  |  |  |  |  |  | 12 |  |  |  | 16 |  |  |  |  |  | 25 |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | 14 |  |  |  |  |  |  |  |  |  |  | 28 | 30 |  |  |  |  |  |
|  | 2 |  |  |  |  |  |  |  |  |  |  |  |  | 21 |  |  |  |  | 27 |  |  |  |  |  |  |
|  |  | 3 |  |  |  |  |  | 15 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  | 5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 29 |  |  |  |  |  |
|  |  |  |  |  | 7 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | R20, |  |  |  |  |  |  |  |
|  |  |  | 4 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | L1, |  |  |  |  |  |  |  |  |  |  |  |

Evaluates: MAX7037

│

## MAX7037\_915MHz EV Kit Bill of Materials (continued)

| VISHAY DALE VISHAY DALE VISHAY DRALORIC | PANASONIC VISHAY DALE |  | APEM | C&K COMPONENTS |  | SULLINS ELECTRONICS CORP. |  | MAXIM |  | 3M ELECTRONIC SOLUTIONS DIVISION | JOHNSON COMPONENTS | NIHON DEMPA KOGYO CO | TXC CORPORATION | MAXIM |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| CRCW060333K0FK CRCW060356K0FK CRCW06030000Z0EAHP | ERJ-2GE0R00X CRCW06031M80FK |  | SERIES; NK236 | KSR211GLFS |  | STC02SYAN |  | MAX7037EGL+ |  | N10214-5212PC | 142-0701-201 | NX2520SA-16MHZ-STD-CSX-1 | +/- 9HT10-32.768KEZF-T | MAX7037915MHZ |
| 0603 THICK FILM RESISTOR, 0.10W 0603 THICK FILM RESISTOR, 0.10W 0603 THICK FILM RESISTOR, 0.25W | 0402 THICK FILM RESISTOR, 0.10W | 0603 THICK FILM RESISTOR, 0.10W | SWITCH; SPDT; THROUGH HOLE; 12V; 0.5A; NK RCOIL= OHM; RINSULATION= OHM; APEM | SWITCH, SPST, 32V, 0.05A, SUBMINIATURE TACT SWITCH, RCOIL=10G OHM | TEST POINT; JUMPER; STR; TOTAL | LENGTH=0.256IN; BLACK; INSULATION=PBT CONTACT=PHOSPHOR BRONZE; COPPER PLATED TIN OVERALL |  | EVKIT PART-IC; TXRX; SUB-1GHZ; ULTRA LOW POWER; RF ISM TRANSCEIVER FOR CUSTOMER/INDUSTRIAL APPLICATION; TQFN40-EP 6X6 |  | CONNECTOR; FEMALE; THROUGH HOLE; MINI D RIBBON; RIGHT ANGLE; 14PINS | CONNECTOR; FEMALE THREADED; THROUGH HOLE; SMA; STRAIGHT THROUGH; 5PINS | CRYSTAL; SMT 2.5MMX2MM; 8PF; 16MHZ; +/-10PPM | CRYSTAL; SMT 3.2MMX1.5MM; 12.5PF; 32.768KHZ; 20PPM | PCB:MAX7037915MHZ |
| ±1% ±1% | 0%, JUMPER | 0%, JUMPER ±1% |  |  |  |  |  |  |  |  |  |  |  |  |
| 33K OHM 56K OHM | 0 OHM Do not install 0 OHM | 1.8M OHM Do not install | NK236 | KSR211GLFS | Do not install | STC02SYAN | Do not install | MAX7037EGL+ | Do not install Do not install | N10214-5212PC | 142-0701-201 | 16MHZ | 32.768KHZ | PCB |
| 2 2 | 1 4 4 | 1 1 | 24 | 2 | 1 | 6 | 1 | 1 | 1 15 | 1 | 1 | 1 | 1 | 1 168 |
| R13, R26 R14, R25 | R16 R17, R24, R29-R30 R22, R23, R31-R32 | R28 P1 | S0-S15, S17, S18, S22-S27 | S19, S21 | S20 | SH1-SH6 | U1 | U2 | VB1 X0-X11, X13-X15 | X12 | X16 | Z1 | Z2 | PCB |
| 32 33 | 34 35 36 | 37 38 | 39 | 40 | 41 | 42 | 43 | 44 | 45 46 | 47 | 48 | 49 | 50 | 51 TOTAL |

Evaluates: MAX7037

│

## MAX7037\_315MHz EV Kit Schematics (1)

<!-- image -->

│

Evaluates: MAX7037

## MAX7037\_315MHz EV Kit Schematics (2)

<!-- image -->

│

Evaluates: MAX7037

## MAX7037\_315MHz EV Kit Schematics (3)

<!-- image -->

│

## MAX7037\_434MHz EV Kit Schematics (1)

<!-- image -->

│

Evaluates: MAX7037

## MAX7037\_434MHz EV Kit Schematics (2)

<!-- image -->

## MAX7037\_434MHz EV Kit Schematics (3)

<!-- image -->

## MAX7037\_868MHz EV Kit Schematics (1)

<!-- image -->

## MAX7037\_868MHz EV Kit Schematics (2)

<!-- image -->

## MAX7037\_868MHz EV Kit Schematics (3)

<!-- image -->

│

## MAX7037\_915MHz EV Kit Schematics (1)

<!-- image -->

│

Evaluates: MAX7037

## MAX7037\_915MHz EV Kit Schematics (2)

<!-- image -->

## MAX7037\_915MHz EV Kit Schematics (3)

<!-- image -->

## MAX7037\_315MHz EV Kit PCB Layout Diagrams

<!-- image -->

MAX7037 EV Kit-Top Silkscreen

MAX7037 EV Kit-Bottom

<!-- image -->

MAX7037 EV Kit-Top

<!-- image -->

│

## MAX7037\_434MHz EV Kit PCB Layout Diagrams

<!-- image -->

MAX7037 EV Kit-Top Silkscreen

MAX7037 EV Kit-Bottom

<!-- image -->

MAX7037 EV Kit-Top

<!-- image -->

│

## MAX7037\_868MHz EV Kit PCB Layout Diagrams

<!-- image -->

MAX7037 EV Kit-Top Silkscreen

MAX7037 EV Kit-Bottom

<!-- image -->

MAX7037 EV Kit-Top

<!-- image -->

│

## MAX7037\_915MHz EV Kit PCB Layout Diagrams

<!-- image -->

MAX7037 EV Kit-Top Silkscreen

MAX7037 EV Kit-Bottom

<!-- image -->

MAX7037 EV Kit-Top

<!-- image -->

## Ordering Information

#Denotes RoHS compliant.

| PART | TYPE |
| - | - |
| MAX7037EVKIT315# | EV Kit |
| MAX7037EVKIT434# | EV Kit |
| MAX7037EVKIT868# | EV Kit |
| MAX7037EVKIT915# | EV Kit |
| Siam Kitty Board | Interface |

│

## MAX7037 Evaluation Kit

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 11/16 | Initial release | - |
| 1 | 2/17 | Updated Table 1 | 5 |
| 2 | 4/18 | Added MAX7037_315MHz, MAX7037_434MHz, MAX7037_868MHz, MAX7037_915MHz to data sheet | 1-31 |
| 3 | 7/18 | Updated Ordering Information table | 30 |

For pricing, delivery, and ordering information, please contact Maxim Direct at 1-888-629-4642, or visit Maxim Integrated's website at www.maximintegrated.com.

Maxim Integrated cannot assume responsibility for use of any circuitry other than circuitry entirely embodied in a Maxim Integrated product. No circuit patent licenses are implied. Maxim Integrated reserves the right to change the circuitry and specifications without notice at any time.

│

Evaluates: MAX7037