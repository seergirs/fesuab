###
# EXERCICIS (for)
###

# Exercici 1: Imprimir números parells
# Imprimeix tots els números parells del 2 al 20 (inclosos) fent servir un bucle for.
for i in range(2, 21, 2):
    print(i)

# Exercici 2: Calcular la mitjana d'una llista
# Donada la llista de números següent:
# numeros = [10, 20, 30, 40, 50]
# Calcula la mitjana dels números fent servir un bucle for.

numeros = [10, 20, 30, 40, 50]
suma=0
for numero in numeros:
      suma+=numero
mitjana=suma/len(numeros)
print(f"La mitjana es {mitjana}")

# Exercici 3: Buscar el màxim d'una llista
# Donada la llista de números següent:
# numeros = [15, 5, 25, 10, 20]
# Troba el número màxim de la llista fent servir un bucle for.

numeros = [15, 5, 25, 10, 20]
maxim=0
for numero in numeros:
    if numero>maxim:
        numero=maxim
print(f"El {maxim} és el numero máxim")

# Exercici 4: Filtrar cadenes per longitud
# Donada la llista de paraules següent:
# paraules = ["casa", "arbre", "sol", "elefant", "lluna"]
# Crea una llista nova que contingui només les paraules amb més de 5 lletres
# fent servir un bucle for i list comprehension.

paraules = ["casa", "arbre", "sol", "elefant", "lluna"]
paraules5lletres= [paraula for paraula in paraules if len(paraula) > 5]
print(paraules5lletres)

# Exercici 5: Comptar paraules que comencen per una lletra
# Donada la llista de paraules següent:
# paraules = ["casa", "arbre", "sol", "elefant", "lluna", "cotxe"]
# Demana a l'usuari que introdueixi una lletra.
# Compta quantes paraules de la llista comencen per aquesta lletra (sense diferenciar majúscules/minúscules).

paraules = ["casa", "arbre", "sol", "elefant", "lluna", "cotxe"]
lletra=input("Introdueix una lletra: ").lower()
i=0
for paraula in paraules:
    if paraula.lower().startswith(lletra):  # Comparem en minúscules
        i+= 1
print(f"{i} paraules comencen per la lletra {lletra}")


# Exercici 6: Mesures de tensió d'un sensor
# Durant una prova s'han registrat les tensions següents (en volts):
# tensions = [4.8, 5.0, 5.1, 4.9, 5.2]
# Fent servir un bucle for, calcula la tensió mitjana i imprimeix-la.


tensions = [4.8, 5.0, 5.1, 4.9, 5.2]
suma=0
for tensio in tensions:
    tensio+=suma
tensiomitjana=suma/len(tensions)
print(f"La tensió mitjana es {tensiomitjana}")

# Exercici 7: Corrent en resistències
# En un circuit s'aplica una tensió de 12 V a aquestes resistències:
# resistencies = [100, 220, 470, 1000]
# Fent servir la llei d'Ohm (I = V / R) i un bucle for, calcula i imprimeix
# el corrent que circula per cada resistència, en ampers.

tensio=12
i=1
resistencies = [100, 220, 470, 1000]
for resistencia in resistencies:
    corrent=tensio/resistencia
    i+=1
    print(f"Resistencia {i}: {corrent:.2f}A")

# Exercici 8: Mostres que superen el llindar de soroll
# Un receptor ha mesurat aquests nivells de soroll (en dBm):
# nivells_soroll = [-92, -85, -78, -95, -81, -88]
# Compta, amb un bucle for, quantes mostres superen el llindar de -80 dBm
# (és a dir, tenen un valor més gran que -80) i imprimeix el resultat.

nivells_soroll = [-92, -85, -78, -95, -81, -88]
comptador=0
for mostra in nivells_soroll:
    if mostra>-80:
        comptador+=1
print(f"Hi ha {comptador} mostres que superen el llindar")

# Exercici 9: Càlcul de la taxa d'error de bits
# Compara els bits transmesos i rebuts:
# bits_transmesos = [1, 0, 1, 1, 0, 0, 1, 0]
# bits_rebuts =     [1, 0, 0, 1, 0, 1, 1, 0]
# Fent servir un bucle for i els índexs de les llistes, compta quants bits
# són diferents. Calcula i imprimeix la taxa d'error (bits diferents / total de bits).

bits_transmesos = [1, 0, 1, 1, 0, 0, 1, 0]
bits_rebuts = [1, 0, 0, 1, 0, 1, 1, 0]

bits_diferents = 0
for index in range(len(bits_transmesos)):
    if bits_transmesos[index] != bits_rebuts[index]:
        bits_diferents += 1

taxa_error = bits_diferents / len(bits_transmesos)
print(f"Bits diferents: {bits_diferents}")
print(f"Taxa d'error: {taxa_error:.2f}")

# Exercici 10: Període d'un senyal
# Donades les freqüències següents, en hertzs:
# frequencies = [50, 100, 500, 1000]
# Fent servir un bucle for, calcula el període de cada senyal amb la fórmula
# T = 1 / f i imprimeix cada freqüència amb el seu període en segons.

frequencies = [50, 100, 500, 1000]
for frequencia in frequencies:
    periode = 1 / frequencia
    print(f"Freqüència: {frequencia} Hz -> Període: {periode:.6f} s")
