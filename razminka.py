import requests

BASE = "http://127.0.0.1:5000"

#H1
r1 = requests.get(BASE + "/")
print("H1 код ответа:", r1.status_code)
print("H1 тип r.text:", type(r1.text))
print("H1 тип r.json():", type(r1.json()))
print("H1 сервис:", r1.json()["servis"])

#H2
r2 = requests.get(BASE + "/anketi")
anketi = r2.json()
print("H2 всего анкет:", len(anketi))
print("H2 ФИО первой анкеты:", anketi[0]["fio"])

#H3
r3 = requests.get(BASE + "/anketi/99")
print("H3 код ответа:", r3.status_code)
print("H3 r.ok:", r3.ok)
print("H3 ошибка:", r3.json()["oshibka"])

#H4
r4 = requests.get(BASE + "/anketi", params={"tip": "t"})
print("H4 URL запроса:", r4.url)
for prepod in r4.json():
    print("H4:", prepod["fio"], "|", prepod["kafedra"])

#H5
for mail in ["ivanov@mail.ru", "kuznetsov.mail.ru"]:
    r5 = requests.post(BASE + "/proverka", json={"mail": mail})
    print("H5:", mail, "| код:", r5.status_code, "| prinyato:", r5.json()["prinyato"])