# TODO: Crie o dicionário do veículo e percorra com for

marca = str (input("Digite a marca do carro: "))
modelo = str (input("Digite o modelo do carro: "))
ano = int (input("Digite o ano do carro: "))

veiculo = {
    "marca": {marca},
    "modelo": {modelo},
    "ano": {ano}
}

for linha in veiculo.items():
    marca = linha [0]
    modelo = linha [1]
    ano = linha [0]
print (f"Os itens do carro se referem a",veiculo)
