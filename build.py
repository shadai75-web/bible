# 성경일독 대문 페이지 만들기: 날짜별 카톡 미리보기 제목을 넣고 읽기 확인 앱으로 넘겨 줍니다.
import datetime, html, os
from plan import OT, NT, N1, N2, MIN

BASE = 'https://shadai75-web.github.io/bible/'
APP = 'https://script.google.com/macros/s/AKfycbw63jFoRMJlJeELckejdpAykcCU5JuW2KDuHc4TrArQFqxij6YLQ7gJ18xkmvtXR_Hk/exec'
OUT = 'site'


def chapters(books):
    return [(b.split(':')[0], i) for b in books.split() for i in range(1, int(b.split(':')[1]) + 1)]


def label(chs):
    out = []
    for book, n in chs:
        if out and out[-1][0] == book:
            out[-1][2] = n
        else:
            out.append([book, n, n])
    return ', '.join('%s %s%s' % (b, a if a == z else '%d–%d' % (a, z), '편' if b == '시편' else '장') for b, a, z in out)


def page(path, title, desc):
    t, d = html.escape(title), html.escape(desc)
    h = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{t}</title>
<meta property="og:type" content="website">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:image" content="{BASE}og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="600">
<meta property="og:url" content="{BASE}{path}">
<meta name="robots" content="noindex">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>body{{margin:0;min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px;background:#f7f4ee;color:#22281f;font-family:-apple-system,"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",sans-serif;font-size:19px;text-align:center}}a{{background:#2f6b4f;color:#fff;text-decoration:none;font-weight:700;padding:15px 28px;border-radius:14px}}</style>
</head>
<body>
<div>말씀으로 가는 중이에요…</div>
<a href="{APP}">바로 가기</a>
<script>location.replace("{APP}"+(/[?&]demo=1/.test(location.search)?"?demo=1":""));</script>
</body>
</html>
'''
    os.makedirs(os.path.join(OUT, path), exist_ok=True)
    with open(os.path.join(OUT, path, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(h)


ot, nt = chapters(OT), chapters(NT)
page('', '성경일독 읽기 확인', '말씀 듣기 · 읽기 완료 체크')
date, day = datetime.date(2027, 1, 1), 0
while day < len(N1):
    if date.weekday() != 6:
        a, b = int(N1[day]), N2[day]
        first, ot = label(ot[:a]), ot[a:]
        if b in 'ab':
            second = '시편 119편 ' + ('1–88절' if b == 'a' else '89–176절')
            nt = nt if b == 'a' else nt[1:]
        else:
            second, nt = label(nt[:int(b)]), nt[int(b):]
        day += 1
        page(f'{day}/', f"{date.month}월 {date.day}일({'월화수목금토'[date.weekday()]}) · {day}일차",
             f'{first} / {second} (약 {int(MIN[day * 2 - 2:day * 2])}분)')
    date += datetime.timedelta(days=1)
assert not ot and not nt
print(day, 'days')
