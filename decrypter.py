#!/usr/bin/env python3
"""Restaura arquivos criptografados pelo encrypter.py (AES-256-CFB).

Desafio de projeto DIO: ransomware em Python (uso educacional).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

DEFAULT_TARGET = Path("lab/arquivos-teste")
DEFAULT_KEY = Path("key.key")
EXTENSION = ".encrypted"
IV_SIZE = 16
BLOCK_SIZE = AES.block_size


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Descriptografa arquivos com extensão .encrypted."
    )
    parser.add_argument(
        "-t", "--target", type=Path, default=DEFAULT_TARGET,
        help=f"diretório com os arquivos (padrão: {DEFAULT_TARGET})",
    )
    parser.add_argument(
        "-k", "--key", type=Path, default=DEFAULT_KEY,
        help=f"arquivo da chave (padrão: {DEFAULT_KEY})",
    )
    return parser


def load_key(path: Path) -> bytes:
    if not path.is_file():
        sys.exit(f"erro: chave não encontrada em {path}")
    key = path.read_bytes()
    if len(key) != 32:
        sys.exit(f"erro: chave inválida ({len(key)} bytes); esperado 32")
    return key


def decrypt_file(path: Path, key: bytes) -> bool:
    payload = path.read_bytes()
    if len(payload) <= IV_SIZE:
        print(f"falha  {path.name}: arquivo truncado")
        return False

    iv, ciphertext = payload[:IV_SIZE], payload[IV_SIZE:]
    cipher = AES.new(key, AES.MODE_CFB, iv=iv, segment_size=128)

    try:
        plaintext = unpad(cipher.decrypt(ciphertext), BLOCK_SIZE)
    except ValueError:
        print(f"falha  {path.name}: padding inválido (chave incorreta?)")
        return False

    path.with_name(path.name[: -len(EXTENSION)]).write_bytes(plaintext)
    path.unlink()
    return True


def main() -> None:
    args = build_parser().parse_args()
    target = args.target.resolve()

    if not target.is_dir():
        sys.exit(f"erro: diretório não encontrado: {target}")

    key = load_key(args.key)
    files = sorted(target.rglob(f"*{EXTENSION}"))

    if not files:
        sys.exit(f"erro: nenhum arquivo {EXTENSION} em {target}")

    restored = 0
    for path in files:
        if decrypt_file(path, key):
            print(f"ok  {path.relative_to(target)}")
            restored += 1

    print(f"\n{restored} de {len(files)} arquivo(s) restaurado(s)")


if __name__ == "__main__":
    main()