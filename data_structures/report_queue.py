from collections import deque


class ReportQueue:

    def __init__(self):
        self.queue = deque()

    # Menambahkan laporan ke antrean
    def enqueue(self, report):
        self.queue.append(report)

    # Mengambil laporan paling depan
    def dequeue(self):
        if self.is_empty():
            return None

        return self.queue.popleft()

    # Melihat laporan paling depan
    def peek(self):
        if self.is_empty():
            return None

        return self.queue[0]

    # Memeriksa apakah antrean kosong
    def is_empty(self):
        return len(self.queue) == 0

    # Menghitung jumlah laporan
    def size(self):
        return len(self.queue)
