# Reproducing data in "Anti-PD-L2 immunotherapy is efficacious against melanoma in aged hosts through IL-17 and IFNγ signalling" with a random number generator

**Summary**

- **20 of 20 values of the `Ratio` column for the Tgd17 rows are reproduced exactly** in sheet "Fig. 6d" of the Source Data file, by R's default generator: `set.seed(0)`, 21 draws skipped, then `runif(20, 0.2, 1)`.
- The paper presents the sheet as data behind Fig. 6d: "IL17A and IFNG gene expression in Tγδ1/Tγδ17 subsets stratified by patient age", from "three pooled human melanoma scRNA-seq datasets". It does not say anything was simulated.
- The 21 Tgd1 `Ratio` values in the same sheet are all simple fractions (largest denominator 101); none of the 20 Tgd17 values is a fraction with a denominator up to 1,000 (item 1).
- The published figure's dot sizes track these `Ratio` values (Spearman rho 0.99 for Tgd1 dots, 0.88 for Tgd17 dots; `figure_dots.py`).

## Paper

Ontiveros C.O., Garcia M.G., Murray C.E., Deng Y., Bai H., Tanner C., Leung B., Li X., Padron A., Reyes R.M., Kancharla A., Soh K.T., Krishnan S., Chand D., Balasubramanian A., Hegner C., Jakubzick C.V., Gupta H.B., Turk M.J., Sundrud M., Conejo-Garcia J.R., Curiel T.J. "Anti-PD-L2 immunotherapy is efficacious against melanoma in aged hosts through IL-17 and IFNγ signalling." *Nature Communications* 2025; 16: 10176. [doi:10.1038/s41467-025-65025-2](https://doi.org/10.1038/s41467-025-65025-2) · [Europe PMC](https://europepmc.org/article/PMC/PMC12630879).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

`Nature-Communications-2025-PMC12630879-10.1038--s41467-025-65025-2-gamma-delta-t-cell-ratios.csv` is sheet "Fig. 6d" of the Source Data file `41467_2025_65025_MOESM4_ESM.xlsx`, transcribed as stored: 41 rows, columns `Tgd.Subtypes`, `Age`, `Expr`, `Ratio`, plus `sheet_row`. Rows 2–22 are Tgd1 (21 patient ages, 29–83), rows 23–42 Tgd17 (20 ages; age 56 has no Tgd17 row). Values are stored with 15 significant digits.

What the paper says about them:

- Fig. 6 legend: "a–g Data from three pooled human melanoma scRNA-seq datasets (GSE120575 n = 32 human donors, GSE72056 n = 19 human donors, GSE115978 n = 16 human donors)" and "d IL17A and IFNG gene expression in Tγδ1/Tγδ17 subsets stratified by patient age."
- Results, *Human γδ T cells experience immune changes with age*: "we mined publicly available human scRNA-seq data (GSE120575, GSE72056, GSE115978) and stratified γδ T cells by age and by distinct Tγδ1 and Tγδ17 subsets", and "expression of IFNγ and IL-17 in Tγδ1 and Tγδ17 populations, respectively, did not differ notably based on host age (Fig. 6d)."
- Methods, *Human scRNA-seq analysis*, data visualization: "Expression levels of PDCD1LG2 across cell types were visualized with color representing expression level and size indicating the percentage of cells expressing PDCD1LG2." The Fig. 6d legend labels dot size "percent (%)".
- Data availability: "No new sequencing data were generated for this study. Source data are provided with this paper."

No sentence about simulated, random, synthetic, illustrative or example values concerns this sheet. The paper names R and Seurat for the scRNA-seq work (Methods, *Mouse scRNA-seq analysis*: "The data were preprocessed and normalized using the Seurat package in R v.4.2").

## Finding

A program consistent with the numbers (R's default generator):

```r
set.seed(0)
invisible(runif(21))               # draws 0-20: 21 draws, not found in the sheet
Ratio_Tgd17 <- runif(20, 0.2, 1)   # draws 21-40, one per Tgd17 row, in sheet order
```

- **Values.** `Ratio` of the 20 Tgd17 rows = `0.2 + 0.8 * u`, so uniform on 0.2 to 1. The published values run from 0.2107 to 0.9478 (item 2).
- **Stream positions.** The 20 draws are consecutive (draws 21–40) and follow the sheet's row order, which is ascending age. 21 draws come before them, and the sheet has 21 Tgd1 rows; those draws match no cell (item 4).
- **Not derived.** The Tgd17 `Ratio` values are stored as the draws themselves, with no rounding step beyond Excel's 15 digits.
- **Disclosure.** The paper does not say these values were simulated or generated.

Run `python replay.py` (NumPy only; `rstream.py` reproduces R's generator) or `Rscript replay.R`. Each exits non-zero on any mismatch; `replay.py` writes `compare.csv`. Its last line:

    20 of 20 claimed Ratio values (Tgd17 rows) reproduced at the printed precision (15 significant digits)

## Published vs generated values

Generated values are shown to 15 significant digits, as stored. `diff` is published − generated in full double precision (compare.csv has the exact generated values). The 21 Tgd1 rows are in the CSV but are not claimed.

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">Tgd.Subtypes</th><th rowspan="2">Age</th><th colspan="3">Ratio</th><th rowspan="2">draw</th></tr>
<tr><th>published</th><th>generated</th><th>diff</th></tr>
<tr><td>23</td><td>Tgd17</td><td>29</td><td>0.947764184884727</td><td>0.947764184884727</td><td>-1.11e-16</td><td>21</td></tr>
<tr><td>24</td><td>Tgd17</td><td>33</td><td>0.369714017026126</td><td>0.369714017026126</td><td>-3.89e-16</td><td>22</td></tr>
<tr><td>25</td><td>Tgd17</td><td>48</td><td>0.721339012868703</td><td>0.721339012868703</td><td>4.44e-16</td><td>23</td></tr>
<tr><td>26</td><td>Tgd17</td><td>49</td><td>0.300444076769054</td><td>0.300444076769054</td><td>5.55e-17</td><td>24</td></tr>
<tr><td>27</td><td>Tgd17</td><td>52</td><td>0.413776534982026</td><td>0.413776534982026</td><td>3.33e-16</td><td>25</td></tr>
<tr><td>28</td><td>Tgd17</td><td>53</td><td>0.508891274034977</td><td>0.508891274034977</td><td>1.11e-16</td><td>26</td></tr>
<tr><td>29</td><td>Tgd17</td><td>60</td><td>0.210712266527116</td><td>0.210712266527116</td><td>-3.05e-16</td><td>27</td></tr>
<tr><td>30</td><td>Tgd17</td><td>62</td><td>0.505910365656018</td><td>0.505910365656018</td><td>-2.22e-16</td><td>28</td></tr>
<tr><td>31</td><td>Tgd17</td><td>64</td><td>0.895752676576376</td><td>0.895752676576376</td><td>1.11e-16</td><td>29</td></tr>
<tr><td>32</td><td>Tgd17</td><td>65</td><td>0.472279197350144</td><td>0.472279197350144</td><td>-3.89e-16</td><td>30</td></tr>
<tr><td>33</td><td>Tgd17</td><td>66</td><td>0.585664092376828</td><td>0.585664092376828</td><td>-1.11e-16</td><td>31</td></tr>
<tr><td>34</td><td>Tgd17</td><td>67</td><td>0.679652660340071</td><td>0.679652660340071</td><td>2.22e-16</td><td>32</td></tr>
<tr><td>35</td><td>Tgd17</td><td>68</td><td>0.594833045639098</td><td>0.594833045639098</td><td>2.22e-16</td><td>33</td></tr>
<tr><td>36</td><td>Tgd17</td><td>70</td><td>0.348974081128836</td><td>0.348974081128836</td><td>3.33e-16</td><td>34</td></tr>
<tr><td>37</td><td>Tgd17</td><td>72</td><td>0.86189865488559</td><td>0.86189865488559</td><td>0</td><td>35</td></tr>
<tr><td>38</td><td>Tgd17</td><td>73</td><td>0.734773390553892</td><td>0.734773390553892</td><td>2.22e-16</td><td>36</td></tr>
<tr><td>39</td><td>Tgd17</td><td>74</td><td>0.835391888581216</td><td>0.835391888581216</td><td>-3.33e-16</td><td>37</td></tr>
<tr><td>40</td><td>Tgd17</td><td>75</td><td>0.286354900710285</td><td>0.286354900710285</td><td>2.78e-16</td><td>38</td></tr>
<tr><td>41</td><td>Tgd17</td><td>79</td><td>0.778968756832182</td><td>0.778968756832182</td><td>-3.33e-16</td><td>39</td></tr>
<tr><td>42</td><td>Tgd17</td><td>83</td><td>0.529019543714821</td><td>0.529019543714821</td><td>-3.33e-16</td><td>40</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Fractions.** All 21 Tgd1 `Ratio` values equal a fraction k/n of whole cells with n ≤ 101 (30/101, 2/7, 5/11, 34/87, 5/16, …). None of the 20 Tgd17 values equals any k/n with n ≤ 1,000.
2. **Distribution.** The Tgd17 values lie between 0.2107 and 0.9478 (mean 0.579); a Kolmogorov–Smirnov test of (Ratio − 0.2)/0.8 against uniform(0, 1) gives p = 0.96. Tgd1 values lie between 0.1111 and 0.8000 (mean 0.346), 3 of 21 below 0.2; no Tgd17 value is below 0.2.
3. **Expr vs Ratio.** Within Tgd1, `Expr` and `Ratio` rise together (Spearman rho +0.93, p = 1.5e-09, n = 21); within Tgd17 they are unrelated (rho −0.02, p = 0.95, n = 20). All 20 Tgd17 `Expr` values are negative (−8.98 to −5.29); all Tgd1 values are positive (1.12 to 6.64).
4. **Stream bookkeeping.** In sheet order, Tgd17 `Ratio` equals draws 21–40 in order for 20 of 20 rows. Tgd1 `Ratio` equals draws 0–20 (as `0.2 + 0.8u` or as `u`) for 0 of 21 rows.
5. **Text vs data.** The paper says IFNγ and IL-17 expression "did not differ notably based on host age". `Ratio` against `Age` gives Spearman rho +0.07 (Tgd1, p = 0.76) and +0.16 (Tgd17, p = 0.51). Mean Ratio for age < 67 vs age > 67: Tgd1 0.364 (n = 12) vs 0.300 (n = 8); Tgd17 0.539 (n = 11) vs 0.621 (n = 8). These do not test the paper's statement, which concerns expression, and the cell counts behind each Ratio are not in the sheet.

## Is Fig. 6d plotted from these values?

`python figure_dots.py` (needs the open-access PDF in `sources/`, Pillow and poppler) measures the height of each dot in the published panel. Dot height against `Ratio`: Tgd1 rho = 0.989 (21 dots), Tgd17 rho = 0.881 (20 dots), with no Tgd17 dot at age 56, where the sheet has no row. The legend dots for 0, 50 and 100 % measure 18, 37 and 55 px. The measurement is rough (hand-set crop, overlapping dots), but the figure is consistent with being drawn from this `Ratio` column, Tgd17 included.

## Not explained

- **Tgd1 `Ratio` (21 rows)** and **both `Expr` columns (41 rows).** `rngdetect screen` of each column on its own, against every generator and seed of the main index (CPU, ordered, sorted and trend matching), finds no hit (`screen/out_tgd1_ratio`, `out_tgd1_expr`, `out_tgd17_expr`; the Tgd17 `Ratio` control gives a tier-1 hit). The Tgd1 values look like counts of cells.
- **Draws 0–20.** Nothing in the sheet equals them. That 21 equals the number of Tgd1 rows may be a coincidence or may reflect an earlier use of the stream.
- **Where the Tgd17 `Ratio` values would otherwise come from.** The Tgd17 values are not fractions of whole cells, unlike Tgd1, and do not track `Expr` (items 1 and 3). We cannot say whether they replaced counts, were a placeholder, or arose in another way.
- **The sign and scale of Tgd17 `Expr`** (all negative) is not described in the paper.
- **The rest of the workbook.** The screen tested 299 numeric sequences in this workbook and filed this one finding (the screen's run record); that is a screen result, not proof that no other cell is generated.

## Open checks

- The GEO datasets (GSE120575, GSE72056, GSE115978) were not downloaded, so the Tgd17 fractions were not recomputed from cell-level data.
- No earlier version was found: Europe PMC (journal articles and preprints) searched by title terms and first author returned only the published paper. The search is not exhaustive.
- The Fig. 6c percentages (16.1 % young, 22.7 % old) and Fig. 6e/f/g are not in this sheet's columns and were not compared.
- The figure measurement (`figure_dots.py`) is approximate; at similar ratios the Tgd17 dots measure larger than the Tgd1 dots (about 37–40 px at Ratio 0.30–0.37 against 31 px), which we did not resolve.

## Technical notes

- Stream positions are 0-based draws after `set.seed(0)`. R scrambles the seed with a linear congruential generator, fills the 624-word Mersenne Twister state and scales each 32-bit word by 2^-32. `rstream.py` does this in NumPy.
- `runif(20, 0.2, 1)` is `0.2 + (1 − 0.2) * u`; `replay.R` checks that it equals `0.2 + 0.8 * runif(41)[22:41]` exactly.
- A value counts as reproduced when the generated value printed with `%.15g` equals the stored value; the largest |diff| is 4.4e-16 (`compare.csv`).

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2025_65025_MOESM4_ESM.xlsx [Fig. 6d], column 'Ratio' | — (R's generator) | R: `set.seed(0)`, then `runif(41, 0.2, 1.0)` | 21–40 | 20 of 20 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py` and `replay.R`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `Nature-Communications-2025-PMC12630879-10.1038--s41467-025-65025-2-gamma-delta-t-cell-ratios.csv` | sheet "Fig. 6d" of the Source Data file, transcribed (41 rows) |
| `replay.py`, `rstream.py` | regenerates the Tgd17 `Ratio` values with NumPy (R's generator in plain NumPy) and compares every cell; exits non-zero on any mismatch |
| `replay.R` | the same recipe in base R |
| `checks.py` | consistency checks that need no generator |
| `figure_dots.py` | rough check that the published Fig. 6d dot sizes follow `Ratio` (needs `sources/` PDF) |
| `compare.csv` | published, generated (exact generator output) and diff (published − generated), with the draw used, written by `replay.py` |
| `screen/` | `rngdetect screen` input columns and output for the Tgd1/Tgd17 columns, plus the original findings and run metadata |
| `sources/` | the article PDF and Source Data workbook for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.R`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
Rscript replay.R
python figure_dots.py
cd rngdetect_replay_kit && python replay.py && Rscript replay.R
```

**Funding stated** (Acknowledgements). "C.O.O. was supported by NCI F31 CA281345. C.E.M. was supported by the Graduate Research in Immunology Program training grant NIH T32 AI138944 and the National Center for Advancing Translational Sciences, National Institutes of Health, through Grant TL1 TR002647. C.O.O, M.G.G, C.E.M, and R.M.R were supported by the South Texas Medical Scientist Training Program at UT Health San Antonio (T32GM113896, T32GM145432). T.J.C. received funding from NCI (CA054174, CA268641, CA023108, CA292467), The Clayton Foundation, The Skinner Endowment, the Owens Foundation, Guyre funds, Lawton Family Funds, and the Gmelich Chair. C.V.J. received funding from NIH (HL115334, HL135001, HL155458). M.J.T. received funding from NCI (CA254042, CA22502), the Knights of the York Cross of Honour, USA, and the O. Ross McIntyre, M.D. Endowment. M.S. received startup funding from the Dartmouth Cancer Center."
