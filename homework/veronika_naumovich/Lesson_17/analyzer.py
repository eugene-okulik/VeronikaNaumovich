import argparse
import os


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('path', help='Полный путь к папке с логами или к файлу лога')
    parser.add_argument('--text', required=True, help='Текст для поиска')
    parser.add_argument('--first', action='store_true', help='Показать только первое найденное место')

    return parser.parse_args()


def get_files(path):
    if os.path.isfile(path):
        return [path]
    if os.path.isdir(path):
        return [
            os.path.join(path, name)
            for name in sorted(os.listdir(path))
            if os.path.isfile(os.path.join(path, name))
        ]
    raise FileNotFoundError(path)


def read_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()


def extract_timestamp(line):
    s = line.lstrip()
    if s.startswith('['):
        s = s[1:]
    if len(s) < 19:
        return None
    if not (s[0:4].isdigit() and s[5:7].isdigit() and s[8:10].isdigit()):
        return None
    if s[4] != '-' or s[7] != '-':
        return None
    if s[10] not in ' T':
        return None
    if not (s[11:13].isdigit() and s[14:16].isdigit() and s[17:19].isdigit()):
        return None
    if s[13] != ':' or s[16] != ':':
        return None


    end = 19
    if len(s) > 19 and s[19] in ',.':
        j = 20
        while j < len(s) and s[j].isdigit():
            j += 1
        if j > 20:
            end = j

    return s[:end]


def split_into_blocks(content):
    lines = content.splitlines()
    blocks = []
    current_time = '-'
    start_line = 1
    current_lines = []
    line_no = 1

    for line in lines:
        timestamp = extract_timestamp(line)

        if timestamp is not None:
            if len(current_lines) > 0:
                blocks.append({
                    'time': current_time,
                    'start_line': start_line,
                    'text': '\n'.join(current_lines),
                })

            current_time = timestamp
            start_line = line_no
            current_lines = [line]
        else:
            current_lines.append(line)

        line_no += 1
    if len(current_lines) > 0:
        blocks.append({
            'time': current_time,
            'start_line': start_line,
            'text': '\n'.join(current_lines),
        })

    return blocks


def make_snippet(block_text, found):
    idx = block_text.find(found)
    if idx == -1:
        return ''
    before_words = block_text[:idx].split()
    after_words = block_text[idx + len(found):].split()

    left = ' '.join(before_words[-5:])
    right = ' '.join(after_words[-5:])

    result = left + ' ' + found + ' ' + right

    return result.replace('\n', ' ').strip()


def main():
    args = parse_args()

    try:
            files = get_files(args.path)
    except FileNotFoundError:
        print(f'Путь не найден: {args.path}')
        return

    if not files:
        print(f'В папке нет файлов: {args.path}')
        return

    total = 0
    for filepath in files:
        content = read_file(filepath)
        if not content:
            continue

        for block in split_into_blocks(content):
            if args.text not in block['text']:
                continue

            total += 1
            snippet = make_snippet(block['text'], args.text)

            rel_line = block['text'][:block['text'].find(args.text)].count('\n')
            actual_line = block['start_line'] + rel_line

            print(f'Файл:     {os.path.basename(filepath)}')
            print(f'Время:    {block["time"]}')
            print(f'Строка:   {actual_line}')
            print(f'Фрагмент: {snippet}')
            print('-' * 70)

            if args.first:
                return

    if total == 0:
        print(f'Текст "{args.text}" не найден.')
    else:
        print(f'Всего найдено совпадений: {total}')

main()
