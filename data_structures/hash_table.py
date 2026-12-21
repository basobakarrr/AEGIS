class HashTable:

    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]

    # Menghitung posisi berdasarkan key
    def hash_function(self, key):
        return hash(key) % self.size

    # Menambahkan data
    def insert(self, key, value):
        index = self.hash_function(key)

        for item in self.table[index]:
            if item[0] == key:
                item[1] = value
                return

        self.table[index].append([key, value])

    # Mencari data berdasarkan key
    def search(self, key):
        index = self.hash_function(key)

        for item in self.table[index]:
            if item[0] == key:
                return item[1]

        return None

    # Menghapus data berdasarkan key
    def delete(self, key):
        index = self.hash_function(key)

        for item in self.table[index]:
            if item[0] == key:
                self.table[index].remove(item)
                return True

        return False

    # Menampilkan seluruh data
    def display(self):
        for index, bucket in enumerate(self.table):
            if bucket:
                print(index, ":", bucket)
