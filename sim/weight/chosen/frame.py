# SPDX-License-Identifier: GPL-3.0-or-later
"""The frame list in parts by the trailer study, version 1 of 2026-12-25, NOT REVIEWED. Used for the places only; the newer total, 1,534 likely, stands in items.yaml: name, likely, low, high kg, metres behind the pin. Prints sum and the 5, 50, 95% points."""
P='''hitch beam|38|38|55|0
plates|12|8|17|0
coupler|27|22|38|0
chains|6|5|8|0
neck beams|72|70|92|.76
cross members neck|61|40|72|1.63
edge beams|15|0|35|1.10
upper corners|106|94|126|1.66
lower corners|160|146|194|2.36
splice|49|30|75|1.70
coating|12|6|20|1.60
front legs|70|54|92|2.35
plate over legs|4|2|8|2.35
rails|121|119|147|4.77
aluminium cross|71|63|87|4.87
joints|27|18|38|4.87
web plates|56|45|74|4.20
strap points|23|16|35|4.77
brackets|6|4|10|4.77
tank cradles|9|5|15|4.77
clamps at axles|10|6|17|5.63
hangers|70|55|93|5.63
rear jacks|44|30|68|7.60
rear guard|5|0|20|7.23
small metal|24|12|38|2.80
axles|291|266|328|5.63
wheels|160|152|184|5.63
brake control|10|6|16|5.63'''
R=[(n,float(k),float(l),float(h),float(x)) for n,k,l,h,x in (q.split('|') for q in P.split('\n'))]
if __name__=='__main__':
    m=sum(r[1] for r in R); print(m,sum(r[2] for r in R),sum(r[3] for r in R),'cg',sum(r[1]*r[4] for r in R)/m)
    print('ahead of 1.92', sum(r[1] for r in R if r[4]<1.92))
    import numpy as np; g=np.random.default_rng(1); y=sum(g.triangular(r[2],max(r[1],r[2]+1e-6),r[3],200000) for r in R); y=y+g.standard_normal(200000)*.03*m; print(np.quantile(y,[.05,.5,.95]))
