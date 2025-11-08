# src/environment/entities.py
import random

NOMBRES_EJEMPLO = [
    "Ana", "Luis", "Carmen", "David", "Elena", "Juan", "Isabel", "Marco",
    "Lucía", "Pedro", "Sofía", "Carlos", "María", "Javier", "Paula", "Miguel"
]

class Persona:
    def __init__(self, tipo="normal"):
        self.tipo = tipo
        self.nombre = random.choice(NOMBRES_EJEMPLO)
        self.tiempo_atencion = random.randint(3, 10) 

    def __repr__(self):
        return "♿" if self.tipo == "especial" else "🚶"

class Ventanilla:
    def __init__(self, id_ventanilla):
        self.id = id_ventanilla
        self.estado = "libre"
        self.persona_atendida = None
        self.tiempo_restante = 0

    def ocupar(self, persona: Persona):
        self.estado = "ocupada"
        self.persona_atendida = persona
        self.tiempo_restante = persona.tiempo_atencion

    def avanzar_tiempo(self) -> str | None:
        """
        Avanza la simulación un paso de tiempo.
        Retorna un string de log si la transacción terminó, None de lo contrario.
        """
        if self.estado == "ocupada":
            self.tiempo_restante -= 1
            if self.tiempo_restante <= 0:
                self.estado = "libre"
                persona_que_termino = self.persona_atendida
                self.persona_atendida = None
                
                # <--- CAMBIO AQUÍ: Retornamos el log en vez de imprimir ---
                log_msg = f"✅ Transacción completada para {persona_que_termino.nombre}. Mensaje enviado."
                return log_msg
                
        return None # No pasó nada