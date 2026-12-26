<!-- lastmod 2018-03-19 -->
<!-- image -->

June 1988

## A Simple Method of Designing Multiple Order All Pole Bandpass Filters by Cascading 2nd Order Sections

Nello Sevastopoulos Richard Markell

## INTRODUCTION

Filter design, be it active, passive, or switched capacitor , is traditionally a mathematically intensive pursuit. There are many architectures and design methods to choose from. T wo methods of high order bandpass filter design are  discussed  herein.  These  methods  allow  the  filter designer  to  simplify  the  mathematical  design  process and  allow  L TC's  switched  capacitor  filters  (L TC ® 1059, LTC1060, LTC1061,LTC1064) to be utilized as high quality bandpass filters.

The first method consists of the traditional cascading of non-identical 2nd order bandpass sections to form the familiar  Butterworth  and  Chebyshev  bandpass  filters. The second method consists of cascading identical 2nd order bandpass sections. This approach, although 'nontextbook,'  enables  the  hardware  to  be  simple  and  the mathematics  to  be  straightforward.  Both  methods  will be described here.

AN27A is the first of a series of application notes from LTC concerning our universal filter family. Additional notes in the series will discuss notch, lowpass and highpass filters implemented with the universal switched capacitor filter . An addition to this note will extend the treatment of bandpass filters to the elliptic or Cauer forms.

This note will first present a finished design example and proceed to  present  the  design  methodology,  which  relies  on tabular  simplification  of  traditional  filter  design  techniques.

<!-- image -->

## DESIGNING BANDPASS FILTERS

Table 1 was developed to enable anyone to design Butterworth bandpass filters. We will discuss the tables in more detail later in this paper , but let's first design a filter .

## EXAMPLE 1-DESIGN

A 4th order 2kHz Butterworth bandpass filter with a -3dB bandwidth equal to 200Hz is required as shown in Figure 1.

Noting that (f oBP /BW) = 10/1 we can go directly to Table 1 for  our  normalized  center  frequencies.  From  Table  1 under 4th order Butterworth bandpass filters, we go to (f oBP /BW) = 10.

L , L T , L TC, L TM, Linear Technology and the Linear logo are registered trademarks of Linear Technology Corporation. All other trademarks are the property of their respective owners.

Figure 1. 4th Order Butterworth BP Filter , f oPB  = 2kHz

<!-- image -->

an28f

## Application Note 27A

We find f o1  = 0.965 and f o2  = 1.036 (both normalized to f oBP  = 1). To find our desired actual center frequencies, we must multiply by f oBP  = 2kHz to obtain f o1  = 1.930kHz and f o2  = 2.072kHz.

The Qs are Q 1  = Q 2  = 14.2 which is read directly from Table 1. Also available from the table is K, which is the product of each individual bandpass gain H oBP . To put it another way, the value of K is the gain required to make the gain, H, of the overall filter equal to 1 at f oBP . Our filter parameters are highlighted in the following table:

| f oBP | f o1 | f o2 | Qs | K |
| - | - | - | - | - |
| 2kHz | 1.93kHz | 2.072kHz | Q1 = Q2 = 14.2 | 2.03 |

## HARDWARE IMPLEMENTATION

Universal switched capacitor filters are simple to implement. A bandpass filter can be built from the traditional state-variable filter topology. Figure 2 shows this topology for  both  switched  capacitor  and  active  operational  amplifier implementations. Our example requires four resistors for each 2nd order section. So eight resistors are required to build our filter .

We  start  with  two  2nd  order  sections  (1  LTC1060, 2/3 LTC1061 or 1/2 LTC1064), Figure 3.

We associate resistors as belonging to 2nd order sections, so R1x belongs to the x section. Thus R12, R22, R33 and R42 all belong to the second of two 2nd order sections in our example.

Our requirements are shown in the following table:

| SECTION 1 | SECTION 2 |
| - | - |
| f o1 = 1.93kHz Q1 = 14.2 H oBP1 = 1 | f o2 = 2.072kHz Q2 = 14.2 H oBP2 = 2.03 |

Note that H oBP1 × H oBP2  = K and this is the reason for choosing H oBP2  = 2.03.

<!-- formula-not-decoded -->

so we will tie the 50/100/Hold pin on the SCF chip to V+, generally (5V to 7V). We choose 100kHz as our clock and calculate  resistor  values.  Choosing  the  nearest  1%  resistor values we can implement the filter using Figure 3's topology and the resistor values listed below.

| R11 = 147k | R12 = 71.5k |
| - | - |
| R21 = 10k | R22 = 10.7k |
| R31 = 147k | R32 = 147k |
| R41 = 10.7k | R42 = 10k |

Our design is now complete. We have only to generate a TTL or CMOS compatible clock at 100kHz, which we feed to the clock pin of the switched capacitor filter , and we should be 'on the air .'

<!-- image -->

MODE 3

Figure 2. Switched Capacitor vs Active RC State Variable Topology

an28f

<!-- image -->

Figure 3. T wo 2nd Order Sections Cascaded to Form 4th Order BP Filiter

<!-- image -->

## DESIGNING BANDPASS FILTERS-THEORY BEHIND THE DESIGN

Traditionally,  bandpass  filters  have  been  designed  by  laborious calculations requiring some time to complete. At the present time programs for various personal or laboratory computers are often used. In either case, no small amount of time and/or money is involved to evaluate, and later test, a filter design.

Many designers have inquired as to the feasibility of cascading 2nd order bandpass sections of relatively low Q to obtain more selective, higher Q, filters. This approach is ideally suited to the L TC family of switched capacitor filters (LTC1059, LTC1060, LTC1061 and LTC1064). The clock to center frequency ratio accuracy of a typical 'Mode 1' design with non 'A' parts is better than 1% in a design that simply requires three resistors of 1% tolerance or better . Also, no expensive high precision film capacitors are required as in the active op amp state variable design.

We present here  an  approach  for  designing  bandpass  filters using the LTC1059, LTC1060, LTC1061 or the LTC1064 which many designers have 'on the air' in days instead of weeks.

## CASCADING IDENTICAL 2ND ORDER BANDPASS SECTIONS

When we want to detect single frequency tones and simultaneously reject signals in close proximity, simple 2nd order bandpass filters often do the job. However , there are cases where a 2nd order section cannot be implemented with the required characteristics (generally the Qs are too high).  We  wish  to  explore  here  the  use  of  cascaded  identical 2nd order sections for building high Q bandpass filters.

<!-- image -->

For a 2nd order bandpass filter

<!-- formula-not-decoded -->

Where Q is the required filter quality factor

f  is  the frequency where the filter should have gain, G, expressed in Volts/V .

f o  is at the filter center frequency. Unity gain is assumed at f o .

## EXAMPLE 2-DESIGN

We wish to design a 2nd order BP filter to pass 150Hz and to attenuate 60Hz by 50dB. The required Q may be calculated from Equation (1):

<!-- formula-not-decoded -->

This very high Q dictates a -3dB bandwidth of 1Hz.

Although  the  universal  switched  capacitor  filters  can realize such high Qs, their guaranteed center frequency accuracy of ±0.3%, although impressive, is not enough to pass the 150Hz signal without gain error . According to the

an28f previous equation, the gain at 150Hz will be 1 ±26%; the rejection, however , at 60Hz will remain at -50dB. The gain inaccuracy can be corrected by tuning resistor R4 when mode 3, Figure 2, is used. Also, if only detection of the signal is sought, the gain inaccuracy could be acceptable.

This  high  Q  problem  can  be  solved  by  cascading  two  identical 2nd order bandpass sections. To achieve a gain, G, at frequency f the required Q of each 2nd order section is:

<!-- formula-not-decoded -->

The gain at each bandpass section is assumed unity.

In order to obtain 50dB attenuation at 60Hz, and still pass 150Hz, we will use two identical 2nd order sections.

We can calculate the required Q for each of two 2nd order sections from Equation (2):

<!-- formula-not-decoded -->

With two identical 2nd order sections each with a potential error in center frequency, f o , of ±0.3% the gain error at 150Hz is 1 ±0.26%. If lower cost (non 'A' versions of LTC1060 and LTC1064) 2nd order bandpass sections are used with an fo tolerance of ±0.8%, the gain error at 150Hz is 1 ±1.8%! The benefits of lower Q sections are therefore obvious.

## HARDWARE IMPLEMENTATION

## Mode 1 Operation of LTC1060, LTC1061, LTC1064

As previously discussed, we associate resistors with each 2nd order section, so R1x belongs to x section. Thus R12, R22 and R23 belong to the second of the two 2nd order sections, Figure 4.

Each section has the same requirements as shown:

<!-- formula-not-decoded -->

Note that we could get gain out of our BP filter structure by letting the product of the H oBP  terms be &gt;1 (within the performance limits of the filter itself).

For our example using the LTC1060 we will use f o1  = f o2 = f CLK /100. So we input a 15kHz clock and tie the 50/100/ Hold pin to mid-supplies (ground for ±5V supplies).

We can implement this filter using the two sections of an LTC1060 filter operated in mode 1. Mode 1 is the fastest operating  mode  of  the  switched  capacitor  filters.  It  provides Lowpass, Bandpass and Notch outputs.

Each  2nd  order  section  will  perform  approximately  as shown in Figure 5, curve (a).

Implementation in mode 1 is simple as only three resistors are required per section. Since we are cascading identical sections, the calculations are also simple.

<!-- image -->

Figure 4. LTC1060 as BP Filter Operating in Mode 1

<!-- image -->

We can calculate the resistor values from the indicated formulas and then choose 1% values. (Note that we let our minimum value be 20k.) The required values are:

R11 = R12 = 169k

R21 = R22 = 20k

R31 = R32 = 169k

Our design is complete. The performance of two 2nd order sections cascaded versus one 2nd order section is shown in Figure 5, curve (b). We must, however , generate a TTL or CMOS clock at 15kHz to operate the filter .

## Mode 2 Operation of LTC1060 Family

Suppose that we have no 15kHz clock source readily available. We can use what is referred to as mode 2, which allows the input clock frequency to be less than 50:1 or

<!-- image -->

Figure 5. Cascading T wo 2nd Order BP Sections for Higher Q Response

<!-- image -->

Figure 6. LTC1060 as BP Filter Operating in Mode 2

<!-- image -->

100:1 [f CLK /f o  = 50 or 100]. This still depends on the connection of the 50/100/Hold pin.

If we wish to operate our previous filter from a television crystal at 14.318MHz we could divide this frequency by 1000 to give us a clock of 14.318kHz. We could then set up our mode 2 filter as shown in Figure 6.

We can calculate the resistor values from the formulas shown and then choose 1% values. The required  values  are:

R11, R12 = 162k

R21, R22 = 20k

R31, R32 = 162k

R41, R42 = 205k

## CASCADING MORE THAN TWO IDENTICAL 2ND ORDER BP SECTIONS

If more than two identical bandpass sections (2nd order) are  cascaded,  the  required  Q  of  each  section  may  be shown to be:

<!-- formula-not-decoded -->

where Q, G, f and f o  are as previously defined and n = the number of cascaded 2nd order sections.

an28f

## Application Note 27A

The equivalent Q of the overall bandpass filter is then:

<!-- formula-not-decoded -->

Figure 7 shows the passband curves for Q = 2 cascaded bandpass sections where n is the number of 2nd order sections cascaded.

The benefits can be seen for two and three cascaded sections. Cascading four or more sections increases the Q, but not as rapidly. Nevertheless for designers requiring high Q bandpass filters cascading identical sections is a very real option considering the simplicity.

## SIMPLE 2ND ORDER BANDPASS FILTERS

## Gain and Phase Relations

The bandpass output of each 2nd order filter section of the LTC1059, LTC1060, LTC1061 and LTC1064, closely approximates the gain and phase response of an ideal 'textbook' filter .

<!-- formula-not-decoded -->

HoBP  =  the  maximum  voltage  gain  of  the  filter

  G = filter gain in Volts/V f 0  = the filter's center frequency Q = the quality coefficient of the filter occurring at f O f o Q = -3dB bandwidth of the filter

Figure 8 illustrates the above definitions. Figure 9 illustrates the bandpass gain, G, for various values of Q. This figure is very useful for estimating the filter attenuation when several identical 2nd order bandpass filters are cascaded. High Qs make the filter more selective, and at the same time, more noisy and more difficult to realize. Qs in excess of 100 can be easily realized with the universal switched capacitor filters, L TC1059, L TC1060, LTC1061  and  LTC1064,  and  still  maintain  low  center frequency and Q drift, but for system considerations, this may not be practical.

Figure 7. Frequency Response of n Cascaded Identical 2nd Order Bandpass Sections

<!-- image -->

Figure 8. Bandpass Filter Parameters

<!-- image -->

Figure 9. Bandpass Gain as a Function of Q

<!-- image -->

an28f The phase shift, φ , of a 2nd order bandpass filter is:

<!-- image -->

<!-- formula-not-decoded -->

The phase shift at f o  is 0° or , if the filter is inverting, it  is  -180°. All the bandpass outputs of the L TC1059, LTC1060,  LTC1061  and  LTC1064  universal  filters  are inverting. The phase shift, especially in the vicinity of f o , depends on the value of Q, see Figure 10. By the same argument, the phase shift at a given frequency varies from device to device due to the fo tolerance. This is true especially for high Qs and in the vicinity of f o . For instance, an L TC1059A, 2nd order universal filter , has a guaranteed initial center frequency tolerance of ±0.3%. The ideal phase shift at the ideal fo should be -180°. With a Q of 20, and without trimming, the worst-case phase shift at the ideal f o  will be -180° ±6.8°. With a Q of 5 the phase shift tolerance becomes -180° ±1.7°. These are important considerations when bandpass filters are used in multichannel systems where phase matching is required. By way of comparison, a state variable active bandpass filter  built  with  1%  resistors  and  1%  capacitors may have center frequency variation of ±2% resulting in phase variations of ±2% resulting in phase variations of ±33.8° for Q = 20 and ±11.4° for Q = 5.

## Constant Q Versus Constant BW

The bandpass outputs of  the  universal  filters  are  'constant Q.' For instance, a 2nd order bandpass filter operating in mode 1 with a 100kHz clock (see LTC1060 data sheet) ideally has a 1kHz or 2kHz center frequency, and a -3dB bandwidth equal to (f o /Q).  When the clock frequency varies,  the  center  frequency  and  bandwidth  will  vary at the same rate. In a constant bandwidth filter , when the center frequency varies, the Q varies accordingly to maintain a constant (f o /Q) ratio. A constant bandwidth BP filter could be implemented using 2nd order switched capacitor filters  but  this  is  beyond  the  scope  of  this  paper .

<!-- image -->

Figure 10. Phase Shift, φ , of a 2nd Order BP Filter Section (LTC1059, 1/2 LTC1060, 1/3 LTC1061)

<!-- image -->

an28f

## Using The Tables

Tables  1  through  4  were  derived  from  textbook  filter  theory. They can be easily  applied  to  the  L TC  filter  family  (L TC1059, LTC1060, LTC1061 and LTC1064) if  the  Qs  are  kept  relatively low (&lt;20) and the tuning resistors are at least 1% tolerance. These lower Q designs provide almost textbook BP filter performance using LTC's switched capacitor filters. For higher Q implementations, tuning should be avoided and the 'A' versions of the L TC1059, LTC1060, LTC1061 or L TC1064 should be specified. Also, resistor tolerances of better than 1% are a necessity.

Table 1 may be used to find pole positions and Qs for Butterworth  bandpass  filters.  It  should  be  noted  that the  bandpass  filters  in  these  tables  are  geometrically symmetrical  about  their  center  frequencies,  f o BP .  Any frequency,f 3 , as shown in Figure 11 has its geometrical counterpart f 4  such that:

<!-- formula-not-decoded -->

Additionally,  Table  1  illustrates  the  attenuation  at  the frequencies f 3 , f 5 , f 7  and f 9 , which correspond to bandwidths 2, 3, 4 and 5 times the passband (see Figure 11). These values allow the user to get a good estimate of filter selectivity,

An important approximation can be made for not only the Butterworth filters in Table 1, but also for the Chebyshev filter Tables 2, 3 and 4. T reating Figure 11 (or Figure 12) as a generalized bandpass filter , the two corner frequencies f 2 and f 1  can be seen to be nearly arithmetically symmetrical with respect to f oBP  provided that:

<!-- formula-not-decoded -->

Under this condition, for either Butterworth or Chebyshev bandpass filters:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

This is true for any bandwidth, BW , and any set of frequencies. The tables can now be arithmetically scaled as illustrated.

Figure 11. Generalized Bandpass Butterworth Response (See Table 1)

<!-- image -->

Figure 12. Generalized 4th, 6th, and 8th Order Chebyshev Bandpass Filter with 2dB Passband Ripple (A MAX )

<!-- image -->

an28f

<!-- image -->

Table 1. Butterworth Bandpass Filters Normalized to f oBP  = 1

<!-- image -->

## Application Note 27A

| GAIN AT f 9 (dB)-A5 | -28.0 | -28.0 | -28.0 | -28.0 | -28.0 | -28.0 |  | -41.9 -41.9 -41.9 | -41.9 | -41.9 | -41.9 | -55.8 -55.8 -55.8 | -55.8 | -55.8 |  |  |  | -55.8 |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| f 9 (Hz) | 0.193 | 0.351 0.469 |  | 0.618 | 0.781 |  | 0.883 | 0.193 0.351 | 0.469 0.618 | 0.781 | 0.883 | 0.193 0.351 | 0.469 0.618 |  |  | 0.781 | 0.883 |  |
| GAIN AT f 7 (dB)-A4 | -24.0 | -24.0 | -24.0 | -24.0 | -24.0 | -24.0 |  | -36.1 -36.1 | -36.1 -36.1 | -36.1 | -36.1 | -48.1 -48.1 | -48.1 | -48.1 |  | -48.1 | -48.1 |  |
| f 7 (dB) | 0.236 | 0.414 | 0.535 | 0.677 | 0.820 | 0.905 |  | 0.236 0.414 | 0.535 0.677 0.820 | 0.905 |  | 0.236 0.414 | 0.535 0.677 |  |  | 0.820 | 0.905 |  |
| GAIN AT f 5 (dB)-A3 | -19.1 | -19.1 | -19.1 | -19.1 | -19.1 | -19.1 |  | -28.6 -28.6 | -28.6 -28.6 | -28.6 | -28.6 | -38.0 -38.0 | -38.0 | -38.0 | -38.0 |  | -38.0 |  |
| f 5 (Hz) | 0.303 | 0.500 | 0.618 | 0.744 | 0.861 | 0.928 |  | 0.303 0.500 | 0.618 0.744 | 0.861 | 0.928 | 0.303 | 0.500 0.618 | 0.744 |  | 0.861 | 0.928 |  |
| GAIN AT f 3 (dB)-A2 | -12.3 | -12.3 | -12.3 | -12.3 | -12.3 | -12.3 |  | -18.2 -18.2 | -18.2 -18.2 | -18.2 | -18.2 | -24.0 | -24.0 | -24.0 -24.0 |  | -24.0 | -24.0 |  |
| f 3 (Hz) | 0.414 | 0.618 | 0.721 | 0.820 | 0.905 | 0.951 |  | 0.414 0.618 | 0.721 0.820 |  | 0.905 0.951 | 0.414 | 0.618 0.721 | 0.820 |  | 0.905 | 0.951 |  |
| f 1 (Hz) | 0.500 | 0.781 | 0.847 | 0.905 | 0.951 | 0.975 |  | 0.500 0.781 | 0.847 0.905 |  | 0.951 0.975 | 0.500 0.781 | 0.847 | 0.905 |  | 0.951 | 0.975 |  |
| K | 2.28 | 2.07 | 2.07 | 2.04 | 2.03 | 2.03 |  | 4.79 4.18 | 4.07 4.03 |  | 4.01 4.00 | 10.14 | 8.48 8.15 | 8.05 |  | 8.00 | 8.00 |  |
| (BW) |  |  |  |  |  |  |  | 1.0 2.0 | 3.0 | 5.0 10.0 | 20.0 | Q3 = Q4 2.9 5.4 |  | 7.9 | 13.1 | 26.2 | 52.3 |  |
| Q1 = Q2 -3dB Bandwidth | 1.5 | 2.9 | 4.3 | 7.1 | 14.2 | 28.3 |  | 2.2 4.1 | 6.1 10.0 |  | 20.0 40.0 | 1.1 | 2.2 | 3.3 | 5.4 | 10.8 | 21.6 |  |
| f -3dB (Hz) = 1, and | 2.000 | 1.281 | 1.180 | 1.105 | 1.051 | 1.025 |  | 2.000 1.281 | 1.180 | 1.105 | 1.051 1.025 | 2.000 | 1.281 | 1.180 | 1.105 | 1.051 | 1.025 |  |
| f -3dB (Hz) Frequency, f oBP | 0.500 | 0.781 | 0.847 | 0.905 | 0.951 | 0.975 |  | 0.500 0.781 | 0.847 | 0.905 | 0.951 0.975 | 0.500 | 0.781 | 0.847 | 0.905 | 0.951 | 0.975 |  |
| f o4 (Hz) Center |  |  |  |  |  |  |  |  |  |  |  | 1.574 | 1.259 | 1.166 1.097 |  | 1.047 | 1.023 |  |
| f o3 (Hz) to its |  |  |  |  | 1.036 | 1.018 |  | 1.000 1.000 | 1.000 | 1.000 1.000 | 1.000 | 0.636 | 0.795 |  | 0.858 | 0.912 | 0.955 0.977 |  |
| f o2 (Hz) Filter Normalized | 1.442 | 1.195 | 0.885 1.125 | 1.073 |  |  |  | 1.539 1.242 | 1.155 1.091 | 1.044 1.022 | 0.958 0.979 | 1.237 1.103 |  | 1.066 | 1.039 | 1.019 | 1.010 |  |
| f o1 (Hz) Bandpass | 0.693 | 0.836 |  | 0.932 | 0.965 | 0.982 |  | 0.650 0.805 | 0.866 0.917 |  |  | 0.809 | 0.907 | 0.938 0.962 |  | 0.981 | 0.990 |  |
| f oBP /BW (Hz) Butterworth | 1 | 2 | 3 | 5 | 10 | 20 |  | 1 2 | 3 5 |  | 10 20 | 1 | 2 | 3 | 5 |  | 20 |  |
| f oBP (Hz) | 1 | 1 | 1 | 1 | 1 | 1 |  | 1 | 1 | 1 | 1 | 1 | 1 | 1 |  |  |  |  |
| 4th Order |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 10 |  |
|  |  |  |  |  |  |  |  | 1 | 1 |  |  |  |  |  |  |  |  |  |

an28f

## Application Note 27A

GAIN AT

GAIN AT

GAIN AT

GAIN AT

f 9  (dB)-A5

9  (Hz)

f

f 7  (dB)-A4

7  (Hz)

f

f 5  (dB)-A3

5  (Hz)

f

f 3  (dB)-A2

3  (Hz)

f

1  (Hz)

f

K

Q1 = Q2

-3dB  (Hz)

f

-3dB  (Hz)

f

oBP /BW 2 ** (Hz)

f

o2  (Hz)

f

o1  (Hz)

f

oBP /BW 1 * (Hz)

f

oBP  (Hz)

f

Table 2. 4th Order Chebyshev Bandpass Filter Normalized to its Center Frequency f oBP  = 1

| -17.4 | -17.4 | -17.4 | -17.4 | -17.4 | -17.4 |
| - | - | - | - | - | - |
| 0.193 | 0.351 | 0.469 | 0.618 | 0.781 | 0.883 |
| -13.6 | -13.6 | -13.6 | -13.6 | -13.6 | -13.6 |
| 0.236 | 0.414 | 0.535 | 0.677 | 0.820 | 0.905 |
| -08.7 | -08.7 | -08.7 | -08.7 | -08.7 | -08.7 |
| 0.303 | 0.500 | 0.618 | 0.744 | 0.861 | 0.928 |
| -3.2 | -3.2 | -3.2 | -3.2 | -3.2 | -3.2 |
| 0.414 | 0.618 | 0.721 | 0.820 | 0.905 | 0.951 |
| 0.500 | 0.781 | 0.847 | 0.905 | 0.951 | 0.975 |
| 3.81 | 2.66 | 2.48 | 2.38 | 2.38 | 2.37 |
| 1.1 | 1.8 | 2.6 | 4.3 | 8.5 | 16.9 |
| 2.364 | 1.597 | 1.375 | 1.213 | 1.102 | 1.050 |
| 0.423 | 0.626 | 0.727 | 0.825 | 0.908 | 0.953 |
| 0.52 | 1.03 | 1.54 | 2.58 | 5.15 | 10.31 |
| 2.050 | 1.422 | 1.261 | 1.148 | 1.071 | 1.035 |
| 0.488 | 0.703 | 0.793 | 0.871 | 0.933 | 0.966 |
| 1 | 2 | 3 | 5 | 10 | 20 |
| 1 | 1 | 1 | 1 | 1 | 1 |

| -24.1 | -24.1 | -24.1 | -24.1 | -24.1 | -24.1 |
| - | - | - | - | - | - |
| 0.193 | 0.351 | 0.469 | 0.618 | 0.781 | 0.883 |
| -20.2 | -20.2 | -20.2 | -20.2 | -20.2 | -20.2 |
| 0.236 | 0.414 | 0.535 | 0.677 | 0.820 | 0.905 |
| -15.0 | -15.0 | -15.0 | -15.0 | -15.0 | -15.0 |
| 0.303 | 0.500 | 0.618 | 0.744 | 0.861 | 0.928 |
| -7.9 | -7.9 | -7.9 | -7.9 | -7.9 | -7.9 |
| 0.414 | 0.618 | 0.721 | 0.820 | 0.905 | 0.951 |
| 0.500 | 0.781 | 0.847 | 0.905 | 0.951 | 0.975 |
| 3.80 | 3.17 | 3.07 | 3.03 | 2.98 | 2.97 |
| 1.6 | 2.9 | 4.3 | 7.1 | 14.1 | 28.1 |
| 1.912 | 1.406 | 1.258 | 1.149 | 1.072 | 1.035 |
| 0.523 | 0.711 | 0.795 | 0.871 | 0.933 | 0.966 |
| 0.72 | 1.44 | 2.16 | 3.60 | 7.19 | 14.49 |
| 1.660 | 1.287 | 1.182 | 1.106 | 1.051 | 1.025 |
| 0.602 | 0.777 | 0.845 | 0.904 | 0.951 | 0.975 |
| 1 | 2 | 3 | 5 | 10 | 20 |
| 1 | 1 | 1 | 1 | 1 | 1 |

Passband Ripple A MAX  = 0.5dB

| -27.0 | -27.0 | -27.0 | -27.0 | -27.0 | -27.0 |
| - | - | - | - | - | - |
| 0.193 | 0.351 | 0.469 | 0.618 | 0.781 | 0.883 |
| -23.0 | -23.0 | -23.0 | -23.0 | -23.0 | -23.0 |
| 0.236 | 0.414 | 0.535 | 0.677 | 0.820 | 0.905 |
| -17.7 | -17.7 | -17.7 | -17.7 | -17.7 | -17.7 |
| 0.303 | 0.500 | 0.618 | 0.744 | 0.861 | 0.928 |
| -10.3 | -10.3 | -10.3 | -10.3 | -10.3 | -10.3 |
| 0.414 | 0.618 | 0.721 | 0.820 | 0.905 | 0.951 |
| 0.500 | 0.781 | 0.847 | 0.905 | 0.951 | 0.975 |
| 4.42 | 3.85 | 3.76 | 3.71 | 3.70 | 3.63 |
| 2.0 | 3.7 | 5.5 | 9.2 | 18.2 | 36.5 |
| 1.779 | 1.349 | 1.223 | 1.129 | 1.063 | 1.031 |
| 0.562 | 0.741 | 0.818 | 0.886 | 0.941 | 0.970 |
| 0.82 | 1.64 | 2.47 | 4.12 | 8.20 | 16.39 |
| 1.564 | 1.251 | 1.161 | 1.094 | 1.046 | 1.022 |
| 0.639 | 0.799 | 0.861 | 0.914 | 0.956 | 0.978 |
| 1 | 2 | 3 | 5 | 10 | 20 |
| 1 | 1 | 1 | 1 | 1 | 1 |

Passband Ripple A MAX  = 1.0dB

| -29.5 | -29.5 | -29.5 | -29.5 | -29.5 | -29.5 |
| - | - | - | - | - | - |
| 0.193 | 0.351 | 0.469 | 0.618 | 0.781 | 0.883 |
| -25.5 | -25.5 | -25.5 | -25.5 | -25.5 | -25.5 |
| 0.236 | 0.414 | 0.535 | 0.677 | 0.820 | 0.905 |
| -20.3 | -20.3 | -20.3 | -20.3 | -20.3 | -20.3 |
| 0.303 | 0.500 | 0.618 | 0.744 | 0.861 | 0.928 |
| -12.7 | -12.7 | -12.7 | -12.7 | -12.7 | -12.7 |
| 0.414 | 0.618 | 0.721 | 0.820 | 0.905 | 0.951 |
| 0.500 | 0.781 | 0.847 | 0.905 | 0.951 | 0.975 |
| 6.00 | 5.30 | 5.22 | 5.13 | 5.13 | 5.07 |
| 2.7 | 5.1 | 7.5 | 12.5 | 24.9 | 49.8 |
| 1.672 | 1.304 | 1.195 | 1.113 | 1.055 | 1.027 |
| 0.598 | 0.767 | 0.837 | 0.898 | 0.948 | 0.974 |
| 0.93 | 1.86 | 2.79 | 4.65 | 9.35 | 18.87 |
| 1.496 | 1.225 | 1.145 | 1.085 | 1.041 | 1.021 |
| 0.668 | 0.816 | 0.873 | 0.922 | 0.960 | 0.980 |
| 1 | 2 | 3 | 5 | 10 | 20 |
| 1 | 1 | 1 | 1 | 1 | 1 |

<!-- image -->

## Passband Ripple A MAX  = 2.0dB

GAIN AT

GAIN AT

GAIN AT

GAIN AT

f 9  (dB)-A5

9  (Hz)

f

f 7  (dB)-A4

7  (Hz)

f

f 5  (dB)-A3

5  (Hz)

f

f 3  (dB)-A2

3  (Hz)

f

1  (Hz)

f

K

Table 3. 6th Order Chebychev Bandpass Filter Normalized to its Center Frequency f oBP  = 1

Q = 3

f -3dB  (Hz)  Q1 = Q2

-3dB  (Hz)

f

oBP /BW 2 ** (Hz)

f

o3  (Hz)

f

o2  (Hz)

f

o1  (Hz)

f

oBP /BW 1 * (Hz)

f

oBP  (Hz)

f

Passband Ripple, A MAX  = 0.1dB

| -37.3 | -37.3 | -37.3 | -37.3 | -37.3 | -37.3 |
| - | - | - | - | - | - |
| 0.193 | 0.351 | 0.469 | 0.618 | 0.781 | 0.883 |
| -31.4 | -31.4 | -31.4 | -31.4 | -31.4 | -31.4 |
| 0.236 | 0.414 | 0.535 | 0.677 | 0.820 | 0.905 |
| -23.6 | -23.6 | -23.6 | -23.6 | -23.6 | -23.6 |
| 0.303 | 0.500 | 0.618 | 0.744 | 0.861 | 0.928 |
| -12.2 | -12.2 | -12.2 | -12.2 | -12.2 | -12.2 |
| 0.414 | 0.618 | 0.721 | 0.820 | 0.905 | 0.951 |
| 0.500 | 0.781 | 0.847 | 0.905 | 0.951 | 0.975 |
| 9.9 | 7.9 | 7.5 | 7.4 | 7.3 | 7.3 |
| 1.0 | 2.1 | 3.1 | 5.2 | 10.3 | 20.6 |
| 2.4 | 4.3 | 6.3 | 10.4 | 20.6 | 41.3 |
| 1.912 | 1.406 | 1.258 | 1.149 | 1.072 | 1.035 |
| 0.523 | 0.711 | 0.795 | 0.871 | 0.933 | 0.966 |
| 0.72 | 1.44 | 2.16 | 3.60 | 7.19 | 14.49 |
| 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 1.791 | 1.349 | 1.222 | 1.128 | 1.062 | 1.030 |
| 0.558 | 0.741 | 0.818 | 0.886 | 0.941 | 0.970 |
| 1 | 2 | 3 | 5 | 10 | 20 |
| 1 | 1 | 1 | 1 | 1 | 1 |

<!-- image -->

| -44.5 | -44.5 | -44.5 | -44.5 | -44.5 | -44.5 |
| - | - | - | - | - | - |
| 0.193 | 0.351 | 0.469 | 0.618 | 0.781 | 0.883 |
| -38.6 | -38.6 | -38.6 | -38.6 | -38.6 | -38.6 |
| 0.236 | 0.414 | 0.535 | 0.677 | 0.820 | 0.905 |
| -30.8 | -30.8 | -30.8 | -30.8 | -30.8 | -30.8 |
| 0.303 | 0.500 | 0.618 | 0.744 | 0.861 | 0.928 |
| -19.2 | -19.2 | -19.2 | -19.2 | -19.2 | -19.2 |
| 0.414 | 0.618 | 0.721 | 0.820 | 0.905 | 0.951 |
| 0.500 | 0.781 | 0.847 | 0.905 | 0.951 | 0.975 |
| 14.8 | 12.5 | 12.0 | 11.8 | 11.8 | 11.4 |
| 1.6 | 3.2 | 4.8 | 8.0 | 16.0 | 32.0 |
| 3.6 | 6.6 | 9.7 | 16.1 | 32.0 | 63.8 |
| 1.741 | 1.333 | 1.213 | 1.123 | 1.060 | 1.030 |
| 0.574 | 0.750 | 0.824 | 0.890 | 0.943 | 0.971 |
| 0.86 | 1.72 | 2.57 | 4.29 | 8.55 | 16.95 |
| 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 1.641 | 1.288 | 1.185 | 1.107 | 1.052 | 1.026 |
| 0.609 | 0.776 | 0.844 | 0.903 | 0.950 | 0.975 |
| 1 | 2 | 3 | 5 | 10 | 20 |
| 1 | 1 | 1 | 1 | 1 | 1 |

Passband Ripple, A MAX  = 0.5dB

Passband Ripple, A MAX  = 1.0dB

## Application Note 27A

| -47.8 | -47.8 | -47.8 | -47.8 | -47.8 | -47.8 |
| - | - | - | - | - | - |
| 0.193 | 0.351 | 0.469 | 0.618 | 0.781 | 0.883 |
| -41.9 | -41.9 | -41.9 | -41.9 | -41.9 | -41.9 |
| 0.236 | 0.414 | 0.535 | 0.677 | 0.820 | 0.905 |
| -34.0 | -34.0 | -34.0 | -34.0 | -34.0 | -34.0 |
| 0.303 | 0.500 | 0.618 | 0.744 | 0.861 | 0.928 |
| -22.5 | -22.5 | -22.5 | -22.5 | -22.5 | -22.5 |
| 0.414 | 0.618 | 0.721 | 0.820 | 0.905 | 0.951 |
| 0.500 | 0.781 | 0.847 | 0.905 | 0.951 | 0.975 |
| 20.1 | 17.1 | 16.7 | 16.4 | 16.4 | 16.4 |
| 2.0 | 4.1 | 6.1 | 10.1 | 20.2 | 40.5 |
| 4.5 | 8.3 | 12.3 | 20.3 | 40.5 | 81.0 |
| 1.687 | 1.310 | 1.199 | 1.115 | 1.056 | 1.028 |
| 0.593 | 0.763 | 0.834 | 0.897 | 0.947 | 0.973 |
| 0.91 | 1.83 | 2.74 | 4.59 | 9.17 | 18.18 |
| 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 1.598 | 1.271 | 1.174 | 1.101 | 1.050 | 1.024 |
| 0.626 | 0.787 | 0.852 | 0.908 | 0.953 | 0.976 |
| 1 | 2 | 3 | 5 | 10 | 20 |
| 1 | 1 | 1 | 1 | 1 | 1 |

## Passband Ripple, A MAX  = 2.0dB

| -51.3 | -51.3 | -51.3 | -51.3 | -51.3 | -51.3 |
| - | - | - | - | - | - |
| 0.193 | 0.351 | 0.469 | 0.618 | 0.781 | 0.883 |
| -45.4 | -45.4 | -45.4 | -45.4 | -45.4 | -45.4 |
| 0.236 | 0.414 | 0.535 | 0.677 | 0.820 | 0.905 |
| -37.5 | -37.5 | -37.5 | -37.5 | -37.5 | -37.5 |
| 0.303 | 0.500 | 0.618 | 0.744 | 0.861 | 0.928 |
| -26.0 | -26.0 | -26.0 | -26.0 | -26.0 | -26.0 |
| 0.414 | 0.618 | 0.721 | 0.820 | 0.905 | 0.951 |
| 0.500 | 0.781 | 0.847 | 0.905 | 0.951 | 0.975 |
| 31.7 | 27.4 | 26.7 | 26.2 | 26.0 | 26.0 |
| 2.7 | 5.4 | 8.1 | 13.6 | 27.1 | 54.2 |
| 6.0 | 11.1 | 16.5 | 27.2 | 54.3 | 108.5 |
| 1.642 | 1.291 | 1.187 | 1.109 | 1.053 | 1.026 |
| 0.609 | 0.775 | 0.843 | 0.902 | 0.950 | 0.975 |
| 0.97 | 1.94 | 2.91 | 4.83 | 9.71 | 19.61 |
| 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 1.565 | 1.257 | 1.165 | 1.096 | 1.047 | 1.023 |
| 0.639 | 0.795 | 0.858 | 0.912 | 0.955 | 0.977 |
| 1 | 2 | 3 | 5 | 10 | 20 |
| 1 | 1 | 1 | 1 | 1 | 1 |

## Application Note 27A

GAIN AT

GAIN AT

GAIN AT

GAIN AT

f 9  (dB)-A5

9  (Hz)

f

f 7  (dB)-A4

7  (Hz)

f

f 5  (dB)-A3

5  (Hz)

f

f 3  (dB)-A2

3  (Hz)

f

1  (Hz)

f

K

Q3=Q4

Q1=Q2

-3dB  (Hz)

f

-3dB  (Hz)

f

f oBP /BW 2 ** (Hz)

o4  (Hz)

f

o3  (Hz)

f

o2  (Hz)

f

o1  (Hz)

f

oBP /BW 1 * (Hz)

f

oBP  (Hz)

f

| -57.1 | -57.1 | -57.1 | -57.1 | -57.1 | -57.1 |
| - | - | - | - | - | - |
| 0.193 | 0.351 | 0.469 | 0.618 | 0.781 | 0.883 |
| -49.3 | -49.3 | -49.3 | -49.3 | -49.3 | -49.3 |
| 0.236 | 0.414 | 0.535 | 0.677 | 0.820 | 0.905 |
| -38.8 | -38.8 | -38.8 | -38.8 | -38.8 | -38.8 |
| 0.303 | 0.500 | 0.618 | 0.744 | 0.861 | 0.928 |
| -23.4 | -23.4 | -23.4 | -23.4 | -23.4 | -23.4 |
| 0.414 | 0.618 | 0.721 | 0.820 | 0.905 | 0.951 |
| 0.500 | 0.781 | 0.847 | 0.905 | 0.951 | 0.975 |
| 40.6 | 32.1 | 30.5 | 29.9 | 29.8 | 29.8 |
| 4.4 | 7.9 | 11.6 | 19.1 | 37.9 | 75.7 |
| 1.6 | 3.2 | 4.7 | 7.9 | 15.7 | 31.4 |
| 1.776 | 1.348 | 1.222 | 1.129 | 1.063 | 1.031 |
| 0.563 | 0.742 | 0.818 | 0.886 | 0.941 | 0.970 |
| 0.82 | 1.65 | 2.48 | 4.12 | 8.20 | 16.39 |
| 1.713 | 1.320 | 1.204 | 1.118 | 1.058 | 1.028 |
| 0.584 | 0.757 | 0.830 | 0.894 | 0.945 | 0.972 |
| 1.274 | 1.125 | 1.081 | 1.048 | 1.023 | 1.012 |
| 0.785 | 0.889 | 0.925 | 0.954 | 0.977 | 0.988 |
| 1 | 2 | 3 | 5 | 10 | 20 |
| 1 | 1 | 1 | 1 | 1 | 1 |

| -63.9 | -63.9 | -63.9 | -63.9 | -63.9 | -63.9 |
| - | - | - | - | - | - |
| 0.193 | 0.351 | 0.469 | 0.618 | 0.781 | 0.883 |
| -56.0 | -56.0 | -56.0 | -56.0 | -56.0 | -56.0 |
| 0.236 | 0.414 | 0.535 | 0.677 | 0.820 | 0.905 |
| -45.5 | -45.5 | -45.5 | -45.5 | -45.5 | -45.5 |
| 0.303 | 0.500 | 0.618 | 0.744 | 0.861 | 0.928 |
| -30.2 | -30.2 | -30.2 | -30.2 | -30.2 | -30.2 |
| 0.414 | 0.618 | 0.721 | 0.820 | 0.905 | 0.951 |
| 0.500 | 0.781 | 0.847 | 0.905 | 0.951 | 0.975 |
| 90.1 | 74.3 | 71.5 | 70.0 | 70.0 | 70.0 |
| 6.4 | 11.8 | 17.4 | 28.7 | 57.1 | 114.0 |
| 2.4 | 4.8 | 7.1 | 11.8 | 23.6 | 47.2 |
| 1.686 | 1.310 | 1.199 | 1.115 | 1.056 | 1.028 |
| 0.593 | 0.763 | 0.834 | 0.897 | 0.947 | 0.973 |
| 0.91 | 1.83 | 2.74 | 4.59 | 9.17 | 18.18 |
| 1.632 | 1.286 | 1.183 | 1.107 | 1.052 | 1.026 |
| 0.613 | 0.777 | 0.845 | 0.903 | 0.950 | 0.975 |
| 1.238 | 1.111 | 1.073 | 1.043 | 1.021 | 1.010 |
| 0.808 | 0.900 | 0.932 | 0.959 | 0.979 | 0.989 |
| 1 | 2 | 3 | 5 | 10 | 20 |
| 1 | 1 | 1 | 1 | 1 | 1 |

## Table 4. 8th Order Chebychev Bandpass Filter Normalized to its Center Frequency f oBP  = 1

Passband Ripple, A MAX  = 0.1dB

## Passband Ripple, A MAX  = 0.5dB

Passband Ripple, A MAX  = 1.0dB

| -66.6 | -66.6 | -66.6 | -66.6 | -66.6 | -66.6 |
| - | - | - | - | - | - |
| 0.193 | 0.351 | 0.469 | 0.618 | 0.781 | 0.883 |
| -58.8 | -58.8 | -58.8 | -58.8 | -58.8 | -58.8 |
| 0.236 | 0.414 | 0.535 | 0.677 | 0.820 | 0.905 |
| -48.3 | -48.3 | -48.3 | -48.3 | -48.3 | -48.3 |
| 0.303 | 0.500 | 0.618 | 0.744 | 0.861 | 0.928 |
| -32.9 | -32.9 | -32.9 | -32.9 | -32.9 | -32.9 |
| 0.414 | 0.618 | 0.721 | 0.820 | 0.905 | 0.951 |
| 0.500 | 0.781 | 0.847 | 0.905 | 0.951 | 0.975 |
| 162.8 | 133.2 | 128.1 | 127.7 | 124.0 | 120.0 |
| 8.0 | 14.8 | 21.8 | 36.0 | 71.7 | 143.0 |
| 3.0 | 6.0 | 8.9 | 14.9 | 29.7 | 59.4 |
| 1.656 | 1.297 | 1.191 | 1.111 | 1.054 | 1.027 |
| 0.604 | 0.771 | 0.840 | 0.900 | 0.949 | 0.974 |
| 0.95 | 1.90 | 2.85 | 4.74 | 9.52 | 18.87 |
| 1.607 | 1.275 | 1.177 | 1.103 | 1.050 | 1.025 |
| 0.622 | 0.784 | 0.850 | 0.906 | 0.952 | 0.976 |
| 1.228 | 1.107 | 1.070 | 1.041 | 1.020 | 1.010 |
| 0.814 | 0.903 | 0.934 | 0.960 | 0.980 | 0.990 |
| 1 | 2 | 3 | 5 | 10 | 20 |
| 1 | 1 | 1 | 1 | 1 | 1 |

| -69.2 | -69.2 | -69.2 | -69.2 | -69.2 | -69.2 |
| - | - | - | - | - | - |
| 0.193 | 0.351 | 0.469 | 0.618 | 0.781 | 0.883 |
| -61.3 | -61.3 | -61.3 | -61.3 | -61.3 | -61.3 |
| 0.236 | 0.414 | 0.535 | 0.677 | 0.820 | 0.905 |
| -50.8 | -50.8 | -50.8 | -50.8 | -50.8 | -50.8 |
| 0.303 | 0.500 | 0.618 | 0.744 | 0.861 | 0.928 |
| -35.4 | -35.4 | -35.4 | -35.4 | -35.4 | -35.4 |
| 0.414 | 0.618 | 0.721 | 0.820 | 0.905 | 0.951 |
| 374.8 0.500 | 312.6 0.781 | 302.0 0.847 | 302.0 0.905 | 302.0 0.951 | 302.0 0.975 |
| 10.6 | 19.6 | 29.0 | 47.9 | 95.4 | 190.0 |
| 4.0 | 7.9 | 11.9 | 19.7 | 39.5 | 79.0 |
| 1.631 | 1.287 | 1.184 | 1.107 | 1.052 | 1.026 |
| 0.613 | 0.777 | 0.845 | 0.903 | 0.950 | 0.975 |
| 0.98 | 1.96 | 2.95 | 4.90 | 9.80 | 19.61 |
| 1.589 | 1.268 | 1.172 | 1.100 | 1.049 | 1.024 |
| 0.629 | 0.789 | 0.853 | 0.909 | 0.953 | 0.976 |
| 1.220 | 1.104 | 1.068 | 1.040 | 1.020 | 1.010 |
| 0.820 | 0.905 | 0.936 | 0.961 | 0.980 | 0.990 |
| 1 | 2 | 3 | 5 | 10 | 20 |
| 1 | 1 | 1 | 1 | 1 | 1 |

an28f

<!-- image -->

Passband Ripple, A MAX  = 2.0dB

## Chebyshev or Butterworth-A System Designers Confusion

The filter designer/mathematician is familiar with terms such as:

<!-- formula-not-decoded -->

This is all gobbledygook (not to be confused with floobydust) to the system designer . The system designer is accustomed to -3dB bandwidths and may be tempted to use only Butterworth filters because they have the cherished -3dB bandwidths. But specs are specs and Butterworth bandpass filters are only so good. Chebyshev bandpass filters trade off ripple in the passband for somewhat steeper rolloff to the stopband. More ripple translates  to  a  higher  'Q'  filter .  The  pain  of  the  filter designer is sometimes tolerable to the system designer .

Tables 1 through 4 are unique (we think) in that they present -3dB bandwidths for Chebyshev filters for use by system designers. Nevertheless we would be amiss to Mr . Chebyshev if we did not, at least, explain ripple bandwidth.

Figure 13 shows the Chebyshev bandpass filter at frequencies near the passband.

## EXAMPLE 3-DESIGN

Use Table 4 to design an 8th order all pole Chebyshev bandpass  filter  centered  at  f o BP  =  10.2kHz  with  a -3dB bandwidth equal to 800Hz as shown in Figure 14.

Figure 14. Example 3-8th Order Chebyshev BP Filter f oBP  = 10.2kHz, BW = 800Hz

<!-- image -->

<!-- image -->

Figure 13. Typical Chebyshev BP Filter-Close-Up of Passband

<!-- image -->

It  can  be  clearly  seen  that  the  ripple  bandwidth (f 1ripple  - f 2ripple ) is the band of passband frequencies where the ripple is less than or equal to a specific value (R dB ). The -3dB bandwidth is seen to be greater than the ripple bandwidth and that is the subject of much confusion on the part of the system designer .

Tables 1 through 4 allow the system designer to use -3dB bandwidths to specify Chebyshev BP filters. The Chebyshev  approximation  to  the  ideal  BP  filter  has many benefits over the Butterworth filter near the cutoff frequency.

YOU CAN DESIGN WITH CHEBYSHEV FILTERS!!!

We choose A MAX  = 0.1dB. Now we calculate:

<!-- formula-not-decoded -->

We can now extract from Table 4 the following line:

| f oBP | f oBP /BW 1 | f o1 (Hz) | f o2 (Hz) | f o3 (Hz) | f o4 (Hz) | f oBP /BW 2 | Q1=Q2 | Q3=Q4 | K |
| - | - | - | - | - | - | - | - | - | - |
| 1 | 10 | 0.977 | 1.023 | 0.945 | 1.058 | 8.20 | 15.7 | 37.9 | 29.8 |

Since our bandwidth ratio f oBP /BW 2  is not exactly on a chart line, but between two lines, we must arithmetically scale to obtain our design parameters. Our f oBP /BW 2  ratio lies between 8.2 and 16.39. (Remember , this is -3dB BW!)

an28f

## Application Note 27A

For  a  symmetrical  bandpass  filter  the  poles  are  symmetrical about f oBP . Then:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

So our first two poles lie symmetrically about f o (10.2kHz) and are 302Hz apart:

<!-- formula-not-decoded -->

The Q of these two poles is equal and is also scaled:

<!-- formula-not-decoded -->

We calculate the two additional poles:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The Qs are:

<!-- formula-not-decoded -->

Qs of this magnitude are difficult to realize no matter how the filter is realized. The filter designer should strive for Qs no greater than 20 and perhaps no greater than 10 at frequencies above 20kHz. K, for this example, is not scaled and will be equal to 29.8 from Table 4.

## Example 3-Frequency Response Estimation

Table 4 (and also Tables 1, 2 and 3) may be used by the filter  designer  to  obtain  a  good  approximation  to  the  overall shape of the bandpass filter . Referring to Figure 12 for Chebyshev filters, we may use the charts to find f 3 , f 5 , f 7 ,…. These frequencies define the band edges at 2, 3, 4,…..times the ripple bandwidth of the Chebyshev filter .

Example 3 specified a 10.2kHz bandpass filter with an 800Hz -3dB bandwidth. Our task, if we choose to accept it,  is  to  convert  our  -3dB  bandwidth  to  the  ripple  bandwidth of the filter so that we may use the tables.

<!-- formula-not-decoded -->

Recalling that:

<!-- formula-not-decoded -->

(Because all the tables are normalized), we calculate BW2(-3dB)  = .0784

Comparing the Table  4  values  for  A MAX   =  0.1dB  we  note  that:

<!-- formula-not-decoded -->

For A MAX  = 0.1dB, 8th order Chebyshev, this factor is approximately 0.82. For other order filters and/or different values of A MAX  we can examine the corresponding chart values to find our scaling factor .

So our ripple BW is:

<!-- formula-not-decoded -->

Now we can calculate f 3 , f 5 , f 7 ,….Notice that once we find f 3 , f 5 , f 7 ,….it does not matter where on the table our filter falls.  The  filter  bandwidth determines f 3 ,  f 5 ,  f 7 ,….and once we know these frequencies we can directly get our gains at these frequencies.

By formula:

<!-- formula-not-decoded -->

for our case f o BP = 1

Calculating:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- image -->

Then we can denormalize to find points for our Bode plot: (f 3 , f 4 ) = 0.9378 × f oBP  = 0.9378 × 10.2kHz = 9.566kHz 1.0664 × f oBP   =  1.0664 × 10.2kHz = 10.877kHz Gain = -23.4dB both f 3  and f 4 (f 5 , f 6 ) = 0.9082 × f oBP  = 0.9082 × 10.2kHz = 9.264kHz 1.1011 × f oBP   =  1.1011 × 10.2kHz = 11.231kHz

Gain = -38.8dB both f 5  and f 6

<!-- image -->

Figure 15. LTC1064 Implementation Pinout-10.2kHz 8th Order BPF

<!-- image -->

## Application Note 27A

## Example 3-Implementation

The  10.2kHz  (f oBP ),  8th  order  bandpass  filter  can  be implemented with an LTC1064A using three sections in mode 2 and one section in mode 3. The implementation is shown briefly in Figures 15 and 16. The calculations are not shown here, but are similar to the previous hardware implementations of examples 1 and 2.

## Application Note 27A

<!-- image -->

Figure 16. Implementation of 10.2kHz 8th Order BPF-Section by Section for LTC1064

<!-- image -->

<!-- image -->