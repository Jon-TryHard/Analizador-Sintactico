# Analizador Sintáctico - Proyecto de Compiladores (bminor)

Este repositorio contiene la implementación de un **Analizador Sintáctico** (Parser) puro para el lenguaje **bminor**, desarrollado en Python utilizando la biblioteca **SLY (Sly Lex Yacc)**. Su función principal en esta fase es actuar como un validador sintáctico estricto, asegurando que el código fuente cumpla con la gramática formal del lenguaje y reportando de manera detallada los errores encontrados.

## Creado por:
* **Jonathan David Ochoa Echeverri**
* **Juan Camilo Gil Ramírez**
* **Juan José Ruiz Mellizo**

---

## Arquitectura del Proyecto

El analizador está dividido de forma modular en los siguientes archivos clave:

1. **`lexer.py`**: Tokenizador encargado de realizar el análisis léxico. Convierte el flujo de texto del código fuente en tokens válidos para bminor, gestionando palabras clave (*keywords*), operadores de asignación y relación, literales de cadenas, caracteres, enteros, flotantes e identificadores, además de omitir comentarios tradicionales (`//` y `/* ... */`).
2. **`parser.py`**: El analizador sintáctico. Define las reglas de producción gramatical mediante decoradores de SLY. Al ser un validador sintáctico puro, las reglas ejecutan bloques pasivos (`pass`), dejando que el motor LALR(1) valide la estructura y active la recuperación de errores nativa en caso de fallas.
3. **`errors.py`**: Módulo centralizado para la gestión, conteo y reporte estético de errores en la terminal utilizando la librería `rich`. Permite realizar un seguimiento global de los fallos detectados para decidir si detener o continuar el proceso.
4. **`model.py`**: Módulo destinado a definir las clases y nodos para la construcción del Árbol de Sintaxis Abstracta (AST). Actualmente se mantiene como una estructura base limpia y vacía para no interferir con esta fase de validación pura.

---

## Requisitos e Instalación

El proyecto utiliza **Python 3** y las dependencias especificadas en el archivo `requirements.txt`.

### Dependencias (`requirements.txt`)
```text
logging==0.4.9.6
markdown-it-py==4.2.0
mdurl==0.1.2
Pygments==2.20.0
rich==15.0.0
sly==0.5
```

### Instalación
Para instalar los requisitos dentro de tu entorno virtual (`venv`), abre tu terminal y ejecuta:
```bash
pip install -r requirements.txt
```

---

## Guía de Uso y Ejecución

El punto de entrada para compilar y validar un archivo `.bminor` individual es `parser.py`.

### Comandos de ejecución:

* **Para validar un archivo correcto (GoodBminor):**
  ```bash
  python parser.py GoodBminor/good1.bminor
  ```
  *Salida esperada:* `Análisis sintáctico completado sin errores.`

* **Para validar un archivo incorrecto (BadBminor):**
  ```bash
  python parser.py BadBminor/bad0.bminor
  ```
  *Salida esperada:* `2: Error sintáctico en 10`

### Ejecución en Suite de Pruebas Automatizadas
Si deseas correr todos los archivos de prueba de las carpetas `GoodBminor/` y `BadBminor/` de manera simultánea, ejecuta el script de automatización:
```bash
python test_parser.py
```

---

## Resultados de las Pruebas Realizadas

El analizador ha sido evaluado rigurosamente con código fuente bminor diseñado para estresar la gramática.

### 1. Casos Exitosos (GoodBminor)
Estos archivos contienen estructuras gramaticales válidas de bminor y son aceptados sin observaciones por el parser.

* **`good0.bminor`**
* **`good1.bminor`**
* **`good2.bminor`** 
* **`good3.bminor`**
* **`good4.bminor`** 
* **`good5.bminor`** 
* **`good6.bminor`** 
* **`good7.bminor`** 
* **`good8.bminor`** 
* **`good9.bminor`** 

Salida esperada: Análisis sintáctico completado sin errores

### 2. Casos con Errores Detectados (BadBminor)
Diseñados intencionalmente para romper la gramática del lenguaje bminor, permitiendo comprobar la precisión del parser.

| Archivo Fuente | Línea/Token del Error | Descripción Sintáctica del Fallo |
| :--- | :--- | :--- |
| **`bad0.bminor`** | `2: Error sintáctico en 10` | Falta definir el identificador de tipo explícito en la regla de declaración (`a : 10;`). |
| **`bad1.bminor`** | `2: Error sintáctico en 'array'` | Sintaxis compuesta de arreglos mal formada o invertida en la jerarquía del tipo base. |
| **`bad2.bminor`** | `2: Error sintáctico en ']'` | Delimitadores de arreglos o corchetes desbalanceados/vacíos donde se esperaba un valor. |
| **`bad3.bminor`** | `3: Error sintáctico en '+='` | Expresión o asignación suelta evaluada en el nivel superior (*Top-Level*). Bminor solo permite declaraciones a nivel global. |
| **`bad4.bminor`** | `2: Error sintáctico en 'func'` | Sintaxis incorrecta, abreviada o mal formada en la firma/identificador de una declaración de función. |
| **`bad5.bminor`** | `2: Error sintáctico en ']'` (x2) | Intento de retornar un arreglo sin dimensiones explícitas en la firma de la función. Provoca doble advertencia debido a la recuperación de SLY. |

---

## Recuperación de Errores

El analizador utiliza el método `error(self, p)` en `parser.py` para interceptar los tokens inválidos sin colapsar el programa inmediatamente. Esto le permite recolectar los fallos, reportarlos de forma amigable a través de `errors.py` y continuar procesando las siguientes líneas del archivo para ofrecer un diagnóstico completo al programador en una sola ejecución.
```