import pathlib

path = pathlib.Path('app.py')
text = path.read_text(encoding='utf-8')
if 'def clear_history' in text:
    print('clear_history already present')
    raise SystemExit(0)

marker = "@app.route('/history')\ndef history():"
if marker not in text:
    raise SystemExit('marker not found')

parts = text.split(marker)
head = parts[0]
rest = parts[1]
lines = rest.splitlines(keepends=True)
out = []
for i, line in enumerate(lines):
    out.append(line)
    if line.strip().startswith("return render_template('history.html'"):
        out.append("\n@app.route('/history/clear', methods=['POST'])\n")
        out.append("def clear_history():\n")
        out.append("    conn = sqlite3.connect(DB_FILE)\n")
        out.append("    conn.execute(\"DELETE FROM predictions\")\n")
        out.append("    conn.commit()\n")
        out.append("    conn.close()\n")
        out.append("    return redirect(url_for('history'))\n")
        out.extend(lines[i+1:])
        break

new_text = head + marker + ''.join(out)
path.write_text(new_text, encoding='utf-8')
print('updated app.py')
