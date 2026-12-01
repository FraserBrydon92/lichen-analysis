# Landed value (ICES TOT_VAL, EUR) inside protection zones by gear and year, area-weighted by c-square overlap.
# Zones: existing bans, Stage 3 sites, and the Southern North Sea MPA minus both. Output: results/value_by_gear.csv.
# The store has no separate demersal seine layer, so 'dredge/other' = Total - Otter - Beam.
import geopandas as gpd, pandas as pd, numpy as np
import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))  # the trawling/ folder
B=ROOT+'/'
z=gpd.read_file(B+'results/zones.gpkg').to_crs(3035)
j=gpd.read_file(B+'bounds/jncc/c20251203_OffshoreMPAs_WGS84.shp')
sns=j[j.SITE_NAME=='Southern North Sea'].to_crs(3035).dissolve().geometry.iloc[0]
sns=sns.difference(z.union_all())   # remove any part already counted as existing ban or Stage 3
groups={'Existing ban':z[z.group=='Existing ban'].union_all(),'Stage 3':z[z.group=='Stage 3'].union_all(),'Southern North Sea (no ban)':sns}
lut=gpd.read_file(B+'ices/csquares.gpkg').to_crs(3035); lut['a']=lut.area; sidx=lut.sindex
W={}
for g,geom in groups.items():
    sub=lut.iloc[sidx.query(geom,predicate='intersects')]
    W[g]=(sub.cSquare.values,(sub.intersection(geom).area/sub['a']).values, geom.area/1e6)
rows=[]
for y in range(2009,2026):
    L={k:pd.read_parquet(f'{B}ices/store/AnnexCategory_{k}_{y}.parquet').set_index('cSquare') for k in ['Total','Otter_trawl','Beam_trawl']}
    for g,(ids,f,a) in W.items():
        v={k:(L[k].reindex(ids).TOT_VAL.fillna(0).values*f).sum() for k in L}
        h={k:(L[k].reindex(ids).FISH_HRS.fillna(0).values*f).sum() for k in L}
        kg=(L['Total'].reindex(ids).TOT_WT.fillna(0).values*f).sum()
        rows.append(dict(group=g,year=y,area_km2=a,val_total=v['Total'],val_otter=v['Otter_trawl'],val_beam=v['Beam_trawl'],
                         val_dredge_other=max(v['Total']-v['Otter_trawl']-v['Beam_trawl'],0),hrs_total=h['Total'],wt_total=kg))
D=pd.DataFrame(rows); D.to_csv(B+'results/value_by_gear.csv',index=False)
p=D[D.year.between(2023,2025)].groupby('group').mean(numeric_only=True)
print((p[[c for c in p if c.startswith('val')]]/1e6).round(2)); print(p[['hrs_total','wt_total','area_km2']].round(0))
print((D.pivot(index='year',columns='group',values='val_total')/1e6).round(2))
