from pulp import*
#from charpy import*

#Definizione modello => per soluzione ,massima o minima
Modello = LpProblem(name="TrainSelection", sense=LpMaximize)

#Variabili
x1 = LpVariable(name="D", cat='Continuous')
x2 = LpVariable(name="F", cat='Continuous')

#Vincoli
Vincolo1=x1+3*x2<=12
Vincolo2=x1+2*x2<=10
Vincolo3=2*x1+3*x2<=21
Vincolo4=x1<=10
Vincolo5=x1<=9
Vincolo6=x1+x2<=9

Modello += Vincolo1
Modello += Vincolo2
Modello += Vincolo3
Modello += Vincolo4
Modello += Vincolo5
Modello += Vincolo6


#Funzione obiettivo
FunzioneObiettivo = 8000*x1+14000*x2

Modello += FunzioneObiettivo
#Risolve il modello descritto
Modello.solve()

#Stampa risultato su terminale
print("Treni: ")

for treni in Modello.variables():
    print(f"{treni.name}: {treni.value()}")
print("Stima soluzione: ", Modello.objective.value())
