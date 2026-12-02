# Module 3 — Task 4: Relational Algebra for the City Revenue Query

## Query goal

The dashboard groups 2025 order activity by customer city. For each city it returns the number of distinct customers and the sum of quantity multiplied by product price. The output is sorted from highest to lowest revenue.

## Define the filtered order relation

First retain orders whose dates fall in the half-open 2025 interval:

[
O_{25} =
sigma_{	ext{ordered_on} geq '2025-01-01'
land 	ext{ordered_on} < '2026-01-01'}(	ext{orders})
]

The half-open interval includes every date in 2025 without needing a special final-day timestamp.

## Join the relations needed for the calculation

[
J_1 =
	ext{customer}
owtie_{	ext{customer.customer_id}=	ext{orders.customer_id}}
O_{25}
]

[
J_2 =
J_1
owtie_{	ext{orders.order_id}=	ext{order_line.order_id}}
	ext{order_line}
]

[
J_3 =
J_2
owtie_{	ext{order_line.product_id}=	ext{product.product_id}}
	ext{product}
]

The join path supplies the city and customer identifier, the quantity on each order line, and the price of the referenced product.

## Group and aggregate

Using extended relational algebra with grouping:

[
G =
gamma_{	ext{city};
 operatorname{COUNT}(operatorname{DISTINCT} 	ext{customer_id}) ightarrow 	ext{customers};
 operatorname{SUM}(	ext{qty}	imes	ext{price}) ightarrow 	ext{revenue}}
(J_3)
]

Finally, order the grouped rows by revenue descending:

[
operatorname{sort}_{	ext{revenue DESC}}(G)
]

The DISTINCT inside COUNT matters because one customer can place several orders and contribute many order-line rows. Without DISTINCT, the customer count would count joined rows rather than unique customers.

## Correspondence with SQL

| Relational operation | SQL construct |
|---|---|
| Date selection | WHERE |
| Combining customer, order, line and product facts | JOIN ... ON |
| Grouping by city | GROUP BY city |
| Unique customer count | COUNT(DISTINCT customer_id) |
| Revenue aggregation | SUM(qty * price) |
| Revenue ordering | ORDER BY revenue DESC |

## Verification

Run the SQL from [task1_dashboard.sql](task1_dashboard.sql) against the generated course fixture and compare the grouped result with [task1_results.txt](task1_results.txt). The saved values are reference output until checked locally. This algebra expression describes the query's logical operations; it does not prescribe SQLite's physical join order or index choices.

## Course source

The query objective and dataset are specified in the [official HSBI Databases Module 3 instructions](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/03-llm-assisted-sql-and-query-profiling.md).
