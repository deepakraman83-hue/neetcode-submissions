from collections import defaultdict


class Solution:
    def canFinish(self, numCourses: int, prereq: List[List[int]]) -> bool:
        g=defaultdict(list)
        for a,b in prereq:
            g[a].append(b)
        visited=0
        visiting=1
        unvisited=2
        states=[unvisited]* numCourses
        def dfs(node):
            state=states[node]
            if state==visited:
                return True
            elif state==visiting:
                return False
            states[node]=visiting
            for nei in g[node]:
                if not dfs(nei):
                    return False
            states[node]=visited
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True

#TIME: O(N+E) N is nodes,E is edge
#SPACE: O(N) we store entire graph,
