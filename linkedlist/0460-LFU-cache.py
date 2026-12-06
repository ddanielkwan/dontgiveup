# Design and implement a data structure for a Least Frequently Used (LFU) cache.

# Implement the LFUCache class:

# LFUCache(int capacity) Initializes the object with the capacity of the data structure.
# int get(int key) Gets the value of the key if the key exists in the cache. Otherwise, returns -1.
# void put(int key, int value) Update the value of the key if present, or inserts the key if not already present. When the cache reaches its capacity, it should invalidate and remove the least frequently used key before inserting a new item. For this problem, when there is a tie (i.e., two or more keys with the same frequency), the least recently used key would be invalidated.
# To determine the least frequently used key, a use counter is maintained for each key in the cache. The key with the smallest use counter is the least frequently used key.

# When a key is first inserted into the cache, its use counter is set to 1 (due to the put operation). The use counter for a key in the cache is incremented either a get or put operation is called on it.

# The functions get and put must each run in O(1) average time complexity.

class ListNode:
    #node calss
    #store key:value , frequency, and pointers for linked list
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.freq = 1
        self.prev = None
        self.next = None

class LinkedList:

    def __init__(self):
        self.left = ListNode(0, 0)
        self.right = ListNode(0, 0)
        self.left.next = self.right
        self.right.prev = self.left
        self.size = 0
        #deque linked list

    def length(self):
        return self.size

    def pushRight(self, node):
        #add node to the right end of the linked list
        prev = self.right.prev
        prev.next = node
        node.prev = prev
        node.next = self.right
        self.right.prev = node
        self.size += 1

    def pop(self, node):
        prev, next = node.prev, node.next
        prev.next = next
        next.prev = prev
        node.prev = None
        node.next = None
        self.size -= 1

    def popLeft(self):
        if self.length() == 0:
            return None
        node = self.left.next
        self.pop(node)
        return node

class LFUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.lfuCnt = 0 #this is What is the lowest frequency currently in the cache
        self.nodeMap = {} # Map key -> node
        # Map frequency -> linkedlist of nodes
        #the value here is a linkedlist for lru
        # freq=1: [5,7,9] freq=2: [3,4] freq=3: [1]
        self.listMap = defaultdict(LinkedList)

    def counter(self, node):
        #updatges the frequency of the node and moves it to the appropriate linked list
        cnt = node.freq #get the freq first
        self.listMap[cnt].pop(node)
#         It checks two things:
# 1. Was the node's frequency equal to the minimum frequency in the cache?
# 2. After removing the node, is that frequency list now empty?
# If both are true, the minimum frequency increases.
        if cnt == self.lfuCnt and self.listMap[cnt].length() == 0:
            self.lfuCnt += 1
            # Great question. The reason we can safely do self.lfuCnt += 1 is
            #  because we know the node we just removed was the only 
            # node with the minimum frequency, and we're increasing that node's frequency by exactly 1.

        node.freq += 1
        self.listMap[node.freq].pushRight(node)


    def get(self, key: int) -> int:
        if key not in self.nodeMap:
            return -1
        node = self.nodeMap[key]
        self.counter(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if self.cap == 0:
            return

        if key in self.nodeMap:
            node = self.nodeMap[key]
            node.val = value
            self.counter(node)
            return

        if len(self.nodeMap) == self.cap:
            #left is least freq, right is most freq
            node = self.listMap[self.lfuCnt].popLeft()
            self.nodeMap.pop(node.key)

        node = ListNode(key, value)
        self.nodeMap[key] = node
        self.listMap[1].pushRight(node)
        self.lfuCnt = 1 #reset the lowest frequency to 1 for the new node