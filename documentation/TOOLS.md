# PSD Scraper — tools

See [IDEA.md](IDEA.md) for how these fit together.

## UI and display

| Tool | Role in PSD Scraper |
|---|---|
| **PySide6** | General-purpose desktop UI (windows, layouts, buttons, tables). |
| **QWebEngineView** (`PySide6.QtWebEngineWidgets`) | Embedded Chromium browser that loads Pokémon Showdown, giving the app a live view of games. By itself it only shows the page. Python receives no data from it. |
| **PyQtGraph** | Draws graphs from the stats the scraper collects (usage rates, move and ability counts). |
| **QPixmap** | Cuts Pokémon pixel-art sprites out of sprite sheets and builds them into the UI. |

## Live capture (the WebSocket tap)

| Tool | Role in PSD Scraper |
|---|---|
| **JS WebSocket wrapper** | Replaces `window.WebSocket` in the Showdown page. When Showdown opens its connection, the wrapper adds a `message` listener, so every server message is also copied to Python. Showdown still receives everything unchanged. |
| **QWebEngineScript** (`PySide6.QtWebEngineCore`) | Injects `qwebchannel.js` and the wrapper into the page. Use the `DocumentCreation` injection point and `MainWorld`, so the wrapper is in place before Showdown creates its socket. |
| **QWebChannel** (`PySide6.QtWebChannel`) | Carries messages from the page's JS to a Python `Bridge` object (`@Slot(str)`). It works inside the app, with no port or URL. The JS library comes with Qt at `qrc:///qtwebchannel/qwebchannel.js`. |
| **`page().runJavaScript()` + QTimer** | Prototype only: polls the page's stored battle log about once a second. A quicker way to test the parser before the wrapper exists. |

## Data in and out

| Tool | Role in PSD Scraper |
|---|---|
| **`html.parser`** (built-in) | Replay reader: pulls the battle log out of `<script class="battle-log-data">` in downloaded replay files. |
| **`json`** (built-in) | Decodes the JS → Python message envelope, and unwraps SockJS `a["…"]` frames if they appear. |
| **openpyxl** | Exports collected data to Excel (`.xlsx`) files. |
| **`csv`** (built-in) | Exports to `.csv`. openpyxl only writes `.xlsx`. |

## Dropped / fallback

| Tool | Status |
|---|---|
| **JS MutationObserver** | No longer the main live source. It's kept only as a last-resort fallback for scraping the visible `div.inner.message-log` text. That text changes with the viewing side, shows rounded HP, and is rebuilt when replays skip turns, which causes duplicates. |

## Notes

- **Python ↔ JS bridge:** Messages that arrive before the QWebChannel is ready are buffered in JS and sent once it is ready.
- **Pixel art:** `QPixmap.copy(x, y, w, h)` cuts one frame from a sheet. Scale with `Qt.FastTransformation` so sprites stay sharp instead of blurring.
- **Checking the live feed:** In DevTools → Network → WS on `play.pokemonshowdown.com`, the message panel shows exactly what the wrapper will receive.

## Install

```powershell
.venv\Scripts\pip install PySide6 pyqtgraph openpyxl
```

`QtWebEngine` and `QtWebChannel` come with PySide6. `html.parser`, `json` and `csv` are part of Python.
