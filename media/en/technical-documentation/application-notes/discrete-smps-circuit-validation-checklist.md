<!-- lastmod 2022-10-10 -->
<!-- image -->

## Validation Checklist for Discrete Switch-Mode Power Supply Devices used in Remote Patient Vital Sign Monitor Applications

Figure 1: Discrete Power Supplies for Remote Patient Vital Sign Monitors

<!-- image -->

## 1.8V SMPS Circuit Validation Checklist

<!-- image -->

The following table can be used as a checklist to validate operation of the analog or digital 1.8V SMPS circuit using the MAX38640A device while connected to a biosensing circuit load.

| Step | Action | Procedure | Measurement | Need Help? |
| - | - | - | - | - |
| 1 | Check input DC power supply LP401230 LiPo Batt CR2032 Li Coin Batt | Measure voltage across Battery | Reading range: 3.0V - 4.2V 2.0V - 3.6V | Troubleshooting Instructions |
| 2 | Check input DC power supply LP401230 LiPo Batt CR2032 Li Coin Batt | Measure voltage across C IN | Reading range: 3.0V - 4.2V 2.0V - 3.6 | Troubleshooting Instructions |
| 3 | Check Vout DC level | Measure voltage across C OUT | Reading range: 1.71V - 1.89V | Troubleshooting Instructions |
| 4 |  | Measure voltage across load | Reading range: 1.71V - 1.89V | Troubleshooting Instructions |
| 5 | Check Output Noise Level | *Use differential oscilloscope probe method across Cout | Ripple Noise level should be < 20mVpp | Troubleshooting Instructions |

## 5.0V SMPS Circuit Validation Checklist

<!-- image -->

The following table can be used as a checklist to validate operation of the analog 5.0V SMPS circuit using the MAX20343H device while connected to a biosensing circuit load.

| Step | Action | Procedure | Measurement | Need help? |
| - | - | - | - | - |
| 1 | Check input DC power supply LP401230 LiPo Batt CR2032 Li Coin Batt | Measure voltage across Battery | Reading range: 3.0V - 4.2V 2.0V - 3.6 | Troubleshooting Instructions |
| 2 | Check input DC power supply LP401230 LiPo Batt CR2032 Li Coin Batt | Measure voltage across C IN | Reading range: 3.0V - 4.2V 2.0V - 3.6 | Troubleshooting Instructions |
| 3 | Check Vout DC level | Measure voltage across C OUT | Reading range: 4.75V - 5.25V | Troubleshooting Instructions |
| 4 | Check Vout DC level | Measure voltage across load | Reading range: 4.75V - 5.25V | Troubleshooting Instructions |
| 5 | Check Output Noise Level | *Use differential oscilloscope probe method across Cout | Ripple Noise level should be < 20mVpp | Troubleshooting Instructions |