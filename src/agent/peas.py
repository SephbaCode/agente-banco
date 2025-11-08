# src/agent/peas.py

class AgentePEAS:
    """
    Implementa el agente inteligente.
    Su trabajo es monitorear el entorno y dar una alerta/acción
    cuando se cumple la condición de "atención especial".
    """
    
    def __init__(self):
        # Este agente no necesita mucho estado interno (memoria)
        self.percepcion_actual = {}

    def percibir(self, estado_banco: dict):
        """
        P (Percept - Percepción): 
        Recibe el estado actual del banco.
        """
        self.percepcion_actual = estado_banco

    def tomar_decision(self) -> dict | None:
        """
        Función de Agente: 
        Evalúa la percepción y decide una acción.
        Retorna un diccionario de 'acción' si debe intervenir, 
        o None si no hace nada.
        """
        
        # Leemos la percepción
        ventanillas_libres = self.percepcion_actual.get("ventanillas_libres", [])
        hay_atencion_especial = self.percepcion_actual.get("hay_atencion_especial", False)

        # Esta es la REGLA del agente
        if hay_atencion_especial and len(ventanillas_libres) > 0:
            # ¡CONDICIÓN DE ALERTA!
            # El agente decide "intervenir"
            
            # Buscamos a la primera persona especial en la fila
            persona_especial = None
            fila = self.percepcion_actual.get("fila_completa", [])
            for i, p in enumerate(fila):
                if p.tipo == "especial":
                    # Encontramos a la persona y su índice
                    persona_especial = p
                    indice_en_fila = i
                    break
            
            # Seleccionamos la primera ventanilla libre
            ventanilla_destino = ventanillas_libres[0]

            if persona_especial:
                return {
                    "accion": "llamar_atencion_especial",
                    "persona": persona_especial,
                    "indice_en_fila": indice_en_fila,
                    "ventanilla": ventanilla_destino
                }
        
        # Si no se cumple la regla, el agente no hace nada
        return None