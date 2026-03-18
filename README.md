# Voltage Plus Dashboard

Cliente API para gestión de estaciones de carga power bank.

## Documentación API

- **Base URL**: `https://developer.chargenow.top/cdb-open-api/v1`
- **Auth**: Basic Authentication
- **Docs**: https://s.apifox.cn/4855b8fe-4c43-48f6-8bd6-37cc29b98fe5

## Requisitos

- Python 3.8+
- requests

## Instalación

```bash
pip install requests
```

## Configuración

```bash
cp .env.example .env
# Editar .env con tus credenciales
```

## Uso

```python
from voltage_client import VoltageClient

client = VoltageClient("tu_usuario", "tu_password")
data = client.get_device_info("DTA34039")
print(data)
```
