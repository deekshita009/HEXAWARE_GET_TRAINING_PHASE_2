from collections import deque
graph = {"Python Basics":["Advanced Python"],
        "Advanced Python": ["Machine Learning"],
        "SQL Basics": ["Data Analytics"],
        "Machine Learning":[],
        "Data Analytics":[]}
def bfs(graph, start):
    visited = (start)
    queue = deque([start])
    while queue:
        node = queue.popleft()
        print(node)
        for nbr in graph.get(node, []):
            if nbr not in visited:
                visited.add(nbr)
                queue.append(nbr)
bfs(graph, "SQL Basics")

def dfs(graph,node,visited=None):
    if visited is None:
        visited=set()
    
    if node is visited:
        return
    
    visited.add(node)
    print(node)
    for neighbour in graph.get(node,[]):
         dfs(graph,neighbour,visited)
         
dfs(graph,"SQL Basics")

def find_path(graph,start,target):
    queue=deque([(start,[start])])
    visited={start}
    while queue:
        node,path=queue.popleft()
        if node==target:
            return path 
        for neighbour in graph.get(node,[]):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append((neighbour,path+[neighbour]))
    return None
                
print(find_path(graph,"SQL Basics","Data Analytics"))


#task

from collections import deque

graph = {
    "Python Basics": ["Advanced Python"],
    "Advanced Python": ["Machine Learning"],
    "Machine Learning": ["Deep Learning"],
    "Deep Learning": [],
    "SQL Basics": ["Data Analytics"],
    "Data Analytics": ["Machine Learning"]
}


def bfs(graph, start):
    visited = set()
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            for neighbour in graph[node]:
                if neighbour not in visited:
                    queue.append(neighbour)


# DFS using recursion
def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()

    if start not in visited:
        print(start, end=" ")
        visited.add(start)

        for neighbour in graph[start]:
            dfs(graph, neighbour, visited)


# Cycle detection
def has_cycle(graph):
    visited = set()
    path = set()

    def dfs_cycle(node):
        if node in path:
            return True

        if node in visited:
            return False

        visited.add(node)
        path.add(node)

        for neighbour in graph[node]:
            if dfs_cycle(neighbour):
                return True

        path.remove(node)
        return False

    for node in graph:
        if dfs_cycle(node):
            return True

    return False


print("BFS:")
bfs(graph, "Python Basics")

print("\n\nDFS:")
dfs(graph, "Python Basics")

print("\n\nCycle Detection:")
print("Cycle exists" if has_cycle(graph) else "No cycle exists")
