#git config --global user.naim/email "name/email"
planes = {
'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche']
}

inscripciones = {
'F001': [14990, 30],
'F002': [22990, 10],
'F003': [39990, 0],
'F004': [35990, 6],
'F005': [159990, 2],
'F006': [18990, 15],
}

def leer_opcion():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("=====================================")

def cupos_tipo(tipo,planes_local,inscripciones_local): 
    contador_cupos=0
    for item in planes_local:
        if planes_local[item][1]==tipo.lower():
            contador_cupos+=inscripciones_local[item][1]
    if contador_cupos:
        print(f"Existen {contador_cupos} cupos disponibles para planes de tipo {tipo} ")
    else:
        print(f"No existen cupos disponibles para planes de tipo {tipo}. ")

def busqueda_precio(p_min,p_max,planes_local,inscripciones_local): #parametros validados en main, error=solicitar ambos, print("Debe ingresar valores enteros")
    planes_en_rango=[]
    for codigo in inscripciones_local:
        if p_min<=inscripciones_local[codigo][0]<=p_max and inscripciones_local[codigo][1]>0:
            planes_en_rango.append(
                f"{planes_local[codigo][0]}--{codigo}"
            )  
    if planes_en_rango:
        planes_en_rango.sort()
        print(f"Los planes encontrados son: {planes_en_rango}")
    else: print("No hay planes disponibles en ese rango de precio")

def buscar_codigo(target,inscripciones_local):
    for item in inscripciones_local:
        if item==target.upper(): #por logica llave de codigo siempre esta en upper
            return True
    else: return False

def actualizar_precio(codigo,nuevo_precio,inscripciones_local): #nuevo precio entero pos, validado en main,
    if buscar_codigo(codigo,inscripciones_local): #NO CAP SENS
        inscripciones_local[codigo.upper()][0]=nuevo_precio
        return True  #en main: print("Precio actualizado"")
    else:
        return False #en main: print("El código no existe")
     
def validar_codigo(codigo):
    if codigo.strip():
        return True
    else: return False

def validar_nombre(nombre):
    if nombre.strip():
        return True
    else: return False

def validar_tipo(tipo):
    if tipo.lower()=="mensual" or tipo=="trimestral" or tipo=="anual":
        return True
    else:
        return False
    
def validar_duracion(duracion):
    try:
        duracion=int(duracion)
    except:
        return False
    if duracion>0:
        return True
    else: return False

def booleano_acceso_piscina(respuesta):
    if respuesta=="s":
        return True
    elif respuesta=="n":
        return False

def es_s_o_n(respuesta):
    if respuesta.lower() in ["s","n"]:
        return True
    else: return False

def booleano_incluye_clases(respuesta):
    if respuesta=="s":
        return True
    elif respuesta=="n":
        return False

def validar_horario(horario):
    if horario.strip():
        return True
    else: return False

def validar_precio(precio):
    try:
        precio=int(precio)
    except:
        return False
    if precio>0:
        return True
    else: return False

def validar_cupos(cupos):
    try:
        cupos=int(cupos)
    except:
        return False
    if cupos>=0:
        return True
    else: return False

def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos,planes_local,inscripciones_local):
    if buscar_codigo(codigo,planes):
        return False #early return si se encuentra el codigo, main print("El código ya existe")
    planes_local[codigo.upper()]=[nombre,tipo.lower(),int(duracion),acceso_piscina,incluye_clases,horario.lower()]
    inscripciones_local[codigo.upper()]=[int(precio), int(cupos)]
    return True #main print("Plan agregado")

def eliminar_plan(codigo,planes_local,inscripciones_local):
    if not buscar_codigo(codigo,planes):
        return False #main 
    del planes_local[codigo]
    del inscripciones_local[codigo]
    return True #main print("Plan eliminado")

def elegir_opcion(min,max):
    while True:
        try:
            user_input=int(input("Ingrese opción: "))
        except: print(f"ERROR: debe ingresar un numero entre {min} y {max}")
        else:
            if min<=user_input<=max:
                return user_input
            else:
                print(f"ERROR: debe ingresar un numero entre {min} y {max}")

while True:
    leer_opcion()
    user_input=elegir_opcion(1,6)
    match user_input:
        case 1:
            while True:
                tipo=input("Ingrese tipo de plan a consultar: ")
                if tipo.lower() in ["mensual","trimestral","anual"]:
                    cupos_tipo(tipo,planes,inscripciones)
                    break
                else: print("ERROR: Debe ingresar 'Mensual', 'Trimestral' o 'Anual'")
        case 2:
            while True: #bloque precio minimo
                try:
                    p_min=int(input("Ingrese precio mínimo: "))
                except:
                    print("Debe ingresar valores enteros")
                else:
                    if p_min>=0:
                        break
                    else: print("Valor debe ser igual o mayor a 0")
            while True: #bloque precio maximo
                try:
                    p_max=int(input("Ingrese precio máximo: "))
                except:
                    print("Debe ingresar valores enteros")
                else:
                    if p_max>=0:
                        if p_max>=p_min:
                            break #todo ok
                        else: print("Precio máximo no puede ser menos al precio mínimo")
                    else: print("Valor debe ser igual o mayor a 0")
            busqueda_precio(p_min,p_max,planes,inscripciones)
        case 3:
            while True:
                codigo_target=input("Ingrese código del plan: ")
                nuevo_precio=input("Ingrese nuevo precio: ")
                if validar_precio(nuevo_precio): #valido que es int positivo
                    nuevo_precio=int(nuevo_precio) #pasar a int es safe
                    if actualizar_precio(codigo_target,nuevo_precio,inscripciones):
                        print("Precio actualizado")
                    else: print("El código no existe")
                else: print("El precio debe ser entero positivo")
                while True: #block para forzar que responda s o n 
                    repetir=input("¿Desea actualizar otro precio (s/n)?: ")
                    if es_s_o_n(repetir):
                        break
                    else: print("Ingrese 's' o 'n'")
                if repetir.lower()=="n":
                    break
                
        case 4:
            agregado=False
            while True: #loop solo para facilitar un break de error
                codigo=input("Ingrese código del plan: ")
                if not validar_codigo(codigo):
                    print("Codigo no puede estar en blanco")
                    break #break de error
                nombre=input("Ingrese nombre del plan: ")
                if not validar_nombre(nombre):
                    print("Nombre no puede estar en blanco")
                    break  #break de error
                tipo=input("Ingrese tipo (mensual/trimestral/anual): ") 
                if not validar_tipo(tipo):
                    print("ERROR: Debe ingresar 'Mensual', 'Trimestral' o 'Anual'")
                    break  #break de error
                duracion=input("Ingrese duración (meses): ")
                if not validar_duracion(duracion):
                    print("Debe ingresar un valor entero")
                    break 
                acceso_piscina=input("¿Incluye acceso a piscina? (s/n): ") 
                if not es_s_o_n(acceso_piscina) :
                    print("Ingrese 's' o 'n'")
                    break 
                incluye_clases=input("¿Incluye clases grupales? (s/n): ") 
                if not es_s_o_n(incluye_clases):
                    print("Ingrese 's' o 'n'")
                    break 
                horario=input("Ingrese horario: ")
                if not validar_horario(horario):
                    print("Debe ingresar un valor entero")
                    break
                precio=input("Ingrese precio: ")
                if not validar_precio(precio):
                    print("Debe ingresar un valor entero") 
                    break 
                cupos=input("Ingrese cupos: ") 
                if not validar_cupos(cupos): 
                    print("Debe ingresar un valor entero")
                    break 
                #si llegamos hasta aqui
                agregar_plan(codigo, nombre, tipo, duracion, booleano_acceso_piscina(acceso_piscina), booleano_incluye_clases(incluye_clases), horario, precio, cupos,planes,inscripciones)
                agregado=True
                print("Plan agregado")
                break
            if not agregado:
                print("Plan no agregado")
        case 5:
            target=input("Ingrese codigo del plan a eliminar: ")
            if buscar_codigo(target,inscripciones):
                eliminar_plan(target,planes,inscripciones)
                print("Plan eliminado")
            else:
                print("El código no existe")
        case 6:
            print("Programa finalizado.")
            exit()



                









            




