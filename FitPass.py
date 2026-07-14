planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],

}

inscripciones = {
    'F001': [14990, 30],
    'F002': [22990, 10],
    'F003': [39990, 0],
    'F004': [35990, 6],
    'F005': [159990, 2],
    'F006': [18990, 15],
}

def buscar_codigo(codigo, diccionario):
    for clave in diccionario:
        if clave.lower() == clave.lower():
            return clave
        return None

def cupos_tipo(tipo):
    total=0
    for codigo, datos in planes.items():
        if datos[1].lower() == datos.lower():
            total += inscripciones[codigo][1]
    print(f"El total de cupos disponibles es: {total}")


def actualizar_precio(codigo, nuevo_precio):
    clave=buscar_codigo(codigo, inscripciones)
    if clave is None:
        return False
    inscripciones[clave][0]=nuevo_precio
    return True
def validar_codigo(codigo):
    if not codigo.strip():
        return False
    return buscar_codigo(codigo, planes) is None

def validar_nombre(nombre):
    return bool(nombre.strip())


def busqueda_precio(p_min, p_max): 
    resultados =[]
    for codigo, datos in inscripciones.items():
        precio, cupos = datos
        if p_min<= precio <= p_max and cupos!=0:
            nombre = planes[codigo][0]
            resultados.append(f"{nombre} : {codigo}")
    resultados.sort()
    if resultados:
        print(f"Los planes encontrados son: {resultados}")
    else:
        ("No hay planes en rango de precio")

def validar_tipo(tipo):
   return tipo.lower() in ('mensual', 'trimestral', 'anual')

def acceso_piscina(valor):
    return valor.lower() in ('s', 'n')
    if valor == 's':
        return True
    else: 
        return False
    
def validar_duracion(duracion):
    return duracion <0

def incluye_clases(valor):
    return valor.lower() in ('s', 'n')
    if valor == 's':
        return True
    else: 
        return False
def validar_horario(horario):
       return bool(horario.strip())

def validar_cupos(cupos):
        return cupos >= 0

def validar_precio(precio):
    return precio >0
def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos):
    if buscar_codigo(codigo, planes) is not None:
        return False
    planes[codigo]= [nombre, tipo, duracion, acceso_piscina, incluye_clases, horario]
    inscripciones[codigo]=[cupos, precio]
    return True

def eliminar_plan(codigo):
    clave= buscar_codigo(codigo, planes)
    if clave is None:
        return False
    del planes[clave]
    del inscripciones[clave]
    return True

def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")

def principal():
    while True:
        mostrar_menu()
        opcion=input("Ingrese opcion: ")

        if opcion == "1":
            tipo = input("Ingrese tipo de plan a consultar: ")
            cupos_tipo(tipo)
        elif opcion =="2":
            while True:
                try:
                    p_min= int(input("Ingrese precio minimo: "))
                    p_max= int(input("Ingrese precio maximo: "))
                    if p_min < 0 or p_max < 0 or p_min > p_max:
                        print("debe ingresar valores enteros.")
                        continue
                    break
                except ValueError:
                    print("Debe de ingresar numero enteros.")
            busqueda_precio(p_min, p_max)
        elif opcion== "3":
            while True:
                codigo= input("Ingrese codigo del plan: ")
                try:
                    nuevo_precio= int(input("Ingrese nuevo precio: "))
                except ValueError:
                     print("Debe de ingresar numero enteros.")
                if actualizar_precio(codigo, nuevo_precio):
                     print("Precio actualizado")
                else: 
                    ("Codigo invalido")
                
                repetir= input("¿Desea repetir? (s/n):").lower()
                if repetir == 's':
                    continue
                else:
                    break
            
            
        elif opcion =="4":
            codigo = input("Ingrese el codigo de su plan: ")
            if not validar_codigo(codigo, tipo):
                print("Codigo invalido o ya existente")
                continue
            nombre = input("Ingrese nombre del plan: ")
            if not validar_nombre(nombre):
                continue
            tipo = input("Ingresa tipo de plan (mensual/trimestral/anual): ")
            if not validar_tipo(tipo):
                continue
            try:
                duracion=input("Ingrese duracion(meses): ")
            except ValueError:
                print("Duracion invalida")
                continue
            if not validar_duracion:
                continue
            acceso_piscina= input("Incluye acceso a piscina(s/n): ").lower()=='s'
            incluye_clases=input("Incluye clases(s/n): ").lower()=='s'
            horario = input("Ingrese horario: ")
            if not validar_horario(horario):
             print("Horario invalido")
             continue
            try:
                precio = int(input("Agregar el precio del plan: "))
            except ValueError:
                print("Ingrese precio valido")
            if not validar_precio(precio):
                print("Precio invalido")
                continue
            try:
                cupos=int(input("Ingrese cupos: "))
            except ValueError:
                print("Los cupos deben ser numero enteros")
                continue
            if not validar_cupos(cupos):
                continue
            if agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos):
                print("PLan agregado")
            else:print("El codigo ya existe")

        elif opcion == "5":
            codigo = input("Ingrese codigo de plan a eliminar: ")
            if eliminar_plan(codigo):
                print("Plan eliminado")
            else:
                print("Codigo no exite")
        elif opcion == "6":
            print("Programa finalizado")
            break
        else:
            print("Debe de ingresar opcion invalida")


principal()









