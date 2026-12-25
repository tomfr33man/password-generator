"""Testes unitários para o gerador de senhas."""

import string

import pytest

from src.generator import generate_password


@pytest.fixture
def char_sets() -> dict[str, set[str]]:
    """Retorna os conjuntos de caracteres esperados por categoria."""
    return {
        "uppercase": set(string.ascii_uppercase),
        "lowercase": set(string.ascii_lowercase),
        "digits": set(string.digits),
        "symbols": set(string.punctuation),
    }


def _build_kwargs(enabled_keys: set[str]) -> dict[str, bool]:
    return {
        "use_uppercase": "uppercase" in enabled_keys,
        "use_lowercase": "lowercase" in enabled_keys,
        "use_digits": "digits" in enabled_keys,
        "use_symbols": "symbols" in enabled_keys,
    }


def test_default_password_properties(char_sets: dict[str, set[str]]) -> None:
    password = generate_password()

    assert isinstance(password, str)
    assert len(password) == 16
    for category_chars in char_sets.values():
        assert any(char in category_chars for char in password)


@pytest.mark.parametrize("length", [4, 8, 12, 16, 32, 64])
def test_password_length_valid(length: int) -> None:
    password = generate_password(length=length)

    assert len(password) == length


@pytest.mark.parametrize("active_key", ["uppercase", "lowercase", "digits", "symbols"])
def test_single_character_set_only(
    char_sets: dict[str, set[str]],
    active_key: str,
) -> None:
    kwargs = _build_kwargs({active_key})
    password = generate_password(length=16, **kwargs)

    assert len(password) == 16
    assert set(password).issubset(char_sets[active_key])


@pytest.mark.parametrize("active_key", ["uppercase", "lowercase", "digits", "symbols"])
def test_single_character_minimum_length(
    char_sets: dict[str, set[str]],
    active_key: str,
) -> None:
    kwargs = _build_kwargs({active_key})
    password = generate_password(length=1, **kwargs)

    assert len(password) == 1
    assert password in char_sets[active_key]


@pytest.mark.parametrize(
    "enabled_keys",
    [
        {"uppercase", "lowercase"},
        {"uppercase", "lowercase", "digits"},
        {"digits", "symbols"},
        {"uppercase", "digits", "symbols"},
    ],
    ids=[
        "letters_only",
        "alphanumeric",
        "digits_and_symbols",
        "upper_digits_symbols",
    ],
)
def test_partial_character_set_combinations(
    char_sets: dict[str, set[str]],
    enabled_keys: set[str],
) -> None:
    kwargs = _build_kwargs(enabled_keys)
    password = generate_password(length=20, **kwargs)

    allowed_chars = set().union(*(char_sets[key] for key in enabled_keys))

    assert len(password) == 20
    assert set(password).issubset(allowed_chars)
    for key in enabled_keys:
        assert any(char in char_sets[key] for char in password)


def test_minimum_length_matching_all_categories(
    char_sets: dict[str, set[str]],
) -> None:
    password = generate_password(length=4)

    assert len(password) == 4
    for category_chars in char_sets.values():
        assert sum(char in category_chars for char in password) == 1


@pytest.mark.parametrize("invalid_length", [0, -1, -16])
def test_invalid_length_raises_value_error(invalid_length: int) -> None:
    with pytest.raises(ValueError):
        generate_password(length=invalid_length)


def test_no_character_sets_selected_raises_value_error() -> None:
    with pytest.raises(ValueError):
        generate_password(
            use_uppercase=False,
            use_lowercase=False,
            use_digits=False,
            use_symbols=False,
        )


@pytest.mark.parametrize(
    ("length", "enabled_keys"),
    [
        (3, {"uppercase", "lowercase", "digits", "symbols"}),
        (2, {"uppercase", "lowercase", "digits"}),
        (1, {"digits", "symbols"}),
    ],
    ids=["3_for_4_categories", "2_for_3_categories", "1_for_2_categories"],
)
def test_length_smaller_than_selected_categories_raises_value_error(
    length: int,
    enabled_keys: set[str],
) -> None:
    kwargs = _build_kwargs(enabled_keys)

    with pytest.raises(ValueError):
        generate_password(length=length, **kwargs)


def test_generate_password_produces_varied_results() -> None:
    passwords = {generate_password() for _ in range(10)}

    assert len(passwords) > 1
