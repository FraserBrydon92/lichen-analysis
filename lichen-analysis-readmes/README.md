<img src="assets/brand/lichen-logo-lockup.png" alt="Lichen" width="260">

# Lichen: data and analysis

**Question:** what does public data actually show about nature, climate and the money behind them - and where does it mislead?

**Data:** ICES fishing-effort data, Marine Directorate salmon, sea trout and farm records, and Global Fishing Watch vessel tracking.

**Method:** each analysis starts from the raw public files, tests the data before trusting it, and states what it cannot show.

**Headline:** UK bans on bottom trawling cut trawling inside protected areas by an estimated 88% (95% interval 48% to 97%).

![Trawling falls by four-fifths once a ban takes effect](trawling/charts/04_event_study.png)

**One-page summary of all three investigations: [portfolio.pdf](portfolio.pdf)**

This repository holds the code, derived data and charts behind [Lichen](https://fraserbrydon.substack.com), written by Fraser Brydon. Anyone can check it, rerun it or argue with it.

## The three investigations

| Folder | Question | Headline finding |
|---|---|---|
| [`trawling/`](trawling/) | When a UK offshore marine protected area bans bottom trawling, does the trawling stop? | Trawl hours inside 15 banned sites fell an estimated 88% against comparison waters (95% interval 48% to 97%). Every one of nine alternative specifications shows a fall of 74% or more |
| [`salmon/`](salmon/) | Is salmon farming why Scotland's rivers are emptying? | 18% of weekly farm lice counts are missing, and not at random: the gaps fall when lice are high, so the published national average runs about 5 to 10% low. Farms raise lice on wild sea trout; the catch records do not show that reaching river populations |
| [`fisheries-effort/`](fisheries-effort/) | Are more fishing vessels switching off their tracking? | The number of vessels going dark for over 24 hours rose 29% from 2019 to 2023, but the monitored fleet grew by a third. As a share, it was flat at about 2.2%, then fell to 1.5% |

Each folder has a short README with the question, data, method and finding, and a `NOTES.md` with the full working, run order and caveats.

## Two decisions worth knowing about

- **A comparison not made.** A 2019 Dogger Bank export could not be shown to cover the same area as the 2024 one (57 vessels and 3,050 hours against 30 vessels and 14,463 hours), so the before-and-after was not published. See [`fisheries-effort/`](fisheries-effort/).
- **A false rise removed.** Global Fishing Watch shows trawling at Dogger Bank rising after the 2022 ban. Matching vessels to the wind farm's notices to mariners shows guard and survey boats make up at least 81% of those 2024 hours. See [`trawling/NOTES.md`](trawling/NOTES.md).

## What is and isn't here

- **Included:** analysis scripts, the derived tables they produce, and the published charts. The salmon analysis runs on a fresh clone with no downloads.
- **Not included:** raw source data, which is large and belongs to its publishers. Each folder says where to get it and where to put it.
- **Licences:** code is MIT-licensed. Derived data stays under its publishers' terms; see [DATA_SOURCES.md](DATA_SOURCES.md).

## Running the code

Python 3.11 or later, then `pip install -r requirements.txt` and follow the run order in each folder.

## Corrections

If you find an error, open an issue or reply to the newsletter. Confirmed errors are fixed here and noted in the published piece.
