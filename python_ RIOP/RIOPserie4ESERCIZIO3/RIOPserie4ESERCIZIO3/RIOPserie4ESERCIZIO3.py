from pulp import*
#from charpy import*

#Definizione modello => per soluzione ,massima o minima
Modello = LpProblem(name="TrainSelection", sense=LpMaximize)

#Variabili
x1 = LpVariable(name="C1", cat='Continuous')
x2 = LpVariable(name="C2", cat='Continuous')

#Vincoli
Vincolo1=x1+x2<=750
Vincolo2=x1+2*x2<=1000
Vincolo3=x2<=400

Modello += Vincolo1
Modello += Vincolo2
Modello += Vincolo3


#Funzione obiettivo
FunzioneObiettivo = 12*x1+14*x2

Modello += FunzioneObiettivo
#Risolve il modello descritto
Modello.solve()

#Stampa risultato su terminale
print("Prodotti: ")

for prodotti in Modello.variables():
    print(f"{prodotti.name}: {prodotti.value()}")
print("Stima soluzione: ", Modello.objective.value())
