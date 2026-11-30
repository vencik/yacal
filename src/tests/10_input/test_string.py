from yacal.input import Input, StringInput


def test():
    input = StringInput("Hello\nworld!")

    assert input.at() == Input.Position(offset=0, line=1, column=1)
    assert input.peek() == 'H'
    assert input.at() == Input.Position(offset=0, line=1, column=1)
    assert input.at() == Input.Position(offset=0, line=1, column=1)

    assert input.read() == 'H'
    assert input.at() == Input.Position(offset=1, line=1, column=2)
    assert input.peek() == 'e'

    assert input.read() == 'e'
    assert input.read() == 'l'
    assert input.read() == 'l'
    assert input.peek() == 'o'
    assert input.read() == 'o'
    assert input.at() == Input.Position(offset=5, line=1, column=6)

    assert input.read() == '\n'
    assert input.at() == Input.Position(offset=6, line=2, column=1)
    assert input.peek() == 'w'

    assert input.read() == 'w'
    assert input.read() == 'o'
    assert input.read() == 'r'
    assert input.read() == 'l'
    assert input.read() == 'd'
    assert input.peek() == '!'
    assert input.at() == Input.Position(offset=11, line=2, column=6)
    assert input.read() == '!'

    assert input.read() == None
    assert input.read() == None
    assert input.at() == Input.Position(offset=12, line=2, column=7)
    assert input.read() == None
    assert input.at() == Input.Position(offset=12, line=2, column=7)
