"""Monitor de tráfico marítimo: riesgo de aproximación (datos ficticios).

Cada buque trae distancia en millas y velocidad de cierre en nudos
(positiva si se acerca). Con eso se estima el tiempo hasta el punto de
máxima aproximación en línea recta (TCPA simplificado) y se clasifica
el riesgo. Es un modelo educativo, no un sistema anticolisión real.
"""
from dataclasses import dataclass


@dataclass
class Buque:
    nombre: str
    distancia: float        # millas
    velocidad_cierre: float  # nudos; <= 0 si se aleja o va en paralelo

    def __post_init__(self):
        if self.distancia < 0:
            raise ValueError("la distancia no puede ser negativa")

    @property
    def tcpa_min(self):
        """Minutos hasta la máxima aproximación; None si no se acerca."""
        if self.velocidad_cierre <= 0:
            return None
        return self.distancia / self.velocidad_cierre * 60

    @property
    def riesgo(self):
        tcpa = self.tcpa_min
        if tcpa is None:
            return "bajo"
        if self.distancia < 2 or tcpa < 15:
            return "alto"
        if self.distancia < 6 or tcpa < 30:
            return "medio"
        return "bajo"


ORDEN_RIESGO = {"alto": 0, "medio": 1, "bajo": 2}


def ordenar_por_riesgo(buques):
    """Alto riesgo primero; dentro del nivel, el TCPA menor primero."""
    return sorted(
        buques,
        key=lambda b: (ORDEN_RIESGO[b.riesgo],
                       b.tcpa_min if b.tcpa_min is not None else float("inf")),
    )


def resumen(buques):
    conteo = {"alto": 0, "medio": 0, "bajo": 0}
    for b in buques:
        conteo[b.riesgo] += 1
    return conteo


def demo():
    buques = [Buque("Buque Alfa", 1.5, 12), Buque("Buque Bravo", 8, 10),
              Buque("Buque Charlie", 4, -3), Buque("Buque Delta", 5, 20)]
    print("Tráfico ordenado por riesgo:")
    for b in ordenar_por_riesgo(buques):
        tcpa = f"{b.tcpa_min:.0f} min" if b.tcpa_min is not None else "se aleja"
        print(f"- {b.nombre}: {b.distancia} millas, TCPA {tcpa}, riesgo {b.riesgo}")
    print("Resumen:", resumen(buques))
    return buques


if __name__ == "__main__":
    demo()
