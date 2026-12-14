"""把 src/data.js 内联进 src/index.html，生成可单独打开的 dist/index.html。"""
from pathlib import Path
root = Path(__file__).parent
html = (root / 'src/index.html').read_text(encoding='utf-8')
data = (root / 'src/data.js').read_text(encoding='utf-8').replace('</script', '<\\/script')
out = html.replace('<script src="data.js"></script>', '<script>\n' + data + '\n</script>')
assert out != html, 'data.js 引用没找到'
(root / 'dist').mkdir(exist_ok=True)
(root / 'dist/index.html').write_text(out, encoding='utf-8')
# docs/ 是 GitHub Pages 发布的目录
(root / 'docs').mkdir(exist_ok=True)
(root / 'docs/index.html').write_text(out, encoding='utf-8')
(root / 'docs/.nojekyll').write_text('', encoding='utf-8')
print('dist/index.html + docs/index.html', len(out), 'bytes')
