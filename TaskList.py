tareas = []

nextId = 1

def menu_principal():
    print("TASKLIST:")
    print("1. Agregar Tarea")
    print("2. Listar Tarea")
    print("3. Marcar tarea realizada")
    print("4. Eliminar tarea")
    print("5. Salir")

def agregar_tarea():
    global nextId
    
    titulo = input("Titulo: ".strip())
    if not titulo:
        print("Título vacio, omitiendo tarea...")
        return
    tareas.append([nextId, titulo, False])
    nextId+=1
    print ("Tarea agregada")
    
def listar_tarea():
    if not tareas:
        print("NO hay tareas")    
        return
    print("\n ID| Estado | Titulo")
    
    for t in tareas:
        estado = "OK" if t[2] else "NOT"
        print (f"{t[0]:<3}  | {t[1]} | {estado}")

def marcar_tarea():
    if not tareas:
        print("NO hay tareas")    
        return
    
    try:
        tid = int(input("Id de la tarea a marcar como realizada").strip())
    except ValueError:
        print ("Id inválido")
        return
    
    for t in tareas:
        if t[0] == tid:
            t[2] = True
            print("Tarea realizada")
            return
    print ("No existe el Id")

def eliminar_tarea():
    if not tareas:
        print("NO hay tareas")    
        return
    
    try:
        tid = int(input("Id de la tarea que desea eliminar").strip())
    except ValueError:
        print ("Id inválido")
        return
    
    for i, t in enumerate(tareas):
        if t[0] == tid:
            del tareas[i]
            print ("Tarea eliminada")
            return
    print("No existe ese Id")
    
while (True):
    menu_principal()
        
    op = input("Digite la opción: ").strip()
    if op=="1":
        agregar_tarea()
    elif op=="2":
        listar_tarea()
    elif op=="3":
        marcar_tarea()
    elif op=="4":
        eliminar_tarea()
    elif op=="5":
        print("Hasta la próxima...")
        break
    else:
        print("Opción inválida")