from pulp import*
#from charpy import*

#Definizione modello => per soluzione ,massima o minima
Modello = LpProblem(name="ProjectSelection", sense=LpMaximize)

#Variabili
x1 = LpVariable(name="Tessuto 1", cat='Continuous')
x2 = LpVariable(name="Tessuto 2", cat='Continuous')

#Vincoli
Vincolo1 = ((28/35)*x1 + (7/21)*x2 <= 168, "Vincolo Lana")
Vincolo2 = ((7/35)*x1 + (14/21)*x2 <= 84, "Vincolo Cotone")
Vincolo3 = ((3/100)*x1 + (3/100)*x2 <= 42, "Vincolo Tempo")

Modello += Vincolo1
Modello += Vincolo2
Modello += Vincolo3

#Funzione obiettivo
FunzioneObiettivo = 20*x1+10*x2

Modello += FunzioneObiettivo
#Risolve il modello descritto
Modello.solve()

#Stampa risultato su terminale
print("Progetti: ")

for progetti in Modello.variables():
    print(f"{progetti.name}: {progetti.value()}")
print("Stima soluzione: ", Modello.objective.value())
