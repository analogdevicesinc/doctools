<!-- lastmod 2020-04-10 -->
<!-- image -->

## INTRODUCTION:

The effects of residual Hydrogen (H2) on GaAs pHEMT devices and other exotic materials in hermetically sealed packages are well documented by the GaAs MMIC community. This application note is intended to serve as an overview of this effect and to direct the reader to further technical resources that discuss the phenomenon in detail and provide guidance on how to mitigate this phenomenon.

## Technical Review

Many untreated hermetic microcircuit packages and packaged lids have been found to outgas Hydrogen over time. The Hydrogen typically comes from either the package base materials or the metal plated finish or finishes. Hydrogen is known to react with Platinum (Pt) and Palladium (Pd) metals used in the pHEMT Field Effect Transistor (FET) gate metal stack-up and other exotic material device chemistry. The Hydrogen reaction can result in degradation of the transistor's performance over time. The degree of reaction between the Hydrogen and Pt is dependent on the concentration of Hydrogen (Partial Pressure), the amount of exposed Pt or Pd in the gate and the ambient temperature.

Analog Devices' MMIC designs use a variety of processes, some of which use Pt or Pd in the gate structure and are therefore affected by the presence of Hydrogen.

If your design utilizes a known hydrogen sensitive device in a semi-hermetic or hermetic package, please consider using a hydrogen getter.

## Mitigating the Effects of Hydrogen

There are many industry studies and papers that propose solutions for mitigating the effects of Hydrogen on sensitive GaAs MMIC devices. Some solutions that have been proposed and are successfully used in the industry include:

1. Elimination of the source of Hydrogen through careful material selection and processing. A good reference for this solution can be found at: http://www.ors-labs.com/pdf/Hydrogen2.pdf
2. Absorption of the free Hydrogen within the package cavity with Hydrogen getter materials.

## AHEAD OF WHAT'S POSSIBLE HYDROGEN EFFECTS ON EXOTIC MATERIAL DEVICES

Version 1.1

3. Allowing the Hydrogen to escape from the package cavity by either using non-hermetic packages or 'hermetic packages' with provisions that allow the internal atmosphere to escape from the package.

## Questions

If you have any questions or concerns about ADI products and hydrogen sensitivity, please Contact ADI.

## Useful References

1. P. Schuessler and D. Feliciano-Welpe, 'The Effects of Hydrogen on Device Reliability,' Hybrid Circuit Technology, pp. 19-26, January 1991.
2. W. W. Hu, E. P. Parks, T. H. Yu, P. C. Chao, and A. W. Swanson, 'Reliability of GaAs pHEMTs under Hydrogen Containing Atmosphere,' Proceedings GaAs Integrated Circuits Symposium, pp. 247-250, 1994.
3. S. B. Adams, J. A. MacDonald, W. W. Hu, A. A. Immorlica, A. R. Reisinger, and F. W. Smith, 'Reliability of GaAs pHEMT MMICs in Hydrogen Ambients,' GaAs Reliability Workshop, Philadelphia, October 1994.
4. S. Kayali, 'Hydrogen Effects on GaAs, Status and Progress,' GaAs Reliability Workshop, San Diego, October 1995.
5. W. O. Camp Jr., R. Lasater, V. Genove, and R. Hume, 'Hydrogen Effects on Reliability of GaAs MMICs,' Proceedings GaAs Integrated Circuits Symposium, pp. 203-206, 1989.
6. W. J. Roesch, 'Accelerated Effects of Hydrogen on GaAs MESFETs,' GaAs Reliability Workshop, Philadelphia, October 1994.
7. M. J. Delaney, T. J. W. Tsey, M. Chiang, and K. K. Yu, 'Reliability of 0.25 μm GaAs MESFET MMIC Process: Results of Accelerated Lifetests and Hydrogen Exposure,' GaAs Reliability Workshop, Philadelphia, October 1994.
8. K. Decker, 'GaAs MMIC Hydrogen Degradation Study,' GaAs Reliability Workshop, Philadelphia, October 1994.
9. G. Kelley, M. Cobb, M. Welch, M. Weig, and D. Weir, 'Effects of Temperature and Concentration on Hydrogen Degradation of Pseudomorphic GaAs HEMTs,' GaAs Reliability Workshop, San Diego, October 1995.
10. P. C. Chao, M. Y. Kao, K. Nordheden, and A. W. Swanson, 'HEMT Degradation in Hydrogen Gas,' IEEE Electron Device Letters, Vol. 15, pp. 151-153, May 1994.