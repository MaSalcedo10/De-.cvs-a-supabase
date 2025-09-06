import pandas as pd
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "anuario.settings")
django.setup()

from estudiantes.models import Estudiante


df = pd.read_csv('Estudiantes.csv', encoding='latin1', sep=';')
df = df.dropna()  # Elimina filas vacías
df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)  # Quita espacios

for _, row in df.iterrows():
    print(f"Insertando: {row['nombres']} {row['apellidos']}")
    Estudiante.objects.create(
        curso=row['Curso'],
        apellidos=row['apellidos'],
        nombres=row['nombres'],
        codigo_foto=row['codigo_foto']
    )
