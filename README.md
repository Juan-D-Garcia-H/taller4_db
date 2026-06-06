# Taller Unidad 4 - API de Criptomonedas (CoinPaprika)

## 📌 Descripción del Proyecto

Este proyecto realiza un flujo completo de Ciencia de Datos:

1. **Extracción**: Consume datos desde la API pública de CoinPaprika
2. **Almacenamiento**: Guarda los datos crudos en MongoDB
3. **Análisis**: Realiza un EDA (Análisis Exploratorio de Datos) con visualizaciones

## 🪙 API Utilizada

- **Nombre**: CoinPaprika API
- **URL**: https://api.coinpaprika.com/v1/tickers
- **Documentación**: https://api.coinpaprika.com/
- **Características**:
  - ✅ No requiere API key
  - ✅ Datos reales de producción
  - ✅ 200+ criptomonedas descargadas

## 📊 Datos Obtenidos

Se descargan 200 criptomonedas con los siguientes campos:

| Campo | Descripción |
|-------|-------------|
| name | Nombre de la criptomoneda |
| symbol | Símbolo/ticker |
| rank | Ranking por capitalización |
| price_usd | Precio en USD |
| market_cap_usd | Capitalización de mercado |
| volume_24h_usd | Volumen de trading en 24h |
| change_24h_percent | Cambio porcentual en 24h |
| circulating_supply | Suministro circulante |

## 🛠️ Requisitos Previos

- Python 3.10 o superior
- MongoDB instalado y ejecutándose
- Pip (gestor de paquetes)

## 📦 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/Juan-D-Garcia-H/taller4_db.git
cd taller4_db
```
### 2. Crear entorno virtual
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```
### 3. Instalar dependencias
```bash
# Opción 1: Con pip
pip install -r requirements.txt

# Opción 2: Con uv (recomendado)

# Instalar uv si no lo tienes:

# Linux/Mac:
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell como administrador):
irm https://astral.sh/uv/install.ps1 | iex

# Luego instalar dependencias:
uv pip install -r requirements.txt
```

### 4. Verificar que MongoDB está corriendo
```bash
# Linux/Mac
mongod --version

# Verificar estado

# Linux
sudo systemctl status mongod  

# Windows
net start MongoDB

# Mac
brew services start mongodb-community
```

## 🚀 Ejecución

### Paso 1: Ingesta de datos
```bash
python ingesta.py

# Salida esperada:
Conectado a MongoDB
Descargando datos...
Descargados 200 registros
Guardados 200 documentos
CUMPLE REQUISITO (100+ registros)
```

### Paso 2: Análisis de datos
```bash
jupyter notebook analisis.ipynb
```
