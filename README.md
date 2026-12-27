# Online Delivery

Analyzes the availability of online delivery across 9,551 restaurants and compares average ratings for both **all listings** and **rated-only (`> 0`)** listings to expose unrated (`0.0`) bias.

## Key Findings

- **Online delivery share:** **25.66%** Yes (2,451) vs **74.34%** No (7,100).
- **Unrated (`0.0`) skew:** 28.90% of *No* restaurants are unrated vs only 3.92% of *Yes* restaurants.
- **Rating reversal:**
  - All restaurants (incl. `0.0`): Yes **3.25** vs No **2.47**.
  - Rated only (`> 0`): Yes **3.38** vs No **3.47**.

## Files

- `task4.py` — Analysis and visualization script.
- `Dataset.csv` — Restaurant dataset (9,551 rows × 21 columns).
- `online_delivery_analysis.csv` — Counts, unrated share, and all vs rated-only averages.
- `online_delivery_pie_chart.png` — Delivery availability pie chart.
- `online_delivery_rating_comparison.png` — Grouped bar chart comparing all vs rated-only ratings.

## Usage

```bash
pip install -r requirements.txt
python task4.py
```

![Online Delivery Distribution](online_delivery_pie_chart.png)
![Online Delivery Rating Comparison](online_delivery_rating_comparison.png)
