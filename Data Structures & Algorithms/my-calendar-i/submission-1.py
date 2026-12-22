class Node:
    def __init__(self, L, R):
        self.left = None
        self.right = None
        self.L = L
        self.R = R

class MyCalendar:
    # 用 binary 檢查節點是否有 overlap
    def __init__(self):
        self.root = None

    def book(self, startTime: int, endTime: int) -> bool:
        def helper(node):
            if startTime >= node.R:
                if not node.right:
                    node.right = Node(startTime, endTime)
                    return True
                return helper(node.right)
            elif endTime <= node.L:
                if not node.left:
                    node.left = Node(startTime, endTime)
                    return True
                return helper(node.left)
            
            return False


        if not self.root:
            self.root = Node(startTime, endTime)
            return True
        return helper(self.root)


# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)