from pulp import*

Modello = LpProblem(name="Compilation ideale", sense=LpMaximize)

#Definizione delle variabili decisionali
x1= LpVariable(name="LoseYourself", cat='Binary')
x2= LpVariable(name="GnamGnam_Style", cat='Binary')
x3= LpVariable(name="Always", cat='Binary')
x4= LpVariable(name="Fall", cat='Binary')
x5= LpVariable(name="Welcome", cat='Binary')
x6= LpVariable(name="Imagine", cat='Binary')

#Definizione dei vincoli
VincoloDiCapacita = (200*x1+120*x2+190*x3+250*x4+220*x5+230*x6 <= 800, "Capacita")

Modello += VincoloDiCapacita

#Definizione della funzione obiettivo
FunzioneObiettivo =9*x1+5*x2+7*x3+9*x4+7*x5+8*x6

Modello += FunzioneObiettivo

Modello.solve()

print("Canzoni: ")
for canzone in Modello.variables():
    print(f"{canzone.name}: {canzone.value()}")

#Stampiamo il risultato della funzione obiettivo.
print ("L'indice di gradimento della compilation: ", Modello.objective.value())

leftSideConstraint = 200*x1+120*x2+190*x3+250*x4+220*x5+230*x6

#Stampiamo la memoria utilizzata per la creazione della compilation ideale
print("la memoria usata nel cd: ", leftSideConstraint.value(), "MB")

