<!-- lastmod 2024-09-17 -->
## LAYOUT GUIDE FOR DEMONSTRATION CIRCUIT 1842A

8-PORT PSE DAUGHTER CARD WITH DIGITAL ISOLATION

LTC4290/LTC4271

## DESCRIPTION

The LTC4290 and LTC4271 chipset, 8-port PSE, is a simplified solution as compared to the traditional quad PSEs.  The LTC4290/LTC4271 solution reduces BOM cost and board space.  To achieve this at the board level, parts placement and routing is critical.  This layout guide highlights specific areas on a board layout requiring special attention and is best viewed in color print.  Following these guidelines ensures optimal current reading accuracy, IEEE compliance, system robustness, and thermal dissipation.  The DC1842A is used as an example LTC4290/LTC4271 layout and should be followed closely.  Figures 1-6 provide reference for the DC1842A board layers.

<!-- image -->

Figure 1.  DC1842A Top Silkscreen and Components Placement

<!-- image -->

Figure 2.  DC1842A Top Layer Routing

<!-- image -->

## LAYOUT GUIDE FOR DEMONSTRATION CIRCUIT 1842A

<!-- image -->

Figure 3.  DC1842A Inner Layer 2 Routing

<!-- image -->

Figure 4.  DC1842A Inner Layer 3 Routing

Figure 5. DC1842A Bottom Layer Routing

<!-- image -->

Figure 6. DC1842A Bottom Silkscreen and Components Placement

<!-- image -->

8-PORT PSE DAUGHTER CARD WITH DIGITAL ISOLATION

## SENSE RESISTOR NETWORK CENTROID

Each port uses 4x1.00 Ω (referred here as resistor quad), 1%, sense resistors to provide the 0.25 Ω sense resistance.   The individual sense resistor package size is selected according to its power rating and the maximum DC current passed through the resistor.  Each sense resistor will have a quarter of the total port current pass through it.  For example, at 1A port current, 0.25A passes through each 1 Ω resistor, thus requiring a rating of at least 1/16W.

All sense resistor quads must group together and tie in at one common point for the VEE connection. The distance from each sense resistor quad to the center must be as equal as possible.  A centralized configuration is best to provide this, creating a centroid network (Figure 7).  The center area of the resistor network is filled with VEE copper (Figure 8).  Each sense resistor quad has a common via that goes to an internal VEE plane (Figure 9).

Figure 7. DC1842A Top and Bottom Silkscreen.  The Sense Resistors are Grouped Together in a Centroid Configuration

<!-- image -->

## LAYOUT GUIDE FOR DEMONSTRATION CIRCUIT 1842A

<!-- image -->

Figure 8. DC1842A Top and Bottom Layers.  The Sense Resistors Centroid is Filled with VEE

<!-- image -->

Figure 9. DC1842A Inner Layer 3.  A Via to each Sense Resistor Quad Connects to the VEE Plane

<!-- image -->

## LAYOUT GUIDE FOR DEMONSTRATION CIRCUIT 1842A

8-PORT PSE DAUGHTER CARD WITH DIGITAL ISOLATION

## SENSE PIN KELVIN SENSING

Each port has a SENSE pin at the LTC4290.  An isolated Kelvin sense trace from each SENSE pin directly connects to the respective sense resistor quad (Figure 10 and Figure 11).  The power path trace between  the  MOSFET  source  and  the  sense  resistor  quad  must  be  separate  from  the  Kelvin  sense trace.

Kelvin Sense Traces from Each Sense Pin to an Inner Layer and Directly to the Via between the Respective Sense Resistor Quad

<!-- image -->

Figure 10. DC1842A Layer 2 Routing. The Sense Traces Tie Directly from the SENSE Pins to the Respective Sense Resistor Quad

Sense Resistor Quad Vias to Inner Layer Kelvin Sense Trace

<!-- image -->

Figure 11. DC1842A Top Layer Routing. Vias are Right Next to the Sense Resistor Quads for the Kelvin Sense Trace Connection

## LAYOUT GUIDE FOR DEMONSTRATION CIRCUIT 1842A

8-PORT PSE DAUGHTER CARD WITH DIGITAL ISOLATION

## VSSK PIN KELVIN SENSING

VSSK is a Kelvin sense pin to VEE.  This pin MUST NOT connect to a VEE plane.  Instead, an isolated trace must go from the VSSK pin to VEE only at the center of the sense resistor centroid (Figure 12, Figure 13 and Figure 14).  This VSSK trace does not connect anywhere else to VEE.

Figure 12. DC1842A Inner Layer 2.  A Via to the VSSK Pin Connects an Isolated Trace to VEE at the Center of the Sense Resistor Centroid

<!-- image -->

Figure 13. DC1842A Inner Layer 3.  VSSK Copper is Isolated from the VEE Plane

<!-- image -->

## LAYOUT GUIDE FOR DEMONSTRATION CIRCUIT 1842A

Figure 14. DC1842A Top and Bottom Layers.  The Vias to the VSSK Pin Remain Isolated from VEE Copper Planes. The VSSK Trace to VEE Connects at the Center of the Sense Resistor Centroid on the Top and Bottom Layers

<!-- image -->

## LAYOUT GUIDE FOR DEMONSTRATION CIRCUIT 1842A

8-PORT PSE DAUGHTER CARD WITH DIGITAL ISOLATION

## LTC4290/LTC4271 COMMUNICATIONS COMPONENTS LOCATION

The communications signals between the LTC4290 and the LTC4271 do not support long trace lengths. The LTC4290, LTC4271, transformer and termination components must be next to each other with short trace length.  The DC1842A places the LTC4290 and LTC4271 on the top side directly above the pins of the Ethernet transformer on the bottom side (Figure 15).  The termination resistors and capacitors are placed next to the transformer pins.

<!-- image -->

## LTC4290 and LTC4271 Above Transformer

<!-- image -->

## Termination Components Close to Transformer

Figure 15. DC1842A Top and Bottom Silkscreen.  The LTC4271 and LTC4290 are above the Ethernet Transformer Pins and the Termination Components are Next to the Transformer

## PROTECTION DEVICES LOCATION

## Bypass Capacitors and TVS

The TVS and bypass capacitors for VEE, CAP1, CAP2, and VDD33 must be close to the pins that they provide protection for (Figure 16).

## Bypass Capacitors Close to the LTc4271

<!-- image -->

Figure 16. DC1842A Top and Bottom Silkscreen. The Protection Components (TVS and Bypass Capacitors) are Placed Close to the LTC4290 and LTC4271

<!-- image -->

## LAYOUT GUIDE FOR DEMONSTRATION CIRCUIT 1842A

8-PORT PSE DAUGHTER CARD WITH DIGITAL ISOLATION

## VSSK Protection

The VSSK bypass capacitor and Schottky diode connect directly across VSSK at the LTC4290 and to a VEE plane (Figure 17).  This capacitor and diode protect against any voltage offset between VEE and the VSSK Kelvin sense.  Ensure VSSK remains isolated from any VEE plane and only connects to the sense resistor centroid.

## VSSK Capacitor and TVS Across Isolated VsSK and VEE

FIGURE 17. Top Layer.  VSSK Protection Components Placed Close to the LTC4290 (Directly Below) and Across Isolated VSSK Copper and VEE

<!-- image -->

## OUT Pins Bypass Capacitors

OUT capacitors are bypass capacitors for OUT1 through OUT8 pins and must be close to the LTC4290 (Figure 18).  These are NOT port capacitors and cannot be placed far from the LTC4290.

Figure 18. DC1842A Bottom Silkscreen. The OUT Capacitors are near the LTC4290

<!-- image -->

## LAYOUT GUIDE FOR DEMONSTRATION CIRCUIT 1842A

8-PORT PSE DAUGHTER CARD WITH DIGITAL ISOLATION

## ISOLATION REQUIREMENTS

Isolation  between the LTC4290 and LTC4271 is maintained on all layers (Figure 19).  A high voltage ground bypass capacitor is placed across the two grounds and next to the Ethernet transformer.

## Capacitor Across Isolation

<!-- image -->

Galvanic lsolation

Figure 19. DC1842A Top, Layer 2, Layer 3, and Bottom Layers.  Galvanic Isolation is Maintained on Each Layer

## LAYOUT GUIDE FOR DEMONSTRATION CIRCUIT 1842A

8-PORT PSE DAUGHTER CARD WITH DIGITAL ISOLATION

## POWER PATHS

High current paths are between VEE and each port output, port MOSFET, and sense resistor quad.  Select a trace width and via size appropriate for the copper thickness that is capable of the maximum port DC current (Figure 20).

Provide sufficient copper pour from the VEE supply to the sense resistor quads (Figure 21). If coming in from a mother board, similar to the DC1842A, reserve enough pins for VEE to handle the total maximum current.

<!-- image -->

Wide Trace from MosFET Drain to Port Output and from MosFET Source to Sense Resistor Quad

Figure 20. DC1842A Bottom Layer.  Wide Traces are used for High Current Paths

## VEE Copper Fill

Figure 21. DC1842A Top Layer.  The 30-Pin Connector has Enough Pins Reserved for VEE to Handle the VEE Current

<!-- image -->

## LAYOUT GUIDE FOR DEMONSTRATION CIRCUIT 1842A

## 2 OUNCE COPPER ALL LAYER

Top and Bottom layers must have 2oz. copper thickness or more.  Inner layers must be 1oz. copper thickness or more.

## THERMAL CONSIDERATIONS

There are three main heat sources on the 8-port daughter card: the MOSFETs, the sense resistor quads, and the LTC4290.  Thermal relief and spreading should be considered.  Use techniques such as large copper areas under the solder pads, alternating and spreading out the MOSFET locations.  Fill areas with copper for VEE.  Dissipate the heat under the LTC4290 VSSK solder paddle to other layers.  Figure 22 shows the board layers for the DC1842A as an example of good copper fill.  On this board, any open area is filled with copper to help spread heat throughout the board.  Multiple vias under the VSSK paddle connect to isolated copper on the inner layers and bottom layer for heat sinking.

Figure 22. DC1842A Layers 1 through 4 with Copper Fill and VSSK Heat Sink

<!-- image -->

8-PORT PSE DAUGHTER CARD WITH DIGITAL ISOLATION

## LTC4290/LTC4271 Layout Checklist:

- -Sense resistors are tightly placed equal distance from a common VEE point
- -Center of sense resistor centroid is filled with VEE copper
- -Via at the VEE side of each sense resistor quad goes to a VEE plane
- -An isolated VSSK Kelvin sense trace from the VSSK pin ties to VEE directly at the center of the sense resistor centroid and not connected anywhere else to VEE
- -SENSE pins Kelvin sense traces go directly to the respective sense resistor quad
- -LTC4290, LTC4271, Ethernet transformer and termination components are next to each other
- -Protection components are close to the LTC4290 and LTC4271
- -OUT pins bypass capacitors are near the LTC4290
- -Power paths have wide traces
- -VEE has sufficient copper
- -At least 2oz copper thickness on top and bottom layers.  At least 1oz copper thickness on inner layers.
- -Areas filled with copper to spread heat out and VSSK has isolated vias going to isolated copper

<!-- image -->