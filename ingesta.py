"""
Script de ingesta de datos desde CoinPaprika API a MongoDB
NO requiere API key
"""

import requests
import pymongo

# Configuración
MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "taller4_db"
COLLECTION_NAME = "raw_data"
API_URL = "https://api.coinpaprika.com/v1/tickers"
LIMIT = 200


def connect_mongodb():
    """Conectar a MongoDB"""
    client = pymongo.MongoClient(MONGO_URI)
    db = client[DB_NAME]
    collection = db[COLLECTION_NAME]
    print(f"Conectado a MongoDB")
    return client, collection


def fetch_cryptocurrencies():
    """Descargar datos desde CoinPaprika API"""
    print(f"Descargando datos...")
    
    params = {"limit": LIMIT, "sort": "rank"}
    response = requests.get(API_URL, params=params, timeout=15)
    response.raise_for_status()
    
    data = response.json()
    print(f"Descargados {len(data)} registros")
    return data


def save_to_mongodb(collection, records):
    """Guardar registros en MongoDB sin modificar"""
    collection.delete_many({})
    result = collection.insert_many(records)
    print(f"Guardados {len(result.inserted_ids)} documentos")
    return len(result.inserted_ids)


def main():
    client, collection = connect_mongodb()
    
    try:
        data = fetch_cryptocurrencies()
        
        if data and len(data) >= 100:
            count = save_to_mongodb(collection, data)
            print(f"\nRESUMEN: {count} registros | BD: {DB_NAME} | Colección: {COLLECTION_NAME}")
            print(f"CUMPLE REQUISITO (100+ registros)")
        else:
            print(f"Solo {len(data)} registros")
    
    finally:
        client.close()
        print("Conexión cerrada")


if __name__ == "__main__":
    main()