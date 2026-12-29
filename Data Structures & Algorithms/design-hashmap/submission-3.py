class MyHashMap:

    def __init__(self):
        self.hashmap = [[] for _ in range(101)]

    def put(self, key: int, value: int) -> None:
        index = key % 100

        if self.hashmap[index] == []:
            self.hashmap[index].append([key, value])
            return

        items = self.hashmap[index]
        for item in items:
            if item[0] == key:
                item[1] = value
                return

        self.hashmap[index].append([key, value])

    def get(self, key: int) -> int:
        index = key % 100

        if self.hashmap[index] == []:
            return -1
        
        items = self.hashmap[index]
        for item in items:
            if item[0] == key:
                return item[1]

        return -1

    def remove(self, key: int) -> None:
        index = key % 100

        if self.hashmap[index] == []:
            return

        items = self.hashmap[index]
        for i, item in enumerate(items):
            if item[0] == key:
                del self.hashmap[index][i]
                return


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)