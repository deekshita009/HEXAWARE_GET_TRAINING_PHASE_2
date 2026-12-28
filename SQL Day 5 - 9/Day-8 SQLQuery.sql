use TMS_DB;
SELECT * from Enrollment E INNER JOIN Batch B on E.Batch_ID = B.Batch_ID INNER JOIN COURSE C on B.Course_ID = C.Course_ID;
SELECT C.Course_ID, C.Course_Name, COUNT(E.Enrollment_ID) as total_enroll from Course C LEFT JOIN Batch B on C.Course_ID = B.Course_ID LEFT JOIN Enrollment E on B.Batch_ID = E.Batch_ID GROUP BY C.Course_ID, C.Course_Name HAVING COUNT(*) > (SELECT AVG(total_enroll) as avg_enrollment from (SELECT C.Course_ID, COUNT(E.Enrollment_ID) as total_enroll from Course C LEFT JOIN Batch B on C.Course_ID = B.Course_ID LEFT JOIN Enrollment E on B.Batch_ID = E.Batch_ID GROUP BY C.Course_ID)as temp);


--Common Table Expression CTE       with CTE_Name as(subquery);

with Total_enroll_PerCourse as (SELECT C.Course_ID, COUNT(E.Enrollment_ID) as total_enroll from Course C LEFT JOIN Batch B on C.Course_ID = B.Course_ID LEFT JOIN Enrollment E on B.Batch_ID = E.Batch_ID GROUP BY C.Course_ID)
SELECT AVG(total_enroll) as average from Total_enroll_PerCourse;
SELECT * from Trainer;
SELECT * from Batch;

--Trainer handling batches more than average batch
with BatchesPERTrainer as (SELECT T.Trainer_ID, COUNT(B.Batch_ID) as total_batches from Trainer T LEFT JOIN Batch B on T.Trainer_ID = B.Trainer_ID GROUP BY T.Trainer_ID)
SELECT T.Trainer_ID, T.Trainer_Name, BPT.total_batches from Trainer T INNER JOIN BatchesPERTrainer BPT on T.Trainer_ID = BPT.Trainer_ID where BPT.total_batches > (SELECT AVG(total_batches) from BatchesPERTrainer);


--Task 1

--1) Coursewise enrollment summery
SELECT * from Trainer;
SELECT *  from Batch;
SELECT * from Enrollment;
with CourseWiseEnrollment as (SELECT C.Course_ID, C.Course_Name, T.Trainer_Name, COUNT(E.Enrollment_ID) as total_enroll from Course C LEFT JOIN Batch B on C.Course_ID = B.Course_ID LEFT JOIN Enrollment E on B.Batch_ID = E.Batch_ID LEFT JOIN Trainer T on B.Trainer_ID = T.Trainer_ID GROUP BY C.Course_ID, C.Course_Name, T.Trainer_Name)
SELECT * from CourseWiseEnrollment ORDER BY Course_ID ASC, total_enroll DESC;

--2) Trainer wise batch summery
with BatchesPERTrainer as (SELECT T.Trainer_ID, T.Trainer_Name, COUNT(B.Batch_ID) as total_batches, COUNT(E.Enrollment_ID) as total_enrolls from Trainer T LEFT JOIN Batch B on T.Trainer_ID = B.Trainer_ID LEFT JOIN Enrollment E on B.Batch_ID = E.Batch_ID GROUP BY T.Trainer_ID, T.Trainer_Name)
SELECT * from  BatchesPERTrainer;

--3) Learner-wise average assessment score
--create table Learner_Assessment_record(
--Record_ID INT PRIMARY KEY,
--Assessment_ID INT FOREIGN KEY REFERENCES Assessment_Score(Assessment_ID),
--Score INT DEFAULT 0,
--Status enum('Not_attended', 'Pass', 'Fai')
--);
--with LearnerWiseReport as(SELECT 



--Window functions
SELECT L.Learner_Name, A.Score,
DENSE_RANK() OVER (ORDER BY A.Score DESC) AS DENSE_RANK
FROM Learner L
JOIN Enrollment E
ON L.Learner_ID = E.Learner_ID
JOIN Assessment_Score A
ON E.Enrollment_ID = A.Enrollment_ID;


SELECT C.Course_Name, L.Learner_Name, T.Trainer_Name, A.Score,
DENSE_RANK() OVER (
    PARTITION BY C.Course_ID ORDER BY A.Score DESC
) AS Course_Rank
FROM Learner L
JOIN Enrollment E ON L.Learner_ID = E.Learner_ID
JOIN Batch B ON E.Batch_ID = B.Batch_ID
JOIN Course C ON B.Course_ID = C.Course_ID
JOIN Trainer T ON B.Trainer_ID = T.Trainer_ID
JOIN Assessment_Score A ON E.Enrollment_ID = A.Enrollment_ID;



--Transactions:
ALTER TABLE Batch ADD Available_Seats INT NOT NULL DEFAULT 30;
select * from Batch
update Batch set Available_Seats = 29 where Batch_ID = 5;
update Batch set Available_Seats = 29 where Batch_ID = 3;

BEGIN TRY
    BEGIN TRANSACTION
        UPDATE Batch Set Available_Seats = Available_Seats - 1 where Batch_ID = 1 AND Available_Seats > 0;
        IF @@ROWCOUNT = 0
            THROW 50001, 'No seats available in this batch', 1;
        INSERT INTO Enrollment VALUES(8, 105, 5, GETDATE(), 'Active');
    COMMIT TRANSACTION;
    PRINT 'Enrollment Successful.';
END TRY
BEGIN CATCH
    if @@TRANCOUNT > 0
        ROLLBACK TRANSACTION;
    PRINT 'Enrollemnt failed. Transaction rolled back';
    PRINT ERROR_MESSAGE();
END CATCH;