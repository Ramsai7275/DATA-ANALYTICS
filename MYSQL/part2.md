#### ==> SQL (Structured Query Language) Commands:

SQL commands are classified into five main categories based on their functionality.

* DDL (Data Definition Language):

&#x09;--> defines and modifies the structure of a databases objects (tables, schemas, indexes).

* DML (Data Manipulation Language):

&#x09;--> manages data stored within the database objects.

* DQL (Data Query Language):

&#x09;--> used to fetch/retrieve data from database.

* DCL (Data Control Language):

&#x09;--> manages permissions and access control on database objects.

* TCL (Transaction Control Language):

&#x09;--> manages transactions to maintain data integrity.



\------------------------------------------------------------------------------------------------------------------------------------

\------------------------------------------------------------------------------------------------------------------------------------

==> DDL consists of five components

1. CREATE: Create a new database objects such as tables, databases, views, indexes, triggers, stored procedures etc...,.
2. ALTER: Modifies the structure of an existing database object such as adding, deleting, or modifying columns in a table.
3. DROP: Permanently deletes an existing database objects (tables, databases, indexes, views).
4. TRUNCATE: removes all rows/records from a table quickly while keeping the structure of the table for future use.
5. RENAME: Renames an existing databases such as tables or columns without changing its structure/data.

*------------------------------------------------------------------------------------------------------------------------------------*

&#x09;					*{Hyphens(-) are not allowed, only underscore(\_) are allowed}*



**==> CREATE A DATABASE:**

Syntax: Create database database\_name;

&#x09;Eg: Create database DA10;

**==> CREATE A TABLE:**

Syntax: Create table table\_name(

&#x09;	Column name datatype size constraint,

&#x09;	Column name datatype size);

&#x09;Eg: Create table employees(

&#x09;	empid int,

&#x09;	empname varchar(30),

&#x09;	empsalary int);

&#x09;



**==> DROP A DATABASE:**

Syntax: Drop database database\_name;

&#x09;Eg: Drop database DA10;

**==> DROP A TABLE:**

Syntax: Drop table table\_name;

&#x09;Eg: Drop table employees;

**==> DROP A COLUMN FROM EXISTING TABLE:**

Syntax: Alter table table\_name drop column\_name;

&#x09;Eg: Alter table employees drop location;





**==> ALTER A TABLE:**

Syntax: Alter table employees modify column name datatype size;

&#x09;Eg: Alter table employees modify empid int;

**==> ADD A NEW COLUMN TO EXISTING TABLE:**

Syntax: Alter table table\_name add column name datatype size;

&#x09;Eg: Alter table employees add location tinytext;

**==> ADD A NEW COLUMN NAME WITH PFID OF TYPE INT TO THE EMPLOYEES TABLE AFTER ADDRESS COLUMN:**

Syntax: Alter table table\_name add column\_name datatype size after column;

&#x09;Eg: Alter table employees add PFID int after address;

**==> ADD A NEW COLUMN TO FIRST IN EXISTING TABLE:**

Syntax: Alter table table\_name add column\_name datatype size first;

&#x09;Eg: Alter table employees add company\_name varchar(50) first;





**==> RENAME A COLUMN IN A TABLE:**

Syntax: Alter table table\_name change existing column\_name new column\_name datatype size;

&#x09;Eg: Alter table employees change Fname First name varchar(30);



**==> CHANGE TABLE NAME:**

Syntax: Alter table existing table\_name rename to new table\_name;

&#x09;Eg: Alter table employees rename to DA\_employees;



\------------------------------------------------------------------------------------------------------------------------------------

\------------------------------------------------------------------------------------------------------------------------------------

==>DQL consists of only one component

1. SELECT: used to fetch data

\------------------------------------------------------------------------------------------------------------------------------------

**==> TO DISPLAY ALL COLUMNS:**

Syntax: Select\*from table\_name;

&#x09;Eg: Select\*from employees;

**==> TO DISPLAY A PARTICULAR COLUMN:**

Syntax: Select column\_name from table\_name;

&#x09;Eg: Select name from employees;

**==> TO DISPLAY WITH A PARTICULAR CONDITION:**

Syntax: Select\*from table\_name

&#x09;	where column\_name=value;

&#x09;Eg: Select\*from employees

&#x09;	where dept='IT';



\------------------------------------------------------------------------------------------------------------------------------------

\------------------------------------------------------------------------------------------------------------------------------------

==>DML consists of three components

1. INSERT: add particulars into the table
2. UPDATE: modifies the existing data inside a table
3. DELETE: removes existing records from the table

\-----------------------------------------------------------------------------------------------------------------------------------

**==> ADD DETAILS INTO A TABLE: (INSERT)**

Syntax: Insert into table\_name (column names) values (column values);

&#x09;Eg: Insert into employees (empid,empname,empsalary) values (101,'Ram',50000);

**==> MODIFY DETAILS OF A TABLE: (UPDATE)**

Syntax: Update table\_name Set column\_name=value where condition;

&#x09;Eg: Update employees Set salary=50000 where empid=101;

**==> REMOVE DETAILS FROM A TABLE: (DELETE)**

Syntax: Delete from table\_name where condition;

&#x09;Eg: Delete from employees where name='Ram';

============================================================================



|**DROP**|**DELETE**|**TRUNCATE**|
|-|-|-|
|-> It removes the table or object including table structure.|-> It removes the specific rows from a table.|-> It removes all rows from a table without disturbing the table structure.|
|-> table structure is removed|-> table structure is intact|-> table structure is intact|
|-> It is a slow process due to full removal|-> It is slower process(row-by-row)|-> It is faster process (bulk deletion)|
|-> Data roll back is not possible|-> Data roll back is possible|-> Data roll back is not possible|

===========================================================================

\------------------------------------------------------------------------------------------------------------------------------------

\------------------------------------------------------------------------------------------------------------------------------------

==>DCL commands are used to control access to data in database\_main to grant or revoke priviliges to users



&#x09;GRANT  --> gives specific privilege to an user on role

&#x09;REVOKE --> removes previous granted privilege



Privileges are : SELECT,ALTER,INSERT,UPDATE,DELETE,CREATE,DROP

=> First step is user creation ---

Syntax: Create user 'username' identified by 'password'

&#x09;Eg: Create user 'Ram' identified by 'Ram123'



=> Grant/Revoke:

* GRANT:

Syntax: Grant privilege on table\_name to 'username'

&#x09;Eg: Grant create on employees to 'Ram'

&#x09;	Grant alter on employees to 'Ram'

&#x09;	Grant delete on employees to 'Ram'

* REVOKE:

Syntax: Revoke privilege on table\_name from 'username'

&#x09;Eg: Revoke create on employees from 'Ram'

&#x09;	Revoke alter on employees from 'Ram'

&#x09;	Revoke delete on employees from 'Ram'

\----------------------------------------------------------------------------------------------------------------------------------

==>Constraints:



Constraints are rules applied to a table columns in MYSQL to ensure that only valid and accurate data is stored in the database.



{Constraints=Rules that control the data entered into a table.}



==>Why do we use constraints?

* To maintain data integrity
* To prevent invalid data entry
* To avoid duplicate records
* To ensures relationships between tables.



They are different type of constraints such as

1. not null: it doesn't allow null values but allows duplicates values
2. unique: it doesn't allow duplicate values but allows duplicate null values
3. primary key: not null+unique. It doesn't allow null values and duplicate values
4. composite key: using more than one primary key is called composite key
5. foreign key: A foreign key creates a relationship between two tables.It ensures that a value in the child table must already exist in the parent table.
6. check: The check constraint ensures that values satisfy a specified condition before insertion or update.
7. default: the default constraint automatically assigns a predefined value if no value is provided during insertion.

&#x20;{REFER part2.sql at workbench}

