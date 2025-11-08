# test_terminal.py
import time
import random
from src.environment.bank import Banco  # Importamos la clase Banco

# --- Parámetros de la Simulación ---
NUM_VENTANILLAS = 3
PASOS_DE_SIMULACION = 30
PROBABILIDAD_LLEGADA_PERSONA = 0.5
PROBABILIDAD_LLEGADA_ESPECIAL = 0.2
LIMITE_FILA = 10 # <--- Añadido para simular las reglas de auto
TIEMPO_PAUSA = 1.0 # (Segundos)

# -----------------------------------------------------------------

def ejecutar_simulacion():
    print("--- INICIANDO SIMULACIÓN DE BANCO (MODO TERMINAL) ---")
    
    banco = Banco(num_ventanillas=NUM_VENTANILLAS)
    print(f"Banco creado con {NUM_VENTANILLAS} ventanillas.")
    print(f"Simulando {PASOS_DE_SIMULACION} pasos de tiempo...")
    time.sleep(2)

    for i in range(PASOS_DE_SIMULACION):
        print(f"\n--- PASO DE TIEMPO {i+1} / {PASOS_DE_SIMULACION} ---")

        # <--- CAMBIO IMPORTANTE: Limpiamos los logs del paso anterior ---
        banco.nuevos_logs.clear()

        # 1. Simular la llegada de nuevas personas (aleatorio)
        if len(banco.fila) < LIMITE_FILA:
            if random.random() < PROBABILIDAD_LLEGADA_PERSONA:
                if random.random() < PROBABILIDAD_LLEGADA_ESPECIAL:
                    banco.llega_persona("especial")
                else:
                    banco.llega_persona("normal")
        
        # 2. El banco y el agente "viven" un paso
        banco.avanzar_simulacion()
        
        # 3. Imprimir los "Logs" (el estado actual)
        print("\n[ESTADO ACTUAL]")
        
        # Mostrar Fila
        fila_visual = [f"{p.nombre} {str(p)}" for p in banco.fila] 
        print(f"Fila ({len(banco.fila)}): {' | '.join(fila_visual) or '--- Vacía ---'}")

        # Mostrar Ventanillas
        for v in banco.ventanillas:
            if v.estado == "libre":
                print(f"  Ventanilla {v.id}: 🟢 LIBRE")
            else:
                print(f"  Ventanilla {v.id}: 🔴 OCUPADA ({v.persona_atendida.nombre} {v.persona_atendida} - {v.tiempo_restante}t)")
        
        # <--- CAMBIO IMPORTANTE: Leemos la lista de logs ---
        print("\n[LOGS DEL PASO]")
        if banco.nuevos_logs:
            for log_msg in banco.nuevos_logs:
                # Damos formato a los logs para que se vean bien
                if "🤖 ALERTA AGENTE" in log_msg:
                    print(f"  >> {log_msg} <<")
                elif "✅ Transacción" in log_msg:
                    print(f"  -> {log_msg}")
                else:
                    print(f"  - {log_msg}")
        else:
            print("  (Sin eventos)")

        # 4. Pausa para poder leer
        time.sleep(TIEMPO_PAUSA)

    print("\n--- SIMULACIÓN TERMINADA ---")

# --- Punto de entrada para ejecutar el script ---
if __name__ == "__main__":
    ejecutar_simulacion()