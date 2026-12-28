# PSD Scraper — the idea

A Python desktop program that collects Pokémon Showdown battles and records what was used in each one, so statistics across many matches can show what is running amok.

**For now, each match records only:** the Pokémon used, their abilities, and their moves.

## Pipeline

```
 Replay HTML file                         Live battle (Showdown in QWebEngineView)
        │                                              │
 Replay reader                               WebSocket tap (JS wrapper)
 reads <script class="battle-log-data">      copies each server message
        │                                              │  QWebChannel
        └──────────────────┬───────────────────────────┘
                           ▼
                  Protocol line stream
          same |switch| |move| |-ability| lines from both
                           ▼
                     Match builder
            nickname → species, collects reveals
                           ▼
                     Match record
              Pokémon · Abilities · Moves
                           ▼
              Stats database  (later)
                           ▼
     Usage analysis → graphs (PyQtGraph), export (Excel / CSV)
```

Both inputs produce **the same raw protocol lines**, so there is only one parser.

## Input 1: replay HTML file

A downloaded replay has the whole battle log in plain text inside
`<script type="text/plain" class="battle-log-data">`. The reader pulls that block out and splits it into lines. Replay pages have no WebSocket, so the file is read directly.

## Input 2: live battles (the WebSocket tap)

The Showdown page opens its own WebSocket to the server (`wss://sim3.psim.us/...`) and receives every battle update through it. PSD Scraper doesn't add a connection. It attaches to the one that already exists:

1. **Inject early.** A `QWebEngineScript` runs at `DocumentCreation` in `MainWorld`, before Showdown's own code.
2. **Wrap the constructor.** The script replaces `window.WebSocket`. When Showdown calls `new WebSocket(...)`, the wrapper creates the real socket and adds a `message` listener before returning it.
3. **Showdown is unaffected.** Its code still gets every message, unchanged and on time. The listener only gets a copy.
4. **Send the copy to Python.** The listener calls a Python `Bridge` object through `QWebChannel`. This happens inside the app: Python doesn't listen on any port.
5. **Hold early messages.** Messages that arrive before the channel is ready are kept in a JS list and sent once it is ready.

The JS stays simple: it sends raw messages and does no parsing. All parsing happens in Python.

### Message envelope (JS → Python)

```json
{"battle_id": "battle-gen6oumonotype-82345404", "seq": 57, "source": "ws", "line": "|move|p1a: May Day Parade|Sucker Punch|p2a: AMagicalFox"}
```

- `battle_id`: from the `>battle-…` first line of each server message. One connection carries every room, including chat and the lobby.
- `seq`: the line's position within the battle, so duplicates can be dropped. Rejoining a battle resends the whole log after `|init|`.
- `source`: `ws` or `replay`, which helps when debugging.

### Prototype first

Before building the wrapper, a simpler version can test the parser. A `QTimer` calls `page().runJavaScript(...)` about once a second and reads new lines from the page's own stored log (`battle.stepQueue`; check the exact path in DevTools). It's slower, and it can break when Showdown updates, but it's about 20 lines.

## Things the parser must handle

- **Nicknames:** Logs name Pokémon by nickname. Link each one to its species using the `|switch|` lines.
- **Abilities:** Usually revealed indirectly (`[from] Protean`, `|-ability|…|[from] ability: Trace`). Record only what is revealed. Many Pokémon will have no known ability.
- **Team preview:** `|poke|` lines list all 6 Pokémon per side, including ones never sent out. Keep "brought" and "sent out" as separate counts.
- **Forme changes:** e.g. `|-formechange|…|Alakazam-Mega`.
- **SockJS framing:** Messages may arrive wrapped as `a["…"]`, with `h` heartbeats. Unwrap the messages and ignore the heartbeats.
- **Non-battle rooms:** Ignore messages from chat and the lobby.

## Fallback

Scraping the visible `div.inner.message-log` text with a MutationObserver is kept only as a last resort. Its wording changes with the viewing side, it shows rounded HP, and replay pages rebuild the log when you skip turns, which produces duplicates.
