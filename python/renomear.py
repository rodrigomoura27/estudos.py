import os

# Pega a lista de todos os arquivos na pasta atual
arquivos = os.listdir('.')

for arquivo in arquivos:
    # Verifica se o arquivo começa com "aula" e termina com ".py"
    if arquivo.startswith('aula') and arquivo.endswith('.py'):
        
        # Remove a palavra "aula" e a extensão ".py" para sobrar só o número
        numero_str = arquivo.replace('aula', '').replace('.py', '')
        
        # Verifica se o que sobrou é realmente um número (evita erros com outros arquivos)
        if numero_str.isdigit():
            
            # O comando zfill(3) preenche a string com zeros à esquerda até ter 3 caracteres
            numero_formatado = numero_str.zfill(3)
            novo_nome = f'aula{numero_formatado}.py'
            
            # Se o nome precisar ser alterado, ele renomeia
            if arquivo != novo_nome:
                os.rename(arquivo, novo_nome)
                print(f'Renomeado: {arquivo}  ->  {novo_nome}')

print("Pronto! Todos os arquivos foram organizados.")