
<!-- README.md is generated from README.Rmd. Edit ONLY this file if you need to make a change in README.md. But, after you edit it, you run `rmarkdown::render("README.Rmd")` in order to create the new README.md, which is the thing which is actually used. -->

# Python Data Science Handbook Tutorials

<!-- badges: start -->

[![R build
status](https://github.com/learnr2-tutorials/vanderplas.handbook/workflows/R-CMD-check/badge.svg)](https://github.com/learnr2-tutorials/vanderplas.handbook/actions)
<!-- badges: end -->

Package website:
<https://learnr2-tutorials.github.io/vanderplas.handbook/>

## About this package

**vanderplas.handbook** is a collection of 56 tutorials, one per
substantive chapter notebook, accompanying [*Python Data Science
Handbook*](https://jakevdp.github.io/PythonDataScienceHandbook/) by Jake
VanderPlas. Students work through **IPython** and **Jupyter** workflows,
**NumPy** array computation, **pandas** data manipulation,
**Matplotlib** and **Seaborn** visualization, and **Scikit-Learn**
machine learning in Python, using AI to build an analysis in their own
`work.qmd` Quarto document and explaining their tables and graphics out
loud. Built with **[learnr2](https://github.com/PPBDS/learnr2)**.

## Installation

``` r
remotes::install_github("learnr2-tutorials/vanderplas.handbook", dependencies = TRUE)
```

## Suggested paths

- **Full Python data science sequence:** Tutorials 1 through 56 in order
  across Part I (IPython and Jupyter, 1–7), Part II (NumPy, 8–16), Part
  III (pandas, 17–28), Part IV (Matplotlib and Seaborn, 29–42), and Part
  V (Machine Learning with Scikit-Learn, 43–56).
- **Core tabular analysis and visualization:** Tutorials 8 through 13 on
  NumPy arrays, universal functions, aggregations, broadcasting, and
  boolean masks; Tutorials 17 through 27 on pandas `Series`,
  `DataFrame`, missing values, joins, `groupby()`, pivot tables,
  strings, and time series; and Tutorials 29 through 38 and 42 on
  Matplotlib and Seaborn graphics.
- **Applied machine learning with Python:** Tutorials 9 through 13 and
  17 through 20 for NumPy and pandas foundations, Tutorial 29 and
  Tutorial 42 for plotting, and Tutorials 43 through 56 covering
  Scikit-Learn’s estimator API, cross-validation, feature engineering,
  Naive Bayes, linear and basis regression, SVMs, random forests, PCA,
  manifold learning, k-means, Gaussian mixtures, kernel density
  estimation, and HOG face detection.

Note on shared data files: Several tutorials reuse data files shipped by
earlier tutorials (`penguins.csv` from Tutorial 1,
`president_heights.csv` from Tutorial 11, `Seattle2014.csv` from
Tutorial 13, `state-abbrevs.csv` / `state-areas.csv` /
`state-population.csv` from Tutorial 23, `planets.csv` from Tutorial 24,
`births.csv` and `titanic.csv` from Tutorial 25, `FremontBridge.csv.gz`
from Tutorial 27, `california_cities.csv` from Tutorial 35, and
`marathon-data.csv` and `tips.csv` from Tutorial 42), fetched directly
by URL in each tutorial’s download prompt so students can take any path.

## Tutorials

``` r
learnr2::run_tutorial(name = "help-and-documentation",
                      package = "vanderplas.handbook")
```

### Part I: IPython and Jupyter

- *Help and Documentation in IPython* (“help-and-documentation”).
  Chapter 1.1.
- *Keyboard Shortcuts in the IPython Shell* (“keyboard-shortcuts”).
  Chapter 1.2.
- *IPython Magic Commands* (“magic-commands”). Chapter 1.3.
- *Input and Output History* (“input-output-history”). Chapter 1.4.
- *IPython and Shell Commands* (“shell-commands”). Chapter 1.5.
- *Errors and Debugging* (“errors-and-debugging”). Chapter 1.6.
- *Profiling and Timing Code* (“timing-and-profiling”). Chapter 1.7.

### Part II: Introduction to NumPy

- *Understanding Data Types in Python* (“understanding-data-types”).
  Chapter 2.1.
- *The Basics of NumPy Arrays* (“numpy-array-basics”). Chapter 2.2.
- *Computation on NumPy Arrays: Universal Functions*
  (“universal-functions”). Chapter 2.3.
- *Aggregations: Min, Max, and Everything In Between*
  (“array-aggregations”). Chapter 2.4.
- *Computation on Arrays: Broadcasting* (“array-broadcasting”). Chapter
  2.5.
- *Comparisons, Masks, and Boolean Logic* (“boolean-arrays-and-masks”).
  Chapter 2.6.
- *Fancy Indexing* (“fancy-indexing”). Chapter 2.7.
- *Sorting Arrays* (“sorting-arrays”). Chapter 2.8.
- *Structured Data: NumPy’s Structured Arrays* (“structured-arrays”).
  Chapter 2.9.

### Part III: Data Manipulation with Pandas

- *Introducing Pandas Objects* (“pandas-objects”). Chapter 3.1.
- *Data Indexing and Selection* (“indexing-and-selection”). Chapter 3.2.
- *Operating on Data in Pandas* (“operations-in-pandas”). Chapter 3.3.
- *Handling Missing Data* (“handling-missing-data”). Chapter 3.4.
- *Hierarchical Indexing* (“hierarchical-indexing”). Chapter 3.5.
- *Combining Datasets: Concat and Append* (“concat-and-append”). Chapter
  3.6.
- *Combining Datasets: Merge and Join* (“merge-and-join”). Chapter 3.7.
- *Aggregation and Grouping* (“aggregation-and-grouping”). Chapter 3.8.
- *Pivot Tables* (“pivot-tables”). Chapter 3.9.
- *Vectorized String Operations* (“vectorized-strings”). Chapter 3.10.
- *Working with Time Series* (“working-with-time-series”). Chapter 3.11.
- *High-Performance Pandas: eval() and query()* (“eval-and-query”).
  Chapter 3.12.

### Part IV: Visualization with Matplotlib

- *Visualization with Matplotlib* (“intro-to-matplotlib”). Chapter 4.0.
- *Simple Line Plots* (“simple-line-plots”). Chapter 4.1.
- *Simple Scatter Plots* (“simple-scatter-plots”). Chapter 4.2.
- *Visualizing Errors* (“visualizing-errors”). Chapter 4.3.
- *Density and Contour Plots* (“density-and-contour”). Chapter 4.4.
- *Histograms, Binnings, and Density* (“histograms-and-binnings”).
  Chapter 4.5.
- *Customizing Plot Legends* (“customizing-legends”). Chapter 4.6.
- *Customizing Colorbars* (“customizing-colorbars”). Chapter 4.7.
- *Multiple Subplots* (“multiple-subplots”). Chapter 4.8.
- *Text and Annotation* (“text-and-annotation”). Chapter 4.9.
- *Customizing Ticks* (“customizing-ticks”). Chapter 4.10.
- *Customizing Matplotlib: Configurations and Stylesheets*
  (“settings-and-stylesheets”). Chapter 4.11.
- *Three-Dimensional Plotting in Matplotlib*
  (“three-dimensional-plots”). Chapter 4.12.
- *Visualization with Seaborn* (“seaborn-visualization”). Chapter 4.14.

### Part V: Machine Learning

- *What Is Machine Learning?* (“what-is-machine-learning”). Chapter 5.1.
- *Introducing Scikit-Learn* (“introducing-scikit-learn”). Chapter 5.2.
- *Hyperparameters and Model Validation* (“model-validation”). Chapter
  5.3.
- *Feature Engineering* (“feature-engineering”). Chapter 5.4.
- *In Depth: Naive Bayes Classification* (“naive-bayes”). Chapter 5.5.
- *In Depth: Linear Regression* (“linear-regression”). Chapter 5.6.
- *In-Depth: Support Vector Machines* (“support-vector-machines”).
  Chapter 5.7.
- *In-Depth: Decision Trees and Random Forests* (“random-forests”).
  Chapter 5.8.
- *In Depth: Principal Component Analysis* (“principal-components”).
  Chapter 5.9.
- *In-Depth: Manifold Learning* (“manifold-learning”). Chapter 5.10.
- *In Depth: k-Means Clustering* (“k-means-clustering”). Chapter 5.11.
- *In Depth: Gaussian Mixture Models* (“gaussian-mixtures”). Chapter
  5.12.
- *In-Depth: Kernel Density Estimation* (“kernel-density”). Chapter
  5.13.
- *Application: A Face Detection Pipeline* (“face-detection-pipeline”).
  Chapter 5.14.
