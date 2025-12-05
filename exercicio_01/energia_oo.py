class ContaEnergia:
    def __init__(self, consumo):
        self.consumo = consumo
        # Regra A: Tarifa fixa
        self.tarifa = 0.28172
        # Já calcula o fornecimento ao criar a conta
        self.fornecimento = round(self.consumo * self.tarifa, 4)
        # Define os fatores automaticamente
        self._definir_fatores()

    def _definir_fatores(self):
        """Define as alíquotas baseada na regra de 200kWh"""
        if self.consumo <= 200:
            self.fator_icms = 0.136363
            self.fator_cofins = 0.0614722
            self.fator_pis = 0.013346
        else:
            self.fator_icms = 0.333333
            self.fator_cofins = 0.0730751
            self.fator_pis = 0.0158651

    def calcular_icms(self):
        return round(self.fator_icms * self.fornecimento, 4)

    def calcular_cofins(self):
        return round(self.fator_cofins * self.fornecimento, 4)

    def calcular_pis_pasep(self):
        return round(self.fator_pis * self.fornecimento, 4)
    
    def calcular_icms_cofins(self):
        return round(self.fator_cofins * self.fator_icms * self.fornecimento, 4)

    def calcular_icms_pis(self):
        return round(self.fator_pis * self.fator_icms * self.fornecimento, 4)

    def calcular_fatura_total(self):
        # Regra G: Soma de todos os componentes
        total = (self.fornecimento + 
                 self.calcular_icms() + 
                 self.calcular_cofins() + 
                 self.calcular_pis_pasep() + 
                 self.calcular_icms_cofins() + 
                 self.calcular_icms_pis())
        return round(total, 4)