
class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}

        # Dummy nodes
        self.left = Node()   # LRU
        self.right = Node()  # MRU

        self.left.next = self.right
        self.right.prev = self.left

    # Remove a node from the DLL
    def remove(self, node):
        p = node.prev
        n = node.next

        p.next = n
        n.prev = p

    # Insert node at MRU position
    def insert(self, node):
        p = self.right.prev

        p.next = node
        node.prev = p

        node.next = self.right
        self.right.prev = node

    def get(self, key: int) -> int:

        if key not in self.cache:
            return -1

        node = self.cache[key]

        # Move accessed node to MRU
        self.remove(node)
        self.insert(node)

        return node.val

    def put(self, key: int, value: int) -> None:

        # If key already exists, remove old node
        if key in self.cache:
            self.remove(self.cache[key])

        node = Node(key, value)
        self.cache[key] = node
        self.insert(node)

        # If capacity exceeded, remove LRU
        if len(self.cache) > self.cap:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]



# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)