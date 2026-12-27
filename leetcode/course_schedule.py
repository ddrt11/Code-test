from collections import deque


class Solution:
    def canFinish(self, numCourses, prerequisites):
        # graph[i] 保存课程 i 学完后可以解锁的课程
        graph = [[] for _ in range(numCourses)]

        # indegree[i] 表示课程 i 的先修课程数量
        indegree = [0] * numCourses

        # 建立有向边：先修课程 b -> 当前课程 a
        for a, b in prerequisites:
            graph[b].append(a)
            indegree[a] += 1

        # 所有入度为 0 的课程都可以直接学习
        q = deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)

        # 记录已经完成的课程数量
        finished = 0

        # BFS 拓扑排序
        while q:
            course = q.popleft()
            finished += 1

            # 学完当前课程后，减少后续课程的入度
            for next_course in graph[course]:
                indegree[next_course] -= 1
                if indegree[next_course] == 0:
                    q.append(next_course)

        # 全部课程都能完成，说明不存在环
        return finished == numCourses


if __name__ == "__main__":
    s = Solution()
    print(s.canFinish(2, [[1, 0]]))
    print(s.canFinish(2, [[1, 0], [0, 1]]))
