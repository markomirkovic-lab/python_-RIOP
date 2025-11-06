from pulp import*
from charpy import*

#Definizione modello => per soluzione ,assima o minima
Modello = LpProblem(name="ProjectSelection", sense=LpMaximize)

#Variabili
x1 = LpVariable(name="Progetto 1", cat='Binary')
x2 = LpVariable(name="Progetto 2", cat='Binary')
x3 = LpVariable(name="Progetto 3", cat='Binary')
x4 = LpVariable(name="Progetto 4", cat='Binary')
x5 = LpVariable(name="Progetto 5", cat='Binary')
x6 = LpVariable(name="Progetto 6", cat='Binary')
x7 = LpVariable(name="Progetto 7", cat='Binary')
x8 = LpVariable(name="Progetto 8", cat='Binary')

#Vincoli
Vincolo1 = (x1 + x2 + x3 >= 1, "Almeno un progetto energie rinnovabili")
Vincolo2 = (x5 + x6 <= 1, "AtPiq")
Vincolo3 = (x2 + x4 <= 1, "EnergiePlus")
Vincolo4 = (x3 + x7 <= 1, "FreieEnergie")
Vincolo5 = (x1 == 1, "Progetto 1 selezionato")
Vincolo6 = (5*x1 + 75*x2 + 125*x3 + 250*x4 + 25*x5 + 327*x6 + 457*x7 + 250*x8 <= 1000, "Definisci limiti budget")

Modello += Vincolo1
Modello += Vincolo2
Modello += Vincolo3
Modello += Vincolo4
Modello += Vincolo5
Modello += Vincolo6

#Funzione obiettivo
FunzioneObiettivo = 55*x1 + 75*x2 + 85*x3 + 90*x4 + 67*x5 + 97*x6 + 98*x7 + 59*x8

Modello += FunzioneObiettivo
#Risolve il modello descritto
Modello.solve()

#Stampa risultato su terminale
print("Progetti: ")

for progetti in Modello.variables():
    print(f"{progetti.name}: {progetti.value()}")
print("Stima soluzione: ", Modello.objective.value())
