<!-- lastmod 2022-12-13 -->
<!-- image -->

<!-- image -->

## MAXREFDES143# Quick Start Guide

UG6296; Rev 0; 6/16

DeepCover ® Embedded Security in IoT: Authenticated Sensing and Notification

## Abstract

This Quick Start Guide provides information about preparing and running the MAXREFDES143# example application. The MAXREFDES143# subsystem reference design secures industrial IoT systems with hardware security provided by a DS2465 SHA-256 coprocessor and DS28E15 SHA-256 authenticator.

## Table of Contents

| Equipment .....................................................................................................................................................2 |
| - |
| Required ....................................................................................................................................................2 |
| Optional ....................................................................................................................................................2 |
| Configure WebServer (Optional) ...............................................................................................................3 |
| Configure Firmware ......................................................................................................................................4 |
| Load Firmware ..............................................................................................................................................6 |
| Run the Demo ...............................................................................................................................................8 |
| Setup .........................................................................................................................................................8 |
| Normal Operation ..................................................................................................................................11 |
| Sensor Node Not Authentic ...................................................................................................................12 |
| Hardware Error .......................................................................................................................................12 |
| Viewing the Web Server Log .................................................................................................................13 |
| Trademarks .................................................................................................................................................14 |

## Equipment

The example web application for this design is open source and can be run on any PHP-enabled web server. It is possible to create either a private instance of the web application with a personal server or utilize a shared instance provided by Maxim. A PHP-enabled web server and complete web server setup are only necessary to create a private instance of the web application. Maxim makes no guarantees regarding reliability, availability, or data security when utilizing the shared web application instance.

## Required

## Optional

MAXREFDES143# kit including shield, protected sensor node module, and ESP8266 module

MAX32600MBED# base board Internet-connected computer with USB to load firmware

PHP-enabled web server

## Configure Web Server (Optional)

The example web application uses PHP for server-side processing. PHP must be installed and configured to operate with a web server such as Apache. If you are new to web development and running Microsoft Windows ® , consider using the tools developed by the open-source WampServer project. Visit the PHP Manual for more information about requirements for your system.

1. Download the latest web application source package from the MAXREFDES143# page on the Maxim website under the Design Resources tab.
2. Extract the package to the root of the web server hosting directory and set permissions as necessary.
3. Take note of the address and port for the web server. The user page should now be visible from the web browser (Figure 1).

Figure 1. User page.

<!-- image -->

## Configure Firmware

1. Load the mbed ® repository page for the DeepCover ® Embedded Security in IoT firmware program in a web browser.
2. Import latest revision of program into the online compiler by clicking on the Import this program button in the mbed repository page (Figure 2). A free mbed account is required to access the online compiler.
3. Open the source file WebServerInterface.cpp in the imported copy of DeepCoverEmbedded-Security-in-IoT (Figure 3).

Figure 2. 'Import this program' button.

<!-- image -->

Figure 3. Web Server Interface source file.

<!-- image -->

4. Edit the Wi-Fi ® SSID and password fields in WebServerInterface.cpp with the values for a personal network (Figure 4). Note that the ESP8266 Wi-Fi module supports WPA2-PSK and WPA-PSK authenticated networks.
5. Populate the fields for the server address and port in WebServerInterface.cpp with the web server values. If using the shared instance provided by Maxim, these fields are already correctly populated. Go to this address in a web browser to access the web application user interface (Figure 5).

Figure 4. Editing the Wi-Fi SSID and password fields for personal web servers.

<!-- image -->

Figure 5. Editing the server address and port fields.

<!-- image -->

## Load Firmware

1. Add the MAX32600MBED platform to your compiler by clicking the Add to your mbed Compiler button at the top right side of the MAX32600MBED platform page (Figure 6).
2. Return to the online compiler page, and select the MAX32600MBED as the compiler target by using the following steps (Figure 7).

Figure 6. 'Add to your mbed Complier' button.

<!-- image -->

Figure 7. Selecting the MAX32600MBED as the compiler target.

<!-- image -->

3. Compile the firmware (Figure 8). A window prompts the user to download DeepCoverEmbedded-Security-in-IoT.bin, the compiled binary firmware.
4. Connect the MAX32600MBED to the computer through the HDK USB port for programming (Figure 9).
5. The MAX32600MBED acts as a USB storage drive when connected to the computer. Drag the DeepCover-Embedded-Security-in-IoT.bin binary to the MBED USB storage drive to program the MAX32600MBED.

Figure 8. Compiling the firmware.

<!-- image -->

Figure 9. Connecting the MAX32600MBED to the computer through the HDK USB port.

<!-- image -->

## Run the Demo

During the demo, the mbed shield is referred to as the Controller, and the Protected Sensor Node module is referred to as the Sensor Node.

## Setup

1. Insert the ESP8266 module into its socket as shown (Figure 10).
2. Insert the downward facing pins on the MAXREFDES143# assembly into the MAX32600MBED# as shown (Figure 11).

Figure 10. Inserting the ESP8266 module.

<!-- image -->

Figure 11. Inserting pins on the MAXREFDES143# assembly into the MAX32600MBED#.

<!-- image -->

3. Power the MAX32600MBED through the DEV USB port. The ESP8266 immediately begins connecting to the specified Wi-Fi network (Figure 12).
4. After a successful network connection is established, the display shows the unique ID for the Controller (Figure 13). This is used for session tracking on the Web Server. Write down this session ID for later, and then press the Provision button to continue.

Figure 12. Connecting to the Wi-Fi network.

<!-- image -->

Figure 13. Display for Controller ID.

<!-- image -->

5. Insert the Sensor Node (1), and then press the Provision button (2) to continue (Figure 14). A prompt appears if the Sensor Node has never been provisioned. Press the Provision button to perform the procedure and continue. The Controller enters Normal Operation mode if the Sensor Node was just provisioned or is an existing authentic node. The Controller enters Sensor Node Not Authentic mode if the Sensor Node is an existing non-authentic node.

1

Figure 14. Inserting the Sensor Node.

<!-- image -->

6. A prompt displays if the Sensor Node has never been provisioned. Press the Provision button to perform the procedure and continue (Figure 15).

Figure 15. Sensor Node needs Provision button.

<!-- image -->

## Normal Operation

In this mode, the Controller continuously authenticates and takes temperature and filter life measurements from the Sensor Node that represent a consumable water filter within an industrial environment. The latest measurements are shown on the display (Figure 16).

The current measurements are sent to the Web Server regularly at approximately 10 second intervals. This interval is configurable by editing file 'main.cpp'.

```
67 Btatic const unsigned int wehPostIntervalMs 10000: 68 Btatic const unsigned int webPostRetryIntervalMs = 1000; 69 static const uint8 七 maxConsecutiveWebPostErrors 3：
```

The first filter life measurement is considered to be the full-scale measurement for the remainder of the demo.

The current filter life is the lowest filter life ever observed by the Sensor Node.

A Filter Alarm is registered if the filter life drops to 20%, and a Temperature Alarm is registered if the temperature rises to +26°C. These levels are configurable by editing the SensorData structure in the common.hpp file.

```
42 Btruct SensorData 43 44 static const intet tempAlarmLevel 1=26; 45 static const uintet filterLifeAlarmLevel = 20;
```

Press the Provision button to return the Sensor Node to repeat the provisioning procedure. This returns the filter life to 100%.

The Sensor Node can also be provisioned with an invalid secret. This causes the Sensor Node to not be recognized as authentic by the Controller, and it will transition to the Sensor Node Not Authentic mode. To provision with an invalid secret:

1. Press and hold the Provision button.
2. Press and hold the Invalidate button.
3. Release the Provision button.
4. Release the Invalidate button.

Press the Invalidate button to enter Normal Operation with an Invalid Controller. The LEDs blink once. This mode causes the Controller to use an invalid secret to hash the data sent to the Web Server. This causes the Controller to not be recognized as authentic by the Web Server. Pressing the Invalidate button again returns the system back to Normal Operation using a valid secret. The LEDs blink twice.

Figure 16. Normal Operation.

<!-- image -->

## Sensor Node Not Authentic

The Controller posts to the Web Server once to indicate that an invalid Sensor Node is detected. After a delay, the demo returns to Step 5 of the Run the Demo section, Setup subsection, and Sensor Node detection repeats.

Pressing the Provision button during the delay causes the Sensor Node to be provisioned in the same way as during Normal Operation. The demo then returns to Normal Operation.

## Hardware Error

A Controller Hardware Error indicates that a fault occurred with the shield hardware. This error is not recoverable and the MAX32600MBED must be reset.

A Sensor Board Hardware Error indicates that a fault occurred with the Protected Sensor Node module hardware. This error is not recoverable and the MAX32600MBED must be reset.

## Viewing the Web Server Log

A web-based user interface to the data posted by all shields is included with the demo.

Once a Controller has posted data to the website, it has an individual log created for it on the Web Server. This can be accessed by entering the session ID displayed at the beginning of the demo in the corresponding field of the user interface. (Figure 17)

The Clear Log button can be used to delete all previous log entries on the web server for the currently selected session ID. This change will clear the 'Sensor Log' area of the user interface for anyone viewing that session ID.

Figure 17. Viewing the Web Server log.

<!-- image -->

## Trademarks

DeepCover is a registered trademark of Maxim Integrated Products, Inc. mbed is a registered trademark of ARM Limited. Windows is a registered trademark and registered service mark of Microsoft Corporation.

Wi-Fi is a registered certification mark of Wi-Fi Alliance Corporation.