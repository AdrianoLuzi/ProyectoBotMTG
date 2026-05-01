from curl_cffi import requests
import re

class MoxfieldDownloader:
    def _extraer_id(self, url):
        match = re.search(r'decks/([a-zA-Z0-9_-]+)', url)
        if match:
            return match.group(1)
        return None

    def obtener_cartas(self, url):
        deck_id = self._extraer_id(url)
        
        if not deck_id:
            print("❌ URL no válida.")
            return [], []

        api_url = f"https://api.moxfield.com/v2/decks/all/{deck_id}"
        print(f"🥷 Evadiendo seguridad de Moxfield para el mazo: {deck_id}...")
        respuesta = requests.get(api_url, impersonate="chrome")

        if respuesta.status_code == 200:
            datos = respuesta.json()
            
            # MAGIA APLICADA: Extraemos comandante y mainboard por separado
            comandantes = list(datos.get('commanders', {}).keys())
            mainboard = list(datos.get('mainboard', {}).keys())

            print(f"✅ ¡Hack completado! Comandante(s): {comandantes}")
            return comandantes, mainboard
        else:
            print(f"❌ Sigue bloqueando. Código {respuesta.status_code}")
            return [], []
