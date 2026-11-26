
# Log Analyzer using Python and SQL

A simple Python and SQLite project that generates random server logs, stores them in a database, and analyzes the data using SQL queries.

I built this project to practise connecting Python with a database and understand how SQL can be used to analyze real-world data.

## Project Overview

The project follows a simple pipeline:

```text
db_setup.py
     |
     v
generator.py
     |
     v
  logs.db
     |
     v
analyzer.py
     |
     v
 report.txt
```

1. **Database Setup:** Creates an SQLite database and a `logs` table.
2. **Log Generator:** Generates 50 random log entries and inserts them into the database.
3. **Log Analyzer:** Uses SQL queries to analyze the stored logs.
4. **Report Generator:** Displays the analysis results in a readable text report.

## Project Structure

```text
log-analyzer/
│
├── db_setup.py      # Creates the database and logs table
├── generator.py     # Generates and inserts random logs
├── analyzer.py      # Runs SQL queries and analyzes logs
├── logs.db          # SQLite database
├── report.txt       # Generated analysis report
└── README.md        # Project documentation
```

## Technologies Used

- Python 3.7+
- SQLite
- SQL
- Python `sqlite3` module

No external Python libraries are required.

## Database Structure

The project uses a table named `logs` with the following columns:

| Column | Description |
|---|---|
| `id` | Unique ID for each log entry |
| `ip` | IP address of the request |
| `status` | Request status (SUCCESS or FAILED) |
| `ts` | Date and time of the log |

### SQL Table

```sql
CREATE TABLE logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ip TEXT NOT NULL,
    status TEXT NOT NULL,
    ts TEXT NOT NULL
);
```

## How to Run the Project

Make sure Python is installed on your system.

**Step 1: Clone the repository**

```bash
git clone <your-repository-url>
```

**Step 2: Open the project folder**

```bash
cd log-analyzer
```

**Step 3: Create the database**

```bash
python db_setup.py
```

**Step 4: Generate random logs**

```bash
python generator.py
```

**Step 5: Analyze the logs**

```bash
python analyzer.py
```

After running the analyzer, check `report.txt` for the generated report.

## SQL Concepts I Practised

While building this project, I practised the following SQL concepts:

| SQL Concept | Purpose |
|---|---|
| `CREATE TABLE` | Creating the database table |
| `INSERT INTO` | Adding log records |
| `COUNT()` | Counting total log entries |
| `COUNT(DISTINCT)` | Finding unique IP addresses |
| `WHERE` | Filtering specific records |
| `GROUP BY` | Grouping logs by IP address |
| `ORDER BY` | Sorting results |
| `SUM()` | Calculating totals |
| `CASE WHEN` | Counting records based on conditions |
| `ROUND()` | Formatting calculated values |

### Example SQL Queries

**1. Count total logs**

```sql
SELECT COUNT(*)
FROM logs;
```

**2. Count unique IP addresses**

```sql
SELECT COUNT(DISTINCT ip)
FROM logs;
```

**3. Find failed requests**

```sql
SELECT COUNT(*)
FROM logs
WHERE status = 'FAILED';
```

**4. Count failed requests for each IP**

```sql
SELECT ip, COUNT(*) AS failures
FROM logs
WHERE status = 'FAILED'
GROUP BY ip;
```

**5. Display IP addresses with the most failures**

```sql
SELECT ip, COUNT(*) AS failures
FROM logs
WHERE status = 'FAILED'
GROUP BY ip
ORDER BY failures DESC;
```

## Key Things I Learned

Through this project, I got practical experience with:

- Creating and managing an SQLite database using Python.
- Connecting Python code with SQL databases.
- Creating tables and inserting records.
- Generating and storing random data.
- Writing SQL queries to filter and group data.
- Using aggregate functions to analyze records.
- Calculating failure counts and failure rates.
- Generating a readable report from database results.
- Using parameterized SQL queries instead of directly inserting values into SQL strings.

## Important Notes

- The project uses SQLite, which comes built into Python.
- Running `generator.py` again clears the existing log records and inserts a fresh set of 50 random logs.
- SQL queries use parameterized values where applicable to make database operations safer.
- The database file is created automatically when the setup script runs.

## Future Improvements

Some features I would like to add in the future:

- Analyze logs by hour using SQL `strftime()`.
- Export analysis results to CSV.
- Add command-line arguments for custom analysis.
- Improve database performance using indexes.
- Build a simple dashboard using Flask and Chart.js.
- Explore migrating the project from SQLite to PostgreSQL.

## What This Project Demonstrates

This project demonstrates my understanding of Python fundamentals, database integration, SQL queries, data aggregation, and basic data analysis.

It is a small practical project that helped me understand how Python and SQL work together to process and analyze data.
