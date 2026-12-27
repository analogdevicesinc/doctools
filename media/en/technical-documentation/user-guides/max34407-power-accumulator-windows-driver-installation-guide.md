<!-- lastmod 2025-09-05 -->
<!-- image -->

## MAX34407 Power Accumulator Windows Driver Installation Guide

UG6402; Rev 1.0; 2/17

## Abstract

The MAX34407 is a current and voltage monitor specialized for determining power consumption. Maxim has developed a MAX34407 driver for systems using Windows 10 OS. This document provides the necessary steps for installing the driver. ?

## Table of Contents

| 1. | Introduction. |  |
| - | - | - |
| 1.1 | Purpose. |  |
| 1.2 | Scope. | 3 |
| 2. | Installation Manual |  |
| 2.1 | Preinstallation .. |  |
| 2.2 | Procedure.. | 4 |
| 2.3 | Driver Installation Verification | .13 |
| 3. | MAX34407 Access. | 14 |
| 3.1 | Downloading the Tool | 14 |
| 3.2 | Running PaTest.exe | 14 |
| 4. | Trademarks |  |
| Figure 1. Device Manager window.. | Figure 1. Device Manager window.. |  |
| Figure 2. Select Surface Power Meter under System devices. | Figure 2. Select Surface Power Meter under System devices. |  |
| Figure 3. Uninstall Surface Power Meter.. | Figure 3. Uninstall Surface Power Meter.. |  |
| Figure 4. Scan for hardware changes option. | Figure 4. Scan for hardware changes option. |  |
| Figure 5. Unknown device. | Figure 5. Unknown device. |  |
| Figure 6. Update Driver Software. | Figure 6. Update Driver Software. |  |
| Figure 7. Update Driver Software window. | Figure 7. Update Driver Software window. |  |
| Figure 8. Provide path for the driver software. | Figure 8. Provide path for the driver software. | 10 |
| Figure 9. Windows has successfully installed the driver software. | Figure 9. Windows has successfully installed the driver software. | 11 |
| Figure 10. Maxim Power Meter driver shows as installed under Sensors. | Figure 10. Maxim Power Meter driver shows as installed under Sensors. | 12 |
| Figure l1. Device status shows whether the device is working properly. | Figure l1. Device status shows whether the device is working properly. | 13 |
| Figure 12. Reading from the device. | Figure 12. Reading from the device. | 15 |
| Figure 13. No EMl Devices found. | Figure 13. No EMl Devices found. |  |

The MAX34407 is a current and voltage monitor that is specialized for determining power consumption. The device has a wide dynamic range to allow it to accurately measure power in systems that consume small to large amounts of power. The device automatically collects the current-sense and voltage samples. The samples are then multiplied to obtain a power value and the power values are then accumulated. Upon a command from the host, the device transfers the accumulated power samples as missing a sample and allows the host to retrieve the data not only in real time, but also at any time interval.

Maxim has developed a driver for the MAX34407 for systems running on Windows? 10 OS. This document provides the necessary steps for installing the driver.

The intended users of this document are hardware manufacturers using the MAX34407 with Windows 10 Os. This document gives a step-by-step procedure for installing the driver.

The prerequisites needed for installation are listed below:

- ·
- ·

The driver should be saved at a known location.

To install Maxim's MAX34407 device driver, the default Power Meter in the system first should be driver, is listed below. All the required operations are completed using the Device Manager window.

## Step 1: Launch the Device Manager

<!-- image -->

## Step 2: Uninstall thePowerMeter

Once the Device Manager window appears, under System devices, locate the default Power Meter as shown in Figure 2. It is possible that multiple instances of the default Power Meter are present in the system. In that case, all such instances of the default Power Meter should be uninstalled.

Figure 2. Select Surface Power Meter under System devices.

<!-- image -->

Right-click on the default Power Meter and select the Uninstall option. This action pops up a window that asks to confirm the uninstallation, as shown in Figure 3. In the pop-up window, check the Delete the driver software for this device. option and click OK, then wait for the operation to complete.

Figure 3. Uninstall SurfacePower Meter.

<!-- image -->

After the uninstallation, click the Scan for hardware changes option in the toolbar at the top of the Device Manager window. This option is indicated in Figure 4 by a black arrow. After clicking Scan for hardware changes option, the Maxim power meter device appears as Unknown device under Other devices, as shown in Figure 5.

Figure 4. Scan for hardware changes option.

<!-- image -->

Figure 5. Unknown device.

<!-- image -->

## Step3: Install Maxim's Driver

To install the driver, right-click on Unknown device and select Update Driver Software, as shown in Figure 6.

Figure6.UpdateDriverSoftware.

<!-- image -->

The Update Driver Software wizard has two options to locate the driver package: one automatically searches the computer and Internet for the installation of latest driver software and the other allows the user to manually select the driver file stored in the computer, as shown in Figure 7.



Figure7.UpdateDriverSoftwarewindow.

<!-- image -->

The Update Driver Software wizard asks you to provide the path for the driver, as shown in Figure 8. Provide the path where you had saved the driver, and click Next.

Figure 8. Provide path for the driver software.

<!-- image -->

This step installs the driver software in the system. After the installation, the Update Driver Software wizard displays the message "Windows has successfully updated your driver software," as shown in Figure9.ClickClose.

Figure 9. Windows has successfully installed the driver software.

<!-- image -->

Now, you should be able to see the Maxim Power Meter driver installed under Sensors, as shown in Figure 10.

Figure 10. MaximPower Meter driver shows as installed under Sensors.

<!-- image -->

## DriverInstallationVerification

To verify whether the device driver is installed properly, right-click on the installed Maxim Power Meter and select the Properties option. The Maxim Power Meter Properties window is displayed. Select the General tab from the properties window, and observe the e Device status. If the driver is properly installed, then "The device is working properly" message is shown as in Figure 11.

Figure 11. Device status shows whether the device is working properly.

<!-- image -->

All these steps should be repeated for all instances of the default Power Meter found.

Once the driver has been successfully installed, the user can read the values using the following tools developed by Maxim:

- ·
- ·

PaTest.exe is a command line interface and the MAX34407 Power Accumulator Application Software is a graphical user interface (GUl) that provide the user with an easy-to-use interface to access the device. This section introduces and describes the PaTest.exe tool for accessing the driver after it is installed.

The tool PaTest.exe can be downloaded from the Maxim website at:

www.maximintegrated.com

On downloading the PaTest.exe, save the executable file in a known location.

The tool Maxim Power Accumulator Application Software can be downloaded from the Maxim website at:

www.maximintegrated.com/evkitsoftware

Run Command Prompt as an Administrator.

Change the location to where the PaTest.exe is located.

Type PaTest.exe and click Enter.

When the driver and the device is installed successfully, PaTest.exe will read from the device and displays the values as shown in Figure 12.

Figure12.Reading from the device.

<!-- image -->

In the case where the device is not available, it displays No EMl Devices (O) as shown in Figure 13.

Figure13. NoEMl Devicesfound.

<!-- image -->

Windows is a registered trademark and registered service mark of Microsoft Corporation.

@2O17byMaximIntegratedProducts,Inc.All rightsreserved.Informationinthispublicationconcerningthedevices,applications,or technology described isintended tosuggestpossible uses and maybe superseded.MAXIM INTEGRATEDPRODUCTS,INC.DOES TECHNOLOGYDESCRIBEDINTHISDOCUMENT.MAXIMALSODOESNOTASSUMELIABILITYFORINTELLECTUALPROPERTY OTHERWISE.The information containedwithinthis documenthasbeenverified according to thegeneral principlesofelectrical and mechanical engineering orregisteredtrademarks of MaximIntegratedProducts,Inc.All otherproduct or service names are the propertyoftheirrespectiveowners.