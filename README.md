# class2calendar

Convierte planillas de clases en formato Excel en archivos `.ics` para importar automáticamente a Google Calendar o Apple Calendar.

## ✅ Funcionalidad
- Filtra clases por nombre de profesor
- Extrae fecha, hora y aula
- Genera eventos en formato `.ics`

## 🚀 Uso

```bash
python -m main.py \
    planificacion.xlsx "Sheet" \
    "Unnamed: 5" Name \
    "Unnamed: 2" \
    --columna_titulo "Unnamed: 4" \
    --salida events.ics
