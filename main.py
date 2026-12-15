greeting = "Hello, world!"
print(greeting)

#kirjuta programm, mis küsib kasutajalt nime ja tervitab teda nimepidi.
#Algus
#Küsi kasutajalt eesnimi
#Salvesta väärtus muutujasse first_name
#väljastab tervitus: "Tere, <eesnimi>!"
#Lõpp

first_name = input("Sisesta oma eesnimi: ")
#print("Hello, " + first_name + "!")

#f-stringi kasutades
print(f"Tere, {first_name}!")

#tehke nii, et programm küsiks kasutajalt mitte ainult eesnime, vaid ka perekonnanime ning tervitaks teda nime ja perekonnanimega.
last_name = input("Sisesta oma perekonnanimi: ")
print(f"Tere, {first_name} {last_name}!")
