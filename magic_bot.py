from moxfield_api import MoxfieldDownloader
from combo_engine import ComboEngine

def main():
    print("="*50)
    print("🧙‍♂️ ANALIZADOR DE COMBOS DE COMMANDER 🧙‍♂️")
    print("="*50)

    url_mazo = input("\n🔗 Pega el enlace de tu mazo de Moxfield: ").strip()

    descargador = MoxfieldDownloader()
    # Ahora atrapamos tanto al comandante como a las cartas
    comandantes, mi_mazo = descargador.obtener_cartas(url_mazo)

    if not mi_mazo and not comandantes:
        print("\n❌ No se pudo procesar el mazo. Saliendo...")
        return

    motor = ComboEngine()
    motor.cargar_base_datos()

    # Enviamos ambas listas
    combos_descubiertos = motor.buscar_combos_en_mazo(comandantes, mi_mazo)

    print("\n" + "="*50)
    print(f"📊 RESULTADOS DEL ANÁLISIS")
    print("="*50)
    
    if combos_descubiertos:
        print(f"🚨 ¡Peligro! Se encontraron {len(combos_descubiertos)} combos en este mazo:\n")
        for i, combo in enumerate(combos_descubiertos, 1):
            print(f"Combo {i}:")
            print(f" 🃏 Piezas: {' + '.join(combo['cartas'])}")
            print(f" 💥 Resultado principal: {combo['resultado']}\n")
    else:
        print("🟢 No se encontraron combos infinitos registrados en este mazo. ¡Es un mazo justo!")

if __name__ == "__main__":
    main()