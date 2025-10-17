import cadastro_emprestimos
import registro_emprestimos
import ui.encerramento

def main() -> None:
    print("""
        ____________________________________________________
        |=== BIBLIOTECA SENAI Morgan Figueiredo - Mooca ===|
        |======= SISTEMA DE CADASTRAMENTO DE LIVROS =======|
        ----------------------------------------------------

    Seja bem-vindo(a).
    Cadastre um aluno(a) (usuário), o livro e uma avaliação do mesmo.
    ATENÇÃO: Siga as instruções em cada menu que disponibilizarmos.
    
    """)
    inicializar = input(">>> Digite 'y' para começar ou outro dígito para sair o programa.").strip()

    # caso não seja 'y':
    if inicializar != 'y':
        ui.encerramento()
        return
    
