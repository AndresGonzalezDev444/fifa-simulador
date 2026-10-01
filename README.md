# ⚽ FIFA World Cup 2026 Simulator

<p align="center">

**Simulador de la Copa Mundial FIFA 2026 desarrollado en Python**

<br>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge\&logo=python\&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-GUI-FF6F00?style=for-the-badge\&logo=python\&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Statistics-150458?style=for-the-badge\&logo=pandas\&logoColor=white)
![JSON](https://img.shields.io/badge/JSON-Data-000000?style=for-the-badge\&logo=json\&logoColor=white)
![FIFA](https://img.shields.io/badge/FIFA-World%20Cup%202026-0B5CAB?style=for-the-badge)

</p>

---

## 🏆 ¿Qué es este proyecto?

**FIFA World Cup 2026 Simulator** es una aplicación de escritorio desarrollada en **Python** que permite simular y administrar un torneo inspirado en la estructura de la **Copa Mundial FIFA 2026**.

El programa proporciona una interfaz gráfica donde es posible registrar los resultados de los partidos, actualizar automáticamente las tablas de posiciones, gestionar goleadores, determinar las selecciones clasificadas y avanzar progresivamente por las diferentes fases eliminatorias hasta obtener un campeón.

El proyecto fue desarrollado como ejercicio práctico de **programación, estructuras de datos, interfaces gráficas, manejo de archivos JSON y análisis de datos con Pandas**.

---

# 🎯 Objetivos

El proyecto busca poner en práctica diferentes conceptos de desarrollo de software:

* 🐍 Programación con Python.
* 🖥️ Desarrollo de interfaces gráficas con Tkinter.
* 📦 Organización de datos mediante diccionarios y listas.
* 📄 Lectura y escritura de archivos JSON.
* 💾 Persistencia del estado del torneo.
* 📊 Procesamiento de datos con Pandas.
* ⚽ Implementación de reglas de clasificación.
* 🏆 Gestión de fases eliminatorias.
* 🥅 Registro de goleadores.
* 🎲 Manejo de resultados y estadísticas.

---

# ✨ Características principales

## 🌎 Fase de grupos

El simulador contiene los **12 grupos (A-L)**, con cuatro selecciones por grupo.

Cada grupo dispone de:

* 📋 Tabla de posiciones.
* ⚽ Calendario de partidos.
* 🥅 Resultados.
* 📈 Goles a favor.
* 📉 Goles en contra.
* ➕ Diferencia de goles.
* 🏆 Partidos ganados.
* 🤝 Partidos empatados.
* ❌ Partidos perdidos.
* ⭐ Puntos.

La tabla se actualiza automáticamente al registrar cada resultado.

---

# 📊 Sistema de clasificación

La aplicación calcula automáticamente las posiciones de cada grupo utilizando:

```text
1. Puntos
2. Diferencia de goles
3. Goles a favor
```

Los equipos se ordenan utilizando estos criterios para determinar las posiciones del grupo.

Además, el sistema identifica los **mejores terceros** y los incorpora a la lista de clasificados para la siguiente fase.

---

# 🏟️ Fases eliminatorias

Una vez finalizada la fase de grupos, el programa genera automáticamente los cruces.

El torneo puede avanzar por:

```text
                    🏆 MUNDIAL
                       │
                ┌──────┴──────┐
                │ Fase grupos │
                └──────┬──────┘
                       │
                       ▼
                ⚔️ Dieciseisavos
                       │
                       ▼
                   ⚔️ Octavos
                       │
                       ▼
                   ⚔️ Cuartos
                       │
                       ▼
                 ⚔️ Semifinales
                    │       │
                    │       └─────────┐
                    ▼                 ▼
             🥉 Tercer puesto       🏆 Final
                    │                 │
                    └────────┬────────┘
                             ▼
                          🏆 Podio
```

Las fases contempladas en el programa son:

* ⚔️ Dieciseisavos
* ⚔️ Octavos
* ⚔️ Cuartos
* ⚔️ Semifinales
* 🥉 Tercer puesto
* 🏆 Final

La siguiente ronda se genera automáticamente a partir de los ganadores de la fase anterior.

---

# 🥅 Penales

En las fases eliminatorias, si un partido termina empatado, el programa permite introducir el resultado de los penales.

Por ejemplo:

```text
🇨🇴 Colombia      1 - 1      🇵🇹 Portugal

          Penales

🇨🇴 Colombia      4 - 3      🇵🇹 Portugal
```

El sistema valida que:

* Los goles sean números válidos.
* No existan goles negativos.
* Si existe empate, se registren los penales.
* El resultado de los penales no sea empate.

Posteriormente determina automáticamente quién avanza a la siguiente fase.

---

# ⚽ Sistema de goleadores

Cada vez que se registra un partido con goles, la aplicación permite introducir los jugadores responsables de cada anotación.

Los jugadores se seleccionan desde las convocatorias cargadas en `convocatorias.json`.

```text
⚽ Registrar Goleadores

🇨🇴 Colombia

Gol 1 → Jugador
Gol 2 → Jugador
Gol 3 → Jugador
```

El programa valida que el jugador seleccionado pertenezca realmente a la selección correspondiente.

Después se genera una tabla general:

| Jugador | Selección      | Goles |
| ------- | -------------- | ----: |
| Jugador | 🇨🇴 Colombia  |     3 |
| Jugador | 🇦🇷 Argentina |     2 |
| Jugador | 🇧🇷 Brasil    |     2 |

---

# 📈 Estadísticas del Mundial

El proyecto incorpora una sección de estadísticas utilizando **Pandas**.

Entre los datos calculados se encuentran:

* ⚽ Total de goles.
* 📊 Promedio de goles por partido.
* 🔥 Partido con mayor cantidad de goles.
* 🤝 Cantidad de empates.
* 🏆 Selección con más victorias.

Estas estadísticas se generan a partir de los datos registrados durante el torneo.

---

# 💾 Guardar y cargar torneos

El estado completo del torneo puede guardarse en formato JSON.

El sistema almacena:

```text
📦 torneo
│
├── 🌎 Grupos
│   ├── Equipos
│   ├── Puntos
│   ├── Goles
│   └── Resultados
│
├── ⚽ Goleadores
│
└── 🏆 Eliminatorias
    ├── Dieciseisavos
    ├── Octavos
    ├── Cuartos
    ├── Semifinales
    ├── Tercer puesto
    └── Final
```

El usuario puede:

* 💾 Guardar torneo.
* 💾 Guardar torneo como...
* 📂 Cargar torneo.
* 📂 Abrir un torneo desde un archivo JSON.

El formato utilizado permite conservar el progreso para continuar posteriormente.

---

# 👥 Convocatorias

Las convocatorias de las selecciones se almacenan en:

```text
convocatorias.json
```

El programa carga los jugadores agrupados por selección y elimina posibles registros duplicados durante la lectura de los datos.

También es posible cargar otro archivo JSON de convocatorias desde la interfaz:

```text
Archivo
   ↓
Cargar Convocatorias JSON...
   ↓
Seleccionar archivo
   ↓
Actualizar jugadores
```

---

# 🖥️ Interfaz gráfica

La aplicación utiliza **Tkinter** y `ttk` para construir la interfaz.

El diseño utiliza una temática oscura:

```text
┌──────────────────────────────────────────────────────┐
│              ⚽ FIFA WORLD CUP 2026                  │
├──────────────────────────────────────────────────────┤
│                                                      │
│  Grupo A │ Grupo B │ Grupo C │ ... │ Grupo L        │
│                                                      │
├──────────────────────────────────────────────────────┤
│                                                      │
│  Tabla de posiciones                                 │
│                                                      │
│  País                 PTS   GF   GC   DG             │
│  ─────────────────────────────────────────────        │
│  Selección A           7     5    2    +3             │
│  Selección B           5     4    3    +1             │
│                                                      │
└──────────────────────────────────────────────────────┘
```

La ventana principal está configurada como una aplicación de aproximadamente **1000 × 700 px**, con pestañas para organizar las diferentes secciones.

---

# 🧩 Arquitectura del código

El proyecto está organizado conceptualmente en tres módulos principales dentro del mismo archivo:

```text
simulador_mundial.py
│
├── 📦 Módulo de datos
│   ├── Convocatorias
│   ├── Selecciones
│   ├── Grupos
│   └── Calendario
│
├── 🧠 Módulo de lógica
│   ├── Posiciones
│   ├── Puntos
│   ├── Goleadores
│   ├── Clasificación
│   ├── Eliminatorias
│   └── Persistencia
│
└── 🖥️ Módulo de interfaz
    ├── Tkinter
    ├── Tablas
    ├── Formularios
    ├── Ventanas
    └── Estadísticas
```

Esta separación permite diferenciar la gestión de datos, la lógica del torneo y la presentación gráfica.

---

# 🛠️ Tecnologías utilizadas

| Tecnología                   | Uso                          |
| ---------------------------- | ---------------------------- |
| 🐍 **Python**                | Lenguaje principal           |
| 🖥️ **Tkinter**              | Interfaz gráfica             |
| 🎨 **ttk**                   | Componentes visuales         |
| 📊 **Pandas**                | Estadísticas y procesamiento |
| 📄 **JSON**                  | Convocatorias y persistencia |
| 💾 **File Dialog**           | Selección de archivos        |
| 📦 **Diccionarios / Listas** | Modelo de datos              |

El código importa directamente `tkinter`, `json`, `os` y `pandas`.

---

# 📁 Estructura del proyecto

```text
fifa-simulador/
│
├── 🐍 simulador_mundial.py
│
├── 📄 convocatorias.json
│
└── 📄 README.md
```

Durante la ejecución también puede generarse:

```text
torneo_guardado.json
```

para conservar el estado del campeonato.

---

# ⚙️ Requisitos

Necesitas:

* 🐍 Python 3.x
* 🖥️ Tkinter
* 📊 Pandas

### Comprobar Python

```bash
python --version
```

o:

```bash
python3 --version
```

---

# 🚀 Instalación

## 1. Clonar el repositorio

```bash
git clone https://github.com/AndresGonzalezDev444/fifa-simulador.git
```

Entrar al proyecto:

```bash
cd fifa-simulador
```

---

## 2. Instalar Pandas

```bash
pip install pandas
```

En algunos sistemas:

```bash
pip3 install pandas
```

---

## 3. Tkinter

En Windows normalmente viene incluido con Python.

En distribuciones Debian/Ubuntu/Kali Linux puede ser necesario instalarlo:

```bash
sudo apt update
sudo apt install python3-tk
```

---

# ▶️ Ejecución

Desde la carpeta del proyecto:

```bash
python simulador_mundial.py
```

o:

```bash
python3 simulador_mundial.py
```

La aplicación abrirá la ventana principal del simulador.

---

# 🎮 ¿Cómo utilizarlo?

### 1️⃣ Iniciar el torneo

Ejecuta:

```bash
python simulador_mundial.py
```

---

### 2️⃣ Registrar resultados

Selecciona el grupo correspondiente.

Introduce:

```text
Goles local
Goles visitante
```

y registra el resultado.

El programa actualizará automáticamente:

* Puntos.
* GF.
* GC.
* DG.
* PG.
* PE.
* PP.

---

### 3️⃣ Registrar goleadores

Si hubo goles, aparecerá una ventana para seleccionar los jugadores que anotaron.

Los jugadores disponibles se obtienen desde `convocatorias.json`.

---

### 4️⃣ Completar la fase de grupos

Cuando todos los partidos de los grupos hayan sido registrados, el sistema determina automáticamente los clasificados y genera los cruces de la siguiente fase.

---

### 5️⃣ Completar las eliminatorias

Registra los resultados de:

```text
⚔️ Dieciseisavos
       ↓
⚔️ Octavos
       ↓
⚔️ Cuartos
       ↓
⚔️ Semifinales
       ↓
🏆 Final
```

En caso de empate, introduce también los penales.

---

### 6️⃣ Obtener el campeón

Después de registrar la final, el sistema actualiza el podio:

```text
🥇 Campeón
🥈 Subcampeón
🥉 Tercer puesto
4️⃣ Cuarto puesto
```

La aplicación muestra el campeón en la sección correspondiente del torneo.

---

# 💡 Casos de uso

## 🎓 Educación

Puede utilizarse para practicar:

* Programación estructurada.
* Funciones.
* Diccionarios.
* Listas.
* Archivos JSON.
* Interfaces gráficas.
* Validación de datos.
* Persistencia.
* Procesamiento de información.

---

## ⚽ Simulación de torneos

Permite construir manualmente un Mundial completo y observar cómo evolucionan:

```text
Resultados
     ↓
Tablas
     ↓
Clasificación
     ↓
Eliminatorias
     ↓
Podio
```

---

## 📊 Análisis estadístico

Los datos registrados pueden utilizarse para analizar el comportamiento del torneo y obtener métricas como promedio de goles, partidos con mayor cantidad de anotaciones y selecciones con más victorias.

---

# 🧠 Conceptos de programación aplicados

Este proyecto implementa conceptos como:

```text
Variables
   ↓
Condicionales
   ↓
Funciones
   ↓
Listas / Diccionarios
   ↓
Archivos JSON
   ↓
Interfaz gráfica
   ↓
Persistencia
   ↓
Procesamiento de datos
```

También incorpora validaciones para evitar resultados inválidos, como goles negativos o empates en una tanda de penales.

---

# 🔮 Posibles mejoras futuras

Algunas funcionalidades que podrían incorporarse posteriormente:

* 🌐 Versión web.
* 📱 Versión móvil.
* 🎨 Escudos de las selecciones.
* 🏟️ Estadios y sedes.
* 🗓️ Fechas y horarios más detallados.
* 📊 Gráficos estadísticos.
* 🔄 Simulación automática de partidos.
* 🤖 Sistema de probabilidades.
* 🧠 IA para generar narraciones de partidos.
* 🏆 Historial de torneos.
* 📤 Exportación de estadísticas.
* 🌎 Información detallada de cada selección.

---

# 📸 Tecnologías y conceptos

```text
             ⚽ FIFA SIMULATOR
                    │
        ┌───────────┼───────────┐
        │           │           │
        ▼           ▼           ▼
     Python      Tkinter      Pandas
        │           │           │
        ▼           ▼           ▼
     Lógica        GUI       Estadísticas
        │
        ▼
      JSON
        │
        ▼
    Persistencia
```

---

# 👨‍💻 Autor

## Andres Gonzalez Dev

**Robinson Andrés González Quintero**

💻 Desarrollo de Software · Programación · Sistemas

🌐 **Página web:**
https://andresgonzalezdev.me

🐙 **GitHub:**
https://github.com/AndresGonzalezDev444

---

<p align="center">

### ⚽ AndresGonzalezDev

**Code • Learn • Build**

🐍 💻 ⚽ 📊

</p>

---

## 📄 Licencia

Este proyecto puede ser utilizado con fines educativos y de aprendizaje.

Consulta la configuración del repositorio para conocer las condiciones específicas de uso y distribución.

---

<p align="center">

⭐ Si este proyecto te resulta útil, puedes darle una estrella al repositorio.

</p>
