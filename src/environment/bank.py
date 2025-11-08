# src/environment/bank.py
from .entities import Persona, Ventanilla
from src.agent.peas import AgentePEAS

class Banco:
    def __init__(self, num_ventanillas: int):
        self.ventanillas = [Ventanilla(id_ventanilla=i+1) for i in range(num_ventanillas)]
        self.fila = []
        self.agente = AgentePEAS()
        self.nuevos_logs = []

    def llega_persona(self, tipo="normal"):
        # <--- CAMBIO AQUÍ: YA NO HACEMOS .clear() ---
        persona = Persona(tipo)
        self.fila.append(persona)
        self.nuevos_logs.append(f"INFO: Llega {persona.nombre} {persona} a la fila. (Total: {len(self.fila)})")

    def llamar_persona_especial(self, accion_agente: dict):
        persona = accion_agente["persona"]
        ventanilla = accion_agente["ventanilla"]
        indice = accion_agente["indice_en_fila"]
        
        persona_llamada = self.fila.pop(indice)
        ventanilla.ocupar(persona_llamada)
        
        log_msg = f"🤖 ALERTA AGENTE: ¡Atención especial! {persona_llamada.nombre} {persona_llamada} pasa a ventanilla {ventanilla.id}."
        self.nuevos_logs.append(log_msg)

    def asignar_ventanillas_normal(self):
        for v in self.ventanillas:
            if v.estado == "libre" and len(self.fila) > 0:
                if self.fila[0].tipo == "normal":
                    persona = self.fila.pop(0)
                    v.ocupar(persona)
                    self.nuevos_logs.append(f"INFO: {persona.nombre} {persona} (primero en fila) pasa a ventanilla {v.id}.")
                else:
                    break

    def avanzar_simulacion(self):
        # <--- CAMBIO AQUÍ: YA NO HACEMOS .clear() ---
        
        # 1. Ventanillas procesan
        for v in self.ventanillas:
            log_mensaje = v.avanzar_tiempo()
            if log_mensaje:
                self.nuevos_logs.append(log_mensaje)
            
        # 2. CICLO DEL AGENTE
        estado_actual = self.get_estado_para_agente()
        self.agente.percibir(estado_actual)
        accion_decision = self.agente.tomar_decision()

        if accion_decision:
            self.llamar_persona_especial(accion_decision)
        
        # 3. Lógica normal del banco
        self.asignar_ventanillas_normal()

    def get_estado_para_agente(self) -> dict:
        return {
            "ventanillas_libres": [v for v in self.ventanillas if v.estado == "libre"],
            "fila_completa": list(self.fila), 
            "hay_atencion_especial": any(p.tipo == "especial" for p in self.fila)
        }