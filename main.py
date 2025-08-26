from datetime import datetime
import uuid

medias = []

def generate_uuid():
    """Gera um identificador único para cada mídia."""
    return str(uuid.uuid4())

def create_media():
    """
    Adiciona uma nova mídia à lista.
    Solicita ao usuário categoria, título, prazo e urgência.
    """
    print("\n--- Adicionar Nova Mídia ---")
    category = input("Categoria (filme, série, livro, jogo): ").strip().lower()
    title = input("Título: ").strip()
    
    media_to_insert = {
        "id": generate_uuid(),
        "title": title,
        "category": category,
        "created_at": datetime.now(),
    }
    
    medias.append(media_to_insert)
    print(f"Mídia '{title}' adicionada com sucesso!\n")


def get_medias(category=None):
    """
    Lista todas as mídias, ou apenas de uma categoria específica.
    """
    print("\n--- Lista de Mídias ---")
    if not medias:
        print("Nenhuma mídia cadastrada.")
        return
    
    for media in medias:
        if category and media["category"] != category:
            print("Nenhuma mídia encontrada com esta categoria!")
            continue
        print(f"ID: {media['id']} | {media['category'].capitalize()} | {media['title']}")
    print()


def delete_media():
    """
    Remove uma mídia a partir do UUID informado.
    """
    get_medias()
    media_id = input("Digite o UUID da mídia a remover: ").strip()
    
    for media in medias:
        if media["id"] == media_id:
            medias.remove(media)
            print(f"Mídia '{media['title']}' removida com sucesso!\n")
            return
    print("UUID não encontrado.\n")


def menu():
    """
    Exibe o menu principal do programa e executa as ações do usuário.
    """
    while True:
        print("===== Mosegook =====")
        print("1 - Adicionar Mídia")
        print("2 - Listar Todas as Mídias")
        print("3 - Listar por Categoria")
        print("5 - Remover Mídia")
        print("6 - Sair")
        
        option = input("Escolha uma opção: ").strip()
        
        if option == "1":
            create_media()
        elif option == "2":
            get_medias()
        elif option == "3":
            category = input("Digite a categoria (filme, série, livro, jogo): ").strip().lower()
            get_medias(category)
        elif option == "5":
            delete_media()
        elif option == "6":
            print("Saindo do sistema. Até mais!")
            break
        else:
            print("Opção inválida. Tente novamente.\n")


menu()
