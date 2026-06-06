import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
import pandas as pd

# ----- MODULO DE DATOS -----

def normalizar_pais(pais):
    mapeo = {
        "Mexico": "México",
        "Sudafrica": "Sudáfrica",
        "Rep. Checa": "República Checa",
        "Canada": "Canadá",
        "Haiti": "Haití",
        "Turquia": "Turquía",
        "Paises Bajos": "Países Bajos",
        "Japon": "Japón",
        "Tunez": "Túnez",
        "Belgica": "Bélgica",
        "Espana": "España",
        "Uzbekistan": "Uzbekistán",
        "Panama": "Panamá",
        "Iran": "Irán"
    }
    return mapeo.get(pais, pais)

def cargar_jugadores(ruta="convocatorias.json"):
    jugadores_por_equipo = {}
    if os.path.exists(ruta):
        with open(ruta, "r", encoding="utf-8") as f:
            data = json.load(f)
        for grupo in data.get("grupos", []):
            for sel in grupo.get("selecciones", []):
                pais = normalizar_pais(sel.get("seleccion", ""))
                jugadores = sel.get("jugadores", [])
                
                #Uso de sets para validar y eliminar duplicados
                set_jugadores = set()
                lista_final = []
                for j in jugadores:
                    if j not in set_jugadores:
                        set_jugadores.add(j)
                        lista_final.append(j)
                        
                jugadores_por_equipo[pais] = lista_final
    return jugadores_por_equipo

# Variable global para las convocatorias, cargará convocatorias.json si existe
jugadores_por_equipo_global = cargar_jugadores()

def inicializar_datos():
    equipos_por_grupo = {
        "Grupo A": ["México","Sudáfrica","Corea del Sur","República Checa"],
        "Grupo B": ["Canadá","Bosnia y Herzegovina","Qatar","Suiza"],
        "Grupo C": ["Brasil","Marruecos","Haití","Escocia"],
        "Grupo D": ["Estados Unidos","Paraguay","Australia","Turquía"],
        "Grupo E": ["Alemania","Curazao","Costa de Marfil","Ecuador"],
        "Grupo F": ["Países Bajos","Japón","Suecia","Túnez"],
        "Grupo G": ["Bélgica","Egipto","Irán","Nueva Zelanda"],
        "Grupo H": ["España","Cabo Verde","Arabia Saudita","Uruguay"],
        "Grupo I": ["Francia","Senegal","Irak","Noruega"],
        "Grupo J": ["Argentina","Argelia","Austria","Jordania"],
        "Grupo K": ["Portugal","RD de Congo","Uzbekistán","Colombia"],
        "Grupo L": ["Inglaterra","Croacia","Ghana","Panamá"]
    }
    
    partidos_config = {
        "Grupo A": [
            {"local": "México","visitante": "Sudáfrica","fecha": "Jueves 11 de junio — 14:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Corea del Sur","visitante": "República Checa","fecha": "Jueves 11 de junio — 21:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "República Checa","visitante": "Sudáfrica","fecha": "Jueves 18 de junio — 11:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "México","visitante": "Corea del Sur","fecha": "Jueves 18 de junio — 20:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Sudáfrica","visitante": "Corea del Sur","fecha": "Miércoles 24 de junio — 20:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "República Checa","visitante": "México","fecha": "Miércoles 24 de junio — 20:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False}
        ],
        "Grupo B": [
            {"local": "Canadá","visitante": "Bosnia y Herzegovina","fecha": "Viernes 12 de junio — 14:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Qatar","visitante": "Suiza","fecha": "Sábado 13 de junio — 14:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Suiza","visitante": "Bosnia y Herzegovina","fecha": "Jueves 18 de junio — 14:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Canadá","visitante": "Qatar","fecha": "Jueves 18 de junio — 17:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Suiza","visitante": "Canadá","fecha": "Miércoles 24 de junio — 14:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Bosnia y Herzegovina","visitante": "Qatar","fecha": "Miércoles 24 de junio — 14:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False}
        ],
        "Grupo C": [
            {"local": "Brasil","visitante": "Marruecos","fecha": "Sábado 13 de junio — 17:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Haití","visitante": "Escocia","fecha": "Sábado 13 de junio — 20:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Escocia","visitante": "Marruecos","fecha": "Viernes 19 de junio — 17:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Brasil","visitante": "Haití","fecha": "Viernes 19 de junio — 19:30 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Marruecos","visitante": "Haití","fecha": "Miércoles 24 de junio — 17:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Brasil","visitante": "Escocia","fecha": "Miércoles 24 de junio — 17:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False}
        ],
        "Grupo D": [
            {"local": "Estados Unidos","visitante": "Paraguay","fecha": "Viernes 12 de junio — 20:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Australia","visitante": "Turquía","fecha": "Sábado 13 de junio — 23:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Estados Unidos","visitante": "Australia","fecha": "Viernes 19 de junio — 14:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Turquía","visitante": "Paraguay","fecha": "Viernes 19 de junio — 22:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Paraguay","visitante": "Australia","fecha": "Jueves 25 de junio — 21:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Turquía","visitante": "Estados Unidos","fecha": "Jueves 25 de junio — 21:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False}
        ],
        "Grupo E": [
            {"local": "Alemania","visitante": "Curazao","fecha": "Domingo 14 de junio — 12:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Costa de Marfil","visitante": "Ecuador","fecha": "Domingo 14 de junio — 18:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Alemania","visitante": "Costa de Marfil","fecha": "Sábado 20 de junio — 15:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Ecuador","visitante": "Curazao","fecha": "Sábado 20 de junio — 21:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Curazao","visitante": "Costa de Marfil","fecha": "Jueves 25 de junio — 15:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Ecuador","visitante": "Alemania","fecha": "Jueves 25 de junio — 15:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False}
        ],
        "Grupo F": [
            {"local": "Países Bajos","visitante": "Japón","fecha": "Domingo 14 de junio — 15:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Suecia","visitante": "Túnez","fecha": "Domingo 14 de junio — 21:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Países Bajos","visitante": "Suecia","fecha": "Sábado 20 de junio — 12:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Túnez","visitante": "Japón","fecha": "Sábado 20 de junio — 23:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Japón","visitante": "Suecia","fecha": "Jueves 25 de junio — 18:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Túnez","visitante": "Países Bajos","fecha": "Jueves 25 de junio — 18:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False}
        ],
        "Grupo G": [
            {"local": "Bélgica","visitante": "Egipto","fecha": "Lunes 15 de junio — 14:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Irán","visitante": "Nueva Zelanda","fecha": "Lunes 15 de junio — 20:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Bélgica","visitante": "Irán","fecha": "Domingo 21 de junio — 14:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Nueva Zelanda","visitante": "Egipto","fecha": "Domingo 21 de junio — 20:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Egipto","visitante": "Irán","fecha": "Viernes 26 de junio — 22:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Nueva Zelanda","visitante": "Bélgica","fecha": "Viernes 26 de junio — 22:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False}
        ],
        "Grupo H": [
            {"local": "España","visitante": "Cabo Verde","fecha": "Lunes 15 de junio — 11:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Arabia Saudita","visitante": "Uruguay","fecha": "Lunes 15 de junio — 17:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "España","visitante": "Arabia Saudita","fecha": "Domingo 21 de junio — 11:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Uruguay","visitante": "Cabo Verde","fecha": "Domingo 21 de junio — 17:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Cabo Verde","visitante": "Arabia Saudita","fecha": "Viernes 26 de junio — 19:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Uruguay","visitante": "España","fecha": "Viernes 26 de junio — 19:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False}
        ],
        "Grupo I": [
            {"local": "Francia","visitante": "Senegal","fecha": "Martes 16 de junio — 14:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Irak","visitante": "Noruega","fecha": "Martes 16 de junio — 17:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Francia","visitante": "Irak","fecha": "Lunes 22 de junio — 16:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Noruega","visitante": "Senegal","fecha": "Lunes 22 de junio — 19:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Noruega","visitante": "Francia","fecha": "Viernes 26 de junio — 14:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Senegal","visitante": "Irak","fecha": "Viernes 26 de junio — 14:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False}
        ],
        "Grupo J": [
            {"local": "Argentina","visitante": "Argelia","fecha": "Martes 16 de junio — 20:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Austria","visitante": "Jordania","fecha": "Martes 16 de junio — 23:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Argentina","visitante": "Austria","fecha": "Lunes 22 de junio — 12:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Jordania","visitante": "Argelia","fecha": "Lunes 22 de junio — 22:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Argelia","visitante": "Austria","fecha": "Sábado 27 de junio — 20:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Jordania","visitante": "Argentina","fecha": "Sábado 27 de junio — 20:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False}
        ],
        "Grupo K": [
            {"local": "Portugal","visitante": "RD de Congo","fecha": "Miércoles 17 de junio — 12:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Uzbekistán","visitante": "Colombia","fecha": "Miércoles 17 de junio — 21:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Portugal","visitante": "Uzbekistán","fecha": "Martes 23 de junio — 12:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Colombia","visitante": "RD de Congo","fecha": "Martes 23 de junio — 21:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Colombia","visitante": "Portugal","fecha": "Sábado 27 de junio — 18:30 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "RD de Congo","visitante": "Uzbekistán","fecha": "Sábado 27 de junio — 18:30 (COL)","goles_local": None,"goles_visitante": None,"jugado": False}
        ],
        "Grupo L": [
            {"local": "Inglaterra","visitante": "Croacia","fecha": "Miércoles 17 de junio — 15:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Ghana","visitante": "Panamá","fecha": "Miércoles 17 de junio — 18:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Inglaterra","visitante": "Ghana","fecha": "Martes 23 de junio — 15:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Panamá","visitante": "Croacia","fecha": "Martes 23 de junio — 18:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Croacia","visitante": "Ghana","fecha": "Sábado 27 de junio — 16:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False},
            {"local": "Panamá","visitante": "Inglaterra","fecha": "Sábado 27 de junio — 16:00 (COL)","goles_local": None,"goles_visitante": None,"jugado": False}
        ]
    }
    
    grupos = {}
    
    for nombre_grupo, lista_equipos in equipos_por_grupo.items():
        diccionario_equipos = {}
        for equipo in lista_equipos:
            diccionario_equipos[equipo] = {
                "puntos": 0,
                "gf": 0,
                "gc": 0,
                "pg": 0,
                "pe": 0,
                "pp": 0
            }
        grupos[nombre_grupo] = {
            "equipos": diccionario_equipos,
            "partidos": partidos_config[nombre_grupo]
        }
        
    goleadores = {}
    eliminatorias = {
        "Dieciseisavos": [],
        "Octavos": [],
        "Cuartos": [],
        "Semifinales": [],
        "Tercer Puesto": [],
        "Final": [],
        "Podio": {
            "Campeón": None,
            "Subcampeón": None,
            "Tercer puesto": None,
            "Cuarto puesto": None
        }
    }
    
    return grupos, goleadores, eliminatorias


# ----- MODULO DE LOGICA -----

def calcular_diferencia_goles(equipo_stats):
    return equipo_stats["gf"] - equipo_stats["gc"]

def actualizar_estadisticas_partido(equipo_local, equipo_visitante, goles_local, goles_visitante, grupo_stats):
    grupo_stats[equipo_local]["gf"] += goles_local
    grupo_stats[equipo_local]["gc"] += goles_visitante
    
    grupo_stats[equipo_visitante]["gf"] += goles_visitante
    grupo_stats[equipo_visitante]["gc"] += goles_local
    
    if goles_local > goles_visitante:
        grupo_stats[equipo_local]["puntos"] += 3
        grupo_stats[equipo_local]["pg"] += 1
        grupo_stats[equipo_visitante]["pp"] += 1
    elif goles_local == goles_visitante:
        grupo_stats[equipo_local]["puntos"] += 1
        grupo_stats[equipo_local]["pe"] += 1
        grupo_stats[equipo_visitante]["puntos"] += 1
        grupo_stats[equipo_visitante]["pe"] += 1
    else:
        grupo_stats[equipo_visitante]["puntos"] += 3
        grupo_stats[equipo_visitante]["pg"] += 1
        grupo_stats[equipo_local]["pp"] += 1

def calcular_posiciones(grupo_equipos):
    lista_equipos = list(grupo_equipos.items())
    lista_equipos.sort(key=lambda x: (
        x[1]["puntos"],
        calcular_diferencia_goles(x[1]),
        x[1]["gf"]
    ), reverse=True)
    return lista_equipos

def registrar_goleador(nombre, seleccion, goles, diccionario_goleadores):
    if nombre not in jugadores_por_equipo_global.get(seleccion, []):
        raise ValueError(f"El jugador {nombre} no pertenece a {seleccion}.")
        
    llave = f"{nombre}|{seleccion}"
    if llave in diccionario_goleadores:
        diccionario_goleadores[llave]["goles"] += goles
    else:
        diccionario_goleadores[llave] = {
            "nombre": nombre,
            "seleccion": seleccion,
            "goles": goles
        }

def obtener_tabla_goleadores(diccionario_goleadores):
    lista = list(diccionario_goleadores.values())
    lista.sort(key=lambda x: x["goles"], reverse=True)
    return lista

def obtener_clasificados(grupos):
    clasificados = []
    terceros = []
    
    for nombre_grupo, datos_grupo in grupos.items():
        posiciones = calcular_posiciones(datos_grupo["equipos"])
        if len(posiciones) >= 2:
            clasificados.append({"grupo": nombre_grupo, "posicion": 1, "equipo": posiciones[0][0], "puntos": posiciones[0][1]["puntos"]})
            clasificados.append({"grupo": nombre_grupo, "posicion": 2, "equipo": posiciones[1][0], "puntos": posiciones[1][1]["puntos"]})
        if len(posiciones) >= 3:
            terceros.append({
                "grupo": nombre_grupo,
                "posicion": 3,
                "equipo": posiciones[2][0],
                "puntos": posiciones[2][1]["puntos"],
                "dg": calcular_diferencia_goles(posiciones[2][1]),
                "gf": posiciones[2][1]["gf"]
            })
            
    terceros.sort(key=lambda x: (x["puntos"], x["dg"], x["gf"]), reverse=True)
    mejores_terceros = terceros[:8]
    
    for mt in mejores_terceros:
        clasificados.append({
            "grupo": mt["grupo"],
            "posicion": "Mejor 3ro",
            "equipo": mt["equipo"],
            "puntos": mt["puntos"]
        })
        
    return clasificados

def grupos_completados(grupos):
    for datos_grupo in grupos.values():
        for p in datos_grupo["partidos"]:
            if not p.get("jugado", False):
                return False
    return True

def generar_cruces(lista_equipos):
    partidos = []
    for i in range(0, len(lista_equipos), 2):
        if i + 1 < len(lista_equipos):
            partidos.append({
                "local": lista_equipos[i],
                "visitante": lista_equipos[i+1],
                "goles_local": None,
                "goles_visitante": None,
                "penales_local": None,
                "penales_visitante": None,
                "jugado": False,
                "ganador": None,
                "perdedor": None
            })
    return partidos

def guardar_estado(grupos, goleadores, eliminatorias, ruta="torneo_guardado.json"):
    data = {
        "grupos": grupos,
        "goleadores": goleadores,
        "eliminatorias": eliminatorias
    }
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def cargar_estado(ruta="torneo_guardado.json"):
    if os.path.exists(ruta):
        with open(ruta, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data["grupos"], data["goleadores"], data["eliminatorias"]
    return None, None, None

# ----- MODULO DE INTERFAZ -----

estado_grupos = None
estado_goleadores = None
estado_eliminatorias = None
ventana_principal = None
notebook_principal = None
tabs_grupos = {}
tablas_posiciones = {}
tree_goleadores = None
tree_clasificados = None
tabs_eliminatorias = {}

def configurar_estilos():
    style = ttk.Style()
    try:
        style.theme_use('clam')
    except tk.TclError:
        pass
        
    bg_principal = "#121212"
    bg_secundario = "#222324"
    texto_claro = "#FFFFFF"
    tono_resalte = "#408A97"
    texto_oscuro = "#000000"
    
    style.configure(".", background=bg_principal, foreground=texto_claro, font=("Arial", 10))
    style.configure("TFrame", background=bg_principal)
    style.configure("TLabelframe", background=bg_principal, foreground=tono_resalte)
    style.configure("TLabelframe.Label", background=bg_principal, foreground=tono_resalte, font=("Arial", 11, "bold"))
    
    style.configure("TNotebook", background=bg_principal, borderwidth=0)
    style.configure("TNotebook.Tab", background=bg_secundario, foreground=texto_claro, padding=[10, 5], font=("Arial", 10, "bold"))
    style.map("TNotebook.Tab", background=[("selected", tono_resalte)], foreground=[("selected", texto_oscuro)])
    
    style.configure("Treeview", background=bg_secundario, fieldbackground=bg_secundario, foreground=texto_claro, rowheight=25, borderwidth=0)
    style.configure("Treeview.Heading", background=tono_resalte, foreground=texto_oscuro, font=("Arial", 10, "bold"))
    style.map("Treeview", background=[("selected", "#333333")])
    
    style.configure("TButton", background=tono_resalte, foreground=texto_oscuro, font=("Arial", 9, "bold"))
    style.map("TButton", background=[("active", "#50b2ca")])
    style.configure("TEntry", fieldbackground="#FFFFFF", foreground=texto_oscuro)
    style.configure("TCombobox", fieldbackground="#FFFFFF", foreground=texto_oscuro)

def iniciar_interfaz(root, grupos, goleadores, eliminatorias):
    global estado_grupos, estado_goleadores, estado_eliminatorias, ventana_principal, notebook_principal
    
    estado_grupos = grupos
    estado_goleadores = goleadores
    estado_eliminatorias = eliminatorias
    ventana_principal = root
    
    configurar_estilos()
    ventana_principal.title("Simulador Mundial FIFA 2026")
    ventana_principal.geometry("1000x700")
    ventana_principal.configure(bg="#121212")
    
    menubar = tk.Menu(ventana_principal)
    menu_archivo = tk.Menu(menubar, tearoff=0)
    
    menu_archivo.add_command(label="Cargar Convocatorias JSON...", command=accion_cargar_convocatorias)
    menu_archivo.add_separator()
    
    menu_archivo.add_command(label="Guardar Torneo", command=accion_guardar)
    menu_archivo.add_command(label="Guardar Torneo como...", command=accion_guardar_como)
    menu_archivo.add_separator()
    menu_archivo.add_command(label="Cargar Torneo", command=accion_cargar)
    menu_archivo.add_command(label="Abrir Torneo...", command=accion_abrir)
    menu_archivo.add_separator()
    menu_archivo.add_command(label="Salir", command=ventana_principal.quit)
    menubar.add_cascade(label="Archivo", menu=menu_archivo)
    ventana_principal.config(menu=menubar)
    
    notebook_principal = ttk.Notebook(ventana_principal)
    notebook_principal.pack(expand=True, fill='both', padx=10, pady=10)
    
    renderizar_todo()

def accion_cargar_convocatorias():
    archivo = filedialog.askopenfilename(
        filetypes=[("JSON files", "*.json")],
        title="Cargar Convocatorias"
    )
    if archivo:
        global jugadores_por_equipo_global
        try:
            jugadores_por_equipo_global = cargar_jugadores(archivo)
            messagebox.showinfo("Cargado", f"Las convocatorias se han cargado exitosamente desde:\n{archivo}")
        except Exception as e:
            messagebox.showerror("Error", f"Fallo al cargar convocatorias: {str(e)}")

def renderizar_todo():
    for tab in notebook_principal.tabs():
        notebook_principal.forget(tab)
        
    crear_pestanas_grupos()
    crear_pestana_goleadores()
    crear_pestana_clasificados()
    
    if grupos_completados(estado_grupos) and not estado_eliminatorias["Dieciseisavos"]:
        cl = obtener_clasificados(estado_grupos)
        equipos_clasificados = [c["equipo"] for c in cl]
        estado_eliminatorias["Dieciseisavos"] = generar_cruces(equipos_clasificados)
        
    crear_pestanas_eliminatorias()
    crear_pestana_estadisticas()

def accion_guardar():
    guardar_estado(estado_grupos, estado_goleadores, estado_eliminatorias)
    messagebox.showinfo("Guardado", "El torneo se ha guardado correctamente.")

def accion_guardar_como():
    archivo = filedialog.asksaveasfilename(
        defaultextension=".json",
        filetypes=[("JSON files", "*.json")],
        title="Guardar Torneo Como"
    )
    if archivo:
        guardar_estado(estado_grupos, estado_goleadores, estado_eliminatorias, ruta=archivo)
        messagebox.showinfo("Guardado", f"Torneo guardado en:\n{archivo}")

def accion_cargar():
    g, gol, elim = cargar_estado()
    if g is not None:
        global estado_grupos, estado_goleadores, estado_eliminatorias
        estado_grupos = g
        estado_goleadores = gol
        estado_eliminatorias = elim
        renderizar_todo()
        messagebox.showinfo("Cargado", "Torneo cargado correctamente.")
    else:
        messagebox.showerror("Error", "No se encontró torneo guardado.")

def accion_abrir():
    archivo = filedialog.askopenfilename(
        filetypes=[("JSON files", "*.json")],
        title="Abrir Torneo"
    )
    if archivo:
        g, gol, elim = cargar_estado(ruta=archivo)
        if g is not None:
            global estado_grupos, estado_goleadores, estado_eliminatorias
            estado_grupos = g
            estado_goleadores = gol
            estado_eliminatorias = elim
            renderizar_todo()
            messagebox.showinfo("Cargado", f"Torneo cargado desde:\n{archivo}")
        else:
            messagebox.showerror("Error", f"No se pudo cargar el torneo desde {archivo}.")

def crear_pestanas_grupos():
    global notebook_principal, tabs_grupos, tablas_posiciones
    
    for nombre_grupo, datos_grupo in estado_grupos.items():
        tab = ttk.Frame(notebook_principal)
        notebook_principal.add(tab, text=nombre_grupo)
        tabs_grupos[nombre_grupo] = tab
        
        frame_tabla = ttk.LabelFrame(tab, text=f"Tabla de Posiciones - {nombre_grupo}")
        frame_tabla.pack(fill='x', padx=10, pady=10)
        
        columnas = ("Pais", "Puntos", "GF", "GC", "DG", "PG", "PE", "PP")
        tree = ttk.Treeview(frame_tabla, columns=columnas, show='headings', height=4)
        for col in columnas:
            tree.heading(col, text=col)
            if col == "Pais":
                tree.column(col, width=150)
            else:
                tree.column(col, width=60, anchor='center')
        tree.pack(padx=10, pady=10, fill='x')
        tablas_posiciones[nombre_grupo] = tree
        
        frame_calendario = ttk.LabelFrame(tab, text="Calendario de Partidos y Resultados")
        frame_calendario.pack(fill='both', expand=True, padx=10, pady=10)
        
        canvas = tk.Canvas(frame_calendario, bg="#121212", highlightthickness=0)
        scrollbar = ttk.Scrollbar(frame_calendario, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind("<Configure>", lambda e, c=canvas: c.configure(scrollregion=c.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        for i, partido in enumerate(datos_grupo["partidos"]):
            f_partido = ttk.Frame(scrollable_frame)
            f_partido.pack(fill='x', pady=5, padx=5)
            
            lbl_fecha = ttk.Label(f_partido, text=partido.get("fecha", ""), width=30, anchor='w', font=("Arial", 9, "italic"))
            lbl_fecha.pack(side='left', padx=5)
            
            lbl_local = ttk.Label(f_partido, text=partido["local"], width=15, anchor='e')
            lbl_local.pack(side='left', padx=5)
            
            ent_gl = ttk.Entry(f_partido, width=5, justify='center')
            ent_gl.pack(side='left', padx=5)
            if partido["jugado"]:
                ent_gl.insert(0, str(partido["goles_local"]))
                ent_gl.config(state='disabled')
                
            ttk.Label(f_partido, text="-").pack(side='left')
            
            ent_gv = ttk.Entry(f_partido, width=5, justify='center')
            ent_gv.pack(side='left', padx=5)
            if partido["jugado"]:
                ent_gv.insert(0, str(partido["goles_visitante"]))
                ent_gv.config(state='disabled')
                
            lbl_visit = ttk.Label(f_partido, text=partido["visitante"], width=15, anchor='w')
            lbl_visit.pack(side='left', padx=5)
            
            btn_reg = ttk.Button(f_partido, text="Registrar")
            btn_reg.pack(side='left', padx=10)
            if partido["jugado"]:
                btn_reg.config(state='disabled')
            else:
                btn_reg.config(command=lambda g=nombre_grupo, l=partido["local"], v=partido["visitante"], el=ent_gl, ev=ent_gv, p=partido, b=btn_reg: registrar_resultado(g, l, v, el, ev, p, b))
            
        actualizar_tabla(nombre_grupo)

def crear_pestana_goleadores():
    global notebook_principal, tree_goleadores
    tab_goleadores = ttk.Frame(notebook_principal)
    notebook_principal.add(tab_goleadores, text="Goleadores")
    
    frame_tabla = ttk.LabelFrame(tab_goleadores, text="Tabla General de Goleadores")
    frame_tabla.pack(fill='both', expand=True, padx=10, pady=10)
    
    columnas = ("Jugador", "Selección", "Goles")
    tree_goleadores = ttk.Treeview(frame_tabla, columns=columnas, show='headings')
    for col in columnas:
        tree_goleadores.heading(col, text=col)
        if col == "Goles":
            tree_goleadores.column(col, width=80, anchor='center')
        else:
            tree_goleadores.column(col, width=200)
    tree_goleadores.pack(fill='both', expand=True, padx=10, pady=10)
    actualizar_tabla_goleadores()

def crear_pestana_clasificados():
    global notebook_principal, tree_clasificados
    tab_clasificados = ttk.Frame(notebook_principal)
    notebook_principal.add(tab_clasificados, text="Clasificados")
    
    frame_tabla = ttk.LabelFrame(tab_clasificados, text="Selecciones Clasificadas a la Siguiente Ronda")
    frame_tabla.pack(fill='both', expand=True, padx=10, pady=10)
    
    columnas = ("Grupo", "Posición", "País", "Puntos")
    tree_clasificados = ttk.Treeview(frame_tabla, columns=columnas, show='headings')
    for col in columnas:
        tree_clasificados.heading(col, text=col)
        tree_clasificados.column(col, anchor='center')
    tree_clasificados.pack(fill='both', expand=True, padx=10, pady=10)
    actualizar_tabla_clasificados()

def crear_pestanas_eliminatorias():
    fases = ["Dieciseisavos", "Octavos", "Cuartos", "Semifinales", "Tercer Puesto", "Final"]
    for fase in fases:
        tab = ttk.Frame(notebook_principal)
        notebook_principal.add(tab, text=fase)
        tabs_eliminatorias[fase] = tab
        
        # Muestra resultados finales si ya terminó el torneo
        if fase == "Final" and estado_eliminatorias["Podio"]["Campeón"]:
            frame_podio = ttk.LabelFrame(tab, text="Podio del Mundial")
            frame_podio.pack(fill='x', padx=10, pady=10)
            ttk.Label(frame_podio, text=f"Campeón: {estado_eliminatorias['Podio']['Campeón']}", font=("Arial", 12, "bold"), foreground="#FFD700").pack(anchor='w', padx=20, pady=2)
            ttk.Label(frame_podio, text=f"Subcampeón: {estado_eliminatorias['Podio']['Subcampeón']}", font=("Arial", 11, "bold"), foreground="#C0C0C0").pack(anchor='w', padx=20, pady=2)
            ttk.Label(frame_podio, text=f"Tercer Puesto: {estado_eliminatorias['Podio']['Tercer puesto']}", font=("Arial", 11, "bold"), foreground="#CD7F32").pack(anchor='w', padx=20, pady=2)
            ttk.Label(frame_podio, text=f"Cuarto Puesto: {estado_eliminatorias['Podio']['Cuarto puesto']}", font=("Arial", 10, "bold")).pack(anchor='w', padx=20, pady=2)

        lbl = ttk.LabelFrame(tab, text=f"Partidos de {fase}")
        lbl.pack(fill='both', expand=True, padx=10, pady=10)
        
        if not estado_eliminatorias[fase]:
            ttk.Label(lbl, text="Esperando clasificados para esta fase...").pack(pady=20)
        else:
            canvas = tk.Canvas(lbl, bg="#121212", highlightthickness=0)
            scrollbar = ttk.Scrollbar(lbl, orient="vertical", command=canvas.yview)
            sf = ttk.Frame(canvas)
            sf.bind("<Configure>", lambda e, c=canvas: c.configure(scrollregion=c.bbox("all")))
            canvas.create_window((0, 0), window=sf, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)
            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
            
            for p in estado_eliminatorias[fase]:
                fp = ttk.Frame(sf)
                fp.pack(fill='x', pady=5, padx=5)
                
                ttk.Label(fp, text=p["local"], width=15, anchor='e').pack(side='left', padx=5)
                
                egl = ttk.Entry(fp, width=5, justify='center')
                egl.pack(side='left', padx=5)
                
                ttk.Label(fp, text="-").pack(side='left')
                
                egv = ttk.Entry(fp, width=5, justify='center')
                egv.pack(side='left', padx=5)
                
                ttk.Label(fp, text=p["visitante"], width=15, anchor='w').pack(side='left', padx=5)
                
                ttk.Label(fp, text="Penales (si empate):", font=("Arial", 8)).pack(side='left', padx=5)
                
                epl = ttk.Entry(fp, width=3, justify='center')
                epl.pack(side='left', padx=2)
                ttk.Label(fp, text="-").pack(side='left')
                epv = ttk.Entry(fp, width=3, justify='center')
                epv.pack(side='left', padx=2)
                
                btn_reg = ttk.Button(fp, text="Registrar")
                btn_reg.pack(side='left', padx=10)
                
                if p["jugado"]:
                    egl.insert(0, str(p["goles_local"]))
                    egv.insert(0, str(p["goles_visitante"]))
                    if p["penales_local"] is not None:
                        epl.insert(0, str(p["penales_local"]))
                        epv.insert(0, str(p["penales_visitante"]))
                    
                    egl.config(state='disabled')
                    egv.config(state='disabled')
                    epl.config(state='disabled')
                    epv.config(state='disabled')
                    btn_reg.config(state='disabled')
                else:
                    btn_reg.config(command=lambda f=fase, po=p, el=egl, ev=egv, pl=epl, pv=epv, b=btn_reg: registrar_resultado_eliminatoria(f, po, el, ev, pl, pv, b))

def crear_pestana_estadisticas():
    tab = ttk.Frame(notebook_principal)
    notebook_principal.add(tab, text="Estadísticas del Mundial")
    
    btn_actualizar = ttk.Button(tab, text="Refrescar Estadísticas", command=lambda: mostrar_estadisticas(tab))
    btn_actualizar.pack(pady=10)
    
    mostrar_estadisticas(tab)

def mostrar_estadisticas(tab):
    for widget in tab.winfo_children():
        if isinstance(widget, ttk.LabelFrame):
            widget.destroy()
            
    frame_stats = ttk.LabelFrame(tab, text="Estadísticas Reales usando Pandas")
    frame_stats.pack(fill='both', expand=True, padx=10, pady=10)
    
    canvas = tk.Canvas(frame_stats, bg="#121212", highlightthickness=0)
    scrollbar = ttk.Scrollbar(frame_stats, orient="vertical", command=canvas.yview)
    sf = ttk.Frame(canvas)
    sf.bind("<Configure>", lambda e, c=canvas: c.configure(scrollregion=c.bbox("all")))
    canvas.create_window((0, 0), window=sf, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    
    if not estado_goleadores and not estado_grupos:
        ttk.Label(sf, text="Aún no hay datos suficientes para calcular.").pack(pady=10)
        return
        
    lista_goleadores = list(estado_goleadores.values())
    df_g = pd.DataFrame(lista_goleadores) if lista_goleadores else pd.DataFrame(columns=["nombre", "seleccion", "goles"])
    
    data_equipos = []
    partidos_totales = []
    
    for g, datos in estado_grupos.items():
        for eq, st in datos["equipos"].items():
            data_equipos.append({"equipo": eq, "gf": st["gf"], "gc": st["gc"], "pg": st["pg"], "pe": st["pe"], "pp": st["pp"], "pts": st["puntos"]})
        for p in datos["partidos"]:
            if p["jugado"]:
                partidos_totales.append(p)
                
    for fase in ["Dieciseisavos", "Octavos", "Cuartos", "Semifinales", "Tercer Puesto", "Final"]:
        partidos = estado_eliminatorias.get(fase, [])
        for p in partidos:
            if p["jugado"]:
                partidos_totales.append(p)
                # Sumamos goles para estadísticas globales de equipos
                l = p["local"]
                v = p["visitante"]
                for d in data_equipos:
                    if d["equipo"] == l:
                        d["gf"] += p["goles_local"]
                        d["gc"] += p["goles_visitante"]
                    elif d["equipo"] == v:
                        d["gf"] += p["goles_visitante"]
                        d["gc"] += p["goles_local"]
                
    df_eq = pd.DataFrame(data_equipos)
    df_partidos = pd.DataFrame(partidos_totales)
    
    # 1. Top 10 goleadores
    ttk.Label(sf, text="1. Top 10 goleadores", font=("Arial", 11, "bold"), foreground="#408A97").pack(anchor='w', padx=10, pady=(10, 2))
    tree_top_g = ttk.Treeview(sf, columns=("Jugador", "Selección", "Goles"), show='headings', height=10)
    for col in ("Jugador", "Selección", "Goles"):
        tree_top_g.heading(col, text=col)
        tree_top_g.column(col, width=150 if col != "Goles" else 80, anchor='center')
    tree_top_g.pack(fill='x', padx=10, pady=5)
    
    if not df_g.empty:
        top_g = df_g.sort_values(by="goles", ascending=False).head(10)
        for _, row in top_g.iterrows():
            tree_top_g.insert("", "end", values=(row["nombre"], row["seleccion"], row["goles"]))
            
    # 2. Selecciones con más goles anotados
    ttk.Label(sf, text="2. Selecciones con más goles anotados", font=("Arial", 11, "bold"), foreground="#408A97").pack(anchor='w', padx=10, pady=(15, 2))
    tree_top_eq = ttk.Treeview(sf, columns=("Selección", "Goles Totales"), show='headings', height=10)
    for col in ("Selección", "Goles Totales"):
        tree_top_eq.heading(col, text=col)
        tree_top_eq.column(col, anchor='center')
    tree_top_eq.pack(fill='x', padx=10, pady=5)
    
    if not df_eq.empty:
        eq_goles = df_eq.sort_values(by="gf", ascending=False)
        for _, row in eq_goles.iterrows():
            tree_top_eq.insert("", "end", values=(row["equipo"], row["gf"]))
            
    # 3. Ranking ofensivo y defensivo
    ttk.Label(sf, text="3. Ranking ofensivo y defensivo", font=("Arial", 11, "bold"), foreground="#408A97").pack(anchor='w', padx=10, pady=(15, 2))
    if not df_eq.empty:
        top_ofensivo = df_eq.sort_values(by="gf", ascending=False).iloc[0]
        top_defensivo = df_eq.sort_values(by="gc", ascending=True).iloc[0]
        ttk.Label(sf, text=f"• Selección con más goles a favor: {top_ofensivo['equipo']} ({top_ofensivo['gf']} goles)").pack(anchor='w', padx=20)
        ttk.Label(sf, text=f"• Selección con menos goles recibidos: {top_defensivo['equipo']} ({top_defensivo['gc']} goles)").pack(anchor='w', padx=20)
        
    # 4. Estadísticas generales del torneo
    ttk.Label(sf, text="4. Estadísticas generales del torneo", font=("Arial", 11, "bold"), foreground="#408A97").pack(anchor='w', padx=10, pady=(15, 2))
    if not df_eq.empty:
        total_goles = df_eq['gf'].sum()
        total_partidos = len(df_partidos) if not df_partidos.empty else 0
        promedio = round(total_goles / (total_partidos if total_partidos > 0 else 1), 2)
        
        partido_mas_goles = "N/A"
        if not df_partidos.empty:
            df_partidos["goles_totales"] = df_partidos["goles_local"] + df_partidos["goles_visitante"]
            p_max = df_partidos.sort_values(by="goles_totales", ascending=False).iloc[0]
            partido_mas_goles = f"{p_max['local']} {p_max['goles_local']} - {p_max['goles_visitante']} {p_max['visitante']}"
            empates = len(df_partidos[df_partidos["goles_local"] == df_partidos["goles_visitante"]])
        else:
            empates = 0
            
        max_victorias = df_eq.sort_values(by="pg", ascending=False).iloc[0]
        
        ttk.Label(sf, text=f"• Total de goles del torneo: {total_goles}").pack(anchor='w', padx=20)
        ttk.Label(sf, text=f"• Promedio de goles por partido: {promedio}").pack(anchor='w', padx=20)
        ttk.Label(sf, text=f"• Partido con más goles: {partido_mas_goles}").pack(anchor='w', padx=20)
        ttk.Label(sf, text=f"• Cantidad de empates: {empates}").pack(anchor='w', padx=20)
        ttk.Label(sf, text=f"• Selección con más victorias: {max_victorias['equipo']} ({max_victorias['pg']})").pack(anchor='w', padx=20, pady=(0, 20))


def actualizar_tabla(nombre_grupo):
    global tablas_posiciones, estado_grupos
    tree = tablas_posiciones[nombre_grupo]
    for item in tree.get_children():
        tree.delete(item)
        
    posiciones = calcular_posiciones(estado_grupos[nombre_grupo]["equipos"])
    
    for equipo, stats in posiciones:
        dg = calcular_diferencia_goles(stats)
        tree.insert("", "end", values=(
            equipo, stats["puntos"], stats["gf"], stats["gc"], dg,
            stats["pg"], stats["pe"], stats["pp"]
        ))

def actualizar_tabla_goleadores():
    global tree_goleadores, estado_goleadores
    if tree_goleadores:
        for item in tree_goleadores.get_children():
            tree_goleadores.delete(item)
            
        goleadores = obtener_tabla_goleadores(estado_goleadores)
        for datos in goleadores:
            tree_goleadores.insert("", "end", values=(datos["nombre"], datos["seleccion"], datos["goles"]))

def actualizar_tabla_clasificados():
    global tree_clasificados, estado_grupos
    if tree_clasificados:
        for item in tree_clasificados.get_children():
            tree_clasificados.delete(item)
            
        clasificados = obtener_clasificados(estado_grupos)
        for cl in clasificados:
            tree_clasificados.insert("", "end", values=(cl["grupo"], cl["posicion"], cl["equipo"], cl["puntos"]))

def registrar_resultado(grupo, local, visitante, ent_local, ent_visitante, partido_obj, btn_registrar):
    if partido_obj.get("jugado", False):
        messagebox.showwarning("Aviso", "Ya se disputó ese partido.")
        return

    try:
        goles_l = int(ent_local.get())
        goles_v = int(ent_visitante.get())
    except ValueError:
        messagebox.showerror("Error", "Debe ingresar números válidos para los goles.")
        return
        
    if goles_l < 0 or goles_v < 0:
        messagebox.showerror("Error", "Los goles no pueden ser negativos.")
        return
        
    partido_obj["goles_local"] = goles_l
    partido_obj["goles_visitante"] = goles_v
    partido_obj["jugado"] = True
    
    actualizar_estadisticas_partido(local, visitante, goles_l, goles_v, estado_grupos[grupo]["equipos"])
    
    actualizar_tabla(grupo)
    actualizar_tabla_clasificados()
    
    ent_local.config(state='disabled')
    ent_visitante.config(state='disabled')
    btn_registrar.config(state='disabled')
    
    if goles_l > 0 or goles_v > 0:
        abrir_ventana_goleadores(local, visitante, goles_l, goles_v)
        
    if grupos_completados(estado_grupos) and not estado_eliminatorias["Dieciseisavos"]:
        cl = obtener_clasificados(estado_grupos)
        equipos = [c["equipo"] for c in cl]
        estado_eliminatorias["Dieciseisavos"] = generar_cruces(equipos)
        renderizar_todo()
        messagebox.showinfo("Fase de Grupos Terminada", "¡Se han generado los cruces de Dieciseisavos!")
    else:
        messagebox.showinfo("Éxito", f"Resultado de {local} vs {visitante} registrado.")

def actualizar_podio():
    # Obtener el partido de la Final y el de Tercer Puesto
    partido_final = estado_eliminatorias["Final"][0] if estado_eliminatorias["Final"] else None
    partido_tercero = estado_eliminatorias["Tercer Puesto"][0] if estado_eliminatorias["Tercer Puesto"] else None
    
    if partido_final and partido_final["jugado"]:
        estado_eliminatorias["Podio"]["Campeón"] = partido_final["ganador"]
        estado_eliminatorias["Podio"]["Subcampeón"] = partido_final["perdedor"]
        
    if partido_tercero and partido_tercero["jugado"]:
        estado_eliminatorias["Podio"]["Tercer puesto"] = partido_tercero["ganador"]
        estado_eliminatorias["Podio"]["Cuarto puesto"] = partido_tercero["perdedor"]

def procesar_fase_eliminatoria(fase_actual):
    partidos = estado_eliminatorias[fase_actual]
    todos_jugados = all(p["jugado"] for p in partidos)
    if not todos_jugados:
        return
        
    if fase_actual in ["Final", "Tercer Puesto"]:
        actualizar_podio()
        renderizar_todo()
        return

    siguiente_fase = {
        "Dieciseisavos": "Octavos",
        "Octavos": "Cuartos",
        "Cuartos": "Semifinales",
        "Semifinales": "Final"
    }.get(fase_actual)
    
    if siguiente_fase:
        ganadores = [p["ganador"] for p in partidos]
        estado_eliminatorias[siguiente_fase] = generar_cruces(ganadores)
        
        if fase_actual == "Semifinales":
            perdedores = [p["perdedor"] for p in partidos]
            estado_eliminatorias["Tercer Puesto"] = generar_cruces(perdedores)
            
        renderizar_todo()
        messagebox.showinfo("Fase Completada", f"Se han generado los cruces de {siguiente_fase}.")

def registrar_resultado_eliminatoria(fase, partido_obj, egl, egv, epl, epv, btn):
    try:
        gl = int(egl.get())
        gv = int(egv.get())
    except ValueError:
        messagebox.showerror("Error", "Goles deben ser números.")
        return
        
    if gl < 0 or gv < 0:
        messagebox.showerror("Error", "Los goles no pueden ser negativos.")
        return
        
    pl, pv = None, None
    if gl == gv:
        try:
            pl = int(epl.get())
            pv = int(epv.get())
            if pl < 0 or pv < 0:
                messagebox.showerror("Error", "Los goles de penales no pueden ser negativos.")
                return
            if pl == pv:
                messagebox.showerror("Error", "En penales no puede haber empate.")
                return
        except ValueError:
            messagebox.showerror("Error", "Hay empate. Debe ingresar goles de penales válidos.")
            return
            
    partido_obj["goles_local"] = gl
    partido_obj["goles_visitante"] = gv
    partido_obj["penales_local"] = pl
    partido_obj["penales_visitante"] = pv
    partido_obj["jugado"] = True
    
    if gl > gv or (gl == gv and pl > pv):
        partido_obj["ganador"] = partido_obj["local"]
        partido_obj["perdedor"] = partido_obj["visitante"]
    else:
        partido_obj["ganador"] = partido_obj["visitante"]
        partido_obj["perdedor"] = partido_obj["local"]
        
    egl.config(state='disabled')
    egv.config(state='disabled')
    epl.config(state='disabled')
    epv.config(state='disabled')
    btn.config(state='disabled')
    
    if gl > 0 or gv > 0:
        abrir_ventana_goleadores(partido_obj["local"], partido_obj["visitante"], gl, gv)
        
    if fase == "Final":
        actualizar_podio()
        renderizar_todo()
        messagebox.showinfo("¡CAMPEÓN!", f"El campeón del mundo es: {estado_eliminatorias['Podio']['Campeón']}")
    else:
        messagebox.showinfo("Éxito", f"Avanza {partido_obj['ganador']}")
        procesar_fase_eliminatoria(fase)

def abrir_ventana_goleadores(local, visitante, goles_l, goles_v):
    win = tk.Toplevel(ventana_principal)
    win.title("Registrar Goleadores")
    win.geometry("400x400")
    win.configure(bg="#121212")
    
    win.transient(ventana_principal)
    win.grab_set()
    win.focus_force()
    
    ttk.Label(win, text="Ingrese los jugadores que anotaron", font=("Arial", 12, "bold")).pack(pady=10)
    
    frame_goles_container = ttk.Frame(win)
    frame_goles_container.pack(fill='both', expand=True, padx=10, pady=5)
    
    canvas = tk.Canvas(frame_goles_container, bg="#121212", highlightthickness=0)
    scrollbar = ttk.Scrollbar(frame_goles_container, orient="vertical", command=canvas.yview)
    frame_goles = ttk.Frame(canvas)
    
    frame_goles.bind("<Configure>", lambda e, c=canvas: c.configure(scrollregion=c.bbox("all")))
    canvas.create_window((0, 0), window=frame_goles, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    
    entradas_goleadores = []
    
    # Combobox READONLY
    if goles_l > 0:
        ttk.Label(frame_goles, text=f"Goles de {local}:", font=("Arial", 10, "bold")).pack(anchor='w', pady=5)
        jugadores_loc = jugadores_por_equipo_global.get(local, [])
        for i in range(goles_l):
            f = ttk.Frame(frame_goles)
            f.pack(fill='x', pady=2)
            ttk.Label(f, text=f"Gol {i+1}:").pack(side='left')
            combo = ttk.Combobox(f, values=jugadores_loc, width=25, state="readonly")
            combo.pack(side='left', padx=5)
            entradas_goleadores.append((combo, local))
            
    if goles_v > 0:
        ttk.Label(frame_goles, text=f"Goles de {visitante}:", font=("Arial", 10, "bold")).pack(anchor='w', pady=5)
        jugadores_vis = jugadores_por_equipo_global.get(visitante, [])
        for i in range(goles_v):
            f = ttk.Frame(frame_goles)
            f.pack(fill='x', pady=2)
            ttk.Label(f, text=f"Gol {i+1}:").pack(side='left')
            combo = ttk.Combobox(f, values=jugadores_vis, width=25, state="readonly")
            combo.pack(side='left', padx=5)
            entradas_goleadores.append((combo, visitante))
            
    def guardar_goleadores():
        for combo, equipo in entradas_goleadores:
            if not combo.get().strip():
                messagebox.showerror("Error", "Debes seleccionar a todos los goleadores.", parent=win)
                return
                
        # Validación extra con diccionarios
        try:
            for combo, equipo in entradas_goleadores:
                nombre = combo.get().strip()
                registrar_goleador(nombre, equipo, 1, estado_goleadores)
            actualizar_tabla_goleadores()
            win.destroy()
        except ValueError as e:
            messagebox.showerror("Error de Validación", str(e), parent=win)
        
    def prevenir_cierre():
        messagebox.showwarning("Atención", "Debes registrar a todos los goleadores antes de cerrar.", parent=win)
        
    win.protocol("WM_DELETE_WINDOW", prevenir_cierre)
    ttk.Button(win, text="Guardar", command=guardar_goleadores).pack(pady=10)


# ----- EJECUCION PRINCIPAL -----

def main():
    root = tk.Tk()
    grupos, goleadores, eliminatorias = inicializar_datos()
    iniciar_interfaz(root, grupos, goleadores, eliminatorias)
    root.mainloop()

if __name__ == "__main__":
    main()