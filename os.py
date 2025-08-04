import os

os.mkdir("Projetos")
print("Pasta criada!")

# arquivos 
for arquivo in ["matematica.txt", "portugues.txt", "ciencias.txt"]:
    open(f"Projetos/{arquivo}", "w").close()

# Lista os arquivos criados
print("Arquivos criados:", os.listdir("Projetos"))

# Renomeia 'portugues.txt' para 'historia.txt'
os.rename("Projetos/portugues.txt", "Projetos/historia.txt")

# Remove 'historia.txt' se existir
caminho_ciencias = "Projetos/ciencias.txt"
if os.path.exists(caminho_ciencias):
    os.remove(caminho_ciencias)
    print("'historia.txt' removido.")
else:
    print("'historia.txt' não encontrado.")

# Lista arquivos finais
print("Arquivos finais:", os.listdir("Projetos"))
