import os
import base64
import requests
from typing import Optional, Dict, Any

BASE_URL = "https://developer.chargenow.top/cdb-open-api/v1"


class VoltageClient:
    def __init__(self, username: str, password: str):
        self.username = username
        self.password = password
        self.session = requests.Session()
        
        credentials = f"{username}:{password}"
        encoded = base64.b64encode(credentials.encode()).decode()
        self.session.headers.update({
            "Authorization": f"Basic {encoded}",
            "Content-Type": "application/json"
        })
    
    def get_device_info(self, device_id: str) -> Dict[str, Any]:
        response = self.session.get(
            f"{BASE_URL}/rent/cabinet/query",
            params={"deviceId": device_id}
        )
        response.raise_for_status()
        return response.json()
    
    def check_device_online(self, device_id: str) -> bool:
        data = self.get_device_info(device_id)
        return data.get("data", {}).get("cabinet", {}).get("online", False)
    
    def get_available_slots(self, device_id: str) -> int:
        data = self.get_device_info(device_id)
        return data.get("data", {}).get("cabinet", {}).get("emptySlots", 0)
    
    def get_batteries_status(self, device_id: str) -> list:
        data = self.get_device_info(device_id)
        return data.get("data", {}).get("batteries", [])
    
    def get_price_info(self, device_id: str) -> Dict[str, Any]:
        data = self.get_device_info(device_id)
        return data.get("data", {}).get("priceStrategy", {})
    
    def get_shop_info(self, device_id: str) -> Dict[str, Any]:
        data = self.get_device_info(device_id)
        return data.get("data", {}).get("shop", {})


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 3:
        print("Uso: python voltage_client.py <usuario> <password> [device_id]")
        sys.exit(1)
    
    user = sys.argv[1]
    pwd = sys.argv[2]
    device = sys.argv[3] if len(sys.argv) > 3 else "DTA34039"
    
    client = VoltageClient(user, pwd)
    
    print(f"Consultando dispositivo: {device}")
    info = client.get_device_info(device)
    print(info)
