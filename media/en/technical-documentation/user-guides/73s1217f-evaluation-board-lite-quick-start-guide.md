<!-- lastmod 2022-11-18 -->
<!-- image -->

Simplifying System Integration™

QS\_1217F\_048

## Introduction

The 73S1217F Evaluation Board Lite is a turnkey smart card reader that can be used in conjunction with any Windows ® or Linux ® based host microprocessor-based system that has a USB port (USB host, Full Speed 2.0).

When plugged into a system with the appropriate driver loaded, the 73S1217F Evaluation Board Lite can be used as a smart card reader.  Any host application can operate the smart card reader through the PC/SC commands to read and communicate with asynchronous smart cards, following T-0 and T-1 protocols, in compliance with ISO7816-3 and EMV 4.1 standards.

## System Requirements

- A PC running Microsoft Windows XP, or a workstation running Linux, with a USB port.
- 24 megabytes of disk storage for the application and documentation.

## Package Contents

- A 73S1217F Evaluation Board Lite pre-loaded with the Teridian CCID-USB firmware.
- A CD containing the CCID drivers, Teridian host applications, reader firmware, and documentation.
- USB cable, A-B, male/male, 2 meters.

## Default Setup

The 73S1217F Evaluation Board Lite ships with a default configuration suitable for use as a turnkey Transparent Smart Card Reader using CCID over a USB connection to communicate with a host PC application.  The board's hardware and firmware are pre-configured by Teridian to work in this state and the information in this document is referenced assuming this default configuration.

Refer to the 73S1217F Evaluation Board Lite User Guide for details on alternate hardware configurations and uses.

## Demonstration Host Application

Included on the CD is a demonstration application named CCID-USB.vshost.exe located in the ' x :\ yyy \12xxF V z.zz \CCID USB Host App C#\App\Bin' directory (where x refers to the drive, yyy refers to the directory the installation .zip files was expanded to and z.zz is the latest version of the firmware release).  This is a host application that allows:

- Smart card activation and deactivation, in ISO or EMV mode.
- Smart card APDU commands to be exchanged with the smart card inserted in the board.
- Starting a test sequence in order to test and evaluate the board performance against an EMV test environment.

<!-- image -->

THIS EVALUATION SYSTEM IS ESD SENSITIVE!  ESD PRECAUTIONS SHOULD BE TAKEN WHEN HANDLING THE BOARD!

## 73S1217F Evaluation Board Lite

## QUICK START GUIDE

August 2009

## Driver and Software Installation on Windows XP

Follow these steps when installing on a PC running Windows XP:

- Extract '12xxF CCID+DFU V z.zz Release.zip' (where z.zz is the latest version of the firmware release).
- o Create an install directory. For example: 'C:\TSC\'.
- o Unzip '12xxF CCID+DFU V z.zz Release.zip' to the just created folder.  All applications and documentation needed to run the board with a Windows PC will be loaded to this folder.
- Connect the USB cable between the host system and the 73S1215F Evaluation Board Lite. The power LED (D4) should now come on.
- The host system should recognize the board and start the Add New Hardware Installation wizard. When the wizard prompts, select the Microsoft standard Windows driver:
- o Select the usbccid.inf file located in the ' x :\ yyy \12xxF CCID+DFU V z.zz Release\USB-CCID Firmware\CCID USB\CCID+DFU USB Drivers\MS Generic' subdirectory.  The uscccid.inf and usbccid.sys files must be in the same directory on the host.
- Follow the prompts until the process is completed.
- Run 'CCID-DFU\_USB\_v z.zz .exe' (located in the path x :\ yyy \12xxF CCID+DFU V z.zz Release\Host Applications\Windows App\Bin\Release Release\Host Applications\Windows App\Bin\Release) on the host system to execute the host demonstration application.

At this point the application window should appear.  For additional information regarding the use of the Teridian Host application, refer to the 73S12xxF USB-CCID Host GUI Users Guide (UG\_12xxF\_037).

<!-- image -->

## Driver and Software Installation on a Linux System

Teridian has tested this board with the Linux CCID driver v1.3.2 and PCSC-Lite v.1.4.4 (middleware) on Linux.  Refer to the 73S1215F, 73S1217F CCID USB Linux Driver Installation Guide (UG\_12xxF\_041) for details on the Linux software installation and usage.

## © 2009 Teridian Semiconductor Corporation.  All rights reserved.

Teridian Semiconductor Corporation is a registered trademark of Teridian Semiconductor Corporation. Simplifying System Integration is a trademark of Teridian Semiconductor Corporation.

Microsoft and Windows are registered trademarks of Microsoft Corporation.

Linux is a registered trademark of Linus Torvalds.

All other trademarks are the property of their respective owners.