# Аннотируем параметр функции: "значение name должно быть типа str!"
def we_crash_all(name: str):
    return 'Привет, ' + name + ', мы всё сломали!'


test_mypy: int | str = 1

print(type(test_mypy))