respuesta = ""
cafe = ""

def step_6_to_8():
    print("\n 6. Agrega media taza de cafe en el molino")
    print("\n 7. Ajusta el set up del molino")
    print("\n 8. Enciende el molino y espera a que acabe")


while respuesta not in ["si", "no"]:
    respuesta = input("Hay café en la alacena? [Si/No]").strip().lower()
    if respuesta == 'si':
        print("\n 1. Levantate a prepararlo")
        print("\n 2. Camina a la cocina")
        print("\n 3. Abre la alacena")
        while cafe not in ["oaxaca", "tabasco", "otro"]:
            cafe = input ("\t De cual cafe hay? [Oaxaca/Tabasco/Otro]").strip().lower()
            if cafe in ("oaxaca", "tabasco"):
                print("Yay! Toca prensa francesa")
            else:
                print("\n Eso no estaba en el menu, conformate")
            print("\n 4. Sacalo de la alacena y cierrala")
            print("\n 5. Camina hacia el molino y revisalo")
            respuesta = ""
            while respuesta not in ["si", "no"]:
                respuesta = input ("\t Esta limpio? [Si/No]") .strip().lower()
                if respuesta == "si":
                    print("\t Que ordenada me pareces =)")
                    step_6_to_8()
                elif respuesta == 'no':
                    print("\t Ve a lavarlo pero ya! >,<")
                    step_6_to_8()
                else:
                    print("\n Esa no es una respuesta valida")
            if cafe in ("oaxaca","tabasco"): 
                print("\n 9. Revisa la prensa")
                respuesta = ""
                respuesta = input ("\t Esta limpia? [Si/No]") .strip().lower()
                if respuesta == "si":
                    print("\t Yei! trastes limpios")
                else:
                    print("\t De seguro tienes todo el monton de trastes sin lavar, lava!")
            else:
                print("\n 9. Revisa la cafetera")
                respuesta = ""
                respuesta = input ("\t Esta limpia? [Si/No]") .strip().lower()
                if respuesta == "si":
                    print("\t Yei! trastes limpios")
                else:
                    print("\t De seguro tienes todo el monton de trastes sin lavar, lava!")
            print("\n 10. Coloca el cafe en el el metodo elegido")
            print("\n 11. Espera unos minutos a que este listo")
            print("\n 12. Sirve y disfruta!")       
    elif respuesta == 'no':
        print("\n Mejor toma agua =(")
    else:
        print("\n Esa no es una respuesta valida")
