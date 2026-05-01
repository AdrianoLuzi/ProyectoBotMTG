import requests

def probar_api():
    api_url = "https://backend.commanderspellbook.com/find-my-combos"
    
    print("="*50)
    print("🕵️ INICIANDO PRUEBA DE CONEXIÓN DIRECTA")
    print("="*50)
    
    # Prueba 1: Formato Estricto (Todo Diccionarios)
    payload_estricto = {
        "commanders": [{"card": "Kenrith, the Returned King"}], 
        "mainboard": [{"card": "Thassa's Oracle"}, {"card": "Demonic Consultation"}]
    }
    
    print("\n--- PRUEBA 1: Formato Estricto (Diccionarios) ---")
    respuesta1 = requests.post(api_url, json=payload_estricto)
    if respuesta1.status_code == 200:
        combos = respuesta1.json().get('results', {}).get('included', [])
        print(f"✅ Combos encontrados: {len(combos)}")
        if combos:
            nombres = [carta['card']['name'] for carta in combos[0].get('uses', [])]
            print(f"🃏 Combo detectado: {' + '.join(nombres)}")
    else:
        print(f"❌ Error {respuesta1.status_code}: {respuesta1.text}")

    # Prueba 2: Formato Asimétrico (Comandante Dic, Mainboard Texto)
    payload_asimetrico = {
        "commanders": [{"card": "Kenrith, the Returned King"}], 
        "mainboard": ["Thassa's Oracle", "Demonic Consultation"]
    }
    
    print("\n--- PRUEBA 2: Formato Asimétrico (Texto Mixto) ---")
    respuesta2 = requests.post(api_url, json=payload_asimetrico)
    if respuesta2.status_code == 200:
        combos = respuesta2.json().get('results', {}).get('included', [])
        print(f"✅ Combos encontrados: {len(combos)}")
        if combos:
            nombres = [carta['card']['name'] for carta in combos[0].get('uses', [])]
            print(f"🃏 Combo detectado: {' + '.join(nombres)}")
    else:
        print(f"❌ Error {respuesta2.status_code}: {respuesta2.text}")

if __name__ == "__main__":
    probar_api()