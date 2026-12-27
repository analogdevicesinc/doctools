<!-- lastmod 2025-09-05 -->
<!-- image -->

## MAXREFDES165# Four-Channel IO-Link Master Quick Start Guide

UG6772; Rev 0; 09/18

<!-- image -->

## Abstract

TheMAXREFDES165#4-ChannelIO-Link?Master Quick Start Guide describes the steps required to quickly get the MAXREFDES165# reference design up and running by controlling it with TMG TE's IOLinkDeviceTool.

## Table of Contents

| Required Equipment. 3 |
| - |
| Overview 4 |
| Procedure 4 |
| Software License Keys |
| TMG Technologie Management Gruppe |
| Trademarks .11 |
| List of Figures |
| Figure 1. MAXREFDES165# box contents. |
| Figure 2. FTDl driver.. |
| Figure 3. Connect the Power and USB cables to MAXREFDES165# and then connect it to the PC. |
| Figure 4. TMG TE's IO-Link Device Tool software. |
| Figure 5. TMG software - IO-Link Master. |
| Figure 6. MAXREFDES27# sensor found. |
| Figure 7. MAXREFDES27# sensor listed. |
| Figure 8. MAXREFDES27# IODD.. |
| Figure 9. MAXREFDES27# process data out. |

## Required Equipment

- PC with Windows? 7 or Windows 8 or Windows 10. Verify with TMG that your version of Windows is supported before purchasing their software.
- MAXREFDES165#(Box Contents)
- MAXREFDES165#4-PortIO-LinkMaster
- TMG TE's IO-Link Device Tool (Note 1)
- FTDl? Driver (Note 1)
- AC-to-DC 24V/1A (min) output power converter
- 1 meter IO-Link cable
- USB 2.OTypeB cable

Note 1: Download files from the Design Resources tab at www.maximintegrated.com\MAXREFDES165.

Figure1.MAXREFDES165#boxcontents.

<!-- image -->

## Overview

- InstalltheTMGTE'sIO-LinkDeviceToolV5software.
- Install the FTDl Driver (in most cases, this installs automatically from the internet when connected first time). Otherwise use the installer.
- Connect the USB cable from the PC to the MAXREFDES165# board.
- Connect the AC-to-DC 24V DC-power converter.
- ·
- Load in the IODD file for your sensor or actuator.
- Press the IO-Link button to connect to a sensor or actuator.
- Read and write to sensor or actuator parameters.

## Procedure

- Download the TMG TE's IO-LinkDevice e Tool software at https://tmgte.de/en/lO-Linkcomponent/io-link-engineering-software.html
2. Install the TMG GUI IO-Link Device Tool V5.

Figure 2. FTDI driver.

<!-- image -->

- Connect the 24V Power-Supply, then connect the USB cable from the PC to the MAXREFDES165# as shown in Figure 3.

Figure 3. Connect the Power and USB cables to MAXREFDES165# and then connect it to the PC.

<!-- image -->

- Run the TMG TE's IO-Link Device Tool software as shown in Figure 4. At the top right, select Search Master. A window pops up and shows the master that is found on the PC.

<!-- image -->

Figure 4.TMGTE'sIO-LinkDeviceTool software.

<!-- image -->

Double-click the displayed master. The GUl shows the 4-port master as shown in Figure 5. Click Go Online and the four red LEDs on the MAXREFDES165# should turn on.

Figure 5. TMG software - IO-Link Master.

- Connect an IO-Link sensor. In this case, we show the MAXREFDES27# IO-Link proximity sensor (not included). The device should be found and listed. Select Takeover devices into engineering.

Note: MAXREFDES27# is the part number; this design is also known by the product name 'Maxim-Saratoga' as shown in Figure 6 to Figure 10.

Figure6.MAXREFDES27#sensorfound.

<!-- image -->

Figure7. MAXREFDES27#sensorlisted.

<!-- image -->

- Double click on the device to open and display the data from the MAXREFDES27# IODD file, as shown in Figure 8.

Figure8.MAXREFDES27#IODD.

<!-- image -->

Figure 9.MAXREFDES27#process data out.

<!-- image -->

## Software LicenseKeys

The TMG TE IO-Link master stack ships preprogrammed inside the MAXREFDES165# hardware with a perpetual license. TMG contact information is as follows:

## TMG Technologie Management Gruppe

Technologie und Engineering GmbH

Zur GieBerei 10 76227Karlsruhe Phone+4972182806 0 Fax+497218280610

## Trademarks

FTDl is a registered trademark and service mark of Future Technology Devices International Limited.

Windows is a registered trademark and registered service mark of Microsoft Corporation.

@2O18 by MaximIntegratedProducts,Inc.All rights reserved.Information in this publication concerning the devices, applications, or technology described is intended to suggest possible uses and may be superseded. MAXIM INTEGRATED PRODUCTS,INC.DOESNOTASSUMELIABILITYFORORPROVIDEAREPRESENTATIONOFACCURACYOFTHE FORINTELLECTUALPROPERTYINFRINGEMENTRELATEDINANYMANNERTOUSEOFINFORMATION,DEVICES,OR TECHNOLOGYDESCRIBEDHEREINOROTHERWISE.Theinformationcontainedwithinthisdocumenthasbeenverified according to the general principles of electrical and mechanical engineering orregistered trademarks of Maxim Integrated Products,Inc.Allotherproductorservicenamesarethepropertyoftheirrespectiveowners.