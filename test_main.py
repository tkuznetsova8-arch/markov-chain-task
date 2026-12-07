import pytest
import os
from main import read_file, build_chain, generate_text

# Тест для функции чтения файла
def test_read_file(tmp_path):
    d = tmp_path / "test.txt"
    d.write_text("Привет мир", encoding='utf-8')
    assert read_file(str(d)) == "Привет мир"

# Тест для функции построения цепочки
def test_build_chain():
    words = ["я", "люблю", "я", "люблю", "python"]
    chain = build_chain(words, chain_length=2)
    assert ('я', 'люблю') in chain
    assert chain[('я', 'люблю')] == ['я', 'python']

# Тест для функции генерации текста
def test_generate_text():
    chain = {('Привет', 'мир'): ['как'], ('мир', 'как'): ['дела']}
    result = generate_text(chain, chain_length=2, text_length=4)
    assert len(result.split()) == 4
    assert result[0].isupper()
