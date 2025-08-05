import pandas as pd
from datetime import datetime
from ics import Calendar, Event
import argparse
from pytz import timezone

def generar_calendario(
    excel_path,
    hoja,
    columna_profesor,
    nombre_profesor,
    columna_fecha,
    columna_titulo=None,
    archivo_salida="clases.ics",
    formato_titulo="Clase de {profesor}"
):
    df = pd.read_excel(excel_path, sheet_name=hoja)

    df_filtrado = df[df[columna_profesor].astype(str).str.contains(nombre_profesor, case=False, na=False)]

    calendario = Calendar()
    tz = timezone("Europe/Madrid")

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

            inicio = tz.localize(datetime.strptime(f"{fecha_str} {hora_inicio.strip()}", "%d-%b-%Y %H:%M"))
            fin = tz.localize(datetime.strptime(f"{fecha_str} {hora_fin.strip()}", "%d-%b-%Y %H:%M"))

            evento = Event()
            temario = str(fila[columna_titulo]).strip() if columna_titulo and pd.notna(fila[columna_titulo]) else ""
            
            # Formato personalizado del título
            evento.name = formato_titulo.format(profesor=nombre_profesor, temario=temario if temario else "Clase")

            evento.begin = inicio
            evento.end = fin
            evento.location = aula
            evento.description = f"Clase impartida por {nombre_profesor}" + (f"\nTemario: {temario}" if temario else "")

            # Mostrar en consola
            print("🗓️ Evento:")
            print(f"  Título:     {evento.name}")
            print(f"  Fecha:      {inicio.strftime('%Y-%m-%d')}")
            print(f"  Horario:    {inicio.strftime('%H:%M')} - {fin.strftime('%H:%M')}")
            print(f"  Aula:       {aula}")
            print(f"  Descripción:{evento.description}")
            print("")

            calendario.events.add(evento)

        except Exception as e:
            print(f"⚠️ Error procesando fila: {raw} - {e}")

    with open(archivo_salida, 'w') as f:
        f.writelines(calendario)

    print(f"✅ Calendario generado: {archivo_salida}")


def main():
    parser = argparse.ArgumentParser(description="Generar un archivo .ics desde Excel de clases.")
    parser.add_argument("excel", help="Ruta al archivo Excel")
    parser.add_argument("hoja", help="Nombre de la hoja")
    parser.add_argument("columna_profesor", help="Columna donde buscar el nombre del profesor")
    parser.add_argument("nombre_profesor", help="Nombre del profesor a buscar")
    parser.add_argument("columna_fecha", help="Columna con la fecha, hora y aula")
    parser.add_argument("--columna_titulo", help="(Opcional) Columna con el temario/título", default=None)
    parser.add_argument("--salida", help="Nombre del archivo de salida .ics", default="clases.ics")
    parser.add_argument("--formato_titulo", help="Formato del título del evento (usa {profesor} y/o {temario})",
                        default="Clase de {profesor}")

    args = parser.parse_args()

    generar_calendario(
        args.excel,
        args.hoja,
        args.columna_profesor,
        args.nombre_profesor,
        args.columna_fecha,
        args.columna_titulo,
        args.salida,
        args.formato_titulo
    )


if __name__ == "__main__":
    main()
