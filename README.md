# class2calendar

Convierte planillas de clases en formato Excel en archivos `.ics` para importar automáticamente a Google Calendar o Apple Calendar.

## ✅ Funcionalidad
- Filtra clases por nombre de profesor
- Extrae fecha, hora y aula
- Genera eventos en formato `.ics`

## 🚀 Uso

```bash
python -m class2calendar.main \
    planificacion.xlsx "Grupo 66" \
    "Unnamed: 5" Borja \
    "Unnamed: 2" \
    --columna_titulo "Unnamed: 4" \
    --salida borja_clases.ics
