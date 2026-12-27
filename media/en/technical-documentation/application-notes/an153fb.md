<!-- lastmod 2025-09-05 -->
<!-- image -->

## Linduino for Power System Management

Michael Jones

## INTRODUCTION

Most Power System Management designs follow a set and  forget  model.  Setup  and  debug  of  Power  System Management (PSM) devices is simple with LTpowerPlay ® and when combined with a bulk programing solution, there is no need for firmware. However , many large systems require a Board Management Controller (BMC), begging the question: 'What can firmware do for PSM?'

The foundation of PSM firmware is PMBus; the foundation of PMBus is SMBus; and the foundation of SMBus is I 2 C. Building  a  BMC  that  adds  value  with  PSM  firmware  requires some level of  knowledge  of  each  protocol,  or  a  pre-existing library that frees the programmer from the details.

The Linduino ®   libraries  handle each protocol layer , and provide an Application Programming Interface (API), that makes writing PSM firmware easy. Linduino PSM is not a replacement for a BMC, but rather a set of libraries and examples that are compatible with typical BMC firmware.

Linduino can also be used with Linear Technology Demo Circuits  as  a  learning  tool.  Many  BMC  designs  already  have an SMBus API and a quick study of how PMBus works is enough. It is quite common to see engineers copy/paste Linduino code snippets into an existing application and use them. But it is also possible to implement one of the Linduino layers  and  then  reuse  the  whole  library,  including:

- Device and Rail Discovery
-  Command API
- Fault Log Decoding
- In System Programming

This Application Note will present the Linduino libraries, Power System Management programming, setup and use of Linduino PSM with demo circuits, and PSM debugging techniques.  For  detailed  information  on  the  protocols and generic programming questions, refer to Application Note 135, Implementing Robust PMBus Software for the July 2016

<!-- image -->

LTC3880,  and  the  industry  standards  for  I 2 C/SMBus/ PMBus.

## LINDUINO PSM HARDWARE

Linduino PSM hardware consists of a Linduino (DC2026), and  a  shield  to  connect  (DC2294)  the  I 2 C  pins  of  the Linduino to an PMBus/SMBus/I 2 C Bus of a demo board or product board.

For  optimal  learning,  start  with  a  DC2026  (Linduino), DC2294  (Shield),  DC1962  (Power  Stick),  and  a  Total Phase  Beagle  (I 2 C  Sniffer).  This  allows  programming, debugging,  and  learning  of  controllers  (LTC388X)  and managers (LTC297X).

Figure  1.  Evaluation  Hardware,  shows  the  suggested evaluation hardware all connected together . To use this

Figure 1. Evaluation Hardware

<!-- image -->

L , L T , L TC, L TM, Linear Technology, the Linear logo, Linduino and L TpowerPlay are registered trademarks of Linear Technology Corporation. All other trademarks are the property of their respective owners.

an153fb

## Application Note 153

hardware, connect the Linduino and Beagle to a computer with two USB cables. If you do not have the Beagle USB connected, disconnect the Beagle ribbon cable from the DC2294 to prevent interference with PMBus traffic to/ from the DC1962.

If you are connecting to a system board, a DC2086 works for most situations.

Figure 2. System Hardware

<!-- image -->

The DC2086 will accept a connection from the DC2294, and  supports  12-pin  ribbon,  14-pin  ribbon,  and  4-pin cables.  The  DC2086  also  supports  an  external  power input for system boards that require more power than the Linduino can supply.

## LINDUINO PSM SKETCHES

Before jumping into how the PMBus libraries work, a quick walk through of a DC1962 Sketch will clarify the general use model of Linduino PSM. It will also demonstrate how easy it is to write code, even for non-programmers.

To follow along, two downloads are required: the Arduino tools,  and  the  Linduino  Sketchbook.  The  Arduino  tools  can be downloaded from www.arduino.cc, and the Linduino Sketchbook  can  be  downloaded  from  www.linear .com/ linduino.

The Arduino tools run on multiple platforms. This Application Note was built and run using Arduino 1.6.4 running on 64-bit Ubuntu 14 TLS.

Let's get started:

## Step 1: Configuration

When the Arduino software is run the first time, it will be using a default Sketchbook, not the Linduino Sketchbook downloaded from www.linear .com.

To change to the Linduino Sketchbook, use the File | Preferences selection on the menu bar as shown in Figure 3. Finding Preferences Dialog.

Figure 3. Finding Preferences Dialog

<!-- image -->

Figure 4. Preferences Dialog, shows that the Sketchbook Location is at the top of the dialog box. Using the Browse button,  navigate  to  the  L TSketchbook  that  was  downloaded

Figure 4. Preferences Dialog

<!-- image -->

an153fb from www.linear .com/linduino. It is also helpful to check ON Display line  numbers,  and  Show  verbose  output  during compilation. The latter setting scrolls compiler messages on the command line where they are easier to see.

<!-- image -->

After  setting  the  path,  all  Arduino  windows  must  be  closed, and the  Arduino  software  must  be  restarted.  When  Arduino is  restarted,  it  re-scans  the  Sketchbook  directory  and builds up the Arduino menus. If the Arduino software is not restarted, the menus will not reflect the L TSketchbook, and will instead point to the previous Sketchbook.

## Step 2: Load Your First Sketch

Load the hello\_world Sketch by imitating Figure 5. Loading hello\_world.

Figure 5. Loading hello\_world

<!-- image -->

After the Sketch is loaded, a window with the Sketch pops up, as shown in Figure 6. Sketch Window.

## Step 3: Compile and Run

Compile the Sketch by pressing the checkmark on the toolbar , as shown in Figure 7. Arduino Toolbar .

The arrow pointing right  will  compile  and  load  the  compiled Sketch into the Linduino hardware. The magnifier displays the output of the Sketch. Think of the arrow as sending the code to the display console, or compiling and sending the code to the Linduino hardware so that the display console has something to talk to.

Note: The Arduino Board type should be set to Arduino Uno, and the port should be selected. See Tools Menu.

After the Sketch is loaded, press the magnifier on the right side of the toolbar to open the console window. Set the line ending to Carriage return and baud rate to 115200 to match Figure 8. Arduino Command Window.

<!-- image -->

## Application Note 153

<!-- image -->

Figure 7. Arduino Toolbar

<!-- image -->

To interact with the sketch, put the cursor in the box at the top (left  of  the  Send  button),  type  a  number  from  the  menu, and then press the Send button or &lt;CR&gt;. The Sketch will then execute the command and then re-display the menu.

## Step 4: Explore Menu Items

Figure 9.  Sketch  Menus,  shows  what  happens  when  pressing 1 to change to the Basic Commands window, followed by pressing 1 to Read All Voltages. The measured VOUT values of all rails of the DC1962 are read and printed.

The Sketch runs until the console is closed by pressing the X in the top left corner . If the console is reopened, it will restart the Sketch.

You can now explore the other menu options, and if you are familiar with a Beagle, run some traces and examine the bus transactions.

an153fb

## Application Note 153

Figure 8. Arduino Command Window

<!-- image -->

## Step 5: Modifying of Code

The Sketch has two entry points. There is a setup() function that is called once, and a loop() function that is called forever in a loop. These are part of the Arduino coding environment. If you are an experienced C programmer , you are probably wondering where is main()? The Arduino libraries have a predefined main() that calls setup() and an infinite loop calling loop().

The menus are coded as helper functions  inside  the  Sketch, and loop() calls the main menu. Each menu is supported with a case statement, where each case handles one menu number.

OK, enough programmer-speak. Modifying the application is simply making changes to the case statements in the Sketch, using the provided API. The functions (API) in the Sketch that issue PMBus commands come from a separate library, and have simple names that sound like what you want the code to do. For example:

voltage = pmbus-&gt;readVout(0x30, false);

Figure 9. Sketch Menus

means, using the PMBus API, read the output voltage at address 0x30, without polling, and put it into a variable named voltage.

Now you should make a few changes. For example, add a menu item to read and print output power . If you're not ready yet, just read on to learn more about writing code. If your are ready, here is a hint:

```
float readPout(uint8_t address, bool polling);
```

Try this on the LTC3880 at address 0x30 on the Power Stick. To prove it works, add some resistance or a current load to Channel 0 on the Power Stick and verify it matches what the Sketch prints.

## LINDUINO PSM PMBus LIBRARY

The PMBus library resides in the L TSketchbook tree in the directory L TSketchbook/libraries/LT\_PMBUS. The library is  layered:  starting  with  TWI  (T wo  Wire  Interface),  then  I 2 C, SMBus, and finally PMBus. There is a number conversion

an153fb API  to  convert  values  from  L11/L16  (PMBus  formats) to/from floating point. Finally, there is Group Command Protocol assistance, device and rail discovery, Fault Log decoding, and even In System Programming.

<!-- image -->

Each layer is a simple C++ class, similar to how Arduino uses a class for Serial and other IO functions. If your final environment is C,  don't  worry.  Simple  means  you  can  either use the C++ class without a lot of memory overhead, or you can remove the class wrapping and use it as pure C very easily.  The  C++  wrapper  just  simplifies  the  application code and makes it easier for non-programmers.

Figure 10. LT\_PMBus Class Diagram

<!-- image -->

For programmers that just have to know what is under the hood, the SMBus classes are in a hierarchy so that application code is independent from turning PEC on and off,  and  aids  porting.  The  LT\_I2C.h,  LT\_SMBus.h, and LT\_PMBus.h, form layers of APIs. To port the Linduino PSM libraries, you can choose any one of the APIs and implement it on your platform using your own libraries. The most common port re-implements the LT\_SMBusBase class,  and  then  the  PMBus class just works, the math conversions just work, and all the other functions and examples just work.

## Using the PMBus Library

The library can be used without understanding all this class stuff; just a few imports and static variables and the Sketch is ready for action.

Normally the library is added with the Sketch menu shown in Figure 11. Include Library, but the most important includes are shown in Figure 12. Base Includes.

<!-- image -->

## Application Note 153

Figure 11. Include Library

<!-- image -->

```
#include <LT_SMBusPec.h> #include <LT_SMBusNoPec.h> #include <LT_SMBus.h> #include <LT_SMBusMath.h>
```

Figure 12. Base Includes

A Sketch has at least two static variables, one for SMBus and one for  PMBus,  as  shown  in  Figure  13.  Static  Variables. The SMBus variable is either  the  Pec  or  NoPec  version.  One nice feature of the clean layers is one can write application code as SMBus or PMBus code depending on their project needs. Writing an application with the PMBus API hides the details of the command codes and data formatting, and writing an application with the SMBus API enables access to all possible command codes and direct access to raw values.

```
static LT_SMBus *smbus = new LT_SMBusPec(); static LT_SMBus *smbus = new LT_PBusPec(smbus);
```

Figure 13. Static Variables

Once the two variables are initialized, the full SMBus API is available via smbus-&gt; and the full PMBus API is available via pmbus-&gt;. It is possible to use both APIs in the same application.

## LT\_PMBusMath

The LT\_PMBusMath class is a highly optimized number conversion library to and from L11/L16 and floating point. Floating point is not required for PMBus code, and some end user applications are written only with integers, especially if voltage and current values are known ahead of time, or if floating-point conversion is too slow on a very small microcontroller .  If  the  conversions  are  not  needed  by firmware, they can still be used by an offline application to generate integers for the application. However , it is much easier to write code when functions use floating point.

an153fb

## Application Note 153

## The LT\_I2C Library

The LT\_I2C library is different from the I 2 C class found in the LT\_PMBus library. The version in LT\_PMBus is byte order optimized for PMBus in addition to supporting large block operations. The I 2 C class in the LT\_PMBus library is also based on the Wire library, and is more portable to other Arduino boards. For example, it works on an Arduino Mega 2560.

All the non-PSM Sketches use the LT\_I2C library. It is best not to use the LT\_I2C library for PSM/PMBus devices, and there is no need to.

## WRITING A SIMPLE SKETCH

The best way to learn is to write code from scratch, and that is what this section is about. The following example will be most helpful if you perform these steps yourself one at a time, verifying the results as you go along.

This  example  Sketch  uses  a  DC1962  and  the  other  hardware mentioned in the first section. The example will accept 5 simple commands:

1. Print Voltages
2. Margin
3. On/Off
4. Bus Probe
5. Reset

## Step 1: Create a Blank Sketch

Create a new Sketch by selecting menu File|New as shown in  Figure  14.  New  Sketch.  You  will  then  see  an  empty sketch as shown in Figure 15. Empty Sketch.

Figure 14. New Sketch

<!-- image -->

Use the File|Save As… menu and select a path for the new Sketch. Be sure the  folder  name  and  Sketch  name  match  as shown in Figure 16. Save As.... The path must be under the LTSketchbook, the same path that is in  the  File|Preferences dialog, for it to show up in the Sketchbook Menu.

Figure 15. Empty Sketch

<!-- image -->

Figure 16. Save As...

<!-- image -->

## Step 2: Adding Includes

Using the menu Sketch|Include|Include Library, choose the following libraries one at a time:

- User Interface
- Linduino
-  LT\_PMBUS

Figure 17. Includes, shows how to select the LT\_PMBUS library. All libraries are in the same Include Library menu.

On the top line of the file add this include statement:

#include &lt;Arduino.h&gt;

Now, add static variables for the addresses and SMBus/ PMBus objects. Add Setup code to initialize variables and serial bus object. Save the code with File|Save. Finally, press the check button on the toolbar to compile the code.

an153fb Your code should look like Figure 18. Initialization Code.

<!-- image -->

Figure 17. Includes

<!-- image -->

```
Example #include <Arduino.h> #include <UserInterface.h> 3 #include <Linduino.h> 4 #include <LT_Wire.h> 5 #include <LT_twi.h> 6 #include <LT_SMBusPec.h> 7 #include <LTPMBusMath.h> 8 #include <LT_SMBus.h> 9 #include <LT_I2CBus.h> 10 #include <LT_SMBusGroup.h> 11 #include <LT_PMBus.h> 12 #include <LT_FaultLog.h> 13 #include <LT_SMBusNoPec.h> 1 4 #include <LT_SMBusBase.h> 15 16 #define LTC3880_I2C_ADDRESS Ox30 1 7 #define LTC2974_I2C_ADDRESS Ox32 18 #define LTC2977_I2C_ADDRESS Ox33 19 20 static uint8_t ltc3880_i2c_address; 21 static uint8_t ltc2974_i2c_address; 22 static uint8_t ltc2977_i2c_address; 23 static LT_SMBus *smbus = new LT_SMBusNoPec(); 24 static LT_PMBus *pmbus = new LT_PMBus(smbus); 25 26 void setup(){ 27 Serial.begin(115200); 28 ltc3880_i2c_address =LTC3880_I2C_ADDRESS; 29 ltc2974_i2c_address =LTC2974_I2C_ADDRESS; 30 ltc2977_i2c_address = LTC2977_I2C_ADDRESS; 31 { 32 33 void loop(){ 34 // put your main code here, to run repeatedly: 35 36
```

Figure 18. Initialization Code

<!-- image -->

## Step 3: Setup the Menu

A menu requires printing selections, and responding to user choices.

Add a print\_prompt() function to print a prompt, and call it from the setup function to print the menu prompt when the Sketch runs. The code should look like Figure 19. Prompt.

Save and compile to ensure the code is error free.

```
26 void print_prompt() 27 { 28 Serial.print(F("\n l-Print Voltages\n")); 29 Serial.print(F("2-Margin High\n")); 30 Serial.print(F("3-Margin Low\n")); 31 Serial.print(F(" 4-No Margin\n")); 32 Serial.print(F(" 5-Go Off\n")); 33 Serial.print(F("6-Go On\n")); 34 Serial.print(F("7-Probe Bus\n")); 35 Serial.print(F("8-Reset\n")); 36 Serial.print(F("\nEnter a command:")); 37 38 39 void setup(）{ 40 Serial.begin(115200); 41 ltc3880_i2c_address =LTC3880_I2C_ADDRESS; 42 ltc2974_i2c_address =LTC2974_I2C_ADDRESS; 43 ltc2977_i2c_address =LTC2977_I2C_ADDRESS; 44 print_prompt(); 45 {
```

Figure 19. Prompt

## Step 4: Add Menu Responses

When a menu option is typed into the console, the code must read it and respond.

The loop function will handle user input. First, it must check that serial bus is available. Then, it must read the input as an integer and pass it to  a  switch  statement.  Inside the switch, it must perform some function and then call the prompt function. The code for each command will be written inside each case of the switch statement, and the prompt will be called afterwards. Your code framework should look like Figure 20. User Input.

Save and compile it to make sure it has no mistakes.

## Step 5: Reading Voltages

Now  it  is  time  to  write  actual  PMBus  code  that  does something useful.

Figure 21. Read Voltages, shows code that reads all the voltages. The code is shown inside case 1. T wo variables hold voltage and page: a float for the voltage, and a uint8\_t for  the  page,  shown  on  lines  57-58.  Printing  uses  the standard Arduino Serial.print… function. The F() around

an153fb

## Application Note 153

```
Figure 20. User Input 47 voidloop(）{ 48 uint8_t user_command; 49 50 if (Serial.available()) 51 52 user_command =read_int(); 53 54 switch (user_command) 55 { 56 case l: 57 break; 58 case2: 59 break; 60 case 3: 61 break; 62 case 4: 63 break; 64 case 5: 65 break; 66 case6: 67 break; 68 case 7: 69 break; 70 case8: 71 break; 72 { 73 print_prompt();| 74 { 75 { 74 75 54 switch (user_command) 55 56 case l: 57 float voltage; 58 uint8_t page; 59 60 Serial.println(F("")); 61 for (page = 0;page < 2;page++) 62 63 pmbus->setPage(ltc3880_i2c_address, page); 64 voltage = pmbus->readvout(ltc3880_i2c_address, false); 65 Serial.print(F("LTC3880 voUT ")); 66 Serial.println(voltage,DEC); 67 68 69 for (page = 0; page < 4; page++) 70 { 71 pmbus->setPage(ltc2974_i2c_address,page); 72 voltage =pmbus->readVout(ltc2974_i2c_address,false); 73 Serial.print(F("LTC2974 voUT ")); 74 Serial.println(voltage,DEC); 75 { 76 77 for (page = 0; page < 8; page++) 78 { 79 pmbus->setPage(ltc2977_i2c_address, page); 80 voltage =pmbus->readVout(ltc2977_i2c_address,false); 81 Serial.print(F("LTC2977 voUT ")); 82 Serial.println(voltage,DEC); 83 } 84 break; 85 case 2: 86 break;
```

Figure 21. Read Voltages

the strings puts them in flash so they do not use up precious RAM. For each device, a for loop indexes through the  pages  calling  pmbus-&gt;setPage(…)  followed  by  reading voltage with pmbus-&gt;readVout(…). Then the code prints the voltages in decimal using the DEC type.

You can find all the API function declarations you used in  the  LT\_PMBus library in the PMBus.h file, or in the Doxigen documentation.

## Step 6: Margining and On/Off

The margining code is simpler than the voltage code because the operations are global, meaning all devices can respond to one command, and the page register is not required. Furthermore, there is nothing to print.

Figure 22. Margin and On/Off, shows the code. Case 4 is the No Margin menu selection. It may seem odd to use sequenceOnGlobal() to end margining. Under the hood the PMBus command used for these is the OPERATION (0x01) command.

```
85 case 2: 86 pmbus->marginHighGlobal(); 87 break; 88 case 3: 89 pmbus->marginLowGlobal(); 90 break; 91 case 4: 92 pmbus->sequenceOnGlobal(); 93 break; 94 case 5: 95 pmbus->sequenceOffGlobal(); 96 break; 97 case 6: 98 pmbus->sequenceOnGlobal(); 99 break;
```

Figure 22. Margin and On/Off

Figure 23. OPERATION Command, from the LTC3880 data sheet, shows that there is no specific command to stop margining. Margining is turned off with value 0x80, which means turn on. This is why pmbus-&gt;sequenceOnGlobal() is used to turn margining off.

## Table 4.OPERATIONCommandDetail Register When On\_Off\_Config\_Use\_PMBus Enables Opera Table4.OPERATIONCommandDetailRegisterOPERATIONDataContents WhenOn\_Off\_Config\_Use\_PMBusEnablesOperation\_Control

Figure 23. OPERATION Command

| SYMBOL SYMBOL | Action Action | Value |
| - | - | - |
| BITS | BITS |  |
|  | Turn off immediately Turnoffimmediately | 0x00 |
|  | Turn on Turnon | 0x80 |
| FUNCTION FUNCTION | Margin Low MarginLow | 0x98 |
| FUNCTION FUNCTION | MarginHiah Margin High | 0xA8 |
| FUNCTION FUNCTION | Sequenceoff | 0x40 |

## Step 7: Bus Probing and Resetting

Probing the bus is part of the SMBus API, after all, not all devices are PMBus. Figure 24. Probe and Reset, shows

an153fb that probing is a call to smbus-&gt;probe(0). The zero is the command it probes with, which is the PAGE (0x00) command. The probe will test all valid addresses and return a list of devices that are found. It will find all devices that can ACK a read command 0x00.

<!-- image -->

The reset command is less obvious. The LTC388X and LTC297X families don't reset the same way. The LTC388X devices support a MFR\_RESET (0xFD) command but the LTC297X devices  do  not.  On  a  LTC2977  for  example, command  0xFD  is  MFR\_TEMPERATURE\_MIN,  not MFR\_RESET. The proper way to reset a manager is by restoring the RAM from NVM, because after the transfer , the device resets.

However, to get all devices to reset at the same time, the Group Command Protocol is used. This groups all the operations into a single transaction where all commands are actuated by the PSM devices at the STOP .

Figure 24. Probe and Reset, case 8, shows how to setup a Group Protocol transaction. The transaction is bounded by  calls  pmbus-&gt;startGroupprotocol()  and  pmbus&gt;executeGroupProtocol().

```
100 case7: 101 uint8_t *addresses; 102 addresses = smbus->probe(o); 103 while(*addresses !=0) 104 { 105 Serial.print(F("ADDROx")); 106 Serial.println(*addresses++, HEx); 107 { 108 break; 109 case8: 11 0 pmbus->startGroupProtocol(); 111 pmbus->reset(ltc3880_i2c_address); 11 2 pmbus->restoreFromNvm(ltc2974_i2c_address); 113 pmbus->restoreFromNvm(ltc2977_i2c_address); 11 4 pmbus->executeGroupProtocol(); 115 break;
```

Figure 24. Probe and Reset

## Step 8: Testing

It is a good time to compile and run the application and make sure it all works.

If the application runs, but does not print sensible data, you might have made a mistake. You can use the debugging techniques below to debug it. Or if you are impatient, you can just double check:

- Addresses
-  Pages
- Break Statements

<!-- image -->

## DEBUGGING

There are a few of ways to debug a Linduino PSM application, or any firmware application for that matter:

- Printing
- Spy Tools
-  Debugger

This Application Note will not pursue the third option. It is typically not necessary for simple Sketches. If you want to learn more about debuggers, head to the Arduino website forums to see what tools other people use.

You have seen printing used in the examples above. You can debug by adding more print statements. However , always put strings inside the F() macro so that RAM is not used up. When printing text and numbers, separate it into two calls so the text portion is in Flash.

The  PSM  libraries  use  this  technique.  Errors,  such  as NACK and PEC Errors are printed in the command window. Therefore, adding debug printing is typically limited to the application code.

You have already seen printing with DEC. You can also use HEX and other formats. Consult the Arduino documentation for more formatting help.

The ultimate debugger for PMBus is a spy tool. A spy tool is nice because you can see the traffic on the bus, and you can send a trace to L TC Field Application Engineers along with your code when you need help.

This Application  Note  will  focus  on  data  generated  from  the Total  Phase  Data  Center  application  talking  to  a  Total  Phase Beagle. There is information on the Total Phase site to help install  the  Data  Center  Application (www.totalphase.com).

The simplest way to get started is to trace the bus using the Sketch you just created. Menu choice 3, read voltages, will be used.

Figure 25. Beagle T race, shows the data. Let's just jump in and decipher some transactions, using the index to keep track of where we are.

At index #1 (I1) and index #6 (I6), there are two write byte transactions. In SMBus, this is Write Byte Protocol. The address is 0x30, which is the LTC3880, as can be seen in the code. The first byte is the command, which is 0x00, which is the PAGE command.

an153fb

## Application Note 153

Figure 25. Beagle T race

<!-- image -->

The  LTC3880  data  sheet,  in  Table  2,  shows  the  PAGE command. This table is a quick way to decode the Beagle data. Notice the Type column says R/W Byte. This means the register is Read/Write Byte Protocol, so both directions are supported.

Figure 26. PAGE Command

<!-- image -->

Looking back at I1 and I6, the second byte is a 0x00 and 0x01. The code is setting the PAGE register to 0 and 1. Referring back to Figure 21. Read Voltages, line 63, this is where the page is being set. We should see the voltage being read right after this at I2 to I5.

We see:

Write 0x8B, Read 0x9A 0x0D

Write 0x20, Read 0x14

0x8B is a READ\_VOUT command. Table 2 in the data sheet shows it is an R Word protocol, and is in L16 format.

0x20 is a  VOUT\_MODE command. Table 2 in the data sheet shows it is an R Byte command.

The Linduino call that caused these to happen is shown in Figure 21. Read Voltages line 64.

Why does a single function call issue two transactions? To see why, we must look at the code behind the API, shown in Figure 27. Read VOUT Code.

```
vout_L16 = smbus_.readWord(address, READ_VOUT); exp = (int8_t) (smbus_.readByte(address, VOUT_MODE) & 0x1F); return math_.lin16_to_float(vout_L16, exp);
```

Figure 27. Read VOUT Code

This code shows a smbus\_.readWord(address, READ\_ VOUT)  followed  by  smbus\_.readByte(address,  VOUT\_ MODE), and 5 bits are extracted from the mode and put into variable exp. The math conversion then converts from L16 to floating point using exponent exp.

Basically, the code for reading voltage is generic code that reads the exponent used to convert L16 to floating point. LTC388X and LTC297X devices use a different exponent. This is why there are two transactions.

Note: Code can be written with a prior knowledge of the exponent and it will run a little faster. However, generic code will have fewer bugs and is easier on the application writer.  This  is  a  trade-off  you  have  make when writing your own code.

Before  concluding,  let's  look  at  one  more  interesting transaction: the reset.

Look at Figure 28. Reset T race, and notice there are three write transactions. In the S/P column, there are two S's and one SP . This means I1 is a Start, I2 is a Repeated Start, and I3 is a Repeated Start followed by a Stop. In addition, the addresses are different for  each:  0x30,  0x32,  and  0x33.

Figure 28. Reset T race

<!-- image -->

an153fb This is Group Command Protocol. All commands will be processed at the end of I3, the STOP . This correlates to code shown in Figure 24. Probe and Reset lines 110-114.

<!-- image -->

If you spend some time on your own decoding a Beagle trace, you will gain a fuller understanding of the PMBus commands of PSM devices. On the other hand, if your goal is to make code work, the PSM libraries are perfectly happy to do the heavy lifting for you.

## ADVANCED DEBUGGING WITH LTpowerPlay

Back in the introduction, it said that most systems are set and forget, and some systems have a BMC. The truth is systems with a BMC are a combination of set and forget and firmware. Why burden a BMC with complete setup responsibilities?  It  is  far  easier  to  program  a  base  setup  into PSM devices, and then use the BMC firmware for added value functions only. This also results in a more reliable system, because most firmware reads telemetry, margins, and makes slight voltage changes and there is no need to have it control critical functions such as sequencing or PWM frequencies which are always static.

Because LTpowerPlay is the universal tool for designing, debugging,  and  bringing  up  PSM  systems,  debugging firmware must contend with another PMBus master on the physical clock and data lines.

Before getting into the practical implications of two masters, it is best to review what happens when a PMBus has two masters. PMBus is based on SMBus, which includes multi-mastering.

The clock and data lines are open drain. This means any device, master or slave, can pull down a line, but cannot pull it up. There is a rule that says when a master does not pull down the data line, and it detects the data line is low, it assumes there is another master pulling the data line low, and aborts its transaction, allowing the other master to continue its transaction.

This technique is sometimes called bit dominance arbitration, which is a fancy way of saying the master asserting a zero in the data always wins.

The Linduino and LTpowerPlay (DC1613) support multimaster, and you might believe all is well with the world. However, there is one more critical consideration.

<!-- image -->

PMBus defines a PAGE command (0x00), which is like an address into data. Pages are like channels. For example, a LTC2977 can manage 8 power supplies: it has 8 channels, each addressed by the PAGE register/command.

Practically, this means to read some value like voltage, it  requires two transactions: one for PAGE and one for READ\_VOUT. If two masters are trying to read telemetry from the same slave a the same time, and if one master inserts a page command in between the page command and telemetry command of another master , it will read the wrong page.

When LTpowerPlay is up and running, the primary thing it does is read telemetry, which keeps its status display up to date so you can see plots of outputs, faults, and other important  information.  Guess  what  firmware  typically does? It reads telemetry!

Even worse, suppose firmware performed a VID (Voltage Identification) function at boot time. What if the firmware wrote a voltage value to the wrong page because L TpowerPlay modified the PAGE register? The system might fault off, or even worse damage something. (Fortunately, the VOUT\_MAX register typically prevents system damage)

The basic problem of the PAGE command is inherent in the PMBus specification. It is not unique to L TC's Power System Management devices, and one must deal with it.

There are two basic ways to allow LTpowerPlay and firmware to cohabitate and avoid the PAGE problem. The first is simply, not to let the two masters talk at the same time. The second is to use the PAGE PLUS protocol and other tricks on one or the other master .

Let's get PAGE PLUS out of the way, since it is not often used. PAGE PLUS allows an atomic transaction that includes the PAGE and the COMMAND in one transaction. Because not all devices support it, it is typically only used in special cases, so this note will not focus on PAGE PLUS and other esoteric tricks. If you have no other way to solve the problem either read the LTC PSM data sheets, or call your local Field Application Engineer for help.

More common is to prevent LTpowerPlay and firmware from  talking  to  slaves  at  the  same  time.  L TpowerPlay has a very simple way to control its behavior . Figure 29. LTpowerPlay Start/Stop shows the Telemetry Plot, which has a red square button on its toolbar .

an153fb

## Application Note 153

Figure 29. LTpowerPlay Start/Stop

<!-- image -->

When this button is pressed, it stops all telemetry and all L TpowerPlay activity on the bus. It then changes to a green arrow as shown in Figure 30. L TpowerPlay Stopped.

Figure 30. LTpowerPlay Stopped

<!-- image -->

Unfortunately, firmware does not always have a built-in mechanism to silence the bus. LTC simply recommends designing new firmware with a built-in silencing mechanism, or  providing  a  hardware  bus  switch/MUX  or  jumpers.

Once  there  is  a  way  to  silence  either  bus  master ,  L TpowerPlay or firmware, debugging is simply a matter of alternating between tools as necessary.

In summary, there are two choices:

1. Only allowing one master at a time to talk on the bus
2. Work  through  the  details  of  PAGE  PLUS  and  other advanced techniques with the help of L TC Field Applications Engineers

For a new design, option one is always the best choice.

## SUMMARY

Writing code for PSM devices is made simple with the Linduino PSM Sketchbook, and a Linduino board plus optional DC2294 Shield. The library has a simple API for SMBus as well as PMBus. LTpowerPlay can be still be used for debug, and a Total Phase Beagle or other Spy Tool can be attached to observe traffic on the bus.

Whether you want code to port or just want to learn how PMBus works, Linduino is a great way to get started. Once you have accelerated your learning curve, and understand the basics of PSM programming, you can up your game and use other tools with confidence.

Now that you have completed this Application Note, you may want to look at some other Sketches that come with the LTSketchbook. T ry out some more advance Sketches like Fault Log Decoding or In System/Flight Update.

<!-- image -->