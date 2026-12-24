from functools import wraps


def print_result(func):
    @wraps(func)
    def wrapped(*args, **kwargs):
        result = func(*args, **kwargs)
        print(func.__name__)
        if isinstance(result, dict):
            for key, value in result.items():
                print(key, "=", value)
        elif isinstance(result, list):
            for x in result:
                print(x)
        else:
            print(result)
        return result
    return wrapped


if __name__ == "__main__":
    @print_result
    def echo(value):
        return value

    for obj in [1, "iu5", {"a": 1, "b": 2}, [1, 2]]:
        assert echo(obj) is obj
