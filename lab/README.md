# Laboratório

Diretório de teste do projeto. Todos os arquivos são fictícios e descartáveis.

- `arquivos-teste/`: alvo padrão dos scripts.
- `capturas/`: imagens do ciclo executado (antes, cifrado, restaurado).

Uso:

    cp -r lab/arquivos-teste lab/arquivos-teste.bak
    python3 encrypter.py --target lab/arquivos-teste --yes
    python3 decrypter.py --target lab/arquivos-teste