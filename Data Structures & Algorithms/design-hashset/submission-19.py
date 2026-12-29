class MyHashSet:

    def __init__(self):
        self.hashset = [[] for _ in range(100)]

    def add(self, key: int) -> None:
        index = key % 100

        if key not in self.hashset[index]:
            self.hashset[index].append(key)

    def remove(self, key: int) -> None:
        index = key % 100

        if key in self.hashset[index]:
            self.hashset[index].remove(key)

    def contains(self, key: int) -> bool:
        return key in self.hashset[key % 100]


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)