# Spending tracker

## Description
This project is written in MySQL and it's a 'bank's' database of customers, transactions, and the customers' monthly spending limits. I've joined the transaction and spending limits table for a clear comparison of the total spent per month vs the spending limit per category. The customer can also view their average spent per category for an idea of what their usual spend is.

I've  demonstrated what happens when a customer leaves the bank, the customer is deleted but the transactions remain, their id is replaced with NULL.

### Procedures
This procedure shows the total spent for a customer overall grouped by category. Input customer id as parameter

`CALL total_spent_category(1);`

This procedere shows the total spent for a customer monthly grouped by category. Input customer id as parameter

`CALL total_spent_category_monthly(1);`

This procedure shows all the transactions spent for a customer in a month against their limit, parameters are customer's id and date in the format below.

`CALL all_monthly_spent_against_limit(1, YYYYMMDD);`

This procedure shows the total monthly spent grouped by category against each spending limit. Parameter's same as above.

`CALL monthlyspent_vs_spendlimit(1, '20260301');`

This procedure shows the average amount spent grouped by category, enter the customer_id as the parameter.

`CALL avg_spent(1);`

### Error I came across.
When I tried to run the query for creating a procedure with the delimiters in my DBeaver did not accept this, but I have left those in for marking in case your application needs them. I created them manually by clicking create procedure and entered my query there. I have found that my Dbeaver runs them just without the DELIMITER setting query.