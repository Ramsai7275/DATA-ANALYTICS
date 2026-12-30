### ==>**Databases**

#### Storage areas:

As part of our applications we required to store some data like customer's information or billing information, call information etc..,. to store this data we require Storage areas.

\-->There are two types of storage areas:

1. Temporary areas
2. Permanent areas
* Temporary storage areas:

These are the memory areas where data will be stored temporarily.

Eg: all PVM memory areas. Once PVM is shutdown all these data will be cleared automatically.

* Permanent storage areas:

It is also known as persistent storage areas. Here we can store data permanently.

Eg: Files systems, Data bases, Data warehouses etc ...,.



=============================================================================================



|**FILE MANAGEMENT SYSTEM (FMS)**|**DATABASE MANAGEMENT SYSTEM (DBMS)**|
|-|-|
|-> Data is stored in separate files.|->Data is stored and managed in databases.|
|-> High data redundancy may occur.|-> Data redundancy can be reduced using proper database design and normalization.|
|-> Data is comparatively difficult to manage and manipulate.|-> Data is easier to maintain and update using DBMS tools \& queries.|
|-> Security and access control are generally limited.|-> Provides authentication \& authorization roles and accessed control mechanisms.|
|-> Relationships between data stored in separate files not inheritably managed.|-> Supports relationships between table using keys such as primary key \& foreign key.|
|-> Backup \& Recovery are generally manual (or) difficult to manage.|-> Provides Backup recovery mechanism.|
|-> Suitable for simple application with limited data management system.|-> Suitable for small, medium, large applications depending on DBMS \& architecture.|



=============================================================================================

* What is Data, Field, Record and Database?

\->Data: Data is raw facts or figures without context.

&#x09;	Eg: 101, arjun, 5000 and etc..,.

\->Field: Smallest unit of data in a database (Column/Attribute).

&#x09;	Eg: Empid, Empname, Empsalary

\->Record: Collection of related fields (Raw/tuple)

&#x09;	Eg: (101,arjun,5000)

\->Database: Organized collection of related records stored together.

&#x09;	Eg: an employee database contain all employee records.



=============================================================================================



|**DBMS**|**RDMS**|
|-|-|
|-> It is a software that allows users to create, store, retrieve, update \& delete data.|-> It is a type of DBMS that stores the data in form of tables (Rows\& Columns).|
|-> It manages data but it doesn't necessarily organize data into related table.|-> Establishes relationship between tables using keys.|



**{DATA, DATABASE, DBMS ARE NOT SAME}**



=============================================================================================



### ==>Client - Server Architecture:

\--> CLIENT: The role of the client in client server architecture is to send request to the server and to get request response from the server.

\--> SERVER: The role of the server in client server architecture is to take request from the clients if the request is valid, then it will process the request and it will display some response to the client. If the request is not valid then it will raise an error.

=> PROTOCOL: It has a set of rules \& regulations. The role of thr protocol in client server architecture is to send request from client to server.



=============================================================================================

