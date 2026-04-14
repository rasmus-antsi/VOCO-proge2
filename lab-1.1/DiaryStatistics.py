class DiaryStatistics:
    # @staticmethod dekoraator tähendab, et meetod ei vaja klassi instantsi (self),
    # seega saab kutsuda otse klassi kaudu: DiaryStatistics.print_statistics(...)
    @staticmethod
    def print_statistics(diary):
        entries = diary.entries
        count = len(entries)
        print(f"Sissekannete arv: {count}")
        if count == 0:
            return
        total_words = sum(len(text.split()) for _, text in entries)
        longest = max(entries, key=lambda e: len(e[1]))
        print(f"Sõnade arv kokku: {total_words}")
        print(f"Keskmine sõnade arv: {total_words / count:.1f}")
        print(f"Pikim sissekanne: #{longest[0]} ({len(longest[1])} tähemärki)")
