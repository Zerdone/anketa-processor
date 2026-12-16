import requests

BASE_URL = "http://127.0.0.1:5000"
TIMEOUT = 5


class ServerNedostupen(Exception):
    """Исключение при недоступности сервера, таймауте или ошибке 5xx."""


def _zapros(method: str, path: str, **kwargs) -> requests.Response:
    url = f"{BASE_URL}{path}"
    kwargs.setdefault("timeout", TIMEOUT)

    try:
        resp = requests.request(method, url, **kwargs)
    except requests.ConnectionError as exc:
        raise ServerNedostupen(f"не удалось подключиться к серверу {url}") from exc
    except requests.Timeout as exc:
        raise ServerNedostupen(f"превышен таймаут ожидания от сервера {url}") from exc

    if resp.status_code >= 500:
        raise ServerNedostupen(f"ошибка сервера {resp.status_code} при запросе {path}")

    return resp


def poluchit_anketi() -> list[dict]:
    resp = _zapros("GET", "/anketi")
    return resp.json()


def poluchit_anketu(nomer: int) -> dict | None:
    resp = _zapros("GET", f"/anketi/{nomer}")
    if resp.status_code == 404:
        return None
    return resp.json()


def proverit_pochtu(mail: str) -> bool:
    resp = _zapros("POST", "/proverka", json={"mail": mail})
    data = resp.json()
    return bool(data.get("prinyato", False))


def poluchit_statistiku() -> dict:
    resp = _zapros("GET", "/statistika")
    return resp.json()