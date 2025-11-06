from pulp import*

MathematicalModel = LpProblem(name="ProjectSelection", sense=LpMaximize)

# Definizione delle variabili decisionali.

x1 = LpVariable(name="Progetto1", cat='Binary')
x2 = LpVariable(name="Progetto2", cat='Binary')
x3 = LpVariable(name="Progetto3", cat='Binary')
x4 = LpVariable(name="Progetto4", cat='Binary')
x5 = LpVariable(name="Progetto5", cat='Binary')
x6 = LpVariable(name="Progetto6", cat='Binary')
x7 = LpVariable(name="Progetto7", cat='Binary')
x8 = LpVariable(name="Progetto8", cat='Binary')

# Vincoli

Constraint1 = (x1 + x2 + x3 >= 1, "Almeno un progetto sulle energie rinnovabili")
Constraint2 = (x5 + x6 <= 1, "Progetti AtPiq")
Constraint3 = (x2 + x4 <= 1, "EnergiePlus")
Constraint4 = (x3 + x7 <= 1, "FreieEnergie")
Constraint5 = (x1 == 1, "Selezione del progetto 1")
Constraint6 = (5*x1 + 75*x2 + 125*x3 + 250*x4 + 25*x5 + 327*x6 + 457*x7 + 250*x8 <= 1000, "budget constraint")


MathematicalModel += Constraint1
MathematicalModel += Constraint2
MathematicalModel += Constraint3
MathematicalModel += Constraint4
MathematicalModel += Constraint5
MathematicalModel += Constraint6


# Definizione della funzione obiettivo
FunzioneObiettivo = 55*x1 + 75*x2 + 85*x3 + 90*x4 + 67*x5 + 97*x6 + 98*x7 + 59*x8

MathematicalModel += FunzioneObiettivo

# chiamata il solver per la risoluzione del modello
MathematicalModel.solve()


print("Progetti: ")

# Grazie a questo ciclo for stampiamo il nome di ogni variabile decisionale con il rispettivo valore deciso dal solver.
for progetti in MathematicalModel.variables():
    print(f"{progetti.name}: {progetti.value()}")


# Stampiamo il risultato della funzione obiettivo.
print("La stima della soluzione è: ", MathematicalModel.objective.value())