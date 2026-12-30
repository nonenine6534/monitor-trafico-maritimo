from main import Buque, ordenar_por_riesgo, resumen


def test_tcpa():
    assert Buque("A", 6, 12).tcpa_min == 30.0  # 6 millas a 12 nudos = 30 min
    assert Buque("B", 6, 0).tcpa_min is None
    assert Buque("C", 6, -5).tcpa_min is None  # se aleja


def test_riesgo():
    assert Buque("A", 1.5, 12).riesgo == "alto"    # muy cerca
    assert Buque("B", 10, 60).riesgo == "alto"     # TCPA 10 min
    assert Buque("C", 5, 10).riesgo == "medio"     # TCPA 30, distancia < 6
    assert Buque("D", 8, 10).riesgo == "bajo"      # TCPA 48 min
    assert Buque("E", 1, -3).riesgo == "bajo"       # cerca pero alejándose


def test_orden_y_resumen_y_validacion():
    buques = [Buque("Lejos", 8, 10), Buque("Cerca", 1.5, 12),
              Buque("Medio", 5, 10)]
    assert [b.nombre for b in ordenar_por_riesgo(buques)] == \
        ["Cerca", "Medio", "Lejos"]
    assert resumen(buques) == {"alto": 1, "medio": 1, "bajo": 1}
    try:
        Buque("Mal", -1, 5)
        assert False
    except ValueError:
        pass


if __name__ == "__main__":
    test_tcpa()
    test_riesgo()
    test_orden_y_resumen_y_validacion()
    print("OK 3 pruebas")
