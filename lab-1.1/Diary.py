class Diary:
    def __init__(self):
        self._entries = []
        self._counter = 0

    def add_entry(self, text):
        self._counter += 1
        self._entries.append((self._counter, text))

    def remove_entry(self, index):
        self._entries = [e for e in self._entries if e[0] != index]

    # @property dekoraator võimaldab meetodit kasutada nagu atribuuti,
    # st. diary.entries, mitte diary.entries()
    @property
    def entries(self):
        return list(self._entries)

    @property
    def counter(self):
        return self._counter

    # @counter.setter dekoraator võimaldab property väärtust muuta,
    # st. diary.counter = 5, mitte diary.set_counter(5)
    @counter.setter
    def counter(self, value):
        self._counter = value

    def __str__(self):
        lines = [f"{num}: {text}" for num, text in self._entries]
        return "\n".join(lines)
