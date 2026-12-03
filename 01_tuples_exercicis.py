# 📝 Exercicis sobre tuples

# 1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.
ciutats=("tel aviv","murcia","villapene","pisos picados","aldea pitufo")
print(f"Segona ciutat: {ciutats[2]}")
print(f"Penúltima ciutat: {ciutats[-2]}")

# 2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.

numeros=(3,4,5,6,7,3,2)
print(f"El 3 apareix {numeros.count(3)} vegades")

# 3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.

numeros=(3,4,5,6,7,3,2)
def ordenar_tupla(tupla):
    return tuple(sorted(tupla)) 

print(f"Tupla ordenada: {ordenar_tupla(numeros)}")