<!-- lastmod 2018-03-19 -->
<!-- image -->

<!-- image -->

## Dust Networks Eterna LTP5901 / LTP5902 Integration Guide

LINEAR

<!-- image -->

## Table of Contents

| Design Process ... 3 | Design Process ... 3 | Design Process ... 3 |
| - | - | - |
| About This Guide | About This Guide | About This Guide |
| Audience | Audience | Audience |
| Related Documents | Related Documents | Related Documents |
| Conventions and Terminology. | Conventions and Terminology. | Conventions and Terminology. |
| Revision Histo ry... | Revision Histo ry... | Revision Histo ry... |
| Design Guideline s. | Design Guideline s. | Design Guideline s. |
| Schem atic Design | Schem atic Design | Schem atic Design |
| ManagerVariations-IPMA-IPRA,-IPRB,-IPRC ? Manager Variations -IPMA (Only for Software versions 1.2.4 and later) 6 | ManagerVariations-IPMA-IPRA,-IPRB,-IPRC ? Manager Variations -IPMA (Only for Software versions 1.2.4 and later) 6 | ManagerVariations-IPMA-IPRA,-IPRB,-IPRC ? Manager Variations -IPMA (Only for Software versions 1.2.4 and later) 6 |
| Manager Variations -IPRA, -IPRB, -IPRC (Only for Software versions 1.2.3 and earlier) . | Manager Variations -IPRA, -IPRB, -IPRC (Only for Software versions 1.2.3 and earlier) . | Manager Variations -IPRA, -IPRB, -IPRC (Only for Software versions 1.2.3 and earlier) . |
| PCB Layout . | PCB Layout . | PCB Layout . |
| Eterna LTP5901 Recomm ended Land Pattern (Chip Antenna) 11 | Eterna LTP5901 Recomm ended Land Pattern (Chip Antenna) 11 | Eterna LTP5901 Recomm ended Land Pattern (Chip Antenna) 11 |
| Eterna LTP5902 Recomm ended Land Pattern (MMCX) | Eterna LTP5902 Recomm ended Land Pattern (MMCX) | Eterna LTP5902 Recomm ended Land Pattern (MMCX) |
| AntennaESD Considerations. | AntennaESD Considerations. | AntennaESD Considerations. |
| Supply Design | Supply Design | Supply Design |
| Voltage Supervision and Reset | Voltage Supervision and Reset | Voltage Supervision and Reset |
| 2 Manufact uring Gui delines . | 2 Manufact uring Gui delines . | 2 Manufact uring Gui delines . |
| Reflow.. Solder Paste/Cleaning | Reflow.. Solder Paste/Cleaning | Reflow.. Solder Paste/Cleaning |
| Packag ing ... | Packag ing ... | Packag ing ... |
| List of Figures | List of Figures | List of Figures |
| Figure 1 | EternaExampleSchematic | 5 |
| Figure2 | Eterna Extended Memory Example Schematic (page 1of 2) |  |
| Figure 3 | Eterna Extended Memory Example Schematic (page 2 of 2) |  |
| Figure  4 | LTP5901 Land Pattern (Chip Antenna) | 12 |
| Figure5 | LTP5902 Land Pattern (MMCX) | . 14 |
| List of Tables | List of Tables | List of Tables |
| Table1 |  | Programming Head er. .5 |
| Table2 |  | External Mem ory Ref eren ce Bill of Materials.. 10 |

<!-- image -->

<!-- image -->

## Design Process

The design process when working with the LTP59Ox module based products variesbased upon the products use. For customers not using the OCSDK in SmartMesh IP motes, SmartMeshWirelessHARTmotes and SmartMeshIP Managers the LTP59Ox based products should be treated like fixed function ICs programmable ICs. Connect to the devices IOs as described in the respective data sheet and include a programming header /test points to provide a method to load software onto the product.Products are not shipped with software preloaded.

For customerswriting applicationson the OCSDK the LTP59Ox products should be treated much like a microcontrollerproduct with a few key exceptions.The integration guide focuses on the steps to design and manufactureLTP59Ox module basedPCAs.Designof a system solution should be completed with an understandingof the integration guide and the network as describedin eithertheSmartMeshIP UserGuideortheSmartMeshWirelessHARTUser Guide. ：In addition,if developing software on theLTP590x-IPM,the software development process and API definitions are provided on www.dustcloud.org.

After defininghow the product(s)should operateinnetwork andhow the designwill be partitioned between hardware and software the design will typically take the following steps:

- Review the example schematicprovidedin this document to gainfamiliaritywith the required additional PCA components.
- 2) For customersdevelopingsoftware on theLTC5901/2-IPM,use the Fuse Table application as described in the Eterna Board Specific ConfigurationGuide e to assign functions, such as SPI, I2C and GPIO to IOs. Start by loading the default Fuse Table for the LTP50x product. FuseTables can be found in the SmartMeshIP.zip file on a customer account at https://www.linear.com/mylinear/log in.php
- 3） Follow this document to complete the schematic design and layout.
- 4) Use the Fuse Table e application as described in the Eterna Board Specific Configuration Guide to create a fuse table for the design.
- 5) UsetheEternaSerialProgrammer r toload allof the requiredimagesonto theLTP590x, the Fuse Table, Loader, Partition table and Image.
- 6) Develop and debug the design.
- 7 Develop production tests. The Eterna Serial Programmer is intended for loading flash images in production. The LTC5800 BDSL file provides an efficient method to test PCB interconnect.
- The ETERNA2 Users Guide provides guidelines for antenna usage and regulatory documentationrequirementsfor the geographiesthe LTP590x products have been certified. In addition, the guide includes a complete set of the LTC5800 specific information and commands required to certify an LPT590x based PCB worldwide. Certification can be a lengthy process requiring significant supporting documentation from the manufacturer. Customers are recommended to work with a certification agency familiar with the regulations in the geography/geographies the design will be certified.

<!-- image -->

<!-- image -->

## About This Guide

This document provides the design guidelines essential for incorporating eitheran Eterna LTP5901 or LTP5902 module. Thedocument covers design, ，layout，E EMI, and some manufacturing considerations.

## Audience

This document is intended for system developers, hardware designers, and layout engineers.

## Related Documents

Thefollowing relateddocumentsare available:

Eterna Serial Programmer Guide

ETERNA2User'sGuide

EternaBoardSpecificConfigurationGuide

## Conventions and Terminology

This guide uses the following text conventions:

-  Computer type
-  Bold type indicates buttons, fields, and menu commands.
-  Italic type is used to introduce a new term.
-  Note: Notes provide more detailed information about concepts.
-  Caution: Cautions advise about actions that might result in loss of data.
-  Warning:Warnings advise about actions that might cause physical harm to the hardware or your person.

## Revision History

| Revision | Date | Description |
| - | - | - |

<!-- image -->

<!-- image -->

## 1 Design Guidelines

## Schematic Design

The LTP5901 and LTP5902 require little external circuitry， as the devices references, modularly certified for operation in many geographies - see the ETERNA2 User's Guide for the currently supported geographies and regulatory related specifications. If further certifications may be necessary, it is essential to provide a method to deliver specific radio test APlsvia the API UART interface during testing. Test connections should be included in the schematic if the product does not provide a natural means of delivering the APl calls.

LTP5901 and LTP5902 are not shipped with software pre-loaded. Customers are required to load software onto the LTP5901 /LTP5902 during development and production. The Eterna Serial Programmer can be used to load all of the required images onto the LTP590x, the Fuse Table, Loader, Partition table and Image. Refer to the software release zip file available from https://www.linear.com/mylinear/login.php forsoftwareimagesandprogramming instructions.

The schematic shown in Figure 1 includes the signal connections necessary for the programming header. The part number for the header is provided in Table 1.

EternaExampleSchematic

<!-- image -->

Programming Header

| Reference Reference | Value | Vendor | Vendor P/N VendorP P/N |
| - | - | - | - |
| J3 J3 | 5x2 header | Molex | 87831-1020 87831-1020 |

## ManagerVariations-IPMA-IPRA,-IPRB,-IPRC

Manager rhardwaredependencies werec changed with the release of SmartMesh IP Manager software erelease 1.2.4.Releases searlier than1.2.4 require the use of specific matching hardwaretoversions swhichsupportedtheuseofexternal memory. Forcustomers susing release 1.2.3 or prior see the following subsection: Manager rVariationS-IPRA,-IPRB,-IPRC When using SmartMesh IP Manager software release e1.2.4 and later see the following subsection:N Manager Variations -IPMA (Only for Software versions s1.2.4 and later)

<!-- image -->

<!-- image -->

<!-- image -->

Without the addition of external SRAM, Eterna IP managers are limited to supporting networks of 32 or fewer motes. Eternal memory may be added to Eterna IP Manager products to:

To support externalRAM with software release1.2.4 or later customersmust either create a Fuse Table image or install a Fuse Table image configured for external memory support.See the EternaBoardSpecificConfigurationGuide forinstructionson how to createa fuse table image. See the file, Readme - File Organization and Programming Instructions.pdf, in the Eterna subdirectoryof theSmartMeshIP zipfile availablefrom

https://www.linear.com/mylinear/login.php 2to locate the default fuse table image.To support externalSRAM customersshoulduse the fuse table correspondingto theproduct(either designwithout externalSRAMcustomersshoulduse thefusetablecorrespondingtothe product (either LTP5901 or LTP5902) which includes the "-IPRA" sub-string in the file name.

The schematic shown in Figure 2 and Figure 3 includes all the external connections and configurationwithoutexternalRAM asfollows:

- CLIacceSSisonUARTC1,not UARTCO
- 2)
- 3) The Memory,latches and pulse generators shown in Figure 3

The reference Bill of Materials (BOM) for the addition components needed for the external memory interface is shown in Table 2.

Without the addition of external SRAM, Eterna IP managers are limited to supporting networks of 32 or fewer motes.Eternal memorymaybe addedto Eterna IP Managerproductsto:

The LTP5901/LTP5902-IPRA is limited to supporting a maximum of 32 motes and a maximum throughput of 24 packets per second. The LTP5901/LTP5902-IPRA does not support the use ofexternalRAM.

The LTP5901/LTP5902-IPRC natively supports up to 32 motes with a maximum throughput of 36 packets per second.A license key can be purchasedto raise the limit of the takes one to two business days to receive a license key.License keys are entered via either the setconfigcommanddocumentedinSmartMeshIPManagerCLI GuideorthesetLicense commanddocumentedintheSmartMeshIPManagerAPIGuide. ：TheLTP5901/LTP5902IPRC requires the use of externalRAM.

<!-- image -->

<!-- image -->

The LTC5800-IPRB supports networks of up to 100 motes and has a maximum throughput of 36 packets per second The LTP5901/LTP5902-IPRB requires the use of external RAM.

The schematic shown in Figure 2 and Figure 3 includes all the external connections and components necessary to add the external RAM. The connections differ from the LTP5901IPRA asfollows:

- 4) CLI accessis on UARTC1, not UARTCO
- 5) Mapping of external bus signals to Eterna's general purpose function pins
- 6) The Memory, latches and pulse generators shown in Figure 3

The reference Bill of Materials (BOM) for the addition components needed for the external memory interface is shown in Table 2.

LINEAR

<!-- image -->

<!-- image -->

Figure2 EternaExtended MemoryExampleSchematic(page1of2)

<!-- image -->

<!-- image -->

25 mil traces for VSUPPLY\_M

<!-- image -->

<!-- image -->

2

Eterna Extended Memory Example Schematic (page 2 of 2)

Eterna's External memory function has been tested with the BOM options shown in Table 2. The RAM components shown have been selected for low power operation and their use will result in an increase of a few μA of current consumption. For designs that are not energy constrained，substitutionof generalpurpose RAMs with equal or faster speed grades should be possible. Substitution of the multi-function logic and octal latch components should be done carefully to maintain the timing generated by the pulse generation circuits.

LINEAR

<!-- image -->

## PCBLayout

<!-- image -->

External Memory Reference Bill of Materials

| Reference | Value | Vendor | Vendor P/N |
| - | - | - | - |
| R12,R13, R15 | 0 | Panasonic | ERJ-1GE0R00C |
| R2, R3, R11 | 100 k0hm | Panasonic | ERJ-1GEJ104C |
| R14, R16 | 499 0hm | Vishay | CRCW0201499RFKED |
| R1 | 1 k0hm | Panasonic | ERJ-1GEJ102C |
| R10 | 237 0hm | Vishay | CRCW0402237RFKED |
| C5, C7 | 30 pF | Murata | GRM0335C1E300JD01 D |
| C1, C2, C3, C4, C6 | 100 nF | Murata | GRM155R71C104KA88 D |
| U2 | 128K x 8-bit RAM | Cypress | CY62128EV30LL- 45ZAXI |
| U2 Alternate | 128K x 8-bit RAM | Renesas | R1LV0108ESA-5SI#B0 |
| U4, U5 | Multifunction Logic | NXP | 74AUP1G58GM,132 |
| U1, U3 | Octal Latch | NXP | 74AHC573BQ,115 |
| P1 | 5x2 header | Molex | 87831-1020 |
| M1 | ETERNA Module (chip antenna) | Linear | LTP5901IPC-IPMA |
| M1 (alt. application) | ETERNA Module (MMCX connector) | Linear Technology | LTP5902IPC-IPMA |
| M1 (alt. application) | ETERNA Module (32-mote network, chip antenna) | Linear Technology | LTP5901IPC-IPRC |
| M1 (alt. application) | ETERNA Module (100-mote network, chip antenna) | Linear Technology | LTP5901IPC-IPRB |
| M1 (alt. application) | ETERNA Module (32-mote network, MMCX connector) | Linear Technology | LTP5902IPC-IPRC |
| M1 (alt. application) | ETERNA Module (100-mote network, MMCX connector) | Linear Technology | LTP5902IPC-IPRB |

Eterna-baseddesigns should adhere to the following layout-sensitiveguidelines:

- of thePCB.Exposed metalshould be avoidedin the on the top surfaceofthe matingPCB intheareawherethemodulewillbemounted.
- as used in the LTP5902. It is recommended to maintain an opening free of FR4 and any conductive material as far as practically possible to maximize the radio performance.

<!-- image -->

<!-- image -->

- The LTP5902 includes a through hole mounted MMCX connector. A sufficient opening in the mating PCB must be provided -see the LTP5902 recommended land pattern later in this document for details.
- 4 Eterna's radios can be sensitive to EMl generated by DC/DC converters.It is recommendedthat suchinductors areplaceda minimumof 2inchesfrom the radioand antenna or MMCX connector.If space constraints prevent this degree of separation, inductor selection can reduce the EMl generated. Different core materials and shapes will pot cores in ferrite or permalloy materials are small and don't radiate much energy but generally cost more than powdered iron core inductors with similar electrical characteristics.

## Eterna LTP5901 Recommended Land Pattern (Chip Antenna)

Two common practices for defining land patterns are Non Solder Mask Defined, NSMD, and Solder Mask Defined, SMD. Given the lead pitch of the LTP5901 and tolerances for metal etch are commonly more precise than solder mask deposition, the recommended practice is to use NSMD land patterns.The solder mask opening should provide sufficient margin for registration tolerance to avoid solder mask infringing on the pad, typically 60 to 75 um from theedgeof thepad andthe soldermask.

Land Pattern dimensions are illustrated in Figure 4.

LTP5901 Land Pattern (Chip Antenna)

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## Eterna LTP5902 Recommended Land Pattern (MMcX)

Two common practices for defining land patterns are Non Solder Mask Defined, NSMD, and Solder Mask Defined, SMD.Given the lead pitch of the LTP5902 and tolerances for metal etch are commonly more precise than solder mask deposition,the recommended practice is to use s   ao   u nd  a registration tolerance to avoid solder mask infringing on the pad, typically 60 to 75 um from the edge ofthe pad and the solder mask.

The LTP5902 includes 4 mechanical leads, the corresponding pads labeled M in in Figure 5, are recommended to be soldered to the carrier PCB for designs targeting high vibration applications. Recommended practice is not to connect mechanical leads to ground or any other signal on the carrier PCB.

Land Pattern dimensions are ilustrated in Figure 5.

<!-- image -->

LTP5902 Land Pattern (MMCX)

<!-- image -->

<!-- image -->

<!-- image -->

LINEAR

<!-- image -->

## Antenna ESD Considerations

The antenna pin is a particularly sensitive node for electro-static discharge (ESD) since it must performance, or other system failure. Many applications for Eterna have an exposed antenna antenna protection can substantiallyimprove ESD robustnessin harsh environments.

A radome (protective covering) made of highly resistive material may be used to prevent direct contact with the antenna and/or dissipate charge.To avoid ESD events caused by triboelectric charginggeneratedby wind passingover the antenna in dry climates, the radome design should consider bulk and surface resistivityas well as the size of the gap betweenthe antenna metal and the interior of the radome.

In general, DC-grounded antennas(the antenna and ground have a DC short)provide superior protectionto ESD events.DC-groundedantennasare highly recommendedin harsh environments.Additionally，a DC path-to-earthground should be provided whenever possible to help bleed off accumulated charge from the antenna as well as leak charge from the radome.

While these general guidelines should improve robustness to ESD events, individual

Due to the heavy duty cycling, Eterna's current consumption can change substantially over a impedance (less than 5 Ohms). Regulated supplies, however, may have difficulty in the sudden changes in current consumption (more than an order of magnitude in less than 1 μs),resulting in transient voltages on the supply co-incident with the higher current consumption of the radio operation. To ensure proper operation of the radio, a supply should be able to ramp from 250 μA to 10 mA in less than 1 μs without generating a transient greater than 200 mV. For systems with regulated supplies, consultation with Linear Technology is strongly recommended.

details.

## Voltage Supervision and Reset

Eterna includes a power-on reset to safely set its own state during power up, and includes a brown-out circuit that immediately halts flash erase cycles and interrupts flash write cycles at the next 32-bit boundary, generating an interrupt to the CPU and maintaining state for the CPU to correct should the power supply return to normal operating levels. In the interest of avoiding flash corruption, it is not considered best practice to connect the RESETn lead to a voltage supervisor or to asynchronously assert RESETn without previously suspending networkandflashactivity.

## SupplyDesign

<!-- image -->

<!-- image -->

## 2 Manufacturing Guidelines

## Reflow

Giventhat Eternamodules are assembled using either r "SAC305","Alpha OM-338 CSP"0 or SMICECOM705-GRN360" No Clean Solder Paste,careful adherence to J-STD-020t0avoid reflowing the modules during the assembly process is necessary. The solder joint quality of the "castellations" where they contact the mating gPCBshould meet IPC-A-610Acceptability of Electronic ：Assemblies，s section8.2.4Castellated Terminations.

## Solder Paste/Cleaning

"No Clean" soldering paste is strongly recommended, as it does not require cleaning following the soldering process.Cleaning the populated modules is strongly discouraged due to the potential issues that may result. Residuals under the module are difficult to remove with any cleaning process. Cleaning with water can lead to capillary effects where water is absorbed into the gap between the host board and the module, potentially resulting in combination with soldering flux residuals leading to short circuits between neighboring pads. Cleaning with alcohol or a similar organic solvent will likely flood soldering flux residuals under the shield, which is not accessible for post-washing inspection. Ultrasonic cleaning could damage the modulepermanently.

## Packaging

<!-- image -->

The LTP5901 and LTP5902 modules are MSL3, however baking is required whenpartsare packaged in individual  ESD bags.

<!-- image -->

## Trademarks

SmartMesh Industrial and Eterna are trademarks of Dust Networks,Inc.The Dust Networks logo, Dust, Dust Networks,and SmartMesh are registered trademarks of Dust Networks, Inc. The Linear logo is a registered trademark of Linear Technology Corporation. All third-party brand

ARMand Cortexaretrademarks orregistered trademarks ofARM Limited in theEUand othercountries.

## Copyright

This documentation is protected byUnited States and international copyright and other intellectual and industrial property laws.Itis solely used,copied,modified,reverse assembled,reverse compiled,reverseengineered,distributed,orredistributed in any form by any means withoutthepriorwrittenauthorizationofDustNetworks,Inc.

RESTRICTED RIGHTS:Use,duplication,or disclosure by the U.S.Government is subject to restrictions of FAR 52.227-14(g)(2)(6/87) and FAR

## Disclaimer

warranties of merchantability or fitness foraparticularpurpose.

This documentationmight includetechnicalinaccuracies or othererrors.Corrections and improvementsmightbeincorporated in newversions of thedocumentation.

Dust Networks does not assume anyliability arising out of the application or use of anyproducts or services and specifically disclaims any and all liability,includingwithoutlimitationconsequential orincidental damages.

Dust Networks products are not designed for usein life support appliances,devices,or othersystems where malfunction canreasonably be expected to result in significant personal injury to the user, or as a criticalcomponent in any life support device or system whose failure to performcanbereasonablyexpectedtocausethefailureofthelifesupportdeviceorsystem,ortoaffectitssafetyoreffectiveness.Dust Networks customers using or selling these products for use in such applications do so at their own risk and agree to fully indemnify and hold Dust Networks and its officers,employees,subsidiaries,affiliates,and distributors harmless againstall claims,costs,damages,and expenses, and reasonable attorney fees arising out of,directly orindirectly,any chim of personalinjury or death associated withsuch unintended or unauthorized use,even if such claim alleges that Dust Networks was negligent regarding the design or manufacture of its products.

Dust Networks reserves the right to make corrections,modifications,enhancements,improvements,and other changes to its products or servicesatanytimeandtodiscontinueanyproductorservicewithoutnotice.Customersshouldobtainthelatestrelevantinformationbefore placing orders and should verify that such information is current and complete. All products are sold subject to Dust Network's terms and conditionsofsalesuppliedatthetimeoforderacknowledgmentorsale.

Dust Networks does not warrant or represent that any license,either express orimplied,is granted under any Dust Networks patent right, copyright,mask work right, or other Dust Networks intellectual property right relating to any combination,machine,or process in which Dust Networks products or services are used. Information published by Dust Networks regarding third-party products or services does not constitute a license from Dust Networks to usesuchproducts or services ora warranty or endorsement thereof.Use of suchinformationmayrequire a license from a third partyunder thepatents or otherintellectual property of the third party,or a license from Dust Networks under the patents or otherintellectualpropertyofDustNetworks.

DustNetworks,Incis awhollyownedsubsidiaryof LinearTechnologyCorporation.

Dust Networks,Inc.2016.All Rights Reserved.

Document Number:

LastRevised:

040-0119EternaLTP5901 and LTP5902 Integration Guide

January11,2016

<!-- image -->