password = input("ingresar contraseña")

tiene_numero = False
tiene_mayuscula = False

if len(password) < 8:
    print("la contraseña debe tener al menos 8 caracteres")

for caracter in password:
    if caracter.isdigit():
        tiene_numero = True
    if caracter.isupper():
        tiene_mayuscula = True

if not tiene_numero:
    print("La contraseña debe contener al menos un numero")

if not tiene_mayuscula: 
    print("La contraseña debe tener al menos una mayuscula")

if len(password) >= 8 and tiene_numero and tiene_mayuscula:
    print("contraseña valida")
else:
    print("Contraseña invalida")
