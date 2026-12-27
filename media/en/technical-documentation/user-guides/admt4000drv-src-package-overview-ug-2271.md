<!-- lastmod 2024-10-22 -->
<!-- image -->

## [User Guide | ADMT4000DRV-SRC Overview](https://www.analog.com/ADMT4000)

UG-2271

## ADMT4000 Software Package Overview and Getting Started

## HARDWARE REQUIRED

- Microcontroller (any of the following)
- [MAX32666FTHR](https://www.analog.com/max32666fthr)
- [AD-APARD32690-SL](https://www.analog.com/en/resources/evaluation-hardware-and-software/evaluation-boards-kits/ad-apard32690-sl.html)
- SDP-K1 controller board
- Arduino UNO
- EVAL-ADMT4000SD1Z evaluation board
- Windows host

## SOFTWARE REQUIRED

- [ADMT4000DRV-SRC Software package](https://www.analog.com/ADMT4000)
- No operating system (no-OS) repository

## GENERAL DESCRIPTION

This user guide provides an overview of the contents of the ADMT4000DRV-SRC Software package for evaluating the ADMT4000.

Follow the instructions in this user guide to setup the necessary tools and dependencies to utilize the no-OS drivers and to see examples on some intended platforms.

Descriptions of the driver functions, structures, and enumerators are provided to give an overview of the coverage of the ADMT4000DRV-SRC Software package.

Note that the software package files were tested on a Windows ® 10 laptop. This software package was not tested in a Linux environment, and Analog Devices, Inc., does not guarantee its use.

## TABLE OF CONTENTS

| Hardware Required............................................... | 1 |
| - | - |
| Software Required.................................................1 |  |
| General Description...............................................1 |  |
| No-OS: An Overview............................................. | 3 |
| Industrial Input and Output (IIO): An Overview......4 |  |
| ADMT4000DRV-SRC Software Package | Contents.............................................................. 5 |
| Admt4000 Folder................................................5 |  |
| Platform_arduino Folder.....................................5 |  |
| Project Folder.....................................................6 |  |
| Documents.........................................................8 |  |
| Tools' Installation................................................... | 9 |
| Installing Git........................................................9 |  |
| No-OS Repository Cloning.................................9 |  |

## REVISION HISTORY

10/2024-Revision 0: Initial Version Installing Make................................................. 10

Platform-Specific Prerequisites............................11

Note on Analog Devices Platform........................12

Building Project for Analog Devices Platform......13

Building Project for Mbed Platform...................... 14

ADMT4000 Driver Functions............................... 15

ADMT4000 Core Functions..............................15

ADMT4000 Encoding (ECC and CRC)

Functions........................................................15

ADMT4000 Supplementary Functions............. 15

ADMT4000 Driver Structures and Enums........... 17

ADMT4000 Structures......................................17

ADMT4000 Enums...........................................17

Feedback.............................................................18

## NO-OS: AN OVERVIEW

No-OS is the software framework created by Analog Devices to allow drivers and example projects to be compiled and used on different platforms, by using a common application programming interface (API) for common controller peripherals, such as serial peripheral interface (SPI), I 2 C, and general-purpose input and output (GPIO).

The no-OS repository is located at https://github.com/analogdevicesinc/no-OS. The ADMT4000 drivers were created to adhere to a no-OS software framework, as such, these drivers are subject to the benefits and limitations that comes with their use. Microcontrollers that can be used with the ADMT4000 under the no-OS build system include the following:

- [MAX32666FTHR](https://www.analog.com/max32666fthr)
- [AD-APARD32690-SL](https://www.analog.com/ad-apard32690-sl)
- [SDP-K1](https://www.analog.com/sdp-k1)

For additional information on no-OS, see the following:

- [The no-OS Overview](https://wiki.analog.com/resources/no-os)
- [The no-OS Build Guide](https://wiki.analog.com/resources/no-os/build)
- [The no-OS API](https://wiki.analog.com/resources/no-os/api)
- [The no-OS Drivers Guide](https://wiki.analog.com/resources/no-os/drivers-guide)

## INDUSTRIAL INPUT AND OUTPUT (IIO): AN OVERVIEW

Industrial input and output (IIO) is a software framework designed to provide support for typical sensors, such as analog-to-digital converters (ADCs), digital-to-analog converters (DACs), accelerometers, inertial measurement units (IMUs), and magnetometers.

Instead of accessing these devices based on their hardware protocol, such as SPI or I 2 C, IIO abstracts the device driver in a way that a user only sees the attributes, channels, and other properties, regardless of the kind of device.

This framework was originally designed for the Linux Kernel; however, it has a no-OS counterpart, allowing the same framework to run on microcontrollers.

For more information on the IIO framework, see these useful resources to get started:

- The Linux driver implementer's API guide , Introduction on the Linux Kernel website
- The Linux driver implementer's API guide , Industrial I/O Devices on the Linux Kernal website
- [The Linux Industrial I/O Subsystem](https://wiki.analog.com/software/linux/docs/iio/iio)
- [no-OS IIO](https://wiki.analog.com/resources/no-os/iio)

## ADMT4000DRV-SRC SOFTWARE PACKAGE CONTENTS

Following the download and extraction of the ADMT4000DRV-SRC Software package from the ADMT4000 page, the structure shown in Figure 1 is seen.

Figure 1. ADMT4000DRV-SRC Software Package Contents

<!-- image -->

## ADMT4000 FOLDER

The admt4000 folder contains the ADMT4000 and IIO ADMT4000 source and header files (see Figure 2).

Figure 2. ADMT4000 Driver Header and Source Files

<!-- image -->

The admt4000.c and admt4000.h files contain the different functions, descriptors, structures, definitions, and other necessities to set up communication between a controller and the ADMT4000. The core functions of the driver include the following:

- admt4000\_init initializes the SPI to communicate with the ADMT4000 and the device descriptor that holds information about the device. This function also performs a reset during initialization.
- admt4000\_remove de-allocates any resources initialized by the init function, which usually runs after the program finishes executing.
- admt4000\_read performs a register read to retrieve the contents of one of the ADMT4000 registers.
- admt4000\_write performs a register write to store data into one of the ADMT4000 registers.
- admt4000\_reg\_update updates specific bit or bits on a chosen ADMT4000 register using a given mask and update value.

These functions establish communication between the controller and the ADMT4000. Additional functions are available that can perform configuration of the different bit fields across the registers.

The IIO device driver contains the IIO specific implementations for the ADMT4000. The functions in this driver invoke functions from the ADMT4000 driver; however, formatted in such a way that it is compatible with IIO hosts, such as IIO oscilloscope. Items such as, but not limited to, available measurement channels, channel attribute implementations, device-specific IIO attributes, IIO device name, and register debug functions are included in the IIO drivers. The IIO driver works together with the IIO example project to create firmware that transforms the ADMT4000 and the controller to a valid IIO device.

## PLATFORM\_ARDUINO FOLDER

The ADMT4000DRV-SRC Software package also contains some files to allow the ADMT4000 no-OS drivers to be utilized on the Arduino platform. (Note that Arduino is not a supported platform of the current no-OS architecture). The Platform\_arduino folder contains the files shown in Figure 3.

E0O

Figure 3. Arduino Platform Drivers Based on Other no-OS Platform Driver Implementations

<!-- image -->

The files in the platform\_arduino folder, along with the ADMT4000 driver ( admt4000.c and admt4000.h ) and the files from the no-OS repository (with minor changes applied), when placed in a project folder, can help the user develop an Arduino sketch. A detailed description of the platform\_arduino contents and its functions follows:

- arduino\_delay.c is the no-OS framework compatible source file for implementing delays in Arduino.
- arduino\_spi.cpp is the no-OS framework compatible source file for implementing SPI functions in Arduino.
- arduino\_spi.h is the function header for the Arduino SPI platform driver containing structures and function prototypes, and so on.

For more details on setting up in Arduino environment, refer to the ADMT4000DRV-SRC ARDUINO User Guide.docx file that is included in the software package.

## ADMT4000DRV-SRC SOFTWARE PACKAGE CONTENTS

## PROJECT FOLDER

As shown in Figure 4, the project folder contains example code to demonstrate the different functions of the ADMT4000.

Figure 4. ADMT4000 Project Folder (no-OS Based)

<!-- image -->

As with the ADMT4000 drivers, the example projects are structured to adhere to the no-OS project structure as follows:

- The admt\_examples folder contains the different example projects available for ADMT4000.
- The src folder contains the different source and header files required to run the example project on a supported platform and/or microcontroller.
- This Makefile is invoked to build the firmware for a target controller. It similar to makefiles in other no-OS projects with some minor additions and changes because the drivers and other files are not yet part of the no-OS repository itself.
- The src.mk is a Makefile that specifies the headers and source files that must be included in the building of the project.

## Example Projects

The structure of the admt\_examples folder is shown in Figure 5.

Figure 5. Available Example Projects for the ADMT4000

<!-- image -->

The example projects listed in Figure 5 can be built for all supported microcontrollers as follows:

- The basic\_example performs angle measurement repeatedly along with the turn count and the value of the fault register. The capture method can be specified as CONTINUOUS or ONE-SHOT (continuous loop).
- The diagnostic\_example measures different diagnostic elements of the ADMT4000 such as the fault register, reference resistors state, measurement radius, fixed voltage measurement,
- primary and second temperatures, and diagnostic resistor values (a continuous loop).
- The ecc\_example showcases the error correcting code (ECC) functionality of the ADMT4000. Running this project displays the register contents and the corresponding ECC computed and actual ECC register contents for validation. Users have the option to change the register contents to display a different ECC for comparison and verification (a nonloop).
- When enabled, the iio\_example project converts the microcontroller and the ADMT4000 to an IIO device that can then be probed with different tools, such as IIO oscilloscope and other IIO utilities (a continuous loop).
- The test project runs a test using the different functions implemented in the ADMT4000 drivers and returns a report that shows the number of pass and fail cases along with the places where the test failures occurred (a nonloop).

## ADMT4000DRV-SRC SOFTWARE PACKAGE CONTENTS

## Src Folder

As shown in Figure 6, the src folder within the project folder contains the following:

- The platform folder contains platform-specific files, which allows the project to be built by the user on the target microcontroller.
- The app\_src.mk makefile includes the necessary example project dependencies based on the enabled flag.

Figure 6. src Folder Contents

<!-- image -->

## Platform Folder

The platform folder contains platform-specific files as shown in Figure 7.

Figure 7. Platform Folder Contents

<!-- image -->

Within the platform folder, these subfolders indicate the name of the platform supported by the project. The maxim folder project supports no-OS project build using Analog Devices, Inc., microcontrollers, while the mbed folder has a project that is compatible with the SDP-K1 controller board.

Refer to the No-OS: An Overview section or the Hardware Required section for a list of the supported controllers under the no-OS build system.

Figure 8 shows an example of the files typically contained in the platform folder.

Figure 8. Platform Folder Contents

<!-- image -->

The following describes the platform folder contents and their functions:

- The main (.c) file is similar to the main file in typical embedded projects. This file displays how the enabled example project is invoked, and any other specific routines required when running

the project for a specific platform. This file also contains a check function that ensures that only one example project is enabled at any given time. Note that this file prompts an error during the build if more than one example project or no example project is enabled.

- The parameters (.c) file contains the different structures that are utilized by the project. These structures usually contain, but are not limited to, UART settings, SPI settings, and device-specific initial parameter structures.
- The parameters (.h) file stores the different macro definitions for easier identification of values across different files. The structures declared in the parameters.c file are also made available externally in this file with the help of an extern keyword, allowing the structures and other variables to be accessed elsewhere.

The platform\_includes.h header file (as shown in Figure 7) is a consolidated header file that selects the parameters.h file from the available folders (for example, maxim or mbed ) depending on the targeted microcontroller or platform. If the build system detects the built option is for an Analog Devices platform or microcontroller, the platform\_includes.h file selects the parameters.h from the maxim folder.

## ADMT4000DRV-SRC SOFTWARE PACKAGE CONTENTS

## DOCUMENTS

In addition to the software project files, the ADMT4000DRV-SRC Software package also contains the following documents that help the user to get started with using the drivers and example projects and corresponding licensing related items:

- The 2023-06-06-ADI-N3PT Click Thru ELA document is the evaluation license agreement (ELA), which is in both .pdf and .rtf file formats.
- The ADMT4000DRV-SRC\_NO\_OS\_DRIVERS\_AND\_EXAM-PLES COF - Approved 20240611 document contains the general description of the ADMT4000 no-OS drivers and example projects.
- The ADMT4000DRV-SRC ARDUINO User Guide details how to use the driver and includes examples on the Arduino environment.
- The ADMT4000DRV-SRC no-OS Analog Devices Platform Build document details using the driver and examples for Analog Devices platform microcontrollers.
- The ADMT4000DRV-SRC no-OS Mbed Platform Build document details the driver and examples for the mbed platform (SDP-K1).
- The ADMT4000DRV-SRC Overview document details the general steps for getting started and definitions of some of the functions.

Before proceeding with any of the other guides, it is recommended to review the overview document first because this UG details setting up the tools and other prerequisites.

## TOOLS' INSTALLATION

The tools in the Installing Git, No-OS Repository Cloning, and Installing Make sections are required to build a project.

## INSTALLING GIT

To use the ADMT4000DRV-SRC Software package, it is necessary to install Git functionality, which enables operations such as cloning a repository to configure the software dependencies necessary to build projects for the ADMT4000.

Download and install Git from https://git-scm.com/downloads. Once installed, right-click within the Windows folder to expose the Git functionality, as shown in Figure 9.

Figure 9. Git Options: Git GUI and Here and Git Bash Here

<!-- image -->

Note that, once Git is installed, the next step is to clone the Analog Devices no-OS repository.

## NO-OS REPOSITORY CLONING

Technically, the no-OS repository can be cloned anywhere; however, for immediate compatibility with the files inside the ADMT4000DRV-SRC Software package, it is advisable to clone the repository inside the ADMT4000DRV-SRC Software package folder as well.

Right-click and select the Git Bash Here option, which opens a terminal, as shown in Figure 10.

Figure 10. Git Terminal Opened with Location Inside the ADMT4000DRV-SRC Software Package Location

<!-- image -->

In the Git terminal, type the following:

Git clone - -recursive https://github.com/analogdevicesinc/noOS.git

As a shortcut, copy the previous line and paste it into the terminal by pressing the Shift + insert key on your PC (contrary to the more common Ctrl + V shortcut). Then, observe the terminal and monitor for any screen prompts. A successful clone results in the no-OS folder appearing inside the ADMT4000DRV-SRC Software package folder (see Figure 11).

Figure 11. Successful Clone of the no-OS Repository Inside the Software Package Folder

<!-- image -->

Cloning recursively (via the - -recursive flag ) also clones the submodules inside the no-OS main repository. Verify that the recursive clone is successful by checking the folders inside the libraries directory. If successful, the folders inside will not be empty. Figure 12 shows an example of the mbed-OS folder.

Figure 12. Nonempty mbed-OS Folder due to a Recursive Clone of the no-OS Repository

<!-- image -->

## TOOLS' INSTALLATION

## INSTALLING MAKE

The Make tool is required to build projects in the ADMT4000DRVSRC Software package. The no-OS repository includes a script that can executed in the Git terminal to install a compatible version of Make .

Open a Git terminal inside the no-OS repository by right-clicking and selecting the Git Bash Here as highlighted in Figure 13.

9

Figure 13. Git Terminal Opened from Inside no-OS Repository

<!-- image -->

Select the Git Bash Here option, a Git terminal session initiates, and a window appears inside the no-OS repository (see Figure 14).

Figure 14. Git Terminal Correctly Opened from Inside the Repository

<!-- image -->

Aside from the directory showing that the user is inside the no-OS repository, it is also important to verify the blue text as this indicates which branch of the no-OS repository is available on your local copy. Users must always ensure that this blue text displays main .

If the blue text does not read main , run a git checkout main ' command to switch to the main branch.

Once this is completed, type the following in the Git terminal to run the installation script for Make :

## ./tools/scripts/git-bash.sh

To verify the success of the Make installation run a make - -version to display the Make version installed on your PC, as shown in Figure 15.

Figure 15. Make Version Running on Windows PC I Make 4.4.1

<!-- image -->

## PLATFORM-SPECIFIC PREREQUISITES

Tools and dependencies for the no-OS supported target microcontroller must be installed.

For details, refer to the No-OS Build Guide. Refer to the Build Prerequisites section of this guide (Windows development and testing are all done in windows units).

## NOTE ON ANALOG DEVICES PLATFORM

When using the MAX32666FTHR controller with the ADMT4000, an error condition may occur that results in the system not being detected as an IIO device. In this case, it is recommended to use an earlier version of the MAX32666FTHR software development kit (SDK). Earlier versions of the SDK can be found at https://github.com/analogdevicesinc/msdk/releases. The June 2023 release is recommended by Analog Devices.

<!-- image -->

## BUILDING PROJECT FOR ANALOG DEVICES PLATFORM

When building the example projects using the no-OS build system and MAX32666FTHR microcontroller, refer to the ADMT4000DRVSRC no-OS Maxim Platform Build document provided in the ADMT4000DRV-SRC Software package. This manual includes hardware and software instructions to help users build a project with the MAX32666FTHR microcontroller setup.

## BUILDING PROJECT FOR MBED PLATFORM

For building example projects using the no-OS build system for an SDP-K1, refer to the ADMT4000DRV-SRC no-OS Mbed Platform Build document that comes with the ADMT4000DRV-SRC Software package. This manual includes hardware and software instructions to help users build a project using the SDP-K1 setup.

## ADMT4000 DRIVER FUNCTIONS

The following sections give a brief description of the functions available in the ADMT4000 driver. For more details especially on the input arguments, refer to the admt4000.c and admt4000.h files because these files include docstring comments for documentation purposes as well.

## ADMT4000 CORE FUNCTIONS

The ADMT4000 core functions allow a controller to communicate with the ADMT4000. These core functions are the bare minimum, and the foundation of the other supplementary functions as well.

Table 1. ADMT4000 Core Function

| Function Name | Function Description |
| - | - |
| admt4000_init() | It initializes a SPI soft reset to clear the contents of fault register. The device descriptor is also initialized by invoking other functions such as set page() to initialize the page that the ADMT4000 is currently at. |
| admt4000_remove() | It de-allocates any resources instantiated by the admt4000_init() function. Note you must run this function when the example program is done to ensure that dynamically allocated resources are freed before total exit. |
| admt4000_write() | It writes to the ADMT4000 registers, which includes the cyclic redundancy check (CRC). |
| admt4000_read() | It reads from the ADMT4000 registers, which includes the CRC. |
| admt4000_reg_update() | It updates certain bit fields in the registers by using update mask and value. This function is used by other driver functions as well. |

## ADMT4000 ENCODING (ECC AND CRC) FUNCTIONS

The ADMT4000 encoding functions are used for performing code checking as part of the functionality of the ADMT4000 (CRCs for read and write commands and ECCs for register content validation).

Table 2. ADMT4000 Encoding Functions

| Function Name | Function Description |
| - | - |
| admt4000_compute_crc() | It computes CRCs for register data (writes and reads). |
| admt4000_ecc_encode() | It encodes input data streams. |
| admt4000_hamming_calc() | It computes Hamming distance given bit position, code length, and actual code. |
| admt4000_error_check() | It checks if input data has errors based on the Hamming calculation. |
| admt4000_update_ecc() | It is the specific routine of ECCs for ADMT4000. It is invoked by other functions that modify the configuration registers. It combines ecc_encode() and hamming_calc() . |

## ADMT4000 SUPPLEMENTARY FUNCTIONS

The ADMT4000 supplementary functions implemented here are a combination of the core functions that perform specific functions by interacting with certain bit fields across different registers.

Table 3. ADMT4000 Supplementary Functions

| Function Name | Function Description |
| - | - |
| admt4000_set_page() | It sets the page to either 0 (true) or 2 (false). |
| admt4000_get_page() | It gets the current page setting. |
| admt4000_set_cnv() | It sets or resets the CNV bits to mimic the rising or falling edge on the CNV pin. |
| admt4000_get_cnv() | It gets the value of the CNV bits. |
| admt4000_raw_angle_read() | It reads the ABSANGLE and ANGLE registers in one coordinated system (CS) frame. |
| admt4000_get_raw_turns_and_angles() | It parses the data from the ABSANGLE and ANGLE registers. |
| admt4000_get_converted_turns_and_angles() | It converts raw and parsed data to physical measurement. |
| admt4000_set_gpio() | It sets the general-purpose input and output (GPIO) level. |
| admt4000_get_gpio() | It gets the GPIO level. |
| admt4000_clear_faults() | It clears the content of fault register. |
| admt4000_read_fault() | It reads the selected fault bit in fault register. |
| admt4000_get_secondary_angle() | It gets the secondary angle data. |
| admt4000_get_converted_secondary_angle() | It gets the converted secondary angle data. |
| admt4000_get_angle() | It obtains the angle data (SINE, COSINE, SECANLGI, and SECANGLQ). |
| admt4000_get_radius() | It gets the value of radius vector. |
| admt4000_get_converted_radius() | It gets the converted radius (mV/V). |
| admt4000_get_ref_res_state() | It gets the status of the reference resistor. |
| admt4000_get_fixed_voltage() | It gets the fixed voltage from the registers. |
| admt4000_get_converted_fixed_voltage() | It gets the converted fixed voltage (volts). |
| admt4000_get_diag_res() | It gets the positive or negative value , or both values, of the diagnostic resistor from the registers. |
| admt4000_get_converted_diag_res() | It gets the converted diagnostic resistor value (percentage). |

## ADMT4000 DRIVER FUNCTIONS

Table 3. ADMT4000 Supplementary Functions (Continued)

| Function Name | Function Description |
| - | - |
| admt4000_get_temp() | It gets the primary or secondary value from the temperature registers. |
| admt4000_get_converted_temp() | It gets the converted primary and secondary temperatures (Celsius). |
| admt4000_set_storage_config() | It configures the values of the storage bits. |
| admt4000_get_storage_config() | It gets the value of the storage bits. |
| admt4000_set_cnv_sync() | It configures the start conversion sync mode. |
| admt4000_get_cnv_sync() | It obtains the start conversion sync mode value. |
| admt4000_set_angle_filt() | It enables or disables the angle filter. |
| admt4000_get_angle_filt() | It checks if the filter is enabled or disabled. |
| admt4000_set_h8_ctrl() | It configures the 8 th harmonic correction source (true = user supplied). |
| admt4000_get_h8_ctrl() | It gets the 8 th harmonic correction source configuration. |
| admt4000_set_seq_mode() | It configures the ADMT4000 sequencer mode. |
| admt4000_get_seq_mode() | It gets the configured sequencer mode. |
| admt4000_set_cnv_mode() | It sets the angle conversion mode (one-shot or continuous). |
| admt4000_get_cnv_mode() | It gets the angle conversion mode. |
| admt4000_io_en() | It enables or disables the selected GPIO. |
| admt4000_gpio_func() | It configures the selected GPIO as a regular GPIO or for an alternate function. |
| admt4000_set_angle_thres() | It configures the angle threshold register value. |
| admt4000_set_converted_angle_thres() | It configures the angle threshold (degrees). |
| admt4000_get_angle_thres() | It gets the register value of the angle threshold. |
| admt4000_get_converted_angle_thres() | It gets the angle threshold in degrees. |
| admt4000_set_cnv_cnt() | It configures the CNV_CNT bits. |
| admt4000_get_cnv_cnt() | It obtains the conversion count. |

Table 3. ADMT4000 Supplementary Functions (Continued)

| Function Name | Function Description |
| - | - |
| admt4000_set_hmag_config() | It configures the HxMAG registers (x = 1, 2, 3, or 8) using raw register data. |
| admt4000_set_converted_hmag_config() | It configures the HxMAG registers using the actual value (degrees). |
| admt4000_get_hmag_config() | It gets the value of the HxMAG (x = 1, 2, 3, or 8) registers. |
| admt4000_get_converted_hmag_config() | It gets the converted values of the HxMAG (x = 1, 2, 3, or 8) registers (magnitude and degrees). |
| admt4000_set_hpha_config() | It configures the HxPHA (x = 1, 2, 3, or 8) registers using raw register data. |
| admt4000_set_converted_hpha_config() | It configures the HxPHA (x = 1, 2, 3, or 8) registers using the actual values (degrees). |
| admt4000_get_hpha_config() | It gets the values of the HxPHA (x = 1, 2, 3, or 8) registers. |
| admt4000_get_converted_hpha_config() | It gets the converted values of the HxPHA (x = 1, 2, 3, or 8) registers (magnitude and degrees). |
| admt4000_get_id() | It gets the unique ID values from the registers (0 to 3). |
| admt4000_ecc_config() | It enables or disables ECC functionality. |

## ADMT4000 DRIVER STRUCTURES AND ENUMS

Short descriptions of the available structures and enums specific for the ADMT4000 follow in the ADMT4000 Structures and ADMT4000 Enums sections.

## ADMT4000 STRUCTURES

## Table 4. ADMT4000 Structures

| Structure Name | Structure Description |
| - | - |
| struct admt4000_dev | This device descriptor holds the device information and is accessed by functions at run time. |
| struct admt4000_init_param | It holds the initial parameters passed to admt4000_init() for populating the device descriptor. |
| struct admt4000_gpio | It represents the ADMT4000 GPIO, indicating the logic level and function (regular or alternate). |

## ADMT4000 ENUMS

Table 5. ADMT4000 Enums

| Enum Name | Enum Description |
| - | - |
| enum admt4000_faults | This enum describes the available faults for monitoring in the fault register. |
| enum admt4000_vdd | It describes the possible VDD configurations: 3.3 V or 5 V. |
| enum admt4000_cnv_sync | It describes the available conversion synchronization options. |
| enum admt4000_angle_type | It describe the different angle types (that is, cosine and sine). |
| enum admt4000_angle_eck_type | It lists the possible angle threshold types. |

## FEEDBACK

For any issues not covered in this user guide, contact magnetics@analog.com for further assistance. When doing so, specify the following:

- The evaluation board number (for example, EVALADMT4000SD1Z)
- A picture of the setup
- The microcontroller used
- A summary of the issue

<!-- image -->

ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but  not  limited  to  soldering  or  any  other  activity  that  affects  the  material  content  of  the  Evaluation  Board.  Modifications  to  the  Evaluation  Board  must  comply  with  applicable  law,  including  but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

<!-- image -->