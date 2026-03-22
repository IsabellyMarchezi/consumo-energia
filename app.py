# Programa Peça o nome do aparelho (ex.: “Geladeira”). Peça a potência do aparelho em watts (W). Peça o tempo médio de uso diário em horas. Calcule o consumo mensal em kWh, usando a fórmula:consumoMensal = (potencia * horasDia * 30) / 1000
# Autora: Isabelly

#Entrada 
aparelho = input("Qual o nome do aparelho?")
potencia = float(input("Qual a potência do aparelho em watts (W)?"))
tempo = float(input("Qual o tempo médio de uso diário em horas?"))

#Processamento
consumo_mensal = (potencia * tempo * 30) / 1000

#Saída
print(f"Aparelho: {aparelho}")
print(f"Consumo estimado: {consumo_mensal} kWh/mês.")
