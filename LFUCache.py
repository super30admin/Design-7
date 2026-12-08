class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.freq = 1
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def add(self, node):
        # Add the node right after head, making it most recently used
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node
        self.size += 1

    def remove(self, node):
        # Disconnect the node from the list
        node.prev.next = node.next
        node.next.prev = node.prev
        self.size -= 1

    def remove_last(self):
        # Remove the least recently used node
        if self.size == 0:
            return None
        node = self.tail.prev
        self.remove(node)
        return node


class LFUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.nodes = {}
        self.freq_lists = {}
        self.min_freq = 0

    def update_frequency(self, node):
        old_freq = node.freq
        self.freq_lists[old_freq].remove(node)

        # If this was the last node at the minimum frequency, increase min_freq
        if old_freq == self.min_freq and self.freq_lists[old_freq].size == 0:
            self.min_freq += 1

        node.freq += 1

        if node.freq not in self.freq_lists:
            self.freq_lists[node.freq] = DoublyLinkedList()

        self.freq_lists[node.freq].add(node)

    def get(self, key: int) -> int:
        if key not in self.nodes:
            return -1

        node = self.nodes[key]

        # Every successful get increases the frequency
        self.update_frequency(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return

        if key in self.nodes:
            node = self.nodes[key]
            node.value = value
            self.update_frequency(node)
            return

        # Remove the least frequently used, least recently used key
        if len(self.nodes) == self.capacity:
            lfu_list = self.freq_lists[self.min_freq]
            removed = lfu_list.remove_last()
            del self.nodes[removed.key]

        # New keys always start with frequency 1
        node = Node(key, value)
        self.nodes[key] = node

        if 1 not in self.freq_lists:
            self.freq_lists[1] = DoublyLinkedList()

        self.freq_lists[1].add(node)
        self.min_freq = 1


# Time Complexity:
# get(): O(1) average - Hash map lookup and linked-list updates.
# put(): O(1) average - Hash map operations and linked-list updates.
#
# Space Complexity: O(capacity) - We store at most capacity nodes.

# When the cache is full, remove the key that was used the fewest times.

# If multiple keys have the same frequency, remove the least recently used one.
# We need three things:
# 1. Hash Map: Find a key quickly.
# 2. Frequency Map: Group keys by how often they are used.
# 3. Doubly Linked List: Track recently used keys within each frequency group.
# We also maintain min_freq to know which frequency group to evict from