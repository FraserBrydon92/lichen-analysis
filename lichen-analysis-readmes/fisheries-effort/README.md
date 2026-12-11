# Fishing effort and vessel tracking

**Question:** are more fishing vessels switching off their tracking, and what does one year of trawling at Dogger Bank look like?

**Data:** Global Fishing Watch vessel insights, 2019-2025 (118,073 to 157,674 fishing vessels a year), and a 2024 fishing-hours export for one Dogger Bank polygon.

**Method:** compared the count of vessels with a tracking gap of over 24 hours against the size of the fleet being watched each year.

**Finding:** the count rose 29% from 2019 to 2023, but the monitored fleet grew by a third. As a share it was flat at about 2.2%, then fell to 1.5%. The rise is mostly a bigger denominator.

![The count and the rate tell different stories](outputs/figures/ais_disabling_rate.png)

**A comparison not made:** the 2019 Dogger Bank export could not be shown to cover the same area as 2024 (57 vessels and 3,050 hours against 30 and 14,463), so no before-and-after is published. Re-exporting 2019 for the saved polygon would close it.

**Main limits:** tracking gaps cannot be separated from transponder faults or poor reception, and coverage improved over the period.

**Run it:** raw data must be exported from Global Fishing Watch; see `data/raw/README.md`. Full working is in [NOTES.md](NOTES.md).
