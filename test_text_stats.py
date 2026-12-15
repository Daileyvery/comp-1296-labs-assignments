import statistics_texts
import text_files
from test_texts import TEST_TEXT_1, TEST_TEXT_2, TEST_TEXT_3

frequency_reader = statistics_texts.word_frequency_counter(TEST_TEXT_1)
file_text = text_files.read_text_file("sample.txt")

assert statistics_texts.character_count(TEST_TEXT_1) == 236
assert statistics_texts.character_count_spaceless(TEST_TEXT_1) == 194
assert statistics_texts.letter_counter(TEST_TEXT_1) == 189
assert statistics_texts.vowel_counter(TEST_TEXT_1) == 74
assert statistics_texts.total_word_counter(TEST_TEXT_1) == 43
assert round(statistics_texts.space_count_statistics(TEST_TEXT_1), 1) == 17.8
assert statistics_texts.unique_words(frequency_reader) == 38
assert statistics_texts.common_word_counter(frequency_reader) == ("the", 3)
assert file_text.strip() != "" # This checks if the sample.txt is empty or not
assert len(file_text.splitlines()) > 1 # Checks if sample.txt has more than 1 lines
assert statistics_texts.character_count("Python\nProgramming") == 17

print("All tests passed")