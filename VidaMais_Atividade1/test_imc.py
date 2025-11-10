from imc import *
import pytest

def test_calcular_imc():
    assert calcular_imc(70, 1.75) == 22.86
    
def test_arredondamento_imc():
    imc = calcular_imc(65, 1.68)
    assert imc == round(imc, 2)

def test_altura():
    with pytest.raises(ValueError):
        calcular_imc(70, 0)

def test_classificar_imc():
    assert classificar_imc(17.9) == "Abaixo do peso"
    assert classificar_imc(22.0) == "Peso normal"
    assert classificar_imc(27.3) == "Sobrepeso"
    assert classificar_imc(33.0) == "Obesidade grau I"
    assert classificar_imc(37.0) == "Obesidade grau II"
    assert classificar_imc(45.0) == "Obesidade grau III"