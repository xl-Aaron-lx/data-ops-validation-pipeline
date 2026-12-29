import pandas as pd
import numpy as np
import os

os.makedirs("data/processed", exist_ok=True)
os.makedirs("data/logs", exist_ok=True)

logs = []

def registrar_log(dataset, registros_iniciales, duplicados_eliminados, errores_corregidos, registros_finales):
    logs.append({
        "dataset": dataset,
        "registros_iniciales": registros_iniciales,
        "duplicados_eliminados": duplicados_eliminados,
        "valores_invalidos_o_nulos_tratados": errores_corregidos,
        "registros_finales": registros_finales,
        "tasa_calidad_pct": round((registros_finales / registros_iniciales) * 100, 2)
    })

# ---------------------------------------------------------
# 1. LIMPIEZA Y VALIDACIÓN: RETAIL
# ---------------------------------------------------------
retail = pd.read_csv("data/raw/retail_sucio.csv")
n_ini = len(retail)

# Duplicados
retail = retail.drop_duplicates(subset=["id_venta"], keep="first").copy()
dup_retail = n_ini - len(retail)

# Estandarización de texto
retail["categoria"] = (
    retail["categoria"]
    .fillna("Sin Categoría")
    .str.strip()
    .str.title()
    .replace({"Electronica": "Electrónica"})
)

# Fechas
retail["fecha"] = pd.to_datetime(retail["fecha"], errors="coerce", format="mixed")
errores_fecha = retail["fecha"].isna().sum()

# Cantidad válida (> 0)
retail.loc[retail["cantidad"] <= 0, "cantidad"] = np.nan
errores_cant = retail["cantidad"].isna().sum()
retail["cantidad"] = retail["cantidad"].fillna(retail["cantidad"].median()).astype(int)

# Cálculo de métrica de negocio
retail["total_venta"] = (retail["cantidad"] * retail["precio_unitario"]).round(2)

# Eliminar filas sin fecha válida para el reporte final
retail_limpio = retail.dropna(subset=["fecha"]).copy()
retail_limpio["fecha"] = retail_limpio["fecha"].dt.strftime("%Y-%m-%d")

registrar_log("Retail", n_ini, dup_retail, int(errores_fecha + errores_cant), len(retail_limpio))
retail_limpio.to_csv("data/processed/retail_limpio.csv", index=False)

# ---------------------------------------------------------
# 2. LIMPIEZA Y VALIDACIÓN: LOGÍSTICA
# ---------------------------------------------------------
logistica = pd.read_csv("data/raw/logistica_sucio.csv")
n_ini = len(logistica)

logistica = logistica.drop_duplicates(subset=["id_envio"], keep="first").copy()
dup_log = n_ini - len(logistica)

logistica["origen"] = logistica["origen"].fillna("Desconocido").str.strip().str.upper()
logistica["destino"] = logistica["destino"].fillna("Desconocido").str.strip().str.title()
logistica["estatus"] = (
    logistica["estatus"]
    .fillna("Sin Estatus")
    .str.strip()
    .str.title()
    .replace({"N/A": "Sin Estatus", "En Tránsito": "En tránsito"})
)

logistica.loc[logistica["dias_entrega"] < 0, "dias_entrega"] = np.nan
errores_dias = logistica["dias_entrega"].isna().sum()
logistica["dias_entrega"] = logistica["dias_entrega"].fillna(logistica["dias_entrega"].median()).astype(int)

registrar_log("Logística", n_ini, dup_log, int(errores_dias), len(logistica))
logistica.to_csv("data/processed/logistica_limpio.csv", index=False)

# ---------------------------------------------------------
# 3. LIMPIEZA Y VALIDACIÓN: CLIENTES
# ---------------------------------------------------------
clientes = pd.read_csv("data/raw/clientes_sucio.csv")
n_ini = len(clientes)

clientes = clientes.drop_duplicates(subset=["id_cliente"], keep="first").copy()
dup_cli = n_ini - len(clientes)

clientes["nombre"] = clientes["nombre"].fillna("Sin Nombre").str.strip().str.title()
clientes["segmento"] = (
    clientes["segmento"]
    .fillna("No Definido")
    .str.strip()
    .str.title()
    .replace({"Estandar": "Estándar"})
)

# Validación de correo
clientes["correo"] = clientes["correo"].fillna("").str.strip().str.lower()
correo_valido = clientes["correo"].str.contains(r"^[\w\.-]+@[\w\.-]+\.\w+$", regex=True)
errores_correo = (~correo_valido).sum()
clientes.loc[~correo_valido, "correo"] = "correo_invalido"

# Validación de edad (18 a 99 años)
clientes.loc[(clientes["edad"] < 18) | (clientes["edad"] > 99), "edad"] = np.nan
errores_edad = clientes["edad"].isna().sum()
clientes["edad"] = clientes["edad"].fillna(round(clientes["edad"].median())).astype(int)

registrar_log("Clientes", n_ini, dup_cli, int(errores_correo + errores_edad), len(clientes))
clientes.to_csv("data/processed/clientes_limpio.csv", index=False)

# ---------------------------------------------------------
# 4. EXPORTAR LOG Y REPORTE EJECUTIVO EN EXCEL
# ---------------------------------------------------------
df_logs = pd.DataFrame(logs)
df_logs.to_csv("data/logs/auditoria_errores.csv", index=False)

excel_path = "data/processed/reporte_limpio.xlsx"
with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
    df_logs.to_excel(writer, sheet_name="Resumen_Auditoria", index=False)
    retail_limpio.to_excel(writer, sheet_name="Retail_Limpio", index=False)
    logistica.to_excel(writer, sheet_name="Logistica_Limpio", index=False)
    clientes.to_excel(writer, sheet_name="Clientes_Limpio", index=False)

print("=== PIPELINE EJECUTADO EXITOSAMENTE ===")
print(df_logs.to_string(index=False))
print(f"\nReporte consolidado guardado en: {excel_path}")
