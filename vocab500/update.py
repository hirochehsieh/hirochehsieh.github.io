import json, time, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__))))
words = json.load(open('words.json', encoding='utf-8'))
idx = int(time.time() // 600) % len(words)
w = words[idx]
card = f"#{w['rank']} {w['word']} ({w['pos']})\n{w['meaning']}\n{w['phrase']}"
expanded = f"#{w['rank']} {w['word']} ({w['pos']})\n{w['meaning']}\n{w['phrase']}\n{w['example']}\n{w['exampleZh']}"
while len(card.encode()) > 500:
    card = card.rsplit('\n', 1)[0]
while len(expanded.encode()) > 500:
    expanded = expanded.rsplit('\n', 1)[0]
json.dump({"cardText": card, "expandedText": expanded}, open('data.json', 'w', encoding='utf-8'), ensure_ascii=False)
print(idx, w['word'])
