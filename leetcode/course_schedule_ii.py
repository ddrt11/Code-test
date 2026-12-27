from collections import deque


class Solution:
    def findOrder(self, numCourses, prerequisites):
        # graph[i] 保存课程 i 学完后可以解锁的课程
        graph = [[] for _ in range(numCourses)]

        # indegree[i] 表示课程 i 的先修课程数量
        indegree = [0] * numCourses

        # 建立有向边：先修课程 b -> 当前课程 a
        for a, b in prerequisites:
            graph[b].append(a)
            indegree[a] += 1

        # 入度为 0 的课程可以先学习
        q = deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)

        # 保存合法的学习顺序
        order = []

        # BFS 拓扑排序
        while q:
            course = q.popleft()
            order.append(course)

            # 学完当前课程后，更新后续课程的入度
            for next_course in graph[course]:
                indegree[next_course] -= 1
                if indegree[next_course] == 0:
                    q.append(next_course)

        # 如果没有学完所有课程，说明存在环，返回空数组
        if len(order) != numCourses:
            return []

        return order


if __name__ == "__main__":
    s = Solution()
    print(s.findOrder(2, [[1, 0]]))
    print(s.findOrder(4, [[1, 0], [2, 0], [3, 1], [3, 2]]))
    print(s.findOrder(1, []))
