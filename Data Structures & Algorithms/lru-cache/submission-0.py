class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.usage = []
        self.capacity = capacity

    def get(self, key: int) -> int:
        if key in self.cache:
            self.usage.remove(key)
            self.usage.append(key)
            return self.cache[key]
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key] = value
            self.usage.remove(key)
            self.usage.append(key)
        else:
            if len(self.cache) == self.capacity:
                lru = self.usage[0]
                del self.cache[lru]
                self.usage.remove(lru)
            self.cache[key]= value
            self.usage.append(key)