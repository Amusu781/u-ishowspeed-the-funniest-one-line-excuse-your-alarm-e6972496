import os

ENTRY = "Receipts: 214 mornings screaming at 7:00, 1,800 snooze-button slaps, three throws across the room and one cracked battery cover — I quit, so congratulations, you're the alarm now."

def main():
    out = os.environ.get('MAKEFUN_OUT', '/output')
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isfile(path):
            os.remove(path)
    assert 1 <= len(ENTRY) <= 200
    assert '\n' not in ENTRY
    with open(os.path.join(out, 'entry.txt'), 'w', encoding='utf-8', newline='') as f:
        f.write(ENTRY)

if __name__ == '__main__':
    main()
