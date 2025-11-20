CREATE TABLE employee3(
     employee_id INT PRIMARY KEY,
	 name VARCHAR(100) NOT NULL,
	 position VARCHAR(50),
	 departement VARCHAR(50),
	 hiring_date DATE,
	 salary NUMERIC(10,2) 
);

SELECT * FROM employee3;

INSERT INTO employee3(
   employee_id,name,position,departement,hiring_date,salary)
   VALUES(101,'sheshu','Data anyalist','Data science','2022-12-15',65000.00),
   (102,'vikram','Data engineer','machine Learning','2022-12-05',55000.00),
   (103,'karthik','Data manupulation','Data encryption','2022-12-16',50000.00),
   (104,'Ramesh','Shop','shop','2022-12-19',50000.00),
   (105,'shankar','youtuber','youtuber','2022-12-25',50000.00);

DELETE FROM employee3 
WHERE employee_id=105;

ALTER TABLE employee3
DROP COLUMN salary;

DROP TABLE IF EXISTS employee;

DROP DATABASE IF EXISTS company2;




