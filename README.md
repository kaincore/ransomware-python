# Ransomware em Python

Implementação didática de um ransomware em Python, composta por dois scripts:
`encrypter.py`, que cifra os arquivos de um diretório-alvo, e `decrypter.py`,
que os restaura a partir da chave gerada. Projeto entregue ao desafio de
projeto da DIO (Bootcamp Cibersegurança: "Criando um Ransomware com Python").

| Arquivo | Função |
| --- | --- |
| `encrypter.py` | Gera a chave AES-256, cifra os arquivos e adiciona a extensão `.encrypted` |
| `decrypter.py` | Lê a chave e restaura nome e conteúdo originais |
| `docs/defesa-e-deteccao.md` | Indicadores técnicos e controles de defesa |
| `docs/etica-e-legislacao.md` | Enquadramento legal e limites de uso |

Todo o laboratório foi executado em diretório local de teste, com arquivos
fictícios. O material é educacional: nenhuma parte do código foi projetada para
distribuição em massa, persistência ou coleta de chave em servidor remoto.

## 1. Objetivos

- Implementar criptografia simétrica em Python com `PyCryptodome`.
- Compreender o ciclo de operação de um ransomware: seleção de arquivos,
  cifra, alteração de extensão e dependência da chave.
- Documentar decisões técnicas e limitações do escopo.
- Publicar o trabalho versionado no GitHub.

## 2. Funcionamento

O `encrypter.py` percorre o diretório informado, cifra cada arquivo elegível com
AES-256 no modo CFB, grava o vetor de inicialização (IV) no início do conteúdo
cifrado e renomeia o arquivo para `<nome>.encrypted`. A chave de 32 bytes é
gerada com `os.urandom` e salva em `key.key`, com permissão `0600`.

O `decrypter.py` executa o caminho inverso: separa o IV dos primeiros 16 bytes,
decifra o restante, remove o padding PKCS#7, grava o conteúdo original e elimina
o arquivo cifrado.