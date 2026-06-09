import pandas as pd
import uuid
import time
import random
from datetime import datetime

# Función para obtener los datos de una liga
def get_data(url, liga):
    tiempo = [1, 3, 2]
    time.sleep(random.choice(tiempo))  # Simula un retardo aleatorio en la descarga
    df = pd.read_html(url)  # Lee las tablas de la URL proporcionada
    df = pd.concat([df[0], df[1]], ignore_index=True, axis=1)  # Combina tablas
    df = df.rename(columns={0: 'EQUIPO', 1: 'J', 2: 'G', 3: 'E', 4: 'P', 5: 'GF', 6: 'GC', 7: 'DIF', 8: 'PTS'})
    df['EQUIPO'] = df['EQUIPO'].apply(lambda x: x[5:] if x[:2].isnumeric() else x[4:])  # Limpia nombres de equipo
    df['LIGA'] = liga  # Agrega columna de liga

    # Fecha de creación
    run_date = datetime.now().strftime("%Y-%m-%d")
    df['CREATED_AT'] = run_date

    return df

# Función para procesar datos de todas las ligas
def data_processing(df_ligas):
    dfs = []
    for i in range(len(df_ligas)):
        df = get_data(df_ligas['URL'][i], df_ligas['LIGA'][i])
        dfs.append(df)

    df_final = pd.concat(dfs, ignore_index=True)

    equipos = df_final['EQUIPO'].unique()
    df_team = pd.DataFrame({
        'EQUIPO': equipos,
        'ID_TEAM': [id_generator(team) for team in equipos]
    })

    df_final = pd.merge(df_final, df_team, how='inner', on='EQUIPO')
    return df_final[['ID_TEAM', 'EQUIPO', 'J', 'G', 'E', 'P', 'GF', 'GC', 'DIF', 'PTS', 'LIGA', 'CREATED_AT']]

# URLs de las ligas y sus nombres
url = [
    'https://www.espn.com.co/futbol/posiciones/_/liga/esp.1',
    'https://www.espn.com.co/futbol/posiciones/_/liga/eng.1',
    'https://www.espn.com.co/futbol/posiciones/_/liga/ita.1',
    'https://www.espn.com.co/futbol/posiciones/_/liga/ger.1',
    'https://www.espn.com.co/futbol/posiciones/_/liga/fra.1',
    'https://www.espn.com.co/futbol/posiciones/_/liga/por.1',
    'https://www.espn.com.co/futbol/posiciones/_/liga/ned.1'
]
ligas = ['ESPAÑA', 'INGLATERRA', 'ITALIA', 'GERMANY', 'FRANCIA', 'PORTUGAL', 'HOLANDA']

# DataFrame de ligas y URLs
df_ligas = pd.DataFrame({
    'LIGA': ligas,
    'URL': url
})

# Función para generar un ID único por equipo
def id_generator(team):
    return str(uuid.uuid5(uuid.NAMESPACE_DNS, str(team)))[:8]


if __name__ == "__main__":
    data_processing(df_ligas).to_csv('football_positions.csv', index=False)
