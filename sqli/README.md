# SQL Injection (SQLi)

## Description
SQL Injection occurs when user input is unsafely included in SQL queries, allowing attackers to manipulate database logic.

---

## Example Scenario
A login form that directly concatenates user input into a SQL query.

---

## Impact
- Authentication bypass
- Data leakage
- Database manipulation

---

## Mitigation
- Prepared statements
- Parameterized queries
- Input validation
