# class2calendar

Convierte planillas de clases en formato Excel en archivos `.ics` compatibles con Google Calendar, Apple Calendar y otros gestores de calendario.

Ideal para docentes que quieren automatizar la planificación de sus clases desde un archivo Excel distribuido por su departamento o universidad.

---

## ✅ Funcionalidad

- Filtra clases en las que aparece un profesor específico
- Extrae fecha, horario y aula desde celdas con texto libre
- Permite incluir temario o título de la clase como descripción
- Genera un archivo `.ics` con los eventos que puede abrirse directamente en macOS o importarse en Google Calendar

---

## 🛠️ Argumentos del script

El script acepta los siguientes argumentos:

```
python class2calendar/main.py <excel> <hoja> <columna_profesor> <nombre_profesor> <columna_fecha> [--columna_titulo COL] [--salida ARCHIVO.ICS]
```

### Argumentos obligatorios:
- `excel`: Ruta al archivo Excel
- `hoja`: Nombre de la hoja dentro del Excel
- `columna_profesor`: Nombre de la columna donde aparece el nombre del profesor (por ejemplo `"Unnamed: 5"`)
- `nombre_profesor`: Nombre (o parte del nombre) del profesor a buscar (por ejemplo `"Borja"`)
- `columna_fecha`: Columna que contiene la información combinada de fecha, horario y aula (ej: `"10-oct-2025, 11:00-13:00, Aula 4.1"`)

### Argumentos opcionales:
- `--columna_titulo`: Columna con el temario o título de la clase, que se usará como descripción del evento
- `--salida`: Nombre del archivo `.ics` de salida (por defecto: `clases.ics`)

---

## 🚀 Ejemplo de uso

```bash
<<<<<<< HEAD
python -m main.py \
    planificacion.xlsx "Sheet" \
    "Unnamed: 5" Name \
    "Unnamed: 2" \
    --columna_titulo "Unnamed: 4" \
    --salida events.ics
=======
python class2calendar/main.py \
    planificacion.xlsx \
    "Hoja" \
    "Unnamed: 5" \
    Name \
    "Unnamed: 2" \
    --columna_titulo "Unnamed: 4" \
    --salida clases.ics
```

Este comando:

- Carga la hoja `"Hoja"` del archivo `planificacion.xlsx`
- Busca las filas donde la columna 5 `"Unnamed: 5"` contenga el nombre `Name`
- Extrae la fecha, hora y aula desde `"Unnamed: 2"`
- Usa `"Unnamed: 4"` como descripción de la clase
- Genera el archivo `borja_clases.ics`

---


>>>>>>> 87de1b1 (Updated README.md)
