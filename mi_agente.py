class MiAgente:
    def __init__(self):
        self.visitados = set()

    def decidir(self, percepcion):
        pos = percepcion['posicion']
        self.visitados.add(pos)

        movimientos = []

        direcciones = {
            'arriba': (-1, 0),
            'abajo': (1, 0),
            'izquierda': (0, -1),
            'derecha': (0, 1)
        }

        # 1. Si ve la meta, ir directo
        for dir, valor in percepcion.items():
            if valor == 'meta':
                return dir

        # 2. Evaluar utilidad de cada movimiento
        for dir, (dx, dy) in direcciones.items():
            estado = percepcion.get(dir)

            if estado == 'libre':
                nueva_pos = (pos[0] + dx, pos[1] + dy)

                utilidad = 0

                # Penalizar si ya visitó
                if nueva_pos in self.visitados:
                    utilidad -= 2
                else:
                    utilidad += 1

                # Bonus si va hacia la meta
                if 'direccion_meta' in percepcion:
                    if dir in percepcion['direccion_meta']:
                        utilidad += 3

                movimientos.append((utilidad, dir))

        # 3. Elegir mejor movimiento
        if movimientos:
            movimientos.sort(reverse=True)
            return movimientos[0][1]

        return 'arriba'
