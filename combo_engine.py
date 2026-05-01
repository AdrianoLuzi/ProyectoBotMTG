import requests
import json
import os
import time

class ComboEngine:
    def __init__(self):
        self.api_url = "https://json.commanderspellbook.com/variants.json"
        self.archivo_local = "combos_db.json"
        self.combos = []

    def cargar_base_datos(self):
        # Configuración: ¿Cada cuántos días queremos actualizar?
        dias_para_actualizar = 30
        segundos_limite = dias_para_actualizar * 24 * 60 * 60
        
        debe_descargar = False

        if os.path.exists(self.archivo_local):
            # Verificamos qué tan viejo es el archivo
            tiempo_creacion = os.path.getmtime(self.archivo_local)
            antiguedad = time.time() - tiempo_creacion
            
            if antiguedad > segundos_limite:
                print(f"📅 La base de datos tiene más de {dias_para_actualizar} días. Actualizando...")
                debe_descargar = True
            else:
                print("📁 Cargando base de datos local (Actualizada)...")
        else:
            print("🌐 No se encontró base de datos. Descargando por primera vez...")
            debe_descargar = True

        if debe_descargar:
            try:
                respuesta = requests.get(self.api_url)
                if respuesta.status_code == 200:
                    self.combos = respuesta.json()
                    with open(self.archivo_local, 'w', encoding='utf-8') as f:
                        json.dump(self.combos, f, ensure_ascii=False)
                    print("✅ Base de datos actualizada con éxito.")
                else:
                    print(f"❌ Error al descargar. Usando versión antigua si existe.")
                    if os.path.exists(self.archivo_local):
                        with open(self.archivo_local, 'r', encoding='utf-8') as f:
                            self.combos = json.load(f)
            except Exception as e:
                print(f"❌ Error de red: {e}")
        else:
            # Carga normal desde el disco
            with open(self.archivo_local, 'r', encoding='utf-8') as f:
                self.combos = json.load(f)

    def buscar_combos_en_mazo(self, comandantes, mainboard):
        if not self.combos:
            return []
            
        mazo_completo = set(comandantes + mainboard)
        print(f"⚙️ Analizando {len(mazo_completo)} cartas contra +4000 combos...")
        
        combos_encontrados = []
        casi_combos = 0
        
        # Spellbook puede devolver una lista o un dict con la llave 'variants'
        lista_datos = self.combos if isinstance(self.combos, list) else self.combos.get('variants', [])
        
        for combo in lista_datos:
            try:
                usos = combo.get('uses', [])
                cartas_combo = [uso.get('card', {}).get('name', '') for uso in usos]
                cartas_combo = [c for c in cartas_combo if c]
                
                if len(cartas_combo) < 2:
                    continue
                
                piezas_faltantes = set(cartas_combo) - mazo_completo
                
                if len(piezas_faltantes) == 0:
                    produces = combo.get('produces', [])
                    resultado = produces[0].get('name', 'Bucle Infinito') if produces else "Efecto letal"
                    
                    combo_str = " + ".join(sorted(cartas_combo))
                    if not any(c.get('id_unico') == combo_str for c in combos_encontrados):
                        combos_encontrados.append({
                            "id_unico": combo_str,
                            "cartas": cartas_combo,
                            "resultado": resultado
                        })
                
                elif len(piezas_faltantes) == 1:
                    casi_combos += 1
            except:
                continue
                
        if casi_combos > 0:
            print(f"\n💡 DATO CURIOSO: Estás a UNA sola carta de lograr otros {casi_combos} combos diferentes.")
            
        return combos_encontrados
                
    
                
        
                