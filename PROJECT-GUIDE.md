# Project guide: vanderplas.handbook

`vanderplas.handbook` is a learnr2 tutorial package with 56 tutorials,
one per substantive chapter notebook of *Python Data Science Handbook*
by Jake VanderPlas, covering **IPython** and **Jupyter** workflows (Part
I), **NumPy** array computation (Part II), **pandas** data manipulation
(Part III), **Matplotlib** and **Seaborn** visualization (Part IV), and
**Scikit-Learn** machine learning (Part V).

## Read first: making-tutorials

The rules for every tutorial live in
**[learnr2-tutorials/making-tutorials](https://github.com/learnr2-tutorials/making-tutorials)**
(locally:
[`../making-tutorials/`](https://learnr2-tutorials.github.io/making-tutorials/)):
its
[guide](https://github.com/learnr2-tutorials/making-tutorials/blob/main/guide.md)
and [style
rules](https://github.com/learnr2-tutorials/making-tutorials/blob/main/style.md).
Read them first. They are the default wherever this file is silent.

This file is the package’s `PROJECT-GUIDE.md`, which the guide requires
of every collection (§1, *The project guide*). It says only what is
specific to this package: its source, what the guide leaves to the
project, and the departures. `CLAUDE.md` only imports it. Both are
build-ignored.

## The source

**[*Python Data Science
Handbook*](https://jakevdp.github.io/PythonDataScienceHandbook/)** by
Jake VanderPlas. Its Jupyter notebook source is
[jakevdp/PythonDataScienceHandbook](https://github.com/jakevdp/PythonDataScienceHandbook)
(`notebooks/*.ipynb`; the `master` branch carries the 2nd-edition
notebooks published in 2023, while the free HTML pages live at
`https://jakevdp.github.io/PythonDataScienceHandbook/<notebook>.html`).
Work from the notebook Markdown cells on `master` so copied sentences
are exact and deprecated APIs removed in the 2nd edition
(`DataFrame.ix`, `Basemap`) stay out.

**License: [CC BY-NC-ND 3.0
US](https://creativecommons.org/licenses/by-nc-nd/3.0/us/)** for the
book’s text, and **[MIT](https://opensource.org/licenses/MIT)** for its
code. The book’s website links
`https://creativecommons.org/licenses/by-nc-nd/3.0/us/legalcode` (CC
BY-NC-ND 3.0 US), whereas `LICENSE-TEXT` in the repository holds the CC
BY-NC-ND 3.0 Unported deed; per guide §7 (*The source’s license*), we
cite the website.

**The guide’s *unaltered or not at all* rules apply** (§7, *The source’s
license*):

- Any sentence copied from the chapter notebook’s Markdown cells must
  appear **character-for-character unaltered** (no changed pronoun, no
  “tutorial” for “chapter”, no trimmed clause, no altered Markdown).
  Every other sentence is written completely in our own words.
- Skip sentences that cite Jupyter `In [1]:` prompts, Conda
  installation, Python 2, cross-references to other chapters or unshown
  figures, or deprecated arguments.
- Include no chapter summary paragraph in `## Summary`.
- Acknowledge in the last paragraph of every tutorial’s `## Summary`
  with:
  `Many sentences in this tutorial come from the chapter, unaltered, used under the book's [CC BY-NC-ND 3.0 US license](https://creativecommons.org/licenses/by-nc-nd/3.0/us/).`
- Check every tutorial with
  `python3 tools/verbatim.py <tutorial.qmd> <chapter.ipynb>`, which
  verifies verbatim `BOOK` sentences and exits non-zero if any `NEAR!`
  sentence shares an 8+ word run without being exact verbatim.

Each substantive notebook’s tutorial (skipping tiny part-landing stubs
`00.00`, `01.00`, `02.00`, `03.00`, `05.00`, “Further Resources” stubs
`01.08`, `03.13`, `04.15`, `05.15`, removed `04.13` Basemap, and `06.00`
Appendix):

| \# | Directory | Chapter | Source notebook |
|----|----|----|----|
| 1 | `help-and-documentation` | [Help and Documentation in IPython](https://jakevdp.github.io/PythonDataScienceHandbook/01.01-help-and-documentation.html) | `01.01-Help-And-Documentation.ipynb` |
| 2 | `keyboard-shortcuts` | [Keyboard Shortcuts in the IPython Shell](https://jakevdp.github.io/PythonDataScienceHandbook/01.02-shell-keyboard-shortcuts.html) | `01.02-Shell-Keyboard-Shortcuts.ipynb` |
| 3 | `magic-commands` | [IPython Magic Commands](https://jakevdp.github.io/PythonDataScienceHandbook/01.03-magic-commands.html) | `01.03-Magic-Commands.ipynb` |
| 4 | `input-output-history` | [Input and Output History](https://jakevdp.github.io/PythonDataScienceHandbook/01.04-input-output-history.html) | `01.04-Input-Output-History.ipynb` |
| 5 | `shell-commands` | [IPython and Shell Commands](https://jakevdp.github.io/PythonDataScienceHandbook/01.05-ipython-and-shell-commands.html) | `01.05-IPython-And-Shell-Commands.ipynb` |
| 6 | `errors-and-debugging` | [Errors and Debugging](https://jakevdp.github.io/PythonDataScienceHandbook/01.06-errors-and-debugging.html) | `01.06-Errors-and-Debugging.ipynb` |
| 7 | `timing-and-profiling` | [Profiling and Timing Code](https://jakevdp.github.io/PythonDataScienceHandbook/01.07-timing-and-profiling.html) | `01.07-Timing-and-Profiling.ipynb` |
| 8 | `understanding-data-types` | [Understanding Data Types in Python](https://jakevdp.github.io/PythonDataScienceHandbook/02.01-understanding-data-types.html) | `02.01-Understanding-Data-Types.ipynb` |
| 9 | `numpy-array-basics` | [The Basics of NumPy Arrays](https://jakevdp.github.io/PythonDataScienceHandbook/02.02-the-basics-of-numpy-arrays.html) | `02.02-The-Basics-Of-NumPy-Arrays.ipynb` |
| 10 | `universal-functions` | [Computation on NumPy Arrays: Universal Functions](https://jakevdp.github.io/PythonDataScienceHandbook/02.03-computation-on-arrays-ufuncs.html) | `02.03-Computation-on-arrays-ufuncs.ipynb` |
| 11 | `array-aggregations` | [Aggregations: Min, Max, and Everything In Between](https://jakevdp.github.io/PythonDataScienceHandbook/02.04-computation-on-arrays-aggregates.html) | `02.04-Computation-on-arrays-aggregates.ipynb` |
| 12 | `array-broadcasting` | [Computation on Arrays: Broadcasting](https://jakevdp.github.io/PythonDataScienceHandbook/02.05-computation-on-arrays-broadcasting.html) | `02.05-Computation-on-arrays-broadcasting.ipynb` |
| 13 | `boolean-arrays-and-masks` | [Comparisons, Masks, and Boolean Logic](https://jakevdp.github.io/PythonDataScienceHandbook/02.06-boolean-arrays-and-masks.html) | `02.06-Boolean-Arrays-and-Masks.ipynb` |
| 14 | `fancy-indexing` | [Fancy Indexing](https://jakevdp.github.io/PythonDataScienceHandbook/02.07-fancy-indexing.html) | `02.07-Fancy-Indexing.ipynb` |
| 15 | `sorting-arrays` | [Sorting Arrays](https://jakevdp.github.io/PythonDataScienceHandbook/02.08-sorting.html) | `02.08-Sorting.ipynb` |
| 16 | `structured-arrays` | [Structured Data: NumPy’s Structured Arrays](https://jakevdp.github.io/PythonDataScienceHandbook/02.09-structured-data-numpy.html) | `02.09-Structured-Data-NumPy.ipynb` |
| 17 | `pandas-objects` | [Introducing Pandas Objects](https://jakevdp.github.io/PythonDataScienceHandbook/03.01-introducing-pandas-objects.html) | `03.01-Introducing-Pandas-Objects.ipynb` |
| 18 | `indexing-and-selection` | [Data Indexing and Selection](https://jakevdp.github.io/PythonDataScienceHandbook/03.02-data-indexing-and-selection.html) | `03.02-Data-Indexing-and-Selection.ipynb` |
| 19 | `operations-in-pandas` | [Operating on Data in Pandas](https://jakevdp.github.io/PythonDataScienceHandbook/03.03-operations-in-pandas.html) | `03.03-Operations-in-Pandas.ipynb` |
| 20 | `handling-missing-data` | [Handling Missing Data](https://jakevdp.github.io/PythonDataScienceHandbook/03.04-missing-values.html) | `03.04-Missing-Values.ipynb` |
| 21 | `hierarchical-indexing` | [Hierarchical Indexing](https://jakevdp.github.io/PythonDataScienceHandbook/03.05-hierarchical-indexing.html) | `03.05-Hierarchical-Indexing.ipynb` |
| 22 | `concat-and-append` | [Combining Datasets: Concat and Append](https://jakevdp.github.io/PythonDataScienceHandbook/03.06-concat-and-append.html) | `03.06-Concat-And-Append.ipynb` |
| 23 | `merge-and-join` | [Combining Datasets: Merge and Join](https://jakevdp.github.io/PythonDataScienceHandbook/03.07-merge-and-join.html) | `03.07-Merge-and-Join.ipynb` |
| 24 | `aggregation-and-grouping` | [Aggregation and Grouping](https://jakevdp.github.io/PythonDataScienceHandbook/03.08-aggregation-and-grouping.html) | `03.08-Aggregation-and-Grouping.ipynb` |
| 25 | `pivot-tables` | [Pivot Tables](https://jakevdp.github.io/PythonDataScienceHandbook/03.09-pivot-tables.html) | `03.09-Pivot-Tables.ipynb` |
| 26 | `vectorized-strings` | [Vectorized String Operations](https://jakevdp.github.io/PythonDataScienceHandbook/03.10-working-with-strings.html) | `03.10-Working-With-Strings.ipynb` |
| 27 | `working-with-time-series` | [Working with Time Series](https://jakevdp.github.io/PythonDataScienceHandbook/03.11-working-with-time-series.html) | `03.11-Working-with-Time-Series.ipynb` |
| 28 | `eval-and-query` | [High-Performance Pandas: eval() and query()](https://jakevdp.github.io/PythonDataScienceHandbook/03.12-performance-eval-and-query.html) | `03.12-Performance-Eval-and-Query.ipynb` |
| 29 | `intro-to-matplotlib` | [Visualization with Matplotlib](https://jakevdp.github.io/PythonDataScienceHandbook/04.00-introduction-to-matplotlib.html) | `04.00-Introduction-To-Matplotlib.ipynb` |
| 30 | `simple-line-plots` | [Simple Line Plots](https://jakevdp.github.io/PythonDataScienceHandbook/04.01-simple-line-plots.html) | `04.01-Simple-Line-Plots.ipynb` |
| 31 | `simple-scatter-plots` | [Simple Scatter Plots](https://jakevdp.github.io/PythonDataScienceHandbook/04.02-simple-scatter-plots.html) | `04.02-Simple-Scatter-Plots.ipynb` |
| 32 | `visualizing-errors` | [Visualizing Errors](https://jakevdp.github.io/PythonDataScienceHandbook/04.03-errorbars.html) | `04.03-Errorbars.ipynb` |
| 33 | `density-and-contour` | [Density and Contour Plots](https://jakevdp.github.io/PythonDataScienceHandbook/04.04-density-and-contour-plots.html) | `04.04-Density-and-Contour-Plots.ipynb` |
| 34 | `histograms-and-binnings` | [Histograms, Binnings, and Density](https://jakevdp.github.io/PythonDataScienceHandbook/04.05-histograms-and-binnings.html) | `04.05-Histograms-and-Binnings.ipynb` |
| 35 | `customizing-legends` | [Customizing Plot Legends](https://jakevdp.github.io/PythonDataScienceHandbook/04.06-customizing-legends.html) | `04.06-Customizing-Legends.ipynb` |
| 36 | `customizing-colorbars` | [Customizing Colorbars](https://jakevdp.github.io/PythonDataScienceHandbook/04.07-customizing-colorbars.html) | `04.07-Customizing-Colorbars.ipynb` |
| 37 | `multiple-subplots` | [Multiple Subplots](https://jakevdp.github.io/PythonDataScienceHandbook/04.08-multiple-subplots.html) | `04.08-Multiple-Subplots.ipynb` |
| 38 | `text-and-annotation` | [Text and Annotation](https://jakevdp.github.io/PythonDataScienceHandbook/04.09-text-and-annotation.html) | `04.09-Text-and-Annotation.ipynb` |
| 39 | `customizing-ticks` | [Customizing Ticks](https://jakevdp.github.io/PythonDataScienceHandbook/04.10-customizing-ticks.html) | `04.10-Customizing-Ticks.ipynb` |
| 40 | `settings-and-stylesheets` | [Customizing Matplotlib: Configurations and Stylesheets](https://jakevdp.github.io/PythonDataScienceHandbook/04.11-settings-and-stylesheets.html) | `04.11-Settings-and-Stylesheets.ipynb` |
| 41 | `three-dimensional-plots` | [Three-Dimensional Plotting in Matplotlib](https://jakevdp.github.io/PythonDataScienceHandbook/04.12-three-dimensional-plotting.html) | `04.12-Three-Dimensional-Plotting.ipynb` |
| 42 | `seaborn-visualization` | [Visualization with Seaborn](https://jakevdp.github.io/PythonDataScienceHandbook/04.14-visualization-with-seaborn.html) | `04.14-Visualization-With-Seaborn.ipynb` |
| 43 | `what-is-machine-learning` | [What Is Machine Learning?](https://jakevdp.github.io/PythonDataScienceHandbook/05.01-what-is-machine-learning.html) | `05.01-What-Is-Machine-Learning.ipynb` |
| 44 | `introducing-scikit-learn` | [Introducing Scikit-Learn](https://jakevdp.github.io/PythonDataScienceHandbook/05.02-introducing-scikit-learn.html) | `05.02-Introducing-Scikit-Learn.ipynb` |
| 45 | `model-validation` | [Hyperparameters and Model Validation](https://jakevdp.github.io/PythonDataScienceHandbook/05.03-hyperparameters-and-model-validation.html) | `05.03-Hyperparameters-and-Model-Validation.ipynb` |
| 46 | `feature-engineering` | [Feature Engineering](https://jakevdp.github.io/PythonDataScienceHandbook/05.04-feature-engineering.html) | `05.04-Feature-Engineering.ipynb` |
| 47 | `naive-bayes` | [In Depth: Naive Bayes Classification](https://jakevdp.github.io/PythonDataScienceHandbook/05.05-naive-bayes.html) | `05.05-Naive-Bayes.ipynb` |
| 48 | `linear-regression` | [In Depth: Linear Regression](https://jakevdp.github.io/PythonDataScienceHandbook/05.06-linear-regression.html) | `05.06-Linear-Regression.ipynb` |
| 49 | `support-vector-machines` | [In-Depth: Support Vector Machines](https://jakevdp.github.io/PythonDataScienceHandbook/05.07-support-vector-machines.html) | `05.07-Support-Vector-Machines.ipynb` |
| 50 | `random-forests` | [In-Depth: Decision Trees and Random Forests](https://jakevdp.github.io/PythonDataScienceHandbook/05.08-random-forests.html) | `05.08-Random-Forests.ipynb` |
| 51 | `principal-components` | [In Depth: Principal Component Analysis](https://jakevdp.github.io/PythonDataScienceHandbook/05.09-principal-component-analysis.html) | `05.09-Principal-Component-Analysis.ipynb` |
| 52 | `manifold-learning` | [In-Depth: Manifold Learning](https://jakevdp.github.io/PythonDataScienceHandbook/05.10-manifold-learning.html) | `05.10-Manifold-Learning.ipynb` |
| 53 | `k-means-clustering` | [In Depth: k-Means Clustering](https://jakevdp.github.io/PythonDataScienceHandbook/05.11-k-means.html) | `05.11-K-Means.ipynb` |
| 54 | `gaussian-mixtures` | [In Depth: Gaussian Mixture Models](https://jakevdp.github.io/PythonDataScienceHandbook/05.12-gaussian-mixtures.html) | `05.12-Gaussian-Mixtures.ipynb` |
| 55 | `kernel-density` | [In-Depth: Kernel Density Estimation](https://jakevdp.github.io/PythonDataScienceHandbook/05.13-kernel-density-estimation.html) | `05.13-Kernel-Density-Estimation.ipynb` |
| 56 | `face-detection-pipeline` | [Application: A Face Detection Pipeline](https://jakevdp.github.io/PythonDataScienceHandbook/05.14-image-features.html) | `05.14-Image-Features.ipynb` |

## What this package sets

- **Package name:** `vanderplas.handbook` takes author Jake VanderPlas’s
  surname and `handbook` from *Python Data Science Handbook*,
  distinguishing it from *A Whirlwind Tour of Python* and Wes McKinney’s
  *Python for Data Analysis*.
- **Reference tutorial:** `inst/tutorials/array-aggregations/`. Copy its
  patterns.
- **Voice questions:** Every tutorial includes one sentence in
  `## Introduction` telling students to open the tutorial in Chrome or
  Edge, and includes 3 to 4 voice questions
  (`allow_audio = TRUE, allow_text = FALSE, max_seconds = 45`) after
  finished plots, summary tables, or recent knowledge drops.
- **Shared datasets:** Each external dataset ships once in the `data/`
  directory of the first tutorial that uses it, with provenance recorded
  in `data/README.txt`:
  - `president_heights.csv` in `array-aggregations` (#11)
  - `Seattle2014.csv` in `boolean-arrays-and-masks` (#13)
  - `penguins.csv` in `help-and-documentation` (#1)
  - `state-abbrevs.csv`, `state-areas.csv`, and `state-population.csv`
    in `merge-and-join` (#23)
  - `planets.csv` in `aggregation-and-grouping` (#24)
  - `births.csv` and `titanic.csv` in `pivot-tables` (#25)
  - `recipes_sample.json.gz` (a reproducible 3,000-row random sample of
    the book’s 173,278-line `recipeitems.json.gz`, disclosed in the
    tutorial) in `vectorized-strings` (#26)
  - `FremontBridge.csv.gz` in `working-with-time-series` (#27)
  - `california_cities.csv` in `customizing-legends` (#35)
  - `marathon-data.csv` and `tips.csv` in `seaborn-visualization` (#42)
  - `newsgroups_4cat.csv.gz` (a stratified offline extract of the
    chapter’s four 20-Newsgroups categories) in `naive-bayes` (#47)
  - `SeattleWeather.csv` in `linear-regression` (#48) Later tutorials
    copy shared files in `{r} setup` via
    `system.file("tutorials", "<home>", "data", "<file>", package = "vanderplas.handbook")`
    and point student download instructions at that home tutorial’s raw
    GitHub URL.

## Departures from the guide and style rules

- **Python instead of R for analysis code and answer chunks** (guide
  §1–§6; style rules §4, §6): All student code in `work.qmd` and all
  live `#| echo: true` answer chunks in the tutorials use Python
  (`{python}` chunks rendered via **reticulate** in the package and via
  Quarto’s Jupyter engine in the student’s repo) rather than R. In
  **pandas**, method chaining (`df.dropna().groupby(...)`) replaces R’s
  native pipe `|>`. In **Matplotlib** and **Seaborn**, finished graphics
  remove top and right spines
  (`ax.spines[["top", "right"]].set_visible(False)`), add a light grid
  (`ax.grid(True, alpha=0.3)`), and supply all four labeled slots
  (`fig.suptitle()` for the Title-Case title, `ax.set_title()` for the
  takeaway subtitle, human-readable axis labels with units, and
  `fig.text()` for the `Source:` caption) in place of
  `ggplot2::theme_minimal()`. Students still run
  `show_file(".gitignore")` and `show_file("work.qmd")` in the **R
  Terminal**, where **learnr2** runs.
- **`work.qmd` instead of `analysis.qmd`** (guide §2, §4, §5): Matching
  `PPBDS/techne.tutorials`, the student’s Quarto file is `work.qmd`
  (`work.html`, `work_files` in `.gitignore`, `work.qmd` on GitHub, and
  `quarto publish gh-pages work.qmd`).
- **One tutorial per substantive notebook** (guide §7, *A book
  chapter*): The book’s five parts contain 56 substantive chapter
  notebooks alongside brief part-landing pages and “Further Resources”
  lists; each substantive notebook becomes one tutorial (`ordering: 1`
  to `56`).
- **Datasets and offline extracts in mechanics and remote-data
  chapters** (guide §7, *Its data*; style rules §5): Chapters on IPython
  mechanics, NumPy primitives, or synthetic Matplotlib demos pair the
  chapter’s tools with real datasets shipped in the package
  (`penguins.csv`, `president_heights.csv`, `Seattle2014.csv`,
  `planets.csv`, `births.csv`) or systematic timing and memory
  benchmarks so every topic ends on an informative finished graphic.
  Datasets that the book downloads dynamically via
  `seaborn.load_dataset()`, `fetch_20newsgroups()`,
  `fetch_lfw_people()`, `fetch_openml()`, or external URLs are replaced
  with offline CSV/JSON extracts shipped in `data/` or bundled offline
  datasets in **Scikit-Learn** (`load_digits()`, `load_iris()`,
  `load_wine()`, `load_breast_cancer()`) and **scikit-image**
  (`skimage.data`, including `lfw_subset()`), so no tutorial makes
  network calls at render time.
