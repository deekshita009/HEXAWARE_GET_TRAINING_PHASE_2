USE TMS_DB;
CREATE VIEW VW_LearnerDetails as SELECT L.Learner_ID, L.Learner_Name, C.Course_ID, C.Course_Name from Enrollment E INNER JOIN Learner L on E.Learner_ID = L.Learner_ID INNER JOIN Batch B on E.Batch_ID = B.Batch_ID INNER JOIN Course C on B.Course_ID = C.Course_ID;
SELECT * FROM VW_LearnerDetails;

--CHAGES TO VIEWS MAKES CHANGES TO ORIGINAL TABLE AS WELL

--WITH CHECK OPTION: WHENVER INSERT OR UPDATE IS PERFOMED IN A VIEW WITH CHECK OPTION, IT ENSURES THAT THE QUERY DOES NOT REMOVE THE VIEW CONDITION
CREATE VIEW KARUR_DETAILS AS SELECT Learner_ID, Learner_Name, City, Age from Learner where City = 'KARUR' with CHECK OPTION;
SELECT * FROM KARUR_DETAILS;
SELECT * FROM Learner;
update KARUR_DETAILS set Learner_Name = 'Tharunika R C' where Learner_ID = 103;


--without check option, allows updates/inserts that may change view..
CREATE VIEW KARUR2_DETAILS AS SELECT Learner_ID, Learner_Name, City, Age from Learner where City = 'KARUR';
update KARUR2_DETAILS set City = 'Trichy' where Learner_ID = 103;


--TASK 1
--1. Create vw_course_details showing Course ID, Course Name, Duration and Fee.
CREATE VIEW COURSE_DETAILS AS SELECT Course_ID, Course_Name, Duration, Course_Fee FROM Course;
SELECT * FROM COURSE_DETAILS;

--2. Create vw_trainer_batches showing Trainer Name and Batch Name.
CREATE VIEW TRAINER_BATCHES AS SELECT T.Trainer_Name, B.Batch_ID, B.Batch_Name from Trainer T INNER JOIN Batch B on T.Trainer_ID = B.Trainer_ID;
SELECT * FROM TRAINER_BATCHES;

--3. Create vw_learner_enrollment showing learner, course and batch details.
select * from Enrollment;
select * from Learner;
CREATE VIEW LEARNER_ENROLLMENT AS SELECT L.Learner_ID, L.Learner_Name, B.Batch_ID, B.Batch_Name, C.Course_ID, C.Course_Name from Learner L INNER JOIN Enrollment E on L.Learner_ID = E.Learner_ID INNER JOIN Batch B on E.Batch_ID = B.Batch_ID INNER JOIN Course C on B.Course_ID = C.Course_ID;
SELECT * FROM LEARNER_ENROLLMENT;

--4. Alter one view to add another column.
ALTER VIEW LEARNER_ENROLLMENT AS SELECT L.Learner_ID, L.Learner_Name, B.Batch_ID, B.Batch_Name, C.Course_ID, C.Course_Name, C.Course_Fee from Learner L INNER JOIN Enrollment E on L.Learner_ID = E.Learner_ID INNER JOIN Batch B on E.Batch_ID = B.Batch_ID INNER JOIN Course C on B.Course_ID = C.Course_ID;
SELECT * FROM LEARNER_ENROLLMENT;



--notes shared by bhavna
CREATE OR ALTER VIEW vw_learner_progress
AS
SELECT
    L.Learner_ID,
    L.Learner_Name,
    C.Course_Name,
    COUNT(A.Score_ID) AS Total_Assessments,
    AVG(CAST(A.Score AS DECIMAL(10,2))) AS Average_Score
FROM Learner L
JOIN Enrollment E
    ON L.Learner_ID = E.Learner_ID
JOIN Course C
    ON E.Course_ID = C.Course_ID
LEFT JOIN Assessment_Score A
    ON E.Enrollment_ID = A.Enrollment_ID
GROUP BY
    L.Learner_ID,
    L.Learner_Name,
    C.Course_Name;
GO
 
SELECT * FROM vw_learner_progress;
 
 
CREATE OR ALTER VIEW vw_course_utilization
AS
SELECT
    C.Course_ID,
    C.Course_Name,
    COUNT(DISTINCT B.Batch_ID) AS Total_Batches,
    COUNT(E.Enrollment_ID) AS Total_Enrollments
FROM Course C
LEFT JOIN Batch B
    ON C.Course_ID = B.Course_ID
LEFT JOIN Enrollment E
    ON B.Batch_ID = E.Batch_ID
GROUP BY
    C.Course_ID,
    C.Course_Name;
GO
 
SELECT * FROM vw_course_utilization;
 
 
CREATE OR ALTER VIEW vw_trainer_load
AS
SELECT
    T.Trainer_ID,
    T.Trainer_Name,
    COUNT(DISTINCT B.Batch_ID) AS Total_Batches,
    COUNT(E.Enrollment_ID) AS Total_Learners
FROM Trainer T
LEFT JOIN Batch B
    ON T.Trainer_ID = B.Trainer_ID
LEFT JOIN Enrollment E
    ON B.Batch_ID = E.Batch_ID
GROUP BY
    T.Trainer_ID,
    T.Trainer_Name;
GO
 
SELECT * FROM vw_trainer_load; 

--the end


--STORED Procedures
create or alter procedure Get_learners as
    begin
        SELECT L.Learner_ID, L.Learner_Name, C.Course_Name, B.Batch_Name from Learner L INNER JOIN Enrollment E on L.Learner_ID = E.Learner_ID INNER JOIN Batch B on E.Batch_ID = B.Batch_ID INNER JOIN Course C on B.Course_ID = C.Course_ID;
    END;

EXEC Get_learners;

create or alter procedure Get_Courses_Enrollment as
    begin
        SELECT C.Course_ID, C.Course_Name, B.Batch_Name from Batch B LEFT JOIN Course C on B.Course_ID = C.Course_ID;
    END;

EXEC Get_Courses_Enrollment;



----- input parameters
 
CREATE OR ALTER PROCEDURE sp_get_learner_by_id
    @Learner_ID INT
AS
BEGIN
    SELECT *
    FROM Learner
    WHERE Learner_ID = @Learner_ID;
END;
GO
 
Execute:
 
EXEC sp_get_learner_by_id
    @Learner_ID = 101;
 
---- output parameters
CREATE OR ALTER PROCEDURE sp_get_learner_count
    @Total INT OUTPUT
AS
BEGIN
    SELECT @Total = COUNT(*)
    FROM Learner;
END;
GO
 
Execute:
 
DECLARE @Count INT;
 
EXEC sp_get_learner_count
    @Total = @Count OUTPUT;
 
SELECT @Count AS Total_Learners;

--task with input stored procedure
create or alter procedure sp_get_older_learners
    @Input_Age INT
AS
BEGIN 
        SELECT * from Learner where Age > @Input_Age;
END;

EXEC sp_get_older_learners @Input_Age = 19;

--variables and if else
Execute:
 
DECLARE @Count INT;
 
EXEC sp_get_learner_count
    @Total = @Count OUTPUT;
 
SELECT @Count AS Total_Learners;
 
declare @Total int;
select @Total=count(*) from Learner;
print @Total;
 
declare @Total int;
select @Total=count(*) from Learner;
if @Total>4
begin
print 'Sufficient learner record'
end
else
begin
print 'More Learner records required'
end;
 
select Learner_Name,Age,Case when Age<18 
then 'Minor' when Age between 18 and 30 then 'young adult'
else 'Adult' end as Age_catagory from Learner;



declare @count int = 5;
while @count > 0
begin
print 'Count'+CAST(@count as VARCHAR(10))
set @count = @count - 1
end;
 

 --task 2
 create or alter procedure sp_generate_batch_report as
 begin 
 SELECT C.Course_ID, C.Course_Name, T.Trainer_Name, COUNT(*) as total_enrollments from Course C INNER JOIN Batch B on C.Course_ID = B.Course_ID INNER JOIN Enrollment E on B.Batch_ID = E.Batch_ID INNER JOIN Trainer T on B.Trainer_ID = T.Trainer_ID GROUP BY C.Course_ID, C.Course_Name, T.Trainer_Name ORDER BY Course_ID;
 End;

 exec sp_generate_batch_report;
 select * from batch;
 select * from Course;
 select * from enrollment;



 CREATE TABLE Counselling_Followup
(
    Followup_ID INT IDENTITY(1,1) PRIMARY KEY,
    Enrollment_ID INT NOT NULL,
    Learner_ID INT NOT NULL,
    Batch_ID INT NOT NULL,
    Attendance_Percentage DECIMAL(5,2),
    Followup_Date DATETIME DEFAULT GETDATE(),
    Followup_Status VARCHAR(30) DEFAULT 'Pending',
 
    FOREIGN KEY (Enrollment_ID)
        REFERENCES Enrollment(Enrollment_ID),
 
    FOREIGN KEY (Learner_ID)
        REFERENCES Learner(Learner_ID),
 
    FOREIGN KEY (Batch_ID)
        REFERENCES Batch(Batch_ID)
);

SELECT * FROM Attendance A INNER JOIN Enrollment E on A.Enrollment_ID = E.Enrollment_ID;
WITH ATT_TOTAL_PER_LEARNER as (SELECT L.Learner_ID,  COUNT(*) as total_attendance, SUM(CASE when A.Status = 'Present' then 1 else 0 end) as total_present from Attendance A INNER JOIN Enrollment E on A.Enrollment_ID = E.Enrollment_ID INNER JOIN Learner L on E.Learner_ID = L.Learner_ID GROUP BY L.Learner_ID, E.Batch_ID)
SELECT L.Learner_ID, L.Learner_Name, CAST((APL.total_present * 100.0 / APL.total_attendance) as DECIMAL(10, 2))  as PRESENT_PERCENT from Learner L INNER JOIN ATT_TOTAL_PER_LEARNER APL on L.Learner_ID = APL.Learner_ID where (APL.total_present * 100.0 / APL.total_attendance) > 75.00; 

