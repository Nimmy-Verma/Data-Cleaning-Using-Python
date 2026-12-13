# Data Cleaning Using Python and Pandas

## 1. Project Description
This project demonstrates basic data exploration and data cleaning using Python and the Pandas library.

## 2. Dataset
The project uses a CSV dataset named `practice_structural_reference.csv`, containing 200 rows and 9 columns.

## 3. Tools and Technologies
- Python
- Pandas
- VS Code

## 4. Operations Performed
1. Imported the Pandas library.
2. Loaded the CSV dataset using `read_csv()`.
3. Displayed the first five rows using `head()`.
4. Checked the dataset shape using `shape`.
5. Inspected column names using `columns`.
6. Checked dataset information using `info()`.
7. Checked missing values using `isnull().sum()`.
8. Checked duplicate rows using `duplicated().sum()`.
9. Inspected data types using `dtypes`.
10. Generated statistical summaries using `describe()`.
11. Explored unique values using `unique()`.
12. Counted category values using `value_counts()`.
13. Renamed the `num_starts` column to `number_of_starts`.
14. Saved the resulting dataset using `to_csv()`.

## 5. Output
The resulting dataset is saved as `cleaned_dataset.csv`.

## 6. How to Run the Project
1. Install Python.
2. Install Pandas using:

   `python -m pip install pandas`

3. Run the Python file:

   `python clean.py`

## 7. Conclusion
This project demonstrates basic data exploration and cleaning operations using Python and Pandas.