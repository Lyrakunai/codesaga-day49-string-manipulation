# 🐍 Codesaga Day 49 - Split, Join & Replace

## 📚 Topics Covered
- split()
- join()
- replace()
- Multiple Replacements
- Method Chaining


## 🧠 What I Learned Today

### 🔹 split()
- `split()` converts a string into a list.
- Default separator is whitespace (space, tab, newline).
- Custom separators can be characters or complete words.
- Separator is removed from the output.
- If no separator is found, the whole string becomes one list element.
- `maxsplit` limits the maximum number of splits.
- Return type is always `list`.

### 🔹 join()
- `join()` combines string elements into one string.
- Separator is inserted between every two elements.
- Syntax is `separator.join(iterable)`.
- Works with iterables containing strings.
- Return type is `str`.

### 🔹 replace()
- `replace()` searches for old text and replaces it with new text.
- Returns a new string; the original string never changes.
- Works with characters, words and complete phrases.
- `count` limits how many occurrences are replaced.
- Uses exact matching and is case-sensitive.
- If the old text is not found, no error occurs and the original string is returned.

### 🔹 Multiple Replacements
- One `replace()` changes only one pattern.
- Multiple changes require multiple `replace()` calls.

### 🔹 Method Chaining
- One method's returned string becomes the input for the next method.
- Chaining makes multiple operations clean and readable.



## 🎯 Key Concepts
- String → `split()` → List
- Iterable of strings → `join()` → String
- String → `replace()` → New String
- Strings are immutable.
- `maxsplit` controls splitting.
- `count` controls replacements.
- Built-in methods make text processing simple and efficient.



## ✅ Status
- Part5 Completed ✅
