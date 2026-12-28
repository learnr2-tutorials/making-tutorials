# Projects

Every tutorial package in the [learnr2-tutorials](https://github.com/learnr2-tutorials) organization follows the [guide](guide.md) and the [style rules](style.md). This file lists each package, the source it is built from, and its tutorials in order, then the books chosen for collections not yet started, and the repositories elsewhere that these guides refer to. Use the completed packages as worked examples. Each package's project guide, its `PROJECT-GUIDE.md`, records where the package departs from the guide. When the guide and a tutorial disagree and the project guide records no departure, the guide wins, and the tutorial needs fixing.

When a package or a tutorial is added, renamed, or removed, update this file. Each tutorial's link goes to its folder, `inst/tutorials/<name>/`. The tutorial number is its `learnr2: ordering:` value.

## Completed projects

| Package | Source | Tutorials |
|---|---|---|
| [`openintro.modern`](#openintromodern) | [*Introduction to Modern Statistics*](https://openintrostat.github.io/ims/) (2nd edition) by Mine Çetinkaya-Rundel and Johanna Hardin | 27, one per chapter |
| [`walker.census`](#walkercensus) | [*Analyzing US Census Data: Methods, Maps, and Models in R*](https://walker-data.com/census-r/) by Kyle Walker | 12, one per chapter |
| [`ismay.moderndive`](#ismaymoderndive) | [*Statistical Inference via Data Science: A ModernDive into R and the Tidyverse*](https://moderndive.com/v2/) (2nd edition) by Chester Ismay, Albert Y. Kim, and Arturo Valdivia | 11, one per chapter |
| [`think.stats`](#thinkstats) | [*Think Stats*](https://allendowney.github.io/ThinkStats/) (3rd edition) by Allen B. Downey | 14, one per chapter |
| [`wickham.r4ds`](#wickhamr4ds) | [*R for Data Science*](https://r4ds.hadley.nz) (2nd edition) by Hadley Wickham, Mine Çetinkaya-Rundel, and Garrett Grolemund | 29, one per chapter |
| [`james.islr`](#jamesislr) | [*An Introduction to Statistical Learning, with Applications in R*](https://www.statlearning.com) (2nd edition) by Gareth James, Daniela Witten, Trevor Hastie, and Robert Tibshirani | 13, one per chapter |
| [`bishop.prml`](#bishopprml) | [*Pattern Recognition and Machine Learning*](https://www.microsoft.com/en-us/research/people/cmbishop/prml-book/) by Christopher M. Bishop | 14, one per chapter |
| [`gelman.bda`](#gelmanbda) | [*Bayesian Data Analysis*](https://sites.stat.columbia.edu/gelman/book/) (3rd edition) by Andrew Gelman, John B. Carlin, Hal S. Stern, David B. Dunson, Aki Vehtari, and Donald B. Rubin | 23, one per chapter |
| [`openintro.statistics`](#openintrostatistics) | [*OpenIntro Statistics*](https://www.openintro.org/book/os/) (4th edition) by David Diez, Mine Çetinkaya-Rundel, and Christopher D Barr | 9, one per chapter |
| [`openintro.highschool`](#openintrohighschool) | [*Advanced High School Statistics*](https://www.openintro.org/book/ahss/) (4th edition) by Leah Dorazio, David Diez, Mine Çetinkaya-Rundel, and Christopher D Barr | 5, one per chapter |
| [`think.bayes`](#thinkbayes) | [*Think Bayes*](https://allendowney.github.io/ThinkBayes2/) (2nd edition) by Allen B. Downey | 20, one per chapter |
| [`wickham.advanced`](#wickhamadvanced) | [*Advanced R*](https://adv-r.hadley.nz/) (2nd edition) by Hadley Wickham | 25, one per chapter |
| [`irizarry.wrangling`](#irizarrywrangling) | [*Introduction to Data Science: Data Wrangling and Visualization with R*](https://rafalab.dfci.harvard.edu/dsbook-part-1/) (2nd edition, Part 1) by Rafael A. Irizarry | 20, one per chapter |
| [`openintro.randomization`](#openintrorandomization) | [*Introductory Statistics with Randomization and Simulation*](https://www.openintro.org/book/isrs/) (1st edition) by David M Diez, Christopher D Barr, and Mine Çetinkaya-Rundel | 6, one per chapter |
| [`openintro.biomedical`](#openintrobiomedical) | [*Introductory Statistics for the Life and Biomedical Sciences*](https://www.openintro.org/book/biostat/) (1st edition) by Julie Vu and David Harrington | 8, one per chapter |
| [`irizarry.prediction`](#irizarryprediction) | [*Introduction to Data Science: Statistics and Prediction Algorithms Through Case Studies*](https://rafalab.dfci.harvard.edu/dsbook-part-2/) (2nd edition, Part 2) by Rafael A. Irizarry | 32, one per chapter |
| [`kuhn.tidymodeling`](#kuhntidymodeling) | [*Tidy Modeling with R*](https://www.tmwr.org/) (1st edition) by Max Kuhn and Julia Silge | 21, one per chapter |
| [`illowsky.statistics`](#illowskystatistics) | [*Introductory Statistics*](https://openstax.org/details/books/introductory-statistics-2e) (2nd edition) by Barbara Illowsky and Susan Dean | 13, one per chapter |
| [`johnson.bayesrules`](#johnsonbayesrules) | [*Bayes Rules! An Introduction to Applied Bayesian Modeling*](https://www.bayesrulesbook.com/) (1st edition) by Alicia A. Johnson, Miles Q. Ott, and Mine Dogucu | 19, one per chapter |
| [`hyndman.forecasting`](#hyndmanforecasting) | [*Forecasting: Principles and Practice*](https://otexts.com/fpp3/) (3rd edition) by Rob J Hyndman and George Athanasopoulos | 13, one per chapter |
| [`blitzstein.probability`](#blitzsteinprobability) | [*Introduction to Probability*](https://probabilitybook.net) (2nd edition) by Joseph K. Blitzstein and Jessica Hwang | 13, one per chapter |
| [`gelman.regression`](#gelmanregression) | [*Regression and Other Stories*](https://avehtari.github.io/ROS-Examples/) (1st edition) by Andrew Gelman, Jennifer Hill, and Aki Vehtari | 22, one per chapter |
| [`wickham.ggplot2`](#wickhamggplot2) | [*ggplot2: Elegant Graphics for Data Analysis*](https://ggplot2-book.org/) (3rd edition) by Hadley Wickham, Danielle Navarro, and Thomas Lin Pedersen | 21, one per chapter |
| [`hernan.causal`](#hernancausal) | [*Causal Inference: What If*](https://miguelhernan.org/whatifbook) (revised August 19, 2026) by Miguel A. Hernán and James M. Robins | 23, one per chapter |
| [`efron.inference`](#efroninference) | [*Computer Age Statistical Inference: Algorithms, Evidence, and Data Science*](https://hastie.su.domains/CASI/) (1st edition, 2016; Student Edition, 2021) by Bradley Efron and Trevor Hastie | 21, one per chapter |
| [`hastie.esl`](#hastieesl) | [*The Elements of Statistical Learning*](https://hastie.su.domains/ElemStatLearn/) (2nd edition, 12th printing) by Trevor Hastie, Robert Tibshirani, and Jerome Friedman | 18, one per chapter |
| [`vanderplas.handbook`](#vanderplashandbook) | [*Python Data Science Handbook*](https://jakevdp.github.io/PythonDataScienceHandbook/) (2nd edition) by Jake VanderPlas | 56, one per substantive chapter notebook |
| [`mckinney.pydata`](#mckinneypydata) | [*Python for Data Analysis*](https://wesmckinney.com/book) (3rd edition) by Wes McKinney | 19, one per chapter, section of Chapter 13, or appendix |
| [`cunningham.mixtape`](#cunninghammixtape) | [*Causal Inference: The Mixtape*](https://mixtape.scunning.com) (2nd edition, in progress online) by Scott Cunningham | 9, one per chapter from Chapter 3 |
| [`murphy.probabilistic`](#murphyprobabilistic) | [*Probabilistic Machine Learning: An Introduction*](https://probml.github.io/pml-book/book1.html) (2022) by Kevin P. Murphy | 23, one per chapter |
| [`goodfellow.deeplearning`](#goodfellowdeeplearning) | [*Deep Learning*](https://www.deeplearningbook.org) (1st edition, 2016) by Ian Goodfellow, Yoshua Bengio, and Aaron Courville | 20, one per chapter |

### openintro.modern

[Repository](https://github.com/learnr2-tutorials/openintro.modern) · [Website](https://learnr2-tutorials.github.io/openintro.modern/) · [Project guide](https://github.com/learnr2-tutorials/openintro.modern/blob/main/PROJECT-GUIDE.md)

**Source:** [*Introduction to Modern Statistics*](https://openintrostat.github.io/ims/) (2nd edition) by Mine Çetinkaya-Rundel and Johanna Hardin, a book under [CC BY-SA 3.0](https://github.com/OpenIntroStat/ims/blob/main/LICENSE.md), built from its Quarto source, [OpenIntroStat/ims](https://github.com/OpenIntroStat/ims).

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Hello Data](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/hello-data) | [Chapter 1: Hello data](https://openintrostat.github.io/ims/data-hello.html) |
| 2 | [Study Design](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/study-design) | [Chapter 2: Study design](https://openintrostat.github.io/ims/data-design.html) |
| 3 | [Applications: Data](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/applications-data) | [Chapter 3: Applications: Data](https://openintrostat.github.io/ims/data-applications.html) |
| 4 | [Exploring Categorical Data](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/exploring-categorical-data) | [Chapter 4: Exploring categorical data](https://openintrostat.github.io/ims/explore-categorical.html) |
| 5 | [Exploring Numerical Data](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/exploring-numerical-data) | [Chapter 5: Exploring numerical data](https://openintrostat.github.io/ims/explore-numerical.html) |
| 6 | [Applications: Explore](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/applications-explore) | [Chapter 6: Applications: Explore](https://openintrostat.github.io/ims/explore-applications.html) |
| 7 | [Linear Regression with a Single Predictor](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/linear-regression-single) | [Chapter 7: Linear regression with a single predictor](https://openintrostat.github.io/ims/model-slr.html) |
| 8 | [Linear Regression with Multiple Predictors](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/linear-regression-multiple) | [Chapter 8: Linear regression with multiple predictors](https://openintrostat.github.io/ims/model-mlr.html) |
| 9 | [Logistic Regression](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/logistic-regression) | [Chapter 9: Logistic regression](https://openintrostat.github.io/ims/model-logistic.html) |
| 10 | [Applications: Model](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/applications-model) | [Chapter 10: Applications: Model](https://openintrostat.github.io/ims/model-applications.html) |
| 11 | [Hypothesis Testing with Randomization](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/hypothesis-testing) | [Chapter 11: Hypothesis testing with randomization](https://openintrostat.github.io/ims/foundations-randomization.html) |
| 12 | [Confidence Intervals with Bootstrapping](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/confidence-intervals-bootstrap) | [Chapter 12: Confidence intervals with bootstrapping](https://openintrostat.github.io/ims/foundations-bootstrapping.html) |
| 13 | [Inference with Mathematical Models](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/inference-mathematical-models) | [Chapter 13: Inference with mathematical models](https://openintrostat.github.io/ims/foundations-mathematical.html) |
| 14 | [Decision Errors](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/decision-errors) | [Chapter 14: Decision errors](https://openintrostat.github.io/ims/foundations-errors.html) |
| 15 | [Applications: Foundations](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/applications-foundations) | [Chapter 15: Applications: Foundations](https://openintrostat.github.io/ims/foundations-applications.html) |
| 16 | [Inference for a Single Proportion](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/inference-single-proportion) | [Chapter 16: Inference for a single proportion](https://openintrostat.github.io/ims/inference-one-prop.html) |
| 17 | [Inference for Comparing Two Proportions](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/comparing-two-proportions) | [Chapter 17: Inference for comparing two proportions](https://openintrostat.github.io/ims/inference-two-props.html) |
| 18 | [Inference for Two-Way Tables](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/inference-two-way-tables) | [Chapter 18: Inference for two-way tables](https://openintrostat.github.io/ims/inference-tables.html) |
| 19 | [Inference for a Single Mean](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/inference-single-mean) | [Chapter 19: Inference for a single mean](https://openintrostat.github.io/ims/inference-one-mean.html) |
| 20 | [Inference for Comparing Two Independent Means](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/comparing-independent-means) | [Chapter 20: Inference for comparing two independent means](https://openintrostat.github.io/ims/inference-two-means.html) |
| 21 | [Inference for Comparing Paired Means](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/comparing-paired-means) | [Chapter 21: Inference for comparing paired means](https://openintrostat.github.io/ims/inference-paired-means.html) |
| 22 | [Inference for Comparing Many Means](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/comparing-many-means) | [Chapter 22: Inference for comparing many means](https://openintrostat.github.io/ims/inference-many-means.html) |
| 23 | [Applications: Infer](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/applications-infer) | [Chapter 23: Applications: Infer](https://openintrostat.github.io/ims/inference-applications.html) |
| 24 | [Inference for Linear Regression with a Single Predictor](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/regression-single-inference) | [Chapter 24: Inference for linear regression with a single predictor](https://openintrostat.github.io/ims/inf-model-slr.html) |
| 25 | [Inference for Linear Regression with Multiple Predictors](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/regression-multiple-inference) | [Chapter 25: Inference for linear regression with multiple predictors](https://openintrostat.github.io/ims/inf-model-mlr.html) |
| 26 | [Inference for Logistic Regression](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/logistic-regression-inference) | [Chapter 26: Inference for logistic regression](https://openintrostat.github.io/ims/inf-model-logistic.html) |
| 27 | [Applications: Model and Infer](https://github.com/learnr2-tutorials/openintro.modern/tree/main/inst/tutorials/applications-model-infer) | [Chapter 27: Applications: Model and infer](https://openintrostat.github.io/ims/inf-model-applications.html) |

### walker.census

[Repository](https://github.com/learnr2-tutorials/walker.census) · [Website](https://learnr2-tutorials.github.io/walker.census/) · [Project guide](https://github.com/learnr2-tutorials/walker.census/blob/main/PROJECT-GUIDE.md)

**Source:** [*Analyzing US Census Data: Methods, Maps, and Models in R*](https://walker-data.com/census-r/) by Kyle Walker, a book under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/), built from its R Markdown source, [walkerke/census-with-r-book](https://github.com/walkerke/census-with-r-book).

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [The United States Census and the R Programming Language](https://github.com/learnr2-tutorials/walker.census/tree/main/inst/tutorials/census-and-r) | [Chapter 1: The United States Census and the R programming language](https://walker-data.com/census-r/the-united-states-census-and-the-r-programming-language.html) |
| 2 | [An Introduction to Tidycensus](https://github.com/learnr2-tutorials/walker.census/tree/main/inst/tutorials/an-introduction-to-tidycensus) | [Chapter 2: An introduction to tidycensus](https://walker-data.com/census-r/an-introduction-to-tidycensus.html) |
| 3 | [Wrangling Census Data with Tidyverse Tools](https://github.com/learnr2-tutorials/walker.census/tree/main/inst/tutorials/wrangling-census-data) | [Chapter 3: Wrangling Census data with tidyverse tools](https://walker-data.com/census-r/wrangling-census-data-with-tidyverse-tools.html) |
| 4 | [Exploring US Census Data with Visualization](https://github.com/learnr2-tutorials/walker.census/tree/main/inst/tutorials/census-visualization) | [Chapter 4: Exploring US Census data with visualization](https://walker-data.com/census-r/exploring-us-census-data-with-visualization.html) |
| 5 | [Census Geographic Data and Applications in R](https://github.com/learnr2-tutorials/walker.census/tree/main/inst/tutorials/census-geographic-data) | [Chapter 5: Census geographic data and applications in R](https://walker-data.com/census-r/census-geographic-data-and-applications-in-r.html) |
| 6 | [Mapping Census Data with R](https://github.com/learnr2-tutorials/walker.census/tree/main/inst/tutorials/mapping-census-data) | [Chapter 6: Mapping Census data with R](https://walker-data.com/census-r/mapping-census-data-with-r.html) |
| 7 | [Spatial Analysis with US Census Data](https://github.com/learnr2-tutorials/walker.census/tree/main/inst/tutorials/spatial-analysis) | [Chapter 7: Spatial analysis with US Census data](https://walker-data.com/census-r/spatial-analysis-with-us-census-data.html) |
| 8 | [Modeling US Census Data](https://github.com/learnr2-tutorials/walker.census/tree/main/inst/tutorials/modeling-census-data) | [Chapter 8: Modeling US Census data](https://walker-data.com/census-r/modeling-us-census-data.html) |
| 9 | [Introduction to Census Microdata](https://github.com/learnr2-tutorials/walker.census/tree/main/inst/tutorials/introduction-to-microdata) | [Chapter 9: Introduction to Census microdata](https://walker-data.com/census-r/introduction-to-census-microdata.html) |
| 10 | [Analyzing Census Microdata](https://github.com/learnr2-tutorials/walker.census/tree/main/inst/tutorials/analyzing-census-microdata) | [Chapter 10: Analyzing Census microdata](https://walker-data.com/census-r/analyzing-census-microdata.html) |
| 11 | [Other Census and Government Data Resources](https://github.com/learnr2-tutorials/walker.census/tree/main/inst/tutorials/other-government-data) | [Chapter 11: Other Census and government data resources](https://walker-data.com/census-r/other-census-and-government-data-resources.html) |
| 12 | [Working with Census Data Outside the United States](https://github.com/learnr2-tutorials/walker.census/tree/main/inst/tutorials/census-data-outside-us) | [Chapter 12: Working with Census data outside the United States](https://walker-data.com/census-r/working-with-census-data-outside-the-united-states.html) |

### ismay.moderndive

[Repository](https://github.com/learnr2-tutorials/ismay.moderndive) · [Website](https://learnr2-tutorials.github.io/ismay.moderndive/) · [Project guide](https://github.com/learnr2-tutorials/ismay.moderndive/blob/main/PROJECT-GUIDE.md)

**Source:** [*Statistical Inference via Data Science: A ModernDive into R and the Tidyverse*](https://moderndive.com/v2/) (2nd edition) by Chester Ismay, Albert Y. Kim, and Arturo Valdivia, a book under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

The package cannot be `moderndive`, the CRAN package the book teaches.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Getting Started with Data in R](https://github.com/learnr2-tutorials/ismay.moderndive/tree/main/inst/tutorials/getting-started) | [Chapter 1: Getting Started with Data in R](https://moderndive.com/v2/01-getting-started.html) |
| 2 | [Data Visualization](https://github.com/learnr2-tutorials/ismay.moderndive/tree/main/inst/tutorials/data-visualization) | [Chapter 2: Data Visualization](https://moderndive.com/v2/02-visualization.html) |
| 3 | [Data Wrangling](https://github.com/learnr2-tutorials/ismay.moderndive/tree/main/inst/tutorials/data-wrangling) | [Chapter 3: Data Wrangling](https://moderndive.com/v2/03-wrangling.html) |
| 4 | [Data Importing and Tidy Data](https://github.com/learnr2-tutorials/ismay.moderndive/tree/main/inst/tutorials/tidy-data) | [Chapter 4: Data Importing and Tidy Data](https://moderndive.com/v2/04-tidy.html) |
| 5 | [Simple Linear Regression](https://github.com/learnr2-tutorials/ismay.moderndive/tree/main/inst/tutorials/simple-linear-regression) | [Chapter 5: Simple Linear Regression](https://moderndive.com/v2/05-regression.html) |
| 6 | [Multiple Regression](https://github.com/learnr2-tutorials/ismay.moderndive/tree/main/inst/tutorials/multiple-regression) | [Chapter 6: Multiple Regression](https://moderndive.com/v2/06-multiple-regression.html) |
| 7 | [Sampling](https://github.com/learnr2-tutorials/ismay.moderndive/tree/main/inst/tutorials/sampling) | [Chapter 7: Sampling](https://moderndive.com/v2/07-sampling.html) |
| 8 | [Estimation, Confidence Intervals, and Bootstrapping](https://github.com/learnr2-tutorials/ismay.moderndive/tree/main/inst/tutorials/confidence-intervals) | [Chapter 8: Estimation, Confidence Intervals, and Bootstrapping](https://moderndive.com/v2/08-confidence-intervals.html) |
| 9 | [Hypothesis Testing](https://github.com/learnr2-tutorials/ismay.moderndive/tree/main/inst/tutorials/hypothesis-testing) | [Chapter 9: Hypothesis Testing](https://moderndive.com/v2/09-hypothesis-testing.html) |
| 10 | [Inference for Regression](https://github.com/learnr2-tutorials/ismay.moderndive/tree/main/inst/tutorials/inference-for-regression) | [Chapter 10: Inference for Regression](https://moderndive.com/v2/10-inference-for-regression.html) |
| 11 | [Tell Your Story with Data](https://github.com/learnr2-tutorials/ismay.moderndive/tree/main/inst/tutorials/tell-your-story) | [Chapter 11: Tell Your Story with Data](https://moderndive.com/v2/11-tell-your-story-with-data.html) |

### think.stats

[Repository](https://github.com/learnr2-tutorials/think.stats) · [Website](https://learnr2-tutorials.github.io/think.stats/) · [Project guide](https://github.com/learnr2-tutorials/think.stats/blob/main/PROJECT-GUIDE.md)

**Source:** [*Think Stats: Exploratory Data Analysis in Python*](https://allendowney.github.io/ThinkStats/) (3rd edition) by Allen B. Downey, a book whose text is under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

*Think Stats* is one of Allen Downey's Think series, all by him, so it takes the series name, as the OpenIntro books do: *Think Bayes* would be `think.bayes`. The book teaches Python, but its tutorials use R: they follow the book's chapters and ideas and do its analyses in R, so they restate its code rather than copy it. A data file several of its tutorials use ships once, in the first tutorial that uses it.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Exploratory Data Analysis](https://github.com/learnr2-tutorials/think.stats/tree/main/inst/tutorials/exploratory-data-analysis) | [Chapter 1: Exploratory Data Analysis](https://allendowney.github.io/ThinkStats/chap01.html) |
| 2 | [Distributions](https://github.com/learnr2-tutorials/think.stats/tree/main/inst/tutorials/distributions) | [Chapter 2: Distributions](https://allendowney.github.io/ThinkStats/chap02.html) |
| 3 | [Probability Mass Functions](https://github.com/learnr2-tutorials/think.stats/tree/main/inst/tutorials/probability-mass-functions) | [Chapter 3: Probability Mass Functions](https://allendowney.github.io/ThinkStats/chap03.html) |
| 4 | [Cumulative Distribution Functions](https://github.com/learnr2-tutorials/think.stats/tree/main/inst/tutorials/cumulative-distributions) | [Chapter 4: Cumulative Distribution Functions](https://allendowney.github.io/ThinkStats/chap04.html) |
| 5 | [Modeling Distributions](https://github.com/learnr2-tutorials/think.stats/tree/main/inst/tutorials/modeling-distributions) | [Chapter 5: Modeling Distributions](https://allendowney.github.io/ThinkStats/chap05.html) |
| 6 | [Probability Density Functions](https://github.com/learnr2-tutorials/think.stats/tree/main/inst/tutorials/probability-density-functions) | [Chapter 6: Probability Density Functions](https://allendowney.github.io/ThinkStats/chap06.html) |
| 7 | [Relationships Between Variables](https://github.com/learnr2-tutorials/think.stats/tree/main/inst/tutorials/relationships) | [Chapter 7: Relationships Between Variables](https://allendowney.github.io/ThinkStats/chap07.html) |
| 8 | [Estimation](https://github.com/learnr2-tutorials/think.stats/tree/main/inst/tutorials/estimation) | [Chapter 8: Estimation](https://allendowney.github.io/ThinkStats/chap08.html) |
| 9 | [Hypothesis Testing](https://github.com/learnr2-tutorials/think.stats/tree/main/inst/tutorials/hypothesis-testing) | [Chapter 9: Hypothesis Testing](https://allendowney.github.io/ThinkStats/chap09.html) |
| 10 | [Least Squares](https://github.com/learnr2-tutorials/think.stats/tree/main/inst/tutorials/least-squares) | [Chapter 10: Least Squares](https://allendowney.github.io/ThinkStats/chap10.html) |
| 11 | [Multiple Regression](https://github.com/learnr2-tutorials/think.stats/tree/main/inst/tutorials/multiple-regression) | [Chapter 11: Multiple Regression](https://allendowney.github.io/ThinkStats/chap11.html) |
| 12 | [Time Series Analysis](https://github.com/learnr2-tutorials/think.stats/tree/main/inst/tutorials/time-series-analysis) | [Chapter 12: Time Series Analysis](https://allendowney.github.io/ThinkStats/chap12.html) |
| 13 | [Survival Analysis](https://github.com/learnr2-tutorials/think.stats/tree/main/inst/tutorials/survival-analysis) | [Chapter 13: Survival Analysis](https://allendowney.github.io/ThinkStats/chap13.html) |
| 14 | [Analytic Methods](https://github.com/learnr2-tutorials/think.stats/tree/main/inst/tutorials/analytic-methods) | [Chapter 14: Analytic Methods](https://allendowney.github.io/ThinkStats/chap14.html) |

### wickham.r4ds

[Repository](https://github.com/learnr2-tutorials/wickham.r4ds) · [Website](https://learnr2-tutorials.github.io/wickham.r4ds/) · [Project guide](https://github.com/learnr2-tutorials/wickham.r4ds/blob/main/PROJECT-GUIDE.md)

**Source:** [*R for Data Science*](https://r4ds.hadley.nz) (2nd edition) by Hadley Wickham, Mine Çetinkaya-Rundel, and Garrett Grolemund, a book under [CC BY-NC-ND 3.0 US](https://github.com/hadley/r4ds/blob/main/LICENSE), built from its Quarto source, [hadley/r4ds](https://github.com/hadley/r4ds).

The package puts the lead author's surname before the book's well-known initials, to set it apart from **r4ds.tutorials**, the older PPBDS package on CRAN for the same book. The book is CC BY-NC-ND, so its tutorials may quote it word for word but not adapt it (guide §7). Chapter 22's tutorial ships a 3,000-row random sample of the book's 9 GB file of library checkouts, and Chapter 24's ships the saved web pages it scrapes.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Data Visualization](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/data-visualization) | [Chapter 1: Data visualization](https://r4ds.hadley.nz/data-visualize.html) |
| 2 | [Workflow: Basics](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/workflow-basics) | [Chapter 2: Workflow: basics](https://r4ds.hadley.nz/workflow-basics.html) |
| 3 | [Data Transformation](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/data-transformation) | [Chapter 3: Data transformation](https://r4ds.hadley.nz/data-transform.html) |
| 4 | [Workflow: Code Style](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/workflow-code-style) | [Chapter 4: Workflow: code style](https://r4ds.hadley.nz/workflow-style.html) |
| 5 | [Data Tidying](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/data-tidying) | [Chapter 5: Data tidying](https://r4ds.hadley.nz/data-tidy.html) |
| 6 | [Workflow: Scripts and Projects](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/workflow-scripts-projects) | [Chapter 6: Workflow: scripts and projects](https://r4ds.hadley.nz/workflow-scripts.html) |
| 7 | [Data Import](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/data-import) | [Chapter 7: Data import](https://r4ds.hadley.nz/data-import.html) |
| 8 | [Workflow: Getting Help](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/workflow-getting-help) | [Chapter 8: Workflow: getting help](https://r4ds.hadley.nz/workflow-help.html) |
| 9 | [Layers](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/layers) | [Chapter 9: Layers](https://r4ds.hadley.nz/layers.html) |
| 10 | [Exploratory Data Analysis](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/exploratory-data-analysis) | [Chapter 10: Exploratory data analysis](https://r4ds.hadley.nz/EDA.html) |
| 11 | [Communication](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/communication) | [Chapter 11: Communication](https://r4ds.hadley.nz/communication.html) |
| 12 | [Logical Vectors](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/logical-vectors) | [Chapter 12: Logical vectors](https://r4ds.hadley.nz/logicals.html) |
| 13 | [Numbers](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/numbers) | [Chapter 13: Numbers](https://r4ds.hadley.nz/numbers.html) |
| 14 | [Strings](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/strings) | [Chapter 14: Strings](https://r4ds.hadley.nz/strings.html) |
| 15 | [Regular Expressions](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/regular-expressions) | [Chapter 15: Regular expressions](https://r4ds.hadley.nz/regexps.html) |
| 16 | [Factors](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/factors) | [Chapter 16: Factors](https://r4ds.hadley.nz/factors.html) |
| 17 | [Dates and Times](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/dates-and-times) | [Chapter 17: Dates and times](https://r4ds.hadley.nz/datetimes.html) |
| 18 | [Missing Values](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/missing-values) | [Chapter 18: Missing values](https://r4ds.hadley.nz/missing-values.html) |
| 19 | [Joins](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/joins) | [Chapter 19: Joins](https://r4ds.hadley.nz/joins.html) |
| 20 | [Spreadsheets](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/spreadsheets) | [Chapter 20: Spreadsheets](https://r4ds.hadley.nz/spreadsheets.html) |
| 21 | [Databases](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/databases) | [Chapter 21: Databases](https://r4ds.hadley.nz/databases.html) |
| 22 | [Arrow](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/arrow) | [Chapter 22: Arrow](https://r4ds.hadley.nz/arrow.html) |
| 23 | [Hierarchical Data](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/hierarchical-data) | [Chapter 23: Hierarchical data](https://r4ds.hadley.nz/rectangling.html) |
| 24 | [Web Scraping](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/web-scraping) | [Chapter 24: Web scraping](https://r4ds.hadley.nz/webscraping.html) |
| 25 | [Functions](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/functions) | [Chapter 25: Functions](https://r4ds.hadley.nz/functions.html) |
| 26 | [Iteration](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/iteration) | [Chapter 26: Iteration](https://r4ds.hadley.nz/iteration.html) |
| 27 | [A Field Guide to Base R](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/base-r) | [Chapter 27: A field guide to base R](https://r4ds.hadley.nz/base-R.html) |
| 28 | [Quarto](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/quarto) | [Chapter 28: Quarto](https://r4ds.hadley.nz/quarto.html) |
| 29 | [Quarto Formats](https://github.com/learnr2-tutorials/wickham.r4ds/tree/main/inst/tutorials/quarto-formats) | [Chapter 29: Quarto formats](https://r4ds.hadley.nz/quarto-formats.html) |

### james.islr

[Repository](https://github.com/learnr2-tutorials/james.islr) · [Website](https://learnr2-tutorials.github.io/james.islr/) · [Project guide](https://github.com/learnr2-tutorials/james.islr/blob/main/PROJECT-GUIDE.md)

**Source:** [*An Introduction to Statistical Learning, with Applications in R*](https://www.statlearning.com) (2nd edition, 2021) by Gareth James, Daniela Witten, Trevor Hastie, and Robert Tibshirani. All rights reserved; the authors offer a free PDF. The book has no public source files and no chapter pages, so the table names each chapter without a link.

The package takes the lead author's surname and the book's well-known initials, and follows the R edition. The book is not openly licensed, so the tutorials restate each chapter in their own words and copy no text, code, or figures; `tools/overlap.py` checks each tutorial against the chapter's text. The tutorials write their own code rather than the labs', fit Chapter 10's networks with **nnet** rather than torch, and give each chapter its own ISLR2 datasets, so no two tutorials end on the same discovery.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Introduction](https://github.com/learnr2-tutorials/james.islr/tree/main/inst/tutorials/introduction) | Chapter 1: Introduction |
| 2 | [Statistical Learning](https://github.com/learnr2-tutorials/james.islr/tree/main/inst/tutorials/statistical-learning) | Chapter 2: Statistical Learning |
| 3 | [Linear Regression](https://github.com/learnr2-tutorials/james.islr/tree/main/inst/tutorials/linear-regression) | Chapter 3: Linear Regression |
| 4 | [Classification](https://github.com/learnr2-tutorials/james.islr/tree/main/inst/tutorials/classification) | Chapter 4: Classification |
| 5 | [Resampling Methods](https://github.com/learnr2-tutorials/james.islr/tree/main/inst/tutorials/resampling-methods) | Chapter 5: Resampling Methods |
| 6 | [Linear Model Selection and Regularization](https://github.com/learnr2-tutorials/james.islr/tree/main/inst/tutorials/model-selection) | Chapter 6: Linear Model Selection and Regularization |
| 7 | [Moving Beyond Linearity](https://github.com/learnr2-tutorials/james.islr/tree/main/inst/tutorials/moving-beyond-linearity) | Chapter 7: Moving Beyond Linearity |
| 8 | [Tree-Based Methods](https://github.com/learnr2-tutorials/james.islr/tree/main/inst/tutorials/tree-based-methods) | Chapter 8: Tree-Based Methods |
| 9 | [Support Vector Machines](https://github.com/learnr2-tutorials/james.islr/tree/main/inst/tutorials/support-vector-machines) | Chapter 9: Support Vector Machines |
| 10 | [Deep Learning](https://github.com/learnr2-tutorials/james.islr/tree/main/inst/tutorials/deep-learning) | Chapter 10: Deep Learning |
| 11 | [Survival Analysis and Censored Data](https://github.com/learnr2-tutorials/james.islr/tree/main/inst/tutorials/survival-analysis) | Chapter 11: Survival Analysis and Censored Data |
| 12 | [Unsupervised Learning](https://github.com/learnr2-tutorials/james.islr/tree/main/inst/tutorials/unsupervised-learning) | Chapter 12: Unsupervised Learning |
| 13 | [Multiple Testing](https://github.com/learnr2-tutorials/james.islr/tree/main/inst/tutorials/multiple-testing) | Chapter 13: Multiple Testing |

### bishop.prml

[Repository](https://github.com/learnr2-tutorials/bishop.prml) · [Website](https://learnr2-tutorials.github.io/bishop.prml/) · [Project guide](https://github.com/learnr2-tutorials/bishop.prml/blob/main/PROJECT-GUIDE.md)

**Source:** [*Pattern Recognition and Machine Learning*](https://www.microsoft.com/en-us/research/people/cmbishop/prml-book/) (2006) by Christopher M. Bishop. No license stated; Microsoft Research offers a free PDF, and the book's figures may be reproduced for non-commercial use with acknowledgement. The book has no public source files and no chapter pages, so the table names each chapter without a link.

The package takes the author's surname and the book's well-known initials, as `wickham.r4ds` does. The book is not openly licensed and has no code, so its tutorials restate each chapter in their own words, draw their own plots rather than copying the book's figures, and implement each method in R before checking it against a CRAN package; `tools/overlap.py` checks each tutorial against the chapter's text.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Introduction](https://github.com/learnr2-tutorials/bishop.prml/tree/main/inst/tutorials/introduction) | Chapter 1: Introduction |
| 2 | [Probability Distributions](https://github.com/learnr2-tutorials/bishop.prml/tree/main/inst/tutorials/probability-distributions) | Chapter 2: Probability Distributions |
| 3 | [Linear Models for Regression](https://github.com/learnr2-tutorials/bishop.prml/tree/main/inst/tutorials/linear-regression) | Chapter 3: Linear Models for Regression |
| 4 | [Linear Models for Classification](https://github.com/learnr2-tutorials/bishop.prml/tree/main/inst/tutorials/linear-classification) | Chapter 4: Linear Models for Classification |
| 5 | [Neural Networks](https://github.com/learnr2-tutorials/bishop.prml/tree/main/inst/tutorials/neural-networks) | Chapter 5: Neural Networks |
| 6 | [Kernel Methods](https://github.com/learnr2-tutorials/bishop.prml/tree/main/inst/tutorials/kernel-methods) | Chapter 6: Kernel Methods |
| 7 | [Sparse Kernel Machines](https://github.com/learnr2-tutorials/bishop.prml/tree/main/inst/tutorials/sparse-kernel-machines) | Chapter 7: Sparse Kernel Machines |
| 8 | [Graphical Models](https://github.com/learnr2-tutorials/bishop.prml/tree/main/inst/tutorials/graphical-models) | Chapter 8: Graphical Models |
| 9 | [Mixture Models and EM](https://github.com/learnr2-tutorials/bishop.prml/tree/main/inst/tutorials/mixture-models-em) | Chapter 9: Mixture Models and EM |
| 10 | [Approximate Inference](https://github.com/learnr2-tutorials/bishop.prml/tree/main/inst/tutorials/approximate-inference) | Chapter 10: Approximate Inference |
| 11 | [Sampling Methods](https://github.com/learnr2-tutorials/bishop.prml/tree/main/inst/tutorials/sampling-methods) | Chapter 11: Sampling Methods |
| 12 | [Continuous Latent Variables](https://github.com/learnr2-tutorials/bishop.prml/tree/main/inst/tutorials/continuous-latent-variables) | Chapter 12: Continuous Latent Variables |
| 13 | [Sequential Data](https://github.com/learnr2-tutorials/bishop.prml/tree/main/inst/tutorials/sequential-data) | Chapter 13: Sequential Data |
| 14 | [Combining Models](https://github.com/learnr2-tutorials/bishop.prml/tree/main/inst/tutorials/combining-models) | Chapter 14: Combining Models |

### gelman.bda

[Repository](https://github.com/learnr2-tutorials/gelman.bda) · [Website](https://learnr2-tutorials.github.io/gelman.bda/) · [Project guide](https://github.com/learnr2-tutorials/gelman.bda/blob/main/PROJECT-GUIDE.md)

**Source:** [*Bayesian Data Analysis*](https://sites.stat.columbia.edu/gelman/book/) (3rd edition, 2013) by Andrew Gelman, John B. Carlin, Hal S. Stern, David B. Dunson, Aki Vehtari, and Donald B. Rubin. No license stated; the authors offer a free PDF for non-commercial purposes. The book has no public source files and no chapter pages, so the table names each chapter without a link.

`gelman.bda` takes the lead author's surname and the book's well-known initials, as `wickham.r4ds` does. The book is not openly licensed, so its tutorials restate each chapter in their own words and copy no text, code, or figures; `tools/overlap.py` checks each tutorial against the chapter's text. Computation uses base R and the tidyverse (exact conjugate draws, grid approximation, importance sampling, Laplace approximations, and Gibbs, Metropolis, and Hamiltonian Monte Carlo samplers written in R) so every tutorial renders without compiling Stan.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Probability and Inference](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/probability-and-inference) | Chapter 1: Probability and Inference |
| 2 | [Single-Parameter Models](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/single-parameter-models) | Chapter 2: Single-Parameter Models |
| 3 | [Introduction to Multiparameter Models](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/multiparameter-models) | Chapter 3: Introduction to Multiparameter Models |
| 4 | [Asymptotics and Connections to Non-Bayesian Approaches](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/asymptotics) | Chapter 4: Asymptotics and Connections to Non-Bayesian Approaches |
| 5 | [Hierarchical Models](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/hierarchical-models) | Chapter 5: Hierarchical Models |
| 6 | [Model Checking](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/model-checking) | Chapter 6: Model Checking |
| 7 | [Evaluating, Comparing, and Expanding Models](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/evaluating-models) | Chapter 7: Evaluating, Comparing, and Expanding Models |
| 8 | [Modeling Accounting for Data Collection](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/data-collection) | Chapter 8: Modeling Accounting for Data Collection |
| 9 | [Decision Analysis](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/decision-analysis) | Chapter 9: Decision Analysis |
| 10 | [Introduction to Bayesian Computation](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/bayesian-computation) | Chapter 10: Introduction to Bayesian Computation |
| 11 | [Basics of Markov Chain Simulation](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/markov-chain-simulation) | Chapter 11: Basics of Markov Chain Simulation |
| 12 | [Computationally Efficient Markov Chain Simulation](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/efficient-mcmc) | Chapter 12: Computationally Efficient Markov Chain Simulation |
| 13 | [Modal and Distributional Approximations](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/modal-approximations) | Chapter 13: Modal and Distributional Approximations |
| 14 | [Introduction to Regression Models](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/regression-models) | Chapter 14: Introduction to Regression Models |
| 15 | [Hierarchical Linear Models](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/hierarchical-linear-models) | Chapter 15: Hierarchical Linear Models |
| 16 | [Generalized Linear Models](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/generalized-linear-models) | Chapter 16: Generalized Linear Models |
| 17 | [Models for Robust Inference](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/robust-inference) | Chapter 17: Models for Robust Inference |
| 18 | [Models for Missing Data](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/missing-data) | Chapter 18: Models for Missing Data |
| 19 | [Parametric Nonlinear Models](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/nonlinear-models) | Chapter 19: Parametric Nonlinear Models |
| 20 | [Basis Function Models](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/basis-function-models) | Chapter 20: Basis Function Models |
| 21 | [Gaussian Process Models](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/gaussian-processes) | Chapter 21: Gaussian Process Models |
| 22 | [Finite Mixture Models](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/finite-mixture-models) | Chapter 22: Finite Mixture Models |
| 23 | [Dirichlet Process Models](https://github.com/learnr2-tutorials/gelman.bda/tree/main/inst/tutorials/dirichlet-process-models) | Chapter 23: Dirichlet Process Models |

### openintro.statistics

[Repository](https://github.com/learnr2-tutorials/openintro.statistics) · [Website](https://learnr2-tutorials.github.io/openintro.statistics/) · [Project guide](https://github.com/learnr2-tutorials/openintro.statistics/blob/main/PROJECT-GUIDE.md)

**Source:** [*OpenIntro Statistics*](https://www.openintro.org/book/os/) (4th edition, 2019) by David Diez, Mine Çetinkaya-Rundel, and Christopher D Barr, a book under [CC BY-SA 3.0](https://github.com/OpenIntroStat/openintro-statistics/blob/master/LICENSE.md), built from its LaTeX source, [OpenIntroStat/openintro-statistics](https://github.com/OpenIntroStat/openintro-statistics).

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Introduction to Data](https://github.com/learnr2-tutorials/openintro.statistics/tree/main/inst/tutorials/introduction-to-data) | [Chapter 1: Introduction to data](https://github.com/OpenIntroStat/openintro-statistics/tree/master/ch_intro_to_data) |
| 2 | [Summarizing Data](https://github.com/learnr2-tutorials/openintro.statistics/tree/main/inst/tutorials/summarizing-data) | [Chapter 2: Summarizing data](https://github.com/OpenIntroStat/openintro-statistics/tree/master/ch_summarizing_data) |
| 3 | [Probability](https://github.com/learnr2-tutorials/openintro.statistics/tree/main/inst/tutorials/probability) | [Chapter 3: Probability](https://github.com/OpenIntroStat/openintro-statistics/tree/master/ch_probability) |
| 4 | [Distributions of Random Variables](https://github.com/learnr2-tutorials/openintro.statistics/tree/main/inst/tutorials/distributions) | [Chapter 4: Distributions of random variables](https://github.com/OpenIntroStat/openintro-statistics/tree/master/ch_distributions) |
| 5 | [Foundations for Inference](https://github.com/learnr2-tutorials/openintro.statistics/tree/main/inst/tutorials/foundations-for-inference) | [Chapter 5: Foundations for inference](https://github.com/OpenIntroStat/openintro-statistics/tree/master/ch_foundations_for_inf) |
| 6 | [Inference for Categorical Data](https://github.com/learnr2-tutorials/openintro.statistics/tree/main/inst/tutorials/inference-categorical) | [Chapter 6: Inference for categorical data](https://github.com/OpenIntroStat/openintro-statistics/tree/master/ch_inference_for_props) |
| 7 | [Inference for Numerical Data](https://github.com/learnr2-tutorials/openintro.statistics/tree/main/inst/tutorials/inference-numerical) | [Chapter 7: Inference for numerical data](https://github.com/OpenIntroStat/openintro-statistics/tree/master/ch_inference_for_means) |
| 8 | [Introduction to Linear Regression](https://github.com/learnr2-tutorials/openintro.statistics/tree/main/inst/tutorials/linear-regression) | [Chapter 8: Introduction to linear regression](https://github.com/OpenIntroStat/openintro-statistics/tree/master/ch_regr_simple_linear) |
| 9 | [Multiple and Logistic Regression](https://github.com/learnr2-tutorials/openintro.statistics/tree/main/inst/tutorials/multiple-logistic-regression) | [Chapter 9: Multiple and logistic regression](https://github.com/OpenIntroStat/openintro-statistics/tree/master/ch_regr_mult_and_log) |

### openintro.highschool

[Repository](https://github.com/learnr2-tutorials/openintro.highschool) · [Website](https://learnr2-tutorials.github.io/openintro.highschool/) · [Project guide](https://github.com/learnr2-tutorials/openintro.highschool/blob/main/PROJECT-GUIDE.md)

**Source:** [*Advanced High School Statistics*](https://www.openintro.org/book/ahss/) (4th edition, 2026) by Leah Dorazio, David Diez, Mine Çetinkaya-Rundel, and Christopher D Barr, a book under [CC BY-SA 3.0](https://github.com/OpenIntroOrg/advanced-high-school-statistics/blob/master/LICENSE), built from its LaTeX source, [OpenIntroOrg/advanced-high-school-statistics](https://github.com/OpenIntroOrg/advanced-high-school-statistics).

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Exploring One-Variable Data and Collecting Data](https://github.com/learnr2-tutorials/openintro.highschool/tree/main/inst/tutorials/exploring-and-collecting-data) | [Chapter 1: Exploring one-variable data and collecting data](https://github.com/OpenIntroOrg/advanced-high-school-statistics/tree/master/ch_one_variable_data_collecting_data) |
| 2 | [Probability, Random Variables, and Probability Distributions](https://github.com/learnr2-tutorials/openintro.highschool/tree/main/inst/tutorials/probability-and-distributions) | [Chapter 2: Probability, random variables, and probability distributions](https://github.com/OpenIntroOrg/advanced-high-school-statistics/tree/master/ch_probability) |
| 3 | [Inference for Categorical Data: Proportions](https://github.com/learnr2-tutorials/openintro.highschool/tree/main/inst/tutorials/inference-for-proportions) | [Chapter 3: Inference for categorical data: proportions](https://github.com/OpenIntroOrg/advanced-high-school-statistics/tree/master/ch_inference_for_props) |
| 4 | [Inference for Numerical Data: Means](https://github.com/learnr2-tutorials/openintro.highschool/tree/main/inst/tutorials/inference-for-means) | [Chapter 4: Inference for numerical data: means](https://github.com/OpenIntroOrg/advanced-high-school-statistics/tree/master/ch_inference_for_means) |
| 5 | [Regression Analysis](https://github.com/learnr2-tutorials/openintro.highschool/tree/main/inst/tutorials/regression-analysis) | [Chapter 5: Regression Analysis](https://github.com/OpenIntroOrg/advanced-high-school-statistics/tree/master/ch_regression_analysis) |

### think.bayes

[Repository](https://github.com/learnr2-tutorials/think.bayes) · [Website](https://learnr2-tutorials.github.io/think.bayes/) · [Project guide](https://github.com/learnr2-tutorials/think.bayes/blob/main/PROJECT-GUIDE.md)

**Source:** [*Think Bayes*](https://allendowney.github.io/ThinkBayes2/) (2nd edition, 2023) by Allen B. Downey, a book whose text is under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), built from its Jupyter notebook source, [AllenDowney/ThinkBayes2](https://github.com/AllenDowney/ThinkBayes2).

Like `think.stats`, `think.bayes` takes the Think series name and teaches the book's Bayesian ideas in R rather than Python, representing discrete prior and posterior distributions directly with tidyverse tibbles. A data file several of its tutorials use ships once, in the first tutorial that uses it.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Probability](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/probability) | [Chapter 1: Probability](https://allendowney.github.io/ThinkBayes2/chap01.html) |
| 2 | [Bayes's Theorem](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/bayes-theorem) | [Chapter 2: Bayes's Theorem](https://allendowney.github.io/ThinkBayes2/chap02.html) |
| 3 | [Distributions](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/distributions) | [Chapter 3: Distributions](https://allendowney.github.io/ThinkBayes2/chap03.html) |
| 4 | [Estimating Proportions](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/estimating-proportions) | [Chapter 4: Estimating Proportions](https://allendowney.github.io/ThinkBayes2/chap04.html) |
| 5 | [Estimating Counts](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/estimating-counts) | [Chapter 5: Estimating Counts](https://allendowney.github.io/ThinkBayes2/chap05.html) |
| 6 | [Odds and Addends](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/odds-and-addends) | [Chapter 6: Odds and Addends](https://allendowney.github.io/ThinkBayes2/chap06.html) |
| 7 | [Minimum, Maximum, and Mixture](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/minimum-maximum-mixture) | [Chapter 7: Minimum, Maximum, and Mixture](https://allendowney.github.io/ThinkBayes2/chap07.html) |
| 8 | [Poisson Processes](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/poisson-processes) | [Chapter 8: Poisson Processes](https://allendowney.github.io/ThinkBayes2/chap08.html) |
| 9 | [Decision Analysis](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/decision-analysis) | [Chapter 9: Decision Analysis](https://allendowney.github.io/ThinkBayes2/chap09.html) |
| 10 | [Testing](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/testing) | [Chapter 10: Testing](https://allendowney.github.io/ThinkBayes2/chap10.html) |
| 11 | [Comparison](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/comparison) | [Chapter 11: Comparison](https://allendowney.github.io/ThinkBayes2/chap11.html) |
| 12 | [Classification](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/classification) | [Chapter 12: Classification](https://allendowney.github.io/ThinkBayes2/chap12.html) |
| 13 | [Inference](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/inference) | [Chapter 13: Inference](https://allendowney.github.io/ThinkBayes2/chap13.html) |
| 14 | [Survival Analysis](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/survival-analysis) | [Chapter 14: Survival Analysis](https://allendowney.github.io/ThinkBayes2/chap14.html) |
| 15 | [Mark and Recapture](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/mark-and-recapture) | [Chapter 15: Mark and Recapture](https://allendowney.github.io/ThinkBayes2/chap15.html) |
| 16 | [Logistic Regression](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/logistic-regression) | [Chapter 16: Logistic Regression](https://allendowney.github.io/ThinkBayes2/chap16.html) |
| 17 | [Regression](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/regression) | [Chapter 17: Regression](https://allendowney.github.io/ThinkBayes2/chap17.html) |
| 18 | [Conjugate Priors](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/conjugate-priors) | [Chapter 18: Conjugate Priors](https://allendowney.github.io/ThinkBayes2/chap18.html) |
| 19 | [MCMC](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/mcmc) | [Chapter 19: MCMC](https://allendowney.github.io/ThinkBayes2/chap19_v3.html) |
| 20 | [Approximate Bayesian Computation](https://github.com/learnr2-tutorials/think.bayes/tree/main/inst/tutorials/approximate-bayesian-comp) | [Chapter 20: Approximate Bayesian Computation](https://allendowney.github.io/ThinkBayes2/chap20.html) |

### wickham.advanced

[Repository](https://github.com/learnr2-tutorials/wickham.advanced) · [Website](https://learnr2-tutorials.github.io/wickham.advanced/) · [Project guide](https://github.com/learnr2-tutorials/wickham.advanced/blob/main/PROJECT-GUIDE.md)

**Source:** [*Advanced R*](https://adv-r.hadley.nz/) (2nd edition) by Hadley Wickham, a book under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), built from its R Markdown source, [hadley/adv-r](https://github.com/hadley/adv-r).

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Introduction](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/introduction) | [Chapter 1: Introduction](https://adv-r.hadley.nz/introduction.html) |
| 2 | [Names and Values](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/names-and-values) | [Chapter 2: Names and values](https://adv-r.hadley.nz/names-values.html) |
| 3 | [Vectors](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/vectors) | [Chapter 3: Vectors](https://adv-r.hadley.nz/vectors-chap.html) |
| 4 | [Subsetting](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/subsetting) | [Chapter 4: Subsetting](https://adv-r.hadley.nz/subsetting.html) |
| 5 | [Control Flow](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/control-flow) | [Chapter 5: Control flow](https://adv-r.hadley.nz/control-flow.html) |
| 6 | [Functions](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/functions) | [Chapter 6: Functions](https://adv-r.hadley.nz/functions.html) |
| 7 | [Environments](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/environments) | [Chapter 7: Environments](https://adv-r.hadley.nz/environments.html) |
| 8 | [Conditions](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/conditions) | [Chapter 8: Conditions](https://adv-r.hadley.nz/conditions.html) |
| 9 | [Functionals](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/functionals) | [Chapter 9: Functionals](https://adv-r.hadley.nz/functionals.html) |
| 10 | [Function Factories](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/function-factories) | [Chapter 10: Function factories](https://adv-r.hadley.nz/function-factories.html) |
| 11 | [Function Operators](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/function-operators) | [Chapter 11: Function operators](https://adv-r.hadley.nz/function-operators.html) |
| 12 | [Base Types](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/base-types) | [Chapter 12: Base types](https://adv-r.hadley.nz/base-types.html) |
| 13 | [S3](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/s3) | [Chapter 13: S3](https://adv-r.hadley.nz/s3.html) |
| 14 | [R6](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/r6) | [Chapter 14: R6](https://adv-r.hadley.nz/r6.html) |
| 15 | [S4](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/s4) | [Chapter 15: S4](https://adv-r.hadley.nz/s4.html) |
| 16 | [Trade-Offs](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/oo-tradeoffs) | [Chapter 16: Trade-offs](https://adv-r.hadley.nz/oo-tradeoffs.html) |
| 17 | [Big Picture](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/big-picture) | [Chapter 17: Big picture](https://adv-r.hadley.nz/meta-big-picture.html) |
| 18 | [Expressions](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/expressions) | [Chapter 18: Expressions](https://adv-r.hadley.nz/expressions.html) |
| 19 | [Quasiquotation](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/quasiquotation) | [Chapter 19: Quasiquotation](https://adv-r.hadley.nz/quasiquotation.html) |
| 20 | [Evaluation](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/evaluation) | [Chapter 20: Evaluation](https://adv-r.hadley.nz/evaluation.html) |
| 21 | [Translating R Code](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/translating-r-code) | [Chapter 21: Translating R code](https://adv-r.hadley.nz/translation.html) |
| 22 | [Debugging](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/debugging) | [Chapter 22: Debugging](https://adv-r.hadley.nz/debugging.html) |
| 23 | [Measuring Performance](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/measuring-performance) | [Chapter 23: Measuring performance](https://adv-r.hadley.nz/perf-measure.html) |
| 24 | [Improving Performance](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/improving-performance) | [Chapter 24: Improving performance](https://adv-r.hadley.nz/perf-improve.html) |
| 25 | [Rewriting R Code in C++](https://github.com/learnr2-tutorials/wickham.advanced/tree/main/inst/tutorials/rcpp) | [Chapter 25: Rewriting R code in C++](https://adv-r.hadley.nz/rcpp.html) |

### irizarry.wrangling

[Repository](https://github.com/learnr2-tutorials/irizarry.wrangling) · [Website](https://learnr2-tutorials.github.io/irizarry.wrangling/) · [Project guide](https://github.com/learnr2-tutorials/irizarry.wrangling/blob/main/PROJECT-GUIDE.md)

**Source:** [*Introduction to Data Science: Data Wrangling and Visualization with R*](https://rafalab.dfci.harvard.edu/dsbook-part-1/) (2nd edition, Part 1) by Rafael A. Irizarry, a book under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), built from its Quarto source, [rafalab/dsbook-part-1](https://github.com/rafalab/dsbook-part-1).

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Getting Started](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/getting-started) | [Chapter 1: Getting started](https://rafalab.dfci.harvard.edu/dsbook-part-1/R/getting-started.html) |
| 2 | [R Basics](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/r-basics) | [Chapter 2: R basics](https://rafalab.dfci.harvard.edu/dsbook-part-1/R/R-basics.html) |
| 3 | [Programming Basics](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/programming-basics) | [Chapter 3: Programming basics](https://rafalab.dfci.harvard.edu/dsbook-part-1/R/programming-basics.html) |
| 4 | [The Tidyverse](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/tidyverse) | [Chapter 4: The tidyverse](https://rafalab.dfci.harvard.edu/dsbook-part-1/R/tidyverse.html) |
| 5 | [data.table](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/data-table) | [Chapter 5: data.table](https://rafalab.dfci.harvard.edu/dsbook-part-1/R/data-table.html) |
| 6 | [Importing Data](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/importing-data) | [Chapter 6: Importing data](https://rafalab.dfci.harvard.edu/dsbook-part-1/R/importing-data.html) |
| 7 | [Visualizing Data Distributions](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/distributions) | [Chapter 7: Visualizing data distributions](https://rafalab.dfci.harvard.edu/dsbook-part-1/dataviz/distributions.html) |
| 8 | [ggplot2](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/ggplot2) | [Chapter 8: ggplot2](https://rafalab.dfci.harvard.edu/dsbook-part-1/dataviz/ggplot2.html) |
| 9 | [Data Visualization Principles](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/dataviz-principles) | [Chapter 9: Data visualization principles](https://rafalab.dfci.harvard.edu/dsbook-part-1/dataviz/dataviz-principles.html) |
| 10 | [Data Visualization in Practice](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/dataviz-in-practice) | [Chapter 10: Data visualization in practice](https://rafalab.dfci.harvard.edu/dsbook-part-1/dataviz/dataviz-in-practice.html) |
| 11 | [Reshaping Data](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/reshaping-data) | [Chapter 11: Reshaping data](https://rafalab.dfci.harvard.edu/dsbook-part-1/wrangling/reshaping-data.html) |
| 12 | [Joining Tables](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/joining-tables) | [Chapter 12: Joining tables](https://rafalab.dfci.harvard.edu/dsbook-part-1/wrangling/joining-tables.html) |
| 13 | [Parsing Dates and Times](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/dates-and-times) | [Chapter 13: Parsing dates and times](https://rafalab.dfci.harvard.edu/dsbook-part-1/wrangling/dates-and-times.html) |
| 14 | [Locales](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/locales) | [Chapter 14: Locales](https://rafalab.dfci.harvard.edu/dsbook-part-1/wrangling/locales.html) |
| 15 | [Extracting Data from the Web](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/web-scraping) | [Chapter 15: Extracting data from the web](https://rafalab.dfci.harvard.edu/dsbook-part-1/wrangling/web-scraping.html) |
| 16 | [String Processing](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/string-processing) | [Chapter 16: String processing](https://rafalab.dfci.harvard.edu/dsbook-part-1/wrangling/string-processing.html) |
| 17 | [Text Analysis](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/text-analysis) | [Chapter 17: Text analysis](https://rafalab.dfci.harvard.edu/dsbook-part-1/wrangling/text-analysis.html) |
| 18 | [Organizing with Unix](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/unix) | [Chapter 18: Organizing with Unix](https://rafalab.dfci.harvard.edu/dsbook-part-1/productivity/unix.html) |
| 19 | [Git and GitHub](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/git) | [Chapter 19: Git and GitHub](https://rafalab.dfci.harvard.edu/dsbook-part-1/productivity/git.html) |
| 20 | [Reproducible Projects](https://github.com/learnr2-tutorials/irizarry.wrangling/tree/main/inst/tutorials/reproducible-projects) | [Chapter 20: Reproducible projects](https://rafalab.dfci.harvard.edu/dsbook-part-1/productivity/reproducible-projects.html) |

### openintro.randomization

[Repository](https://github.com/learnr2-tutorials/openintro.randomization) · [Website](https://learnr2-tutorials.github.io/openintro.randomization/) · [Project guide](https://github.com/learnr2-tutorials/openintro.randomization/blob/main/PROJECT-GUIDE.md)

**Source:** [*Introductory Statistics with Randomization and Simulation*](https://www.openintro.org/book/isrs/) (1st edition, 2014) by David M Diez, Christopher D Barr, and Mine Çetinkaya-Rundel, a book under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). The book has no public source files on OpenIntro's repositories and no chapter pages, so the table names each chapter without a link.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Introduction to Data](https://github.com/learnr2-tutorials/openintro.randomization/tree/main/inst/tutorials/introduction-to-data) | Chapter 1: Introduction to data |
| 2 | [Foundation for Inference](https://github.com/learnr2-tutorials/openintro.randomization/tree/main/inst/tutorials/foundation-for-inference) | Chapter 2: Foundation for inference |
| 3 | [Inference for Categorical Data](https://github.com/learnr2-tutorials/openintro.randomization/tree/main/inst/tutorials/inference-categorical) | Chapter 3: Inference for categorical data |
| 4 | [Inference for Numerical Data](https://github.com/learnr2-tutorials/openintro.randomization/tree/main/inst/tutorials/inference-numerical) | Chapter 4: Inference for numerical data |
| 5 | [Introduction to Linear Regression](https://github.com/learnr2-tutorials/openintro.randomization/tree/main/inst/tutorials/linear-regression) | Chapter 5: Introduction to linear regression |
| 6 | [Multiple and Logistic Regression](https://github.com/learnr2-tutorials/openintro.randomization/tree/main/inst/tutorials/multiple-logistic-regression) | Chapter 6: Multiple and logistic regression |

### openintro.biomedical

[Repository](https://github.com/learnr2-tutorials/openintro.biomedical) · [Website](https://learnr2-tutorials.github.io/openintro.biomedical/) · [Project guide](https://github.com/learnr2-tutorials/openintro.biomedical/blob/main/PROJECT-GUIDE.md)

**Source:** [*Introductory Statistics for the Life and Biomedical Sciences*](https://www.openintro.org/book/biostat/) (1st edition, 2020) by Julie Vu and David Harrington, a book under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), built from its LaTeX source, [dave-harrington/oi_biostat_text](https://github.com/dave-harrington/oi_biostat_text).

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Introduction to Data](https://github.com/learnr2-tutorials/openintro.biomedical/tree/main/inst/tutorials/introduction-to-data) | [Chapter 1: Introduction to Data](https://github.com/dave-harrington/oi_biostat_text/tree/master/ch_intro_to_data_oi_biostat) |
| 2 | [Probability](https://github.com/learnr2-tutorials/openintro.biomedical/tree/main/inst/tutorials/probability) | [Chapter 2: Probability](https://github.com/dave-harrington/oi_biostat_text/tree/master/ch_probability_oi_biostat) |
| 3 | [Distributions of Random Variables](https://github.com/learnr2-tutorials/openintro.biomedical/tree/main/inst/tutorials/distributions) | [Chapter 3: Distributions of Random Variables](https://github.com/dave-harrington/oi_biostat_text/tree/master/ch_distributions_oi_biostat) |
| 4 | [Foundations for Inference](https://github.com/learnr2-tutorials/openintro.biomedical/tree/main/inst/tutorials/foundations-for-inference) | [Chapter 4: Foundations for Inference](https://github.com/dave-harrington/oi_biostat_text/tree/master/ch_inference_foundations_oi_biostat) |
| 5 | [Inference for Numerical Data](https://github.com/learnr2-tutorials/openintro.biomedical/tree/main/inst/tutorials/inference-for-means) | [Chapter 5: Inference for Numerical Data](https://github.com/dave-harrington/oi_biostat_text/tree/master/ch_inference_for_means_oi_biostat) |
| 6 | [Simple Linear Regression](https://github.com/learnr2-tutorials/openintro.biomedical/tree/main/inst/tutorials/simple-linear-regression) | [Chapter 6: Simple Linear Regression](https://github.com/dave-harrington/oi_biostat_text/tree/master/ch_simple_linear_regression_oi_biostat) |
| 7 | [Multiple Linear Regression](https://github.com/learnr2-tutorials/openintro.biomedical/tree/main/inst/tutorials/multiple-regression) | [Chapter 7: Multiple Linear Regression](https://github.com/dave-harrington/oi_biostat_text/tree/master/ch_multiple_linear_regression_oi_biostat) |
| 8 | [Inference for Categorical Data](https://github.com/learnr2-tutorials/openintro.biomedical/tree/main/inst/tutorials/inference-for-proportions) | [Chapter 8: Inference for Categorical Data](https://github.com/dave-harrington/oi_biostat_text/tree/master/ch_inference_for_props_oi_biostat) |

### irizarry.prediction

[Repository](https://github.com/learnr2-tutorials/irizarry.prediction) · [Website](https://learnr2-tutorials.github.io/irizarry.prediction/) · [Project guide](https://github.com/learnr2-tutorials/irizarry.prediction/blob/main/PROJECT-GUIDE.md)

**Source:** [*Introduction to Data Science: Statistics and Prediction Algorithms Through Case Studies*](https://rafalab.dfci.harvard.edu/dsbook-part-2/) (2nd edition, Part 2) by Rafael A. Irizarry, a book under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), built from its Quarto source, [rafalab/dsbook-part-2](https://github.com/rafalab/dsbook-part-2).

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Distributions](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/distributions) | [Chapter 1: Distributions](https://rafalab.dfci.harvard.edu/dsbook-part-2/summaries/distributions.html) |
| 2 | [Numerical Summaries](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/numerical-summaries) | [Chapter 2: Numerical Summaries](https://rafalab.dfci.harvard.edu/dsbook-part-2/summaries/numerical-summaries.html) |
| 3 | [Comparing Groups](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/comparing-groups) | [Chapter 3: Comparing Groups](https://rafalab.dfci.harvard.edu/dsbook-part-2/summaries/comparing-groups.html) |
| 4 | [Connecting Data and Probability](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/data-and-probability) | [Chapter 4: Connecting Data and Probability](https://rafalab.dfci.harvard.edu/dsbook-part-2/prob/connecting-data-and-probability.html) |
| 5 | [Discrete Probability](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/discrete-probability) | [Chapter 5: Discrete Probability](https://rafalab.dfci.harvard.edu/dsbook-part-2/prob/discrete-probability.html) |
| 6 | [Continuous Probability](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/continuous-probability) | [Chapter 6: Continuous Probability](https://rafalab.dfci.harvard.edu/dsbook-part-2/prob/continuous-probability.html) |
| 7 | [Random Variables](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/random-variables) | [Chapter 7: Random Variables](https://rafalab.dfci.harvard.edu/dsbook-part-2/prob/random-variables.html) |
| 8 | [Sampling Models and the Central Limit Theorem](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/sampling-models-and-clt) | [Chapter 8: Sampling Models and the Central Limit Theorem](https://rafalab.dfci.harvard.edu/dsbook-part-2/prob/sampling-models-and-clt.html) |
| 9 | [Estimates and Confidence Intervals](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/confidence-intervals) | [Chapter 9: Estimates and Confidence Intervals](https://rafalab.dfci.harvard.edu/dsbook-part-2/inference/estimates-confidence-intervals.html) |
| 10 | [Data-Driven Models](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/data-driven-models) | [Chapter 10: Data-Driven Models](https://rafalab.dfci.harvard.edu/dsbook-part-2/inference/models.html) |
| 11 | [Bayesian Statistics](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/bayesian-statistics) | [Chapter 11: Bayesian Statistics](https://rafalab.dfci.harvard.edu/dsbook-part-2/inference/bayes.html) |
| 12 | [Hierarchical Models](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/hierarchical-models) | [Chapter 12: Hierarchical Models](https://rafalab.dfci.harvard.edu/dsbook-part-2/inference/hierarchical-models.html) |
| 13 | [Hypothesis Testing](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/hypothesis-testing) | [Chapter 13: Hypothesis Testing](https://rafalab.dfci.harvard.edu/dsbook-part-2/inference/hypothesis-testing.html) |
| 14 | [Bootstrap](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/bootstrap) | [Chapter 14: Bootstrap](https://rafalab.dfci.harvard.edu/dsbook-part-2/inference/bootstrap.html) |
| 15 | [Introduction to Regression](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/regression) | [Chapter 15: Introduction to Regression](https://rafalab.dfci.harvard.edu/dsbook-part-2/linear-models/regression.html) |
| 16 | [The Linear Model Framework](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/linear-model-framework) | [Chapter 16: The Linear Model Framework](https://rafalab.dfci.harvard.edu/dsbook-part-2/linear-models/linear-model-framework.html) |
| 17 | [Treatment Effect Models](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/treatment-effect-models) | [Chapter 17: Treatment Effect Models](https://rafalab.dfci.harvard.edu/dsbook-part-2/linear-models/treatment-effect-models.html) |
| 18 | [Generalized Linear Models](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/generalized-linear-models) | [Chapter 18: Generalized Linear Models](https://rafalab.dfci.harvard.edu/dsbook-part-2/linear-models/glm.html) |
| 19 | [Association Is Not Causation](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/association-not-causation) | [Chapter 19: Association Is Not Causation](https://rafalab.dfci.harvard.edu/dsbook-part-2/linear-models/association-not-causation.html) |
| 20 | [Multivariable Regression](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/multivariable-regression) | [Chapter 20: Multivariable Regression](https://rafalab.dfci.harvard.edu/dsbook-part-2/linear-models/multivariable-regression.html) |
| 21 | [Working with Matrices in R](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/matrices-in-r) | [Chapter 21: Working with Matrices in R](https://rafalab.dfci.harvard.edu/dsbook-part-2/highdim/matrices-in-R.html) |
| 22 | [Applied Linear Algebra](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/linear-algebra) | [Chapter 22: Applied Linear Algebra](https://rafalab.dfci.harvard.edu/dsbook-part-2/highdim/linear-algebra.html) |
| 23 | [Dimension Reduction](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/dimension-reduction) | [Chapter 23: Dimension Reduction](https://rafalab.dfci.harvard.edu/dsbook-part-2/highdim/dimension-reduction.html) |
| 24 | [Regularization](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/regularization) | [Chapter 24: Regularization](https://rafalab.dfci.harvard.edu/dsbook-part-2/highdim/regularization.html) |
| 25 | [Latent Factor Models](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/latent-factor-models) | [Chapter 25: Latent Factor Models](https://rafalab.dfci.harvard.edu/dsbook-part-2/highdim/latent-factor-models.html) |
| 26 | [Notation and Terminology](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/notation-and-terminology) | [Chapter 26: Notation and Terminology](https://rafalab.dfci.harvard.edu/dsbook-part-2/ml/notation-and-terminology.html) |
| 27 | [Performance Metrics](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/evaluation-metrics) | [Chapter 27: Performance Metrics](https://rafalab.dfci.harvard.edu/dsbook-part-2/ml/evaluation-metrics.html) |
| 28 | [Conditional Expectations and Smoothing](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/conditionals-smoothing) | [Chapter 28: Conditional Expectations and Smoothing](https://rafalab.dfci.harvard.edu/dsbook-part-2/ml/conditionals-and-smoothing.html) |
| 29 | [Resampling and Model Assessment](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/resampling-methods) | [Chapter 29: Resampling and Model Assessment](https://rafalab.dfci.harvard.edu/dsbook-part-2/ml/resampling-methods.html) |
| 30 | [Supervised Learning Methods](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/supervised-learning) | [Chapter 30: Supervised Learning Methods](https://rafalab.dfci.harvard.edu/dsbook-part-2/ml/algorithms.html) |
| 31 | [Building Machine Learning Models](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/ml-in-practice) | [Chapter 31: Building Machine Learning Models](https://rafalab.dfci.harvard.edu/dsbook-part-2/ml/ml-in-practice.html) |
| 32 | [Unsupervised Learning: Clustering](https://github.com/learnr2-tutorials/irizarry.prediction/tree/main/inst/tutorials/clustering) | [Chapter 32: Unsupervised Learning: Clustering](https://rafalab.dfci.harvard.edu/dsbook-part-2/ml/clustering.html) |

### kuhn.tidymodeling

[Repository](https://github.com/learnr2-tutorials/kuhn.tidymodeling) · [Website](https://learnr2-tutorials.github.io/kuhn.tidymodeling/) · [Project guide](https://github.com/learnr2-tutorials/kuhn.tidymodeling/blob/main/PROJECT-GUIDE.md)

**Source:** [*Tidy Modeling with R*](https://www.tmwr.org/) (1st edition, online version 1.0.0, 2023) by Max Kuhn and Julia Silge, a book under [CC BY-NC-SA 4.0](https://github.com/tidymodels/TMwR/blob/main/README.md), built from its R Markdown source, [tidymodels/TMwR](https://github.com/tidymodels/TMwR).

`kuhn.tidymodeling` takes lead author Max Kuhn's surname and `tidymodeling` from the title, distinguishing it from Kuhn and Johnson's *Applied Predictive Modeling*.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Software for Modeling](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/software-for-modeling) | [Chapter 1: Software for Modeling](https://www.tmwr.org/software-modeling.html) |
| 2 | [A Tidyverse Primer](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/tidyverse-primer) | [Chapter 2: A Tidyverse Primer](https://www.tmwr.org/tidyverse.html) |
| 3 | [A Review of R Modeling Fundamentals](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/r-modeling-fundamentals) | [Chapter 3: A Review of R Modeling Fundamentals](https://www.tmwr.org/base-r.html) |
| 4 | [The Ames Housing Data](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/ames-housing-data) | [Chapter 4: The Ames Housing Data](https://www.tmwr.org/ames.html) |
| 5 | [Spending our Data](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/spending-our-data) | [Chapter 5: Spending our Data](https://www.tmwr.org/splitting.html) |
| 6 | [Fitting Models with parsnip](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/fitting-models) | [Chapter 6: Fitting Models with parsnip](https://www.tmwr.org/models.html) |
| 7 | [A Model Workflow](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/model-workflow) | [Chapter 7: A Model Workflow](https://www.tmwr.org/workflows.html) |
| 8 | [Feature Engineering with recipes](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/feature-engineering) | [Chapter 8: Feature Engineering with recipes](https://www.tmwr.org/recipes.html) |
| 9 | [Judging Model Effectiveness](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/judging-effectiveness) | [Chapter 9: Judging Model Effectiveness](https://www.tmwr.org/performance.html) |
| 10 | [Resampling for Evaluating Performance](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/resampling) | [Chapter 10: Resampling for Evaluating Performance](https://www.tmwr.org/resampling.html) |
| 11 | [Comparing Models with Resampling](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/comparing-models) | [Chapter 11: Comparing Models with Resampling](https://www.tmwr.org/compare.html) |
| 12 | [Model Tuning and the Dangers of Overfitting](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/model-tuning) | [Chapter 12: Model Tuning and the Dangers of Overfitting](https://www.tmwr.org/tuning.html) |
| 13 | [Grid Search](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/grid-search) | [Chapter 13: Grid Search](https://www.tmwr.org/grid-search.html) |
| 14 | [Iterative Search](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/iterative-search) | [Chapter 14: Iterative Search](https://www.tmwr.org/iterative-search.html) |
| 15 | [Screening Many Models](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/workflow-sets) | [Chapter 15: Screening Many Models](https://www.tmwr.org/workflow-sets.html) |
| 16 | [Dimensionality Reduction](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/dimensionality-reduction) | [Chapter 16: Dimensionality Reduction](https://www.tmwr.org/dimensionality.html) |
| 17 | [Encoding Categorical Data](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/encoding-categorical-data) | [Chapter 17: Encoding Categorical Data](https://www.tmwr.org/categorical.html) |
| 18 | [Explaining Models and Predictions](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/explaining-models) | [Chapter 18: Explaining Models and Predictions](https://www.tmwr.org/explain.html) |
| 19 | [When Should You Trust Your Predictions?](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/trusting-predictions) | [Chapter 19: When Should You Trust Your Predictions?](https://www.tmwr.org/trust.html) |
| 20 | [Ensembles of Models](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/ensemble-models) | [Chapter 20: Ensembles of Models](https://www.tmwr.org/ensembles.html) |
| 21 | [Inferential Analysis](https://github.com/learnr2-tutorials/kuhn.tidymodeling/tree/main/inst/tutorials/inferential-analysis) | [Chapter 21: Inferential Analysis](https://www.tmwr.org/inferential.html) |

### illowsky.statistics

[Repository](https://github.com/learnr2-tutorials/illowsky.statistics) · [Website](https://learnr2-tutorials.github.io/illowsky.statistics/) · [Project guide](https://github.com/learnr2-tutorials/illowsky.statistics/blob/main/PROJECT-GUIDE.md)

**Source:** [*Introductory Statistics*](https://openstax.org/details/books/introductory-statistics-2e) (2nd edition) by Barbara Illowsky and Susan Dean, an OpenStax book under [CC BY-NC-SA 4.0](https://openstax.org/books/introductory-statistics-2e/pages/preface), built from its CNXML source, [openstax/osbooks-introductory-statistics-bundle](https://github.com/openstax/osbooks-introductory-statistics-bundle).

`illowsky.statistics` takes lead author Barbara Illowsky's surname and `statistics` from the title, implementing the book's calculator examples directly in R.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Sampling and Data](https://github.com/learnr2-tutorials/illowsky.statistics/tree/main/inst/tutorials/sampling-and-data) | [Chapter 1: Sampling and Data](https://openstax.org/books/introductory-statistics-2e/pages/1-introduction) |
| 2 | [Descriptive Statistics](https://github.com/learnr2-tutorials/illowsky.statistics/tree/main/inst/tutorials/descriptive-statistics) | [Chapter 2: Descriptive Statistics](https://openstax.org/books/introductory-statistics-2e/pages/2-introduction) |
| 3 | [Probability Topics](https://github.com/learnr2-tutorials/illowsky.statistics/tree/main/inst/tutorials/probability-topics) | [Chapter 3: Probability Topics](https://openstax.org/books/introductory-statistics-2e/pages/3-introduction) |
| 4 | [Discrete Random Variables](https://github.com/learnr2-tutorials/illowsky.statistics/tree/main/inst/tutorials/discrete-random-variables) | [Chapter 4: Discrete Random Variables](https://openstax.org/books/introductory-statistics-2e/pages/4-introduction) |
| 5 | [Continuous Random Variables](https://github.com/learnr2-tutorials/illowsky.statistics/tree/main/inst/tutorials/continuous-variables) | [Chapter 5: Continuous Random Variables](https://openstax.org/books/introductory-statistics-2e/pages/5-introduction) |
| 6 | [The Normal Distribution](https://github.com/learnr2-tutorials/illowsky.statistics/tree/main/inst/tutorials/normal-distribution) | [Chapter 6: The Normal Distribution](https://openstax.org/books/introductory-statistics-2e/pages/6-introduction) |
| 7 | [The Central Limit Theorem](https://github.com/learnr2-tutorials/illowsky.statistics/tree/main/inst/tutorials/central-limit-theorem) | [Chapter 7: The Central Limit Theorem](https://openstax.org/books/introductory-statistics-2e/pages/7-introduction) |
| 8 | [Confidence Intervals](https://github.com/learnr2-tutorials/illowsky.statistics/tree/main/inst/tutorials/confidence-intervals) | [Chapter 8: Confidence Intervals](https://openstax.org/books/introductory-statistics-2e/pages/8-introduction) |
| 9 | [Hypothesis Testing with One Sample](https://github.com/learnr2-tutorials/illowsky.statistics/tree/main/inst/tutorials/one-sample-testing) | [Chapter 9: Hypothesis Testing with One Sample](https://openstax.org/books/introductory-statistics-2e/pages/9-introduction) |
| 10 | [Hypothesis Testing with Two Samples](https://github.com/learnr2-tutorials/illowsky.statistics/tree/main/inst/tutorials/two-sample-testing) | [Chapter 10: Hypothesis Testing with Two Samples](https://openstax.org/books/introductory-statistics-2e/pages/10-introduction) |
| 11 | [The Chi-Square Distribution](https://github.com/learnr2-tutorials/illowsky.statistics/tree/main/inst/tutorials/chi-square-distribution) | [Chapter 11: The Chi-Square Distribution](https://openstax.org/books/introductory-statistics-2e/pages/11-introduction) |
| 12 | [Linear Regression and Correlation](https://github.com/learnr2-tutorials/illowsky.statistics/tree/main/inst/tutorials/linear-regression) | [Chapter 12: Linear Regression and Correlation](https://openstax.org/books/introductory-statistics-2e/pages/12-introduction) |
| 13 | [F Distribution and One-Way ANOVA](https://github.com/learnr2-tutorials/illowsky.statistics/tree/main/inst/tutorials/f-distribution-and-anova) | [Chapter 13: F Distribution and One-Way ANOVA](https://openstax.org/books/introductory-statistics-2e/pages/13-introduction) |

### johnson.bayesrules

[Repository](https://github.com/learnr2-tutorials/johnson.bayesrules) · [Website](https://learnr2-tutorials.github.io/johnson.bayesrules/) · [Project guide](https://github.com/learnr2-tutorials/johnson.bayesrules/blob/main/PROJECT-GUIDE.md)

**Source:** [*Bayes Rules! An Introduction to Applied Bayesian Modeling*](https://www.bayesrulesbook.com/) (1st edition, 2022) by Alicia A. Johnson, Miles Q. Ott, and Mine Dogucu, a book under [CC BY-NC-SA 4.0](https://www.bayesrulesbook.com/preface.html), accompanied by [bayes-rules/bayesrules](https://github.com/bayes-rules/bayesrules).

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [The Big (Bayesian) Picture](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/big-bayesian-picture) | [Chapter 1: The Big (Bayesian) Picture](https://www.bayesrulesbook.com/chapter-1.html) |
| 2 | [Bayes' Rule](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/bayes-rule) | [Chapter 2: Bayes' Rule](https://www.bayesrulesbook.com/chapter-2.html) |
| 3 | [The Beta-Binomial Bayesian Model](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/beta-binomial-model) | [Chapter 3: The Beta-Binomial Bayesian Model](https://www.bayesrulesbook.com/chapter-3.html) |
| 4 | [Balance and Sequentiality in Bayesian Analyses](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/balance-and-sequentiality) | [Chapter 4: Balance and Sequentiality in Bayesian Analyses](https://www.bayesrulesbook.com/chapter-4.html) |
| 5 | [Conjugate Families](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/conjugate-families) | [Chapter 5: Conjugate Families](https://www.bayesrulesbook.com/chapter-5.html) |
| 6 | [Approximating the Posterior](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/approximating-posterior) | [Chapter 6: Approximating the Posterior](https://www.bayesrulesbook.com/chapter-6.html) |
| 7 | [MCMC under the Hood](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/mcmc-under-the-hood) | [Chapter 7: MCMC under the Hood](https://www.bayesrulesbook.com/chapter-7.html) |
| 8 | [Posterior Inference and Prediction](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/posterior-inference) | [Chapter 8: Posterior Inference and Prediction](https://www.bayesrulesbook.com/chapter-8.html) |
| 9 | [Simple Normal Regression](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/simple-normal-regression) | [Chapter 9: Simple Normal Regression](https://www.bayesrulesbook.com/chapter-9.html) |
| 10 | [Evaluating Regression Models](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/evaluating-regression) | [Chapter 10: Evaluating Regression Models](https://www.bayesrulesbook.com/chapter-10.html) |
| 11 | [Extending the Normal Regression Model](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/extending-normal-models) | [Chapter 11: Extending the Normal Regression Model](https://www.bayesrulesbook.com/chapter-11.html) |
| 12 | [Poisson and Negative Binomial Regression](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/poisson-negbin-regression) | [Chapter 12: Poisson and Negative Binomial Regression](https://www.bayesrulesbook.com/chapter-12.html) |
| 13 | [Logistic Regression](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/logistic-regression) | [Chapter 13: Logistic Regression](https://www.bayesrulesbook.com/chapter-13.html) |
| 14 | [Naive Bayes Classification](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/naive-bayes) | [Chapter 14: Naive Bayes Classification](https://www.bayesrulesbook.com/chapter-14.html) |
| 15 | [Hierarchical Models are Exciting](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/hierarchical-models-intro) | [Chapter 15: Hierarchical Models are Exciting](https://www.bayesrulesbook.com/chapter-15.html) |
| 16 | [Normal Hierarchical Models without Predictors](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/normal-hierarchical) | [Chapter 16: Normal Hierarchical Models without Predictors](https://www.bayesrulesbook.com/chapter-16.html) |
| 17 | [Normal Hierarchical Models with Predictors](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/hierarchical-predictors) | [Chapter 17: Normal Hierarchical Models with Predictors](https://www.bayesrulesbook.com/chapter-17.html) |
| 18 | [Non-Normal Hierarchical Regression and Classification](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/non-normal-hierarchical) | [Chapter 18: Non-Normal Hierarchical Regression and Classification](https://www.bayesrulesbook.com/chapter-18.html) |
| 19 | [Adding More Layers](https://github.com/learnr2-tutorials/johnson.bayesrules/tree/main/inst/tutorials/adding-more-layers) | [Chapter 19: Adding More Layers](https://www.bayesrulesbook.com/chapter-19.html) |

### hyndman.forecasting

[Repository](https://github.com/learnr2-tutorials/hyndman.forecasting) · [Website](https://learnr2-tutorials.github.io/hyndman.forecasting/) · [Project guide](https://github.com/learnr2-tutorials/hyndman.forecasting/blob/main/PROJECT-GUIDE.md)

**Source:** [*Forecasting: Principles and Practice*](https://otexts.com/fpp3/) (3rd edition, 2021 in print; revised online) by Rob J Hyndman and George Athanasopoulos. No license stated; free to read online.

The book is not openly licensed, so its tutorials restate each chapter in their own words and write original R analyses using CRAN **fpp3**; `tools/overlap.py` checks each tutorial against the chapter's text.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Getting Started](https://github.com/learnr2-tutorials/hyndman.forecasting/tree/main/inst/tutorials/getting-started) | [Chapter 1: Getting Started](https://otexts.com/fpp3/intro.html) |
| 2 | [Time Series Graphics](https://github.com/learnr2-tutorials/hyndman.forecasting/tree/main/inst/tutorials/time-series-graphics) | [Chapter 2: Time Series Graphics](https://otexts.com/fpp3/graphics.html) |
| 3 | [Time Series Decomposition](https://github.com/learnr2-tutorials/hyndman.forecasting/tree/main/inst/tutorials/decomposition) | [Chapter 3: Time Series Decomposition](https://otexts.com/fpp3/decomposition.html) |
| 4 | [Time Series Features](https://github.com/learnr2-tutorials/hyndman.forecasting/tree/main/inst/tutorials/time-series-features) | [Chapter 4: Time Series Features](https://otexts.com/fpp3/features.html) |
| 5 | [The Forecaster's Toolbox](https://github.com/learnr2-tutorials/hyndman.forecasting/tree/main/inst/tutorials/forecasters-toolbox) | [Chapter 5: The Forecaster's Toolbox](https://otexts.com/fpp3/toolbox.html) |
| 6 | [Judgmental Forecasts](https://github.com/learnr2-tutorials/hyndman.forecasting/tree/main/inst/tutorials/judgmental-forecasts) | [Chapter 6: Judgmental Forecasts](https://otexts.com/fpp3/judgmental.html) |
| 7 | [Time Series Regression Models](https://github.com/learnr2-tutorials/hyndman.forecasting/tree/main/inst/tutorials/time-series-regression) | [Chapter 7: Time Series Regression Models](https://otexts.com/fpp3/regression.html) |
| 8 | [Exponential Smoothing](https://github.com/learnr2-tutorials/hyndman.forecasting/tree/main/inst/tutorials/exponential-smoothing) | [Chapter 8: Exponential Smoothing](https://otexts.com/fpp3/exponential-smoothing.html) |
| 9 | [ARIMA Models](https://github.com/learnr2-tutorials/hyndman.forecasting/tree/main/inst/tutorials/arima-models) | [Chapter 9: ARIMA Models](https://otexts.com/fpp3/arima.html) |
| 10 | [Dynamic Regression Models](https://github.com/learnr2-tutorials/hyndman.forecasting/tree/main/inst/tutorials/dynamic-regression) | [Chapter 10: Dynamic Regression Models](https://otexts.com/fpp3/dynamic-regression.html) |
| 11 | [Forecasting Hierarchical and Grouped Time Series](https://github.com/learnr2-tutorials/hyndman.forecasting/tree/main/inst/tutorials/hierarchical-forecasting) | [Chapter 11: Forecasting Hierarchical and Grouped Time Series](https://otexts.com/fpp3/hierarchical-forecasting.html) |
| 12 | [Advanced Forecasting Methods](https://github.com/learnr2-tutorials/hyndman.forecasting/tree/main/inst/tutorials/advanced-forecasting) | [Chapter 12: Advanced Forecasting Methods](https://otexts.com/fpp3/advanced.html) |
| 13 | [Some Practical Forecasting Issues](https://github.com/learnr2-tutorials/hyndman.forecasting/tree/main/inst/tutorials/practical-issues) | [Chapter 13: Some Practical Forecasting Issues](https://otexts.com/fpp3/practical.html) |

### blitzstein.probability

[Repository](https://github.com/learnr2-tutorials/blitzstein.probability) · [Website](https://learnr2-tutorials.github.io/blitzstein.probability/) · [Project guide](https://github.com/learnr2-tutorials/blitzstein.probability/blob/main/PROJECT-GUIDE.md)

**Source:** [*Introduction to Probability*](https://probabilitybook.net) (2nd edition, 2019) by Joseph K. Blitzstein and Jessica Hwang. All rights reserved (Chapman & Hall/CRC, 2019); view-only PDF online. The book has no public source files and no chapter pages, so the table names each chapter without a link.

`blitzstein.probability` takes lead author Joseph K. Blitzstein's surname and `probability` from the title. The book is not openly licensed, so its tutorials restate each chapter in their own words and pair exact analytical formulas in R with reproducible Monte Carlo simulations and graphics rather than copying prose, code, or figures.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Probability and Counting](https://github.com/learnr2-tutorials/blitzstein.probability/tree/main/inst/tutorials/probability-and-counting) | Chapter 1: Probability and Counting |
| 2 | [Conditional Probability](https://github.com/learnr2-tutorials/blitzstein.probability/tree/main/inst/tutorials/conditional-probability) | Chapter 2: Conditional Probability |
| 3 | [Random Variables and Their Distributions](https://github.com/learnr2-tutorials/blitzstein.probability/tree/main/inst/tutorials/random-variables) | Chapter 3: Random Variables and Their Distributions |
| 4 | [Expectation](https://github.com/learnr2-tutorials/blitzstein.probability/tree/main/inst/tutorials/expectation) | Chapter 4: Expectation |
| 5 | [Continuous Random Variables](https://github.com/learnr2-tutorials/blitzstein.probability/tree/main/inst/tutorials/continuous-variables) | Chapter 5: Continuous Random Variables |
| 6 | [Moments](https://github.com/learnr2-tutorials/blitzstein.probability/tree/main/inst/tutorials/moments) | Chapter 6: Moments |
| 7 | [Joint Distributions](https://github.com/learnr2-tutorials/blitzstein.probability/tree/main/inst/tutorials/joint-distributions) | Chapter 7: Joint Distributions |
| 8 | [Transformations](https://github.com/learnr2-tutorials/blitzstein.probability/tree/main/inst/tutorials/transformations) | Chapter 8: Transformations |
| 9 | [Conditional Expectation](https://github.com/learnr2-tutorials/blitzstein.probability/tree/main/inst/tutorials/conditional-expectation) | Chapter 9: Conditional Expectation |
| 10 | [Inequalities and Limit Theorems](https://github.com/learnr2-tutorials/blitzstein.probability/tree/main/inst/tutorials/inequalities-limit-theorems) | Chapter 10: Inequalities and Limit Theorems |
| 11 | [Markov Chains](https://github.com/learnr2-tutorials/blitzstein.probability/tree/main/inst/tutorials/markov-chains) | Chapter 11: Markov Chains |
| 12 | [Markov Chain Monte Carlo](https://github.com/learnr2-tutorials/blitzstein.probability/tree/main/inst/tutorials/markov-chain-monte-carlo) | Chapter 12: Markov Chain Monte Carlo |
| 13 | [Poisson Processes](https://github.com/learnr2-tutorials/blitzstein.probability/tree/main/inst/tutorials/poisson-processes) | Chapter 13: Poisson Processes |

### gelman.regression

[Repository](https://github.com/learnr2-tutorials/gelman.regression) · [Website](https://learnr2-tutorials.github.io/gelman.regression/) · [Project guide](https://github.com/learnr2-tutorials/gelman.regression/blob/main/PROJECT-GUIDE.md)

**Source:** [*Regression and Other Stories*](https://avehtari.github.io/ROS-Examples/) (1st edition, 2020) by Andrew Gelman, Jennifer Hill, and Aki Vehtari. Personal use only (Cambridge University Press, 2020); no redistribution or derivative works. The book has no public source files and no chapter pages, so the table names each chapter without a link.

`gelman.regression` takes lead author Andrew Gelman's surname and `regression` from the title. The book is not openly licensed, so its tutorials restate each chapter in their own words and write original R analyses and graphics using CRAN packages (**rstanarm**, **loo**, **MatchIt**, **WeightIt**) and published datasets rather than copying prose, code, or figures; `tools/overlap.py` checks each tutorial against the chapter's text.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Overview](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/overview) | Chapter 1: Overview |
| 2 | [Data and Measurement](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/data-and-measurement) | Chapter 2: Data and Measurement |
| 3 | [Some Basic Methods in Mathematics and Probability](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/mathematics-and-probability) | Chapter 3: Some Basic Methods in Mathematics and Probability |
| 4 | [Statistical Inference](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/statistical-inference) | Chapter 4: Statistical Inference |
| 5 | [Simulation](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/simulation) | Chapter 5: Simulation |
| 6 | [Background on Regression Modeling](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/regression-background) | Chapter 6: Background on Regression Modeling |
| 7 | [Linear Regression with a Single Predictor](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/single-predictor) | Chapter 7: Linear Regression with a Single Predictor |
| 8 | [Fitting Regression Models](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/fitting-regression) | Chapter 8: Fitting Regression Models |
| 9 | [Prediction and Bayesian Inference](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/prediction-and-bayesian) | Chapter 9: Prediction and Bayesian Inference |
| 10 | [Linear Regression with Multiple Predictors](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/multiple-predictors) | Chapter 10: Linear Regression with Multiple Predictors |
| 11 | [Assumptions, Diagnostics, and Model Evaluation](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/assumptions-and-diagnostics) | Chapter 11: Assumptions, Diagnostics, and Model Evaluation |
| 12 | [Transformations and Regression](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/transformations) | Chapter 12: Transformations and Regression |
| 13 | [Logistic Regression](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/logistic-regression) | Chapter 13: Logistic Regression |
| 14 | [Working with Logistic Regression](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/working-with-logistic) | Chapter 14: Working with Logistic Regression |
| 15 | [Other Generalized Linear Models](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/other-glms) | Chapter 15: Other Generalized Linear Models |
| 16 | [Design and Sample Size Decisions](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/design-and-sample-size) | Chapter 16: Design and Sample Size Decisions |
| 17 | [Poststratification and Missing-Data Imputation](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/poststratification-missing) | Chapter 17: Poststratification and Missing-Data Imputation |
| 18 | [Causal Inference and Randomized Experiments](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/randomized-experiments) | Chapter 18: Causal Inference and Randomized Experiments |
| 19 | [Causal Inference Using Regression on the Treatment Variable](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/regression-on-treatment) | Chapter 19: Causal Inference Using Regression on the Treatment Variable |
| 20 | [Observational Studies with All Confounders Assumed to Be Measured](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/observational-studies) | Chapter 20: Observational Studies with All Confounders Assumed to Be Measured |
| 21 | [Additional Topics in Causal Inference](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/additional-causal-topics) | Chapter 21: Additional Topics in Causal Inference |
| 22 | [Advanced Regression and Multilevel Models](https://github.com/learnr2-tutorials/gelman.regression/tree/main/inst/tutorials/advanced-regression) | Chapter 22: Advanced Regression and Multilevel Models |

### wickham.ggplot2

[Repository](https://github.com/learnr2-tutorials/wickham.ggplot2) · [Website](https://learnr2-tutorials.github.io/wickham.ggplot2/) · [Project guide](https://github.com/learnr2-tutorials/wickham.ggplot2/blob/main/PROJECT-GUIDE.md)

**Source:** [*ggplot2: Elegant Graphics for Data Analysis*](https://ggplot2-book.org/) (3rd edition, in progress online) by Hadley Wickham, Danielle Navarro, and Thomas Lin Pedersen, accompanied by [hadley/ggplot2-book](https://github.com/hadley/ggplot2-book). [No license stated](https://github.com/hadley/ggplot2-book/issues/163): free to read online by the publisher's permission.

The package cannot be `ggplot2`, the CRAN package the book teaches, so `wickham.ggplot2` puts lead author Hadley Wickham's surname before `ggplot2`, matching `wickham.r4ds` and `wickham.advanced`. Because the book carries no open license, its tutorials restate each chapter in their own words and write original R code and graphics rather than copying prose, code, or figures; `tools/overlap.py` checks each tutorial against its Quarto source chapter(s).

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Introduction](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/introduction) | [Chapter 1: Introduction](https://ggplot2-book.org/introduction.html) |
| 2 | [First Steps](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/first-steps) | [Chapter 2: First steps](https://ggplot2-book.org/getting-started.html) |
| 3 | [Individual Geoms](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/individual-geoms) | [Chapter 3: Individual geoms](https://ggplot2-book.org/individual-geoms.html) |
| 4 | [Collective Geoms](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/collective-geoms) | [Chapter 4: Collective geoms](https://ggplot2-book.org/collective-geoms.html) |
| 5 | [Statistical Summaries](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/statistical-summaries) | [Chapter 5: Statistical summaries](https://ggplot2-book.org/statistical-summaries.html) |
| 6 | [Maps](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/maps) | [Chapter 6: Maps](https://ggplot2-book.org/maps.html) |
| 7 | [Networks](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/networks) | [Chapter 7: Networks](https://ggplot2-book.org/networks.html) |
| 8 | [Annotations](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/annotations) | [Chapter 8: Annotations](https://ggplot2-book.org/annotations.html) |
| 9 | [Arranging Plots](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/arranging-plots) | [Chapter 9: Arranging plots](https://ggplot2-book.org/arranging-plots.html) |
| 10 | [Position Scales and Axes](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/position-scales-and-axes) | [Chapter 10: Position scales and axes](https://ggplot2-book.org/scales-position.html) |
| 11 | [Colour Scales and Legends](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/colour-scales-and-legends) | [Chapter 11: Colour scales and legends](https://ggplot2-book.org/scales-colour.html) |
| 12 | [Other Aesthetics](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/other-aesthetics) | [Chapter 12: Other aesthetics](https://ggplot2-book.org/scales-other.html) |
| 13 | [Build a Plot Layer by Layer](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/plot-layer-by-layer) | [Chapter 13: Build a plot layer by layer](https://ggplot2-book.org/layers.html) |
| 14 | [Scales and Guides](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/scales-and-guides) | [Chapter 14: Scales and guides](https://ggplot2-book.org/scales-guides.html) |
| 15 | [Coordinate Systems](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/coordinate-systems) | [Chapter 15: Coordinate systems](https://ggplot2-book.org/coord.html) |
| 16 | [Faceting](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/faceting) | [Chapter 16: Faceting](https://ggplot2-book.org/facet.html) |
| 17 | [Themes](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/themes) | [Chapter 17: Themes](https://ggplot2-book.org/themes.html) |
| 18 | [Programming with ggplot2](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/programming-with-ggplot2) | [Chapter 18: Programming with ggplot2](https://ggplot2-book.org/programming.html) |
| 19 | [Internals of ggplot2](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/internals-of-ggplot2) | [Chapter 19: Internals of ggplot2](https://ggplot2-book.org/internals.html) |
| 20 | [Extending ggplot2](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/extending-ggplot2) | [Chapter 20: Extending ggplot2](https://ggplot2-book.org/extensions.html) |
| 21 | [A Case Study](https://github.com/learnr2-tutorials/wickham.ggplot2/tree/main/inst/tutorials/a-case-study) | [Chapter 21: A case study](https://ggplot2-book.org/ext-springs.html) |

### hernan.causal

[Repository](https://github.com/learnr2-tutorials/hernan.causal) · [Website](https://learnr2-tutorials.github.io/hernan.causal/) · [Project guide](https://github.com/learnr2-tutorials/hernan.causal/blob/main/PROJECT-GUIDE.md)

**Source:** [*Causal Inference: What If*](https://miguelhernan.org/whatifbook) (revised August 19, 2026) by Miguel A. Hernán and James M. Robins. All rights reserved (© 2020, 2026 Miguel Hernán and James Robins; Chapman & Hall/CRC); free PDF online. The book has no public source files and no chapter pages, so the table names each chapter without a link.

`hernan.causal` takes lead author Miguel A. Hernán's surname and `causal` from the title. The book is not openly licensed, so its tutorials restate each chapter in their own words and write original R analyses and graphics using CRAN **causaldata** (`greek_data`, `nhefs`, `nhefs_complete`), **geepack**, **MatchIt**, **WeightIt**, **AER**, **survival**, **boot**, and **marginaleffects** alongside reproducible longitudinal structural simulations rather than copying prose, code, or figures; `tools/overlap.py` checks each tutorial against the chapter's text.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [A Definition of Causal Effect](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/definition-of-causal-effect) | Chapter 1: A Definition of Causal Effect |
| 2 | [Randomized Experiments](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/randomized-experiments) | Chapter 2: Randomized Experiments |
| 3 | [Observational Studies](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/observational-studies) | Chapter 3: Observational Studies |
| 4 | [Effect Modification](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/effect-modification) | Chapter 4: Effect Modification |
| 5 | [Interaction](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/interaction) | Chapter 5: Interaction |
| 6 | [Graphical Representation of Causal Effects](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/graphical-representation) | Chapter 6: Graphical Representation of Causal Effects |
| 7 | [Confounding](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/confounding) | Chapter 7: Confounding |
| 8 | [Selection Bias](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/selection-bias) | Chapter 8: Selection Bias |
| 9 | [Measurement Bias and Noncausal Diagrams](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/measurement-bias) | Chapter 9: Measurement Bias and Noncausal Diagrams |
| 10 | [Random Variability](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/random-variability) | Chapter 10: Random Variability |
| 11 | [Why Model?](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/why-model) | Chapter 11: Why Model? |
| 12 | [IP Weighting and Marginal Structural Models](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/ip-weighting-and-msms) | Chapter 12: IP Weighting and Marginal Structural Models |
| 13 | [Standardization and the Parametric G-Formula](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/standardization-g-formula) | Chapter 13: Standardization and the Parametric G-Formula |
| 14 | [G-Estimation of Structural Nested Models](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/g-estimation-snms) | Chapter 14: G-Estimation of Structural Nested Models |
| 15 | [Outcome Regression and Propensity Scores](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/outcome-regression-pscores) | Chapter 15: Outcome Regression and Propensity Scores |
| 16 | [Instrumental Variable Estimation](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/instrumental-variables) | Chapter 16: Instrumental Variable Estimation |
| 17 | [Causal Survival Analysis](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/causal-survival-analysis) | Chapter 17: Causal Survival Analysis |
| 18 | [Variable Selection and High-Dimensional Data](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/variable-selection) | Chapter 18: Variable Selection and High-Dimensional Data |
| 19 | [Time-Varying Treatments](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/time-varying-treatments) | Chapter 19: Time-Varying Treatments |
| 20 | [Treatment-Confounder Feedback](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/treatment-confounder) | Chapter 20: Treatment-Confounder Feedback |
| 21 | [G-Methods for Time-Varying Treatments](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/g-methods-time-varying) | Chapter 21: G-Methods for Time-Varying Treatments |
| 22 | [Target Trial Emulation](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/target-trial-emulation) | Chapter 22: Target Trial Emulation |
| 23 | [Causal Mediation](https://github.com/learnr2-tutorials/hernan.causal/tree/main/inst/tutorials/causal-mediation) | Chapter 23: Causal Mediation |

### efron.inference

[Repository](https://github.com/learnr2-tutorials/efron.inference) · [Website](https://learnr2-tutorials.github.io/efron.inference/) · [Project guide](https://github.com/learnr2-tutorials/efron.inference/blob/main/PROJECT-GUIDE.md)

**Source:** [*Computer Age Statistical Inference: Algorithms, Evidence, and Data Science*](https://hastie.su.domains/CASI/) (1st edition, 2016; Student Edition, 2021) by Bradley Efron and Trevor Hastie. Personal use only (© 2016 Bradley Efron and Trevor Hastie; Cambridge University Press); free PDF online. The book has no public source files and no chapter pages, so the table names each chapter without a link.

`efron.inference` takes lead author Bradley Efron's surname and `inference` from the title. The book is not openly licensed, so its tutorials restate each chapter in their own words and write original R analyses and graphics using CRAN **CASIdata**, Efron's CRAN packages (**bcaboot**, **deconvolveR**, **locfdr**, **lars**), **dslabs**, and nine compact CSVs built from the official CASI data archive and chapter tables rather than copying prose, code, or figures; `tools/overlap.py` checks each tutorial against the chapter's text. Shared CSVs ship once in the first tutorial that uses them, and Tutorial 21 incorporates the book's unnumbered Epilogue alongside Chapter 21.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Algorithms and Inference](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/algorithms-and-inference) | Chapter 1: Algorithms and Inference |
| 2 | [Frequentist Inference](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/frequentist-inference) | Chapter 2: Frequentist Inference |
| 3 | [Bayesian Inference](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/bayesian-inference) | Chapter 3: Bayesian Inference |
| 4 | [Fisherian Inference and Maximum Likelihood Estimation](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/fisherian-inference) | Chapter 4: Fisherian Inference and Maximum Likelihood Estimation |
| 5 | [Parametric Models and Exponential Families](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/parametric-models) | Chapter 5: Parametric Models and Exponential Families |
| 6 | [Empirical Bayes](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/empirical-bayes) | Chapter 6: Empirical Bayes |
| 7 | [James-Stein Estimation and Ridge Regression](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/james-stein-and-ridge) | Chapter 7: James-Stein Estimation and Ridge Regression |
| 8 | [Generalized Linear Models and Regression Trees](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/glms-and-trees) | Chapter 8: Generalized Linear Models and Regression Trees |
| 9 | [Survival Analysis and the EM Algorithm](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/survival-analysis-and-em) | Chapter 9: Survival Analysis and the EM Algorithm |
| 10 | [The Jackknife and the Bootstrap](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/jackknife-and-bootstrap) | Chapter 10: The Jackknife and the Bootstrap |
| 11 | [Bootstrap Confidence Intervals](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/bootstrap-intervals) | Chapter 11: Bootstrap Confidence Intervals |
| 12 | [Cross-Validation and Cp Estimates of Prediction Error](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/cross-validation-and-cp) | Chapter 12: Cross-Validation and Cp Estimates of Prediction Error |
| 13 | [Objective Bayes Inference and Markov Chain Monte Carlo](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/objective-bayes-and-mcmc) | Chapter 13: Objective Bayes Inference and Markov Chain Monte Carlo |
| 14 | [Statistical Inference and Methodology in the Postwar Era](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/postwar-inference) | Chapter 14: Statistical Inference and Methodology in the Postwar Era |
| 15 | [Large-Scale Hypothesis Testing and False-Discovery Rates](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/large-scale-testing) | Chapter 15: Large-Scale Hypothesis Testing and False-Discovery Rates |
| 16 | [Sparse Modeling and the Lasso](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/sparse-modeling-and-lasso) | Chapter 16: Sparse Modeling and the Lasso |
| 17 | [Random Forests and Boosting](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/random-forests-and-boosting) | Chapter 17: Random Forests and Boosting |
| 18 | [Neural Networks and Deep Learning](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/neural-networks) | Chapter 18: Neural Networks and Deep Learning |
| 19 | [Support-Vector Machines and Kernel Methods](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/svms-and-kernels) | Chapter 19: Support-Vector Machines and Kernel Methods |
| 20 | [Inference After Model Selection](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/post-selection-inference) | Chapter 20: Inference After Model Selection |
| 21 | [Empirical Bayes Estimation Strategies](https://github.com/learnr2-tutorials/efron.inference/tree/main/inst/tutorials/empirical-bayes-strategies) | Chapter 21: Empirical Bayes Estimation Strategies (and Epilogue) |

### hastie.esl

[Repository](https://github.com/learnr2-tutorials/hastie.esl) · [Website](https://learnr2-tutorials.github.io/hastie.esl/) · [Project guide](https://github.com/learnr2-tutorials/hastie.esl/blob/main/PROJECT-GUIDE.md)

**Source:** [*The Elements of Statistical Learning: Data Mining, Inference, and Prediction*](https://hastie.su.domains/ElemStatLearn/) (2nd edition, 2009; corrected 12th printing, January 2017) by Trevor Hastie, Robert Tibshirani, and Jerome Friedman. [All rights reserved](https://hastie.su.domains/ElemStatLearn/download.html) (Springer Science+Business Media, LLC); free PDF by the publisher's permission. The book has no public source files and no chapter pages, so the table names each chapter without a link.

`hastie.esl` takes lead author Trevor Hastie's surname and the book's well-known initials, matching `james.islr`, `bishop.prml`, and `gelman.bda`. Because the book is not openly licensed, its tutorials restate each chapter in their own words and write original R code and graphics using datasets from the [companion data archive](https://hastie.su.domains/ElemStatLearn/data.html) and CRAN packages (**glmnet**, **MASS**, **splines**, **boot**, **mgcv**, **rpart**, **earth**, **xgboost**, **nnet**, **e1071**, **kernlab**, **class**, **FNN**, **cluster**, **fastICA**, **randomForest**, **igraph**) rather than copying prose, code, or figures; `tools/overlap.py` checks each tutorial against the chapter's text.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Introduction](https://github.com/learnr2-tutorials/hastie.esl/tree/main/inst/tutorials/introduction) | Chapter 1: Introduction |
| 2 | [Overview of Supervised Learning](https://github.com/learnr2-tutorials/hastie.esl/tree/main/inst/tutorials/supervised-learning) | Chapter 2: Overview of Supervised Learning |
| 3 | [Linear Methods for Regression](https://github.com/learnr2-tutorials/hastie.esl/tree/main/inst/tutorials/linear-regression) | Chapter 3: Linear Methods for Regression |
| 4 | [Linear Methods for Classification](https://github.com/learnr2-tutorials/hastie.esl/tree/main/inst/tutorials/linear-classification) | Chapter 4: Linear Methods for Classification |
| 5 | [Basis Expansions and Regularization](https://github.com/learnr2-tutorials/hastie.esl/tree/main/inst/tutorials/basis-expansions) | Chapter 5: Basis Expansions and Regularization |
| 6 | [Kernel Smoothing Methods](https://github.com/learnr2-tutorials/hastie.esl/tree/main/inst/tutorials/kernel-smoothing) | Chapter 6: Kernel Smoothing Methods |
| 7 | [Model Assessment and Selection](https://github.com/learnr2-tutorials/hastie.esl/tree/main/inst/tutorials/model-assessment) | Chapter 7: Model Assessment and Selection |
| 8 | [Model Inference and Averaging](https://github.com/learnr2-tutorials/hastie.esl/tree/main/inst/tutorials/model-inference) | Chapter 8: Model Inference and Averaging |
| 9 | [Additive Models, Trees, and Related Methods](https://github.com/learnr2-tutorials/hastie.esl/tree/main/inst/tutorials/additive-models-trees) | Chapter 9: Additive Models, Trees, and Related Methods |
| 10 | [Boosting and Additive Trees](https://github.com/learnr2-tutorials/hastie.esl/tree/main/inst/tutorials/boosting-additive-trees) | Chapter 10: Boosting and Additive Trees |
| 11 | [Neural Networks](https://github.com/learnr2-tutorials/hastie.esl/tree/main/inst/tutorials/neural-networks) | Chapter 11: Neural Networks |
| 12 | [Support Vector Machines and Flexible Discriminants](https://github.com/learnr2-tutorials/hastie.esl/tree/main/inst/tutorials/support-vector-machines) | Chapter 12: Support Vector Machines and Flexible Discriminants |
| 13 | [Prototype Methods and Nearest-Neighbors](https://github.com/learnr2-tutorials/hastie.esl/tree/main/inst/tutorials/nearest-neighbors) | Chapter 13: Prototype Methods and Nearest-Neighbors |
| 14 | [Unsupervised Learning](https://github.com/learnr2-tutorials/hastie.esl/tree/main/inst/tutorials/unsupervised-learning) | Chapter 14: Unsupervised Learning |
| 15 | [Random Forests](https://github.com/learnr2-tutorials/hastie.esl/tree/main/inst/tutorials/random-forests) | Chapter 15: Random Forests |
| 16 | [Ensemble Learning](https://github.com/learnr2-tutorials/hastie.esl/tree/main/inst/tutorials/ensemble-learning) | Chapter 16: Ensemble Learning |
| 17 | [Undirected Graphical Models](https://github.com/learnr2-tutorials/hastie.esl/tree/main/inst/tutorials/graphical-models) | Chapter 17: Undirected Graphical Models |
| 18 | [High-Dimensional Problems](https://github.com/learnr2-tutorials/hastie.esl/tree/main/inst/tutorials/high-dimensional) | Chapter 18: High-Dimensional Problems |

### vanderplas.handbook

[Repository](https://github.com/learnr2-tutorials/vanderplas.handbook) · [Website](https://learnr2-tutorials.github.io/vanderplas.handbook/) · [Project guide](https://github.com/learnr2-tutorials/vanderplas.handbook/blob/main/PROJECT-GUIDE.md)

**Source:** [*Python Data Science Handbook*](https://jakevdp.github.io/PythonDataScienceHandbook/) (2nd edition, 2023) by Jake VanderPlas, a book whose text is under [CC BY-NC-ND 3.0 US](https://creativecommons.org/licenses/by-nc-nd/3.0/us/) and code is under [MIT](https://github.com/jakevdp/PythonDataScienceHandbook/blob/master/LICENSE-CODE), built from its Jupyter notebook source, [jakevdp/PythonDataScienceHandbook](https://github.com/jakevdp/PythonDataScienceHandbook).

`vanderplas.handbook` takes author Jake VanderPlas's surname and `handbook` from the title, setting it apart from *A Whirlwind Tour of Python* and Wes McKinney's *Python for Data Analysis*. Each of the book's 56 substantive chapter notebooks across its five parts becomes one tutorial (skipping brief part-landing and "Further Resources" stubs, the removed Basemap chapter, and the Appendix), and students work in Python inside `work.qmd` (rendered via **reticulate** in the package and Quarto's Jupyter engine in the student's repo). The book's text is CC BY-NC-ND 3.0 US, so `tools/verbatim.py` checks that every sentence from the notebooks appears unaltered (`0` near-miss adaptations across all 56 tutorials). Shared datasets ship once in the first tutorial that uses them, and dynamic remote fetchers (`seaborn.load_dataset()`, `fetch_20newsgroups()`, `fetch_lfw_people()`, `fetch_openml()`) are replaced with offline extracts or bundled **Scikit-Learn** and **scikit-image** datasets so no tutorial makes network calls at render time.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Help and Documentation in IPython](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/help-and-documentation) | [Chapter 1.1: Help and Documentation in IPython](https://jakevdp.github.io/PythonDataScienceHandbook/01.01-help-and-documentation.html) |
| 2 | [Keyboard Shortcuts in the IPython Shell](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/keyboard-shortcuts) | [Chapter 1.2: Keyboard Shortcuts in the IPython Shell](https://jakevdp.github.io/PythonDataScienceHandbook/01.02-shell-keyboard-shortcuts.html) |
| 3 | [IPython Magic Commands](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/magic-commands) | [Chapter 1.3: IPython Magic Commands](https://jakevdp.github.io/PythonDataScienceHandbook/01.03-magic-commands.html) |
| 4 | [Input and Output History](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/input-output-history) | [Chapter 1.4: Input and Output History](https://jakevdp.github.io/PythonDataScienceHandbook/01.04-input-output-history.html) |
| 5 | [IPython and Shell Commands](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/shell-commands) | [Chapter 1.5: IPython and Shell Commands](https://jakevdp.github.io/PythonDataScienceHandbook/01.05-ipython-and-shell-commands.html) |
| 6 | [Errors and Debugging](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/errors-and-debugging) | [Chapter 1.6: Errors and Debugging](https://jakevdp.github.io/PythonDataScienceHandbook/01.06-errors-and-debugging.html) |
| 7 | [Profiling and Timing Code](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/timing-and-profiling) | [Chapter 1.7: Profiling and Timing Code](https://jakevdp.github.io/PythonDataScienceHandbook/01.07-timing-and-profiling.html) |
| 8 | [Understanding Data Types in Python](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/understanding-data-types) | [Chapter 2.1: Understanding Data Types in Python](https://jakevdp.github.io/PythonDataScienceHandbook/02.01-understanding-data-types.html) |
| 9 | [The Basics of NumPy Arrays](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/numpy-array-basics) | [Chapter 2.2: The Basics of NumPy Arrays](https://jakevdp.github.io/PythonDataScienceHandbook/02.02-the-basics-of-numpy-arrays.html) |
| 10 | [Computation on NumPy Arrays: Universal Functions](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/universal-functions) | [Chapter 2.3: Computation on NumPy Arrays: Universal Functions](https://jakevdp.github.io/PythonDataScienceHandbook/02.03-computation-on-arrays-ufuncs.html) |
| 11 | [Aggregations: Min, Max, and Everything In Between](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/array-aggregations) | [Chapter 2.4: Aggregations: Min, Max, and Everything In Between](https://jakevdp.github.io/PythonDataScienceHandbook/02.04-computation-on-arrays-aggregates.html) |
| 12 | [Computation on Arrays: Broadcasting](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/array-broadcasting) | [Chapter 2.5: Computation on Arrays: Broadcasting](https://jakevdp.github.io/PythonDataScienceHandbook/02.05-computation-on-arrays-broadcasting.html) |
| 13 | [Comparisons, Masks, and Boolean Logic](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/boolean-arrays-and-masks) | [Chapter 2.6: Comparisons, Masks, and Boolean Logic](https://jakevdp.github.io/PythonDataScienceHandbook/02.06-boolean-arrays-and-masks.html) |
| 14 | [Fancy Indexing](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/fancy-indexing) | [Chapter 2.7: Fancy Indexing](https://jakevdp.github.io/PythonDataScienceHandbook/02.07-fancy-indexing.html) |
| 15 | [Sorting Arrays](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/sorting-arrays) | [Chapter 2.8: Sorting Arrays](https://jakevdp.github.io/PythonDataScienceHandbook/02.08-sorting.html) |
| 16 | [Structured Data: NumPy's Structured Arrays](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/structured-arrays) | [Chapter 2.9: Structured Data: NumPy's Structured Arrays](https://jakevdp.github.io/PythonDataScienceHandbook/02.09-structured-data-numpy.html) |
| 17 | [Introducing Pandas Objects](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/pandas-objects) | [Chapter 3.1: Introducing Pandas Objects](https://jakevdp.github.io/PythonDataScienceHandbook/03.01-introducing-pandas-objects.html) |
| 18 | [Data Indexing and Selection](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/indexing-and-selection) | [Chapter 3.2: Data Indexing and Selection](https://jakevdp.github.io/PythonDataScienceHandbook/03.02-data-indexing-and-selection.html) |
| 19 | [Operating on Data in Pandas](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/operations-in-pandas) | [Chapter 3.3: Operating on Data in Pandas](https://jakevdp.github.io/PythonDataScienceHandbook/03.03-operations-in-pandas.html) |
| 20 | [Handling Missing Data](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/handling-missing-data) | [Chapter 3.4: Handling Missing Data](https://jakevdp.github.io/PythonDataScienceHandbook/03.04-missing-values.html) |
| 21 | [Hierarchical Indexing](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/hierarchical-indexing) | [Chapter 3.5: Hierarchical Indexing](https://jakevdp.github.io/PythonDataScienceHandbook/03.05-hierarchical-indexing.html) |
| 22 | [Combining Datasets: Concat and Append](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/concat-and-append) | [Chapter 3.6: Combining Datasets: Concat and Append](https://jakevdp.github.io/PythonDataScienceHandbook/03.06-concat-and-append.html) |
| 23 | [Combining Datasets: Merge and Join](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/merge-and-join) | [Chapter 3.7: Combining Datasets: Merge and Join](https://jakevdp.github.io/PythonDataScienceHandbook/03.07-merge-and-join.html) |
| 24 | [Aggregation and Grouping](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/aggregation-and-grouping) | [Chapter 3.8: Aggregation and Grouping](https://jakevdp.github.io/PythonDataScienceHandbook/03.08-aggregation-and-grouping.html) |
| 25 | [Pivot Tables](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/pivot-tables) | [Chapter 3.9: Pivot Tables](https://jakevdp.github.io/PythonDataScienceHandbook/03.09-pivot-tables.html) |
| 26 | [Vectorized String Operations](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/vectorized-strings) | [Chapter 3.10: Vectorized String Operations](https://jakevdp.github.io/PythonDataScienceHandbook/03.10-working-with-strings.html) |
| 27 | [Working with Time Series](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/working-with-time-series) | [Chapter 3.11: Working with Time Series](https://jakevdp.github.io/PythonDataScienceHandbook/03.11-working-with-time-series.html) |
| 28 | [High-Performance Pandas: eval() and query()](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/eval-and-query) | [Chapter 3.12: High-Performance Pandas: eval() and query()](https://jakevdp.github.io/PythonDataScienceHandbook/03.12-performance-eval-and-query.html) |
| 29 | [Visualization with Matplotlib](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/intro-to-matplotlib) | [Chapter 4.0: Visualization with Matplotlib](https://jakevdp.github.io/PythonDataScienceHandbook/04.00-introduction-to-matplotlib.html) |
| 30 | [Simple Line Plots](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/simple-line-plots) | [Chapter 4.1: Simple Line Plots](https://jakevdp.github.io/PythonDataScienceHandbook/04.01-simple-line-plots.html) |
| 31 | [Simple Scatter Plots](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/simple-scatter-plots) | [Chapter 4.2: Simple Scatter Plots](https://jakevdp.github.io/PythonDataScienceHandbook/04.02-simple-scatter-plots.html) |
| 32 | [Visualizing Errors](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/visualizing-errors) | [Chapter 4.3: Visualizing Errors](https://jakevdp.github.io/PythonDataScienceHandbook/04.03-errorbars.html) |
| 33 | [Density and Contour Plots](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/density-and-contour) | [Chapter 4.4: Density and Contour Plots](https://jakevdp.github.io/PythonDataScienceHandbook/04.04-density-and-contour-plots.html) |
| 34 | [Histograms, Binnings, and Density](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/histograms-and-binnings) | [Chapter 4.5: Histograms, Binnings, and Density](https://jakevdp.github.io/PythonDataScienceHandbook/04.05-histograms-and-binnings.html) |
| 35 | [Customizing Plot Legends](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/customizing-legends) | [Chapter 4.6: Customizing Plot Legends](https://jakevdp.github.io/PythonDataScienceHandbook/04.06-customizing-legends.html) |
| 36 | [Customizing Colorbars](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/customizing-colorbars) | [Chapter 4.7: Customizing Colorbars](https://jakevdp.github.io/PythonDataScienceHandbook/04.07-customizing-colorbars.html) |
| 37 | [Multiple Subplots](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/multiple-subplots) | [Chapter 4.8: Multiple Subplots](https://jakevdp.github.io/PythonDataScienceHandbook/04.08-multiple-subplots.html) |
| 38 | [Text and Annotation](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/text-and-annotation) | [Chapter 4.9: Text and Annotation](https://jakevdp.github.io/PythonDataScienceHandbook/04.09-text-and-annotation.html) |
| 39 | [Customizing Ticks](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/customizing-ticks) | [Chapter 4.10: Customizing Ticks](https://jakevdp.github.io/PythonDataScienceHandbook/04.10-customizing-ticks.html) |
| 40 | [Customizing Matplotlib: Configurations and Stylesheets](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/settings-and-stylesheets) | [Chapter 4.11: Customizing Matplotlib: Configurations and Stylesheets](https://jakevdp.github.io/PythonDataScienceHandbook/04.11-settings-and-stylesheets.html) |
| 41 | [Three-Dimensional Plotting in Matplotlib](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/three-dimensional-plots) | [Chapter 4.12: Three-Dimensional Plotting in Matplotlib](https://jakevdp.github.io/PythonDataScienceHandbook/04.12-three-dimensional-plotting.html) |
| 42 | [Visualization with Seaborn](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/seaborn-visualization) | [Chapter 4.14: Visualization with Seaborn](https://jakevdp.github.io/PythonDataScienceHandbook/04.14-visualization-with-seaborn.html) |
| 43 | [What Is Machine Learning?](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/what-is-machine-learning) | [Chapter 5.1: What Is Machine Learning?](https://jakevdp.github.io/PythonDataScienceHandbook/05.01-what-is-machine-learning.html) |
| 44 | [Introducing Scikit-Learn](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/introducing-scikit-learn) | [Chapter 5.2: Introducing Scikit-Learn](https://jakevdp.github.io/PythonDataScienceHandbook/05.02-introducing-scikit-learn.html) |
| 45 | [Hyperparameters and Model Validation](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/model-validation) | [Chapter 5.3: Hyperparameters and Model Validation](https://jakevdp.github.io/PythonDataScienceHandbook/05.03-hyperparameters-and-model-validation.html) |
| 46 | [Feature Engineering](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/feature-engineering) | [Chapter 5.4: Feature Engineering](https://jakevdp.github.io/PythonDataScienceHandbook/05.04-feature-engineering.html) |
| 47 | [In Depth: Naive Bayes Classification](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/naive-bayes) | [Chapter 5.5: In Depth: Naive Bayes Classification](https://jakevdp.github.io/PythonDataScienceHandbook/05.05-naive-bayes.html) |
| 48 | [In Depth: Linear Regression](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/linear-regression) | [Chapter 5.6: In Depth: Linear Regression](https://jakevdp.github.io/PythonDataScienceHandbook/05.06-linear-regression.html) |
| 49 | [In-Depth: Support Vector Machines](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/support-vector-machines) | [Chapter 5.7: In-Depth: Support Vector Machines](https://jakevdp.github.io/PythonDataScienceHandbook/05.07-support-vector-machines.html) |
| 50 | [In-Depth: Decision Trees and Random Forests](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/random-forests) | [Chapter 5.8: In-Depth: Decision Trees and Random Forests](https://jakevdp.github.io/PythonDataScienceHandbook/05.08-random-forests.html) |
| 51 | [In Depth: Principal Component Analysis](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/principal-components) | [Chapter 5.9: In Depth: Principal Component Analysis](https://jakevdp.github.io/PythonDataScienceHandbook/05.09-principal-component-analysis.html) |
| 52 | [In-Depth: Manifold Learning](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/manifold-learning) | [Chapter 5.10: In-Depth: Manifold Learning](https://jakevdp.github.io/PythonDataScienceHandbook/05.10-manifold-learning.html) |
| 53 | [In Depth: k-Means Clustering](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/k-means-clustering) | [Chapter 5.11: In Depth: k-Means Clustering](https://jakevdp.github.io/PythonDataScienceHandbook/05.11-k-means.html) |
| 54 | [In Depth: Gaussian Mixture Models](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/gaussian-mixtures) | [Chapter 5.12: In Depth: Gaussian Mixture Models](https://jakevdp.github.io/PythonDataScienceHandbook/05.12-gaussian-mixtures.html) |
| 55 | [In-Depth: Kernel Density Estimation](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/kernel-density) | [Chapter 5.13: In-Depth: Kernel Density Estimation](https://jakevdp.github.io/PythonDataScienceHandbook/05.13-kernel-density-estimation.html) |
| 56 | [Application: A Face Detection Pipeline](https://github.com/learnr2-tutorials/vanderplas.handbook/tree/main/inst/tutorials/face-detection-pipeline) | [Chapter 5.14: Application: A Face Detection Pipeline](https://jakevdp.github.io/PythonDataScienceHandbook/05.14-image-features.html) |

### mckinney.pydata

[Repository](https://github.com/learnr2-tutorials/mckinney.pydata) · [Website](https://learnr2-tutorials.github.io/mckinney.pydata/) · [Project guide](https://github.com/learnr2-tutorials/mckinney.pydata/blob/main/PROJECT-GUIDE.md)

**Source:** [*Python for Data Analysis*](https://wesmckinney.com/book) (3rd edition, 2022) by Wes McKinney, a book that is all rights reserved and free to read online, with code under MIT in [wesm/pydata-book](https://github.com/wesm/pydata-book) (`3rd-edition` branch).

`mckinney.pydata` takes the author's surname and `pydata` from the name of the book's code repository. The book states no license for its text, so each tutorial restates it in its own words, and `tools/overlap.py` checks for copied runs. Students work in Python inside `work.qmd`. Chapters 1 to 12 and the two appendices each become one tutorial; Chapter 13, the data analysis examples, becomes five, one per section. The data come from the book's repository, with two exceptions: *Data Cleaning and Preparation* uses the FDIC failed-bank list where the book uses a MovieLens file, and *MovieLens 1M Dataset* ships no data, because GroupLens does not allow redistribution. Students download that data from GroupLens, and rendering that tutorial needs network access.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Preliminaries](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/preliminaries) | [Chapter 1: Preliminaries](https://wesmckinney.com/book/preliminaries.html) |
| 2 | [Python Language Basics, IPython, and Jupyter Notebooks](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/python-basics) | [Chapter 2: Python Language Basics, IPython, and Jupyter Notebooks](https://wesmckinney.com/book/python-basics.html) |
| 3 | [Built-In Data Structures, Functions, and Files](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/builtin-data-structures) | [Chapter 3: Built-In Data Structures, Functions, and Files](https://wesmckinney.com/book/python-builtin.html) |
| 4 | [NumPy Basics: Arrays and Vectorized Computation](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/numpy-basics) | [Chapter 4: NumPy Basics: Arrays and Vectorized Computation](https://wesmckinney.com/book/numpy-basics.html) |
| 5 | [Getting Started with pandas](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/pandas-basics) | [Chapter 5: Getting Started with pandas](https://wesmckinney.com/book/pandas-basics.html) |
| 6 | [Data Loading, Storage, and File Formats](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/data-loading) | [Chapter 6: Data Loading, Storage, and File Formats](https://wesmckinney.com/book/accessing-data.html) |
| 7 | [Data Cleaning and Preparation](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/data-cleaning) | [Chapter 7: Data Cleaning and Preparation](https://wesmckinney.com/book/data-cleaning.html) |
| 8 | [Data Wrangling: Join, Combine, and Reshape](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/data-wrangling) | [Chapter 8: Data Wrangling: Join, Combine, and Reshape](https://wesmckinney.com/book/data-wrangling.html) |
| 9 | [Plotting and Visualization](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/plotting-and-visualization) | [Chapter 9: Plotting and Visualization](https://wesmckinney.com/book/plotting-and-visualization.html) |
| 10 | [Data Aggregation and Group Operations](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/data-aggregation) | [Chapter 10: Data Aggregation and Group Operations](https://wesmckinney.com/book/data-aggregation.html) |
| 11 | [Time Series](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/time-series) | [Chapter 11: Time Series](https://wesmckinney.com/book/time-series.html) |
| 12 | [Introduction to Modeling Libraries in Python](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/modeling-libraries) | [Chapter 12: Introduction to Modeling Libraries in Python](https://wesmckinney.com/book/modeling.html) |
| 13 | [Bitly Data from 1.USA.gov](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/bitly-data) | [Section 13.1: Bitly Data from 1.USA.gov](https://wesmckinney.com/book/data-analysis-examples.html) |
| 14 | [MovieLens 1M Dataset](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/movielens) | [Section 13.2: MovieLens 1M Dataset](https://wesmckinney.com/book/data-analysis-examples.html) |
| 15 | [US Baby Names 1880–2010](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/baby-names) | [Chapter 13.3: US Baby Names 1880–2010](https://wesmckinney.com/book/data-analysis-examples.html#baby_names) |
| 16 | [USDA Food Database](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/usda-food) | [Chapter 13.4: USDA Food Database](https://wesmckinney.com/book/data-analysis-examples.html#prep_example) |
| 17 | [2012 Federal Election Commission Database](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/fec-donations) | [Chapter 13.5: 2012 Federal Election Commission Database](https://wesmckinney.com/book/data-analysis-examples.html#groupby_fec) |
| 18 | [Advanced NumPy](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/advanced-numpy) | [Appendix A: Advanced NumPy](https://wesmckinney.com/book/advanced-numpy.html) |
| 19 | [More on the IPython System](https://github.com/learnr2-tutorials/mckinney.pydata/tree/main/inst/tutorials/ipython-system) | [Appendix B: More on the IPython System](https://wesmckinney.com/book/ipython.html) |

### cunningham.mixtape

[Repository](https://github.com/learnr2-tutorials/cunningham.mixtape) · [Website](https://learnr2-tutorials.github.io/cunningham.mixtape/) · [Project guide](https://github.com/learnr2-tutorials/cunningham.mixtape/blob/main/PROJECT-GUIDE.md)

**Source:** [*Causal Inference: The Mixtape*](https://mixtape.scunning.com) (2nd edition, in progress online; 1st edition, Yale, 2021) by Scott Cunningham, a book with no license stated on its site, with data and code under MIT in [scunning1975/mixtape](https://github.com/scunning1975/mixtape).

`cunningham.mixtape` takes the author's surname and `mixtape` from the title. The book states no license, so each tutorial restates it in its own words, and `tools/overlap.py` checks for copied runs. The tutorials follow the second edition's chapters, and a tutorial's number is its chapter's number: Chapters 1 and 2 have no tutorial. Students work in R.

| # | Tutorial | Source chapter |
|---|---|---|
| 3 | [Potential Outcomes and Randomization](https://github.com/learnr2-tutorials/cunningham.mixtape/tree/main/inst/tutorials/potential-outcomes) | [Chapter 3: Potential Outcomes and Randomization](https://mixtape.scunning.com/03-Potential_Outcomes_and_Randomization.html) |
| 4 | [Directed Acyclic Graphs](https://github.com/learnr2-tutorials/cunningham.mixtape/tree/main/inst/tutorials/directed-acyclic-graphs) | [Chapter 4: Directed Acyclic Graphs](https://mixtape.scunning.com/04-Directed_Acyclical_Graphs.html) |
| 5 | [Unconfoundedness](https://github.com/learnr2-tutorials/cunningham.mixtape/tree/main/inst/tutorials/unconfoundedness) | [Chapter 5: Unconfoundedness](https://mixtape.scunning.com/05-Causal_Cross_Sectional_Designs.html) |
| 6 | [Regression Discontinuity](https://github.com/learnr2-tutorials/cunningham.mixtape/tree/main/inst/tutorials/regression-discontinuity) | [Chapter 6: Regression Discontinuity](https://mixtape.scunning.com/06-Regression_Discontinuity.html) |
| 7 | [Instrumental Variables](https://github.com/learnr2-tutorials/cunningham.mixtape/tree/main/inst/tutorials/instrumental-variables) | [Chapter 7: Instrumental Variables](https://mixtape.scunning.com/07-Instrumental_Variables.html) |
| 8 | [Causal Panel Designs](https://github.com/learnr2-tutorials/cunningham.mixtape/tree/main/inst/tutorials/panel-data) | [Chapter 8: Causal Panel Designs](https://mixtape.scunning.com/08-Panel_Data.html) |
| 9 | [Difference-in-Differences Fundamentals](https://github.com/learnr2-tutorials/cunningham.mixtape/tree/main/inst/tutorials/difference-in-differences) | [Chapter 9: Difference-in-Differences Fundamentals](https://mixtape.scunning.com/09-Difference_in_Differences.html) |
| 10 | [Complex Diff-in-Diff Designs](https://github.com/learnr2-tutorials/cunningham.mixtape/tree/main/inst/tutorials/complex-diff-in-diff) | [Chapter 10: Complex Diff-in-Diff Designs](https://mixtape.scunning.com/10-Complex_Diff_in_Diff.html) |
| 11 | [Synthetic Control](https://github.com/learnr2-tutorials/cunningham.mixtape/tree/main/inst/tutorials/synthetic-control) | [Chapter 11: Synthetic Control](https://mixtape.scunning.com/11-Synthetic_Control.html) |

### murphy.probabilistic

[Repository](https://github.com/learnr2-tutorials/murphy.probabilistic) · [Website](https://learnr2-tutorials.github.io/murphy.probabilistic/) · [Project guide](https://github.com/learnr2-tutorials/murphy.probabilistic/blob/main/PROJECT-GUIDE.md)

**Source:** [*Probabilistic Machine Learning: An Introduction*](https://probml.github.io/pml-book/book1.html) (2022) by Kevin P. Murphy, a book whose draft PDF is under [CC BY-NC-ND](https://probml.github.io/pml-book), read from the PDF release pinned in the package, with figure code under MIT in [probml/pyprobml](https://github.com/probml/pyprobml).

`murphy.probabilistic` takes the author's surname and `probabilistic` from the title. It covers the first volume only; the second, *Advanced Topics*, is listed below. The license allows no adaptations, so a tutorial quotes the book unaltered or restates it, and `tools/verbatim.py` checks the quotations. Students work in Python inside `work.qmd`. Each tutorial ships its own data. *Generalized Linear Models* uses a seeded 20,000-row sample of its insurance claims data, *Recommender Systems* uses simulated ratings in place of MovieLens, and only the tutorial for Chapter 14 needs PyTorch.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Introduction](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/introduction) | [Chapter 1: Introduction](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=31) |
| 2 | [Probability: Univariate Models](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/probability-univariate) | [Chapter 2: Probability: Univariate Models](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=63) |
| 3 | [Probability: Multivariate Models](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/probability-multivariate) | [Chapter 3: Probability: Multivariate Models](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=107) |
| 4 | [Statistics](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/statistics) | [Chapter 4: Statistics](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=137) |
| 5 | [Decision Theory](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/decision-theory) | [Chapter 5: Decision Theory](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=197) |
| 6 | [Information Theory](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/information-theory) | [Chapter 6: Information Theory](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=237) |
| 7 | [Linear Algebra](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/linear-algebra) | [Chapter 7: Linear Algebra](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=259) |
| 8 | [Optimization](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/optimization) | [Chapter 8: Optimization](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=305) |
| 9 | [Linear Discriminant Analysis](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/linear-discriminant) | [Chapter 9: Linear Discriminant Analysis](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=353) |
| 10 | [Logistic Regression](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/logistic-regression) | [Chapter 10: Logistic Regression](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=369) |
| 11 | [Linear Regression](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/linear-regression) | [Chapter 11: Linear Regression](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=401) |
| 12 | [Generalized Linear Models](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/glms) | [Chapter 12: Generalized Linear Models](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=445) |
| 13 | [Neural Networks for Tabular Data](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/neural-nets-tabular) | [Chapter 13: Neural Networks for Tabular Data](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=455) |
| 14 | [Neural Networks for Images](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/neural-nets-images) | [Chapter 14: Neural Networks for Images](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=497) |
| 15 | [Neural Networks for Sequences](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/neural-nets-sequences) | [Chapter 15: Neural Networks for Sequences](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=533) |
| 16 | [Exemplar-based Methods](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/exemplar-methods) | [Chapter 16: Exemplar-based Methods](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=577) |
| 17 | [Kernel Methods](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/kernel-methods) | [Chapter 17: Kernel Methods](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=597) |
| 18 | [Trees, Forests, Bagging, and Boosting](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/trees-forests-boosting) | [Chapter 18: Trees, Forests, Bagging, and Boosting](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=633) |
| 19 | [Learning with Fewer Labeled Examples](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/fewer-labels) | [Chapter 19: Learning with Fewer Labeled Examples](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=657) |
| 20 | [Dimensionality Reduction](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/dimensionality-reduction) | [Chapter 20: Dimensionality Reduction](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=687) |
| 21 | [Clustering](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/clustering) | [Chapter 21: Clustering](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=745) |
| 22 | [Recommender Systems](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/recommender-systems) | [Chapter 22: Recommender Systems](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=771) |
| 23 | [Graph Embeddings](https://github.com/learnr2-tutorials/murphy.probabilistic/tree/main/inst/tutorials/graph-embeddings) | [Chapter 23: Graph Embeddings](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=783) |

### goodfellow.deeplearning

[Repository](https://github.com/learnr2-tutorials/goodfellow.deeplearning) · [Website](https://learnr2-tutorials.github.io/goodfellow.deeplearning/) · [Project guide](https://github.com/learnr2-tutorials/goodfellow.deeplearning/blob/main/PROJECT-GUIDE.md)

**Source:** [*Deep Learning*](https://www.deeplearningbook.org) (1st edition, 2016) by Ian Goodfellow, Yoshua Bengio, and Aaron Courville, a book with no license stated that is free to read online as HTML.

`goodfellow.deeplearning` takes the first author's surname and `deeplearning` from the title. The book states no license, so each tutorial restates it in its own words, and `tools/overlap.py` checks for copied runs. The book has no code and no data, so each tutorial builds its own small experiments in Python inside `work.qmd`, mostly on Scikit-Learn's built-in datasets and on simulated data, with NumPy and, in some tutorials, the CPU build of PyTorch.

| # | Tutorial | Source chapter |
|---|---|---|
| 1 | [Introduction](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/introduction) | [Chapter 1: Introduction](https://www.deeplearningbook.org/contents/intro.html) |
| 2 | [Linear Algebra](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/linear-algebra) | [Chapter 2: Linear Algebra](https://www.deeplearningbook.org/contents/linear_algebra.html) |
| 3 | [Probability and Information Theory](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/probability-information) | [Chapter 3: Probability and Information Theory](https://www.deeplearningbook.org/contents/prob.html) |
| 4 | [Numerical Computation](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/numerical-computation) | [Chapter 4: Numerical Computation](https://www.deeplearningbook.org/contents/numerical.html) |
| 5 | [Machine Learning Basics](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/machine-learning-basics) | [Chapter 5: Machine Learning Basics](https://www.deeplearningbook.org/contents/ml.html) |
| 6 | [Deep Feedforward Networks](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/feedforward-networks) | [Chapter 6: Deep Feedforward Networks](https://www.deeplearningbook.org/contents/mlp.html) |
| 7 | [Regularization for Deep Learning](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/regularization) | [Chapter 7: Regularization for Deep Learning](https://www.deeplearningbook.org/contents/regularization.html) |
| 8 | [Optimization for Training Deep Models](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/optimization) | [Chapter 8: Optimization for Training Deep Models](https://www.deeplearningbook.org/contents/optimization.html) |
| 9 | [Convolutional Networks](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/convolutional-networks) | [Chapter 9: Convolutional Networks](https://www.deeplearningbook.org/contents/convnets.html) |
| 10 | [Sequence Modeling: Recurrent and Recursive Nets](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/recurrent-networks) | [Chapter 10: Sequence Modeling: Recurrent and Recursive Nets](https://www.deeplearningbook.org/contents/rnn.html) |
| 11 | [Practical Methodology](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/practical-methodology) | [Chapter 11: Practical Methodology](https://www.deeplearningbook.org/contents/guidelines.html) |
| 12 | [Applications](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/applications) | [Chapter 12: Applications](https://www.deeplearningbook.org/contents/applications.html) |
| 13 | [Linear Factor Models](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/linear-factor-models) | [Chapter 13: Linear Factor Models](https://www.deeplearningbook.org/contents/linear_factors.html) |
| 14 | [Autoencoders](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/autoencoders) | [Chapter 14: Autoencoders](https://www.deeplearningbook.org/contents/autoencoders.html) |
| 15 | [Representation Learning](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/representation-learning) | [Chapter 15: Representation Learning](https://www.deeplearningbook.org/contents/representation.html) |
| 16 | [Structured Probabilistic Models for Deep Learning](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/structured-models) | [Chapter 16: Structured Probabilistic Models for Deep Learning](https://www.deeplearningbook.org/contents/graphical_models.html) |
| 17 | [Monte Carlo Methods](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/monte-carlo) | [Chapter 17: Monte Carlo Methods](https://www.deeplearningbook.org/contents/monte_carlo.html) |
| 18 | [Confronting the Partition Function](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/partition-function) | [Chapter 18: Confronting the Partition Function](https://www.deeplearningbook.org/contents/partition.html) |
| 19 | [Approximate Inference](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/approximate-inference) | [Chapter 19: Approximate Inference](https://www.deeplearningbook.org/contents/inference.html) |
| 20 | [Deep Generative Models](https://github.com/learnr2-tutorials/goodfellow.deeplearning/tree/main/inst/tutorials/deep-generative-models) | [Chapter 20: Deep Generative Models](https://www.deeplearningbook.org/contents/generative_models.html) |

## Projects in progress

None at present.

## Forthcoming projects

Books chosen for a collection that does not exist yet, each in its latest edition, grouped by subject. Work from a book's source files where they are public (guide §7, *A book chapter*).

A book's package name is chosen with care when its collection is taken up (guide §8, *Naming the package*); "Not chosen" marks the rest. Its edition, full author list, license, and source files were checked against the book's own pages and repos in December 2026. A year is given only where a page confirmed it. The license decides how much of the book a tutorial may copy (guide §7, *The source's license*): a book with no license stated is all rights reserved, so its tutorials restate it in their own words. Read the license again, and the book's copyright page, before writing any tutorial.

### Statistical learning and machine learning

| Name | Book | Edition | Authors | License | Source files |
|---|---|---|---|---|---|
| Not chosen | [*Probabilistic Machine Learning: Advanced Topics*](https://probml.github.io/pml-book/book2.html) | 2023 | Kevin P. Murphy | [CC BY-NC-ND](https://probml.github.io/pml-book) for the draft PDF; version not stated. | None public. The PDF only; [probml/pml2-book](https://github.com/probml/pml2-book) holds releases and issues, under an MIT license for the repo. The first volume is [`murphy.probabilistic`](#murphyprobabilistic). |

## Related repositories

These are in the [PPBDS](https://github.com/PPBDS) organization, not this one. The guides in this repo refer to them.

| Repository | What it is |
|---|---|
| [`learnr2`](https://github.com/PPBDS/learnr2) | The R package that every tutorial is built with. Its `AGENTS.md` is the authoring guide for the file format. |
| [`techne.tutorials`](https://github.com/PPBDS/techne.tutorials) | Tutorials on VS Code, Codespaces, the terminal, Git, GitHub, Quarto, and AI coding tools. |
| [`vscode.tutorials`](https://github.com/PPBDS/vscode.tutorials) | Tutorials on VS Code with GitHub Codespaces. The style rules take their terminal vocabulary from it. |
| [`techne.book`](https://github.com/PPBDS/techne.book) | The companion book for `techne.tutorials`, and the model for [`books.md`](books.md). |
| [`codespace-starter`](https://github.com/PPBDS/codespace-starter) | The template for a student's Codespace, used when checking tutorials ([`checking.md`](checking.md)). |
