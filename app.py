# app.py
import streamlit as st
import time
import random  # <--- NUEVO
from src.environment.bank import Banco

# --- 1. Configuración de la Página ---
st.set_page_config(
    page_title="Simulador de Banco 🏦",
    page_icon="🏦",
    layout="wide"
)
st.title("Simulador de Agencia Bancaria con Agente PEAS 🧠")

# --- Parámetros de Simulación Automática ---
MAX_FILA = 10
PROB_LLEGADA_PERSONA = 0.6  # 60% de chance
PROB_LLEGADA_ESPECIAL = 0.15 # De ese 60%, un 15% son especiales

# --- 2. Inicialización del Estado ---
if 'banco' not in st.session_state:
    st.session_state.banco = Banco(num_ventanillas=3)
    st.session_state.logs = ["INFO: Simulación iniciada. Presione los botones para comenzar."]
    # <--- NUEVO: Estado para Play/Pause ---
    st.session_state.running = False

def agregar_logs(nuevos_logs):
    if nuevos_logs:
        for log in reversed(nuevos_logs):
            st.session_state.logs.insert(0, log)
        st.session_state.logs.insert(len(nuevos_logs), "--- Paso Siguiente ---")

# <--- NUEVO: Lógica de Simulación Automática ---
# Esto se ejecuta ANTES que los botones manuales
if st.session_state.running:
    banco = st.session_state.banco
    banco.nuevos_logs.clear() # Limpiamos los logs del paso anterior

    # 1. Simular llegadas (con límite de fila)
    if len(banco.fila) < MAX_FILA:
        if random.random() < PROB_LLEGADA_PERSONA:
            if random.random() < PROB_LLEGADA_ESPECIAL:
                banco.llega_persona("especial") # Esto añade su propio log
            else:
                banco.llega_persona("normal") # Esto añade su propio log
    
    # 2. Avanzar simulación
    banco.avanzar_simulacion() # Esto añade el resto de logs
    
    # 3. Registrar los logs recolectados
    agregar_logs(banco.nuevos_logs)

# --- 3. Barra Lateral (Controles) ---
st.sidebar.header("Simulación Automática")

# <--- NUEVO: Botones Play/Pause en columnas ---
col1, col2 = st.sidebar.columns(2)
if col1.button("▶️ Iniciar Auto"):
    st.session_state.running = True

if col2.button("⏸️ Pausar Auto"):
    st.session_state.running = False

st.sidebar.markdown("---")
st.sidebar.header("Controles Manuales")

if st.sidebar.button("Avanzar 1 Paso ⏭️"):
    # <--- CAMBIO AQUÍ: Limpiamos logs antes de actuar ---
    st.session_state.banco.nuevos_logs.clear()
    st.session_state.banco.avanzar_simulacion()
    agregar_logs(st.session_state.banco.nuevos_logs)

st.sidebar.markdown("---")

if st.sidebar.button("Llega Persona (Normal) 🚶"):
    # <--- CAMBIO AQUÍ: Limpiamos logs antes de actuar ---
    st.session_state.banco.nuevos_logs.clear()
    st.session_state.banco.llega_persona(tipo="normal")
    agregar_logs(st.session_state.banco.nuevos_logs)

if st.sidebar.button("Llega Persona (Especial) ♿"):
    # <--- CAMBIO AQUÍ: Limpiamos logs antes de actuar ---
    st.session_state.banco.nuevos_logs.clear()
    st.session_state.banco.llega_persona(tipo="especial")
    agregar_logs(st.session_state.banco.nuevos_logs)

st.sidebar.markdown("---")
if st.sidebar.button("REINICIAR SIMULACIÓN 🔄"):
    del st.session_state.banco
    del st.session_state.logs
    st.session_state.running = False # Detenemos la simulación
    st.rerun()

# --- 4. Interfaz Principal (Sin cambios aquí) ---

st.header("Ventanillas")
ventanillas = st.session_state.banco.ventanillas
cols = st.columns(len(ventanillas))
for i, v in enumerate(ventanillas):
    with cols[i]:
        if v.estado == "libre":
            st.metric(label=f"Ventanilla {v.id}", value="🟢 LIBRE")
        else:
            st.metric(label=f"Ventanilla {v.id}", 
                      value="🔴 OCUPADA",
                      delta=f"{v.persona_atendida.nombre} {v.persona_atendida} (Tiempo: {v.tiempo_restante}t)", 
                      delta_color="off")

st.markdown("---")
st.header("Fila de Espera")
fila_actual = st.session_state.banco.fila
fila_visual = [f"{p.nombre} {str(p)}" for p in fila_actual]  
if fila_visual:
    st.subheader(f"Personas en fila ({len(fila_visual)}):")
    st.write(" | ".join(fila_visual))
else:
    st.subheader("--- Fila Vacía ---")

st.markdown("---")
st.header("Logs de Simulación (Persistente)")
log_string = "\n".join(st.session_state.logs)
st.code(log_string, language="log")


# --- 5. El "Truco" del Bucle (¡Al final de todo!) ---
if st.session_state.running:
    time.sleep(2) # Espera 2 segundos
    st.rerun()    # Vuelve a ejecutar el script desde arriba