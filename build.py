"""Injeta cache-busting por hash de conteudo no index.html.

Roda antes de cada deploy: calcula um hash curto do CSS e do JS e
reescreve as referencias no HTML (?v=HASH). Assim, toda alteracao nesses
arquivos forca o navegador do usuario a buscar a versao nova, mesmo com
cache antigo e Cache-Control de longa duracao.
"""

import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).parent
INDEX = ROOT / "index.html"


def content_hash(path: Path) -> str:
    return hashlib.sha1(path.read_bytes()).hexdigest()[:10]


def main() -> None:
    css_hash = content_hash(ROOT / "css" / "styles.css")
    js_hash = content_hash(ROOT / "js" / "main.js")

    html = INDEX.read_text(encoding="utf-8")

    html = re.sub(
        r'(href="css/styles\.css)(\?v=[a-f0-9]+)?(")',
        rf"\1?v={css_hash}\3",
        html,
    )
    html = re.sub(
        r'(src="js/main\.js)(\?v=[a-f0-9]+)?(")',
        rf"\1?v={js_hash}\3",
        html,
    )

    INDEX.write_text(html, encoding="utf-8")
    print(f"css/styles.css -> v={css_hash}")
    print(f"js/main.js -> v={js_hash}")


if __name__ == "__main__":
    main()
