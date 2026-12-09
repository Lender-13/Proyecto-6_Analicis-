# Análisis de ventas con Python y CSV

Programa en Python que lee un archivo `ventas.csv`, muestra los registros en una tabla y calcula estadísticas básicas de las ventas de una tienda. Fue hecho para la asignación de Introducción a la Programación (Sección 211).

## Qué hace

- Lee `ventas.csv` con `csv.DictReader()`.
- Muestra todos los registros con **PrettyTable**.
- Calcula la cantidad total de ventas, el total de unidades vendidas, el monto total y el precio promedio.
- Identifica el precio mínimo y máximo con `min()` y `max()`.

No usa Pandas ni NumPy: los cálculos se hacen con contadores, acumuladores y listas.

## Cómo ejecutarlo

Requiere Python 3. En una terminal, dentro de la carpeta del proyecto:

```bash
pip install virtualenv
virtualenv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux / macOS
pip install -r requirements.txt
python analisis_ventas.py
```

## Archivos

| Archivo | Descripción |
|---|---|
| `analisis_ventas.py` | Código fuente del programa |
| `ventas.csv` | Datos de prueba (1000 ventas) |
| `requirements.txt` | Módulos externos (PrettyTable) |

## Ejecución

<!-- Pega aquí la captura de pantalla: ![Ejecución](captura.png) -->
