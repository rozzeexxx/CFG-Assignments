/* Updated scenario: I need a database which manages user's transactions and balance history.
 * It will also allow them to set monthly spending limits and easily compare the total spent per category per month against their ideal spend.
*/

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
CREATE TABLE transactions(
transaction_id INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
customer_id INT NOT NULL,
merchant_name VARCHAR(50) NOT NULL,
merchant_category VARCHAR(50) NOT NULL,
transaction_time DATETIME DEFAULT (NOW()),
transaction_amount DECIMAL(10,2) NOT NULL,
FOREIGN KEY (customer_id) REFERENCES customer_details(customer_id)
)

-- payments!
INSERT INTO transactions (customer_id, merchant_name, merchant_category, transaction_time, transaction_amount) VALUES
(1, 'KFC', 'Eating Out', '2026-03-15 09:00', 59.50),
(1, 'Jollibee', 'Eating Out', '2026-03-16 16:00', 35.00),
(2, 'TfL', 'Transport', '2026-08-15 23:59', 20.00),
(3, 'Flannels', 'Shopping', '2026-03-05 17:45', 17650.00),
(4, 'Lucky Cat', 'Eating Out', '2026-06-30 12:30', 1575.50);

-- SELECT * FROM transactions;

-- Angelina and Margot decide to do some spending together
INSERT INTO transactions(customer_id, merchant_name, merchant_category, transaction_amount) VALUES
(7, 'Popeyes', 'Eating Out', 54.90),
(8, 'Popeyes', 'Eating Out', 54.90);

-- dessert
INSERT INTO transactions(customer_id, merchant_name, merchant_category, transaction_amount) VALUES
(7, 'Sprinkles', 'Eating Out', 27.80),
(8, 'Sprinkles', 'Eating Out', 27.80);

-- need my spending limits table
CREATE TABLE spending_limits(
limit_id INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
spending_limit DECIMAL(10,2) NOT NULL,
duration VARCHAR(50) NOT NULL,
merchant_category VARCHAR(50) NULL,
customer_id INT NOT NULL,
FOREIGN KEY (customer_id) REFERENCES customer_details(customer_id)
)

-- populating spending limits
INSERT INTO spending_limits (customer_id, merchant_category, spending_limit, duration) VALUES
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

-- Below, I want to do similar but with the rollup function

-- Harry spent some in the shopping category, used to make sure rollup was working below.
INSERT INTO transactions (customer_id, merchant_category, transaction_amount, merchant_name) VALUES
(1, 'Shopping', 49.99, 'Pretty Little Thing');

-- shows total spent in each category and a total value spent overall.
SELECT merchant_category, SUM(transaction_amount) AS 'Total spent' FROM transactions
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

-- Now it's more efficient to find this out for other customers, enter the customer_id as parameter.
-- This is the procedure to find out the total spent overall grouped by category
CALL total_spent_category(1);

-- Functions for dates adapted from MySQL manual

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
GROUP BY DATE_FORMAT(transaction_time, '%M %Y'), merchant_category;

-- UPDATE -This procedure gives the total spent for a customer per category in a month, input customer_id as the parameter
-- I've edited this to make sure the data's ordered by category in ascending order.
CALL total_spent_category_monthly(1);

-- I want to join the tables of transactions and spending limit per customer so it's an easy comparison of what they've spent vs budgeted

-- The below shows the full tables combined, but I only want to display necessary information.
 
SELECT * FROM transactions INNER JOIN spending_limits
ON spending_limits.customer_id = transactions.customer_id;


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
-- This is because of the inner join, some customers do not have spending limits so a left join is better here.

-- experimented with the left join and using clause adapted from MySQL manual and it shows null as it should do because it shows everything from transactions even if it doesn't match a spending limit.
-- I had to add merchant_category to the using clause so that it matches the spending limit to both the customer_id and merchant_category otherwise it just shows £94.50 for all.
SELECT * FROM transactions LEFT JOIN spending_limits USING (merchant_category, customer_id)
WHERE customer_id = 1
ORDER BY transaction_time DESC;

/* I need to get it to show me the monthly payments not just all of them! I'm putting this in a procedure so i can pass arguments.
SELECT * FROM transactions LEFT JOIN spending_limits USING (merchant_category, customer_id)
WHERE customer_id = id AND WHERE transaction_time BETWEEN (chosen_month) AND LAST_DAY(chosen_month)
ORDER BY transaction_time DESC; */

-- UPDATE - This procedure did not pass my test below with the added payments to check for edge cases on payments at the end of the month and start of the next
-- I've left it in so you can see what it didn't include, but compare against this procedure all_monthly_spent_against_limit
-- You can see how I got to this next procedure below
CALL monthly_spend_vs_limits(1, '2026-03-01');

-- experimenting with period_add
SELECT * FROM transactions LEFT JOIN spending_limits USING (merchant_category, customer_id)
WHERE customer_id = 1 AND EXTRACT(YEAR_MONTH FROM transaction_time) BETWEEN 202603 AND PERIOD_ADD(202603,1)
ORDER BY transaction_time DESC;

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
SELECT merchant_category, merchant_name,transaction_time, transaction_amount, spending_limit, duration
FROM transactions LEFT JOIN spending_limits USING (merchant_category, customer_id)
WHERE customer_id = 1 AND transaction_time >= '2026-03-01' AND transaction_time < DATE_ADD('2026-03-01', INTERVAL 1 MONTH)
ORDER BY transaction_time DESC;

-- Procedure for the above showing all the payments in a month against the limit
-- Please input customer id and date in format YYYYMMDD as parameters
CALL all_monthly_spent_against_limit(1, 20260301);

-- I would finally like to group them by merchant_category and display the total_amount per month against the spending limit.
SELECT tra.merchant_category, sum(transaction_amount), spending_limit
FROM transactions AS tra LEFT JOIN spending_limits AS spelim USING (merchant_category, customer_id)
WHERE customer_id = 1 AND transaction_time >= '2026-03-01' AND transaction_time < DATE_ADD('2026-03-01', INTERVAL 1 MONTH)
GROUP BY tra.merchant_category, spelim.spending_limit;

-- Here is the procedure for the above, you need to input the parameters customer_id and the chosen date in the format YYYYMMDD
-- Added ORDER BY to make sure it's the highest amount first
CALL monthlyspent_vs_spendlimit(1, '20260301');

-- Showing the average spent per category for Harry
SELECT merchant_category, AVG(transaction_amount) AS average_spent
FROM transactions
WHERE customer_id = 1
GROUP BY merchant_category;

-- The above is in a procedure with ordering by amount descending, input the customer's id as a parameter
CALL avg_spent(1);

-- Grabbed the data to validate the above worked as it should.
SELECT transaction_amount, merchant_category
FROM transactions
WHERE customer_id = 2
ORDER BY merchant_category ASC; 

-- I've decided to add ON DELETE SET NULL to the constraints so that when a customer leaves, anything personally identifying them are gone but their transaction history stays.
-- There doesn't seem to be a way to modify the foreign key constraint so dropping and readding them to include ON DELETE SET NULL.
ALTER TABLE spending_limits
DROP FOREIGN KEY spending_limits_ibfk_1;

ALTER TABLE transactions
DROP FOREIGN KEY transactions_ibfk_1;

-- Need to update customer_id in  other tables because their constraint is not null, which would not let on delete set null work

ALTER TABLE transactions
MODIFY COLUMN customer_id INT NULL;

ALTER TABLE spending_limits
MODIFY COLUMN customer_id INT NULL;

ALTER TABLE spending_limits
ADD FOREIGN KEY (customer_id) REFERENCES customer_details(customer_id)
ON DELETE SET NULL;

ALTER TABLE transactions
ADD FOREIGN KEY (customer_id) REFERENCES customer_details(customer_id)
ON DELETE SET NULL;

-- Angelina decided she did not like this start up banking system and will be leaving.
SELECT first_name, customer_id
FROM customer_details;

DELETE FROM customer_details
WHERE customer_id = 7;

--checking 7 is removed from tables.
SELECT * FROM customer_details;
SELECT * FROM transactions;
SELECT * FROM spending_limits; 

-- Adding a CHECK constraint to make sure transaction_amount is always a valid payment £0.00 (for account checks) or above
-- Adapted from Brocode
ALTER TABLE transactions
ADD CONSTRAINT chk_valid_payment CHECK(transaction_amount >= 0);

-- checking the constraint works by attempting to insert a transaction amount below 0
INSERT INTO transactions(customer_id, merchant_name, merchant_category, transaction_amount) VALUES
(1, 'Spotify', 'Entertainment', -0.01);
-- constraint working


