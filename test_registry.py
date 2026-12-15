import pytest

from people import parse_line
from registry import Registry


@pytest.fixture
def loaded_registry(tmp_path):
    anketa_file = tmp_path / "ankety.txt"
    content = "\n".join(
        [
            "s;иванов иван;ivan@test.ru;89123456789;ИС-21",
            "bad_line_without_fields",
            "t;петров пётр;petrov@test.ru;89123456780;Кафедра ИТ",
            "s;плохая почта;not-an-email;89123456789;ИС-21",
            "s;сидорова анна;anna@test.ru;89123456781;ИС-21",
            "t;плохой телефон;teacher@test.ru;123;Кафедра ИТ",
        ]
    ) + "\n"
    anketa_file.write_text(content, encoding="utf-8")

    reg = Registry()
    ok = reg.load(str(anketa_file))
    assert ok is True
    return reg


def test_empty_registry_len_is_zero():
    reg = Registry()
    assert len(reg) == 0


def test_loaded_registry_has_three_valid(loaded_registry):
    assert len(loaded_registry) == 3


def test_loaded_registry_has_three_bad(loaded_registry):
    assert len(loaded_registry.bad) == 3


def test_bad_entries_have_expected_line_numbers(loaded_registry):
    line_numbers = [item[0] for item in loaded_registry.bad]
    assert line_numbers == [2, 4, 6]


def test_load_missing_file_returns_false(tmp_path):
    reg = Registry()
    missing = tmp_path / "does_not_exist.txt"
    assert reg.load(str(missing)) is False
    assert len(reg) == 0


def test_role_stats_counts_roles(loaded_registry):
    assert loaded_registry.role_stats() == {
        "студент": 2,
        "преподаватель": 1,
    }


def test_group_stats_counts_only_students(loaded_registry):
    stats = loaded_registry.group_stats()
    assert stats == {"ис-21": 2}
    assert "Кафедра ИТ" not in stats


def test_iterate_over_registry_people(loaded_registry):
    fios = []
    for person in loaded_registry.people:
        fios.append(person.fio)
    assert len(fios) == 3
    assert set(fios) == {"Иванов Иван", "Петров Пётр", "Сидорова Анна"}


def test_sort_by_last_name_alphabetical():
    reg = Registry()
    reg.add(parse_line("s;яковлев иван;y@test.ru;89123456781;ИС-21"))
    reg.add(parse_line("s;абрамов олег;a@test.ru;89123456782;ИС-21"))
    reg.add(parse_line("s;борисов пётр;b@test.ru;89123456783;ИС-21"))
    reg.people.sort()
    assert [p.fio for p in reg.people] == [
        "Абрамов Олег",
        "Борисов Пётр",
        "Яковлев Иван",
    ]


def test_save_ok_writes_one_line_per_person(loaded_registry, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    loaded_registry.save()

    ok_lines = (tmp_path / "ok.txt").read_text(encoding="utf-8").splitlines()
    assert len(ok_lines) == 3
    assert any("Иванов Иван" in line and "+7 (912) ***-**-89" in line for line in ok_lines)


def test_save_errors_writes_reason(loaded_registry, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    loaded_registry.save()

    errors_text = (tmp_path / "errors.txt").read_text(encoding="utf-8")
    assert "Строка 2:" in errors_text
    assert "Строка 4:" in errors_text
    assert "Строка 6:" in errors_text
    assert "полей должно быть пять" in errors_text