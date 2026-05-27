import copy
import time


class QuadratoMagico():

    def __init__(self, N):
        self.N = N
        self.n_chiamate = 0
        self.n_soluzioni = 0
        self.soluzioni = []


    # soluzione del quadrato magico rappresentata da un vettore di N^2 elementi,
    # ogni elemento rappresenta una cella del quadrato ed il suo valore è
    # il numero che mettiamo nella cella

    def risolvi_quadrato(self):
        self.n_chiamate = 0
        self.n_soluzioni = 0
        self.soluzioni = []
        self._ricorsione([], set(range(1, self.N * self.N + 1)))

    def _ricorsione(self, parziale, rimanenti):
        self.n_chiamate += 1

        if len(parziale) == self.N * self.N:
            if self._is_valid(parziale):
                self.n_soluzioni += 1
                self.soluzioni.append(copy.deepcopy(parziale))
        else:
            for numero in rimanenti:
                # 1) aggiungere numero a parziale
                parziale.append(numero)
                if self._is_parziale_valid(parziale):
                    # 1bis) tolgo il numero appena inserito dai rimanenti
                    nuovi_rimanenti = copy.deepcopy(rimanenti)
                    nuovi_rimanenti.remove(numero)
                    # 2) andare avanti nella ricorsione
                    self._ricorsione(parziale, nuovi_rimanenti)
                    # 3) backtracking
                parziale.pop()

    def stampa_quadrato(self,soluzione):
        print("----------------")
        for riga in range(self.N):
            print(soluzione[riga*self.N:(riga+1)*self.N])
        print("----------------")

    def _is_parziale_valid(self, parziale) -> bool:
        numero_magico = self.N * (self.N * self.N + 1) / 2

        # 1) controllare le righe
        n_righe_completate = len(parziale) // self.N
        for id_riga in range(n_righe_completate):
            riga = parziale[id_riga * self.N :(id_riga + 1) * self.N]
            if sum(riga)!= numero_magico:
                return False
        # 2) controllare le colonne
        n_colonne_completate = max(len(parziale) - self.N * (self.N - 1), 0)
        for id_colonna in range(n_colonne_completate):
            colonna = parziale[id_colonna:: self.N]
            if sum(colonna) != numero_magico:
                return False
        #
        # # 3) controllare la diagonale 1
        # diagonale1 = potenziale_soluzione[:: self.N + 1]
        # if sum(diagonale1) != numero_magico:
        #     return False
        #
        # # 4) controllare la diagonale 2
        # somma = 0
        # for indice in range(self.N):
        #     somma += potenziale_soluzione[indice * self.N + (self.N - 1 - indice)]
        # if somma != numero_magico:
        #     return False
        #
        # 5) passati tutti i controlli, ritorniamo true
        return True

    def _is_valid(self, potenziale_soluzione) -> bool:
        numero_magico = self.N * (self.N * self.N + 1) / 2

        # 1) controllare le righe
        for id_riga in range(self.N):
            riga = potenziale_soluzione[id_riga * self.N :(id_riga + 1) * self.N]
            if sum(riga)!= numero_magico:
                return False
        # 2) controllare le colonne
        for id_colonna in range(self.N):
            colonna = potenziale_soluzione[id_colonna:: self.N]
            if sum(colonna) != numero_magico:
                return False

        # 3) controllare la diagonale 1
        diagonale1 = potenziale_soluzione[:: self.N + 1]
        if sum(diagonale1) != numero_magico:
            return False

        # 4) controllare la diagonale 2
        somma = 0
        for indice in range(self.N):
            somma += potenziale_soluzione[indice * self.N + (self.N - 1 - indice)]
        if somma != numero_magico:
            return False

        # 5) passati tutti i controlli, ritorniamo true
        return True


if __name__ == '__main__':
    qm = QuadratoMagico(3)
    start = time.time()
    qm.risolvi_quadrato()
    end = time.time()


    print(f"Chiamate effettuate = {qm.n_chiamate}")
    print(f"Soluzioni trovate = {qm.n_soluzioni}")
    print(f"Time: {end - start}")
    for soluzione in qm.soluzioni:
        qm.stampa_quadrato(soluzione)