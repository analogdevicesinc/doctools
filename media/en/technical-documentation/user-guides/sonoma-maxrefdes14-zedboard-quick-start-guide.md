<!-- lastmod 2025-09-05 -->
<!-- image -->

## Sonoma (MAXREFDES14#) ZedBoard Quick Start Guide

Rev 0; 9/13

<!-- image -->

Maxim Integrated cannot assume responsibility for use of any circuitry other than circuitry entirely embodied in a Maxim Integrated product. No circuit patent licenses are implied. Maxim Integrated reserves the right to change the circuitry and specifications without notice at any time.

## Table of Contents

| 1. | Required Equipment.................................................................................................3 |
| - | - |
| 2. | Overview...................................................................................................................3 |
| 3. | Included Files ...........................................................................................................5 |
| 4. | Procedure.................................................................................................................6 |
| 5. | Code Documentation..............................................................................................19 |
| 6. | Appendix A: Project Structure and Key Filenames .................................................20 |
| 7. | Trademarks ............................................................................................................20 |
| 8. | Revision History......................................................................................................21 |

## 1.  Required Equipment

- PC with Windows® OS with Xilinx® ISE®/SDK version 14.2 or later and two USB ports (Refer to Xilinx AR# 51895 if you installed ISE WebPack TM design software on your PC.)
- 120V AC power source or wall outlet
- AC load
- License for Xilinx EDK/SDK version 14.2 or later (Free WebPack license is OK)
- Sonoma (MAXREFDES14#) board
- ZedBoard TM development kit

## 2.  Overview

Below is a high-level overview of the steps required to quickly get the Sonoma design running by downloading and running the FPGA project. Detailed instructions for each step are provided in the following pages. The Sonoma (MAXREFDES14#) subsystem reference design will be referred to as Sonoma throughout this document.

- 1)  Connect the Sonoma board to the JA1 port of a ZedBoard as shown in Figure 1. Ensure the connector is aligned as shown in Figure 2.
- 2)  Connect the power supply and the load to the Sonoma board.
- 3)  Download the latest RD14V01\_00.ZIP file located at the Sonoma page.
- 4)  Extract the RD14V01\_00.ZIP file to a directory on your PC.
- 5)  Open the Xilinx SDK.
- 6)  Download the bitstream (.BIT) file to the board. This bitstream contains the FPGA hardware design and software bootloader.
- 7)  Use Xilinx SDK to download and run the executable file (.ELF) on one of the two ARM ®  Cortex TM -A9 processors.

Figure 1. Sonoma Board Connected to ZedBoard Development Kit

<!-- image -->

Figure 2. Pmod™ Connector Alignment

<!-- image -->

## 3.  Included Files

The  top  level  of  the  hardware  design  is  a  Xilinx  PlanAhead  Project  (.prr)  for  Xilinx PlanAhead  version  14.2.  The  Verilog-based  arm\_system\_stub.v  module  provides FPGA/board  net  connectivity,  and  instantiates  the  wrapper  that  carries  the  Zynq® Processing System. This is supplied as a Xilinx software development kit (SDK) project that includes a demonstration software application to evaluate the Sonoma subsystem reference design. The lower level c-code driver routines are portable to the user's own software project.

Figure 3. Block Diagram of FPGA Hardware Design

<!-- image -->

## 4.  Procedure

1.  Connect the Sonoma board to the JA1 port of a ZedBoard as shown in Figure 1.
2.  Connect J14 and J17 connectors of the ZedBoard to the computer with MicroUSB cables.
3.  Connect the AC power supply and the load to the Sonoma board as shown in Figure 4.
4.  Power up the ZedBoard by sliding the SW8 switch on the ZedBoard to the ON position.
5.  Download the latest RD14V01\_00.ZIP file at www.maximintegrated.com/sonoma . All files available for download are available at the bottom of the page.
6.  Extract  the RD14V01\_00.ZIP file  to  a  directory  on  your  PC.  The  location  is arbitrary  but  the  maximum  path  length  limitation  in  Windows  (260  characters) should not be exceeded.

In addition, the Xilinx tools require the path to not contain any spaces.

## C:\Do Not Use Spaces In The Path\RD14V01\_00.ZIP (This path has spaces.)

For the purposes of this document, it will be C:\designs\maxim\RD14V01\_00\ . See Appendix A: Project Structure and Key Filenames in this document for the project structure and key filenames.

Figure 4. Sonoma Power and Load Connections

<!-- image -->

7.  Open  the Xilinx  Software  Development  Kit  (SDK) from  the  Windows Start menu.
8.  SDK  will  prompt  for  a  workspace  directory,  which  is  the  location  where  the software project is located. For this example, it is:

<!-- image -->

C:\designs\maxim\RD14V01\_00\RD14\_ZED\_V01\_00\Design\_Files\top.sdk\SDK\ SDK\_Export

Click OK and  SDK  will  open.  The  Xilinx  SDK  is  based  on  an  Eclipse™-based IDE, so it will be a familiar flow for many software developers.

<!-- image -->

9.  Review the SDK IDE. The Project  Explorer in  the  upper  left  tab  should  have three  components  as  shown  in  the  image  below.  If  all  three  subfolders  are present, you can skip the next step.

<!-- image -->

10.  If  the Project  Explorer does  not  contain  these  three  subfolders,  launch  the File  |  Import menu,  expand  the General folder,  and  select Existing  Projects into Workspace . Click Next . Set the root directory to:

## C:\designs\maxim\RD14V01\_00\RD14\_ZED\_V01\_00\Design\_Files\top.sdk\SDK\SD K\_Export

and  the  missing  projects  should  appear  in  SDK Project  Explorer with  their checkboxes checked.

Click Finish to import the projects.

<!-- image -->

11.  To download the bitstream (.BIT) file to the board, click on the Program FPGA icon (which looks like a green chain of devices).

<!-- image -->

The Program FPGA dialog box appears. From here, an FPGA bitstream (.BIT) file is selected. Be sure to select the .BIT file by using the paths below.

## Bitstream:

C:\designs\maxim\RD14V01\_00\RD14\_ZED\_V01\_00\Design\_Files\top.sdk\S DK\SDK\_Export\arm\_system\_hw\_platform

## Press Program .

<!-- image -->

It takes approximately 10 seconds to download the FPGA, then a message box indicating FPGA configuration complete appears.

12.  Set up the terminal program to run on the PC using the following steps. Before loading the executable firmware file on the FPGA, the terminal program on the PC should be running. The example firmware running on the FPGA communicates with the PC via a USB port set up to emulate a serial port (UART). To  establish  this  communication  link,  the  PC  must  be  configured  with  the appropriate Windows drivers. A suitable terminal program such as Tera Term or HyperTerminal should be invoked.

The ZedBoard utilizes the Cypress USB-UART bridge IC. If the Windows cannot automatically install the driver for the Cypress USB-UART bridge IC, the driver is available  for  download  from  (www.cypress.com/?rID=63794).  The  driver  is WHQL certified for the default Cypress VID / PID of 0x04B4 / 0x0008.

Once  installed,  Windows  will  assign  a  previously  unused  COM  port.  Use  the Windows Control Panel | System | Device Manager to determine the COM port number. (It will be named Cypress Serial .) Make a note of which COM port this is. That information is needed in the next step.

Next,  a  terminal  emulation  program  needs  to  be  installed  and  launched.  For Windows  XP®  and  earlier  systems,  the  HyperTerminal  program  is  the  usual choice. However, since HyperTerminal was eliminated from Windows 7, it may be necessary to locate an alternative. Several are available; one good choice is called Tera Term (http://ttssh2.sourceforge.jp/). Whatever terminal program you choose, the communication should be set up by opening the COM port number previously described above and the port configured as:

bits per second: 460,800 ;

data bits: 8 ;

parity: none ;

stop bits: 1 ;

flow control: none .

Note: If the terminal program does not connect correctly at the baud rate above, please drop the baud rate to 115.2kbps.

13.  Use the Xilinx SDK to download and run the executable ELF (.ELF) file on the ARM Cortex-A9 processor using the following steps.

Right-click  the  mouse  while  the MAXREFDES14 C project  is  selected,  choose the Run As menu, and then Run Configurations… menu as shown below.

<!-- image -->

Next, double-click the mouse on the Xilinx C/C++ ELF menu.

<!-- image -->

Next, press the Search Project button.

<!-- image -->

Double-click on the MAXREFDES14.elf binary.

<!-- image -->

Verify the application is selected on the Main tab.

<!-- image -->

On the Device Initialization tab, click Browse… button to select the right initialization TCL file and press the Run button.

<!-- image -->

Once the Debug/MAXREFDES14 configuration is set up once, you just need to press the Run button if you ever want to run the program again.

<!-- image -->

At  this  point,  the  application  is  running  on  the  Cortex-A9  and  the  terminal  program should show the menu below. Make the desired selections by pressing the appropriate keys on the keyboard. For example, to select Register Read command, press 0 .

<!-- image -->

## 5.  Code Documentation

Code documentation can be found at:

C:\...\RD14V01\_00\RD14\_ZED\_V01\_00\Code\_Documentation\

<!-- image -->

To view the code documentation in HTML  format with a browser, open the MainPage.html file.

To  view  the  code  documentation  in  .PDF  format  with  a  PDF  reader,  open  the MAXREFDES14\_Code\_Documentation.pdf file.

## 6.  Appendix A: Project Structure and Key Filenames

<!-- image -->

## 7.  Trademarks

ARM is a registered trademark of ARM Ltd.

Cortex is a trademark of ARM Ltd.

Eclipse is a trademark of Eclipse Foundation, Inc.

Pmod is a trademark of Digilent Inc.

Windows is a registered trademark and registered service mark and Windows XP is a registered trademark of Microsoft Corporation.

Xilinx is a registered trademark and registered service mark of Xilinx, Inc.

ZedBoard is a trademark of Avnet, Inc.

Zynq is a registered trademark of Xilinx, Inc.

## 8.  Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 9/13 | Initial release | - |