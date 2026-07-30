class Jar:
    def __init__(self, capacity =12):
        if not isinstance(capacity, int) or capacity < 0:
            raise ValueError("Capacity must be a non-negative integer.")

        self._capacity = capacity
        self._size = 0
    
    def __str__(self) -> str:
        return "🍪"* self.size
    

    def deposit(self, n):
        if self.size + n > self.capacity:
            raise ValueError("Jar is full")

        self._size += n

    def withdraw(self, n):
        if self.size<n:
            raise ValueError("Not enough cookies available in the jar to withdraw.")

        self._size -= n


    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size

def main():
    jar= Jar(10)
    jar.deposit(4)
    jar.withdraw(2)
    print(jar.capacity)
    print(jar.size)
    jar.deposit(8)
    jar.withdraw(7)
    print(jar.size)
    print(jar)


main()