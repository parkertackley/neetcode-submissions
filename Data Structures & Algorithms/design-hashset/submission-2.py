class ListNode:
    def __init__(self, key=-1, next=None):
        self.key, self.next = key, next
class MyHashSet:

    def __init__(self):
        self.bucket = [ListNode() for _ in range(1000)]

    def _prev(self, key):
        curr = self.bucket[key % len(self.bucket)]
        while curr.next and curr.next.key != key:
            curr = curr.next
        return curr

    def add(self, key: int) -> None:
        prev = self._prev(key)
        if not prev.next:
            prev.next = ListNode(key)

    def remove(self, key: int) -> None:
        prev = self._prev(key)
        if prev.next:
            prev.next = prev.next.next

    def contains(self, key: int) -> bool:
        prev = self._prev(key)
        return True if prev.next else False

# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)