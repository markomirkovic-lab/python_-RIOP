from pulp import*
#from charpy import*

#Definizione modello => per soluzione ,massima o minima
Modello = LpProblem(name="ProjectSelection", sense=LpMaximize)

#Variabili
x1 = LpVariable(name="Scelta 1", cat='Continuous', lowBound = 0)
x2 = LpVariable(name="Scelta 2", cat='Continuous', lowBound = 0)
x3 = LpVariable(name="Scelta 3", cat='Continuous', lowBound = 0)


#Vincoli
Vincolo1 = (20*x1 + 20*x2 + 30*x3 <= 1200, "Assemblaggio")
Vincolo2 = (45*x1 + 60*x2 + 50*x3 <= 1320, "Verniciatura")
Vincolo3 = (30*x1 + 20*x2 + 40*x3 <= 1080, "Controllo qualita")


Modello += Vincolo1
Modello += Vincolo2
Modello += Vincolo3

#Funzione obiettivo
FunzioneObiettivo = 75*x1 + 75*x2 + 160*x3 

Modello += FunzioneObiettivo
#Risolve il modello descritto
Modello.solve()

#Stampa risultato su terminale
print("Progetti: ")

for progetti in Modello.variables():
    print(f"{progetti.name}: {progetti.value()}")
print("Stima soluzione: ", Modello.objective.value())
