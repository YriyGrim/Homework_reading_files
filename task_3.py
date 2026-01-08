def merge_files(files):
    """
    Объединяет текстовые файлы в один файл result.txt.

    Файлы сортируются по количеству строк (по возрастанию).
    Для каждой строки в результирующем файле указывается номер строки
    и номер файла в отсортированном списке.

    :param files: список имён текстовых файлов
    """
    texts = []

    for filename in files:
        with open(filename, encoding='utf-8') as f:
            texts.append(f.read().splitlines())

    texts.sort(key=len)

    with open('result.txt', 'w', encoding='utf-8') as f:
        for file_num, txt in enumerate(texts, start=1):
            for line_num, line in enumerate(txt, start=1):
                f.write(f'Строка номер {line_num} файла номер {file_num}\n')
                f.write(f'{line}\n')


merge_files(['1.txt', '2.txt', '3.txt'])
