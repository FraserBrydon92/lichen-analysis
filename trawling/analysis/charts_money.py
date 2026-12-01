import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))  # the trawling/ folder
import sys; sys.path.insert(0,ROOT+'/analysis')
import pandas as pd, numpy as np, matplotlib.ticker as mt
from lichen_style import *
O=ROOT+'/charts/'
D=pd.read_csv(ROOT+'/results/value_by_gear.csv')
SRC_ICES="Source: author's analysis of ICES OSPAR technical service ospar.2026.12 (landed value field, euros, vessels 12 m and over, bottom-contacting gear); JNCC and MMO boundaries; Defra Stage 3 site list. Grid cells split by area where they cross a boundary."
# 10: value over time
fig,ax=frame('What the catch is worth','The catch still open to trawling is worth about €20m a year',
 'Value of landings by bottom-trawling boats 12 m and over caught inside each group of sites, € million a year',SRC_ICES+' Sites-now-banned series includes the years before each ban; before 2022 it is dominated by Dogger Bank, where most of the catch by weight sold for under €0.50 a kilo.',plot_h=3.3)
hgrid(ax)
P=D.pivot(index='year',columns='group',values='val_total')/1e6
glow(ax,P.index,P['Stage 3'],CORAL); glow(ax,P.index,P['Existing ban'],TEAL)
label(ax,2025.3,P['Stage 3'].iloc[-1],'Stage 3 sites\n(no ban yet)',CORAL,va='center',fontsize=11.5)
label(ax,2025.3,P['Existing ban'].iloc[-1]+1,'Sites now\nbanned',TEAL,va='center',fontsize=11.5)
for x,t in [(2022,'Stage 1\nincl. Dogger Bank'),(2024,'Stage 2')]:
    ax.axvline(x,color=RULE,lw=1.2,ls=(0,(3,3))); ax.text(x-0.15,41,t,color=INK,fontsize=10,ha='right',va='top')
ax.set_xlim(2009,2028.8); ax.set_ylim(0,44); ax.set_xticks([2009,2013,2017,2021,2025])
ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v,_: f'€{v:.0f}m'))
fig.savefig(O+'10_value_time.png'); plt.close()
# 11: Stage 3 value by gear 2023-25
p=D[D.year.between(2023,2025)&(D.group=='Stage 3')][['val_otter','val_beam','val_dredge_other']].mean()/1e6
rows=[('Otter trawls',p.val_otter),('Beam trawls',p.val_beam),('Dredges, seines\nand other',p.val_dredge_other)][::-1]
fig,ax=frame('Stage 3 sites, by gear','Most of the catch at stake comes from otter trawls',
 f'Average value of landings a year from the 35 Stage 3 sites, 2023-25, € million (total €{p.sum():.1f}m)',SRC_ICES+' "Dredges, seines and other" is the bottom-contacting total minus the otter and beam layers.',plot=(0.27,0,0.6,0),plot_h=2.2)
vgrid(ax)
for i,(n,v) in enumerate(rows):
    ax.barh(i,v,color=CORAL if i==2 else MUTED,height=0.55); label(ax,v+0.2,i,f'€{v:.1f}m',WHITE,va='center',fontsize=12)
ax.set_yticks(range(3)); ax.set_yticklabels([r[0] for r in rows],color=WHITE,fontsize=12); ax.set_xlim(0,14.5)
ax.xaxis.set_major_formatter(mt.FuncFormatter(lambda v,_: f'€{v:.0f}m'))
fig.savefig(O+'11_value_gear.png'); plt.close()
# 12: who fishes there
T=[('France',285),('Netherlands',107),('Ireland',99),('Belgium',67),('Spain',57),('Denmark',28),('Norway',28),('Germany',15),('Others (4 countries)',4)]
rows=[('United Kingdom',414)]+T; rows=rows[::-1]
fig,ax=frame('Who fishes there','Most of the boats fishing the Stage 3 sites fly a foreign flag',
 'Vessels 12 m and over recorded by satellite tracking using the gears Stage 3 would ban, inside the proposed management areas, 2016-19 and 2021, by flag',
 "Source: MMO, Stage 3 De Minimis Assessment (June 2025), Tables 3 and 4. Non-UK figure (681) counts each vessel once. The UK figure is the sum of four regional counts, so a boat fishing in two regions is counted twice: 414 is an upper bound. MMO puts landings at stake at £15.7m a year for EU boats and £3.5m for UK boats.",
 plot=(0.27,0,0.6,0),plot_h=3.6,eyebrow_color=GOLD)
vgrid(ax)
for i,(n,v) in enumerate(rows):
    c=GOLD if n=='United Kingdom' else (CORAL if n in('France','Belgium','Netherlands') else MUTED)
    ax.barh(i,v,color=c,height=0.6); label(ax,v+5,i,f'{v}' + (' (up to)' if n=='United Kingdom' else ''),WHITE,va='center',fontsize=11.5)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows],color=WHITE,fontsize=11.5); ax.set_xlim(0,480)
fig.savefig(O+'12_flags.png'); plt.close()
print('ok', p.round(2).to_dict())
