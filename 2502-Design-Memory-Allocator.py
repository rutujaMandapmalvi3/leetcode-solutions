class Allocator:

    def __init__(self, n: int):
        self.memory = [0] * n
      # n = [0,0,0,0,0,0]

    def allocate(self, size: int, mID: int) -> int:
      # size = 2, i = 3
      #count = 2
      # i = 1
      # start = 1 - 2 + 1 = 0
      #memory = [3,3,0,0,0,0]
        count = 0

        for i in range(len(self.memory)):

            if self.memory[i] == 0:
                count += 1
            else:
                count = 0

            if count == size:
                start = i - size + 1

                for j in range(start, i + 1):
                    self.memory[j] = mID

                return start

        return -1

    def freeMemory(self, mID: int) -> int:
        count = 0

        for i in range(len(self.memory)):
            if self.memory[i] == mID:
                self.memory[i] = 0
                count += 1

        return count