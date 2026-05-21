from functools import lru_cache
from time import time


class Fibonacci:
    def __init__(self):
        self.cache = {0 : 0, 1 : 1}
        self.ricorsioni = 0
        self.invocazioni_cache = 0

    def calcola_elemento(self,n):
        if n == 0:
            return 0
        elif n == 1:
            return 1

        else:
            return self.calcola_elemento(n-1) + self.calcola_elemento(n-2)

    def calcola_elemento_cache(self, n):
        # se ho gia la soluzione per questo n
        # la prendo dalla cache
        if self.cache.get(n) is not None:
            return self.cache[n]

        #altrimenti devo andare avanti con la ricorsione
        else:
            self.cache[n] = (self.calcola_elemento_cache(n-1) +
                             self.calcola_elemento_cache(n-2))
            return self.cache[n]


    @lru_cache(maxsize=None)
    def calcola_elemento_lru(self,n):
        if n == 0:
            return 0
        elif n == 1:
            return 1

        else:
            return self.calcola_elemento_lru(n-1) + self.calcola_elemento_lru(n-2)


if __name__ == "__main__":

    N = 60
    fib = Fibonacci()
    start = time()
    print(fib.calcola_elemento_lru(N))
    end = time()
    print(f"Elapsed time - recursion: {end - start}")