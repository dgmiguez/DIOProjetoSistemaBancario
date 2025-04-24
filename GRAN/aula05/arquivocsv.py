import csv
# Criando um arquivo CSV com os dados de alguns carros
carros = [
    ['VW', 'Virtus', 2022],
    ['Fiat', 'Mobi', 2022],
    ['Chevrolet', 'Onix', 2022],
    ['Ford', 'Ka', 2022],
    ['Renault', 'Kwid', 2022],
]

# Escrevendo o arquivo CSV
with open('carros.csv', 'w', newline='') as arquivo:
    fileCSV = csv.writer(arquivo, delimiter=';')
    fileCSV.writerow(['Marca', 'Modelo', 'Ano'])
    fileCSV.writerows(carros)