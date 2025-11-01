import random
def crear_baraja():
    """Esta es la fun que hace una baraja de 52 cartas sin palos, solo valores."""
    valores = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11] * 4
    random.shuffle(valores)
    return valores

def calcular_puntuacion(mano):
    """puntos totales y maneja los Ases (que valen 11 o 1)."""
    puntuacion = sum(mano)
    num_ases = mano.count(11)
## los ases valen 1 o 11 
    while puntuacion > 21 and num_ases > 0:
        puntuacion -= 10 
        num_ases -= 1
    return puntuacion

def repartir_carta(baraja, mano):
    """Dealer"""
    carta = baraja.pop()
    mano.append(carta)
    return carta

# Jugador pendejo

def juega_pendejo(baraja, mano_pendejo):
    print("Turno del Pendejo (Tu)")
    puntuacion = calcular_puntuacion(mano_pendejo)
    
#Siempre pide hasta tener 17 o más (fue lo que se me ocurrio, porque hay muchos parametros para 
# decir que alguien no sabe jugar)
    while puntuacion < 17:
        carta = repartir_carta(baraja,mano_pendejo)
        puntuacion = calcular_puntuacion(mano_pendejo)   
        print(f"El pndjo pide. Nueva carta: {carta}. Total: {puntuacion}")
        
    if puntuacion > 21:
        print(f"El pndjo se pasa de 21.Puntuacion final: {puntuacion}")
    else:
        print(f"El pendejo se planta. Puntuacion final: {puntuacion}")
    
    return puntuacion

# Jugador Inteligente (yo)

def juega_bn(baraja, mano_bn):
    print("Turno del segundo jugador")
    puntuacion = calcular_puntuacion(mano_bn)

    while puntuacion < 17:
        carta = repartir_carta(baraja, mano_bn)
        puntuacion = calcular_puntuacion(mano_bn)
        print(f"segundo jugadir pide. Nueva carta: {carta}. Total: {puntuacion}")
    
    if puntuacion > 21:
        print(f"segundo jugadir se pasa de 21. Puntuacion final: {puntuacion}")
    else:
        print(f"segundo jugadir se planta. Puntuacion final: {puntuacion}")

    return puntuacion
#juego

def jugar_21():
    print(" Repartiendo cartas")
    baraja = crear_baraja()
 
    mano_pendejo = []
    mano_bn = []

    repartir_carta(baraja, mano_pendejo)
    repartir_carta(baraja, mano_pendejo)
    #lo puse para que se repartan 2 a cada uno we
    repartir_carta(baraja, mano_bn)
    repartir_carta(baraja, mano_bn)

    print(f"Mano inicial del pendejo: {mano_pendejo} (Total: {calcular_puntuacion(mano_pendejo)})")
    print(f"Mano inicial del inteligente: {mano_pendejo} (Total: {calcular_puntuacion(mano_bn)})")

    # Turnos
    puntuacion_pendejo = juega_pendejo(baraja, mano_pendejo)
    print("-" * 25)
    puntuacion_bn = juega_bn(baraja, mano_bn)
    print("-" * 25)


    
    print(" RESULTADOS FINALES ")
    print(f"Pendejo: {puntuacion_pendejo} {mano_pendejo}")
    print(f"La mera verdura: {puntuacion_bn} {mano_bn}")

    ganadores = []

    if puntuacion_pendejo > 21 and puntuacion_bn <= 21:
        ganadores.append("Inteligente")
    
    # solo se pasa 1
    elif puntuacion_bn > 21 and puntuacion_pendejo <= 21:
        ganadores.append("Pendejo")
        
    # gana el que tenga la puntuación más alta
    elif puntuacion_pendejo <= 21 and puntuacion_bn <= 21:
        if puntuacion_pendejo > puntuacion_bn:
            ganadores.append("Pendejo")
        elif puntuacion_bn > puntuacion_pendejo:
            ganadores.append("Inteligente")
        else:
            ganadores.append("Empate") 
    #si los 2 se pasan   
    elif puntuacion_pendejo > 21 and puntuacion_bn > 21:
        print("Nadie gana")
        return

    if "Empate" in ganadores:
        print("EMPATE")
    elif ganadores:
        print(f"El GANADOR es: {', '.join(ganadores)}")

jugar_21()