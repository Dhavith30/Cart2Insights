# Cart2Insights: Decoding E-Commerce Performance

## Project Objective
Analyze multi-table e-commerce operational data (orders, customers, products, sellers, payments, deliveries, and reviews) to uncover actionable business insights using Python, MySQL, Statistics, and Streamlit.

## Directory Structure
```text
Cart2Insights/
├── data/
│   ├── raw/
│   └── cleaned/
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_quality_analysis.ipynb
│   ├── 03_data_cleaning.ipynb
│   ├── 04_sql_analysis.ipynb
│   ├── 05_feature_engineering.ipynb
│   ├── 06_eda.ipynb
│   └── 07_statistical_analysis.ipynb
├── streamlit/
│   ├── app.py
│   ├── database.py
│   ├── queries.py
│   └── utils.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup & Execution Steps
1. Place all 9 raw CSV datasets inside `data/raw/`.
2. Install required libraries:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your MySQL credentials (optional if using default `root` with empty password):
   ```bash
   set DB_HOST=localhost
   set DB_USER=root
   set DB_PASSWORD=your_password
   ```
4. Run notebooks `01` through `07` in sequence.
5. Launch the Streamlit dashboard:
   ```bash
   streamlit run streamlit/app.py
   ```

## Key Business Insights (Observation -> Interpretation -> Business Impact)
1. **Delivery Delays Hurt Ratings:** Delayed orders receive significantly lower review scores (confirmed via Two-Sample T-Test, p < 0.05). Improving logistics SLAs in high-delay states will directly boost customer satisfaction.
2. **Category Revenue Concentration:** Top categories such as `health_beauty`, `watches_gifts`, and `bed_bath_table` drive a major share of platform revenue (confirmed via One-Way ANOVA). Targeted promotions on high-AOV categories can maximize revenue.
3. **Low Repeat Customer Rate:** The majority of buyers are one-time purchasers. Introducing loyalty discounts or post-purchase coupons can improve customer retention.
