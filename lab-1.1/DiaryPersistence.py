from Diary import Diary


class DiaryPersistence:
    # @staticmethod dekoraator tähendab, et meetod ei vaja klassi instantsi (self),
    # seega saab kutsuda otse klassi kaudu: DiaryPersistence.save_to_file(...)
    @staticmethod
    def save_to_file(diary, filename):
        with open(filename, "w", encoding="utf-8") as f:
            for num, text in diary.entries:
                f.write(f"{num}:{text}\n")

    @staticmethod
    def load_from_file(filename):
        diary = Diary()
        max_num = 0
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                num_str, text = line.split(":", 1)
                num = int(num_str)
                diary._entries.append((num, text))
                if num > max_num:
                    max_num = num
        diary.counter = max_num
        return diary
