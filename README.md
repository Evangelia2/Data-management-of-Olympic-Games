# Data Management of Olympic Games

This repository contains datasets and SQL scripts related to the structure, population, and querying of an Olympic Games database.  
It is designed as a data management project, focusing on database creation, data insertion, and automated query generation.

---

## Repository Contents

### **datasets**
This folder contains the raw data files used to populate the Olympic Games database.

---

### **create.sql**
SQL script that creates all necessary database tables.  
It defines the schema for storing Olympic Games data, such as:
- events  
- athletes (if applicable)
- relationships between events and competitions

---

### **insert.sql**
SQL script containing INSERT statements to populate the database with records.  
It loads data from `events.txt` and inserts it into the corresponding tables defined in `create.sql`.

---

### **drop.sql**
SQL script used to drop all tables from the database when re-initialization or cleanup is needed.

---

### **querygenerator.py**
A Python script designed to generate SQL queries automatically.  


---

This project demonstrates key concepts in data management:

- Designing a relational database schema  
- Populating tables using SQL scripts  
- Using external datasets (e.g., events.txt)  
- Automating SQL query generation with Python  
- Managing and resetting database objects  

