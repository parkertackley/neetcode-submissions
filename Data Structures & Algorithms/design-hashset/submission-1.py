class MyHashSet:

    def __init__(self):
        self.set = [0] * 31251  # 32 * 31251 = 1000032, 32 bit integers so we can set bit values to corresponding truth values

    def add(self, key: int) -> None:
        self.set[key // 32] |= (1 << (key % 32)) # [key // 32] gets the correct index in the set array, (1 << (key % 32)) gets the bit index

    def remove(self, key: int) -> None:
        self.set[key // 32] &= ~(1 << (key % 32))

    def contains(self, key: int) -> bool:
        return self.set[key // 32] & (1 << (key % 32)) != 0

# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)