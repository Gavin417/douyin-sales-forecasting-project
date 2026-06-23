# Data Quality Report

## Overview

This report summarizes the data quality checks performed on the 2025 Douyin sales dataset before model training.

The goal of this process was to ensure data consistency, identify abnormal records, and improve overall data reliability.

---

## 1. Total Rows

Total raw rows loaded into the database:

```text
(Insert actual total rows here)
```

---

## 2. Total Orders

Unique main orders:

```text
(Insert total unique main_order_id here)
```

Unique sub orders:

```text
(Insert total unique sub_order_id here)
```

---

## 3. Total SKUs

Unique SKU count:

```text
(Insert unique sku count here)
```

---

## 4. Missing Values Check

Checked:

- quantity
- product_amount
- payable_amount
- total_discount
- service_fee
- sku_id
- product_id
- merchant_sku_code
- completed_at

### Findings

- Some rows contained missing monetary values.
- Missing monetary values were filled with 0 where appropriate.
- Some rows contained missing or invalid completed_at values.

---

## 5. Duplicate Check

Checked:

- main_order_id
- sub_order_id

### Findings

Duplicate rows were identified and reviewed.

Duplicate handling:

- Exact duplicate rows were removed.
- Order-level uniqueness was preserved.

---

## 6. Invalid Date Check

Checked:

- completed_at format
- missing dates
- invalid timestamps

### Findings

Some records contained missing or invalid timestamps.

These rows caused NULL sales_date values in the aggregated table.

---

## 7. Abnormal Quantity Check

Checked for:

- quantity <= 0

### Findings

Some abnormal quantity rows were detected.

Cleaning action:

- Removed or reviewed zero/negative quantity rows.

---

## 8. Abnormal Amount Check

Checked:

```text
payable_amount + total_discount ≈ product_amount
```

### Findings

Some rows showed inconsistencies due to platform adjustments or pricing corrections.

These rows were reviewed manually.

---

## 9. Abnormal Discount Rate Check

Checked:

```text
discount_rate = total_discount / product_amount
```

### Findings

Some SKUs had unusually high discount rates.

These products were flagged for further business analysis.

---

## 10. Abnormal Service Fee Ratio Check

Checked:

```text
service_fee_ratio = service_fee / payable_amount
```

### Findings

Service fee ratios were relatively stable across most SKUs.

No major abnormal patterns were found.

---

## Final Cleaning Decisions

### Actions Taken

- Renamed all Chinese columns into clean English names.
- Converted completed_at into datetime format.
- Removed duplicate rows.
- Filled missing monetary values with 0.
- Aggregated order-level data into daily SKU-level data.
- Created the main modeling table: `douyin_daily_sku_sales`.

---

## Final Result

The cleaned dataset was considered suitable for:

- exploratory data analysis
- feature engineering
- machine learning model training
- business insight generation
