# Logistics Data Analysis – Week 1

**Student:** Aniruddha Mehta  
**Program:** TY B.Sc.  
**Internship:** Logistics Data Analyst Intern  
**Task:** Week 1 – Strategic Planning and Data Exploration in Logistics

## Project Overview

This project studies logistics performance in an e-commerce fulfilment network. The analysis uses the publicly available **Brazilian E-Commerce Public Dataset by Olist** as the main research dataset.

The project focuses on:

- Delivery performance
- Late-delivery analysis
- Freight-cost efficiency
- Customer satisfaction
- Predictive analytics
- Customer/order segmentation
- Future route and resource optimisation

## Key KPIs

1. **On-Time Delivery Rate**
2. **Average Delivery Lead Time**
3. **Freight Cost per Order**
4. **Late Delivery Rate**
5. **Average Customer Review Score**

## Data Source

Brazilian E-Commerce Public Dataset by Olist:

https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

The dataset contains approximately 100,000 orders from 2016–2018 and multiple related tables covering orders, customers, sellers, products, payments, reviews, order items and geolocation.

> The raw dataset is intentionally not included in this repository. Download it from the public source above and place the CSV files inside `data/raw/`.

## Project Structure

```text
logistics-data-analysis/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── raw/
│   │   └── README.md
│   └── processed/
│       └── README.md
│
├── notebooks/
│   └── week1_logistics_analysis.ipynb
│
├── src/
│   └── logistics_analysis.py
│
└── reports/
    └── Week_1_Logistics_Strategic_Planning_Report.docx
```

## Analytical Workflow

```text
Business Problem
      ↓
Data Collection
      ↓
Data Cleaning
      ↓
Data Integration
      ↓
Feature Engineering
      ↓
EDA + KPI Analysis
      ↓
Predictive Modelling
      ↓
Clustering
      ↓
Route Optimisation
      ↓
Business Recommendations
```

## Data Science Methods

### Regression
Predict delivery duration using factors such as freight value, order value, number of items, product weight and geographic distance.

### Classification
Predict whether an order is likely to be delivered late.

### Clustering
Group orders/customers with similar logistics characteristics using K-Means.

### Optimisation
The future operational phase can use Google OR-Tools for vehicle-routing and resource-allocation problems.

## Installation

```bash
pip install -r requirements.txt
```

## Running the Python Analysis

After downloading the Olist CSV files and placing them in `data/raw/`:

```bash
python src/logistics_analysis.py
```

## Notebook

The notebook in `notebooks/week1_logistics_analysis.ipynb` demonstrates the Week 1 workflow:

- Loading data
- Inspecting tables
- Cleaning dates
- Calculating delivery days
- Calculating delay days
- Calculating on-time delivery
- Computing logistics KPIs
- Basic visualisation
- Preparing features for future modelling

## Expected Outcomes

The project is designed to identify:

- Locations or sellers with higher delivery delays
- Relationships between freight cost and delivery time
- Operational patterns affecting customer satisfaction
- High-risk delivery segments
- Opportunities for improved resource allocation

## Author

**Aniruddha Mehta**  
TY B.Sc. | Logistics Data Analyst Intern
