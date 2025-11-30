import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from Etapa1.dto.departamento import Departamento
from Etapa1.dto.empleado import Empleado
from Etapa1.dto.gerente import Gerente
from Etapa1.dto.proyecto import Proyecto
from Etapa1.dto.registroTiempo import RegistroTiempo
from Etapa1.dao.departamento import DepartamentoDAO
from Etapa1.dao.empleado import EmpleadoDAO
from Etapa1.dao.proyecto import ProyectoDAO
from Etapa1.dao.registroTiempo import RegistroTiempoDAO

#FUNCIONES DE SUBMENÚS

def gestionar_departamentos(dao_depto):#submenú para gestionar departamentos
    while True:
        os.system("cls")
        print("\n" + "="*30)
        print("GESTIÓN DE DEPARTAMENTOS")
        print("="*30)
        print("1. Crear Departamento")
        print("2. Listar Departamentos")
        print("0. Volver al Menú Principal")
        print("="*30)
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            print("\nNuevo Departamento")
            nombre = input("Nombre del Departamento: ")
            try:
                id_gerente = input("ID del Gerente (Enter para ninguno): ")
                if id_gerente.strip() == "":
                    id_gerente = None
                else:
                    id_gerente = int(id_gerente)
                
                nuevo_depto = Departamento(nombre, id_gerente)
                if dao_depto.crear(nuevo_depto):
                    print("Departamento guardado exitosamente.")
                else:
                    print("Error al guardar el departamento.")
            except ValueError:
                print("Error: El ID del gerente debe ser un número.")
                
        elif opcion == "2":
            print("\nLista de Departamentos")
            lista = dao_depto.listar_todos()
            if not lista:
                print("No hay departamentos registrados.")
            for d in lista:
                nombre_gerente = d.get_nombre_gerente() if d.get_nombre_gerente() else "Sin Gerente"
                print(f"ID: {d.get_id_departamento()} | {d.get_nombre()} (Gerente: {nombre_gerente} [ID: {d.get_id_gerente() if d.get_id_gerente() else 'N/A'}])")
                
        elif opcion == "0":
            break
        else:
            print("Opción no válida.")
        
        input("\nPresione Enter para continuar...")

def gestionar_proyectos(dao_proy):#Submenú para gestionar proyectos
   
    while True:
        os.system("cls")
        print("\n" + "="*30)
        print("GESTIÓN DE PROYECTOS")
        print("="*30)
        print("1. Crear Proyecto")
        print("2. Listar Proyectos")
        print("0. Volver al Menú Principal")
        print("="*30)
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            print("\nNuevo Proyecto")
            nombre = input("Nombre del Proyecto: ")
            desc = input("Descripción: ")
            fecha = input("Fecha de Inicio (YYYY-MM-DD): ")
            
            nuevo_proy = Proyecto(nombre, desc, fecha)
            if dao_proy.crear(nuevo_proy):
                print("Proyecto creado exitosamente.")
                
        elif opcion == "2":
            print("\nProyectos Activos")
            lista = dao_proy.leer_todos()
            if not lista:
                print("No hay proyectos.")
            for p in lista:
                empleados_str = ", ".join([f"{e['nombre']} (ID: {e['id']})" for e in p.get_empleados_asignados()])
                if not empleados_str:
                    empleados_str = "Sin empleados asignados"
                print(f"ID: {p.get_id_proyecto()} | {p.get_nombre()} | Inicio: {p.get_fecha_inicio()}")
                print(f"   -> Empleados: {empleados_str}")
                
        elif opcion == "0":
            break
        else:
            print("Opción no válida.")
        
        input("\nPresione Enter para continuar...")

def gestionar_empleados(dao_emp):#Submenú para gestionar empleados
    while True:
        os.system("cls")
        print("\n" + "="*30)
        print("GESTIÓN DE EMPLEADOS")
        print("="*30)
        print("1. Registrar Empleado")
        print("2. Listar Empleados")
        print("3. Asignar Empleado a Proyecto")
        print("0. Volver al Menú Principal")
        print("="*30)
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            print("\nNuevo Empleado")
            print("Puede obtener el ID del departamento en el menú de departamentos")
            
            rut = input("RUT: ")
            nombre = input("Nombre: ")
            direccion = input("Dirección: ")
            fono = input("Teléfono: ")
            correo = input("Correo: ")
            fecha_cont = input("Fecha Contrato (YYYY-MM-DD): ")
            
            print("Rol:")
            print("1. Empleado")
            print("2. Gerente")
            rol_opcion = input("Seleccione rol (1/2): ")
            
            try:
                salario = float(input("Salario: "))
                id_depto = int(input("ID Departamento: "))         
                if rol_opcion == "2":
                    nuevo_emp = Gerente(rut, nombre, direccion, fono, correo, fecha_cont, salario, id_departamento=id_depto)
                else:
                    nuevo_emp = Empleado(rut, nombre, direccion, fono, correo, fecha_cont, salario, id_departamento=id_depto)
                
                if dao_emp.crear(nuevo_emp):
                    print("Empleado registrado exitosamente.")
            except ValueError:
                print("Error: Salario o ID deben ser números.")
                
        elif opcion == "2":
            print("\nListar Empleados")
            lista = dao_emp.leer_todos()
            if not lista:
                print("No hay empleados.")
            for e in lista:
                print(f"ID: {e.get_id_empleado()} | RUT: {e.get_rut()} | {e.get_nombre()} | Depto ID: {e.get_id_departamento()}")
                
        elif opcion == "3":
            print("\nAsignación de Proyectos")
            try:
                id_e = int(input("ID del Empleado: "))
                id_p = int(input("ID del Proyecto: "))
                
                if dao_emp.asignar_a_proyecto(id_e, id_p):
                    print("Se ha asignado el proyecto de manera exitosa.")
            except ValueError:
                print("Error: Los IDs deben ser números.")
                
        elif opcion == "0":
            break
        else:
            print("Opción no válida.")
        
        input("\nPresione Enter para continuar...")

def gestionar_tiempos(dao_tiempo):#Submenú para gestionar el registro de horas
    while True:
        os.system("cls")
        print("\n" + "="*30)
        print("GESTIÓN DE TIEMPOS")
        print("="*30)
        print("1. Registrar Horas")
        print("2. Listar Historial de Tiempos")
        print("0. Volver al Menú Principal")
        print("="*30)
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            print("\nRegistro de Horas")
            fecha = input("Fecha (YYYY-MM-DD): ")
            try:
                horas = int(input("Cantidad de horas: "))
                desc = input("Descripción de la tarea: ")
                id_e = int(input("ID Empleado: "))
                id_p = int(input("ID Proyecto: "))
                
                nuevo_tiempo = RegistroTiempo(fecha, horas, desc, id_e, id_p)
                if dao_tiempo.registrar_horas(nuevo_tiempo):
                    print("Horas registradas.")
            except ValueError:
                print("Error: Las IDs y las horas deben ser números.")
                
        elif opcion == "2":
            print("\nHistorial de Tiempos")
            lista = dao_tiempo.leer_todos()
            if not lista:
                print("No hay registros de tiempo.")
            for t in lista:
                print(f"Fecha: {t.get_fecha()} | Horas: {t.get_horas()} | Emp ID: {t.get_id_empleado()}")
                
        elif opcion == "0":
            break
        else:
            print("Opción no válida.")
        
        input("\nPresione Enter para continuar...")

def mostrar_menu_principal():
    os.system("cls")
    print("\n" + "="*40)
    print("   SISTEMA DE GESTIÓN ECOTECH")
    print("="*40)
    print("1. Gestionar Departamentos")
    print("2. Gestionar Proyectos")
    print("3. Gestionar Empleados")
    print("4. Gestionar Tiempos")
    print("0. Salir")
    print("="*40)

def main():
    os.system("cls")
    # Inicializamos los DAOs aquí para pasarlos a los submenús
    dao_depto = DepartamentoDAO()
    dao_proy = ProyectoDAO()
    dao_emp = EmpleadoDAO()
    dao_tiempo = RegistroTiempoDAO()

    while True:
        mostrar_menu_principal()
        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                gestionar_departamentos(dao_depto)
            elif opcion == "2":
                gestionar_proyectos(dao_proy)
            elif opcion == "3":
                gestionar_empleados(dao_emp)
            elif opcion == "4":
                gestionar_tiempos(dao_tiempo)
            elif opcion == "0":
                print("Cerrando sistema...")
                break
            else:
                print("Opción no válida, intente nuevamente.")
        except Exception as e:
            print(f"Error en el menú principal: {e}")

if __name__ == "__main__":
    main()

