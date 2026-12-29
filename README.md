\# Data Ops Validation Pipeline



Pipeline automatizado en \*\*Python (`pandas`, `numpy`, `openpyxl`)\*\* para la limpieza, estandarización, validación de calidad de datos (\*Data Quality\*) y auditoría de archivos operativos en tres áreas de negocio: \*\*Retail\*\*, \*\*Logística\*\* y \*\*Clientes\*\*.



\## Objetivo

Simular un flujo real de \*Data Operations\* que recibe bases de datos con errores comunes (duplicados, fechas inconsistentes, valores nulos, registros negativos, correos inválidos y texto sin estandarizar), aplica reglas de validación automatizadas y genera:

1\. Datasets limpios en formato CSV.

2\. Un \*\*reporte consolidado en Excel\*\* (`reporte\_limpio.xlsx`) con pestañas por área y resumen ejecutivo.

3\. Un \*\*log de auditoría\*\* (`auditoria\_errores.csv`) con métricas de calidad por archivo.



\## Resultados de la ejecución



| Dataset | Registros iniciales | Duplicados eliminados | Valores inválidos o nulos tratados | Registros finales | Tasa de calidad (%) |

| :--- | :---: | :---: | :---: | :---: | :---: |

| \*\*Retail\*\* | 515 | 15 | 138 | 445 | 86.41% |

| \*\*Logística\*\* | 410 | 10 | 45 | 400 | 97.56% |

| \*\*Clientes\*\* | 312 | 12 | 110 | 300 | 96.15% |



\## Cómo ejecutarlo localmente

```bash

pip install -r requirements.txt

python src/generate\_dirty\_data.py

python src/clean\_and\_validate.py

