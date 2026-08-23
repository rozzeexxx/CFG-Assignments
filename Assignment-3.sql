/* I want a database which manages user's transactions and balance history.
If the balance drops below £0 it will not allow any more transactions out and will send a message warning the user to add more money before they go into arrears.
 It will also track the categories of payments like bills, food, shopping.
If the user spends above a certain threshold in a given time period, it will let decline the payment and let the user know.*/

-- database creation
CREATE DATABASE payment_tracker;

-- use database

USE payment_tracker;

-- create parent user table
CREATE TABLE customer_details(
customer_id INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
first_name VARCHAR(50) NOT NULL,
last_name VARCHAR(50) NOT NULL,
email_address VARCHAR(50) NOT NULL,
created_at DATE DEFAULT (CURDATE()),
is_active BOOL DEFAULT TRUE
);

-- insert my customers!
INSERT INTO customer_details (first_name, last_name, email_address, created_at) VALUES
('Harry',  'Potter', 'harry.potter@gmail.com', '2026-03-15'),
('Adam', 'Sandler', 'adam.sandler@gmail.com', '2026-07-22'),
('Tom', 'Cruise', 'tom.cruise@gmail.com', '2026-01-10'),
('Emma', 'Stone', 'emma.stone@gmail.com', '2026-03-05'),
('Jennifer', 'Lawrence', 'jennifer.lawrence@gmail.com', '2026-08-10'),
('Megan', 'Fox', 'megan.fox@gmail.com', '2026-02-27');

-- Megan has invited her two friends Angelina and Margot
INSERT INTO customer_details (first_name, last_name, email_address) VALUES
('Angelina', 'Jolie', 'angiethetombraider@gmail.com'),
('Margot', 'Robbie', 'notharleyquinn@gmail.com');

-- Viewing our newest customers at the top
SELECT * FROM customer_details
ORDER BY (created_at)DESC;

-- needing a table for transactions
create table transactions(
transaction_id INT not null primary key auto_increment,
customer_id INT not null,
merchant_name VARCHAR(50) not null,
merchant_category VARCHAR(50) not null,
transaction_time DATETIME DEFAULT (NOW()),
transaction_amount DECIMAL(10,2) not null,
foreign key (customer_id) references customer_details(customer_id)
)

-- payments!
INSERT INTO transactions (customer_id, merchant_name, merchant_category, transaction_time, transaction_amount) VALUES
(1, 'KFC', 'Eating Out', '2026-03-15 09:00', 59.50),
(1, 'Jollibee', 'Eating Out', '2026-03-16 16:00', 35.00),
(2, 'TfL', 'Transport', '2026-08-15 23:59', 20.00),
(3, 'Flannels', 'Shopping', '2026-03-05 17:45', 17650.00),
(4, 'Lucky Cat', 'Eating Out', '2026-06-30 12:30', 1575.50);

SELECT * FROM transactions;

-- Angelina and Margot decide to do some spending together
INSERT INTO transactions(customer_id, merchant_name, merchant_category, transaction_amount) VALUES
(7, 'Popeyes', 'Eating Out', 54.90),
(8, 'Popeyes', 'Eating Out', 54.90);

-- dessert
INSERT INTO transactions(customer_id, merchant_name, merchant_category, transaction_amount) VALUES
(7, 'Sprinkles', 'Eating Out', 27.80),
(8, 'Sprinkles', 'Eating Out', 27.80);

-- need my spending limits table
create table spending_limits(
limit_id INT not null primary key auto_increment,
spending_limit DECIMAL(10,2) not null,
duration VARCHAR(50) not null,
merchant_category VARCHAR(50) null,
customer_id INT not null,
foreign key (customer_id) references customer_details(customer_id)
)

-- populating spending limits
INSERT INTO spending_limits (customer_id, merchant_category, spending_limit, duration) values
(1, 'Eating Out', 94.50, 'monthly'),
(2, 'Transport', 30.00, 'monthly'),
(3, 'Shopping', 100.00, 'monthly'),
(4, 'Transport', 60.00, 'monthly'),
(5, 'Groceries', 100.00, 'monthly'),
(6, 'Entertainment', 50.00, 'monthly'),
(7, 'Eating Out', 200.00, 'monthly'),
(8, 'Eating Out', 30.00, 'monthly');

-- harry has a spending limit of £94.50 monthly with eating out
SELECT * FROM spending_limits
WHERE customer_id = 1

-- this is his transactions for that category
SELECT * FROM transactions
WHERE customer_id = 1 AND merchant_category = 'Eating Out'

-- need to show total spent for a particular customer in a particular category
SELECT customer_id, merchant_category, SUM(transaction_amount) AS 'Total spent' FROM transactions
WHERE customer_id = 1 AND merchant_category = 'Eating Out'

-- want to do similar but with the rollup function

-- Harry spent some in the shopping category, used to make sure rollup was working below.
INSERT INTO transactions (customer_id, merchant_category, transaction_amount, merchant_name) VALUES
(1, 'Shopping', 49.99, 'Pretty Little Thing');

-- shows total spent in each category and a total value spent overall.
SELECT merchant_category, sum(transaction_amount) AS 'Total spent' FROM transactions
WHERE customer_id = 1
GROUP BY merchant_category WITH ROLLUP;

/* I adapted from learning procedures on BroCode, but ran into an error where it only ran delimiter. I found this was because DBeaver doesn't support it like this
 * I created it directly in the procedures folder instead
DELIMITER //
CREATE PROCEDURE total_spent_category(IN id INT)
BEGIN
	SELECT merchant_category, sum(transaction_amount) AS 'Total spent' FROM transactions
	WHERE customer_id = id
	GROUP BY merchant_category WITH ROLLUP;
END //
DELIMITER ;*/

-- now it's more efficient to find this out for other customers.
CALL total_spent_category(8);

/* Functions for dates adapted from MySQL manual
 * 
-- I need to write a procedure that lets me choose the month of a customer's spending, the below is for each day but I want it for each month
SELECT merchant_category, SUM(transaction_amount) , DATE(transaction_time) FROM transactions
WHERE customer_id = 1
GROUP BY DATE(transaction_time), merchant_category;

-- This gives the year and month in a number combined, which I don't like
SELECT merchant_category, SUM(transaction_amount) AS 'Total spent' , EXTRACT(YEAR_MONTH FROM transaction_time) AS 'Month of year' FROM transactions
WHERE customer_id = 1
GROUP BY EXTRACT(YEAR_MONTH FROM transaction_time), merchant_category;

-- putting this in a procedure
SELECT merchant_category, SUM(transaction_amount) AS 'Total spent' , DATE_FORMAT(transaction_time, '%M %Y') AS 'Month of year' FROM transactions
WHERE customer_id = 1
GROUP BY DATE_FORMAT(transaction_time, '%M %Y'), merchant_category; */

CALL total_spent_category_monthly(3);

-- I want to join the tables of transactions and spending limit per customer so it's an easy comparison of what they've spent vs budgeted
/* Th below shows the full tables combined, but I only want to display necessary information.
 
SELECT * FROM transactions INNER JOIN spending_limits
ON spending_limits.customer_id = transactions.customer_id; */

SELECT transaction_id, transaction_time, merchant_name, a.merchant_category, transaction_amount, spending_limit
FROM transactions AS a INNER JOIN spending_limits AS b
ON b.customer_id = a.customer_id
WHERE a.customer_id = 1;

-- running the above it looks like he has a spending limit of £94.50 for Shopping when he shouldn't have any.
-- saving
COMMIT;

-- updated constraint to allow null values
ALTER TABLE spending_limits
MODIFY COLUMN spending_limit DECIMAL(10,2) NULL;

-- it's still showing £94.50 as the spending limit in this joined table, but not when I select all spending limits for cmr 1 so it's a problem with my join.

-- experimented with the left join and using clause adapted from MySQL manual and it shows null as it should do.
SELECT * FROM transactions LEFT JOIN spending_limits USING (merchant_category, customer_id)
WHERE customer_id = 1
ORDER BY transaction_time DESC;
/*
-- I need to get it to show me the monthly payments not just all of them! I'm putting this in a procedure so i can pass arguments.
SELECT * FROM transactions LEFT JOIN spending_limits USING (merchant_category, customer_id)
WHERE customer_id = id AND WHERE transaction_time BETWEEN (chosen_month) AND LAST_DAY(chosen_month)
ORDER BY transaction_time DESC;

CALL monthly_spend_vs_limits(1, '2026-03-01');

-- experimenting with period_add
SELECT * FROM transactions LEFT JOIN spending_limits USING (merchant_category, customer_id)
WHERE customer_id = 1 AND EXTRACT(YEAR_MONTH FROM transaction_time) BETWEEN 202603 AND PERIOD_ADD(202603,1)
ORDER BY transaction_time DESC;
*/
-- adding two payments to check edge cases for payments around the last day of month
INSERT INTO transactions (customer_id, merchant_category, merchant_name, transaction_amount, transaction_time) VALUES
(1, 'Transport', 'Bluestar bus', 4.50, '2026-03-31 23:59'),
(1, 'Eating out', 'Costa', 12.00, '2026-04-01 00:00'),
(1, 'Eating out', 'Greggs', 1.80, '2026-04-01 00:01');

-- the monthly_spend_vs_limits procedure doesn't include the bluestar bus payment on the 31st.
-- the period_add code includes payments from the next month.
-- I'm trying to avoid having to manually type out the full date range because I feel it's a bit tedious from a user perspective
/*
-- experimenting with date_add, this works but it includes the payment at midnight so technically this should fall into the next month. I tried to add date_sub but it didn't recognise it.
SELECT * FROM transactions LEFT JOIN spending_limits USING (merchant_category, customer_id)
WHERE customer_id = 1 AND transaction_time BETWEEN '2026-03-01' AND DATE_SUB(DATE_ADD('2026-03-01', INTERVAL 1 MONTH), INTERVAL -0.000001 MICROSECOND)
ORDER BY transaction_time DESC;
*/
-- realised I could have kept it simple and done the below using comparison operators!
SELECT * FROM transactions LEFT JOIN spending_limits USING (merchant_category, customer_id)
WHERE customer_id = 1 AND transaction_time >= '2026-03-01' AND transaction_time < DATE_ADD('2026-03-01', INTERVAL 1 MONTH)
ORDER BY transaction_time DESC;

-- I would finally like to group them by merchant_category and display the total_amount per month against the spending limit.
SELECT tra.merchant_category, sum(transaction_amount), spending_limit
FROM transactions AS tra LEFT JOIN spending_limits AS spelim USING (merchant_category, customer_id)
WHERE customer_id = 1 AND transaction_time >= '2026-03-01' AND transaction_time < DATE_ADD('2026-03-01', INTERVAL 1 MONTH)
GROUP BY tra.merchant_category, spelim.spending_limit;

/* Next I want to put the above in a function so I can easily get any month's spent for each customer vs spending_limit per category
 * I also need to delete some data so Angelina will soon be closing her account and she doesn't want us to keep her data.
 * I will add the ON DELETE CASCADE constraints to the customer_id column for all tables.
 * 
 * Double check I've met all requirements for assignment, I believe I will at least need to perform another aggregate function asides from SUM
 */


