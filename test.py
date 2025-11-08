# test_terminal.py
import time
import random
from src.environment.bank import Banco
# --- Parámetros de la Simulación ---
NUM_VENTANILLAS = 3
PASOS_DE_SIMULACION = 30  # Cuántos "ticks" de tiempo queremos simular
PROBABILIDAD_LLEGADA_PERSONA = 0.5  # 50% de chance de que llegue alguien
PROBABILIDAD_LLEGADA_ESPECIAL = 0.2 # De los que llegan, 20% son "especial"

# -----------------------------------------------------------------

def ejecutar_simulacion():
    print("--- INICIANDO SIMULACIÓN DE BANCO (MODO TERMINAL) ---")
    
    # 1. Creamos el Entorno (Banco) y su Agente
    banco = Banco(num_ventanillas=NUM_VENTANILLAS)

    # 2. Bucle principal de simulación
    for i in range(PASOS_DE_SIMULACION):
        print(f"\n--- PASO DE TIEMPO {i+1} / {PASOS_DE_SIMULACION} ---")

        # 3. Simular la llegada de nuevas personas (aleatorio)
        if random.random() < PROBABILIDAD_LLEGADA_PERSONA:
            if random.random() < PROBABILIDAD_LLEGADA_ESPECIAL:
                banco.llega_persona("especial")
            else:
                banco.llega_persona("normal")
        
        # 4. El banco y el agente "viven" un paso
        # (Aquí ocurren la percepción, decisión y acción)
        banco.avanzar_simulacion()
        
        # 5. Imprimir los "Logs" (el estado actual)
        print("\n[ESTADO ACTUAL]")
        
        # Mostrar Fila
        # Usamos __repr__ que definimos en Persona (🚶/♿)
        fila_visual = [str(p) for p in banco.fila] 
        print(f"Fila ({len(banco.fila)}): {' '.join(fila_visual)}")

        # Mostrar Ventanillas
        for v in banco.ventanillas:
            if v.estado == "libre":
                print(f"  Ventanilla {v.id}: 🟢 LIBRE")
            else:
                print(f"  Ventanilla {v.id}: 🔴 OCUPADA ({v.persona_atendida} - {v.tiempo_restante}t)")
        
        # Mostrar Alerta del Agente (si hubo una)
        if banco.ultima_alerta_agente:
            print(f"\n  >> ALERTA DEL AGENTE: {banco.ultima_alerta_agente} <<")

        # 6. Pausa para poder leer
        time.sleep(1.5) # Pausa de 1.5 segundos

    print("\n--- SIMULACIÓN TERMINADA ---")

# --- Punto de entrada para ejecutar el script ---
if __name__ == "__main__":
    ejecutar_simulacion()