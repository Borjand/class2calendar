import pandas as pd
from datetime import datetime
from ics import Calendar, Event
import argparse

def generar_calendario(
    excel_path,
    hoja,
    columna_profesor,
    nombre_profesor,
    columna_fecha,
    columna_titulo=None,
    archivo_salida="clases.ics"
):
    df = pd.read_excel(excel_path, sheet_name=hoja)

    df_filtrado = df[df[columna_profesor].astype(str).str.contains(nombre_profesor, case=False, na=False)]

    calendario = Calendar()

    for _, fila in df_filtrado.iterrows():
        raw = str(fila[columna_fecha])
        if ',' not in raw:
            continue

        try:
            partes = raw.split(',')
            fecha_str = partes[0].strip()
            hora_str = partes[1].strip()
            aula = ','.join(partes[2:]).strip() if len(partes) > 2 else "Aula no especificada"
            hora_inicio, hora_fin = hora_str.split('-')

            inicio = datetime.strptime(f"{fecha_str} {hora_inicio.strip()}", "%d-%b-%Y %H:%M")
            fin = datetime.strptime(f"{fecha_str} {hora_fin.strip()}", "%d-%b-%Y %H:%M")

            evento = Event()
            evento.name = "Clase universitaria"
            evento.begin = inicio
            evento.end = fin
            evento.location = aula

            if columna_titulo and pd.notna(fila[columna_titulo]):
                evento.description = str(fila[columna_titulo])
            else:
                evento.description = f"Clase impartida por {nombre_profesor}"
            
            print("🗓️ Evento:")
            print(f"  Fecha:     {inicio.strftime('%Y-%m-%d')}")
            print(f"  Horario:   {inicio.strftime('%H:%M')} - {fin.strftime('%H:%M')}")
            print(f"  Aula:      {aula}")
            print(f"  Descripción: {evento.description}")
            print("")

            calendario.events.add(evento)

        except Exception as e:
            print(f"Error procesando fila: {raw} - {e}")

    with open(archivo_salida, 'w') as f:
        f.writelines(calendario)

    print(f"Calendario generado: {archivo_salida}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generar un archivo .ics desde Excel de clases.")
    parser.add_argument("excel", help="Ruta al archivo Excel")
    parser.add_argument("hoja", help="Nombre de la hoja")
    parser.add_argument("columna_profesor", help="Columna donde buscar el nombre del profesor")
    parser.add_argument("nombre_profesor", help="Nombre del profesor a buscar")
    parser.add_argument("columna_fecha", help="Columna con la fecha, hora y aula")
    parser.add_argument("--columna_titulo", help="(Opcional) Columna con el temario/título", default=None)
    parser.add_argument("--salida", help="Nombre del archivo de salida .ics", default="clases.ics")

    args = parser.parse_args()

    generar_calendario(
        args.excel,
        args.hoja,
        args.columna_profesor,
        args.nombre_profesor,
        args.columna_fecha,
        args.columna_titulo,
        args.salida
    )
