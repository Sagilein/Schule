nachname = input("Nachname:")
vorname = input("Vorname:")
alter = int(input("Alter:"))
wohnort = input("Wohnort:")
lieblingsfarbe = input("Lieblingsfarbe:")
strich = "-"

print(f"""
    {strich*20}
    Name: {vorname} {nachname}
    Alter: {alter}
    Wohnort: {wohnort}
    Lieblignsfarbe: {lieblingsfarbe}
    {strich*20}
    """ )
