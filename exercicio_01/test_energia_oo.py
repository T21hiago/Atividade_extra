import pytest
from energia_oo import ContaEnergia

# Fixture com escopo de classe (solicitado no desafio)
@pytest.fixture(scope="class")
def lista_consumos():
    return [0, 50, 100, 150, 200, 250, 300, 500, 800, 1200]

class TestContaEnergia:
    """
    Agrupa todos os testes da classe ContaEnergia
    """

    # Testa se a conta é criada corretamente
    @pytest.mark.parametrize("consumo", [100, 200, 300])
    def test_criacao_objeto(self, consumo):
        conta = ContaEnergia(consumo)
        assert conta.consumo == consumo
        assert isinstance(conta, ContaEnergia)

    # Testa se o cálculo final bate com a lógica básica (Total > Fornecimento)
    def test_calculo_total_valido(self, lista_consumos):
        for consumo in lista_consumos:
            conta = ContaEnergia(consumo)
            total = conta.calcular_fatura_total()
            if consumo > 0:
                assert total > conta.fornecimento
            else:
                assert total == 0

    # Testa especificamente a virada de chave dos 200kWh (Regra de Negócio Crítica)
    def test_mudanca_fatores(self):
        conta_baixa = ContaEnergia(200)
        conta_alta = ContaEnergia(201)
        
        # Até 200kWh o fator é menor
        assert conta_baixa.fator_icms == 0.136363
        # Acima de 200kWh o fator sobe
        assert conta_alta.fator_icms == 0.333333