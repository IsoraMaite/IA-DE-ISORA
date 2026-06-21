def iniciar():
    print("Hola, soy tu asistente de estudio")
    print("Puedo ayudarte con tareas, hábitos y motivación")
    print("Escribe 'salir' para terminar\n")

def procesar(mensaje):
    mensaje = mensaje.lower()

    if "hola" in mensaje:
        return "Hola, ¿en qué puedo ayudarte hoy?"
    elif "tarea" in mensaje:
        return "Divide tu tarea en partes pequeñas y empieza por la más fácil."
    elif "estudiar" in mensaje:
        return "Estudia en bloques de 25 minutos y descansa 5."
    elif "motivacion" in mensaje:
        return "La disciplina es más importante que la motivación."
    elif "estres" in mensaje:
        return "Respira profundo, organiza tus ideas y sigue paso a paso."
    elif "ia" in mensaje:
        return "La inteligencia artificial permite que las máquinas imiten el pensamiento humano."
    else:
        return "No estoy seguro, pero puedo ayudarte con estudio y tareas."

def consejos():
    print("\nConsejos de estudio:")
    print("- Evita distracciones")
    print("- Estudia todos los días un poco")
    print("- Duerme bien")
    print("- Repasa antes de dormir\n")

# PROGRAMA PRINCIPAL
iniciar()

while True:
    entrada = input("Tú: ")

    if entrada.lower() == "salir":
        print("Adiós, mucho éxito en tus estudios")
        break

    print("IA:", procesar(entrada))

    if "consejo" in entrada.lower():
        consejos()