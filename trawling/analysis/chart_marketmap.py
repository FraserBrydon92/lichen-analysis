import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))  # the trawling/ folder
import sys; sys.path.insert(0,ROOT+'/analysis')
from lichen_style import *
O=ROOT+'/charts/'
rows=[
 ('France','285','Western Channel, SW Deeps,\nHaig Fras sites, eastern Channel','Otter and Nephrops\ntrawls, dredges','Fleet: €1.37bn revenue,\nnet loss €55m (2023)'),
 ('Netherlands','107','Haisborough, North Norfolk,\nMarkham\'s Triangle','Beam trawls','Fleet: €307m revenue,\nnet loss €18.6m (2023)'),
 ('Ireland','99','Greater and NE Haig Fras,\nNW of Jones Bank, SW Deeps','Otter trawls,\nbeam trawls','Fleet: €324m revenue,\nnet loss €4.4m (2023)'),
 ('Belgium','67','Inner Bank, Margate, Orford,\nWest of Walney, NW of Lundy','Beam trawls','Fleet: 58 active vessels,\nnet loss €2.4m (2023)'),
 ('Spain','57','SW Deeps, NW of Jones Bank','Otter trawls,\nlonglines','Not split out here'),
 ('UK','up to 414','Farnes East, East of Start Point,\nSkerries Bank, Irish Sea sites','Dredges, beam\nand otter trawls','£3.5m landings, £0.67m\nprofit at stake a year'),
]
fig,ax=frame('Market map','The fleets that fish England\'s unprotected sites',
 'Who was recorded fishing with the gears Stage 3 would ban, where, and what is at stake. EU boats: £15.7m a year of landings. UK boats: £3.5m.',
 "Sources: MMO Stage 3 De Minimis Assessment (June 2025), Tables 3, 4, 8 and 9 and site-by-site text, pp. 36-42 (vessels 12 m and over, 2016-19 and 2021); STECF 2025 Annual Economic Report on the EU fishing fleet (2023 data, whole national fleets, not only boats fishing in English waters). EU figures are landings, not profit; MMO says they overstate the real cost because boats can fish elsewhere.",
 eyebrow_color=GOLD,plot=(0.0625,0,0.8875,0),plot_h=3.8)
ax.set_xlim(0,1); ax.set_ylim(len(rows)+0.05,-0.6); ax.axis('off')
cols=[(0.0,'Flag'),(0.16,'Vessels'),(0.29,'Main sites'),(0.585,'Main gear'),(0.765,'Fleet money')]
for x,h in cols: ax.text(x,-0.35,h.upper(),color=TEAL,fontsize=9.5,fontweight='semibold',va='center')
for i,r in enumerate(rows):
    y=i+0.45
    ax.axhline(i-0.05,color=RULE,lw=0.8)
    c=GOLD if r[0]=='UK' else WHITE
    ax.text(0.0,y,r[0],color=c,fontsize=11.5,fontweight='semibold',va='center')
    ax.text(0.16,y,r[1],color=c,fontsize=12,fontweight='semibold',va='center')
    for x,t in zip([0.29,0.585,0.765],r[2:]): ax.text(x,y,t,color=INK,fontsize=8.8,va='center',linespacing=1.3)
fig.savefig(O+'13_market_map.png'); plt.close(); print('ok')
