<!-- lastmod 2022-11-18 -->
<!-- image -->

## RTC Device Driver User Guide

UG7407; Rev 1; 12/21

## Abstract

This  document  provides  an  overview  to  the  Linux  real-time  clock  (RTC)  Device  Drivers  and information on how to program and evaluate the MAX31343 RTC on the MAX31343 shield board (MAX31343SHLD) in a Linux environment.

## Table of Contents

| 1. | Linux Device Driver................................................................................................................5 |
| - | - |
| 1.1 | What is a Device Driver?.....................................................................................................5 |
| 1.2 | Ways to Implement a Driver as Kernel Module...................................................................5 |
| 1.3 Device Driver Structure | .......................................................................................................6 |
| 2. Device Tree Parameters...........................................................................................................7 |  |
| 2.1 RTC Device | Trees...............................................................................................................7 |
| 2.2 Device Tree Compilation | .....................................................................................................7 |
| 3. Linux Generic RTC Device Drivers | ...........................................................................................8 |
| 3.1 RTC-Specific Default | Features............................................................................................8 |
| 3.2 | Device-Specific Custom Features.......................................................................................9 |
| 4. | MAX31343 Device Driver Package .....................................................................................11 |
| 4.1 Supported | Features...........................................................................................................11 |
| 4.1.1 Basic Tests | .................................................................................................................13 |
| 4.1.2 SysFs Entry Test of the Maxim Version | Driver ...........................................................15 |
| 4.2 Kernel Compilation | Procedure.....................................................................................21 |
| References..................................................................................................................................29 |  |

## List of Figures

| Figure 1. Kernel image w/out modules. ..................................................................................................5 |
| - |
| Figure 2. Linux device management [1]. ................................................................................................6 |
| Figure 3. Device tree workflow [2]. ..........................................................................................................7 |
| Figure 4. System calls to device drivers [1]. ..........................................................................................8 |
| Figure 5. IOCTL parameters for MAX31343. .......................................................................................10 |
| Figure 6. Commands to prepare the Raspberry Pi for device driver compilation. .........................12 |
| Figure 7. Command for compiling the device driver. ..........................................................................13 |
| Figure 8. Command for installing the device driver to the system. ...................................................13 |
| Figure 9. Command for compiling and installing the device tree overlay. .......................................13 |
| Figure 10. Commands for disabling NTP. ............................................................................................14 |
| Figure 11. Command for changing the RTC time. ..............................................................................14 |
| Figure 12. Reading RTC time using systemctl. ...................................................................................14 |
| Figure 13. Reading RTC time using hwclock. ......................................................................................14 |
| Figure 14. Sycnhronizing system clock with RTC. ..............................................................................15 |
| Figure 15. Reading power management mode. ..................................................................................15 |
| Figure 16. Reading the trickle charger settings. ..................................................................................15 |
| Figure 17. Command for changing the user mode. ............................................................................16 |
| Figure 18. Reading RTC userram with hexdump. ...............................................................................16 |
| Figure 19. Writing data to RTC userram. ..............................................................................................16 |
| Figure 20. Reading the additional interrupt status. .....................................................................16 |
| Figure 21. Command output when the interrupts are asserted. .......................................................17 |
| Figure 22. Command output of RTC test script. ..................................................................................18 |
| Figure 23. Installing dependencies. .......................................................................................................19 |
| Figure 24. Installing dependencies. .......................................................................................................19 |
| Figure 25. Command output of RTC Python test script. ....................................................................21 |
| Figure 26. Downloading the required tools for compiling the Raspberry Pi kernel. .......................21 |
| Figure 27. Downloading the Linux kernel for Raspberry Pi. ..............................................................21 |
| Figure 28. Installing the system dependencies for kernel compiling. ...............................................22 |

| Figure 29. Device driver file located in kernel. .....................................................................................22 |
| - |
| Figure 30. Kconfig file after modifications. ...........................................................................................23 |
| Figure 31. Adding the device driver to Makefile of RTC drivers. ......................................................24 |
| Figure 32. Configuring the kernel before compiling. ...........................................................................24 |
| Figure 33. Selecting Device Drivers menu. ..........................................................................................25 |
| Figure 34. Selecting Real Time Clock menu. ......................................................................................26 |
| Figure 35. Enabling the Maxim MAX31343 device driver for compilation. ......................................27 |
| Figure 36. Saving the configuration file. ...............................................................................................28 |
| Figure 37. Compiling the kernel .............................................................................................................29 |
| List of Tables |
| Table 1. Default RTC Features. ..............................................................................................................9 |
| Table 2. MAX31343 Kernel Version's Features. .................................................................................11 |
| Table 3. MAX31343 Pin Configuration. ................................................................................................11 |

## 1.  Linux Device Driver

This user guide explains Linux Device Driver concepts, especially the RTC drivers.

## 1.1 What is a Device Driver?

Device drivers are part of the Linux kernel. They make user space commands independent from system  hardware  designs  so  that  there  is  no  need  for  knowledge  on  hardware.  There  are generally two groups of users: board manufacturers and end customers.

## 1.2 Ways to Implement a Driver as Kernel Module

The Maxim RTC driver is implemented in two different ways:

1. Driver is released to kernel.org that is the main distribution point of source code for the Linux kernel.
2. The driver is included in the kernel that comes with the future Linux distribution. To compile the driver, KConfig (which is a Linux compilation feature extraction interface) must  be  configured  to  include  the  driver.  See  the Kernel  Compilation  Procedure section for more information.
2. Download driver from the Maxim website.
4. Add the driver into the downloaded kernel. Then, compile with the whole kernel. For more details, see the Kernel Compilation Procedure section.
5. Linux has a proper way to inject a driver into the running Linux distribution or Linux kernel module (LKM). The LKMs are not part of the main kernel. They are injected by users into the running kernel. The user can determine which LKM driver to include for kernel  compilation.  This  helps  to  reduce  the  size  of  the  kernel.  For  example,  the ethernet LKM can be eliminated in a kernel compilation if an ethernet interface is not needed in a system. So, the bootloader and kernel module loader do not try to load the LKM into the RAM.

Figure 1. Kernel image w/out modules.

<!-- image -->

The  LKM  files  are  usually  kept  in  the  /lib/modules  folder.  They  are  loaded  according  to  the distribution configuration such as device tree, scripts, etc.

## 1.3 Device Driver Structure

Figure 2. Linux device management [1].

<!-- image -->

Kernel developers generate Linux's generic device driver. The device driver must support all the required features and functions. The driver code should report it in the device driver structures if optional features are not implemented.

## 2. Device Tree Parameters

Device drivers must learn hardware parameters due to the nature of the hardware environment. For example, the CPU's model, active core number, clock frequency, board's memory inputs, memory over bus drivers, which device is connected to which bus, almost everything is described in the device tree of the system. This feature supports Arm after Linux Kernel Version 3.7. The device tree is the hardware  description for the kernel usually provided by the  board manufacturer/provider.

## 2.1 RTC Device Trees

The RTC device trees usually contain information on the bus and signals connected to the RTC. Rest of the settings are device-specific parameters dependent on the RTC IC model and on-board design.

The bus number, interrupt lines, and device addresses are interpreted within the kernel. So, the driver only gets necessary bus structures from high-level application program interfaces (APIs). However, the device driver must have parser and default values for custom parameters like trickle charger settings or power management mode.

Figure 3. Device tree workflow [2].

<!-- image -->

## 2.2 Device Tree Compilation

The device tree has its own compiler to generate output. More information can be found here: device-tree-compiler/manual.txt at master · vagrantc/device-tree-compiler · GitHub.

## 3. Linux Generic RTC Device Drivers

The RTC device driver is a generic device driver for RTC ICs from manufacturers. System calls must be used in user space programs to access driver features from the user space. The IOCTL call is used to access the RTC features for the RTC driver.

Figure 4. System calls to device drivers [1].

<!-- image -->

## 3.1 RTC-Specific Default Features

M: Must have, O: Optional, N: Nice to have.

An invalid argument system code is returned to the user space if the must-have and optional features are not implemented. The user space programs can read the return code and respond to it if needed when the optional features are not implemented. Everything must be implemented for the must-have options.

Nice-to-have features may not be implemented in the kernel space.

Table 1.  Default RTC Features.

| LINUX OPTIONS | DESCRIPTION |
| - | - |
| Set/Read Time (M) | RTC read/set time support |
| Set/Read Alarm (O) | Set/read alarm per user request |
| Periodic Interrupt (N) | Periodic interrupt support (2Hz to 8192Hz) |
| Alarm Interrupt (O) | Alarm interrupt generation based on user's alarm request |
| Update Interrupt (O) | On-demand update interrupt, usually 1 Hz |
| EPOCH (N) | RTC set/get time EPOCH format |
| NVMEM (N) | Battery-supported RAM or EEPROM-based memory within the RTC IC |
| Linux Power Management (N) | Registering a device as the wakeup of the system. Developer must set the CONFIG_PM_SLEEP option in the compilation parameters. |

An RTC driver is ready to release on kernel.org and work in a Linux system with the features mentioned in Table 1.

## 3.2 Device-Specific Custom Features

The RTC ICs may have more features than Linux requires. These features can be utilized through the IOCTL system calls and/or SysFs file interface.

Using the file APIs can change the device attribute or configuration using sysfs. A single sysfs file usually maps to a single attribute and is usually readable (and/or writable) using a simple text string. For example, the use of cat to read the state of the power management configuration and the echo shell command to change it.

Sysfs is a pseudo file system that can be used by the end/mid user. Those files are usually readonly files. But, some can take parameters through the command line. For example,

- $ echo out &gt;/sys/class/gpio/gpio24/direction
- $ cat /sys/class/gpio/gpio24/direction out
- $ echo 1 &gt;/sys/class/gpio/gpio24/value

The cat program reads data from a file in the Linux environment. Likewise, the echo program writes data to a file.

Every IOCTL option has its own function-specific code. The user and kernel spaces must have the same code numbers. So, the user space programs can use IOCTL functions through system calls.

Again, the user can use the command line or Linux's file API to access the sysfs as files.

The end/mid user must know the parameters to give and read in both the options. Figure 5 shows an example.

```
#define MXC RTC REG READ IOWR('p', 0x20, int) #define MXC RTC REG WRITE IOW('p', 0x2l, struct reg data_s) #define MXC RTC PWR MGMT READ IOR('p', 0x22, int) #define MXC RTC PWR MGMT CWRITE IOw('p', 0x23, int) #define MXC RTC ALARM2 CONF WRITE IoW('p', 0x24, struct alarm2 2conf s) #define MXC RTC ALARM2 CONF READ IOR('p', 0x25, struct alarm2 conf 3 #define MXC RTC EXT CLK READ IOR('p', 0x26, int) #define MXC RTC EXT CLK WRITE IOW('p', 0x27, int) #define MXC RTC DATA RET READ IOR('p', 0x28, int) #define MXC RTC DATA RET WRITE IOW('p', 0x29, int)
```

Figure 5. IOCTL parameters for MAX31343.

## 4.  MAX31343 Device Driver Package

## 4.1 Supported Features

## Table 2. MAX31343 Kernel Version's Features.

| STANDARD LINUX RTC CONFIGURATION OPTIONS | STATUS |
| - | - |
| Set/Read Time | Supported |
| Set/Read Alarm | Supported |
| Periodic Interrupt | Not Supported |
| Alarm Interrupt | Supported |
| Update Interrupt | Supported |
| EPOCH | N/A |
| Linux Power Management | Supported |
| NVMEM | Supported |

Here is the driver for Linux Kernel 4.x.x.

<!-- image -->

Table 3. MAX31343 Pin Configuration.

| MAX31343 | RPi 3 B+ |
| - | - |
| V CC | Pin1 - 3V3 |
| GND | Pin6 - Ground |
| SDA | Pin3 - GPIO2 |
| SCL | Pin5 - GPIO3 |
| INTA | Pin36 - GPIO16 |

- The driver must be compiled from the source code for portability. The Raspberry Pi kernel must be updated to the latest version before the compilation as shown in Figure 6. a
- sudo  apt-get update  &amp;&amp;  sudo  apt-get  install --reinstall raspberrypi-bootloader raspberrypi-kernel

The RPi must then reboot with the reboot command.

Figure 6. Commands to prepare the Raspberry Pi for device driver compilation.

<!-- image -->

- Kernel headers must be installed to compile the MAX31343 LKM.
- ·
- sudo apt-get install raspberrypi-kernel-headers

The command installs the necessary kernel headers for development.

- RPi  3  B+  does  not  use  i 2 c  automatically.  So,  enable  the  i 2 c  bus  and  RTC  in /boot/config.txt.
- sudo nano /boot/config.txt

Use the command to open the file and add the following lines:

- o dtparam=i2c\_arm=on
- o dtoverlay=i2c-rtc,MAX31343

- A Makefile is required to create the LKM from the driver file. A Makefile is provided to work with Raspberry Pi 3B+. The Makefile can be used to compile the driver, device tree, and install the LKM to run the Linux system.
- Go to the folder with the Makefile.
- The make clean command clears all outputs of the driver.
- The make all command compiles the driver and generates the LKM (.ko) file as shown in Figure 7.
- The sudo make install command installs the driver into the LKM folder as shown in Figure 8. Most system folders are not accessible to users. Use the sudo command to allow make command to make changes to system directories. This step is required for installing the driver to the system.
- The make dtbs command compiles the device tree overlay (i 2 c-rtc-overlay.dts) as shown in Figure 9 and generates the i 2 c-rtc.dtbo output. It copies the output to RPi's /boot/overlays folder if the compilation is successful.

Figure 7. Command for compiling the device driver.

<!-- image -->

Figure 8. Command for installing the device driver to the system.

<!-- image -->

Figure 9. Command for compiling and installing the device tree overlay.

<!-- image -->

Restart the Raspberry Pi after these steps. The driver is ready for testing.

## 4.1.1 Basic Tests

The timedatectl and hwclock commands can be used for basic tests such as setting/reading time.  These  commands  are  provided  by  the  Raspberry  Pi  OS.  So,  they  do  not  require  any installation.

- Manually disable the Network Time Protocol (NTP) before any test. The NTP updates the system time periodically if not disabled. a

- sudo timedatectl set-ntp no

The command disables the NTP as shown in Figure 10.

Figure 10. Commands for disabling NTP.

<!-- image -->

- The hwclock command can be used to set the time in the RTC.
- Set RTC time: 'sudo hwclock   -- set --date '1/27/2020 14:50:00'
- Read RTC time: 'timedatectl' or 'sudo hwclock -r'

```
pi@raspberrypi:~/Desktop $ sudo hwclock (--set--date "1/27/202014:50:00"
```

Figure 11. Command for changing the RTC time.

Figure 12. Reading RTC time using systemctl.

<!-- image -->

```
pi@raspberrypi:~/Desktop $ sudo hwclock -r 2020-01-27 11:47:05.120164+00:00
```

Figure 13. Reading RTC time using hwclock.

- Synchronizing system clock with RTC: 'sudo  hwclock --hctosys'

Figure 14. Sycnhronizing system clock with RTC.

<!-- image -->

## 4.1.2 SysFs Entry Test of the Maxim Version Driver

There is only one writable sysfs entry (userram) on this version of the driver. This interface is a nice-to-have feature from the Linux kernel, which is defined as the sysfs. Other sysfs entries are there  to  read  some  of  the  important  configurations.  Sysfs  entries  can  be  found  in  the '/sys/class/rtc/rtc&lt;device\_no&gt;/device' folder.

- The cat power\_mgmt command reads the current power-management mode and backup battery threshold from the RTC as shown in Figure 15. Change these settings using the IOCTL or device tree. a
- The cat  trickle\_charger command reads the trickle  charger  settings  as  shown  in Figure 16. Change the settings in the device tree.
- A sysfs entry allows only a root user to write data.
- sudo -s

Figure 15. Reading power management mode.

<!-- image -->

Figure 16. Reading the trickle charger settings.

<!-- image -->

Enter the command mentioned above to change the user mode.

<!-- image -->

Figure 17. Command for changing the user mode.

The userram (nvmem) is  a binary interface  unlike  other  sysfs  entries.  So,  the cat command does not show meaningful data.

- hexdump -C userram

Use this command to read as shown in Figure 18.

Figure 18. Reading RTC userram with hexdump.

<!-- image -->

The root user access is a must to write data to userram.

- echo '&lt;data&gt;' &gt;&gt; userram

The command works after getting access.

- echo -n -e '&lt;data in binary format&gt;' &gt;&gt; userram

The command works to write data in binary.

Figure 19. Writing data to RTC userram.

<!-- image -->

- Use  the cat  additional\_interrupt command  to  see  the  status  of  the  remaining interrupts  not  used  by  the  kernel.  These  are  analog  power  fail,  D1  input,  loss  of external clock, and oscillator failed interrupts.

If no interrupt is asserted:

Figure 20. Reading the additional interrupt status.

<!-- image -->

If interrupts are asserted:

Figure 21. Command output when the interrupts are asserted.

<!-- image -->

- A test program, rtc\_ctest, is provided to test the IOCTL options including the userram, update interrupt, alarm interrupt, and sysfs read values. Call the program with security privilege. e
- sudo chmod 777 rtc\_ctest

Run  the  command  mentioned  above  to  ensure  the  file  is  readable,  writable,  and executable.

- sudo ./rtc\_ctest

## The command calls the program.

Figure 22. Command output of RTC test script.

<!-- image -->

- Install the necessary packages first to use the test program in Python. Install them with the following commands:
- sudo pip3 install ioctl-opt

Figure 23. Installing dependencies.

<!-- image -->

- sudo pip3 install pytz

Figure 24. Installing dependencies.

<!-- image -->

After installing the necessary packages, run the program with the following command:

- sudo python3 rtc\_python3Test.py '/dev/rtc0'

<!-- image -->

Figure 25. Command output of RTC Python test script.

## 4.2   Kernel Compilation Procedure

Another way to compile and run the driver is to compile it with the whole kernel. Follow these instructions to build the kernel in the computer: (Ubuntu is used here to build the kernel. Use this link for another system.)

First, download and install toolchain with the following commands:

- git clone https://github.com/raspberrypi/tools ~/tools
- echo PATH=\$PATH:~/tools/arm-bcm2708/arm-linux-gnueabihf/bin &gt;&gt; ~/.bashrc
- source ~/.bashrc

Figure 26. Downloading the required tools for compiling the Raspberry Pi kernel.

<!-- image -->

Install  an  additional  set  of  libraries  for  a  32-bit  operating  system  (for  example,  Raspberry  Pi Desktop for the PC):

- sudo apt install zlib1g-dev:amd64

Download the kernel source after these steps:

- git clone --depth=1 https://github.com/raspberrypi/linux

ens@ens-VirtualBox:~$ git clone --depth=1 https://github.com/raspberrypi/linux

Figure 27. Downloading the Linux kernel for Raspberry Pi.

Ensure  the  needed  dependencies  are  there  on  the  machine  to  build  the  sources  for  crosscompilation. Execute the following command:

- sudo apt install git bc bison flex libssl-dev make libc6-dev libncurses5-dev

Figure 28. Installing the system dependencies for kernel compiling.

<!-- image -->

Copy rtc-MAX31343.c in ./linux/drivers/rtc after these steps.

Figure 29. Device driver file located in kernel.

<!-- image -->

```
Add the following lines to the drivers/rtc/Kconfig file: config RTC_DRV_MAX31343 tristate 'Maxim MAX31343' help If you say yes here you get support for Maxim MAX31343 RTC chip.
```

This driver can also be built as a module. If so, the module is called rtc-max31343.

Figure 30. Kconfig file after modifications.

<!-- image -->

Add the following line to the drivers/rtc/Makefile: obj-$(CONFIG\_RTC\_DRV\_MAX31343) += rtc-max31343.o

Figure 31. Adding the device driver to Makefile of RTC drivers.

<!-- image -->

Ensure the Maxim MAX31343 option is selected within the kernel configuration before building the kernel. Use menuconfig to configure the kernel. (Ubuntu is used here to build the kernel for Raspberry Pi 3B+. Use this link for another system.)

- KERNEL=kernel7
- make ARCH=arm CROSS\_COMPILE=arm-linux-gnueabihf- bcm2709\_defconfig
- make ARCH=arm CROSS\_COMPILE=arm-linux-gnueabihf- menuconfig

Figure 32. Configuring the kernel before compiling.

<!-- image -->

Follow these figures:

Figure 33. Selecting Device Drivers menu.

<!-- image -->

Figure 34. Selecting Real Time Clock menu.

<!-- image -->

Figure 35. Enabling the Maxim MAX31343 device driver for compilation.

<!-- image -->

Figure 36. Saving the configuration file.

<!-- image -->

After the steps mentioned above, compile the kernel with the following commands:

- cd linux
- KERNEL=kernel7
- make ARCH=arm CROSS\_COMPILE=arm-linux-gnueabihf- bcm2709\_defconfig
- make ARCH

Figure 37. Compiling the kernel

<!-- image -->

## References

- https://sysplay.github.io/books/LinuxDrivers/book/
- http://robbie-cao.github.io/2016/09/device-tree
- https://www.jameco.com/Jameco/workshop/circuitnotes/raspberry-pi-circuit-note.html
- https://stackoverflow.com/questions/40529308/linux-driver-ioctl-or-sysfs
- https://www.raspberrypi.org/documentation/linux/kernel/building.md
- https://www.man7.org/linux/man-pages/man4/rtc.4.html
- https://www.kernel.org/doc/html/latest/admin-guide/rtc.html#new-portable-rtc-classdrivers-dev-rtcn

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 06/21 | Initial release | - |
| 1 | 12/21 | Updated the link for the rtc-max31343.c, removal of the i2c- rtc-overlay.dts link | 11,12 |

<!-- image -->

Information  furnished  by  Analog  Devices  is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other  rights  of third  parties  that  may  result  from  its  use. Specifications  subject  to  change  without  notice.  No  license  is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.