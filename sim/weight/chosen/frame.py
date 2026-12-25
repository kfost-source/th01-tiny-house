# SPDX-License-Identifier: GPL-3.0-or-later
"""The frame in parts: version 1 of the trailer study, chassis/frame-v1.yaml (gate1/neck-frame ca3e7963). Used for the places only; the total, 1,590 likely, stands in items.yaml: name, likely, low, high kg, metres behind the pin. Prints the sums, the middle and what lies ahead of the riser line."""
P='''neck beams and risers|71.8|71|75|0.758
lower corner pieces with the overlaps|160|154|170|2.36
upper corner pieces|106|102|113|1.66
pin beam|38.2|37|41|0
light cross-members, foot brace, diagonals|57.9|57.9|67|1.63
cover plates, gussets, stiffeners, bolts|49|30|75|1.7
lower rails|120.5|118.704|125.332|4.765
aluminium cross-members, outriggers|55|50|63|4.881
joints of the aluminium frame|18|12|26|4.765
coating of the steel|12|6|20|0.758
edge beams and outriggers of the raised part|15|0|35|1.1
tank cradles and battery packers|9|5|15|4.765
web plates, clip angles, packers|60|49|76|4.215
axle hangers and mounts for more load|70|55|93|5.63
gooseneck coupler|27|22|38|0
chains and breakaway|6|5|8|0
hitch beam - 10 mm plates 300 long over and under, coupler sleeve 127 square with 12.7 wall, 6 bolts a side in the overlap|12|8|17|0.5
sixteen strap points for storms, 21 kN each|23|16|35|4.765
extra for two rear jacks of 28 kN, beyond the drawn light ones|16|10|23|6.93
brackets inside the rails every 600 mm|6|4|10|4.765
two landing legs, 52 kN each|70|54|92|2.35
rear jacks, lights, tie-down lugs, shelf|28|20|45|6.93
two 7000 lb axles with brakes, 6 x 4 in tubes|291|266|328|5.63
doubled angles at the axles|5|3|8|5.63
clamps for the battery guard, jacking points for 28 kN|5|3|9|5.63
small metal not listed, 5% of the frame|24|12|38|2.762
four 16 in wheels with tyres|160|152|184|5.63
small parts and brakes that cannot lock|10|6|16|5.63
web plates at the cross-member ahead of the axles, 300 x 280 x 12.7, longer ones behind the overlap, end plates of 6 mm in the rails' front ends|8.5|6|12|4.215
allowance: plate over the front legs for the storm case|4|2|8|2.35
rear guard for 350 kN with crush tubes, beyond the 35 kg in the house list|5|0|20|7.23'''
R=[(n,float(k),float(l),float(h),float(x)) for n,k,l,h,x in (q.split('|') for q in P.split('\n'))]
if __name__=='__main__':
    m=sum(r[1] for r in R); print(m,sum(r[2] for r in R),sum(r[3] for r in R),'cg',sum(r[1]*r[4] for r in R)/m)
    print('ahead of 1.92', sum(r[1] for r in R if r[4]<1.92))
    import numpy as np; g=np.random.default_rng(1); y=sum(g.triangular(r[2],max(r[1],r[2]+1e-6),r[3],200000) for r in R); y=y+g.standard_normal(200000)*.03*m; print(np.quantile(y,[.05,.5,.95]))
