def calcular_fornecimento(consumo):
    """
    Regra A: FORNECIMENTO = consumo * tarifa (0.28172) [cite: 11]
    """
    tarifa = 0.28172
    return round(consumo * tarifa, 4)

def obter_fatores(consumo):
    """
    Função auxiliar para definir os fatores baseados na regra de 200kWh.
    """
    if consumo <= 200:
        # Até 200 kWh [cite: 12, 15, 17]
        return {
            "icms_aliquota": 0.12,
            "icms_fator": 0.136363,
            "cofins_fator": 0.0614722,
            "pis_fator": 0.013346
        }
    else:
        # Superior a 200 kWh [cite: 13, 15, 17]
        return {
            "icms_aliquota": 0.25,
            "icms_fator": 0.333333,
            "cofins_fator": 0.0730751,
            "pis_fator": 0.0158651
        }

def calcular_icms(consumo):
    """
    Regra B: Valor do ICMS é o fator de multiplicação * valor do fornecimento[cite: 14].
    """
    fornecimento = calcular_fornecimento(consumo)
    fatores = obter_fatores(consumo)
    return round(fatores["icms_fator"] * fornecimento, 4)

def calcular_cofins(consumo):
    """
    Regra C: Valor do COFINS é o fator de multiplicação * valor do fornecimento[cite: 16].
    """
    fornecimento = calcular_fornecimento(consumo)
    fatores = obter_fatores(consumo)
    return round(fatores["cofins_fator"] * fornecimento, 4)

def calcular_pis_pasep(consumo):
    """
    Regra D: Valor do PIS/PASEP é o fator de multiplicação * valor do fornecimento[cite: 18].
    """
    fornecimento = calcular_fornecimento(consumo)
    fatores = obter_fatores(consumo)
    return round(fatores["pis_fator"] * fornecimento, 4)

def calcular_icms_cofins(consumo):
    """
    Regra E: Multiplicação dos fatores do COFINS, ICMS e do valor do fornecimento[cite: 19].
    """
    fornecimento = calcular_fornecimento(consumo)
    fatores = obter_fatores(consumo)
    return round(fatores["cofins_fator"] * fatores["icms_fator"] * fornecimento, 4)

def calcular_icms_pis_pasep(consumo):
    """
    Regra F: Multiplicação dos fatores do PIS/PASEP, ICMS e do valor do fornecimento[cite: 20].
    """
    fornecimento = calcular_fornecimento(consumo)
    fatores = obter_fatores(consumo)
    return round(fatores["pis_fator"] * fatores["icms_fator"] * fornecimento, 4)

def calcular_fatura(consumo):
    """
    Regra G: Soma de todos os componentes[cite: 21].
    """
    fornecimento = calcular_fornecimento(consumo)
    icms = calcular_icms(consumo)
    cofins = calcular_cofins(consumo)
    pis = calcular_pis_pasep(consumo)
    icms_cofins = calcular_icms_cofins(consumo)
    icms_pis = calcular_icms_pis_pasep(consumo)
    
    return round(fornecimento + icms + cofins + pis + icms_cofins + icms_pis, 4)