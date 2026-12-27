<!-- lastmod 2022-11-18 -->
<!-- image -->

## MAX32660 Bootloader Code In-Application Programming with Python ®  User Guide

UG7159, Rev 0; 2/20

## Abstract

This user guide details how update the end-user software application in the MAX32660 through the in-application programming, plus how to compile and program the MAX32660 bootloader code into  the  MAX32660  evaluation  system  (MAX32660-EVSYS).  Details  on  the  MAX32660 bootloader can be found in the MAX32660 Bootloader User Guide .

Python is a registered trademark of the Python Software Foundation.

## Table of Contents

| Introduction | ...................................................................................................................................4 |
| - | - |
| System Requirements...................................................................................................................5 |  |
| Maxim Toolchain Installation.........................................................................................................5 |  |
| MAX32660 Bootloader Code ........................................................................................................6 |  |
| Programming the MAX32660 with the Bootloader Firmware | ....................................................6 |
| Programming the MAX32630FTHR ..........................................................................................7 |  |
| Hardware Setup | ......................................................................................................................10 |
| In-Application Programming........................................................................................................11 |  |
| Installing Python......................................................................................................................11 |  |
| In-Application Programming with Python | ................................................................................12 |
| Appendix A: Compiling the Bootloader Code with the Make Command.....................................13 |  |
| Appendix B: Converting .bin file to .msbl file...............................................................................14 |  |
| Revision History..........................................................................................................................15 |  |
| List of Figures |  |
| Figure 1. MAX32660-EVSYS evaluation system. .........................................................................6 |  |
| Figure 2. Programming the MAX32660 bootloader. .....................................................................7 |  |
| Figure 3. The MAX32630FTHR and MAX32625PICO board connection. | ....................................7 |
| Figure 4. Serial port list. ................................................................................................................8 |  |
| Figure 5. CDC device driver warning............................................................................................8 |  |
| Figure 6. Programming the MAX32630FTHR host. | ......................................................................9 |
| Figure 7. MAX32630FTHR host reset button................................................................................9 |  |
| Figure 8. MAX32630FTHR host blinking LED. | .............................................................................9 |
| Figure 9. MAX32630FTHR pin diagram......................................................................................10 |  |
| Figure 10. MAX32660-EVSYS pin diagram................................................................................10 |  |
| Figure 11. Navigating to the Command Prompt..........................................................................11 |  |
| Figure 12. Downloading firmware with the download_fw_over_host Python script. | ...................12 |
| Figure 13. Compiling bootloader code in the MinGW window. | ...................................................13 |

## List of Tables

Table 1. Pin Connection between the MAX32630FTHR and  MAX32660-EVSYS  .....................  10

## Introduction

This application note provides the instructions to program the MAX32660 bootloader code into the MAX32660 evaluation system (MAX32660-EVSYS) and to program example host code into the MAX32630FTHR development platform.

The document also gives details related to hardware setup and application programming by using the MAX32660 bootloader and example host code. Appendices give information on compiling the MAX32666 bootloader code to evaluate the open-source MAX32666 bootloader code provided by Maxim in their own environment.

Note that the screenshots may differ according to the software versions, but the steps will be same.

## System Requirements

To  compile  and  program  the  MAX32660  bootloader  code  into  the  MAX32660-EVSYS,  the minimum requirements are as follows:

- Windows ®  PC
- Windows 10, Windows 7
- OpenSSL
- Maxim  Toolchain  Software  (more  information,  including  download  and  installation instructions, is in this document)
- MAX32660-EVSYS and micro-USB cable
- MAX32630FTHR and micro-USB cable
- MAX32625PICO evaluation kit (EV kit) and micro-USB cable
- Test wires to connect the MAX32660-EVSYS and MAX32630FTHR
- User  should  download  and  copy  the max32660\_demo folder  inside  of  the  release package to your PC under the C:\maximintegrated folder.

## Maxim Toolchain Installation

To install the Maxim Toolchain to your PC, use the following steps:

1. Download the Arm ®  Cortex ®  Toolchain here .
2. After  downloading  is  complete,  double-click ARMCortexToolchain.exe and  use  the default settings and select Next until finished.
3. Select Install the Driver/Run it Anyway when Windows says that it does not recognize the driver.

4. In the folder C:\Maxim , double-click on updates.bat . If updates.bat fails, it may be necessary to open it in a text editor and call the commands manually.

Arm and Cortex are registered trademarks of Arm Limited. Windows is a registered trademark of Microsoft Corporation.

## MAX32660 Bootloader Code

The  following step-by-step instructions provide details  for  programming  the  MAX32660 bootloader code and user binary loading in the MAX32660 through the bootloader application.

## Programming the MAX32660 with the Bootloader Firmware

To program the MAX32660 bootloader code into the MAX32660-EVSYS, use the following steps:

1. Use jumper J1 to select the target VDD as 1.8V.
2. Connect the micro-USB cable to the MAX32660-EVSYS and the PC.
3. In the MinGW ® window that is created after double-clicking msys.bat in the C:\Maxim\Toolchain\msys\1.0 directory, navigate to the demo directory by typing in the following command, which uses forward slashes:
4. cd c:/maximintegrated/max32660\_demo
4. If  your  MAX32660  has  been  used  for  another  version  of  the  bootloader  or  for  other projects,  then  it  will  be  necessary  to  clear  the  flash  memory  of  the  MAX32660.  In  the MinGW window, type the following:
6. openocd -s $MAXIM\_PATH/share/openocd/scripts -f interface/cmsis-dap.cfg -f target/max32660.cfg -c "init;halt;max32xxx mass\_erase 0;exit"
5. To flash the bootloader, type the following:
8. openocd -s $MAXIM\_PATH/share/openocd/scripts -f interface/cmsis-dap.cfg -f target/max32660.cfg -c "program bootloader\_max32660\_vx.x.x.elf verify reset;exit "

Figure 1. MAX32660-EVSYS evaluation system.

<!-- image -->

Figure 2. Programming the MAX32660 bootloader.

<!-- image -->

## Programming the MAX32630FTHR

To program example host code into the MAX32630FTHR, use the following steps:

1. Connect  the  grey  10-pin  connector  to  the  MAX32630FTHR  and  the  MAX32625PICO board.
2. Connect the micro-USB cable to the MAX32625PICO and the PC.
3. Connect the micro-USB cable to the MAX32630FTHR and the PC.
4. Wait a few minutes for the Windows driver to install, then verify that it is installed correctly.
- a. In the Windows 10 search box, type Control Panel (or for Windows 7, click Control Panel on the right side of the Start Menu ). Either click Hardware and Sound , then Device Manager , or type Device Manager in the search box in the upper right.
- b. If the drivers have correctly installed, you should see one port listed as mbed Serial Port for the MAX32625PICO. Note the COM port number for the USB serial device.

Figure 3. The MAX32630FTHR and MAX32625PICO board connection.

<!-- image -->

Figure 4. Serial port list.

<!-- image -->

- c. If you see the following, then you will need to install the correct Windows driver:
- d. [Download the Arm Mbed ®  Windows serial port driver here .](http://os.mbed.com/media/downloads/drivers/mbedWinSerial_16466.exe)
- e. For Windows 10, run mbedWinSerial\_16466.exe by double-clicking it.
- f. For Windows 7,
- i. Right-click on the mbedWinSerial\_16466.exe file, and extract to a folder.
- ii. Inside that folder, edit and add the following to the mbedSerial\_x64.inf that the following italicized vid's and pid's are in the [\_Devices] section.
- iii. Right-click on the CDC device warning, Update Driver Software , Browse My Computer for  driver software, and enter the folder name from above. Wait at least 3 to 5 minutes for the driver to install.
- iv. If there is still an issue, run the mbed\_xxx.exe file.
5. In  the MinGW window,  navigate  to  the max32660\_demo directory  with  the  following command, which uses forward slashes:

Figure 5. CDC device driver warning.

<!-- image -->

```
[_Devices] %S_DeviceDesc1%=Install,USB\VID_1F00&PID_2012&MI_01 %S_DeviceDesc1%=Install,USB\VID_1F00&PID_2012&MI_01 %S_DeviceDesc1%=Install,USB\VID_1F00&PID_2012&MI_01 %S_DeviceDesc1%=Install,USB\VID_1F00&PID_2012&REV0100 %S_DeviceDesc1%=Install,USB\VID_1F00&PID_2012
```

cd c:/maximintegrated/max32660\_demo

6. In the MinGW window, type in the following:

openocd -s $MAXIM\_PATH/share/openocd/scripts -f interface/cmsis-dap.cfg -f target/max3263x.cfg -c "program max32630fthr-host-vx.x.bin verify reset exit'

Alternatively, the .bin file may be dragged and dropped into the correct DAPLINK drive.

Figure 6. Programming the MAX32630FTHR host.

<!-- image -->

7. Press the reset button on the MAX32630FTHR, as shown in Figure 7 .
8. Verify that the LED on the MAX32630FTHR is blinking, as shown in Figure 8 .

Figure 7. MAX32630FTHR host reset button.

<!-- image -->

Figure 8. MAX32630FTHR host blinking LED.

<!-- image -->

## Hardware Setup

Connect the MAX32630FTHR and MAX32660 with test wires according to Table 1 . Pin diagrams for  the  MAX32630FTHR  and  MAX32660-EVSYS  are  given  in Figure  9 and Figure  10 , respectively.

Table 1. Pin Connection between the MAX32630FTHR and MAX32660-EVSYS

| PIN FUNCTION | MAX32660-EVSYS | MAX32630FTHR |
| - | - | - |
| EBL | P0.1 | GPIO P5.4 |
| I2C0_SCL | P0.2 | P3.5 + 4.7K pullup |
| I2C0_SDA | P0.3 | P3.4 + 4.7K pullup |
| SPI_MISO | P0.4 | P5.2 |
| SPI_MOSI | P0.5 | P5.1 |
| SPI_SCK | P0.6 | P5.0 |
| SPI_SSEL | P0.7 | P5.3 |
| UART_TX | P0.8 | P3.1 |
| UART_RX | P0.9 | P3.0 |
| RST | RSTN | P5.6 |

<!-- image -->

Figure 9. MAX32630FTHR pin diagram.

Figure 10. MAX32660-EVSYS pin diagram.

<!-- image -->

## In-Application Programming

## Installing Python

To download and install Python, use the following steps:

1. Download and install Python 2.7.13 here .
2. In the Windows search box, type dos and select the Command Prompt .
3. Navigate to this directory by typing the following at the DOS prompt:
3. cd c:\maximintegrated\max32660\_demo
4. Add the Python components needed by typing the following at the DOS prompt: pip install -r requirements.txt

Figure 11. Navigating to the Command Prompt.

<!-- image -->

## In-Application Programming with Python

To flash the application to the MAX32660 by using the MAX32660 bootloader, use the following steps:

1. At  the  command prompt or in the PowerShell window, enter the following commands, replacing COMxx with the correct USB serial device COM port found in step 4b. Replace &lt;interface&gt; with the available interfaces such as uart, i2c, or spi.

python ./download\_fw\_over\_host.py -f "Hello\_World.msbl" -p "COMxx" -d 2 -c "interface"

Figure 12. Downloading firmware with the download\_fw\_over\_host Python script.

<!-- image -->

2. The application has now been flashed to the chip. For advanced usage of flasher script, refer to the Firmware\_downloader\_usage.txt file.

## Appendix A: Compiling the Bootloader Code with the Make Command

To compile the MAX32660 bootloader code with the make command, use the following steps:

1. Navigate  to  the  max32660\_bootloader\_src  directory  in  the MinGW window  with  the following command, which uses forward slashes:
2. cd c:/maximintegrated/max32660\_bootloader\_src
2. Enter  the  following  command  in  the MinGW window and wait several minutes for the command to complete:

make

3. After  successful  compiling,  the EvKit\_V1\_BL.elf bootloader  executable  will  be  in  the C:\maximintegrated\max32660\_bootloader\_src\build directory.

If you want to rebuild, then enter these commands respectively:

make clean

make

Figure 13. Compiling bootloader code in the MinGW window.

<!-- image -->

## Appendix B: Converting .bin file to .msbl file

Convert the .bin application program to an .msbl file by entering the following command in the DOS window to program by using the bootloader:

msblGenWin32.exe myapplication.bin MAX32660 8192

Be  sure  that  you  have  used  correct  linker  file  at  your  application.  A  sample  linker  file ( max32660.ld ) can be found at max32660\_bootloader\_src\example\Hello\_World .

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 2/20 | Initial release | - |

©2020  by  Maxim  Integrated  Products,  Inc.  All  rights  reserved.  Information  in  this  publication  concerning  the  devices, applications, or technology described is intended to suggest possible uses and may be superseded. MAXIM INTEGRATED PRODUCTS, INC. DOES NOT ASSUME LIABILITY FOR OR PROVIDE A REPRESENTATION OF ACCURACY OF THE INFORMATION, DEVICES, OR TECHNOLOGY DESCRIBED IN THIS DOCUMENT. MAXIM ALSO DOES NOT ASSUME LIABILITY FOR INTELLECTUAL PROPERTY INFRINGEMENT RELATED IN ANY MANNER TO USE OF INFORMATION, DEVICES, OR TECHNOLOGY DESCRIBED HEREIN OR OTHERWISE. The information contained within this document has been verified according to the general principles of electrical and mechanical engineering or registered trademarks of Maxim Integrated Products, Inc. All other product or service names are the property of their respective owners.