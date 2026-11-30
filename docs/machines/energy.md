# Energy

Every machine in Stellaris runs on the same thing : energy, counted in FE. This page explains how it moves around your base. The machines themselves each have their own page.

Every number in this wiki assumes the default energy multiplier (x15). A server can raise or lower it in the Stellaris config, which scales every generator, machine, buffer and cable alike.

[image=stellaris:textures/wiki/rendered_blocks/power_bank width=96 height=96]



## Everything has a buffer

A machine is not wired to a generator the way a lamp is wired to a socket. Every machine, every generator and every [Cable](../machines/power_bank]Power Bank[ref] holds its own private pool of energy, and all a [ref=stellaris:machines/cables.md) does is move energy from a fuller buffer to an emptier one.

That has one consequence worth remembering : a machine keeps running for a while after you cut its power, because it is spending what it had already stored. A [Oxygen Distributor](../machines/oxygen.md) sitting on a full 192 000 FE buffer will keep a room breathable long after the generator has gone out.



## Making it

Four generators, in rough order of how much trouble they are : 

- [Solar Panel](../machines/solar_panel.md) : 15 FE/t, and only while the sun is on it. 
- [Star Light Panel](../machines/star_light_panel.md) : 15 FE/t, the version that works out in space. 
- [Coal Generator](../machines/coal_generator.md) : 45 FE/t, burning coal. 
- [Diesel](../machines/diesel_generator]Diesel Generator[ref] : 75 FE/t, burning [ref=stellaris:items/diesel.md), at 375 FE per mB. 

A single diesel generator at 75 FE/t is enough to run one Electrolyzer or Fuel Refinery, or a distributor, a propagator and a few lights. Bases grow by adding generators, not by finding a bigger one.



## Moving it

Cables carry 300 FE/t and nothing else — they will not move fluids, which is what [Pipes](../machines/pipes.md) are for. One cable run can therefore feed four diesel generators' worth of output before the cable itself becomes the limit.



## Storing it

A Power Bank is a buffer with nothing attached : it takes in surplus and gives it back when the generators cannot keep up. Tier 1 holds 240 000 FE.

It is also where you charge equipment. Put a Space Suit helmet in its output slot to fill the battery that the Night Vision and Oil Finder modules run from. The Solar and Star Light Panels will charge an item directly too, at 150 FE/t, which is faster than they generate.



*Fun fact*: a Power Bank keeps its charge when you break it, so you can carry a full one to a site that has no generators yet.

[item=stellaris:cable_t1 onlyIcon]