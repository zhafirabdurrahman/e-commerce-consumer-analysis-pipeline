# 📊 Customer Transaction Analysis Pipeline
An end-to-end data pipeline for analyzing customer transactions using PostgreSQL, Apache Airflow, Elasticsearch, and Kibana.

---
## 📌 Project Overview
This project implements an **end-to-end customer transaction analytics pipeline**, combining data ingestion, automated ETL, data validation, and interactive visualization to generate actionable business insights.  

Using **PostgreSQL, Apache Airflow, Great Expectations, Elasticsearch, and Kibana**, the pipeline ensures data reliability and scalability while enabling exploratory data analysis (EDA) to support strategic decision-making across marketing, operations, and customer experience teams.


---

## 🎯 Objective
With the increasing complexity of customer data and transaction records caused by diverse products and purchasing channels, companies require comprehensive data analysis to better understand their customers.

The objectives of this project are:
- Identify **top-performing product categories**
- Analyze **customer purchasing behavior**
- Evaluate **payment method preferences**
- Measure **customer satisfaction levels**
- Detect **seasonal and temporal transaction patterns**
- Provide **actionable insights** for strategic business planning

---

## 📊 Dataset Overview
The dataset used in this project is sourced from [Mendeley Data](https://data.mendeley.com/datasets/5p26b3dmd9/1) and stored in CSV format. It consists of **1,000 customer transaction records** with **28 attributes**, capturing customer demographics, purchasing behavior, transaction details, and customer experience metrics.


### 🔑 Key Data Components
The dataset includes the following groups of variables:

- **Customer Demographics**  
  Age, gender, income level, education level, and region.

- **Transaction Details**  
  Transaction date, purchase amount, purchase frequency, discount usage, and loyalty program participation.

- **Product & Category Information**  
  Purchase category, product type, and purchase channel.

- **Payment Information**  
  Payment methods used across transactions.

- **Customer Experience Metrics**  
  Customer satisfaction scores and related behavioral indicators.

This dataset supports analysis of **purchasing patterns, dominant product categories, payment preferences, customer satisfaction levels, and seasonal transaction trends**, providing a strong foundation for data-driven business insights and strategic decision-making.

---
## 🧪 Methodology

1. **Data Ingestion (PostgreSQL)**  
   Raw transaction data is stored in PostgreSQL to ensure structured, reliable, and scalable data management.

2. **ETL Pipeline (Apache Airflow)**  
   Apache Airflow DAGs orchestrate the Extract, Transform, and Load (ETL) processes, enabling automated and scheduled data workflows.

3. **Data Cleaning & Validation (Great Expectations)**  
   Data cleaning is performed within the Airflow pipeline, including handling missing values, standardizing formats, and validating data quality using **Great Expectations (GX)** to enforce schema consistency, value ranges, and completeness checks.

4. **Data Indexing (Elasticsearch)**  
   Cleaned and validated data is loaded into Elasticsearch to support fast indexing and efficient querying.

5. **Data Visualization (Kibana)**  
   Interactive dashboards are built in Kibana to support data exploration, monitoring, and analytical insight generation.

---
## 🏗️ System Architecture
This project implements an end-to-end analytics pipeline designed to ensure data reliability, scalability, and fast insight generation.

**Pipeline Flow:**  
PostgreSQL → Apache Airflow (ETL & Data Validation) → Elasticsearch → Kibana

- **PostgreSQL** stores raw and structured transaction data  
- **Apache Airflow** orchestrates ETL workflows and automates scheduling  
- **Great Expectations** ensures data quality through validation rules  
- **Elasticsearch** enables fast indexing and querying of analytical data  
- **Kibana** provides interactive dashboards for business insights  

---

## 📂 Project Structure

```text
├── images/                    # Images and visual assets for documentation
├── raw_data.csv               # Raw customer transaction dataset
├── cleaned_data.csv           # Cleaned and validated dataset
├── data_pipeline.py           # ETL pipeline script
├── data_validation_GX.ipynb   # Data validation using Great Expectations
├── DAG_graph.png              # Airflow DAG workflow visualization
└── README.md                  # Project documentation

```
---
## 🔍 Analysis & Key Insights

### Top 5 Product Categories
- Transactions are highly concentrated in a small number of product categories.
- This confirms the **Pareto Principle (80/20 Rule)**, where a limited set of products contributes the majority of sales.
- **Business Impact:**  
  Focus inventory management, promotions, and product placement on top-performing categories to maximize revenue.

---

### Payment Method Analysis
- Digital payment methods (e.g., Credit Card, E-Wallet) dominate transactions.
- Indicates customer preference for **fast, secure, and practical** payment options.
- **Business Impact:**  
  Prioritize stability, security, and promotional partnerships with popular payment methods, while reviewing low-usage options.

---

### Customer Income Distribution
- Transactions are dominated by **middle to high income** segments.
- **Business Impact:**  
  - Offer tiered pricing strategies (mid-range to premium products)
  - Customize promotions based on purchasing power
  - Implement loyalty and membership programs for high-value customers

---

### Customer Satisfaction Analysis
- Average customer satisfaction score: **5.399 / 10**
- Falls into the **moderate satisfaction category**
- **Business Impact:**  
  Indicates significant room for improvement, especially in:
  - Customer service responsiveness
  - Checkout and delivery processes
  - After-sales support

---

### Transaction Trend Over Time
- Purchase amounts fluctuate throughout the year.
- Peaks observed around **March–April** and **August–September**, likely influenced by:
  - Seasonal promotions
  - Holidays and special events
- Drops observed near year-end may be affected by incomplete data or shifting consumer behavior.
- **Business Impact:**  
  Helps optimize **campaign timing**, promotion calendars, and stock planning.

---

### Product Category Tag Cloud
- Categories such as **Electronics, Sports & Outdoors, Home Appliances, and Jewelry & Accessories** appear most frequently.
- **Business Impact:**  
  Confirms category dominance and supports prioritization in inventory and marketing strategies.

---

## 🛠️ Tools & Technologies

| Category | Tools / Technologies | Description |
|--------|----------------------|-------------|
| Programming Language | Python | Data analysis and processing |
| Data Manipulation | Pandas, NumPy | Data cleaning, transformation, and numerical computation |
| Database | PostgreSQL | Structured data storage and management |
| ETL Orchestration | Apache Airflow | Workflow scheduling and ETL automation |
| Data Validation | Great Expectations (GX) | Data quality checks and validation |
| Search & Indexing | Elasticsearch | Fast data indexing and querying |
| Data Visualization | Kibana | Interactive dashboards and data exploration |
| Visualization Library | Matplotlib, Seaborn | Exploratory and statistical visualization |



---

## 📌 Conclusion
The EDA reveals that:
- Sales are driven by a limited number of product categories
- Customers prefer digital payment methods
- Customer satisfaction is moderate and requires improvement
- Seasonal trends significantly influence transaction volume

These insights provide a strong foundation for:
- Strategic marketing planning
- Inventory optimization
- Customer experience improvement
- Advanced predictive or segmentation analysis in future work

---
## 💡 Business Recommendations
Based on the EDA findings, the following recommendations can be proposed:

- **Prioritize high-performing product categories**  
  Focus inventory management, promotions, and pricing strategies on top categories that contribute the majority of transactions.

- **Strengthen digital payment partnerships**  
  Optimize and promote dominant digital payment methods to improve transaction convenience and reduce checkout friction.

- **Improve customer satisfaction touchpoints**  
  Enhance customer service responsiveness, checkout experience, and after-sales support to increase satisfaction beyond the moderate level.

- **Leverage seasonal trends for campaign planning**  
  Align marketing campaigns and stock planning with peak periods such as March–April and August–September.

- **Develop targeted offers for middle to high income segments**  
  Apply tiered pricing, personalized promotions, and loyalty programs to maximize lifetime customer value.
---
## 🚀 Future Improvement
- Customer segmentation using clustering
- Predictive modeling for purchase behavior
- Churn and loyalty analysis
- Integration with real-time dashboards

---
