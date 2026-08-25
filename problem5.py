import threading

users = [
    {"id": 1, "name": "Aamir"},
    {"id": 2, "name": "Ali"},
    {"id": 3, "name": "Ahmed"},
    {"id": 4, "name": "Asad"}
]


def search_users(query):
    return [
        user for user in users
        if query.lower() in user["name"].lower()
    ]


def debounce(callback, delay):
    timer = None

    def wrapper(*args):
        nonlocal timer

        if timer:
            timer.cancel()

        timer = threading.Timer(delay, callback, args=args)
        timer.start()

    return wrapper


handle_search = debounce(
    lambda query: print(search_users(query)),
    0.3
)