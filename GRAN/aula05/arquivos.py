arquivo = open('pessoas.txt', 'w')

arquivo.write('Lucas\n')
arquivo.write('Ana\n')
arquivo.write('João\n')

arquivo.close()

with open('pessoas.txt', 'r+') as arquivoleitura:
    for linha in arquivoleitura:
        print(linha.strip())