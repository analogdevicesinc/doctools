<!-- lastmod 2025-09-05 -->
<!-- image -->

## Scintera GUI Installation Guide User Guide

UG6347; 3.1; 05/17

## Abstract

This document provides the procedure to uninstall the old Scintera GUl and to install the new Scintera GUI.

## Table of Contents

Introduction.

Overview...

Revision History .

Installation Procedure.

With Windows XP?

With Windows? 7

Uninstallation Procedure

With Windows XP.

With Windows 7.

Scintera GUl has stopped working.

Old Firmware in the RFPAL EEPROM

Wrong fmIn or fMAx programmed into the RFPAL EEPROM.

Trademarks

11

11

This document provides the necessary procedures to install the SC1894 Software GUl (Scintera GUI).

<!-- image -->

- USB3.0 and Windows 10 are not supported.
- ！ For new installation, it is required to first install GUI 2.1.8 before GUI 2.5.8 and then AdvGUI2.5.10.
- ! When updating the GUl, it is required to uninstall all previous GUl versions and all previously installed firmware, before installing new GUl versions.

| Revisio n | Date | Description Description |
| - | - | - |
| 1.0 | September 2011 | Initial Version Initial Version |
| 2.0 | January 2012 | Update to reflect latest GUl version. Update to reflect latest GUl version. |
| 2.1 | February 2012 | Remove GUl version from instruction. Remove GUl version from instruction. |
| 2.2 | May 2013 | Add GUl startup error message mitigation. Add GUl startup error message mitigation. |
| 2.3 | July 2014 | Transfer to Maxim template and added requirements to Transfer to Maxim template and added requirements to uninstall all previous GUl versions and all previously installed firmware. |
| 2.4 | October 2014 | Addworkaround forinstallationissuewithlatest GUl on someWindow 7PC.Seesection4.1for details. |
| 3.0 | October 2016 | Initial releasetoweb. |
| 3.1 | May 2017 | Updated to clarify limitation and installation procedure. |

If this is the first time you install the SC1894 Software GUl, you need to proceed as follows:

- Make sure the USB to SPl is not connected during this procedure.
- Install SetupScinteraGUl.2.1.8.EXE file.
- Uninstall Software SetupScinteraGUl.2.1.8 (This step is required to install the right .Net).
- 4 Install the file SetupScinteraGUl.2.5.8.exe.
- Install the file SetupScinteraAdvancedGUl.2.5.10.
- 6 Connect the USB-to-SPl adapter.
- Power the SC1894 EV kit.
- If using SC-USB-SPl, then the SC-USB-SPl driver is automatically installed with the following steps.
- If using Nl-USB-8451, then first install Nl driver "Nl845x\_112\_Installer" following the instructions in Nl845x\_112\_driver\_lnstallGuide.pdf. Make sure the Nl card is connected to the ribbon cable + connector provided with the EV kit following Nl-USB-8451\_to\_RFPAL2\_Connector\_pinout\_mapping.xls.
- Then, run the SetupScinteraGUIXXX.exe.
- 8)

<!-- image -->

- Click "Next."
4. Click "Next."

<!-- image -->

<!-- image -->

- Click "Next."
- Click "Close."

<!-- image -->

- following steps.
- h instructions in Nl845x\_112\_driver\_InstallIGuide.pdf. Make sure the Nl card is i  d  t  o  o 8451\_to\_RFPAL2\_Connector\_pinout\_mapping.xls.
2. Then run the latest SetupScinteraGUlXXX.exe with the latest revision.
3. Click "Next."

<!-- image -->

<!-- image -->

- Click "Next."
- Click "Next."

<!-- image -->

<!-- image -->

Click "Yes."

<!-- image -->

- Click "Close."

- Uninstall any previously installed Scintera GUl and firmware.
- This can be done by using "Add or Remove Programs" in the "Control Panel." Select ScinteraGUl and select "Remove."
- During the uninstallation process, it is possible to delete previous log files and installed firmware versions under C:\Documents and Settings\All Users\Application Data\Scintera\ScinteraGUI\log and FWs by selecting "Yes" or to keep them by selecting "No."
- Uninstall any previously installed SC1889 or SC1894 GUl and firmware.
- This can be done by Using "Uninstall or change a program" in the "Control Panel." Select ScinteraGUI and select "Uninstall."

<!-- image -->

<!-- image -->

<!-- image -->

- During the uninstallation process, it is possible to delete previous log files and installed firmware versions under C:\ProgramData\Scintera\ScinteraGUI\Log and FWs by selecting "Yes" or to keep them by selecting "No."

<!-- image -->

Note: With Windows 7, the ProgramData directory is hidden by default. To make it visible, open "Windows Explorer" and select the C drive. Press "Alt," select tools, and then "Folder Options"to select "Show hidden files, folders,and drivers"to see it. Select"Apply"or"OK."

<!-- image -->

With a Windows 7 PC, the following error can be seen with the latest GUl executable.

<!-- image -->

It is recommended to first install GUl 2.1.8, which installs the right Microsoft .NET Framework for the latest GUl to work properly.

<!-- image -->

The above message is displayed when a firmware version is missing from the GUl. At startup, the GUI must have the SCI files loaded that correspond to the firmware in the RFPAL EEPROM. Use the Add Firmware to load any firmware file into the GUl.

<!-- image -->

Use the Frequency Range pull-down menu to select the correct frequency range.

<!-- image -->

Windows and Windows XP are registered trademarks and registered service marks of Microsoft Corporation.

2017 by Maxim Integrated Products,Inc.All rights reserved.Information in this publication concerning the devices, applications,or technologydescribed isintended tosuggestpossibleuses andmaybesuperseded.MAXlM INTEGRATED PRODUCTS,INC.DOESNOTASSUMELIABILITYFORORPROVIDEAREPRESENTATIONOFACCURACYOFTHE INFORMATION,DEVICES,ORTECHNOLOGYDESCRIBEDINTHISDOCUMENT.MAXIMALSODOESNOTASSUMELIABILITY TECHNOLOGYDESCRIBEDHEREINOROTHERWISE.Theinformationcontainedwithinthisdocumenthasbeenverified according to the general principles of electrical and mechanical engineering orregistered trademarks of Maxim Integrated Products,Inc.Allotherproductorservicenamesarethepropertyoftheirrespectiveowners.