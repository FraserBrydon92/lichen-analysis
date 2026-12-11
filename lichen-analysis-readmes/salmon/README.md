# Scottish salmon, sea lice and rod catch

**Question:** is salmon farming why Scotland's rivers are emptying?

**Data:** Marine Directorate open data: 74 years of rod catch (1952-2025), weekly farm lice counts (34,507 site-weeks, 2021-2025), farm production returns, and lice counts on 26,068 wild sea trout (1997-2024).

**Method:** tested the missing farm counts against each site's own normal level, related wild lice to farm biomass with sea temperature allowed for, and checked the west-east catch comparison across every reasonable time window.

**Finding:** 18% of weekly farm lice counts are missing, and the gaps fall when lice are high, so the published national average runs about 5 to 10% low. Farms raise lice on wild sea trout, but the catch records do not show that reaching river populations.

![The weeks nobody counts are the weeks with the most lice](outputs/figures/salmon_13_nocount.png)

**Main limits:** rod catch is the only long series and angler effort was not logged until 2023; lice sampling locations are not published, so the farm link is an association rather than a dose-response.

**Run it:** the processed data is committed, so `python src/10_missing_counts.py` runs on a fresh clone. Stages, datasets and caveats are in [NOTES.md](NOTES.md). Plain-English summary: [Scottish Salmon Briefing](https://claude.ai/artifact/2FH4RHga3QieFZMPe9cmUN).
