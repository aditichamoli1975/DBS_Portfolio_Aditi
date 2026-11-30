
# Module 3 – Task 4: Relational Algebra

## Objective

Translate the SQL dashboard query from Task 1
into an extended relational algebra expression.

The query calculates:
- The number of distinct customers per city.
- The total revenue per city.
- Results ordered by revenue in descending order.

## Relational Algebra Expression

First, select orders placed in 2025:

\[
O_{2025} =
\sigma_{ordered\_on \geq '2025-01-01'
\land ordered\_on < '2026-01-01'}(orders)
\]

Join the relevant relations:

\[
R =
customer
\bowtie_{customer.customer\_id = orders.customer\_id}
O_{2025}
\]

\[
R_2 =
R
\bowtie_{orders.order\_id = order\_line.order\_id}
order\_line
\]

\[
R_3 =
R_2
\bowtie_{order\_line.product\_id = product.product\_id}
product
\]

Finally, group by city and calculate the aggregates:

\[
Result =
\gamma_{city;\
COUNT(DISTINCT\ customer\_id)\rightarrow customers;\
SUM(qty \times price)\rightarrow revenue}(R_3)
\]

Sort the result by revenue in descending order.

## SQL Comparison

The relational algebra expression corresponds to
the SQL query from Task 1.

- Selection (\(\sigma\)) filters orders by date.
- Join (\(\bowtie\)) combines the four tables.
- Grouping (\(\gamma\)) groups records by city.
- COUNT(DISTINCT) counts unique customers.
- SUM(qty × price) calculates total revenue.

## Verification

The SQL query was executed successfully.

Actual results:

| City | Customers | Revenue |
|---|---:|---:|
| Bielefeld | 500 | 11242176.0 |
| Gütersloh | 500 | 8422344.0 |
| Münster | 500 | 5493504.0 |
| Paderborn | 500 | 2815656.0 |

The relational algebra expression represents
the same filtering, joining and aggregation logic
as the SQL query.

## Conclusion

Relational algebra describes the logical operations
behind the SQL query. Translating SQL into relational
algebra helps understand how relations are filtered,
combined and aggregated.
