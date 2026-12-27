<!-- lastmod 2026-03-02 -->
<!-- image -->

## GENERAL DESCRIPTION

Battery Cave is a web-based tool for creating and tracking characterization requests and performing model gauge simulations. It can be accessed at https://batterycave.app.analog.com/ . Users must sign in to the myAnalog account to have access. If the user does not already have a myAnalog account, create one and inform the Analog Devices field application engineer (FAE). The Analog Devices team then provides access to the tool.

## FEATURES

- Battery Characterization
- o Create characterization requests
- o Track caracterization requests
- o Provides access to performance reports and the model INI file.
- Battery Cave Simulator
- o Evaluate fuel gauge performance for custom battery cycling data.
- o Visualize performance with INI files delivered from ADI characterization or a custom INI file modified by the customer.
- o Note: This simulator feature currently supports only a limited Part numbers. The FAE is to be contacted to verify the availability of support for the specified part number.

## HOW TO ACCESS THE TOOL

- A myAnalog account is required to access Battery Cave.
- Go to https://batterycave.app.analog.com/ and log in using the myAnalog account.
- Clicking 'Log in' using myAnalog redirects to the myAnalog landing page.
- Enter the login credentials, or select Register with email if there is no account.

## UG-2369

Battery Cave User Guide

<!-- image -->

<!-- image -->

## 1. BATTERY CHARACTERIZATION REQUESTS

## 1.1 Characterization Project Flow Diagram

<!-- image -->

## 1.2 Create Characterization Requests

1. To initiate a new characterization request, click Request New Project located in the top-right corner of the website.
2. Once the tool is accessed, all projects associated with the current user are displayed on the projects dashboard. The project's dashboard displays information about all projects created in Battery Cave, including their current status.
3. In the Create New Request section, enter the following details:
4. o Project Name
5. o Device Integrated Circuit : Select the device to be used for characterization.
6. o FAE Name
7. o After verifying all details, click Confirm to proceed.
8. o Note
9. :  Where an FAE is not assigned, a ticket must be created on the ADI Technical Support website:

<!-- image -->

https://support.analog.com/en-US/technical-support/create-case-techsupport/

<!-- image -->

4. On the next page, enter the required Project Details . Ensure all mandatory fields are completed to proceed. Click Next to continue. To save progress and return later, use the Save option.
- Design Freeze date must be at least 8 weeks from the day the project is created to allow enough time for the characterization to be completed.
5. The following section requests Battery Details . Ensure all mandatory fields are filled in.
- Protection Voltage is the minimum voltage specified by the manufacturer at which the protection circuit trips to prevent any damage to the battery.

<!-- image -->

<!-- image -->

6. The Discharging section contains mandatory fields that must be completed:
- System Shutdown Voltage: This is equivalent to the VEmpty voltage, at which the fuel gauge indicates 0% state of charge (SOC). It is recommended that this value be greater than or equal to the lowest operating voltage of the system.
- Discharge Stop Voltage : This is the voltage at which the characterization discharge should terminate. It is recommended to set this value at least 0.2V below the shutdown voltage and above the protection voltage.
- Note : The RunTime x Load is approximately equal to Battery Capacity. For Example: Standby Runtime x Standby Load = Battery capacity Typical Runtime x Typical Load = Battery capacity and Minimum Runtime x Maximum Load = Battery capacity The minimum supported discharge rate is C/25.
7. In the Charging section, provide the following application-specific parameters:
- Charge Voltage: Specify the charge voltage used by the application.
- Charge Current: Enter the maximum current supplied by the charger to the battery.
- Termination Current: Specify the charge termination current for the application.

<!-- image -->

<!-- image -->

8. Enter any additional details or comments in the Notes section.
9. Click Go to Summary Page to review and confirm all project details before submitting the request. Use the Edit button to make any necessary changes.
10. After the request is submitted, the project status updates to Awaiting Approval . The Analog Devices FAE reviews the submitted form. If all required information is complete and accurate, the request is approved. If additional details are needed or any information is unclear, the form is returned to the customer for revision. The customer is notified when the request is sent back for further review.

<!-- image -->

<!-- image -->

<!-- image -->

11. If the FAE edits the request and sends it back for customer review, the project status updates to Action Required . Click Edit Request to view each section and review the changes made by the FAE.

<!-- image -->

12. Edits made by the FAE are highlighted within each section. The customer can review these changes, confirm them, or make additional edits, as needed. Once finalized, click Submit to send the updated request.
13. Once the FAE approves the request, the project status updates to Approved , and a project number is assigned. This number appears in the Project section.
3. It is recommended to label the battery packs with this project number to ensure proper identification during shipment to Analog Devices.

<!-- image -->

<!-- image -->

## 1.3 Track Characterization Request

1. To view the shipping address, select the project and click Confirm Shipping .
2. After shipping the batteries, update the tool by selecting Confirm Shipping . Enter the delivery provider's details and tracking information for the battery packs. Any supplementary information can be added in the Notes section.

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

3. Click the Progress tab to view the current project status.
4. Once the lab engineer initiates the characterization process and updates the project status, the system reflects the status as Characterizing .

<!-- image -->

The standard turnaround time for delivering the Model.INI file and the Performance Report is approximately six to seven weeks from the date the project is approved, and Analog Devices receives the battery samples. This duration may be extended if the customer specifies special requirements, such as custom load profiles or temperature conditions.

<!-- image -->

5. Once the characterization and analysis are complete, the user is notified after the performance report and INI files are uploaded. The Progress tab then shows the status as Done, and the Files tab provides access to download the performance report and the custom model INI files.

<!-- image -->

## REVISION HISTORY

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 12/25 | Initial release | - |

## NOTES

ALL  INFORMATION  CONTAINED  HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT  REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY RESULT FROM ITS USE. SPECIFICATIONS ARE SUBJECT TO CHANGE WITHOUT NOTICE. NO LICENCE, EITHER EXPRESSED OR IMPLIED, IS  GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING  TO  ANY  COMBINATION,  MACHINE,  OR  PROCESS,  IN  WHICH  ADI  PRODUCTS  OR  SERVICES  ARE  USED.  TRADEMARKS  AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.