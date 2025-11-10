from eficiencia_motor import *

def test_calcular_eficiencia():
    assert calcular_eficiencia(900, 1000) == 90.0

def test_arredondamento_eficiencia():
    eficiencia = calcular_eficiencia(855, 1000)
    assert eficiencia == round(eficiencia, 2)


def test_classificar_eficiencia():
    assert classificar_eficiencia(75.0) == "IE1 - Baixa eficiência"
    assert classificar_eficiencia(85.0) == "IE2 - Eficiência média"
    assert classificar_eficiencia(92.0) == "IE3 - Alta eficiência"


def test_analise_motor():
    assert calcular_eficiencia(880, 1000) == 88.0
    assert classificar_eficiencia(85.0) == "IE2 - Eficiência média"