"""Módulo responsável pela geração de senhas."""

import secrets
import string


def generate_password(
    length: int = 16,
    use_uppercase: bool = True,
    use_lowercase: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
) -> str:
    """Gera e retorna uma senha aleatória e segura.

    Garante pelo menos um caractere de cada categoria selecionada e
    utiliza geração criptograficamente segura via ``secrets``.

    Args:
        length: Quantidade de caracteres da senha gerada. Padrão: 16.
        use_uppercase: Indica se letras maiúsculas devem ser incluídas. Padrão: True.
        use_lowercase: Indica se letras minúsculas devem ser incluídas. Padrão: True.
        use_digits: Indica se dígitos numéricos devem ser incluídos. Padrão: True.
        use_symbols: Indica se símbolos especiais devem ser incluídos. Padrão: True.

    Returns:
        str: A senha gerada.

    Raises:
        ValueError: Se ``length`` for menor ou igual a zero, se nenhuma categoria
            estiver selecionada ou se ``length`` for menor que a quantidade de
            categorias selecionadas.
    """
    if length <= 0:
        raise ValueError("O comprimento da senha deve ser maior que zero.")

    categories = [
        (use_uppercase, string.ascii_uppercase),
        (use_lowercase, string.ascii_lowercase),
        (use_digits, string.digits),
        (use_symbols, string.punctuation),
    ]
    active_groups = [chars for enabled, chars in categories if enabled]

    if not active_groups:
        raise ValueError("Pelo menos uma categoria de caracteres deve ser selecionada.")

    if length < len(active_groups):
        raise ValueError(
            "O comprimento da senha deve ser maior ou igual ao número de categorias selecionadas."
        )

    all_chars = "".join(active_groups)
    password_chars = [secrets.choice(group) for group in active_groups]
    password_chars.extend(
        secrets.choice(all_chars) for _ in range(length - len(active_groups))
    )
    secrets.SystemRandom().shuffle(password_chars)

    return "".join(password_chars)
