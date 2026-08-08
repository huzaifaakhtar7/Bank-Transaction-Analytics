CREATE DATABASE IF NOT EXISTS bank_analytics;
USE bank_analytics;

SET FOREIGN_KEY_CHECKS=0;
DROP TABLE IF EXISTS transactions;
DROP TABLE IF EXISTS accounts;
DROP TABLE IF EXISTS customers;
SET FOREIGN_KEY_CHECKS=1;

CREATE TABLE customers (
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    email VARCHAR(100),
    phone VARCHAR(20),
    city VARCHAR(50),
    state VARCHAR(50),
    dob DATE,
    registration_date DATE,
    customer_type ENUM('Savings', 'Current', 'Premium') DEFAULT 'Savings'
);

CREATE TABLE accounts (
    account_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_id INT,
    account_number VARCHAR(20) UNIQUE,
    account_type ENUM('Savings', 'Current', 'Fixed Deposit', 'Salary') DEFAULT 'Savings',
    balance DECIMAL(15,2) DEFAULT 0,
    open_date DATE,
    status ENUM('Active', 'Dormant', 'Closed') DEFAULT 'Active',
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    INDEX idx_acc_cust (customer_id)
);

CREATE TABLE transactions (
    txn_id INT PRIMARY KEY AUTO_INCREMENT,
    account_id INT,
    txn_date DATETIME,
    txn_type ENUM('Deposit', 'Withdrawal', 'Transfer_In', 'Transfer_Out', 'Payment', 'Interest') NOT NULL,
    amount DECIMAL(12,2) NOT NULL,
    balance_after DECIMAL(15,2),
    category VARCHAR(50),
    description VARCHAR(200),
    channel ENUM('Branch', 'ATM', 'UPI', 'NetBanking', 'MobileApp', 'Card') DEFAULT 'UPI',
    FOREIGN KEY (account_id) REFERENCES accounts(account_id),
    INDEX idx_txn_date (txn_date),
    INDEX idx_txn_type (txn_type),
    INDEX idx_txn_cat (category)
);
