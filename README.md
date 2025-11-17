# Apache Beam MLOps Lab - E-Commerce Transaction Processing

## Overview
This lab demonstrates Apache Beam's data processing capabilities using synthetic e-commerce transaction data. The pipeline performs data cleaning, validation, and multi-dimensional analytics.

## What This Lab Does
- **Generates** 5000 synthetic e-commerce transactions
- **Validates** data quality and handles missing/invalid values  
- **Calculates** customer segmentation metrics
- **Analyzes** product performance and revenue
- **Identifies** shopping patterns by time of day
- **Outputs** structured JSON files for further analysis

## Requirements
```bash
pip install apache-beam
```

## How to Run
```bash
# Single command execution
python apache_beam_lab.py
```

## Output Files
The pipeline generates the following files in the `output/` directory:
- `customer_metrics.json` - Customer purchase behavior
- `product_metrics.json` - Product sales performance
- `category_revenue.json` - Revenue breakdown by category
- `hourly_transactions.json` - Transaction patterns by hour
- `invalid_records.json` - Data quality issues log

## Pipeline Architecture
```
Raw Data (5000 transactions)
    ↓
Validation & Cleaning
    ↓
┌─────────────┬──────────────┬──────────────┬────────────┐
│  Customer   │   Product    │   Category   │   Hourly   │
│  Analytics  │  Analytics   │   Revenue    │  Patterns  │
└─────────────┴──────────────┴──────────────┴────────────┘
    ↓
Output JSON Files
```

## Key Apache Beam Concepts Demonstrated
1. **ParDo** - Parallel data transformations
2. **GroupByKey** - Grouping data by keys
3. **CombinePerKey** - Aggregations per key
4. **Multiple Outputs** - Routing valid/invalid data
5. **Windowing** - Time-based analysis (hourly)

## Sample Output
```
📊 Total Revenue: $523,421.50
📊 Total Transactions: 4,750
🏆 Top Customer: CUST0042 with $8,234.50 spent
⏰ Peak Shopping Hour: 14:00 (2 PM)
```

## Learning Outcomes
- Understanding Apache Beam's programming model
- Implementing data quality checks in pipelines
- Creating parallel processing branches
- Performing aggregations and analytics
- Handling real-world data processing scenarios