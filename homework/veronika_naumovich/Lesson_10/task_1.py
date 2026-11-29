def add_text(func):
    def wrapper(*args):
        result = func(*args)
        print('finished')
        return result

    return wrapper


@add_text
def example(text):
    print(text)


example('print me')
