create database da10;
use da10;
-- 									CONSTRAINTS:
-- NOT NULL
Create table employees(emp_id int, emp_name varchar(50)not null);
insert into employees values(101,'Ram'); -- valid
insert into employees values(102,null); -- invalid because we use no null so that no element should be null
insert into employees values(103,'Ram'); -- valid and allows duplicate values

-- UNIQUE
Create table employees1(emp_id int unique, emp_name varchar(50));
insert into employees1 values(101,'Ram'); -- valid
insert into employees1 values(101,'lakshman'); -- invalid because we use unique so that no duplicates exist
insert into employees1 values(null,'sita');
insert into employees1 values(null,'gita'); -- valid and allows duplicate null values

-- PRIMARY KEY
Create table employees2(emp_id int primary key, emp_name varchar(50));
insert into employees2 values(101,'Ram'); -- valid
insert into employees2 values(102,'Ram'); -- valid
insert into employees2 values(102,'lakshman'); -- invalid because of duplicate values
insert into employees2 values(null,'ravi'); -- invalid because primary shouldn't be null

-- *** using of multiple primary keys are called composite key

-- FOREIGN KEY
-- *** for using foreign key there must be a relation between two tables(parent&child) and child table should be created only after creating the parent table.alter
Create table departments(dept_id int primary key, dept_name varchar(50));
create table employees3(emp_id int primary key, name varchar(50),dept_id int, foreign key(dept_id) references departments(dept_id));
insert into departments values(101,'IT'),(102,'FINANCE'),(103,'MARKETING');
insert into employees3 values(1,'Ram',101),(2,'Sai',102),(3,'Pream',103); -- valid
insert into employees3 values(1,'Ram',101),(2,'Sai',102),(3,'Pream',104); -- invalid because dept_id '104' is not presented in the table departments.

--  CHECK
create table employees4(emp_id int primary key, name varchar(50), salary int check (salary between 20000 and 30000));
insert into employees4 values(101,'Ram',25000); -- valid 
insert into employees4 values(102,'Sai',19000); -- invalid because it is below the limit
insert into employees4 values(103,'Pream',31000); -- invalid because it is above the limit

-- DEFAULT
create table employees5(emp_id int primary key, name varchar(50), salary int default 25000);
insert into employees5(emp_id,name) values(110,'Ram'); -- here at salary column it appear as 25000 by default 
insert into employees5 values(111,'Sai',19000); 
insert into employees5 values(112,'Pream',31000); 
select*from employees5;