class MinStack:
    def __init__(self):
        self.st = []
        self.min_st = []

    def push(self, val):
        self.st.append(val)
        if not self.min_st or val <= self.min_st[-1]:
            self.min_st.append(val)

    def pop(self):
        val = self.st.pop()
        if val == self.min_st[-1]:
            self.min_st.pop()

    def top(self):
        return self.st[-1]

    def getMin(self):
        return self.min_st[-1]

if __name__ == "__main__":
    obj = MinStack()
    obj.push(-2)
    obj.push(0)
    obj.push(-3)
    print(obj.getMin())
    obj.pop()
    print(obj.top())
    print(obj.getMin())
