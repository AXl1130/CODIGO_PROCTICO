# Primeros pasos en Python y comandos CMD

Colección de mis **primeros ejercicios de programación** en Python y apuntes básicos de la consola de Windows (CMD).  
No es una librería ni un proyecto en producción: es un repositorio de aprendizaje y práctica inicial.

> **Nota sobre la carpeta `web/`:** anteriormente este repositorio incluía una maqueta estática HTML/CSS de un periódico escolar (`web/`). Fue eliminada en el commit `0effc04` (24/12/2026) porque ese proyecto evolucionó de forma independiente en el repositorio `periodico-web` (*El Folio*).

---

## Requisitos

- **Python 3.8 o superior** (solo usa la biblioteca estándar: `random` y `collections.Counter`).
- No requiere instalar paquetes externos (`pip`) ni configurar variables de entorno.

## Cómo ejecutar cualquier ejercicio

Desde la carpeta raíz del repositorio:

```bash
python <nombre-del-archivo>.py
```

En Windows, si `python` no funciona, usa `py <nombre-del-archivo>.py`.

Ejemplos sin entrada por teclado (se ejecutan directamente):

```bash
python for_continue133.py
python while_continue-133.py
```

Ejemplos interactivos (piden datos por consola):

```bash
python temperatura-101.py
python notas-111.py
python comparacion-111.py
python lista_edad_134.py
python menu_principal.py
```

---

## Contenido del repositorio

Los archivos están organizados por bloques/clases según el tema practicado (`101`, `111`, `131`–`134`).

### Bloque 101 — Conceptos básicos y CMD

| Archivo | Qué hace | Entrada (`input`) | Estado |
|---|---|---:|---|
| `comandos-101.txt` | Apuntes de comandos básicos de CMD en Windows (`cd`, `dir`, `mkdir`, `ren`, `rd`, `copy`, `del`, `xcopy`, etc.) | No aplica | Apuntes |
| `temperatura-101.py` | Convierte una temperatura de grados Celsius (°C) a Fahrenheit (°F) | Sí | Funcional |
| `autos-101.py` | Enunciado de ejercicio de pedido de autos (solo comentario) | No | Borrador vacío |

### Bloque 111 — Operadores y promedios

| Archivo | Qué hace | Entrada (`input`) | Estado |
|---|---|---:|---|
| `comparacion-111.py` | Recibe dos números y muestra el resultado de operadores de comparación y aritméticos | Sí | Funcional (con detalles)* |
| `notas-111.py` | Pide 10 notas y calcula el promedio final | Sí | Funcional |

### Bloques 131–133 — Condicionales y ciclos

| Archivo | Qué hace | Entrada (`input`) | Estado |
|---|---|---:|---|
| `edad-131.py` | Verifica si **ambas** personas son mayores de edad (`and`) | Sí | Funcional |
| `edad-132.py` | Verifica si **al menos una** persona es mayor de edad (`or`) | Sí | Funcional (con detalle)* |
| `edades-133.py` | Enunciado del ejercicio de lista de edades (solo docstring; resuelto en `lista_edad_134.py`) | No | Borrador vacío |
| `for_continue133.py` | Ejemplos de `continue` en ciclos `for` con distintos operadores de comparación | No | Funcional (con detalle)* |
| `while_continue-133.py` | Ejemplo de `continue` en un ciclo `while` omitiendo un número | No | Funcional (con detalle)* |
| `ciclo_numeroganador.py` | Juego para adivinar un número (versión fija y aleatoria) | Sí | Con bugs conocidos* |

### Bloque 134 — Listas, frecuencias y funciones

| Archivo | Qué hace | Entrada (`input`) | Estado |
|---|---|---:|---|
| `lista_edad_134.py` | Calcula estadísticas de una lista de edades: conteos por rango, promedio, mínimo, máximo y frecuencias (`Counter`) | Sí | Funcional (con detalles)* |
| `funcion_numeroganador_134.py` | Agrupa el análisis de edades y el juego en funciones con un menú (`clase()`) | Sí | Con bugs conocidos* |
| `prueba.py` | Prueba rápida de frecuencias de edades usando `collections.Counter` | Sí | Funcional |

### Integrador y otros

| Archivo | Qué hace | Entrada (`input`) | Estado |
|---|---|---:|---|
| `menu_principal.py` | Menú que reúne ejercicios de los bloques 1 a 5 en un solo script (468 líneas) | Sí | Parcial / con bugs conocidos* |
| `desktop.ini` | Archivo de configuración de carpeta generado por Windows | No aplica | Ruido del SO (se puede quitar del tracking) |

---

## *Detalles conocidos (por ser código inicial)

Los scripts se conservan tal como fueron escritos al iniciar en programación. Estos son los errores y detalles detectados si deseas ejecutarlos o repasarlos:

- **`comparacion-111.py`:** imprime el símbolo `%` pero calcula división entera (`//`), y muestra `^` aunque calcula potencia (`**`). Si el segundo número es `0`, la división lanza `ZeroDivisionError`.
- **`edad-132.py`:** el enunciado dice *"solo si una de las dos personas es mayor de edad"*, pero la condición usa `or`, por lo que también imprime verdadero si **ambas** son mayores.
- **`for_continue133.py`:** la sección impresa como `"aqui con >5"` realmente usa la condición `if i < 5:`.
- **`while_continue-133.py`:** el comentario inicial dice *"si la variable i es 3"*, pero el código omite `i == 5`.
- **`ciclo_numeroganador.py` y `funcion_numeroganador_134.py`:** en la versión estática piden un número del `1` al `10`, pero `ganador = 54` (es imposible ganar siguiendo el mensaje). Además, en `ciclo_numeroganador.py` si se acierta la opción 1, la f-string usa `{g}` sin definir (`NameError`).
- **`lista_edad_134.py`:** los conteos excluyen los valores exactos `18` y `60` (`>`, `<` en lugar de `>=`, `<=`), el punto 1 imprime un conteo en vez de un booleano, y falla si la lista tiene tamaño `0`.
- **`menu_principal.py`:**
  - Ejecuta `menu()` automáticamente al importarlo (no tiene `if __name__ == "__main__":`).
  - `tarea1()` vuelve a llamar a `menu()` recursivamente al salir.
  - `tarea2()` compara un `int` con `""` y no tiene opción de salida; `tarea3()` tampoco tiene opción para volver.
  - `tareaA()` está vacía, `tareaC()` solo imprime `"holaaaaaaaaaa"` y `tarea5()` imprime `"hola mundo"`.
  - `tareaA2()` imprime el promedio dentro del ciclo en lugar de al final (ver versión correcta en `notas-111.py`).
  - `tarea34()` repite los bugs de `ganador = 54` y `{g}` indefinido.
- **`comandos-101.txt`:** tiene algunos errores tipográficos menores (`cop con`, `.thml`, numeración `27`/`28` repetida) y líneas en blanco al final.
- **Sin pruebas automatizadas:** al ser ejercicios iniciales de consola, no incluyen suite de tests ni CI.

## Limpieza opcional pendiente

Si quieres dejar el repositorio todavía más ordenado en Git:

```bash
git rm --cached desktop.ini
```

Con el `.gitignore` incluido, `desktop.ini` y los archivos temporales de Python (`__pycache__/`, `*.pyc`) no se volverán a subir.
