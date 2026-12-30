# Monitor de tráfico marítimo

Clasifica buques por distancia y riesgo de aproximación. Proyecto educativo de práctica de Carlos Destrades (nonenine6534), con datos ficticios. Es un modelo simplificado, no un sistema anticolisión real.

## Problema que resuelve

El buque más cercano no siempre es el más urgente: uno a 8 millas que cierra rápido puede exigir atención antes que uno a 4 millas que se aleja. Este monitor estima el **TCPA** (minutos hasta la máxima aproximación, a partir de distancia y velocidad de cierre) y clasifica el riesgo combinando distancia y TCPA, para ordenar el tráfico por urgencia real.

## Cómo ejecutarlo

```bash
python3 main.py
python3 test_main.py
```

Sin dependencias externas (solo biblioteca estándar de Python).

## Ejemplo

```text
Tráfico ordenado por riesgo:
- Buque Alfa: 1.5 millas, TCPA 8 min, riesgo alto
- Buque Delta: 5 millas, TCPA 15 min, riesgo medio
- Buque Bravo: 8 millas, TCPA 48 min, riesgo bajo
- Buque Charlie: 4 millas, TCPA se aleja, riesgo bajo
Resumen: {'alto': 1, 'medio': 1, 'bajo': 2}
```

Charlie está más cerca que Bravo y Delta, pero se aleja: por eso va último.

## Mejora del 2026-12-30

- TCPA simplificado y riesgo alto/medio/bajo por distancia y tiempo, con buques que se alejan en riesgo bajo.
- Orden por riesgo y TCPA, resumen por nivel y validación de distancia.
- `test_main.py` con 3 pruebas: TCPA, clasificación de riesgo y orden/resumen.
