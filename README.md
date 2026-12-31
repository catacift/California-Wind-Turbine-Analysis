
# California Wind Turbine Analysis

## Project Overview

This project analyzes wind turbine infrastructure across California using data from the U.S. Wind Turbine Database (USWTDB).

The objective is to explore turbine installations, installed capacity, equipment characteristics, and geographic distribution through Python-based data analysis and visualization.

## Data Source

- U.S. Wind Turbine Database (USWTDB)
- U.S. Geological Survey (USGS)
- API: https://energy.usgs.gov/api/uswtdb/v1/turbines

## Key Findings

- 4,947 wind turbine records downloaded for California.
- 19 counties represented in the dataset.
- 6,022.63 MW of summed recorded turbine rated capacity.
- Vestas and GE Wind are the most frequently listed manufacturers.

Note: Capacity totals include records with available rated-capacity data only.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Requests

## Data Analysis

The project includes:

1. Data collection through the USWTDB API.
2. Data cleaning and preparation.
3. Missing-value assessment.
4. Exploratory data analysis.
5. Statistical summaries.
6. Data visualization.

## Visualizations

### 1. Turbine Installations by Year

![Turbines by Year](visualizations/turbines_by_year.png)

### 2. Installed Capacity by County

![Capacity by County](visualizations/capacity_by_county.png)

### 3. Turbine Capacity Distribution

![Capacity Distribution](visualizations/capacity_distribution.png)

### 4. Rotor Diameter vs. Turbine Capacity

![Rotor vs Capacity](visualizations/rotor_vs_capacity.png)

### 5. Geographic Distribution

![Turbine Locations](visualizations/turbine_locations.png)

### 6. Average Hub Height by Year

![Hub Height](visualizations/hub_height_by_year.png)

## Project Structure

- `data/`: Downloaded and processed dataset.
- `visualizations/`: Generated charts.
- `california-wind-turbine-analysis.py`: Main analysis script.
- `requirements.txt`: Python dependencies.

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the analysis:

```bash
python california-wind-turbine-analysis.py
```

## Author

Data Analytics Portfolio Project
