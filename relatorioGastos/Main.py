import pandas as pd #Excell
import tabula
import locale
from tkinter import Tk
from tkinter.filedialog import askopenfilename
from datetime import datetime

# Oculta a janela principal do Tkinter
Tk().withdraw()
#Aba para pegar o arquivo no computador
file_path = askopenfilename(title="Selecione o arquivo",
                            filetype=[('Arquivo PDF', "*.PDF"),
                                      ("Todos os arquivos", "*.*")])

#If para o arquivo se a variavel recebeu o caminho
if file_path:
    try:
        # Lê tabelas do PDF
        input_file = tabula.read_pdf(file_path, pages="all", multiple_tables=True)
        for i, file in enumerate(input_file):
            file = file.dropna(axis=1, how="all")

            file= file.loc[:, ~file.columns.astype(str).str.contains("^Unnamed")]
            file = file.loc[:, file.apply(lambda col: col.astype(str).str.strip().any(), axis=0)]

            # Criando um nome de arquivo de saída com um padrão
            current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            # Data e hora atual
            output_file = f"tabela_{i+1}_{current_time}.csv"

            # Nomeando as colunas
            file.columns = ["Data", "Local", "Valor"]
            '''Aprendi com alguem do StackOverflow que preciso converter as Datas para poder
                        consegui convertelas forcei o 2025, mas tenho que tesntar consertar isso para
                        pegar nosso ano atual'''
            locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
            file['Data'] = pd.to_datetime('2025 ' + file['Data'], format='%Y %d %b', errors='coerce')
            print(file)

            # Salvar dados do PDF em CSV
            #file.to_csv(output_file, index=False)



            print(f"Tabela {i + 1} salva em {output_file}")
            print(file.head())

            # Ler os dados em DataFrame
            '''df = pd.read_csv(output_file, header=None)
            print(df)'''


            # Limpeza e filtragem da coluna 'Valor'
            try:

                # Remove o "R$", substitui vírgulas por pontos e remove espaços
                file['Valor'] = (
                    file['Valor']
                    .str.replace("R$", "", regex=False)  # Remove "R$"
                    .str.replace(",", ".", regex=False)  # Substitui vírgulas por pontos
                    .str.strip()  # Remove espaços extras
                )

                # Converte para float antes de fazer a filtragem de valores negativos
                file['Valor'] = pd.to_numeric(file['Valor'], errors='coerce')

                # Remove valores negativos
                '''Tenho que repensar sobre isso pois alguns valores negativos ajudam a ver a fatura
                atual mas tbm tira o quanto eu gastei no mes, agora ta acertando minha proposta
                mas posso melhorar'''
                file = file[file['Valor'] >= 0]  # Filtra valores maiores ou iguais a 0
                print(file)
                # Calcula a soma
                soma_valor = file["Valor"].sum()
                print(f"Soma dos valores: {soma_valor}")
            except Exception as e:
                print(f"Erro ao processar a coluna 'Valor': {e}")
                soma_valor = 0  # Define um valor padrão em caso de erro

            # Calcular o resultado final
            try:
                salario = float(input("Digite seu salário: "))
                resultado = salario - soma_valor
                print(f"Resultado após subtração: {resultado}")
                file.to_csv(output_file, index=False)
            except ValueError:
                print("Entrada inválida para salário. Digite um número válido.")
        else:
            print(f"O arquivo gerado possui apenas {len(file.columns)}"
                  f" colunas. Verifique o conteúdo do PDF.")

    except Exception as e:
        print(f"Erro ao processar o arquivo: {e}")


else:
    print("Nenhum arquivo foi selecionado.")













