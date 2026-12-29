# Data Cleaning with pandas

A beginner Python project that cleans three messy CSV files (orders, students and weather) using pandas.

## Project files

| File | Description |
|---|---|
| `clean_data.py` | The cleaning script |
| `orders_messy.csv` | Raw order records |
| `students_messy.csv` | Raw student scores |
| `weather_messy.csv` | Raw weather readings |

Running the script creates `orders_clean.csv`, `students_clean.csv` and `weather_clean.csv`. The raw files are not changed.

## Requirements

- Python 3
- pandas 2.0 or later

## How to run

Keep the script and the three CSV files in the same folder, then run these commands from that folder:

```bash
pip install "pandas>=2.0"
python clean_data.py
```

## Cleaning steps

**All three files**
- Remove exact duplicate rows

**Orders**
- Standardise the text in `category` and `status`
- Convert the two date formats in `order_date` into dates
- Remove `$` from `total` and convert it to a number
- Fill missing `payment_method` with `Unknown`
- Keep only rows with a quantity from 1 to 20 (an assumed limit)

**Students**
- Standardise `name`
- Change `Y` and `N` in `tutoring` to `Yes` and `No`
- Empty `attendance_pct`, `math` and `science` values outside 0 to 100

**Weather**
- Standardise `city` and `condition`
- Convert the two date formats in `date` into dates
- Empty temperatures outside -50 to 55 °C
- Empty humidity values outside 0 to 100

## Results

| Dataset | Rows before | Rows after |
|---|---|---|
| Orders | 155 | 148 |
| Students | 125 | 120 |
| Weather | 185 | 180 |

## What I practised

- Reading and writing CSV files
- Removing duplicates
- Cleaning text and converting data types
- Filtering rows and handling invalid values

## Limitations and future improvements

- Most missing values are left empty
- Wrong values could be recalculated from related columns, such as `quantity` from `total`
- Charts could be added to summarise the cleaned data
