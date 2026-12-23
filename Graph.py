graph = {"Python Basics":["Advanced Python"],
        "Advanced Python": ["Machine Learning"],
        "SQL Basics": ["Data Analytics"],
        "Machine Learning":[],
        "Data Analytics":[]}
print(graph)
print(graph["Python Basics"])
print("All courses: ")
courses = list(graph.keys())
for course in courses:
    print(course)
matrix = [[0,1,0,0,0],[0,0,0,1,0],[0,0,0,0,1],[0,0,0,0,0],[0,0,0,0,0]]
matrix1 = []
for i in courses:
    row = []
    for j in courses:
        if j in graph[i]:
            row.append(1)
        else:
            row.append(0)
    matrix1.append(row)

print("Adjacent matrix: ", matrix)
print("Adjacent matrix: ", matrix1)