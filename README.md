There have been about 500 coup attempts in the world since 1950, and half of them succeeded. Bolivia has had the most, 24, followed by Argentina with 20 and Sudan with 17. This dataset lists every one, with its date, country and whether it succeeded, from Jonathan Powell and Clayton Thyne's widely used list. Successful coups are rising again: the 2020s have already seen 13, more than in the whole of the 2010s (11). Eleven of the 13 were in Africa: Mali twice, Burkina Faso twice, Guinea, Niger, Chad, Gabon, Sudan, Madagascar and Guinea-Bissau.

## What stands out

- **The 1960s were the peak**: 67 successful and 56 failed coups. 1963 alone had 12 successful coups.
- **Coups nearly died out after the Cold War.** Successful coups fell from 38 in the 1980s to 22 in the 1990s, 12 in the 2000s and 11 in the 2010s.
- **The 2020s reversed that for successful coups**, with 13 successful and 8 failed attempts from January 2020 to August 2026; outside Africa, Myanmar (2021) and Bangladesh (2024). Total attempts (21) are still just below the 2010s (22).
- **Bolivia has had the most coup attempts** since 1950 (24, 11 of them successful), followed by Argentina (20) and Sudan (17).

## Data

- `data/coups.csv`: one row per coup attempt (497 rows), 1950 to 29 August 2026: date, country, Correlates of War country code, region and outcome.
- `data/annual.csv`: successful and failed attempts each year, 1950 to 2026 (2026 to 29 August).

Powell and Thyne define a coup as an illegal and overt attempt by the military or other elites within the state apparatus to unseat the sitting executive; it counts as successful if the plotters hold power for at least seven days. Regions follow the Correlates of War code blocks, which put Egypt and Turkey in the Middle East. The latest attempt, in Niger on 29 August 2026, is provisionally coded as failed; the authors said they would update its outcome and that larger revisions to the data are coming.

## Source and licence

Jonathan Powell and Clayton Thyne, [Global Instances of Coups, 1950-Present](https://jonathanmpowell.com/coups/), version of 29 August 2026 ([CSV](https://jonathanmpowell.com/wp-content/uploads/2026/08/pt_20260829.csv)). Cite as: Powell, Jonathan M. and Clayton L. Thyne (2011), [Global instances of coups from 1950 to 2010: A new dataset](https://doi.org/10.1177/0022343310397436), Journal of Peace Research 48(2): 249-259.

The authors publish the list as a free download and state no licence or restriction; the citation above is their standard reference for it. It is a list of facts (dates and outcomes of events), and we label the package CC-BY-4.0 to carry the attribution.

## Upkeep

Frozen snapshot of version V2026.08.29, retrieved on 19 December 2026. The authors update the list after each coup attempt under a new file name; check their page for later versions. The source file is in `archive/` with its checksum in `datapackage.json`; `python3 scripts/build.py` rebuilds both CSVs from it.
