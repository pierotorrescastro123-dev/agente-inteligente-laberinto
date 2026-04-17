# Versión final optimizada del agente

from entorno import Agente


class MiAgente(Agente):
    def __init__(self):
        super().__init__(nombre="Mi Agente")
        self.visitados = set()

    def al_iniciar(self):
        self.visitados = set()

    def decidir(self, percepcion):
        pos = percepcion['posicion']
        self.visitados.add(pos)

        direcciones = {
            'arriba': (-1, 0),
            'abajo': (1, 0),
            'izquierda': (0, -1),
            'derecha': (0, 1)
        }

        # Si la meta está al lado, ir directo
        for direccion in self.ACCIONES:
            if percepcion[direccion] == 'meta':
                return direccion

        movimientos = []

        for direccion, (dx, dy) in direcciones.items():
            estado = percepcion[direccion]

            if estado == 'libre':
                nueva_pos = (pos[0] + dx, pos[1] + dy)
                utilidad = 0

                # Penaliza repetir posiciones
                if nueva_pos in self.visitados:
                    utilidad -= 2
                else:
                    utilidad += 1

                # Premia avanzar hacia la meta
                if 'direccion_meta' in percepcion:
                    if direccion in percepcion['direccion_meta']:
                        utilidad += 3

                movimientos.append((utilidad, direccion))

        if movimientos:
            movimientos.sort(reverse=True)
            return movimientos[0][1]

        return 'abajo'
