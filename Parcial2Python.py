usuarios = []
tareas = []

def crear_usuario():
    print("\n--- Crear Usuario ---")
    id = input("ID del usuario: ")
    for u in usuarios:
        if u["id"] == id:
            print("Ya existe un usuario con ese ID.")
            return
    nombre = input("Nombre: ")
    contacto = input("Contacto (correo o teléfono): ")
    rol = input("Rol (Administrador / Empleado): ")
    usuarios.append({"id": id, "nombre": nombre, "contacto": contacto, "rol": rol})
    print("Usuario creado correctamente.")

def consultar_usuarios():
    print("\n--- Lista de Usuarios ---")
    if not usuarios:
        print("No hay usuarios registrados.")
    else:
        for u in usuarios:
            print(f"ID: {u['id']} | Nombre: {u['nombre']} | Rol: {u['rol']} | Contacto: {u['contacto']}")

def actualizar_usuario():
    print("\n--- Actualizar Usuario ---")
    id = input("Ingrese el ID del usuario a actualizar: ")
    for u in usuarios:
        if u["id"] == id:
            u["nombre"] = input("Nuevo nombre: ")
            u["contacto"] = input("Nuevo contacto: ")
            u["rol"] = input("Nuevo rol: ")
            print("Usuario actualizado correctamente.")
            return
    print("Usuario no encontrado.")

def eliminar_usuario():
    print("\n--- Eliminar Usuario ---")
    id = input("Ingrese el ID del usuario a eliminar: ")
    for u in usuarios:
        if u["id"] == id:
            usuarios.remove(u)
            print("Usuario eliminado correctamente.")
            return
    print("Usuario no encontrado.")

def crear_tarea():
    print("\n--- Crear Tarea ---")
    id_tarea = input("ID de la tarea: ")
    for t in tareas:
        if t["id"] == id_tarea:
            print("Ya existe una tarea con ese ID.")
            return
    usuario_id = input("ID del usuario asignado: ")
    if not any(u["id"] == usuario_id for u in usuarios):
        print("No existe un usuario con ese ID. No se puede asignar la tarea.")
        return
    titulo = input("Título o descripción: ")
    estado = input("Estado (pendiente / completada): ").lower()
    tareas.append({"id": id_tarea, "titulo": titulo, "estado": estado, "usuario_id": usuario_id})
    print("Tarea creada correctamente.")

def consultar_tareas():
    print("\n--- Consultar Tareas ---")
    if not tareas:
        print("No hay tareas registradas.")
        return
    print("1. Ver todas")
    print("2. Filtrar por estado")
    op = input("Seleccione una opción: ")
    if op == "1":
        for t in tareas:
            print(f"ID: {t['id']} | {t['titulo']} | Estado: {t['estado']} | Usuario: {t['usuario_id']}")
    elif op == "2":
        estado = input("Ingrese estado (pendiente/completada): ").lower()
        filtradas = [t for t in tareas if t["estado"] == estado]
        for t in filtradas:
            print(f"ID: {t['id']} | {t['titulo']} | Usuario: {t['usuario_id']}")
    else:
        print("Opción inválida.")

def actualizar_tarea():
    print("\n--- Actualizar Tarea ---")
    id_tarea = input("Ingrese el ID de la tarea a actualizar: ")
    for t in tareas:
        if t["id"] == id_tarea:
            t["titulo"] = input("Nuevo título: ")
            t["estado"] = input("Nuevo estado (pendiente/completada): ").lower()
            print("Tarea actualizada correctamente.")
            return
    print("Tarea no encontrada.")

def eliminar_tarea():
    print("\n--- Eliminar Tarea ---")
    id_tarea = input("Ingrese el ID de la tarea a eliminar: ")
    for t in tareas:
        if t["id"] == id_tarea:
            tareas.remove(t)
            print("Tarea eliminada correctamente.")
            return
    print("Tarea no encontrada.")

def tareas_por_usuario():
    print("\n--- Reporte: Tareas por Usuario ---")
    id = input("Ingrese el ID del usuario: ")
    tareas_usuario = [t for t in tareas if t["usuario_id"] == id]
    if not tareas_usuario:
        print("El usuario no tiene tareas asignadas.")
    else:
        for t in tareas_usuario:
            print(f"ID: {t['id']} | {t['titulo']} | Estado: {t['estado']}")

def total_tareas_por_estado():
    pendientes = sum(1 for t in tareas if t["estado"] == "pendiente")
    completadas = sum(1 for t in tareas if t["estado"] == "completada")
    print("\n--- Reporte: Total de Tareas por Estado ---")
    print(f"Pendientes: {pendientes}")
    print(f"Completadas: {completadas}")

def menu_usuarios():
    while True:
        print("\n--- MENÚ USUARIO ---")
        print("1. Crear Usuario")
        print("2. Consultar Usuarios")
        print("3. Actualizar Usuario")
        print("4. Eliminar Usuario")
        print("5. Volver al Menú Principal")
        op = input("Seleccione una opción: ")
        if op == "1": crear_usuario()
        elif op == "2": consultar_usuarios()
        elif op == "3": actualizar_usuario()
        elif op == "4": eliminar_usuario()
        elif op == "5": break
        else: print("Opción inválida.")

def menu_tareas():
    while True:
        print("\n--- MENÚ TAREAS ---")
        print("1. Crear Tarea")
        print("2. Consultar Tareas")
        print("3. Actualizar Tarea")
        print("4. Eliminar Tarea")
        print("5. Reporte: Tareas por Usuario")
        print("6. Reporte: Total de Tareas por Estado")
        print("7. Volver al Menú Principal")
        op = input("Seleccione una opción: ")
        if op == "1": crear_tarea()
        elif op == "2": consultar_tareas()
        elif op == "3": actualizar_tarea()
        elif op == "4": eliminar_tarea()
        elif op == "5": tareas_por_usuario()
        elif op == "6": total_tareas_por_estado()
        elif op == "7": break
        else: print("Opción inválida.")

def menu_principal():
    while True:
        print("\n=== SISTEMA DE CONTROL DE TAREAS ===")
        print("1. Menú Usuario")
        print("2. Menú Tareas")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1": menu_usuarios()
        elif opcion == "2": menu_tareas()
        elif opcion == "3":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida.")

menu_principal()
