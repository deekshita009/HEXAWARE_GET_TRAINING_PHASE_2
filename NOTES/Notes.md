## **DAY 1:**



CAPSTONE STARTS HERE (Phase 0 - Problem Framing, Part 1).

Technology: Python (algorithm/data-structure level only, no database yet).

What trainees build: working implementations of the search, sort and duplicate-detection routines that the Training Management System (TMS) will later need.

Deliverable: lab solutions + complexity justification note."



##### **Homework:**

&#x20;

Python Foundation Training

Homework Assignment – Day 1

Topic: Algorithms and Data Structures

Project: Training Management System (TMS)

Submission: Python source code (.py) + explanation document



**Assignment 1: Search Learners by Course**

Scenario: The TMS application needs to retrieve all learners enrolled in a particular course.

Sample data:

learners = \[

&#x20;   {"id": 101, "name": "Amit", "course": "Python"},

&#x20;   {"id": 102, "name": "Neha", "course": "Java"},

&#x20;   {"id": 103, "name": "Raj", "course": "Python"},

&#x20;   {"id": 104, "name": "Priya", "course": "SQL"},

&#x20;   {"id": 105, "name": "Karan", "course": "Python"}

]

Task:

Implement search\_by\_course(learners, course\_name).

Requirements:

Use Linear Search.

Return all learners belonging to the given course.

Return an empty list if no learner is found.

Do not use built-in filtering methods.



**Assignment 2: Sort Learners by Assessment Score**

Scenario: The trainer wants to identify the highest-performing learners.

Sample data:

learners = \[

&#x20;   {"id": 101, "name": "Amit", "score": 75},

&#x20;   {"id": 102, "name": "Neha", "score": 92},

&#x20;   {"id": 103, "name": "Raj", "score": 68},

&#x20;   {"id": 104, "name": "Priya", "score": 85},

&#x20;   {"id": 105, "name": "Karan", "score": 92}

]

Task:

Implement sort\_by\_score(learners).

Requirements:

Use Insertion Sort.

Sort scores in descending order.

Preserve the original learner records.

Handle learners having equal scores.



**Assignment 3: Detect Duplicate Enrollments**

Scenario: The TMS application must identify learners enrolled multiple times in the same course.

Sample data:

enrollments = \[

&#x20;   (101, "Python"),

&#x20;   (102, "Java"),

&#x20;   (103, "Python"),

&#x20;   (101, "Python"),

&#x20;   (104, "SQL"),

&#x20;   (102, "Java"),

&#x20;   (105, "Python")

]

Task:

Implement find\_duplicate\_enrollments(enrollments).

Requirements:

Use a Set.

Do not use nested loops.

Return each duplicate enrollment only once.

Explain why a Set is suitable for this problem.



**Assignment 4: Calculate Attendance Percentage**

Scenario: The trainer wants to calculate the attendance percentage of each learner.

Sample data:

attendance = \[

&#x20;   {"id": 101, "name": "Amit", "present": 18, "total": 20},

&#x20;   {"id": 102, "name": "Neha", "present": 15, "total": 20},

&#x20;   {"id": 103, "name": "Raj", "present": 20, "total": 20},

&#x20;   {"id": 104, "name": "Priya", "present": 12, "total": 20}

]

Task:

Implement calculate\_attendance\_percentage(attendance).

Requirements:

Calculate attendance percentage for each learner.

Use a loop.

Return learner names with their attendance percentages.

Handle the case where total classes are zero.

Formula:

Attendance Percentage = (Present Classes / Total Classes) \* 100



**Assignment 5: Find the Top Two Learners**

Scenario: The TMS application needs to identify the two learners with the highest assessment scores.

Sample data:

learners = \[

&#x20;   {"id": 101, "name": "Amit", "score": 75},

&#x20;   {"id": 102, "name": "Neha", "score": 92},

&#x20;   {"id": 103, "name": "Raj", "score": 68},

&#x20;   {"id": 104, "name": "Priya", "score": 85},

&#x20;   {"id": 105, "name": "Karan", "score": 88}

]

Task:

Implement find\_top\_two(learners).

Requirements:

Find the top two learners without using sort() or sorted().

Use a single traversal of the list.

Handle an empty list and a list containing only one learner.

Submission Guidelines

For each assignment, submit:

Problem understanding.

Algorithm or approach selected.

Data structure used and reason.

Python implementation.

At least three test cases, including edge cases.

Expected output and actual output.

Time complexity.

Auxiliary space complexity.

Additional Questions

Answer briefly:

What is the difference between Linear Search and Binary Search?

Why does Binary Search require sorted data?

What is the difference between a Stack and a Queue?

Why is a Set useful for duplicate detection?

What is the difference between O(n) and O(n²) time complexity?

Important: Write your own code. Be prepared to explain your implementation and complexity during the next session.





##### **LAB: 90 MINS**

Python Foundation Training

Session 5: Hands-on Problem Solving Lab I

Duration: 90 Minutes

Activity: Pair Programming

Project Context: Training Management System (TMS)

Objective

Apply the Python data structures and problem-solving techniques learned in previous sessions to solve practical problems related to a Training Management System.

Instructions

Work in pairs and solve all four problems.

For each problem, follow these steps:

Understand and restate the problem in your own words.

Identify constraints and possible edge cases.

Select an appropriate data structure and explain your choice.

Perform a manual dry run using sample data.

Write and execute your Python code.

Explain the time and auxiliary space complexity.



**Problem 1: Search a Learner**

Scenario: The TMS application needs to find learner details using a learner ID.

Sample Data:

learners = \[

&#x20;   {"id": 101, "name": "Amit", "course": "Python"},

&#x20;   {"id": 102, "name": "Neha", "course": "Java"},

&#x20;   {"id": 103, "name": "Raj", "course": "Python"},

&#x20;   {"id": 104, "name": "Priya", "course": "SQL"}

]

Task: Implement the following function:

search\_learner(learners, learner\_id)

Requirements:

Use Linear Search.

Do not use built-in search methods.

Return the learner dictionary if found.

Return None if the learner does not exist.

Test your function:

print(search\_learner(learners, 103))

print(search\_learner(learners, 105))



**Problem 2: Sort a Batch Roster**

Scenario: A trainer wants to arrange learners according to their assessment scores in descending order.

Sample Data:

learners = \[

&#x20;   {"id": 101, "name": "Amit", "score": 75},

&#x20;   {"id": 102, "name": "Neha", "score": 92},

&#x20;   {"id": 103, "name": "Raj", "score": 68},

&#x20;   {"id": 104, "name": "Priya", "score": 85}

]

Task: Implement the following function:

sort\_learners(learners)

Requirements:

Implement Bubble Sort manually.

Sort learners by score in descending order.

Do not use sort() or sorted().

Return the sorted list.

Expected order:

Neha – 92

Priya – 85

Amit – 75

Raj – 68





**Problem 3: Detect Duplicate Enrollments**

Scenario: A learner should not be enrolled more than once in the same course. Identify duplicate enrollment records.

Sample Data:

enrollments = \[

&#x20;   (101, "Python"),

&#x20;   (102, "Java"),

&#x20;   (103, "Python"),

&#x20;   (101, "Python"),

&#x20;   (104, "SQL"),

&#x20;   (102, "Java")

]

Task: Implement the following function:

find\_duplicate\_enrollments(enrollments)

Requirements:

Use a Set to track previously encountered enrollments.

Do not use nested loops.

Return all duplicate enrollment records.

Each duplicate record should appear only once in the result.

Expected output:

\[(101, "Python"), (102, "Java")]





**Problem 4: Compute Running Attendance Total**

Scenario: The TMS application records daily attendance. Calculate the cumulative attendance total after each day.

Sample Data:

daily\_attendance = \[20, 18, 22, 19, 21]

Task: Implement the following function:

running\_attendance(attendance)

Requirements:

Use a loop and an accumulator variable.

Do not use sum().

Return a list containing the cumulative attendance after each day.

Expected output:

\[20, 38, 60, 79, 100]



Submission Requirements

For every problem, submit:

Problem understanding.

Selected data structure and reason.

Dry-run explanation.

Complete Python code.

Test cases and outputs.

Time complexity.

Auxiliary space complexity.

Code Quality Expectations

Use meaningful variable and function names.

Follow proper indentation.

Write readable and reusable functions.

Handle appropriate edge cases.

Avoid unnecessary code duplication.

Final Discussion

Be prepared to explain your solution to the trainer:

Why did you choose this data structure?

What edge cases did you consider?

Can you explain your code step by step?

What is the time complexity?

Can you suggest an alternative approach?

Important: The objective is not just to get the correct output. You must be able to explain your problem-solving approach and justify your data-structure selection.



## **DAY 2:**



##### **AGENDA:**



**Tree**

&#x20;

"Tree Structure

Tree Traversal

Binary Search Tree

UPDATED - practical: build a BST of course categories using a Node class and implement all three traversals recursively, then search and insert against capstone course-category data

(AVL tree removed - rotation coding is not deliverable inside this slot at foundation level)"

&#x20;

**Hashing \& HashMaps**

&#x20;

"Hashing Concept \& Hash Functions

Collision Handling Techniques

dict/set Real-world Applications

UPDATED - practical: implement a small hash table with chaining, then demonstrate the same problem solved with a dict in one line and compare lookup timings"

&#x20;

**Graphs**

"Graph Representation (Adjacency List/Matrix)

Breadth-First Search (BFS)

Depth-First Search (DFS)

Real-world Use Cases (Dependency Resolution, Networks)

UPDATED - practical: model course prerequisites as a graph and use BFS/DFS to find a valid learning path and to detect a circular prerequisite"

&#x20;

Two-Pointer \& Sliding Window Patterns

"Two-Pointer Technique

Sliding Window Technique

Common Problem Patterns (list/string processing)

UPDATED - practical: solve 3 pattern problems on attendance streaks and rolling score averages from the capstone data"

###### 

###### **15-Minute Hands-on Task: Graph Representation**

Task: Create an adjacency list for the following course prerequisites.

Plain Text

Python Basics → Advanced Python

Advanced Python → Machine Learning

SQL Basics → Data Analytics

Candidate Instructions:

Create a Python dictionary representing the graph.

Print the connected courses for Python Basics.

Print all vertices (course names).

Create an adjacency matrix for the same graph.

Time limit: 15 minutes.

Expected output for adjacency list:

Plain Text

{

&#x20;   "Python Basics": \["Advanced Python"],

&#x20;   "Advanced Python": \["Machine Learning"],

&#x20;   "SQL Basics": \["Data Analytics"],

&#x20;   "Machine Learning": \[],

&#x20;   "Data Analytics": \[]

}

Evaluation: represent vertices, edges, and directed connections.







Graphs



"Graph Representation (Adjacency List/Matrix)



Breadth-First Search (BFS)



Depth-First Search (DFS)



Real-world Use Cases (Dependency Resolution, Networks)



UPDATED - practical: model course prerequisites as a graph and use BFS/DFS to find a valid learning path and to detect a circular prerequisite"

&#x20;

Two-Pointer \& Sliding Window Patterns



"Two-Pointer Technique



Sliding Window Technique



Common Problem Patterns (list/string processing)



UPDATED - practical: solve 3 pattern problems on attendance streaks and rolling score averages from the capstone data"



**Drill 2**
Problem A – Maximum Three-Day Attendance

attendance = \[20, 18, 22, 19, 21, 25, 23]

Find the maximum attendance total over any three consecutive days.

&#x20;

Problem B – Rolling Average of Assessment Scores

scores = \[70, 80, 90, 60, 85, 95]

Calculate the average of every three consecutive scores.

Expected output:

\[80.0, 76.67, 78.33, 80.0]

&#x20;

&#x20;

Problem C – Longest Attendance Streak

Given:

attendance = \[1, 1, 0, 1, 1, 1, 0, 1]

Here, 1 means present and 0 means absent.

Find the longest consecutive attendance streak.

Expected answer: 3.

&#x20;



Part C: TMS Capstone Problem Framing – 15 minutes



What you should say:

&#x20;

"From Day 1, we have been solving individual problems related to our Training Management System. Now we will bring everything together.

&#x20;

Before developing an application, we must clearly understand the business problem, identify the entities and decide how we will manage the data."

&#x20;

Explain the TMS scenario:

&#x20;

"A training institute wants to develop a Training Management System to manage learners, courses, trainers, batches, enrollments, attendance and assessment scores."

&#x20;

CAPSTONE Phase 0, Part 2 - PROBLEM FRAMING COMPLETE.



Technology: Python (analysis and algorithm level).



What trainees build: the capstone business problem statement, entity list and the algorithm/data-structure decision table.



Deliverable: problem statement + entity list + decision table - the direct input to the Day 3 product backlog.

&#x20;

Homework

&#x20;

&#x20;

&#x20;

&#x20;

Python Foundation Training – Day 2 Homework

Topics: Trees, Hashing, Graphs, Two-Pointer and Sliding Window

Instructions:

Complete the assignments using Python.

Submit source code with sample outputs.

Explain your approach and time complexity.

Handle appropriate edge cases.



**Assignment 1: Binary Search Tree**

Create a Binary Search Tree (BST) using a Node class.

Tasks:

Insert the following values: \[50, 30, 70, 20, 40, 60, 80].

Implement Inorder Traversal.

Implement Preorder Traversal.

Implement Postorder Traversal.

Search for a given value in the BST.



**Assignment 2: Hashing**

You are managing learner records in a Training Management System.

Given:

learner\_ids = \[101, 102, 103, 104, 102, 105, 103, 106]

Tasks:

Identify duplicate learner IDs using a set.

Create a dictionary of learners with learner ID as the key and learner name as the value.

Search for a learner using their ID.

Update a learner's name.

Compare dictionary lookup with searching through a list.



**Assignment 3: Graphs – BFS and DFS**

Consider the following course prerequisites:

Python Basics → Advanced Python

Advanced Python → Machine Learning

SQL Basics → Data Analytics

Tasks:

Represent the graph using an adjacency list.

Represent the same graph using an adjacency matrix.

Implement BFS traversal.

Implement DFS traversal.

Find a path from Python Basics to Machine Learning using BFS.



**Assignment 4: Two-Pointer Technique**

Given a sorted list of assessment scores:

scores = \[10, 20, 30, 40, 50, 60, 70]

Tasks:

Find two scores whose sum equals 90.

Use the Two-Pointer technique.

Return the positions of the two scores.

Explain why the input list must be sorted for this approach.



**Assignment 5: Sliding Window Technique**

Given attendance percentages over seven days:

attendance = \[80, 90, 70, 85, 95, 75, 100]

Tasks:

Find the maximum total attendance percentage over any three consecutive days.

Calculate the average attendance for each group of three consecutive days.

Implement the solution using the Sliding Window technique.

Explain how the window moves through the list.



**Capstone Assignment – Problem Framing**

Prepare a problem statement for a Training Management System (TMS).

Include the following entities:

Learner

Course

Batch

Trainer

Enrollment

Attendance

Assessment\_Score

Create a decision table mapping each operation to a suitable data structure or algorithm.

Operation	Suggested data structure / algorithm

Search learner	Dictionary / HashMap

Course category management	BST

Course prerequisites	Graph

Duplicate enrollment detection	Set

Rolling attendance average	Sliding Window

Find a pair of scores	Two-Pointer

Submission Deliverables:

Problem statement

Entity list

Decision table

Python code for assignments

Sample outputs

Important: Be prepared to explain your approach, edge cases, and time complexity in the next session.

Submission: Bring your completed work to the next training session.



Task:
Practical Exercise: Training Management System (TMS)

Duration: 60 Minutes

Project: Training Management System

Methodology: Agile Scrum

Tool: JIRA

1\. Business Problem Statement

A training institute currently manages its training operations using spreadsheets, emails and manual records.

The institute faces several challenges:

Learner information is maintained in multiple spreadsheets.

Course details are difficult to track and update.

Learners are enrolled manually into different courses and batches.

Duplicate enrollments sometimes occur.

Trainers maintain attendance records manually.

Assessment scores are maintained separately.

Generating learner performance and attendance reports takes significant time.

Administrators do not have a centralised view of training activities.

The institute wants to develop a Training Management System (TMS) to centralise and simplify its training operations.

2\. Business Objective

Develop a centralised application that enables administrators, trainers and learners to manage training activities efficiently.

The system should support:

Learner Management

Course Management

Batch Management

Enrollment Management

Attendance Management

Assessment Management

Reporting and Analytics

3\. Your Tasks

Task 1 – Understand the Problem

Identify:

Business problems.

Target users.

Business goals.

Expected benefits.

Task 2 – Product Vision

Write a one-sentence Product Vision explaining:

What product you are building.

Who will use it.

What value it will provide.

Task 3 – Create Product Backlog

Identify at least 5 Epics and create relevant User Stories.

Use this format:

As a \[role], I want \[goal], so that \[benefit].

Task 4 – Acceptance Criteria

Write at least 2 Acceptance Criteria for each User Story using Given–When–Then.

Task 5 – Apply INVEST

Review every User Story against:

Independent

Negotiable

Valuable

Estimable

Small

Testable

Improve any weak stories.

Task 6 – Prioritisation and Estimation

Assign MoSCoW priorities.

Estimate using Fibonacci Story Points: 1, 2, 3, 5, 8.

Task 7 – Scrum Planning

Prepare:

Definition of Ready (DoR).

Definition of Done (DoD).

Sprint Goal.

Sprint Backlog.

Technical task breakdown.

4\. Expected Deliverables

Submit the following through your JIRA project:

Product Vision.

Product Backlog.

Minimum 5 Epics.

Minimum 10 User Stories.

Acceptance Criteria for every Story.

INVEST review.

MoSCoW priorities.

Fibonacci Story Point estimates.

DoR and DoD.

Sprint 1 Goal and Sprint Backlog.

5\. Discussion Questions

Be prepared to answer:

Why does the institute need a TMS?

Who are the main users?

Which features are most important for the first release?

How would you prevent duplicate enrollment?

How would you track learner attendance?

How would Agile help deliver this application incrementally?

Submission: Present your problem understanding, Product Vision and JIRA backlog to the trainer.

Note: Focus on requirement analysis, Agile artifacts and Scrum planning. Coding is not required for this exercise.

Homework:



## **Day 4 – Homework Assignment**

Training Management System (TMS) – Agile \& Scrum

Project: Training Management System

Tools: JIRA

Methodology: Agile Scrum



**Task 1: Complete Sprint 1 Backlog**

Using your existing TMS JIRA project:

Review your Product Backlog.

Select User Stories for Sprint 1.

Define a clear Sprint Goal.

Break each selected Story into technical Tasks.

Assign Story Points to each Story.

Identify dependencies and possible impediments.

Update your Sprint 1 backlog in JIRA.



**Task 2: Enrollment Management – User Stories**

Create at least 3 User Stories under the Enrollment Management Epic.

Suggested functionalities:

Enroll a learner into a course.

Prevent duplicate enrollment.

View learner enrollment details.

For each Story:

Use the As a / I want / So that format.

Write at least 2 Acceptance Criteria using Given–When–Then.

Apply INVEST criteria.

Assign MoSCoW priority.

Estimate using Fibonacci Story Points.



**Task 3: Attendance Management – User Stories**

Create at least 3 User Stories under the Attendance Management Epic.

Suggested functionalities:

Record daily attendance.

Update attendance records.

View attendance reports.

Follow the same User Story, Acceptance Criteria, INVEST, prioritisation and estimation requirements.



**Task 4: Scrum Simulation Documentation**

Prepare the following based on today's simulation:

A. Impediment Log

Scenario: SQL Server database access is unavailable.

Document:

Impediment description.

Impact on Sprint Goal.

Person responsible for coordinating resolution.

Action taken.

Current status.

B. Sprint Retrospective

Answer:

What went well?

What did not go well?

What should be improved?

Write at least 2 actionable improvement items.

C. Mid-Sprint Change

Scenario: The Product Owner requests Course Waitlist Management during the Sprint.

Explain:

How should the team handle the new requirement?

Who should discuss the change?

How will the team protect the Sprint Goal?



**Task 5: Agile and DevOps**

For the TMS project:

Explain Continuous Integration and Continuous Delivery.

Identify 3 activities that can be automated.

Map the Definition of Done to these CI/CD stages:

Code Commit

Linting

Unit Testing

Code Review

Merge



**Task 6: Distributed Agile Teams**

Write one asynchronous Daily Stand-up update using:

Yesterday: Work completed.

Today: Planned work.

Blockers: Issues or dependencies.

Also explain two differences between live and asynchronous stand-ups.



**Task 7: Interview Preparation**

Prepare answers for these questions:

What is Sprint Planning?

What is the purpose of Daily Scrum?

What happens during Backlog Refinement?

What is the difference between Sprint Review and Sprint Retrospective?

What is an impediment?

How is Sprint Velocity calculated?

What does a Burndown Chart show?

What happens when a new requirement arrives during a Sprint?

What is Continuous Integration?

How does Agile support DevOps?

Submission Checklist





Submission: Share your updated JIRA board and homework document with the trainer.

Important: Focus on practical Scrum implementation, requirement understanding, team collaboration and JIRA usage. Coding is not required for this homework.

Interview questions prepared.

Async Stand-up update prepared.

CI/CD mapping completed.

Retrospective action items documented.

Impediment Log completed.

Story Points estimated.

MoSCoW priorities assigned.

INVEST criteria reviewed.

Acceptance Criteria added.

Minimum 3 Attendance User Stories created.

Minimum 3 Enrollment User Stories created.

Sprint Goal documented.

Sprint 1 backlog updated in JIRA.



### 

### **DAY 5:**

### **MONGO DB DATA VALIDATION:**

db.createCollection("validated\_feedback",{validator:{$jsonSchema:{bsonType:"object",required:\["learner\_id","rating","feedback"],properties:{learner\_id:{bsonType:"int",minimum:1,maximum:5},feedback:{bsonType:"string"}}}}})





**Day 5 – Practical Assessment**

Database Fundamentals – SQL Server \& MongoDB

Project: Training Management System (TMS)

Duration: 45 Minutes

Total Marks: 30

Objective

Create and manage relational tables using SQL Server and perform CRUD operations using MongoDB.



**Task 1 – SQL Server (15 Marks)**

Create the following four tables:

Learner\_Practical

Course\_Practical

Trainer\_Practical

Enrollment\_Practical

Requirements

1\. Learner\_Practical

Learner\_ID – INT, Primary Key

Learner\_Name – VARCHAR(100), NOT NULL

Email – VARCHAR(100), UNIQUE

2\. Course\_Practical

Course\_ID – INT, Primary Key

Course\_Name – VARCHAR(100), NOT NULL

Fee – DECIMAL(10,2), CHECK (Fee > 0)

3\. Trainer\_Practical

Trainer\_ID – INT, Primary Key

Trainer\_Name – VARCHAR(100), NOT NULL

Email – VARCHAR(100), UNIQUE

4\. Enrollment\_Practical

Enrollment\_ID – INT, Primary Key

Learner\_ID – INT, Foreign Key referencing Learner\_Practical

Course\_ID – INT, Foreign Key referencing Course\_Practical



**Perform the following operations**

Insert at least 3 learners.

Insert at least 2 courses.

Insert at least 2 trainers.

Insert at least 2 enrollment records.

Display all records from each table using SELECT.

Write a SELECT query using WHERE to find learners from a particular city (add a City column to your Learner table).

Update the fee of one course.

**Delete one learner who has no enrollment record.**

Try inserting an invalid Learner\_ID into Enrollment\_Practical.

Capture the foreign key constraint error.

Expected Learning: Tables, Primary Keys, Foreign Keys, Constraints, INSERT, SELECT, UPDATE, DELETE and Referential Integrity.



**Task 2 – MongoDB (10 Marks)**

Select or create the database:

use TMS\_Practical

Create the following collections:

learner\_feedback

activity\_log

Requirements

learner\_feedback

Insert at least 3 documents with:

learner\_id

learner\_name

feedback

rating

activity\_log

Insert at least 3 documents with:

user\_id

action

activity\_date

details

Perform the following operations

Insert one document using insertOne().

Insert multiple documents using insertMany().

Display all documents using find().

Find feedback where rating is greater than 3.

Update one feedback record using updateOne().

Delete one feedback record using deleteOne().

Create one additional collection with JSON Schema validation.

Try inserting an invalid document and capture the validation error.



**Task 3 – Conceptual Questions (5 Marks)**

Answer the following:

What is the difference between SQL and NoSQL?

What is a Primary Key?

What is a Foreign Key?

What is referential integrity?

What is the difference between a MongoDB collection and a document?



**Submission Requirements**

Submit the following:

SQL script containing CREATE TABLE and INSERT statements.

SQL queries for SELECT, UPDATE and DELETE.

MongoDB commands used for CRUD operations.

Screenshot of successful SQL Server table creation and query results.

Screenshot of MongoDB collections and documents.

Screenshot of foreign key and schema validation errors.

Answers to conceptual questions.



**Important Instructions:**

Use meaningful sample data.

Execute all queries and verify the output.

Do not submit only screenshots; include your SQL and MongoDB code.

Ensure that all operations are performed successfully wherever valid.

Deadline: Before the next training session.

&#x20;



## **HOMEWORK:**



Day 5 – Homework Assignment

Database Fundamentals – SQL Server \& MongoDB

Project: Training Management System (TMS)

Objective

Apply database design, normalization, SQL Server operations, constraints and MongoDB CRUD operations through practical exercises.



**Task 1 – SQL Server Database Design**

Create a database named TMS\_DB.

Create the following seven tables:

Learner

Course

Batch

Trainer

Enrollment

Attendance

Assessment\_Score



Requirements

Define a Primary Key for every table.

Establish appropriate Foreign Key relationships.

Apply NOT NULL constraints.

Apply UNIQUE constraints wherever required.

Apply CHECK constraints wherever appropriate.

Apply DEFAULT constraints wherever appropriate.



Practical Operations

Insert at least 5 learner records.

Insert at least 3 course records.

Insert at least 3 trainer records.

Insert at least 3 batch records.

Insert at least 5 enrollment records.

Insert attendance records for enrolled learners.

Insert assessment scores for enrolled learners.

Display all records using SELECT.

Retrieve learners using WHERE conditions.

Update one learner or course record.

Delete one record that has no dependent records.

Write a JOIN query to display learner name, course name, batch name and trainer name.

Write a query to display attendance and assessment details.

Demonstrate one invalid Foreign Key insertion and capture the error.



**Task 2 – Database Normalization**

Consider the following unnormalized attendance data:

Learner\_ID	Learner\_Name	Course	Trainer	Attendance\_Dates

101	Amit	Python	Bhavna	14-Dec, 15-Dec

102	Nisha	Python	Bhavna	14-Dec, 16-Dec

103	Ravi	Java	Amit	15-Dec, 16-Dec

Perform the following:

Identify the problems in the unnormalized structure.

Convert the data into First Normal Form (1NF).

Convert the resulting structure into Second Normal Form (2NF).

Convert it into Third Normal Form (3NF).

Identify the Primary Keys and Foreign Keys.

Draw the final Entity Relationship Diagram (ERD).

Explain how normalization reduces data redundancy and prevents insertion, update and deletion anomalies.



**Task 3 – MongoDB Database and Collections**

Create or select the database:

use TMS\_DB

Create these three collections:

course\_content

learner\_feedback

activity\_log

Insert Documents

Insert at least 3 documents into each collection.

Use suitable fields and meaningful sample data.

CRUD Operations

Perform the following:

Insert one document using insertOne().

Insert multiple documents using insertMany().

Retrieve all documents using find().

Retrieve one document using findOne().

Apply filters using $gt, $lt or $eq.

Update a document using updateOne().

Update multiple documents using updateMany().

Delete one document using deleteOne().

Delete multiple documents using deleteMany().



**Task 4 – MongoDB Schema Validation**

Create a collection named validated\_feedback.

Apply JSON Schema validation with these rules:

learner\_id must be an integer.

rating must be an integer between 1 and 5.

feedback must be a string.

All three fields must be mandatory.



Perform the following:

Insert one valid document.

Insert one invalid document with rating 8.

Observe and capture the validation error.

Explain why MongoDB rejected the invalid document.



**Task 5 – SQL vs NoSQL Concepts**

Answer the following questions:

What is the difference between SQL and NoSQL?

Explain ACID properties with examples.

Explain BASE properties.

What is the difference between relational and document databases?

Why is SQL Server suitable for Enrollment and Attendance?

Why is MongoDB suitable for Course Content and Learner Feedback?

What is Polyglot Persistence?

What are the four SQL Server system databases?

What are the three MongoDB system databases?

Explain the difference between DELETE, TRUNCATE and DROP.



**Task 6 – SQL Data Types and Constraints**

Write SQL examples demonstrating:

INT

VARCHAR

DATE

DECIMAL

BIT

DATETIME

Demonstrate the following constraints with examples:

PRIMARY KEY

FOREIGN KEY

UNIQUE

NOT NULL

CHECK

DEFAULT

Explain the purpose of each constraint.

Submission Requirements

Submit the following files:

File Name	Description

schema.sql	SQL Server table creation scripts

seed\_data.sql	SQL Server sample data

collections.js	MongoDB collection creation and validation

seed\_data.js	MongoDB sample documents

ERD.png or PDF	Entity Relationship Diagram

README.md	Explanation of database design and execution steps

Also attach:

Screenshots of SQL Server execution.

Screenshots of MongoDB collections and documents.

Screenshots of successful CRUD operations.

Screenshots of deliberately failed constraint and validation tests.

Evaluation Criteria

Area	Marks

SQL Server database and table design	20

Normalization and ER diagram	15

SQL queries and constraints	20

MongoDB CRUD operations	20

MongoDB schema validation	10

Conceptual explanations and documentation	15

Total	100

Instructions:

Write and execute your own queries.

Use meaningful sample data.

Do not submit only screenshots; include source code.

Verify that your SQL and MongoDB commands execute correctly.

Deadline: Before the next training session.

&#x20;

## 

## **DAY 6**

##### **MINI TASK:**



Mini SQL Assignment – Training Management System

Duration: 30 Minutes

Tool: SQL Server + SSMS



Task 1 – Basic Concepts (5 Minutes)

Answer briefly:

What is a database?

What is the difference between DBMS and RDBMS?

What is the difference between SQL and NoSQL?

What are MDF and LDF files?

What are ACID properties?



Task 2 – Database and Table Creation (10 Minutes)

Create a database named TMS\_PracticeDB.

Create a table named Learner with these columns:

Column	Data Type

Learner\_ID	INT

Learner\_Name	VARCHAR(50)

Email	VARCHAR(100)

Age	INT

City	VARCHAR(50)



Apply:

PRIMARY KEY on Learner\_ID

NOT NULL on Learner\_Name

UNIQUE on Email

CHECK on Age (Age greater than 18)



Task 3 – Insert and Retrieve Data (10 Minutes)

Insert five learner records.

Display all learner records.

Display only Learner\_Name and City.

Display learners from Jodhpur.

Display learners older than 25.

Display learners whose names start with 'A'.



Task 4 – Update and Delete (5 Minutes)

Update the city of one learner.

Update the age of one learner.

Delete one learner record.

Explain the difference between DELETE, TRUNCATE and DROP. ***(Delete is used to remove a particular record or set of records from a table based on a condition. Truncate removes all records while preserving the structure of the table. Drop permanently removes the table or database.)***



Submission

Save SQL commands in Mini\_TMS\_Assignment.sql.

Share screenshots of table creation and query output.

Be prepared to explain your SQL queries.





use TMS\_Training\_DB;

&#x20;

select \* from Learner;

&#x20;

exec sp\_help Learner;

&#x20;

select \* from Trainer;

&#x20;

exec sp\_help Trainer;

&#x20;

select \* from Enrollment;

&#x20;

exec sp\_help Enrollment;

&#x20;

select \* from Course;

&#x20;

exec sp\_help Course;

&#x20;

select \* from Batch;

&#x20;

exec sp\_help Batch;

&#x20;

select \* from Attendance;

&#x20;

exec sp\_help Attendance;

&#x20;

select \* from Assessment\_Score;

&#x20;

exec sp\_help Assessment\_Score;

&#x20;

select Learner\_Name , UPPER(Learner\_Name) As Upper\_name from Learner;



select Learner\_Name , Lower(Learner\_Name) As Upper\_name from Learner;



select Learner\_Name , len(Learner\_Name) As Name\_length from Learner;



select CONCAT(Learner\_Name,City) as details from Learner;

&#x20;

select Learner\_name, SUBSTRING(Learner\_Name,2,5) as part\_of\_name from Learner;

&#x20;

select LTRIM (RTRIM(Learner\_Name)) as updated\_name from Learner;

&#x20;

select GETDATE() as current\_date\_time;

&#x20;

select Enrollment\_ID, Enrollment\_Date,Year(Enrollment\_Date) as en\_year,Month(Enrollment\_Date) as en\_month from Enrollment;

&#x20;

select Course\_Name, Fee, ROUND(Fee\*0.18,2) as GST\_Amount,CEILING(fee\*1.18) as Round\_Total from Course;

&#x20;

Select Learner\_Name, ISNULL(City,'Unknown') as City from Learner;

&#x20;

Select Learner\_Name, ISNULL(City,'Not Provided') as City from Learner;

&#x20;

select DB\_NAME() as dbname;

&#x20;

&#x20;

select COUNT(\*) as Total\_learners from Learner;

&#x20;

Select AVG(Age) as Average\_age,MIN(Age) as Minimum\_Age, Max(Age) Maximum\_Age from Learner;



select Course\_ID, Count(\*) as Total\_Enrollments from Enrollment group by Course\_ID;

&#x20;

select Course\_ID, Count(\*) as Total\_Enrollments from Enrollment group by Course\_ID having count(\*)>1;

&#x20;

&#x20;

&#x20;

\### Questions

&#x20;

1\. Display all course names in uppercase.



2\. Display each course name and its name length.



3\. Display course name, fee and 18% GST amount.



4\. Display the current date and time.



5\. Display each enrollment ID with its enrollment year and month.



6\. Count the total number of learners.



7\. Calculate the total and average course fee.



8\. Count the total enrollments for each Course\_ID.



9\. Display only those courses having more than one enrollment.



10\. Display the maximum and minimum course fee.

&#x20;

\### Challenge

&#x20;

Display Course\_ID and total enrollments, but show only courses having at least two enrollments.







40 Minutes

&#x20;

Project: Training Management System (TMS)

Database: TMS\_PracticeDB

Business scenario

A training institute wants to generate reports about learners, courses, trainers, batches, and attendance. You are assigned to develop these reports using SQL JOINs.

Part 1: Practical Questions (30 minutes)

No.

&#x09;

Task

&#x09;

Concept

&#x09;

Time





1

&#x09;

Display learner names with their batch names.

&#x09;

INNER JOIN

&#x09;

4 min





2

&#x09;

Display batch name, course name and trainer name.

&#x09;

Multiple JOIN

&#x09;

5 min





3

&#x09;

Display all learners, including learners who have not enrolled.

&#x09;

LEFT JOIN

&#x09;

5 min





4

&#x09;

Display all courses, including courses without batches.

&#x09;

LEFT JOIN

&#x09;

4 min





5

&#x09;

Display all batches with learner names, even if no learner is enrolled.

&#x09;

LEFT JOIN / RIGHT JOIN

&#x09;

4 min





6

&#x09;

Display the total number of learners in each batch.

&#x09;

JOIN + GROUP BY

&#x09;

4 min





7

&#x09;

Display learners who were absent from training.

&#x09;

JOIN + WHERE

&#x09;

4 min

Part 2: Bonus Challenge (10 minutes)

Task 8: Training Performance Report

Generate a report containing:

CourseName

BatchName

TotalLearners

TotalPresent

TotalAbsent

Requirements:

Use multiple JOINs.

Use GROUP BY.

Use SUM(CASE WHEN...) for attendance counting.

Submission requirements

Candidates must submit:

SQL queries for all 8 tasks.

Output screenshots for Tasks 2, 6 and 8.

One-line explanation of each JOIN used.

Evaluation criteria

Criteria

&#x09;

Marks





Correct JOIN syntax

&#x09;

20





Correct table relationships

&#x09;

20





Correct output

&#x09;

20





GROUP BY and aggregate functions

&#x09;

20





Bonus challenge

&#x09;

20





Total

&#x09;

100

&#x20;



Problem 1 – Top five courses by completion

Management wants to identify the five courses with the highest number of completed learners.

For the existing SQL schema, explain that Enrollment currently has no completion-status column. For this exercise, first define how completion is recorded, for example by adding a Completion\_Status field with values such as Completed and In Progress.



Problem 2 – Month-wise attendance percentage

Business requirement:

Assuming every attendance row represents one scheduled learner-session:

Plain Text

SELECT

&#x20;   YEAR(Attendance\_Date) AS Attendance\_Year,

&#x20;   MONTH(Attendance\_Date) AS Attendance\_Month,

&#x20;   COUNT(\*) AS Total\_Sessions,

&#x20;   SUM(CASE WHEN Status = 'Present' THEN 1 ELSE 0 END)

&#x20;       AS Present\_Sessions,

&#x20;   CAST(

&#x20;       100.0 \* SUM(CASE WHEN Status = 'Present' THEN 1 ELSE 0 END)

&#x20;       / NULLIF(COUNT(\*), 0)

&#x20;       AS DECIMAL(5,2)

&#x20;   ) AS Attendance\_Percentage

FROM Attendance

GROUP BY

&#x20;   YEAR(Attendance\_Date),

&#x20;   MONTH(Attendance\_Date)

ORDER BY

&#x20;   Attendance\_Year,

&#x20;   Attendance\_Month;



Problem 3 – Trainers with above-average batch load

Define trainer load as the number of batches assigned to each trainer.

Plain Text

WITH TrainerLoad AS

(

&#x20;   SELECT

&#x20;       T.Trainer\_ID,

&#x20;       T.Trainer\_Name,

&#x20;       COUNT(B.Batch\_ID) AS Total\_Batches

&#x20;   FROM Trainer T

&#x20;   LEFT JOIN Batch B

&#x20;       ON T.Trainer\_ID = B.Trainer\_ID

&#x20;   GROUP BY T.Trainer\_ID, T.Trainer\_Name

)

SELECT \*

FROM TrainerLoad

WHERE Total\_Batches >

(

&#x20;   SELECT AVG(CAST(Total\_Batches AS DECIMAL(10,2)))

&#x20;   FROM TrainerLoad

);

Calculate attendance percentage.

Count Present records.

Calculate total attendance records month-wise.

&#x20;



Q1. Which clause filters records before grouping?

A. HAVING

**B. WHERE**

C. ORDER BY

D. GROUP BY

&#x20;

Q2. Which clause filters grouped results?

A. WHERE

B. SELECT

**C. HAVING**

D. JOIN

&#x20;

Q3. What does COUNT(\*) count?

A. Only non-NULL values

**B. All rows**

C. Only unique rows

D. Only numeric values

&#x20;

Q4. Does AVG(column) include NULL values?

A. Yes

**B. No**

C. Only sometimes

D. It gives an error

&#x20;

Q5. Which statement is correct about GROUP BY?

A. It sorts rows automatically

**B. Every non-aggregated selected expression must be grouped**

C. It removes NULL values

D. It updates records

&#x20;

Q6. Which function converts text to uppercase?

A. LOWER()

**B. UPPER()**

C. LEN()

D. TRIM()

&#x20;

Q7. Which function calculates the difference between two dates?

A. DATEADD()

B. GETDATE()

**C. DATEDIFF()**

D. YEAR()

&#x20;

Q8. Which function adds days to a date?

**A. DATEADD()**

B. DATEDIFF()

C. MONTH()

D. LEN()

&#x20;

Q9. Which join returns all records from the left table?

A. INNER JOIN

B. CROSS JOIN

**C. LEFT JOIN**

D. RIGHT JOIN

&#x20;

Q10. Which join produces a Cartesian product?

A. INNER JOIN

**B. CROSS JOIN**

C. LEFT JOIN

D. FULL JOIN

&#x20;

Q11. What is the MongoDB equivalent of filtering rows with WHERE?

A. $group

B. $lookup

**C. $match**

D. $sort

&#x20;

Q12. Which MongoDB stage combines documents from another collection?

A. $project

**B. $lookup**

C. $limit

D. $unwind



**TASK:**

1. Learner enrollment details

&#x20;

2\) Course-wise enrollment count

&#x20;

3\) Learners without enrollment

&#x20;

4\) Attendance report with learner names

&#x20;

5)Learner-wise attendance summary

&#x20;



### 

### **CAPSTONE FRAMING LEVEL:**

LMS/TMS Project – Status After Day 6

1\. SQL Server – Database: TMS\_DB

Created and populated the following 7 tables:

Learner

Course

Trainer

Batch

Enrollment

Attendance

Assessment\_Score

Operations covered:

Database and table creation (DDL)

INSERT, SELECT, UPDATE and DELETE (DML)

Primary Key, Foreign Key, UNIQUE, NOT NULL, CHECK and DEFAULT constraints

String, Date, Mathematical and System Functions

Aggregate Functions: COUNT, SUM, AVG, MIN, MAX

GROUP BY and HAVING

INNER JOIN, OUTER JOIN and CROSS JOIN (in progress)

2\. MongoDB – Database: TMS\_DB

Collections:

course\_content

learner\_feedback

activity\_log

Operations covered:

Create database and collections

insertOne(), insertMany()

find(), findOne()

updateOne(), deleteOne()

Aggregation Pipeline: $match, $group, $sort, $project

$lookup – combining documents from collections

3\. Reporting Module – In Progress

Working towards:

Learner enrollment report

Course-wise enrollment count

Learner attendance and attendance percentage

Trainer-wise batch summary

Assessment score report

Current milestone: Database design, relationships, sample data and CRUD operations completed. SQL joins and MongoDB reporting are being developed as part of Capstone Sprint 1 – Increment 2.





## **DAY 7**



"Using an Equi Join

Using a Self Join

Demo: Using Joins"

"Querying Data by Using Subqueries

Single row and multirow subqueries

Using the IN and EXISTS and ANY, ALL Keywords

Using Nested Subqueries"

&#x20;





**Part A – Single-row Subqueries**

Q1. Display courses whose fee is greater than the average fee of all courses.

Q2. Find the learner(s) who have the highest age in the Learner table.

Q3. Display assessment records where the score is greater than the overall average assessment score.

**Part B – Multi-row Subqueries: IN and NOT IN**

Q4. Display learners who have enrolled in at least one course.

Q5. Display courses in which at least one learner has enrolled.

Q6. Find learners who have not enrolled in any course. Use NOT EXISTS or NOT IN. Consider the NULL behaviour of NOT IN.

**Part C – EXISTS and NOT EXISTS**

Q7. Display learners for whom at least one enrollment record exists.

Q8. Display courses for which no enrollment record exists.

**Part D – ANY and ALL**

Q9. Display courses whose fee is greater than the fee of ANY course taught in the TMS database.

Q10. Display courses whose fee is greater than ALL other course fees.

**Part E – Nested and Correlated Subqueries**

Q11. Find learners who are enrolled in the course having the highest fee.

Q12. Find the highest assessment score for each course using a correlated subquery.

Q13. Find learners whose attendance count is greater than the average attendance count per learner.

**Part F – Derived Tables and CTEs**

Q14. Calculate the total enrollment count for each course using a derived table in the FROM clause, and display the course name with its enrollment count.

Q15. Using a CTE, calculate trainer-wise batch counts and display trainers whose batch count is above the average batch count.







**Part A – Equi Join**

Display learner name, learner ID, enrollment ID and enrollment date.

Display course name, course fee and enrollment ID.

Display batch name along with the assigned trainer name.

Display learner name, course name and trainer name using multiple table joins.



**Part B – Self Join**

Find pairs of batches running under the same course.

Find pairs of batches assigned to the same trainer.



**Part C – Single-row and Multi-row Subqueries**

Find courses whose fees are greater than the average course fee.

Find learners whose age is greater than the average age of all learners.

Find learners who have enrolled in at least one course using the IN operator.

Find courses that have no enrollment records using NOT EXISTS.



**Part D – ANY and ALL**

Find courses whose fees are greater than the fee of at least one other course using ANY.

Find the most expensive course using ALL.



**Part E – Nested and Correlated Subqueries**

Find learners enrolled in the highest-fee course.

Find learners whose assessment scores are greater than the overall average assessment score.

Find trainers handling more batches than the average number of batches per trainer.



**Bonus Challenge**

Find learners who have never attended any class.

Hint: Use NOT EXISTS with the Enrollment and Attendance tables.









**Training Management System (TMS)**

**Duration: 60 Minutes**

**Technology: Python, SQL Server and MongoDB**

**Database: TMS\_DB**

**Business Scenario**

The training institute wants to analyse learner enrollment, course fees, attendance and assessment performance.

Complete the following tasks using the existing TMS project.



**Task 1 – Python Problem Solving (10 Minutes)**

Using a list of learner dictionaries:

learners = \[

&#x20;   {"id": 101, "name": "Amit", "score": 85},

&#x20;   {"id": 102, "name": "Bhavi", "score": 72},

&#x20;   {"id": 103, "name": "Ravi", "score": 90},

&#x20;   {"id": 104, "name": "Neha", "score": 65},

&#x20;   {"id": 105, "name": "Karan", "score": 85}

]

**Perform these operations:**

Search for learner ID 103 using Linear Search.

Sort learners by score in descending order.

Find duplicate scores using a set.

Calculate the average assessment score.



**Task 2 – SQL Server: Joins and Subqueries (25 Minutes)**

**Use the existing SQL Server tables:**

Learner, Course, Trainer, Batch, Enrollment, Attendance, Assessment\_Score.

**Write queries for the following:**

Display learner name, enrollment ID and enrollment date using INNER JOIN.

Display course name and total enrollment count using JOIN and GROUP BY.

Display batch name with trainer name using Equi Join.

Use Self Join to find batches belonging to the same course.

Find courses whose fees are greater than the average course fee using a single-row subquery.

Find learners who have enrolled using IN.

Find learners who have never enrolled using NOT EXISTS.

Find learners whose assessment scores are greater than the overall average score.

Find the highest-fee course using a nested subquery.



**Task 3 – MongoDB (10 Minutes)**

Use the learner\_feedback collection.

Insert these sample documents if they are not already present:

db.learner\_feedback.insertMany(\[

&#x20; {learner\_id:101, learner\_name:"Amit", course:"Python", rating:5},

&#x20; {learner\_id:102, learner\_name:"Bhavi", course:"Java", rating:4},

&#x20; {learner\_id:103, learner\_name:"Ravi", course:"Python", rating:3},

&#x20; {learner\_id:104, learner\_name:"Neha", course:"Java", rating:5}

])

Perform:

Find all learners who gave a rating of 5 using $match.

Calculate average rating course-wise using $group.

Display feedback sorted by rating using $sort.

Display only learner name, course and rating using $project.



**Task 4 – Agile and Scrum (10 Minutes)**

For the TMS project:

Write one user story for learner attendance management.

Write two acceptance criteria in Given/When/Then format.

Assign a Fibonacci story point.

Write one Sprint Goal.

Mention two conditions that should be part of the Definition of Done.



**Task 5 – Explanation and Viva (5 Minutes)**

Answer these questions:

What is the difference between Linear Search and Binary Search?

What is the difference between a JOIN and a subquery?

What is the difference between IN and EXISTS?

What is the purpose of MongoDB $group?

What is the difference between Product Backlog and Sprint Backlog?



**Submission Requirements**

**Python file: TMS\_Practice.py**

**SQL file: TMS\_Day1\_Day7.sql**

**MongoDB script: TMS\_Day1\_Day7.js**

**Scrum answers in a document or notebook.**

**Capture screenshots of successful query execution.**









**use("TMS\_DB")**

**switched to db TMS\_DB**

**use TMS\_Prac**

**switched to db TMS\_Prac**

**db.createCollection('learner\_feedback')**

**{ ok: 1 }**

**db.learner\_feedback.insertMany(\[**

&#x20; **{learner\_id:101, learner\_name:"Amit", course:"Python", rating:5},**

&#x20; **{learner\_id:102, learner\_name:"Bhavi", course:"Java", rating:4},**

&#x20; **{learner\_id:103, learner\_name:"Ravi", course:"Python", rating:3},**

&#x20; **{learner\_id:104, learner\_name:"Neha", course:"Java", rating:5}**

**])**

**{**

&#x20; **acknowledged: true,**

&#x20; **insertedIds: {**

&#x20;   **'0': ObjectId('6b2a55f24329c814e305f824'),**

&#x20;   **'1': ObjectId('6b2a55f24329c814e305f825'),**

&#x20;   **'2': ObjectId('6b2a55f24329c814e305f826'),**

&#x20;   **'3': ObjectId('6b2a55f24329c814e305f827')**

&#x20; **}**

**}**

**db.learner\_feedback.aggregate(\[$match:{rating:5}])**

**SyntaxError: Unexpected token, expected "," (1:37)**



**> 1 | db.learner\_feedback.aggregate(\[$match:{rating:5}])**

&#x20;   **|                                      ^**

**db.learner\_feedback.aggregate(\[$match:{rating:{$eq:5}}])**

**SyntaxError: Unexpected token, expected "," (1:37)**



**> 1 | db.learner\_feedback.aggregate(\[$match:{rating:{$eq:5}}])**

&#x20;   **|                                      ^**

**db.learner\_feedback.aggregate(\[{$match:{rating:{$eq:5}}}])**

**{**

&#x20; **\_id: ObjectId('6b2a55f24329c814e305f824'),**

&#x20; **learner\_id: 101,**

&#x20; **learner\_name: 'Amit',**

&#x20; **course: 'Python',**

&#x20; **rating: 5**

**}**

**{**

&#x20; **\_id: ObjectId('6b2a55f24329c814e305f827'),**

&#x20; **learner\_id: 104,**

&#x20; **learner\_name: 'Neha',**

&#x20; **course: 'Java',**

&#x20; **rating: 5**

**}**

**db.learner\_feedback(\[{$match:{rating:{$eq:5}}}])**

**TypeError: db.learner\_feedback is not a function**

**db.learner\_feedback.aggregate(\[{$match:{rating:{$eq:5}}}])**

**{**

&#x20; **\_id: ObjectId('6b2a55f24329c814e305f824'),**

&#x20; **learner\_id: 101,**

&#x20; **learner\_name: 'Amit',**

&#x20; **course: 'Python',**

&#x20; **rating: 5**

**}**

**{**

&#x20; **\_id: ObjectId('6b2a55f24329c814e305f827'),**

&#x20; **learner\_id: 104,**

&#x20; **learner\_name: 'Neha',**

&#x20; **course: 'Java',**

&#x20; **rating: 5**

**}**

**db.learner\_feedback.aggregate(\[**

&#x20;   **{**

&#x20;       **$group: {**

&#x20;           **\_id: "$course",**

&#x20;           **average\_rating: { $avg: "$rating" }**

&#x20;       **}**

&#x20;   **}**

**])**

**{**

&#x20; **\_id: 'Python',**

&#x20; **average\_rating: 4**

**}**

**{**

&#x20; **\_id: 'Java',**

&#x20; **average\_rating: 4.5**

**}**

**db.learner\_feedback.aggregate(\[**

&#x20;   **{**

&#x20;       **$sort: { rating: -1 }**

&#x20;   **}**

**])**

**{**

&#x20; **\_id: ObjectId('6b2a55f24329c814e305f824'),**

&#x20; **learner\_id: 101,**

&#x20; **learner\_name: 'Amit',**

&#x20; **course: 'Python',**

&#x20; **rating: 5**

**}**

**{**

&#x20; **\_id: ObjectId('6b2a55f24329c814e305f827'),**

&#x20; **learner\_id: 104,**

&#x20; **learner\_name: 'Neha',**

&#x20; **course: 'Java',**

&#x20; **rating: 5**

**}**

**{**

&#x20; **\_id: ObjectId('6b2a55f24329c814e305f825'),**

&#x20; **learner\_id: 102,**

&#x20; **learner\_name: 'Bhavi',**

&#x20; **course: 'Java',**

&#x20; **rating: 4**

**}**

**{**

&#x20; **\_id: ObjectId('6b2a55f24329c814e305f826'),**

&#x20; **learner\_id: 103,**

&#x20; **learner\_name: 'Ravi',**

&#x20; **course: 'Python',**

&#x20; **rating: 3**

**}**

**db.learner\_feedback.aggregate(\[**

&#x20;   **{**

&#x20;       **$project: {**

&#x20;           **\_id: 0,**

&#x20;           **learner\_name: 1,**

&#x20;           **course: 1,**

&#x20;           **rating: 1**

&#x20;       **}**

&#x20;   **}**

**])**

**{**

&#x20; **learner\_name: 'Amit',**

&#x20; **course: 'Python',**

&#x20; **rating: 5**

**}**

**{**

&#x20; **learner\_name: 'Bhavi',**

&#x20; **course: 'Java',**

&#x20; **rating: 4**

**}**

**{**

&#x20; **learner\_name: 'Ravi',**

&#x20; **course: 'Python',**

&#x20; **rating: 3**

**}**

**{**

&#x20; **learner\_name: 'Neha',**

&#x20; **course: 'Java',**

&#x20; **rating: 5**

**}**

**TMS\_Prac**





#### **TASK:**

Business Scenario

The TMS management wants to analyse learner enrollments, attendance and trainer workload. You are required to generate reports using SQL Server and MongoDB.

**Part A – SQL Server**

Database: TMS\_DB

Use the existing tables: Learner, Course, Trainer, Batch, Enrollment, Attendance and Assessment\_Score.

**Write SQL queries for the following three business requirements.**

**Query 1 – Highest-fee Course Enrollment Report**

Management wants to identify learners enrolled in the course with the highest fee.

**Requirements:**

Display Learner\_ID and Learner\_Name.

Display Course\_Name and Fee.

Use JOIN to combine the required tables.

Use a nested subquery to identify the highest-fee course.

**Query 2 – Above-Average Attendance Report**

Management wants to identify learners whose total present attendance is greater than the average present attendance per learner.

Requirements:

Display Learner\_Name.

Display total present attendance.

Combine Learner, Enrollment and Attendance tables.

Use a subquery to calculate the average learner-wise present attendance.

Display only learners above that average.

**Query 3 – Trainer Workload Report**

Management wants to identify trainers handling more batches than the average number of batches assigned per trainer.

Requirements:

Display Trainer\_ID and Trainer\_Name.

Display the total number of batches assigned.

Combine Trainer and Batch tables.

Use a subquery to calculate the average batch count per trainer.

Display only trainers whose batch count is greater than the average.



**Part B – MongoDB Aggregation Pipelines**

&#x20;

Database: TMS\_DB

Use the existing practice collections learners and enrollments.

**Pipeline 1 – Learner Enrollment Report**

Management wants a report showing learner information along with all their enrollment details.

Requirements:

Use $lookup to combine learners and enrollments.

Match learner\_id in both collections.

Store matching records in enrollment\_details.

Display learner name and enrollment details using $project.

**Pipeline 2 – Enrollment-wise Learner Details**

Management wants to see each enrollment along with the corresponding learner information.

Requirements:

Start with the enrollments collection.

Use $lookup to combine it with the learners collection.

Match learner\_id in both collections.

Use $unwind to display learner details as individual documents.

Display enrollment ID, course name and learner name using $project.

&#x20;

















what all should be done by today

&#x20;

Capstone Sprint 1, Increment 3 - ADVANCED REPORTING.



Technology: SQL Server 2025 (joins, subqueries) + MongoDB 8.0 (aggregation pipeline, $lookup).



What trainees build: course utilisation, inactive-learner and trainer performance reports from SQL Server; feedback-sentiment and activity-summary reports from MongoDB.



Deliverable: advanced\_reports.sql + reports.js (aggregation pipelines).

&#x20;

please let me know once done , previous message is for our learning project we will discus this in th end focus on the task given and let me know once done

&#x20;

&#x20;

Sprint 1 – Development Increments

The objective of Sprint 1 is to develop the database layer and reporting functionality of the Training Management System using SQL Server 2025 and MongoDB 8.0.

Increment 1 – Database Design and Data Setup

Technology: SQL Server 2025 and MongoDB 8.0

In this increment, candidates need to design and create the database structure for the Training Management System.

SQL Server Tasks:

Create the TMS\_DB database.

Create the following tables:

Learner

Course

Trainer

Batch

Enrollment

Attendance

Assessment\_Score

Define appropriate columns and data types.

Apply primary keys and foreign keys.

Apply constraints such as NOT NULL, UNIQUE, CHECK and DEFAULT wherever required.

Insert sample records into all tables.

Establish relationships between the tables.

MongoDB Tasks:

Create the TMS\_DB database.

Create the following collections:

course\_content

learner\_feedback

activity\_log

Insert sample documents into each collection.

Understand and implement basic CRUD operations.

Deliverables:

schema.sql

seed\_data.sql

collections.js

seed\_data.js

Increment 2 – Basic Reporting Queries

Technology: SQL Server 2025 and MongoDB 8.0

In this increment, candidates need to develop basic reporting functionality using SQL queries and MongoDB operations.

SQL Server Tasks:

Retrieve learner enrollment details.

Display course-wise enrollment counts.

Generate attendance reports.

Calculate attendance percentages.

Generate trainer-wise batch summaries.

Generate learner assessment score reports.

Use SQL functions such as string, date and mathematical functions.

Use aggregate functions such as COUNT, SUM, AVG, MIN and MAX.

Apply GROUP BY and HAVING clauses.

Use INNER JOIN, LEFT JOIN, RIGHT JOIN and other required joins to combine information from multiple tables.

MongoDB Tasks:

Retrieve course content and learner feedback.

Filter documents using $match.

Group records using $group.

Sort results using $sort.

Select required fields using $project.

Combine information from collections using $lookup.

Use aggregation pipelines to generate basic reports.

Deliverable:

reports.sql

The MongoDB reporting queries should also be maintained in the relevant JavaScript file.

Increment 3 – Advanced Reporting

Technology: SQL Server 2025 (Joins and Subqueries) and MongoDB 8.0 (Aggregation Pipeline and $lookup)

In this increment, candidates need to build more advanced business reports to help management understand course utilisation, learner activity, trainer performance and learner feedback.

SQL Server Tasks:

Course Utilisation Report

Display course details and the number of batches conducted for each course.

Display total learner enrollments course-wise.

Identify courses that have no learner enrollments.

Use joins, GROUP BY, aggregate functions and subqueries.

Inactive Learner Report

Identify learners who have not enrolled in any course.

Identify learners who are enrolled but have no attendance records.

Display learner details and relevant enrollment information.

Use LEFT JOIN, NOT EXISTS and subqueries.

Trainer Performance Report

Display trainer details and the number of batches assigned to each trainer.

Calculate the total learners handled by each trainer.

Calculate average assessment scores for learners associated with each trainer.

Identify trainers whose average learner assessment score is above the overall average.

Use multiple joins, aggregate functions and subqueries.

MongoDB Tasks:

Feedback Sentiment Report

Analyse learner feedback using the learner\_feedback collection.

Calculate course-wise feedback counts and average ratings.

Categorise feedback ratings:

Rating 4–5: Positive

Rating 3: Neutral

Rating 1–2: Negative

Display the results course-wise using aggregation pipelines.

Activity Summary Report

Analyse learner activities using the activity\_log collection.

Group activities by learner and activity type.

Calculate the total number of activities performed by each learner.

Sort learners based on their activity counts.

Use $lookup to combine activity information with learner details.

Deliverables:

advanced\_reports.sql

reports.js

Final Sprint 1 Submission

At the end of Sprint 1, candidates must submit:

Database creation and table structure scripts.

SQL sample data insertion scripts.

MongoDB collection creation and sample data scripts.

Basic SQL reporting queries.

Advanced SQL reporting queries.

MongoDB aggregation pipelines for basic and advanced reports.

Important: All scripts must be executable. Candidates should test their queries, verify the output using sample data and maintain readable comments explaining the purpose of each report.

&#x20;



# 

# **DAY 8**



**AGENDA:**



**1) Querying Data by Subqueries contd..**

&#x20;

"Using Correlated Subqueries

Demo: Using Subqueries

Joins with subqueries

Joins with group by

Common Table Expressions (WITH) in SQL Server 2025

UPDATED: the MongoDB analogue for a CTE - a named intermediate $facet/$lookup stage kept readable with pipeline variables"

&#x20;

**2) Window Functions**

&#x20;

"ROW\_NUMBER, RANK, DENSE\_RANK

Partitioning Data with the OVER Clause

Real-world Reporting Use Cases"

&#x20;

**3) Transactions \& ACID Properties**

&#x20;

"ACID Principles

BEGIN TRAN, COMMIT, ROLLBACK, SAVEPOINT

Transaction Isolation Levels Overview

Autocommit behaviour in SQL Server 2025

UPDATED: MongoDB multi-document transactions (sessions) - when they are needed and their cost, versus SQL Server's native transaction model

Practical (capstone): the enroll-a-learner transaction - the seat count update and the enrollment insert must succeed or fail together, demonstrated with a rollback"









**MongoDB query:**

db.enrollments  .aggregate(\[{$lookup:{from:"learners",let:{learnerId:"$learner\_id"},pipeline:\[{$match:{$expr:{$eq:\["learner\_id","$$learnerId"]}}} ,{$project:{learner\_name:1,city:1}}],as:"learner\_details"}},{$project:{learner\_id:1,learner\_details:1}}])









##### **Training Assessment – Day 1 to Day 8**

##### **Project: Training Management System (TMS)**

##### **Total Questions: 50**

##### **Total Marks: 50**

##### **Duration: 60 Minutes**

##### **Instructions: Select the one correct answer for each question. Each question carries 1 mark.**

Day 1 – Problem Solving and Algorithms

Q1. Which algorithmic approach divides a problem into smaller subproblems, solves them independently and combines their results?

A. Greedy

**B. Divide and Conquer**

C. Brute Force

D. Linear Search

Q2. What is the time complexity of Linear Search in the worst case?

A. O(1)

B. O(log n)

**C. O(n)**

D. O(n²)

Q3. Which searching algorithm requires the input data to be sorted?

A. Linear Search

**B. Binary Search**

C. Sequential Search

D. Brute Force Search

Q4. Which data structure is most suitable for detecting duplicate enrollment IDs efficiently?

A. List

**B. Set**

C. Queue

D. Stack

Q5. Which algorithmic technique solves a problem by storing results of previously solved subproblems?

A. Greedy

B. Brute Force

**C. Dynamic Programming**

D. Linear Search

Q6. What is the average time complexity of Quick Sort?

A. O(n)

**B. O(n log n)**

C. O(n²)

D. O(log n)



Day 2 – Data Structures and Graph Algorithms

Q7. Which data structure follows the FIFO principle?

A. Stack

**B. Queue**

C. Tree

D. Set

Q8. Which data structure is commonly used in Breadth-First Search (BFS)?

A. Stack

**B. Queue**

C. Hash Table

D. Linked List

Q9. What is the main purpose of a HashMap?

A. Store elements in sorted order

**B. Store key-value pairs for efficient lookup**

C. Store elements using FIFO

D. Represent hierarchical data only

Q10. Which data structure is commonly used to represent a graph?

**A. Adjacency List**

B. Single Integer

C. String

D. Stack only

Q11. Which technique is useful for finding a pair of numbers that add up to a target in a sorted array?

**A. Two-Pointer Technique**

B. Binary Tree Traversal

C. Dynamic Programming only

D. Hashing only

Q12. What is the main purpose of a Sliding Window technique?

A. Sort an entire dataset

**B. Process a continuous portion of data efficiently**

C. Search only in a tree

D. Remove all duplicate records



Day 3 – Agile and Scrum

Q13. Who is accountable for maximizing product value in Scrum?

A. Scrum Master

**B. Product Owner**

C. Developer

D. Project Sponsor

Q14. What is the maximum duration of a Daily Scrum?

A. 10 minutes

**B. 15 minutes**

C. 30 minutes

D. 60 minutes

Q15. What does INVEST represent in Agile user stories?

**A. Independent, Negotiable, Valuable, Estimable, Small, Testable**

B. Integrated, Necessary, Verified, Estimated, Simple, Tested

C. Independent, New, Valuable, Easy, Small, Technical

D. Important, Negotiable, Verified, Effective, Simple, Trackable

Q16. Which Scrum event is used to inspect the Sprint outcome and adapt the Product Backlog?

A. Sprint Planning

B. Daily Scrum

**C. Sprint Review**

D. Sprint Retrospective

Q17. What is the purpose of the Definition of Done (DoD)?

A. Define the project budget

**B. Describe the quality criteria for a completed Increment**

C. Assign tasks to the Product Owner

D. Estimate project duration

Q18. What is the purpose of Planning Poker?

A. Assigning employee salaries

**B. Estimating the relative size of user stories**

C. Tracking attendance

D. Preparing test reports



Day 4 – Scrum Simulation and DevOps

Q19. What is the primary purpose of Sprint Planning?

A. Review the previous sprint only

**B. Define the Sprint Goal and plan the work**

C. Conduct employee interviews

D. Close the Product Backlog

Q20. What does CI stand for in CI/CD?

**A. Continuous Integration**

B. Code Inspection

C. Central Installation

D. Continuous Inspection

Q21. What should normally happen when automated tests fail in a CI pipeline?

A. Automatically deploy the code

B. Ignore the failures

**C. Stop the pipeline from progressing through the normal success path**

D. Delete the repository

Q22. What does a Sprint Burndown Chart show?

A. Employee attendance

**B. Remaining work during the sprint**

C. Project expenditure only

D. Number of developers

Q23. What is an impediment in Scrum?

A. A completed user story

**B. An obstacle preventing progress**

C. A new Product Owner

D. A sprint celebration



Day 5 – Database Fundamentals

Q24. Which of the following is a relational database management system?

A. MongoDB

**B. SQL Server**

C. Redis

D. Cassandra

Q25. Which SQL command is used to create a new table?

A. INSERT

B. UPDATE

**C. CREATE TABLE**

D. SELECT

Q26. What is the purpose of a Primary Key?

A. Allow duplicate records

**B. Uniquely identify each row**

C. Store only NULL values

D. Create database backups

Q27. Which normal form removes partial dependency on a composite candidate key?

A. 1NF

**B. 2NF**

C. 3NF

D. 4NF

Q28. Which SQL command removes all rows from a table without removing its table structure?

A. DROP

**B. TRUNCATE**

C. CREATE

D. ALTER

Q29. Which MongoDB command inserts multiple documents into a collection?

A. insertOne()

**B. insertMany()**

C. findOne()

D. updateOne()



Day 6 – SQL Functions, Grouping, Joins and MongoDB Aggregation

Q30. Which SQL aggregate function counts the number of records?

A. SUM()

B. AVG()

**C. COUNT()**

D. ROUND()

Q31. Which clause filters grouped records after aggregation?

A. WHERE

B. ORDER BY

**C. HAVING**

D. DISTINCT

Q32. Which JOIN returns matching records from both tables?

**A. INNER JOIN**

B. LEFT JOIN

C. RIGHT JOIN

D. CROSS JOIN

Q33. Which JOIN returns all records from the left table and matching records from the right table?

A. INNER JOIN

**B. LEFT JOIN**

C. CROSS JOIN

D. SELF JOIN

Q34. Which MongoDB aggregation stage filters documents?

A. $group

B. $sort

**C. $match**

D. $project

Q35. What is the purpose of MongoDB $lookup?

A. Delete documents

**B. Join data from another collection**

C. Sort documents

D. Rename a database



**Day 7 – Subqueries and Advanced Joins**

Q36. What is a subquery?

**A. A query inside another SQL query**

B. A database backup

C. A table constraint

D. A database user

Q37. Which operator checks whether a subquery returns at least one row?

A. LIKE

**B. EXISTS**

C. BETWEEN

D. ORDER BY

Q38. What is an equi join?

**A. A join using equality between columns**

B. A join without a condition

C. A join on unequal values only

D. A join that always returns every row

Q39. What is a self join?

A. Joining two databases

**B. Joining a table with itself**

C. Joining two unrelated servers

D. Joining only primary keys

Q40. What does the ALL operator mean in a comparison with a subquery?

**A. The condition must be true for every returned value**

B. The condition must be true for at least one returned value

C. The query returns all tables

D. The query ignores NULL values automatically



**Day 8 – Correlated Subqueries, CTEs, Window Functions and Transactions**

Q41. What makes a correlated subquery different from a normal subquery?

A. It always runs without an outer query

**B. It references a column from the outer query**

C. It cannot use WHERE

D. It always returns multiple rows

Q42. Which SQL keyword is used to define a Common Table Expression?

A. TEMP

B. VIEW

**C. WITH**

D. CREATE

Q43. Which window function assigns a unique sequential number to every row?

A. RANK()

B. DENSE\_RANK()

**C. ROW\_NUMBER()**

D. COUNT()

Q44. What is the difference between RANK() and DENSE\_RANK() when values are tied?

**A. RANK() leaves gaps; DENSE\_RANK() does not**

B. DENSE\_RANK() leaves gaps; RANK() does not

C. Both always assign unique ranks

D. Both remove duplicate rows

Q45. What is the purpose of PARTITION BY in a window function?

A. Delete duplicate records

**B. Divide rows into groups for separate calculations**

C. Create a new database

D. Commit a transaction

Q46. Which SQL command permanently saves the changes made within an explicit transaction?

A. ROLLBACK

B. DELETE

**C. COMMIT**

D. DROP

Q47. Which ACID property ensures that all operations in a transaction succeed together or fail together?

A. Consistency

**B. Atomicity**

C. Isolation

D. Durability

Q48. Which SQL command reverses uncommitted changes in a transaction?

A. COMMIT

**B. ROLLBACK**

C. UPDATE

D. GRANT

Q49. What does the READ COMMITTED isolation level prevent?

**A. Reading uncommitted changes made by other transactions**

B. Reading committed data

C. Inserting new records

D. Creating tables

Q50. In the TMS enrollment transaction, why should the seat update and enrollment INSERT be executed in the same transaction?

A. To make the SQL query shorter

**B. To ensure both operations succeed or both are rolled back**

C. To remove foreign keys

D. To avoid using a Primary Key









### **DAY 9:**

**Views**

&#x20;

**"NEW:**



**CREATE / ALTER / DROP VIEW**



**Simple vs complex views; updatable views and WITH CHECK OPTION**



**Why views are used - reporting simplification, security (hiding columns/rows), abstraction over schema change**



**Practical (capstone): vw\_learner\_progress, vw\_course\_utilization, vw\_trainer\_load - these same views are later read from Python through pyodbc**



**UPDATED: the MongoDB analogue - a saved aggregation pipeline exposed as a view via db.createView()"**

&#x20;

**Stored Procedures \& Stored Functions**

&#x20;

**"NEW:**



**Why stored programs exist - reuse, fewer round-trips, business rules close to the data, and the trade-offs**



**CREATE PROCEDURE, CREATE FUNCTION, parameters IN (default) / OUTPUT / INOUT-style via OUTPUT parameters**



**Variables (DECLARE), IF / CASE, WHILE loops inside routines**



**Error handling with TRY...CATCH and THROW/RAISERROR**



**Scalar functions vs table-valued functions vs procedures**



**Calling procedures from the client now and from Python via pyodbc cursor.execute('{CALL ...}') later**



**Practical (capstone): sp\_enroll\_learner (validates seat availability, inserts the enrollment and updates the seat count inside one transaction), sp\_generate\_batch\_report, fn\_attendance\_percentage"**

&#x20;

**Cursors**

&#x20;

**"NEW:**



**What a cursor is; row-by-row processing vs set-based SQL and when each is justified**



**DECLARE CURSOR, OPEN, FETCH NEXT FROM, CLOSE, DEALLOCATE and the @@FETCH\_STATUS loop**



**Cursor inside a stored procedure with a loop and an exit condition**



**Cursor pitfalls - performance cost, forgetting to close/deallocate, infinite loops**



**Practical (capstone): sp\_flag\_low\_attendance - a cursor walks every learner in a batch, computes attendance %, and inserts a counselling follow-up row for anyone below 75%"**













##### **TASK 1:**

##### 

##### 20 minutes to complete:

1\. Create vw\_course\_details showing Course ID, Course Name, Duration and Fee.

2\. Create vw\_trainer\_batches showing Trainer Name and Batch Name.

3\. Create vw\_learner\_enrollment showing learner, course and batch details.

4\. Alter one view to add another column.

5\. Execute all views and verify the results.



**Mongo DB view creation**



db.createView("vw\_course\_feedback","learner\_feedback",\[{$group:{\_id:"$course",total\_feedback:{$sum:1},average\_rating:{$avg:"$rating"}}},{$sort:{average\_rating:-1}}]);







\----- input parameters

&#x20;

CREATE OR ALTER PROCEDURE sp\_get\_learner\_by\_id

&#x20;   @Learner\_ID INT

AS

BEGIN

&#x20;   SELECT \*

&#x20;   FROM Learner

&#x20;   WHERE Learner\_ID = @Learner\_ID;

END;

GO

&#x20;

Execute:

&#x20;

EXEC sp\_get\_learner\_by\_id

&#x20;   @Learner\_ID = 101;

&#x20;

\---- output parameters

CREATE OR ALTER PROCEDURE sp\_get\_learner\_count

&#x20;   @Total INT OUTPUT

AS

BEGIN

&#x20;   SELECT @Total = COUNT(\*)

&#x20;   FROM Learner;

END;

GO

&#x20;

Execute:

&#x20;

DECLARE @Count INT;

&#x20;

EXEC sp\_get\_learner\_count

&#x20;   @Total = @Count OUTPUT;

&#x20;

SELECT @Count AS Total\_Learners;













###### **HOMEWORK**

When a learner enrolls in a batch:

Check whether the batch exists.

Check whether seats are available.

Decrease available seats.

Insert enrollment.

Commit both operations together.

Roll back if an operation fails.

&#x20;

cursor scenario:

Management wants to identify every learner whose attendance is below 75% and create a counselling follow-up record.

&#x20;

