#Modulo/Funcion para calcular la clasificacion de compromiso
def clasificar_compromiso(duracion, clics):
    # Definir los umbrales para clasificar el compromiso
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"
def main():
    #matriz con al menos 5 sesiones : [ID del cliente, duracion (seg), Numero de clics]
    sesiones = [
        [101, 200, 10], #Alto
        [102, 45, 5],   #Bajo
        [103, 120, 6],  #Medio
        [104, 190, 2],  #Bajo
        [105, 180, 8]   #Alto
    ]
    print("===INFORME DE COMPROMISO DE SESIONES===\n")
    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        clasificacion = clasificar_compromiso(duracion, clics)
        print(f" ID Cliente: {id_cliente}: {clasificacion}")

if __name__ == "__main__":
    main()