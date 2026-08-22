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

-- Next things I want to add, spending limit table.
-- And I want to join the tables of transactions and spending limit per customer so it's an easy comparison



