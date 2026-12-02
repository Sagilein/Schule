

java_kurs = {"Anna", "Bernd", "Klara", "David", "Eva"}
python_kurs = {"Bernd", "Gina", "Frank", "Hannah", "Eva"}



#mind. 1 kurs
#vereinigung = java_kurs.union(python_kurs)
vereinigung = java_kurs | python_kurs
print(vereinigung)


#beide kurse
#vereinsmenge = java_kurs.intersection(python_kurs)
vereinsmenge = java_kurs & python_kurs
print(vereinsmenge)


#schnittmenge wer war nur in java
#java_schnittmenge = java_kurs.difference(python_kurs)
java_schnittmenge = java_kurs - python_kurs
print(java_schnittmenge)


#schnittmenge wer war nur in python
#python_schnittmenge = python_kurs.difference(java_kurs)
python_schnittmenge = python_kurs - java_kurs
print(python_schnittmenge)

#iris hinzugefuegt
java_kurs.add("Iris")
print(java_kurs)


#eva entfernt
python_kurs.remove("Eva")
print(python_kurs)


if "Jochen" in python_kurs:
    python_kurs.remove("Jochen")



