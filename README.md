# Karnataka Agriculture Data: What Can We Trust, and What Does It Show?

## Question
What does this dataset say about crops, locations and irrigation, and how reliable is it?

## Data source
Agriculture dataset Karnataka (contributor: rajesh naik), Mendeley Data, DOI 10.17632/nfj84km5fz.1.
3,158 rows and 12 columns, covering 2004 to 2019.

## Tools
Python (pandas, matplotlib, SQLAlchemy), MySQL, VS Code, GitHub.

## Steps
1. `01_load.py` cleans the CSV and loads it into the MySQL table `farm`.
2. `02_queries.sql` explores crops, locations, coconut and cotton area, and lists suspicious values.
3. `03_charts.py` creates the charts.

## How to run
1. In MySQL: `CREATE DATABASE agri_db;`
2. `pip install pandas matplotlib sqlalchemy pymysql cryptography`
3. Put `data_season.csv` in the `data` folder.
4. `python 01_load.py`, then `python 03_charts.py`

## Data problems
- 767 temperature values are between 128 and 222 °C. They were blanked.
- 58 soil type values are missing (marked "Unknown").
- Some soil names were duplicated by trailing spaces.
- Yield divided by area ranges from almost 0 to over 170,000, and the units are not confirmed.

## Findings
- Coconut is the most recorded crop: 1,458 of 3,158 rows.
- Hassan has the most records (798), followed by Gulbarga (504) and Mangalore (342).
- Recorded coconut area is highest in 2004, which also has far more rows (914) than any other year.
- Average rainfall in the records is highest for Bangalore (about 3,495 mm), but Bangalore has only 16 rows.
- For coconut, median yield per area is highest with drip (3.92), then basin (2.10), then spray (0.47).
- Cotton has only 21 rows (2004 to 2017). Its recorded area is highest in Mysuru (60,385), then Chikmangaluru (56,904), Gulbarga (1,203) and Hassan (76).

![Records per crop](charts/records_per_crop.png)
![Yield by irrigation](charts/yield_by_irrigation.png)
![Coconut area by year](charts/coconut_area_by_year.png)
![Rainfall by location](charts/rainfall_by_location.png)

## Limitations
- Coverage is uneven across crops, locations and years.
- Irrigation differences are patterns, not proof that one method causes higher yield.
- Unreliable yield values may affect the results.
