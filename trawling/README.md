# Bottom trawling in UK offshore marine protected areas

**Question:** when the UK banned bottom trawling in offshore marine protected areas (Stage 1 in 2022, Stage 2 in 2024), did trawling inside those sites actually fall?

**Data:** ICES OSPAR fishing-intensity layers, 2009-2025 (vessels of 12 metres and over), with JNCC, MMO and EMODnet site and habitat boundaries.

**Method:** each ban treated as a policy shock in a Poisson event study against waters 25-50 km away, checked with a wild cluster bootstrap and habitat-matched synthetic controls.

**Finding:** trawl hours inside the 15 banned sites fell an estimated 88% (95% interval 48% to 97%); every alternative specification shows a fall of 74% or more.

![Trawling falls by four-fifths once a ban takes effect](charts/04_event_study.png)

**Main limits:** vessels under 12 metres are not in the data, and with only 15 sites the intervals are wide. Without Dogger Bank, the largest single site, the estimate is -74%.

**Run it:** raw ICES data must be downloaded first. The data sources, run order, full results table and caveats are in [NOTES.md](NOTES.md).
