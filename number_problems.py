#!/usr/bin/env python3
r"""在考卷 .tex 的每個 \problem、\Problem 那一行，用行尾註解寫上題號與出處：

    \problem{10} % 87 % 1130

題號照 TeX 的算法：每個 \problem 或 \Problem 加一，\nextten 進位到 10 的倍數，
\global\problemcount=40 直接設定；\iffalse 到 \fi 之間與 \end{document} 之後（題庫）不算。
行尾原有的註解保留出處（例如 1130、1102 週五作業），舊的題號換成新的。
% 前面留一個空格：% 會吃掉行尾的換行，沒有空格時題幹會貼著題號的圓圈。

用法：python3 number_problems.py 1213/1213finalmock.tex [...]
加 --check 只檢查題號是否最新，不修改檔案。
"""
import math
import re
import sys

TOKEN = re.compile(r'\\(?:problem|Problem)\{|\\nextten\b|\\problemcount\s*=\s*(\d+)')
OLD_NUMBER = re.compile(r'\d{1,3}(?:, \d{1,3})*')  # 題號最多三位數；出處的日期是四位數


def split_comment(line):
    """把一行拆成程式碼與註解（第一個沒有被 \\ 跳脫的 %）。"""
    m = re.search(r'(?<!\\)%', line)
    return (line, None) if m is None else (line[:m.start()], line[m.end():])


def number(lines):
    out, count, body, skip = [], 0, False, False
    for line in lines:
        code, comment = split_comment(line)
        stripped = code.strip()
        if not body:
            body = r'\begin{document}' in code
            out.append(line)
            continue
        if r'\end{document}' in code:
            body = False
            out.extend([line] + lines[len(out) + 1:])
            break
        if stripped.startswith(r'\iffalse'):
            skip = True
        if skip:
            skip = not stripped.startswith(r'\fi')
            out.append(line)
            continue
        numbers = []
        for m in TOKEN.finditer(code):
            if m.group(0).startswith(r'\nextten'):
                count = math.ceil(count / 10) * 10
            elif m.group(1) is not None:
                count = int(m.group(1))
            else:
                count += 1
                numbers.append(count)
        if not numbers:
            out.append(line)
            continue
        fields = [f.strip() for f in comment.split('%')] if comment is not None else []
        if fields and OLD_NUMBER.fullmatch(fields[0]):
            fields = fields[1:]
        fields = [f for f in fields if f]
        tag = ' % '.join([', '.join(map(str, numbers))] + fields)
        out.append(f'{code.rstrip()} % {tag}')
    return out


def main(argv):
    check = '--check' in argv
    paths = [a for a in argv if a != '--check']
    if not paths:
        sys.exit(__doc__)
    stale = False
    for path in paths:
        with open(path, encoding='utf-8') as f:
            text = f.read()
        lines = text.split('\n')
        new = '\n'.join(number(lines))
        changed = sum(a != b for a, b in zip(lines, new.split('\n')))
        if changed:
            stale = True
            if check:
                print(f'{path}: {changed} 行的題號需要更新')
            else:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(new)
                print(f'{path}: 更新 {changed} 行')
    if check and stale:
        sys.exit(1)


if __name__ == '__main__':
    main(sys.argv[1:])
