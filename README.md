# Short-Run-Forex-Eigenvalue-Pricing

## 1. Project Description

This repository reproduces and extends the analysis presented in:

- **Shalishali, M. K., & Ho, C. (2010)** — _Analysis of Short-Run Exchange Rate Behavior in the Asian Market_

The goal of this project is to explore **short-run exchange rate dynamics** using empirical data and econometric techniques, with emphasis on relationships between **spot** and **forward exchange rates** across regional and global markets.

We extend the original framework by comparing results across **Asian**, **European**, and **North American** currency pairs.

Exchange rate behavior reflects the complex interaction between monetary policy, capital flows, and speculative expectations.  
Understanding **short-run movements** in exchange rates helps assess the efficiency of the foreign exchange market and evaluate predictive models based on spot and forward rates.

This project implements the methodology from _Shalishali & Ho (2010)_ using a stepwise workflow combining **data acquisition**, **matrix-based scaling**, **regression analysis**, and **market strategy testing**.

## 2. Table of Contents (optional)

- [Project Description](#project-description)
- [Table of Contents](#table-of-contents)
- [Objectives of Project](#objectives-of-project)
- [Project Status & Project Roadmap](#project-status--project-roadmap)
- [Methodology & Workflow](#methodology--workflow)
- [Results & Visuals](#results--visuals)
- [Repository Structure](#repository-structure)
- [Authors & Acknowledgements](#authors--acknowledgements)
- [References](#references)
- [License](#license)

## 3. Objectives of Project

1. **Replicate the original analysis** – Reproduce the findings of Shalishali & Ho (2010) on short-run exchange rate behavior in the Asian market.
2. **Expand geographic coverage** – Extend the study to include European and North American currency pairs to compare regional differences.
3. **Analyze relationships between forward and spot rates** – Evaluate short-run predictability and market efficiency using regression and eigenvector scaling methods.
4. **Implement and evaluate trading strategies** – Use insights from forward vs. spot rate relationships to test potential strategies in simulated or historical market conditions.
5. **Provide a framework for further extensions** – Create a modular workflow that allows incorporation of emerging market currencies, nonlinear models, or volatility-based methods (e.g., GARCH) in future research.

## 4. Project Status & Project Roadmap

The project is currently in the initial phases and data gathering

### Project Status

We currently are working on the data gathering phase of the project.

- **Current Version:** v0.1.0
- **Development Stage:** Wrapping Up
- **Last Updated:** 12/12/2025

### Project Roadmap

- **Phase 1:** Data Acquisition
- **Phase 2:** Algorithm creation and application of Eigenvector Scaling Methods
- **Phase 3:** Data Analysis
- **Phase 4:** Strategy Implementation

## 5. Methodology & Workflow

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed posuere consectetur est at lobortis. Curabitur blandit tempus porttitor. Aenean lacinia bibendum nulla sed consectetur. Etiam porta sem malesuada magna mollis euismod.

### Methodology

### 0. Acquiring Our Data

We used the Yahoo Finance library in Python to retrieve two years' worth of closing price data for all cross-pairs. We then exported the data into a CSV file and rounded all data points to 6 significant figures.

- We retrieved data for all possible cross-pairs stemming from seven currencies (excluding identical pairs). 
- The seven currencies we referenced were **AUD (Australian Dollar)**, **CAD (Canadian Dollar)**, **CHF (Swiss Franc)**, **EUR (Euro)**, **GBP (Pound Sterling)**, **JPY (Japanese Yen)**, and **USD (United States Dollar)**. 
- The two years spanned from January 2nd, 2023, to December 31st, 2024.

---

### 1. Eigenvector Scaling Method

We implement the **eigenvector scaling method** described in _Shalishali & Ho (2010)_ to normalize and interpret the relationships among exchange rate variables.  
This approach provides a means of identifying dominant components in the data and ensuring comparability across multiple currency pairs.

---

### 2. Data Analysis via Ordinary Linear Regression

Ordinary Least Squares (OLS) regression is used to analyze the **relationship between spot and forward exchange rates**, testing for market efficiency and short-run predictability.  
Regression results are compared to findings reported in the 2010 paper, focusing on:

- Correlation strength between forward and subsequent spot rates
- Statistical significance and stationarity considerations
- Regional differences across currency markets

---

### 3. Strategy Implementation: Forward vs. Spot Market

Based on the regression and eigenvector analyses, we implement and evaluate **trading strategies** derived from the relationship between the forward and spot markets.  
This step examines:

- Potential arbitrage or speculative opportunities
- Performance under different regional conditions
- Limitations of predictive accuracy in the short run

### Workflow

1. Lorem ipsum dolor sit amet, consectetur adipiscing elit.
2. Integer posuere erat a ante venenatis dapibus posuere velit aliquet.
3. Cras mattis consectetur purus sit amet fermentum.
4. Nulla vitae elit libero, a pharetra augue.
5. Donec ullamcorper nulla non metus auctor fringilla.

## 6. Results & Visuals

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Integer posuere erat a ante venenatis dapibus posuere velit aliquet. Sed posuere consectetur est at lobortis. Aenean lacinia bibendum nulla sed consectetur. Vivamus sagittis lacus vel augue laoreet rutrum faucibus dolor auctor.

### Results

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Curabitur blandit tempus porttitor. Donec ullamcorper nulla non metus auctor fringilla. Praesent commodo cursus magna, vel scelerisque nisl consectetur et. Cras mattis consectetur purus sit amet fermentum.

- **Result 1:** Lorem ipsum dolor sit amet, consectetur adipiscing elit.
- **Result 2:** Integer posuere erat a ante venenatis dapibus posuere velit aliquet.
- **Result 3:** Cras justo odio, dapibus ac facilisis in, egestas eget quam.

### Visuals

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla vitae elit libero, a pharetra augue. Vestibulum id ligula porta felis euismod semper. Donec sed odio dui.

#### Example Visual

![Placeholder Image](https://github.com/BaruchFQETeam/Short-Run-Forex-Eigenvalue-Pricing/blob/main/results/hit_rate_visualization.png?raw=true)

_Figure 1: Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla vitae elit libero, a pharetra augue._

## 7. Repository Structure

### Directory Overview

```
Short-Run-Forex-Eigenvalue-Pricing/
├── src/                          # Source code modules
│   ├── data/                     # Data loading and utilities
│   │   ├── yfinance_spot_data.py # Download forex data from Yahoo Finance
│   │   ├── FxCsvLoader.py        # Load and parse CSV forex data
│   │   └── CurrencyList.py       # Extract currency list from data
│   │
│   ├── models/                   # Matrix models and calculations
│   │   ├── MarketMatrix.py       # Build market matrix from spot data
│   │   ├── ForecastMatrix.py     # Generate forecast matrix using eigenvectors
│   │   └── build_matrices_from_csv.py  # Build time-series matrices
│   │
│   └── analysis/                 # Analysis and summary functions
│       ├── summary_table_for_pair.py   # Generate summary for single pair
│       ├── summary_for_all_pairs.py    # Generate summaries for all pairs
│       └── AugmentedDickeyFuller.py    # Statistical tests
│
├── scripts/                      # Executable scripts
│   └── forex_pipeline.py         # Main pipeline script
│
├── data/                         # Data files
│   ├── yfinance_spot_data.csv    # Downloaded forex spot data
│   └── adf_test_results_capped.csv
│
├── results/                      # Analysis results
│   ├── hit_rate.py              # Calculate hit rates
│   ├── visualize_hit_rate.py    # Visualize hit rate results
│   ├── hit_rate_results.csv     # Hit rate calculations
│   └── hit_rate_visualization.png
│
├── summary_outputs/              # Summary tables for all pairs
│   ├── *_summary.csv            # Individual pair summaries
│   └── all_summaries.txt        # Combined summary file
│
├── test/                         # Unit and integration tests
│
└── README.md                     # This file
```

### Quick Start

#### Run Complete Pipeline

```bash
# Run from project root
python scripts/forex_pipeline.py --start 2020-01-02 --end 2025-01-02
```

This will:
1. Download forex data from Yahoo Finance
2. Generate summary tables for all currency pairs
3. Calculate hit rates
4. Create visualizations

#### Run Individual Components

```bash
# Download data only
python -m src.data.yfinance_spot_data

# Generate summaries only
python -m src.analysis.summary_for_all_pairs

# Calculate hit rates
cd results && python hit_rate.py

# Create visualizations
cd results && python visualize_hit_rate.py
```

### Module Descriptions

#### Data Module (`src/data/`)
- **yfinance_spot_data.py**: Downloads historical forex data for 7 major currencies (AUD, CAD, CHF, EUR, GBP, JPY, USD) from Yahoo Finance
- **FxCsvLoader.py**: Parses CSV files into dictionary format
- **CurrencyList.py**: Extracts unique currency names from forex pairs

#### Models Module (`src/models/`)
- **MarketMatrix.py**: Creates market matrix from spot prices
- **ForecastMatrix.py**: Generates forecast matrix using eigenvalue/eigenvector method
- **build_matrices_from_csv.py**: Builds complete time-series of market and forecast matrices

#### Analysis Module (`src/analysis/`)
- **summary_table_for_pair.py**: Generates detailed summary comparing predictions vs actual movements for a single currency pair
- **summary_for_all_pairs.py**: Generates summaries for all currency pairs
- **AugmentedDickeyFuller.py**: Performs statistical tests on forex data

#### Scripts
- **forex_pipeline.py**: Main orchestration script that runs the complete analysis pipeline

#### Results
- **hit_rate.py**: Calculates prediction accuracy (hit rate) for all currency pairs
- **visualize_hit_rate.py**: Creates comprehensive visualizations of hit rate performance

### Output Files

- `data/yfinance_spot_data.csv`: Raw forex spot data
- `summary_outputs/*.csv`: Individual summary tables for each currency pair
- `results/hit_rate_results.csv`: Hit rate statistics for all pairs
- `results/hit_rate_visualization.png`: Visualizations of hit rate performance

### Requirements

```bash
pip install pandas numpy yfinance matplotlib seaborn
```

## 8. Authors & Acknowledgements

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed posuere consectetur est at lobortis. Curabitur blandit tempus porttitor. Integer posuere erat a ante venenatis dapibus posuere velit aliquet. Aenean lacinia bibendum nulla sed consectetur.

### Authors

Team Leaders:

- **Harvey H**
- **Alexandre Tilly**

Members:

- **Bryan L**
- **Saikaung S**
- **Andy L**
- **Joaquin S**

### Acknowledgements

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Vivamus sagittis lacus vel augue laoreet rutrum faucibus dolor auctor. Sed posuere consectetur est at lobortis. Curabitur blandit tempus porttitor. Donec ullamcorper nulla non metus auctor fringilla.

Special thanks to:

- Lorem ipsum dolor sit amet, consectetur adipiscing elit.
- Integer posuere erat a ante venenatis dapibus posuere velit aliquet.
- Cras justo odio, dapibus ac facilisis in, egestas eget quam.

## 9. References

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Integer posuere erat a ante venenatis dapibus posuere velit aliquet. Sed posuere consectetur est at lobortis. Aenean lacinia bibendum nulla sed consectetur. Vivamus sagittis lacus vel augue laoreet rutrum faucibus dolor auctor.

### Example References

1. Lorem, I. & Ipsum, D. (2023). _Lorem Ipsum Dolor Sit Amet_. Consectetur Publishing.
2. Dolor, S. & Amet, C. (2022). _Vestibulum Id Ligula Porta Felis_. Lorem Press.
3. Sit, A. & Met, E. (2021). _Integer Posuere Erat a Ante_. Ipsum Academic.
4. Consectetur, V. (2020). _Sed Posuere Consectetur Est at Lobortis_. Dolor Publishing.
5. Ipsum, L. (2019). _Aenean Lacinia Bibendum Nulla Sed Consectetur_. Lorem Ipsum Press.

## 10. License

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed posuere consectetur est at lobortis. Integer posuere erat a ante venenatis dapibus posuere velit aliquet. Curabitur blandit tempus porttitor. Aenean lacinia bibendum nulla sed consectetur.

This project is licensed under the **Lorem Ipsum License**, Version 1.0.  
For more information, see the [LICENSE](LICENSE) file.

### Notes

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Vivamus sagittis lacus vel augue laoreet rutrum faucibus dolor auctor. Donec ullamcorper nulla non metus auctor fringilla. Praesent commodo cursus magna, vel scelerisque nisl consectetur et.
