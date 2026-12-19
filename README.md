<div align="center">

# 🐍 Python Programming Practical

### Unit-wise practical programs · 3rd Semester

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Used-013243?logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Used-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Charts-11557c)
![Programs](https://img.shields.io/badge/Programs-10-success)
![Semester](https://img.shields.io/badge/Semester-3rd-orange)

</div>

---

## 👤 Student Details

| | |
|---|---|
| **Name** | Yash Kumar Kohle |
| **ERP ID / Roll Number** | RU-25-11627 |
| **Semester** | 3rd Semester |
| **Subject** | Python Programming (Practical) |

---

## 📖 About This Repository

This repository contains my solved practical programs for the **Python Programming** course.
The syllabus has 5 units, and from each unit I attempted **2 out of 3** programs, so there are
**10 programs in total**. Each program is a complete, working console application that
covers the concepts of its unit: from basic loops and strings to OOP, file handling, NumPy,
Pandas and Matplotlib.

All programs are commented, tested, and run without errors. Output files (`.txt`, `.csv`,
`.json`, `.xml`, `.html`, `.png`) are included in the matching unit folder.

---

## ✅ Questions Attempted

| Unit | Topic | Q No. | Program | File |
|:---:|---|:---:|---|---|
| **1** | Python Fundamentals, Strings & Tuples | 1.1 | Menu-Driven Number Theory & Pattern Suite | [`q1_1_number_suite.py`](Unit_1/q1_1_number_suite.py) |
| | | 1.3 | Immutable Student Gradebook Analytics | [`q1_3_gradebook_tuples.py`](Unit_1/q1_3_gradebook_tuples.py) |
| **2** | Collections, Modules & Functions | 2.1 | Modular Retail Inventory & Billing System | [`q2_1_billing_main.py`](Unit_2/q2_1_billing_main.py), [`billing_utils.py`](Unit_2/billing_utils.py) |
| | | 2.3 | Fault-Tolerant Scientific Calculator & Logger | [`q2_3_scientific_calculator.py`](Unit_2/q2_3_scientific_calculator.py) |
| **3** | Object-Oriented Programming | 3.1 | Multi-Account Banking Application | [`q3_1_banking.py`](Unit_3/q3_1_banking.py) |
| | | 3.2 | University Employee & Payroll System | [`q3_2_payroll.py`](Unit_3/q3_2_payroll.py) |
| **4** | File Handling & NumPy Intro | 4.1 | Multi-File Log Analyzer & Report Generator | [`q4_1_log_analyzer.py`](Unit_4/q4_1_log_analyzer.py) |
| | | 4.2 | Structured Data ETL Pipeline (CSV → JSON, XML, HTML) | [`q4_2_csv_json_xml_html.py`](Unit_4/q4_2_csv_json_xml_html.py) |
| **5** | Pandas & Matplotlib | 5.1 | End-to-End Sales Data Cleaning & Aggregation | [`q5_1_sales_cleaning.py`](Unit_5/q5_1_sales_cleaning.py) |
| | | 5.2 | Multi-Chart Student Performance Report | [`q5_2_student_charts.py`](Unit_5/q5_2_student_charts.py) |

---

## 🔍 Program Descriptions

### 📘 Unit 1: Python Fundamentals, Strings & Tuples
- **1.1 Number Suite:** A menu-driven program with prime factors and prime check, Armstrong and
  palindrome check, GCD/LCM, and a numeric pyramid pattern. Uses type casting, input validation,
  `while`/`for` loops, and `continue`, `pass` and `break`.
- **1.3 Gradebook:** Stores student records as a nested tuple of tuples, then uses tuple unpacking
  to calculate totals, percentages and grades. Shows the topper, lowest scorer, subject-wise
  averages and a ranked list.

### 📗 Unit 2: Collections, Modules & Functions
- **2.1 Billing System:** Split into a custom module (`billing_utils.py`) and a driver script.
  Uses nested dictionaries for inventory, a list for the cart, and sets for category tracking.
  Applies tiered discounts and 18% GST, and prints a timestamped invoice.
- **2.3 Scientific Calculator:** Arithmetic, power, square root, log and trigonometry using the
  `math` module. Has full `try-except-else-finally` handling, including a custom
  `NegativeSqrtError`, plus a calculation history and audit log.

### 📙 Unit 3: Object-Oriented Programming
- **3.1 Banking App:** A `BankAccount` class with a private balance, protected account number,
  class variables, `@classmethod` and `@staticmethod`. Supports deposit, withdraw (with overdraft
  protection), transfer, interest and statements through a CLI menu.
- **3.2 Payroll System:** A base `Employee` class with `FullTimeEmployee`, `PartTimeEmployee` and
  `Intern` subclasses. Shows inheritance, method overriding and polymorphism in a monthly payroll report.

### 📕 Unit 4: File Handling
- **4.1 Log Analyzer:** Generates `server.log`, then reads it using the `r`, `w` and `a` file
  modes and context managers. Counts lines, words, characters and severity levels, finds the
  top 5 words, and writes `report.txt` and `audit.txt`.
- **4.2 ETL Pipeline:** Reads a CSV file with the `csv` module, computes statistics, filters
  records by a score threshold, and exports the result as **JSON, XML and a styled HTML table**.

### 📓 Unit 5: Pandas & Matplotlib
- **5.1 Sales Cleaning:** Builds a DataFrame with missing values and duplicate rows, removes
  duplicates, fills NaN with median/mode, calculates `Total_Sales`, filters using `loc`/`iloc`,
  and prints `groupby` summaries and `describe()`.
- **5.2 Student Charts:** Creates three high-DPI charts (bar, pie with exploded slice, and
  histogram) from a 24-student DataFrame.

---

## 📊 Sample Output (Unit 5, Q5.2)

<p align="center">
  <img src="Unit_5/bar_chart.png" width="45%" />
  <img src="Unit_5/pie_chart.png" width="35%" />
</p>
<p align="center">
  <img src="Unit_5/histogram.png" width="45%" />
</p>

---

## 🗂️ Repository Structure

```
Python-Practical-YashKumarKohle-RU-25-11627/
├── README.md
├── Unit_1/   → q1_1_number_suite.py, q1_3_gradebook_tuples.py
├── Unit_2/   → q2_1_billing_main.py, billing_utils.py, q2_3_scientific_calculator.py
├── Unit_3/   → q3_1_banking.py, q3_2_payroll.py
├── Unit_4/   → q4_1_log_analyzer.py, q4_2_csv_json_xml_html.py
│               + server.log, report.txt, audit.txt, students.csv,
│                 output.json, output.xml, report.html
└── Unit_5/   → q5_1_sales_cleaning.py, q5_2_student_charts.py
                + cleaned_sales.csv, bar_chart.png, pie_chart.png, histogram.png
```

---

## 🚀 How to Run

**1. Clone the repository**
```bash
git clone https://github.com/<your-username>/Python-Practical-YashKumarKohle-RU-25-11627.git
cd Python-Practical-YashKumarKohle-RU-25-11627
```

**2. Install the required libraries** (needed for Units 4 and 5 only)
```bash
pip install numpy pandas matplotlib
```

**3. Run any program from inside its unit folder**
```bash
cd Unit_1
python q1_1_number_suite.py
```

> 💡 For Unit 2, Q2.1, run `q2_1_billing_main.py` from the same folder as `billing_utils.py`.

---

## 🧠 Concepts Covered

`Data Types` · `Type Casting` · `Loops` · `Strings` · `Tuples` · `Lists` · `Sets` · `Dictionaries` ·
`Modules` · `Functions` · `Exception Handling` · `Classes & Objects` · `Encapsulation` ·
`Inheritance` · `Polymorphism` · `File Handling` · `CSV / JSON / XML` · `NumPy` · `Pandas` ·
`Matplotlib`

---

<div align="center">

Made with ❤️ by **Yash Kumar Kohle** · ERP ID: **RU-25-11627**

</div>
