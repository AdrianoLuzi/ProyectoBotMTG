import requests

def hackear_api():
    api_url = "https://backend.commanderspellbook.com/find-my-combos"
    
    print("="*50)
    print("🕵️ INICIANDO FUERZA BRUTA CONTRA LA API")
    print("="*50)

    # Combo infinito súper conocido (sin apóstrofes para evitar errores de texto)
    cartas_combo = ["Scurry Oak", "Ivy Lane Denizen"]
    comandante = "Kenrith, the Returned King"
    
    # Las palabras clave secretas que podría estar esperando la API
    claves_a_probar = ["mainboard", "cards", "deck", "decklist", "library", "other"]
    
    for clave in claves_a_probar:
        print(f"\n🔍 Probando llave secreta: '{clave}'...")
        
        # Prueba A: Formato Diccionarios
        payload_a = {
            "commanders": [{"card": comandante}],
            clave: [{"card": carta} for carta in cartas_combo]
        }
        
        # Prueba B: Formato Strings (Texto simple)
        payload_b = {
            "commanders": [{"card": comandante}],
            clave: cartas_combo
        }
        
        for formato, payload in [("Diccionarios", payload_a), ("Strings", payload_b)]:
            res = requests.post(api_url, json=payload)
            if res.status_code == 200:
                datos = res.json().get('results', {})
                incluidos = len(datos.get('included', []))
                casi = len(datos.get('almostIncluded', []))
                
                print(f"   [{formato}] -> Combos exactos: {incluidos} | Casi combos: {casi}")
                
                if incluidos > 0 or casi > 0:
                    print(f"   🏆 ¡BINGO! La llave correcta es '{clave}' usando formato de {formato}.")
                    return
            else:
                print(f"   [{formato}] -> Rechazado (Error {res.status_code})")

if __name__ == "__main__":
    hackear_api()