
# Module 3 – SQL Notes

## 1. Relational Algebra and SQL

- Selection (σ) filters rows.
- Projection (π) selects columns.
- Join (⋈) combines related tables.
- Grouping (γ) performs aggregation.

The dashboard query combines customer, orders,
order_line and product tables.

## 2. Query Plan Vocabulary

Important SQLite query plan terms:

- SCAN: SQLite scans a table or index.
- SEARCH: SQLite searches for matching rows.
- USING INDEX: An index is used for lookup.
- USING COVERING INDEX: The index contains all
  required data for the operation.
- USE TEMP B-TREE: SQLite uses a temporary
  structure for grouping, sorting or DISTINCT.

## 3. Indexing and Performance

The dashboard query baseline median was 185.32 ms.

Adding the date index did not improve this query.
The query planner continued to scan order_line.

The single-day lookup showed a different result:
the median decreased from 3.710 ms to 0.357 ms
after adding an index on orders(ordered_on).

This demonstrates that index usefulness depends
on the query and its execution plan.

## 4. SQL Security

String concatenation can make SQL queries
vulnerable to injection.

Parameterized queries using ? keep user input
separate from SQL instructions.

## 5. Questions and Further Exploration

- Why does SQLite sometimes choose a table scan
  instead of an available index?
- How do composite indexes affect query plans?
- How can window functions simplify analytical queries?
- How do query plans change with larger datasets?

## 6. Practical Evidence

The experiments were performed using SQLite
and Python 3.14.

See:
- task1_results.txt
- task2_results.txt
- task3_results.txt
- task4_relational_algebra.md
