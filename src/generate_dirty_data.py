import pandas as pd
import numpy as np
import os

np.random.seed(42)
os.makedirs("data/raw", exist_ok=True)

# 1. RETAIL / CONSUMO MASIVO
n_retail = 500
retail = pd.DataFrame({
    "id_venta": [f"VTA-{i:04d}" for i in range(1, n_retail + 1)],
    "fecha": np.random.choice(
        ["2026-10-01", "01/10/2026", "2026/10/15", "fecha_invalida", None],
        size=n_retail, p=[0.4, 0.3, 0.2, 0.05, 0.05]
    ),
    "categoria": np.random.choice(
        ["Electrónica", "electronica ", "Hogar", "Alimentos", "  Alimentos", None],
        size=n_retail
    ),
    "cantidad": np.random.choice([1, 2, 3, 5, -1, 0, np.nan], size=n_retail, p=[0.3, 0.25, 0.2, 0.1, 0.05, 0.05, 0.05]),
    "precio_unitario": np.round(np.random.uniform(50, 2500, size=n_retail), 2)
})
retail = pd.concat([retail, retail.sample(15, random_state=1)], ignore_index=True)
retail.to_csv("data/raw/retail_sucio.csv", index=False)

# 2. OPERACIONES LOGÍSTICAS
n_log = 400
logistica = pd.DataFrame({
    "id_envio": [f"ENV-{i:04d}" for i in range(1, n_log + 1)],
    "origen": np.random.choice(["CDMX", "cdmx ", "MTY", "GDL", "  GDL  ", None], size=n_log),
    "destino": np.random.choice(["Oaxaca", "Puebla", "Querétaro", "Mérida", None], size=n_log),
    "estatus": np.random.choice(["Entregado", "En tránsito", "Retrasado", "ENTREGADO", "N/A"], size=n_log),
    "dias_entrega": np.random.choice([1, 2, 3, 5, 10, -2, np.nan], size=n_log, p=[0.2, 0.3, 0.2, 0.1, 0.1, 0.05, 0.05]),
    "costo_flete": np.round(np.random.uniform(120, 1500, size=n_log), 2)
})
logistica = pd.concat([logistica, logistica.sample(10, random_state=2)], ignore_index=True)
logistica.to_csv("data/raw/logistica_sucio.csv", index=False)

# 3. CLIENTES / MARKETING
n_cli = 300
clientes = pd.DataFrame({
    "id_cliente": [f"CLI-{i:04d}" for i in range(1, n_cli + 1)],
    "nombre": np.random.choice(["Ana López", "  carlos pérez", "MARÍA GARCÍA", "Luis Hernández", None], size=n_cli),
    "correo": np.random.choice(
        ["cliente@correo.com", "sin_arroba.com", "USUARIO@GMAIL.COM", " ", None],
        size=n_cli, p=[0.5, 0.15, 0.2, 0.05, 0.1]
    ),
    "edad": np.random.choice([22, 29, 35, 44, 58, 150, -5, np.nan], size=n_cli, p=[0.18, 0.22, 0.2, 0.15, 0.1, 0.05, 0.05, 0.05]),
    "segmento": np.random.choice(["Premium", "Estándar", "Nuevo", "estandar", None], size=n_cli)
})
clientes = pd.concat([clientes, clientes.sample(12, random_state=3)], ignore_index=True)
clientes.to_csv("data/raw/clientes_sucio.csv", index=False)

print("Datasets sucios generados exitosamente en data/raw/")
