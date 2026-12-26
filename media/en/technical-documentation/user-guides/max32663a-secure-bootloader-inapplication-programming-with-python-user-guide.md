<!-- lastmod 2022-11-18 -->
<!-- image -->

## MAX32663 Secure Bootloader In-Application Programming with Python® User Guide

## Abstract

This  guide  describes  how  to  securely  update  application  firmware  via  the  MAX32663  Secure Bootloader and a Python host. The protocol details for the MAX32663 Secure Bootloader can be found in the MAX32663 Secure Bootloader User's Guide.

## Table of Contents

Introduction ...................................................................................................................................  3

MAX32630FTHR  ...........................................................................................................................  3

MAX32630FTHR I2C Pin Connections .....................................................................................  4

Host Software ...............................................................................................................................  4

Installing the OpenSSL Library  ..................................................................................................  6

Installing Python ......................................................................................................................  10

In-Application Programming with Python ................................................................................  11

Revision History ..........................................................................................................................  13

## Introduction

The MAX32663 Secure Bootloader provides an I 2 C interface that facilitates the  transfer  of  a keyed  and  encrypted  firmware  image  from  an  I 2 C  host  to  the  internal  flash.  This  document describes one method of using this interface to securely program a firmware image using the MAX32630FTHR and Python-based software running on a Windows PC Host.

WindowsPC

## MAX32630FTHR

MAX32663

<!-- image -->

## MAX32630FTHR

The I 2 C bootloader interface on the MAX32663 can be mastered by any host I 2 C-capable micro and  user  firmware.  The  bootloader  protocol  is  detailed  in  the  MAX32663  Secure  Bootloader User's Guide. However, for development and production, it is desirable that the preprogrammed MAX32630FTHR is included in the MAX30003WING2# evaluation kit.

The MAX32630FTHR contained in the MAX30003WING2# evaluation kit is used to program the MAX32663 on the kit's main PCB. The MAX32630FTHR can be removed from the main PCB and wired directly to the user's product. Note that the MAX32630FTHR is referenced to VDD = 3.3V. Targets referenced differently require voltage translation.

## MAX32630FTHR I2C Pin Connections

The MAX32630FTHR is connected to the target system as follows:

<!-- image -->

| MAX32630FTHR PIN | SIGNAL NAME | MAX32663 PIN |
| - | - | - |
| J3.11 | SCL | 2 4 |
| J3.12 | SDA | 2 3 |
| J2.16 | GND | 7 and 10 |

The target system must supply the power and not the MAX32630FTHR.

## Host Software

The host software uses Python. Several software prerequisites are required to run the Python script on Windows

Use the following steps to download and install Microsoft Visual C++ Runtime:

1. Visit the download link here. Click Download .

<!-- image -->

2. Select vcredist\_x86.exe. Select Next .
3. Download and run the setup file.
4. Read and click to agree to the terms. Select Install .

<!-- image -->

<!-- image -->

<!-- image -->

5. Close the installation application.

<!-- image -->

## Installing the OpenSSL Library

Use the following steps to download and install the OpenSSL Library:

1. Visit the OpenSSL downloads page here .
2. Select Win32 OpenSSL v1.1.10L Light .

<!-- image -->

3. Download and run the installer.
4. Read and click to agree to the terms. Select Next .
5. Leave the destination location default. Click Next .

<!-- image -->

<!-- image -->

6. Leave The Windows system directory . Click Next .
7. Click Install .

<!-- image -->

<!-- image -->

8. Click Finish when the installation is complete.

<!-- image -->

## Installing Python

Use the following steps to download and install Python:

1. Download and install Python 2.7.13 here .
2. Install pip and  add python to  the  path during installation.
3. Type DOS in the Windows search box and select the Command Prompt.
4. Add the Python components by typing the following in the DOS prompt:

<!-- image -->

<!-- image -->

- a. pip install PySerial&gt;=2.7
- b. pip install colorama&gt;=0.3.3
- c. pip install enum34&gt;=1.1.6

## In-Application Programming with Python

The bootloader requires a specific firmware image, which is provided and signed by the algorithm vendor. The signed firmware images have an msbl file extension. The msbl file is found along with  other  supporting  software,  including  the  download\_fw\_over\_host.py python script, on the MAX32663 product page on the Design Resources tab.

Use the following steps to flash the application to the MAX32663:

Enter the following commands in the command prompt or in the PowerShell window, replacing COMxx with the COM port of the connected MAX32630FTHR. Replace FIRMWARE with the name of the encrypted firmware file provided by the algorithm vendor.

python ./download\_fw\_over\_host.py -f "FIRMWARE.msbl" -p "COMxx" -d 2

The COM port of the MAX32630FTHR is found by examining the Ports (COM &amp; LPT) while hot plugging the MAX32630FTHR's USB connection to the host Windows PC. For example,  the USB Serial  Device  (COM4) in  the  following  image  disappears  when  the  MAX32630FTHR  is disconnected from the PC and reappears when it is reconnected. The COM port number, four in this case, is likely to be different on each machine.

<!-- image -->

<!-- image -->

## Trademarks List

Microsoft is a registered trademark and registered service mark of Microsoft Corporation.

Windows is a registered trademark and registered service mark of Microsoft Corporation.

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 10/20 | Initial release | - |

©2020  by  Maxim  Integrated  Products,  Inc.  All  rights  reserved.  Information  in  this  publication  concerning  the  devices, applications, or technology described is intended to suggest possible uses and may be superseded. MAXIM INTEGRATED PRODUCTS, INC. DOES NOT ASSUME LIABILITY FOR OR PROVIDE A REPRESENTATION OF ACCURACY OF THE INFORMATION, DEVICES, OR TECHNOLOGY DESCRIBED IN THIS DOCUMENT. MAXIM ALSO DOES NOT ASSUME LIABILITY FOR INTELLECTUAL PROPERTY INFRINGEMENT RELATED IN ANY MANNER TO USE OF INFORMATION, DEVICES, OR TECHNOLOGY DESCRIBED HEREIN OR OTHERWISE. The information contained within this document has been verified according to the general principles of electrical and mechanical engineering or registered trademarks of Maxim Integrated Products, Inc. All other product or service names are the property of their respective owners.