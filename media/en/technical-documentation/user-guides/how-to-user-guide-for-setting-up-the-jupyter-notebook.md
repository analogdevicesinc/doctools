<!-- lastmod 2022-11-18 -->
<!-- image -->

## How to: User Guide for Setting Up the Jupyter Notebook

Abstract

A step-by-step guide to use the Jupyter Notebook environment to explore the capabilities of the DS28C50 device.

## 1. Install python 3.8.

## 2. Install the 'virtualenv' package:

In the terminal, type the command: py -m pip install virtualenv.

<!-- image -->

## 3. Install the jupyter notebook:

Type the command: py -m pip install notebook.

<!-- image -->

## 4. Create and go to the project directory (named here as: example\_proj) .

cd example\_proj

<!-- image -->

## 5. Put the jupyter notebook files in the project directory.

<!-- image -->

## 6. Create the virtual environment with the following command:

py -m virtualenv -p &lt;path to python exe&gt;  &lt;environment name &gt;

NOTE: If only python 3.8 is installed and the option to include it in the PATH is selected, omit the -p path argument and &lt;path to python exe&gt;. Otherwise, include the -p and the path to its location (e.g., C:\Users\&lt;user name&gt;\AppData\Local\Programs\Python\Python3832\python.exe).

<!-- image -->

## 7. Activate the virtual environment with the following command:

&lt;environment name&gt;\Scripts\activate

<!-- image -->

8. Install 'ipykernal' to use the virtual environment with the jupyter notebook. Run the following commands:

pip install ipykernel

<!-- image -->

## 9. Install the required modules.

pip install -r requirements.txt

<!-- image -->

## 10. Double click the. ipynb file to run the jupyter notebook.

Windows  may  ask  what  to  open  the  file  with.  Use  jupyter-notebook.exe.  found  in: C:\Users\&lt;user name&gt;\AppData\Local\Programs\Python\PythonNN\Scripts

It opens in the web browser:

<!-- image -->

## 11. Select the environment kernel:

Kernel → Change kernel → example\_proj\_env

<!-- image -->

## For future access: Use the DS28C50\_SymmetricAuth.ipynb file and change the kernel as shown in step 11.

<!-- image -->

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 03/21 | Initial release | - |

©2021  by  Maxim  Integrated  Products,  Inc.  All  rights  reserved.  Information  in  this  publication  concerning  the  devices, applications, or technology described is intended to suggest possible uses and may be superseded. MAXIM INTEGRATED PRODUCTS, INC. DOES NOT ASSUME LIABILITY FOR OR PROVIDE A REPRESENTATION OF ACCURACY OF THE INFORMATION, DEVICES, OR TECHNOLOGY DESCRIBED IN THIS DOCUMENT. MAXIM ALSO DOES NOT ASSUME LIABILITY FOR INTELLECTUAL PROPERTY INFRINGEMENT RELATED IN ANY MANNER TO USE OF INFORMATION, DEVICES, OR TECHNOLOGY DESCRIBED HEREIN OR OTHERWISE. The information contained within this document has been verified according to the general principles of electrical and mechanical engineering or registered trademarks of Maxim Integrated Products, Inc. All other product or service names are the property of their respective owners.