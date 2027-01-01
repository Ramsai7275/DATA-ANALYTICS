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

&#x20;{REFER part3.sql at workbench}



