# EstateIQ

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://estateiq-dfw.streamlit.app)

## Live Application

Explore the interactive dashboard: [Launch EstateIQ](https://estateiq-dfw.streamlit.app)

The public demonstration uses synthetic housing data to showcase the platform's analytics, forecasting, and investment modeling capabilities.

### Real Estate Intelligence & Investment Analytics

EstateIQ is an interactive real estate analytics platform designed to analyze housing market trends, forecast future home values, and evaluate real estate investment opportunities across the Dallas-Fort Worth metropolitan area.

The platform combines data science, statistical analysis, predictive modeling, database management, and financial calculations into a unified interactive dashboard.

## Project Overview

- 74,809 historical housing records
- 123 housing markets analyzed
- 12-month home value forecasts
- Interactive real estate investment analysis
- Historical housing data sourced from Zillow

## Key Features

### Market Overview

- Interactive historical housing market visualizations
- Comparison of home values across multiple cities
- Ranking of housing markets by current home value
- Historical property appreciation
- Compound annual growth rate (CAGR)
- Year-over-year growth analysis
- Market declines from historical peaks

### Market Forecast

- 12-month home value predictions
- Interactive historical and predicted value charts
- City-specific forecasting
- Model performance evaluation using MAE and RMSE
- Baseline model comparison
- Downloadable monthly forecast data

### Investment Calculator

- Mortgage payment calculations
- Vacancy-adjusted rental income
- Net operating income (NOI)
- Capitalization rate
- Monthly and annual cash flow
- Cash-on-cash return
- Property appreciation projections
- Mortgage balance and equity projections
- Long-term investment profit and return on investment

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data cleaning and analysis |
| NumPy | Numerical computations |
| Scikit-learn | Predictive modeling |
| SQLite | Database management |
| Streamlit | Interactive web application |
| Plotly | Interactive data visualization |
| Matplotlib | Exploratory data visualization |
| Seaborn | Statistical visualization |
| Joblib | Model serialization |
| Git and GitHub | Version control |

## Data Pipeline

1. Collect historical housing data from Zillow.
2. Clean and preprocess housing records.
3. Filter data for Dallas-Fort Worth housing markets.
4. Store structured data in a SQLite database.
5. Perform exploratory data analysis.
6. Calculate historical market growth metrics.
7. Train and evaluate forecasting models.
8. Generate future home value predictions.
9. Present results through an interactive dashboard.

## Model Evaluation

Forecasting models are evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- Baseline model comparison

EstateIQ displays model performance metrics alongside predictions to provide transparency regarding forecasting accuracy. Forecasting models do not consistently outperform the baseline across all evaluated markets.

## Project Structure

```
estate-iq/
├── .streamlit/
│   └── config.toml
├── data/
├── models/
├── notebooks/
├── pages/
│   ├── 0_Market_Overview.py
│   ├── 1_Market_Forecast.py
│   └── 2_Investment_Calculator.py
├── src/
│   ├── analyze_data.py
│   ├── clean_data.py
│   ├── compare_models.py
│   ├── create_database.py
│   ├── explore_data.py
│   ├── forecast.py
│   ├── growth_analysis.py
│   ├── investment_calculator.py
│   ├── market_trends.py
│   ├── query_database.py
│   └── train_model.py
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on macOS or Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

After preparing the required datasets in the `data/` directory, launch the application:

```bash
python -m streamlit run app.py
```

## Data Source

Zillow Research Housing Data

https://www.zillow.com/research/data/

Raw housing datasets are excluded from the repository. Users must obtain the necessary data from the original source in accordance with its applicable terms.

## Future Improvements

- Expand forecasting coverage to additional housing markets
- Improve forecasting accuracy through additional model experimentation
- Incorporate economic and demographic indicators
- Add geographic housing market visualizations
- Implement automated data updates
- Expand investment scenario and sensitivity analysis
- Incorporate rental income datasets

## Disclaimer

EstateIQ is an independent educational and research project. Forecasts and financial projections are estimates and should not be considered professional financial or investment advice.

## Author

**Arshia Sharma**

Data Science | Purdue University
