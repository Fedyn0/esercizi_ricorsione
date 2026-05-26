import copy


class Xexpansion:
    def __init__(self):
        self.soluzioni = []
        self.soluzioni_list = []


    def calcola(self, input):
        self.soluzioni = []
        self._ricorsione("", input)

    def calcola_list(self, input):
        self.soluzioni_list = []
        self._ricorsione_list([], input)

    def _ricorsione_list(self, parzial:list, rimanenti:str):

        # parziale è la solzione parziale
        # rimanenti sono il resto dei caratteri da esaminare

        if len(rimanenti) == 0:
            #print(parziale)
            self.soluzioni_list.append(copy.deepcopy(parzial))

        else:

            for c in ["0", "1"]:
                parzial.append(c)
                self._ricorsione_list(parzial, rimanenti[1:])
                parzial.pop()
            else:
                parzial.append(rimanenti[0])
                self._ricorsione_list(parzial, rimanenti[1:])

    def _ricorsione(self, parziale:str, rimanenti:str):

        # parziale è la solzione parziale
        # rimanenti sono il resto dei caratteri da esaminare

        if len(rimanenti) == 0:
            #print(parziale)
            self.soluzioni.append(parziale)

        else:
            if rimanenti[0] == "X":
                self._ricorsione(parziale + "0", rimanenti [1:])
                self._ricorsione(parziale + "1", rimanenti[1:])
            else:
                self._ricorsione(parziale + rimanenti[0], rimanenti[1:])

def x_expansion2(input):
    soluzioni = []

    def ricorsione(parziale:str, rimanenti:str):

        # parziale è la solzione parziale
        # rimanenti sono il resto dei caratteri da esaminare

        if len(rimanenti) == 0:
            #print(parziale)
            soluzioni.append(parziale)

        else:
            if rimanenti[0] == "X":
                ricorsione(parziale + "0", rimanenti [1:])
                ricorsione(parziale + "1", rimanenti[1:])
            else:
                ricorsione(parziale + rimanenti[0], rimanenti[1:])

    ricorsione("", input)
    return soluzioni

if __name__ == '__main__':
    sequenza = "01X"
    xExp = Xexpansion()

    #metodo con soluzioni parziali rappresentate come stringhe
    xExp.calcola(sequenza)
    print(xExp.soluzioni)

    xExp.calcola_list(sequenza)
    print(xExp.soluzioni)
