import types
from itertools import chain
from hw_2 import logger


list_of_lists = [
    ['a', 'b', 'c'],
    ['d', 'e', 'f', 'h', False],
    [1, 2, None]
]

class FlatIteratorV1:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list

    @logger('main.log')
    def __iter__(self):
        self.cursor_inner = -1
        self.cursor_outer = 0
        return self

    @logger('main.log')
    def __next__(self):
        self.cursor_inner += 1
        if self.cursor_inner >= len(self.list_of_list[self.cursor_outer]):
            self.cursor_outer += 1
            self.cursor_inner = 0
        if self.cursor_outer >= len(self.list_of_list):
            raise StopIteration
        return self.list_of_list[self.cursor_outer][self.cursor_inner]

if __name__ == '__main__':
    f = FlatIteratorV1(list_of_list=list_of_lists)
    for i in f:
        print(i)


