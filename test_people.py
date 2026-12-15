import pytest

from people import AnketaError, Person, Student, Teacher, parse_line


@pytest.mark.parametrize(
    "raw_fio, expected",
    [
        ("иванов иван иванович", "Иванов Иван Иванович"),
        ("ИВАНОВ ИВАН", "Иванов Иван"),
        ("   пётр   сергеевич   ", "Пётр Сергеевич"),
        ("  аНнА   сМиРнОвА  ", "Анна Смирнова"),
    ],
)
def test_fio_normalization(raw_fio, expected):
    assert Person.check_fio(raw_fio) == expected


def test_fio_single_word_raises():
    with pytest.raises(AnketaError):
        Person.check_fio("Иванов")


def test_double_last_name_fio():
    assert Person.check_fio("петров-водкин кузьма") == "Петров-Водкин Кузьма"


@pytest.mark.parametrize(
    "raw_mail, expected",
    [
        ("USER@EXAMPLE.COM", "user@example.com"),
        ("  TeSt.User@Mail.Ru  ", "test.user@mail.ru"),
    ],
)
def test_mail_lowercase(raw_mail, expected):
    assert Person.check_mail(raw_mail) == expected


@pytest.mark.parametrize(
    "bad_mail",
    [
        "plainaddress",
        "two@@at.ru",
        "@domain.ru",
        "user@domain",
    ],
)
def test_bad_mail_raises(bad_mail):
    with pytest.raises(AnketaError):
        Person.check_mail(bad_mail)


def test_mail_with_space_inside_raises():
    with pytest.raises(AnketaError):
        Person.check_mail("iv anov@mail.ru")


@pytest.mark.parametrize(
    "raw_phone",
    [
        "+7 (912) 345-67-89",
        "89123456789",
        "8-912-345-67-89",
        "7 912 345 67 89",
    ],
)
def test_phone_normalization_same_result(raw_phone):
    assert Person.check_phone(raw_phone) == "79123456789"


@pytest.mark.parametrize(
    "bad_phone",
    [
        "12345",
        "99123456789",
        "791234567890",
        "abcdefghijk",
    ],
)
def test_bad_phone_raises(bad_phone):
    with pytest.raises(AnketaError):
        Person.check_phone(bad_phone)


def test_masked_phone():
    p = Person("Иванов Иван", "ivan@test.ru", "+7 (912) 345-67-89")
    assert p.masked_phone() == "+7 (912) ***-**-89"


def test_short_fio():
    p = Person("иванов иван сергеевич", "ivan@test.ru", "+7 (912) 345-67-89")
    assert p.short_fio() == "Иванов И. С."


def test_roles_student_and_teacher():
    s = Student("Иванов Иван", "s@test.ru", "89123456789", "09.02.07")
    t = Teacher("Петров Пётр", "t@test.ru", "89123456789", "Информатика")
    assert s.role() == "студент"
    assert t.role() == "преподаватель"
    assert s.role() != t.role()


def test_student_without_group_raises():
    with pytest.raises(AnketaError):
        Student("Иванов Иван", "s@test.ru", "89123456789", "   ")


def test_parse_line_student():
    obj = parse_line("s;иванов иван;s@test.ru;89123456789;ИС-21")
    assert isinstance(obj, Student)
    assert obj.group == "ис-21"


def test_parse_line_teacher():
    obj = parse_line("t;петров пётр;t@test.ru;89123456789;Кафедра ИТ")
    assert isinstance(obj, Teacher)
    assert obj.department == "Кафедра ИТ"


@pytest.mark.parametrize(
    "bad_line",
    [
        "x;иванов иван;x@test.ru;89123456789;ИС-21",
        "s;иванов иван;s@test.ru;89123456789",
        "",
    ],
)
def test_parse_line_bad_raises(bad_line):
    with pytest.raises(AnketaError):
        parse_line(bad_line)