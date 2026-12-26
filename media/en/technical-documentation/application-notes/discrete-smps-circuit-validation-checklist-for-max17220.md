<!-- lastmod 2022-10-10 -->
<!-- image -->

## Validation Checklist for Discrete Switch-Mode Power Supply Devices used in Remote Patient Vital Sign Monitor Applications

Figure 1: Discrete Power Supplies for Remote Patient Vital Sign Monitors

<!-- image -->

## SMPS Circuit Validation Checklist

Please use the following table and associated links to quickly access the Validation Checklist of interest.

| Output Voltage | Input Power | Battery Types | SMPS Circuit | Link to Checklist |
| - | - | - | - | - |
| 1.8V | 2.0V - 4.2V Batteries | Li Ion (Primary Cell) LiPo (Secondary Cell) | MAX38640A | 1.8V SMPS Circuit Validation Checklist using 2.0V - 4.2V Batteries |
| 1.8V | 1.0V - 1.7V Batteries | Zn Air (Primary Cell) Ag Oxide (Primary Cell) | MAX17220 | 1.8V SMPS Circuit Validation Checklist using 1.0V - 1.7V Batteries |
| 5.0V | 2.0V - 4.2V Batteries | Li Ion (Primary Cell) LiPo (Secondary Cell) | MAX20343H | 5.0V SMPS Circuit Validation Checklist |

## 1.8V SMPS Circuit Validation Checklist using 2.0V -4.2V Batteries

<!-- image -->

The following table can be used as a checklist to validate operation of the analog or digital 1.8V SMPS circuit using the MAX38640A device while connected to a biosensing circuit load.

| Step | Action | Procedure | Measurement | Need Help? |
| - | - | - | - | - |
| 1 | Check input DC power supply LP401230 LiPo Batt CR2032 Li Coin Batt | Measure voltage across Battery | Reading range: 3.0V - 4.2V 2.0V - 3.6V | Troubleshooting Instructions |
| 2 | Check input DC power supply LP401230 LiPo Batt CR2032 Li Coin Batt | Measure voltage across C IN | Reading range: 3.0V - 4.2V 2.0V - 3.6 | Troubleshooting Instructions |
| 3 | Check V OUT DC level | Measure voltage across C OUT | Reading range: 1.71V - 1.89V | Troubleshooting Instructions |
| 4 |  | Measure voltage across load | Reading range: 1.71V - 1.89V | Troubleshooting Instructions |
| 5 | Check Output Noise Level | *Use differential oscilloscope probe method across C OUT | Ripple Noise level should be < 30mVpp | Troubleshooting Instructions |

## 1.8V SMPS Circuit Validation Checklist using 1.0V -1.7V Batteries

<!-- image -->

The following table can be used as a checklist to validate operation of the analog or digital 1.8V SMPS circuit using the MAX17220 device while connected to a biosensing circuit load.

| Step | Action | Procedure | Measurement | Need Help? |
| - | - | - | - | - |
| 1 | Check input DC power supply SR44: Ag Oxide Batt 312: Zinc Air Batt | Measure voltage across Battery | Reading range: 1.2V - 1.6V 1.3V - 1.7V | Troubleshooting Instructions |
| 2 | Check input DC power supply SR44: Ag Oxide Batt 312: Zinc Air Batt | Measure voltage across C 1 | Reading range: 1.2V - 1.6V 1.3V - 1.7V | Troubleshooting Instructions |
| 3 | Check V OUT DC level | Measure voltage across C OUT | Reading range: 1.71V - 1.89V | Troubleshooting Instructions |
| 4 |  | Measure voltage across load | Reading range: 1.71V - 1.89V | Troubleshooting Instructions |
| 5 | Check Output Noise Level | *Use differential oscilloscope probe method across C OUT | Ripple Noise level should be < 30mVpp | Troubleshooting Instructions |

## 5.0V SMPS Circuit Validation Checklist

<!-- image -->

The following table can be used as a checklist to validate operation of the analog 5.0V SMPS circuit using the MAX20343H device while connected to a biosensing circuit load.

| Action | Procedure | Measurement | Need help? |
| - | - | - | - |

| Step |  |  |  |  |
| - | - | - | - | - |
| 1 | Check input DC power supply LP401230 LiPo Batt CR2032 Li Coin Batt | Measure voltage across Battery | Reading range: 3.0V - 4.2V 2.0V - 3.6 | Troubleshooting Instructions |
| 2 | Check input DC power supply LP401230 LiPo Batt CR2032 Li Coin Batt | Measure voltage across C IN | Reading range: 3.0V - 4.2V 2.0V - 3.6 | Troubleshooting Instructions |
| 3 | Check V OUT DC level | Measure voltage across C OUT | Reading range: 4.75V - 5.25V | Troubleshooting Instructions |
| 4 | Check V OUT DC level | Measure voltage across load | Reading range: 4.75V - 5.25V | Troubleshooting Instructions |
| 5 | Check Output Noise Level | *Use differential oscilloscope probe method across C OUT | Ripple Noise level should be < 30mVpp | Troubleshooting Instructions |