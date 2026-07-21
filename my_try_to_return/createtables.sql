create database my_store
use my_store

create table Product(
id INT IDENTITY(1,1) PRIMARY KEY,
name text not null,
price float not null,
stock_quantity int not null default 0
)

create table Sales(
id INT IDENTITY(1,1) PRIMARY KEY,
sale_date datetime,
total_price float not null
)

create table Sales_items(
id INT IDENTITY(1,1) PRIMARY KEY,
sale_id int,
product_id int,
quantity int not null,
)
