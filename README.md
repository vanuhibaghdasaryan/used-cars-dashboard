# Used Car Market Dashboard

An interactive multi-page dashboard built with **Dash**, **Plotly**, and **Dash Bootstrap Components** for exploring the Polish used car market and identifying the main factors influencing used car prices.

---

## Project Overview

The goal of this project is to analyze used car listings and provide interactive insights into factors affecting car prices, including:

- Production year
- Mileage
- Engine power
- Fuel type
- Vehicle brand
- Vehicle type and transmission

The dashboard enables users to explore market trends and compare vehicles using interactive visualizations and filters.

---

## Project Structure

```text
used_cars_dashboard_project/
├── app.py
├── data_loader.py
├── requirements.txt
├── README.md
├── .gitignore
├── assets/
│   ├── Car_sale_ads.csv
│   └── styles.css
└── pages/
    ├── overview.py
    ├── market.py
    └── explorer.py
```

---

## Dataset

Source: Kaggle — [Poland Cars for Sale Dataset](https://www.kaggle.com/datasets/bartoszpieniak/poland-cars-for-sale-dataset)

The dataset contains used car advertisements from the Polish market with information such as:

- Vehicle_brand
- Vehicle_model
- Price
- Currency
- Production_year
- Mileage_km
- Power_HP
- Fuel_type
- Transmission
- Type (vehicle body type)
- Condition (New / Used)

### Dataset Setup

The dataset file is not included in this repository due to file size limitations.

Download the dataset from Kaggle:

https://www.kaggle.com/datasets/bartoszpieniak/poland-cars-for-sale-dataset

After downloading:

**Step 1:** Rename the dataset file to:

```text
Car_sale_ads.csv
```

**Step 2:** Place it inside the `assets` folder:

```text
used_cars_dashboard_project/
├── assets/
│   ├── Car_sale_ads.csv
│   └── styles.css
```

---

## Dashboard Pages

| Page | Purpose |
|------|----------|
| Overview | Displays KPI summary cards, brand comparisons, and price trends over time |
| Market Analysis | Shows fuel type comparisons, transmission/body type patterns, and mileage distributions |
| Price Explorer | Provides interactive filtering and detailed exploration of vehicle characteristics |

---

## Dashboard Features

### Overview Page

- Total listings KPI
- Median price KPI
- Median mileage KPI
- Median engine power KPI
- Brand price comparison
- Production year price trends

### Market Analysis Page

- Fuel type price and volume comparison
- Body type × transmission heatmap
- Mileage distribution by fuel type

### Price Explorer Page

- Brand filtering
- Fuel type filtering
- Production year range selection
- Mileage filtering
- Maximum price filtering
- Price vs engine power visualization
- Price distribution histogram

---

## Data Processing

The dataset undergoes preprocessing before visualization:

- Currency conversion to PLN
- Date conversion to datetime format
- Removal of extreme price values
- Production year filtering
- Missing value handling
- Data cleaning for visualization consistency

---

## Installation and Running

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the application

```bash
python app.py
```

### 3. Open in browser

```text
http://127.0.0.1:8050
```

---

## Technologies Used

- Python
- Dash
- Plotly
- Dash Bootstrap Components
- Pandas
- NumPy

---
