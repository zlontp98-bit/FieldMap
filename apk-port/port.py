#!/usr/bin/env python3
# Перенос прототипа FieldMap (артефакт claude.ai) в страницу приложения (APK).
# Запуск: python3 port.py <прототип index.html> <выход index.html>
# Каждая замена проверяет, что исходный кусок встречается ровно один раз: если прототип поменялся
# и кусок не найден — скрипт падает с понятной ошибкой (поправить замену под новый прототип).
import re
import sys

src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f'замена: найдено {n} раз(а) вместо {count}:\n{old[:300]}')
    s = s.replace(old, new)


def rep_re(pat, new, flags=0):
    global s
    m = list(re.finditer(pat, s, flags))
    if len(m) != 1:
        raise SystemExit(f'замена (regex): найдено {len(m)} раз(а): {pat[:200]}')
    s = s[:m[0].start()] + new + s[m[0].end():]


def insert_before(anchor, text):
    rep(anchor, text + anchor)


def insert_after(anchor, text):
    rep(anchor, anchor + text)


# ---------------------------------------------------------------- разметка
HEAD = '''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no, viewport-fit=cover">
<title>FieldMap</title>
<style>:root{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}html{scroll-padding-top:env(safe-area-inset-top,0px)}body{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;background:#fff;color:#000}img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}</style>
'''
rep_re(r'\A<!doctype html><html><head>.*?\n<title>FieldMap прототип</title>\n', HEAD, re.S)

APK_CSS = '''/* ---- только в приложении: общая карта, аккаунт, «Поделиться» ---- */
/* настройки: группы, цветные значки, переключатели */
#page[data-screen="settings"] .page-body{padding-top:6px}
/* изменение точек линии */
.le-bar[hidden]{display:none}
.le-bar{position:fixed;left:10px;right:10px;bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:520;display:flex;gap:6px;padding:6px;border-radius:22px;background:var(--glass-2,#1d2026);border:1px solid var(--hair);box-shadow:0 8px 30px rgba(0,0,0,.45)}
.le-btn{flex:1;min-width:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;min-height:58px;border:0;border-radius:16px;background:transparent;color:var(--tx);font:inherit;font-size:12.5px;padding:4px 2px}
.le-btn b{font-size:22px;line-height:22px;font-weight:600}
.le-btn .ic{width:22px;height:22px;display:grid;place-items:center}.le-btn .ic svg{width:22px;height:22px}
.le-btn:active{background:var(--surf-3)}
.le-btn:disabled{opacity:.35}
.le-btn.le-save{background:#22c55e;color:#04210f;font-weight:650}
.le-btn.le-save .ic svg{stroke:#04210f}
.le-diffs{display:flex;flex-direction:column;gap:6px;margin:4px 2px 14px;color:var(--tx-2);font-size:15px}
.row .pin-ic{flex:none;width:18px;height:18px;color:#f59e0b;display:grid;place-items:center;margin-left:6px}
.row .pin-ic svg{width:18px;height:18px;stroke:#f59e0b}
.row.pinned{border-color:rgba(245,158,11,.35)}
.d-pinsep{height:1px;background:var(--hair);margin:4px 6px 10px}
.fm-ttl{display:flex;align-items:center;gap:10px}
.st-row.st-danger .st-ttl{color:#f87171}
.fm-ttl > :first-child{width:28px;height:28px;flex:none}
#page[data-screen="settings"] .page-head{background:var(--surf);border-bottom:0}
#page[data-screen="settings"] .page-head .ibtn:first-child{width:42px;height:42px;border-radius:50%;background:var(--surf-2);border:1px solid var(--hair);font-size:20px}
#page[data-screen="settings"] .page-head .title{text-align:center;font-size:18px}
#page[data-screen="settings"] .page-head > span.ibtn{width:42px}
.st-sec{font-size:13px;color:var(--tx-3);padding:20px 22px 8px;font-weight:600}
.st-card{background:var(--surf-2);border:1px solid var(--hair);border-radius:20px;margin:0 12px;overflow:hidden}
.st-prof-card{margin-top:10px}
.st-row,.st-prof{display:flex;align-items:center;gap:14px;width:100%;min-height:62px;padding:10px 16px;margin:0;border:0;background:transparent;color:var(--tx);font:inherit;text-align:left;position:relative;border-radius:0}
.st-row + .st-row::before{content:"";position:absolute;top:0;left:62px;right:0;height:1px;background:var(--hair)}
.st-row:active,.st-prof:active{background:var(--surf-3)}
.st-ic{width:34px;height:34px;border-radius:10px;display:grid;place-items:center;flex:none;color:#fff}
.st-ic .ic{width:20px;height:20px;color:#fff;display:grid;place-items:center}
.st-ic .ic svg{width:20px;height:20px;stroke:#fff}
.st-txt{flex:1;min-width:0;display:flex;flex-direction:column;gap:3px}
.st-ttl{font-size:16.5px;line-height:1.25}
.st-ttl.big{font-size:18px;font-weight:650}
.st-sub{font-size:13px;color:var(--tx-2);line-height:1.3}
.st-val{color:var(--tx-2);font-size:15px;flex:none;max-width:40%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.st-chev{width:20px;height:20px;color:var(--tx-3);flex:none}
.st-chev svg{width:20px;height:20px}
.st-sw{width:50px;height:30px;border-radius:15px;background:#3a3f49;flex:none;position:relative;transition:background .2s}
.st-sw i{position:absolute;top:3px;left:3px;width:24px;height:24px;border-radius:50%;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.4);transition:transform .2s}
.st-sw.on{background:var(--ok)}
.st-sw.on i{transform:translateX(20px)}
.st-prof{min-height:78px}
.st-ava{width:52px;height:52px;border-radius:50%;flex:none;display:grid;place-items:center;background:linear-gradient(135deg,#3b82f6,#8b5cf6);color:#fff;font-size:22px}
.st-ava.off{background:var(--surf-3)}
.st-ava .ic{width:26px;height:26px}.st-ava .ic svg{width:26px;height:26px}
.st-foot{text-align:center;color:var(--tx-3);font-size:12.5px;padding:24px 0 8px}
.st-in-sheet{margin:6px 0 10px}
.st-pick{min-height:56px}
.st-pick + .st-pick::before{left:16px}
.st-check{width:22px;height:22px;color:var(--acc);flex:none}
.st-check .ic,.st-check svg{width:22px;height:22px}
.sync-code{padding:16px;font-size:30px;font-weight:700;letter-spacing:3px;text-align:center;font-variant-numeric:tabular-nums;user-select:text}
.act-row .ic{width:24px;height:24px;flex:none}
.act-row .ic svg{width:24px;height:24px}
.pg-card + .note{margin:8px 12px 0;padding:0 6px}
.note + .pg-sec + .pg-card, .note + .pg-card{margin-top:12px}
.share-coords{font-size:20px;font-weight:650;font-variant-numeric:tabular-nums;margin:0 2px 10px;user-select:text}
.acc-mail{padding:14px 16px;font-size:15px;user-select:text;word-break:break-all}
.mem-row{display:flex;align-items:center;gap:12px;padding:12px 16px;border-top:1px solid var(--hair, #34363e)}
.mem-row:first-child{border-top:0}
.mem-row .ic{color:var(--tx-2, #9aa0a6)}
.mem-row b{display:block;font-weight:600}
.mem-row small{display:block;color:var(--tx-2, #9aa0a6);margin-top:2px}
.login-g{display:flex;align-items:center;justify-content:center;gap:10px}
.login-g svg{width:20px;height:20px;flex:none}
/* значок «отправлено» в верхней полосе */
.tb-btn.tb-sync{position:relative}
.tb-btn.tb-sync svg, .tb-btn.tb-sync svg *{stroke:#9aa0a6}
.tb-btn.tb-sync.ok svg, .tb-btn.tb-sync.ok svg *{stroke:#4ade80}
.tb-btn.tb-sync.pend svg, .tb-btn.tb-sync.pend svg *{stroke:#fbbf24}
.tb-btn.tb-sync.off svg, .tb-btn.tb-sync.off svg *{stroke:#f87171}
.tb-sync b{position:absolute;right:3px;top:4px;min-width:16px;height:16px;padding:0 4px;box-sizing:border-box;border-radius:8px;background:#fbbf24;color:#000;font:700 10px/16px system-ui,sans-serif;text-align:center}
.tb-sync b:empty{display:none}
.tb-by{opacity:.8}
/* корзина */
.tr-row .tr-txt{flex:1;min-width:0}
.tr-row .tr-txt b{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tr-btn{flex:none;border:0;border-radius:10px;padding:9px 12px;background:rgba(59,130,246,.18);color:#93c5fd;font:600 14px system-ui,sans-serif}
.tr-btn:active{background:rgba(59,130,246,.3)}
.mp-obj{margin:-4px 16px 8px;color:#9aa0a6;font-size:14px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
/* камера внутри приложения */
.cam-box{position:fixed;inset:0;z-index:6000;background:#000;color:#fff;font:15px system-ui,sans-serif;overflow:hidden}
.cam-box video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.cam-box.flash video{opacity:.35;transition:opacity .15s}
.cam-top{position:absolute;left:0;right:0;top:0;padding:calc(10px + env(safe-area-inset-top,0px)) 12px 10px;display:flex;align-items:center;gap:10px;background:linear-gradient(rgba(0,0,0,.6),transparent)}
.cam-x{width:44px;height:44px;border:0;border-radius:50%;background:rgba(0,0,0,.45);color:#fff;display:grid;place-items:center;flex:none}
.cam-x .ic svg{stroke:#fff}
.cam-title{font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;text-shadow:0 1px 3px #000}
.cam-gps{position:absolute;left:12px;right:12px;bottom:calc(214px + env(safe-area-inset-bottom,0px));text-align:center;font-weight:650;font-size:14px}
.cam-gps:empty{display:none}
.cam-gps{padding:7px 10px;border-radius:10px;background:rgba(0,0,0,.5)}
.cam-gps.good{color:#4ade80}.cam-gps.fair{color:#fbbf24}.cam-gps.bad{color:#f87171}
.cam-info{position:absolute;left:12px;bottom:calc(122px + env(safe-area-inset-bottom,0px));max-width:calc(100% - 100px);padding:6px 10px;background:rgba(0,0,0,.42);font-size:16px;line-height:1.35;text-shadow:0 1px 2px rgba(0,0,0,.6)}
.cam-dir{position:absolute;right:14px;bottom:calc(126px + env(safe-area-inset-bottom,0px));text-align:center;filter:drop-shadow(0 1px 2px rgba(0,0,0,.7))}
.cam-dir svg{display:block;margin:0 auto;transition:transform .2s linear}
.cam-dir b{display:block;font-size:20px;font-weight:700;margin-top:2px}
.cam-bar{position:absolute;left:0;right:0;bottom:0;height:calc(108px + env(safe-area-inset-bottom,0px));display:flex;justify-content:center;align-items:flex-start;padding-top:16px;background:rgba(0,0,0,.55)}
.cam-shot{width:76px;height:76px;border-radius:50%;border:5px solid #fff;background:#fbbf24;box-shadow:0 0 0 3px rgba(0,0,0,.4)}
.cam-shot:active{transform:scale(.93)}
.cam-shot:disabled{opacity:.5}
.cam-start{position:absolute;left:50%;top:42%;transform:translate(-50%,-50%);display:flex;align-items:center;gap:10px;padding:16px 22px;border:0;border-radius:16px;background:#3b82f6;color:#fff;font:600 17px system-ui,sans-serif;box-shadow:0 6px 24px rgba(0,0,0,.5)}
.cam-start .ic svg{stroke:#fff}
.cam-box video::-webkit-media-controls{display:none!important}
/* просмотр фото: удалить и отметить */
.sheet{z-index:720}   /* окно подтверждения — над просмотром фото (у обоих было 700) */
.v-top{gap:10px}
.v-top #vCount{flex:1}
.v-del{width:40px;height:40px;border:0;border-radius:50%;background:rgba(239,68,68,.9);color:#fff;display:grid;place-items:center;margin-right:18px}
.v-del .ic svg{stroke:#fff}
.v-del[hidden]{display:none}
.v-bar{flex-wrap:wrap;padding:0 10px}
.v-act{padding:0 14px}
/* отметки на фото */
.mk-box{position:fixed;inset:0;z-index:6500;background:#000;color:#fff;display:flex;flex-direction:column;font:15px system-ui,sans-serif}
.mk-top{display:flex;align-items:center;gap:10px;padding:calc(10px + env(safe-area-inset-top,0px)) 12px 8px}
.mk-title{flex:1;font-weight:650;font-size:17px}
.mk-save{border:0;border-radius:12px;padding:10px 16px;background:#3b82f6;color:#fff;font:650 15px system-ui,sans-serif}
.mk-cv{flex:1;width:100%;min-height:0;touch-action:none;display:block}
.mk-row{display:flex;justify-content:space-around;gap:4px;padding:8px 6px;background:#15171c}
.mk-row:last-child{padding-bottom:calc(10px + env(safe-area-inset-bottom,0px))}
.mk-row[hidden]{display:none}
.mk-btn{flex:1;display:flex;flex-direction:column;align-items:center;gap:4px;border:0;border-radius:12px;padding:8px 2px;background:transparent;color:#fff;font:500 12px system-ui,sans-serif}
.mk-btn:active{background:rgba(255,255,255,.1)}
.mk-btn[hidden]{display:none}
.mk-btn .ic, .mk-btn .ic svg{width:24px;height:24px;stroke:#fff}
.mk-dot{width:22px;height:22px;border-radius:50%;border:2px solid #fff;display:block}
.mk-text{display:flex;gap:8px;align-items:center;padding:8px 10px;background:#15171c}
.mk-text[hidden]{display:none}
.mk-text .field{flex:1;margin:0}
/* окно загрузки обновления */
.upd-box{position:fixed;inset:0;z-index:5000;display:grid;place-items:center;background:rgba(0,0,0,.55)}
.upd-card{width:min(300px,82vw);padding:22px 20px 18px;border-radius:20px;background:#1c1f26;color:#fff;text-align:center;box-shadow:0 10px 40px rgba(0,0,0,.5);font:15px system-ui,sans-serif}
.upd-card b{display:block;font-size:17px;font-weight:650;margin:14px 0 14px}
.upd-spin{width:34px;height:34px;margin:0 auto;border-radius:50%;border:3px solid rgba(255,255,255,.18);border-top-color:#3b82f6;animation:updspin .9s linear infinite}
.upd-bar{height:8px;border-radius:4px;background:rgba(255,255,255,.14);overflow:hidden}
.upd-bar i{display:block;height:100%;width:0;border-radius:4px;background:#3b82f6;transition:width .25s linear}
.upd-bar i.run{width:35%;animation:updrun 1.2s ease-in-out infinite}
.upd-card small{display:block;margin-top:8px;color:#9aa0a6;min-height:16px}
@keyframes updspin{to{transform:rotate(360deg)}}
@keyframes updrun{0%{margin-left:-35%}100%{margin-left:100%}}
'''
rep('</style>\n\n<canvas id="map"', APK_CSS + '</style>\n</head>\n<body>\n<canvas id="map"')
rep_re(r'<img id="bgImg"[^\n]*\n', '')

# значок «отправлено» в верхней полосе, рядом с меню и поиском
insert_after('''<path d="M16 16l4.5 4.5"/></svg></button>\n''',
             '''  <button id="tbSync" class="tb-btn tb-sync" aria-label="Общая карта: отправлено или ждёт сети" hidden><svg viewBox="0 0 24 24"><path d="M7 18a4 4 0 0 1-.5-8A6 6 0 0 1 18 9a4 4 0 0 1 0 9z"/><path class="sy-mark" d=""/></svg><b id="tbSyncN"></b></button>\n''')

insert_before('<script>\n(function () {\n', '''<input id="fileInput" type="file" hidden>
<script src="js/firebase-config.js"></script>
<script src="js/store.js"></script>
<script src="js/kml.js"></script>
<script src="js/sync.js"></script>

''')

rep("  // Работаем только в прототипе; в приложение переносим по команде пользователя.\n",
    "  // Работаем только в прототипе; в приложение переносим по команде пользователя.\n"
    "  // ЭТА СТРАНИЦА — ВЕРСИЯ ДЛЯ ПРИЛОЖЕНИЯ: прототип + Store/Sync/Kml (js/), вход через Google, общая карта,\n"
    "  // GPS, подложка Google/CARTO, AndroidBridge (камера, файлы, «Поделиться»), кнопка «Назад». Роли и бригады пока скрыты:\n"
    "  // у всех права админа. Скрипт переноса — apk-port/port.py (в репозитории).\n")

# ---------------------------------------------------------------- переводы
T = [
    # ru, it, en
    ('Ищу местоположение…', 'Ricerca della posizione…', 'Finding your location…'),
    ('Геолокация недоступна на этом устройстве', 'Geolocalizzazione non disponibile su questo dispositivo', 'Location is not available on this device'),
    ('Нет доступа к геолокации. Разрешите его в настройках телефона', 'Nessun accesso alla posizione. Consentilo nelle impostazioni del telefono', 'No access to location. Allow it in the phone settings'),
    ('Местоположение недоступно: включите GPS', 'Posizione non disponibile: attiva il GPS', 'Location unavailable: turn on GPS'),
    ('Не удалось определить местоположение', 'Impossibile determinare la posizione', 'Could not determine your location'),
    ('Выключена', 'Disattivata', 'Off'),
    ('Подключение…', 'Connessione…', 'Connecting…'),
    ('Подключено', 'Connesso', 'Connected'),
    ('Нет связи с сервером, изменения сохранятся', 'Nessuna connessione al server, le modifiche verranno conservate', 'No connection to the server, changes will be kept'),
    ('Firebase не настроен: заполните js/firebase-config.js', 'Firebase non è configurato: compila js/firebase-config.js', 'Firebase is not configured: fill in js/firebase-config.js'),
    ('Инструкция — в README.md, раздел «Общая карта»', 'Le istruzioni sono nel README.md, sezione «Общая карта»', 'Instructions are in README.md, section «Общая карта»'),
    ('Создать общую карту из моих данных', 'Crea una mappa condivisa dai miei dati', 'Create a shared map from my data'),
    ('Код карты', 'Codice della mappa', 'Map code'),
    ('Код:', 'Codice:', 'Code:'),
    ('Подключиться по коду', 'Connetti con il codice', 'Join with code'),
    ('Код должен состоять из 10 символов (буквы и цифры)', 'Il codice deve avere 10 caratteri (lettere e cifre)', 'The code must have 10 characters (letters and digits)'),
    ('Что сделать с данными на этом телефоне?', 'Cosa fare con i dati su questo telefono?', 'What to do with the data on this phone?'),
    ('Объединить с общей картой', 'Unisci alla mappa condivisa', 'Merge with the shared map'),
    ('Заменить общей картой', 'Sostituisci con la mappa condivisa', 'Replace with the shared map'),
    ('«Заменить» убирает с этого телефона объекты, которых нет на общей карте. На общей карте ничего не удаляется.',
     '«Sostituisci» rimuove da questo telefono gli oggetti che non sono sulla mappa condivisa. Sulla mappa condivisa non viene eliminato nulla.',
     '«Replace» removes from this phone the objects that are not on the shared map. Nothing is deleted on the shared map.'),
    ('Отключиться', 'Disconnetti', 'Disconnect'),
    ('Отключиться от общей карты? Данные останутся на телефоне.', 'Disconnettersi dalla mappa condivisa? I dati restano sul telefono.', 'Disconnect from the shared map? The data stays on the phone.'),
    ('Скопировать код', 'Copia il codice', 'Copy code'),
    ('Скопировано', 'Copiato', 'Copied'),
    ('Передайте код тем, с кем ведёте карту. Войти в карту может любой, кто знает код и вошёл через Google.',
     'Condividi il codice con chi lavora sulla mappa. Può entrare chiunque conosca il codice e abbia fatto l’accesso con Google.',
     'Share the code with the people you map with. Anyone who knows the code and is signed in with Google can join.'),
    ('Общая карта создана', 'Mappa condivisa creata', 'Shared map created'),
    ('Подключено к общей карте', 'Connesso alla mappa condivisa', 'Connected to the shared map'),
    ('Состояние', 'Stato', 'Status'),
    ('Нет сети', 'Nessuna rete', 'No network'),
    ('Карта с таким кодом не найдена', 'Nessuna mappa con questo codice', 'No map with this code was found'),
    ('В Firebase не включён вход через Google (Authentication → Sign-in method → Google)', 'In Firebase l’accesso con Google non è attivo (Authentication → Sign-in method → Google)', 'Google sign-in is not enabled in Firebase (Authentication → Sign-in method → Google)'),
    ('Нет доступа: проверьте правила Firestore (firestore.rules)', 'Accesso negato: controlla le regole di Firestore (firestore.rules)', 'Access denied: check the Firestore rules (firestore.rules)'),
    ('Неверный ключ Firebase в js/firebase-config.js', 'Chiave Firebase non valida in js/firebase-config.js', 'Invalid Firebase key in js/firebase-config.js'),
    ('Google не подтвердил вход: проверьте Web client ID и SHA-1 в Firebase', 'Google non ha confermato l’accesso: controlla Web client ID e SHA-1 in Firebase', 'Google did not confirm the sign-in: check the Web client ID and SHA-1 in Firebase'),
    ('Файл готов', 'File pronto', 'File ready'),
    ('Файл сохранён', 'File salvato', 'File saved'),
    ('Импортировано:', 'Importati:', 'Imported:'),
    ('В файле нет маркеров и линий', 'Il file non contiene marcatori né linee', 'The file has no markers or lines'),
    ('Не удалось прочитать файл', 'Impossibile leggere il file', 'Could not read the file'),
    ('Импорт данных или KML', 'Importa dati o KML', 'Import data or KML'),
    ('Экспорт данных (объекты, фото, кабели)', 'Esporta dati (cantieri, foto, cavi)', 'Export data (sites, photos, cables)'),
    ('Собираю фото…', 'Raccolgo le foto…', 'Collecting photos…'),
    ('Отправить (WhatsApp, Telegram…)', 'Invia (WhatsApp, Telegram…)', 'Send (WhatsApp, Telegram…)'),
    ('Открыть в Google Картах', 'Apri in Google Maps', 'Open in Google Maps'),
    ('Скопировать координаты', 'Copia le coordinate', 'Copy coordinates'),
    ('В присланном нет координат', 'Nessuna coordinata in ciò che è stato inviato', 'No coordinates in what was shared'),
    ('Маркер поставлен по присланной точке', 'Marcatore aggiunto dal punto condiviso', 'Marker added from the shared point'),
    ('Схема Google', 'Mappa Google', 'Google map'),
    ('Спутник Google', 'Satellite Google', 'Google satellite'),
    ('Фото сохранено. Место — по карте (нет GPS)', 'Foto salvata. Luogo dalla mappa (niente GPS)', 'Photo saved. Place from the map (no GPS)'),
    ('Поделиться рапортом', 'Condividi il rapporto', 'Share the report'),
    ('Не удалось сохранить файл', 'Impossibile salvare il file', 'Could not save the file'),
    # аккаунт
    ('Аккаунт', 'Account', 'Account'),
    ('Войти через Google', 'Accedi con Google', 'Sign in with Google'),
    ('Вход через Google', 'Accesso con Google', 'Sign in with Google'),
    ('Позже', 'Più tardi', 'Later'),
    ('Выйти', 'Esci', 'Sign out'),
    ('Выйти из аккаунта? Данные останутся на телефоне, общая карта отключится до следующего входа.',
     'Uscire dall’account? I dati restano sul telefono, la mappa condivisa si scollega fino al prossimo accesso.',
     'Sign out? The data stays on the phone; the shared map disconnects until you sign in again.'),
    ('Ваше имя', 'Il tuo nome', 'Your name'),
    ('Как вас зовут?', 'Come ti chiami?', 'What is your name?'),
    ('Имя видят все участники карты. Email не видит никто, кроме вас.', 'Il nome lo vedono tutti i partecipanti della mappa. L’email la vedi solo tu.', 'Everyone on the map sees your name. Only you see your email.'),
    ('Сохранить имя', 'Salva il nome', 'Save name'),
    ('Имя сохранено', 'Nome salvato', 'Name saved'),
    ('Впишите имя', 'Scrivi il nome', 'Enter a name'),
    ('Email (видите только вы)', 'Email (la vedi solo tu)', 'Email (only you see it)'),
    ('Вход выполнен', 'Accesso effettuato', 'Signed in'),
    ('Вы вышли из аккаунта', 'Sei uscito dall’account', 'You signed out'),
    ('Вход — один раз: выберите свой Google-аккаунт, пароль не нужен. Нужен для общей карты: так видно, кто что поставил.',
     'L’accesso si fa una volta: scegli il tuo account Google, senza password. Serve per la mappa condivisa: così si vede chi ha messo cosa.',
     'Sign in once: pick your Google account, no password needed. It is needed for the shared map, so everyone sees who added what.'),
    ('Не вошли — общая карта недоступна', 'Accesso non effettuato: la mappa condivisa non è disponibile', 'Not signed in: the shared map is unavailable'),
    ('Войдите через Google — общая карта только для вошедших', 'Accedi con Google: la mappa condivisa è solo per chi ha fatto l’accesso', 'Sign in with Google: the shared map is only for signed-in users'),
    ('Войдите через Google, чтобы работать с общей картой', 'Accedi con Google per lavorare sulla mappa condivisa', 'Sign in with Google to work on the shared map'),
    ('Вход через Google работает только в приложении на телефоне', 'L’accesso con Google funziona solo nell’app sul telefono', 'Google sign-in only works in the app on the phone'),
    ('Вход через Google ещё не настроен: нет Web client ID в js/firebase-config.js', 'L’accesso con Google non è ancora configurato: manca il Web client ID in js/firebase-config.js', 'Google sign-in is not set up yet: no Web client ID in js/firebase-config.js'),
    ('Вход отменён', 'Accesso annullato', 'Sign-in cancelled'),
    ('Не удалось войти', 'Accesso non riuscito', 'Could not sign in'),
    ('Участники карты', 'Partecipanti della mappa', 'Map members'),
    ('Владелец', 'Proprietario', 'Owner'),
    ('Участник', 'Partecipante', 'Member'),
    ('это вы', 'sei tu', 'you'),
    ('Загружаю…', 'Caricamento…', 'Loading…'),
    ('Список пока пуст: участник появляется, когда входит в карту', 'L’elenco è vuoto: un partecipante appare quando entra nella mappa', 'The list is empty: a member appears after joining the map'),
    ('Не удалось загрузить список', 'Impossibile caricare l’elenco', 'Could not load the list'),
    ('Кто работает с этой картой', 'Chi lavora su questa mappa', 'Who works on this map'),
    ('с', 'dal', 'since'),
    # значок «отправлено», авторы, корзина
    ('Общая карта: отправлено или ждёт сети', 'Mappa condivisa: inviato o in attesa di rete', 'Shared map: sent or waiting for network'),
    ('Всё отправлено на общую карту', 'Tutto è stato inviato alla mappa condivisa', 'Everything is sent to the shared map'),
    ('Ждут отправки:', 'In attesa di invio:', 'Waiting to be sent:'),
    ('Уйдут сами, когда появится сеть', 'Partiranno da soli quando torna la rete', 'They will go on their own when the network is back'),
    ('Нет связи с общей картой. Неотправленных правок нет', 'Nessuna connessione alla mappa condivisa. Non ci sono modifiche da inviare', 'No connection to the shared map. Nothing is waiting to be sent'),
    ('Общая карта не подключена. Ждут отправки:', 'Mappa condivisa non collegata. In attesa di invio:', 'Shared map is not connected. Waiting to be sent:'),
    ('Общая карта не подключена', 'Mappa condivisa non collegata', 'Shared map is not connected'),
    ('Добавил:', 'Aggiunto da:', 'Added by:'),
    ('изменил:', 'modificato da:', 'changed by:'),
    ('удалил:', 'eliminato da:', 'deleted by:'),
    ('вы', 'tu', 'you'),
    ('Корзина', 'Cestino', 'Trash'),
    ('Корзина пуста', 'Il cestino è vuoto', 'The trash is empty'),
    ('Вернуть', 'Ripristina', 'Restore'),
    ('Возвращено на карту', 'Ripristinato sulla mappa', 'Restored to the map'),
    ('Это уже есть на карте', 'È già sulla mappa', 'It is already on the map'),
    ('Линии этого слоя нет на карте — сначала верните линию', 'La linea di questo strato non è sulla mappa: ripristina prima la linea', 'The line of this layer is not on the map — restore the line first'),
    ('Удалённое можно вернуть в течение 30 дней', 'Gli elementi eliminati si possono ripristinare entro 30 giorni', 'Deleted items can be restored within 30 days'),
    ('Удалённое хранится на этом телефоне 30 дней. «Вернуть» возвращает его на карту — и на общую карту тоже.',
     'Gli elementi eliminati restano su questo telefono per 30 giorni. «Ripristina» li rimette sulla mappa, anche su quella condivisa.',
     'Deleted items are kept on this phone for 30 days. “Restore” puts them back on the map — the shared map too.'),
    # обновление
    ('Доступно обновление', 'Aggiornamento disponibile', 'Update available'),
    ('Нажмите, чтобы обновить', 'Tocca per aggiornare', 'Tap to update'),
    ('Нужно обновить приложение', 'Bisogna aggiornare l’app', 'The app must be updated'),
    ('Обновите приложение: старая версия не работает с общей картой', 'Aggiorna l’app: la versione vecchia non funziona con la mappa condivisa', 'Update the app: the old version does not work with the shared map'),
    ('Скачается новый файл приложения. Потом телефон спросит разрешение на установку — разрешите. Данные останутся.',
     'Verrà scaricato il nuovo file dell’app. Poi il telefono chiederà il permesso di installare: consenti. I dati restano.',
     'A new app file will be downloaded. Then the phone will ask for permission to install — allow it. Your data stays.'),
    ('Займёт несколько секунд. Данные останутся.', 'Ci vogliono pochi secondi. I dati restano.', 'It takes a few seconds. Your data stays.'),
    ('Обновить', 'Aggiorna', 'Update'),
    ('Скачиваю обновление…', 'Scarico l’aggiornamento…', 'Downloading the update…'),
    ('Обновление скачано. Перезапускаю…', 'Aggiornamento scaricato. Riavvio…', 'Update downloaded. Restarting…'),
    ('Обновление скачано. Нажмите «Установить»', 'Aggiornamento scaricato. Tocca «Installa»', 'Update downloaded. Tap “Install”'),
    ('Не удалось скачать обновление. Проверьте интернет и попробуйте ещё раз', 'Impossibile scaricare l’aggiornamento. Controlla internet e riprova', 'Could not download the update. Check the internet and try again'),
    ('Не удалось проверить обновление. Проверьте интернет', 'Impossibile controllare gli aggiornamenti. Controlla internet', 'Could not check for updates. Check the internet'),
    ('Обновления работают только в приложении на телефоне', 'Gli aggiornamenti funzionano solo nell’app sul telefono', 'Updates only work in the app on the phone'),
    ('У вас последняя версия', 'Hai l’ultima versione', 'You have the latest version'),
    ('Определяю место по первому маркеру дня…', 'Cerco il luogo dal primo marcatore del giorno…', 'Finding the place from the first marker of the day…'),
    ('Определено по первому маркеру дня. Можно исправить вручную', 'Trovato dal primo marcatore del giorno. Si può correggere a mano', 'Found from the first marker of the day. You can correct it'),
    ('Не удалось определить место: нет интернета', 'Impossibile trovare il luogo: niente internet', 'Could not find the place: no internet'),
    ('Firebase не пускает к списку участников: опубликуйте переходные правила Firestore (весь текст целиком) и перезапустите приложение',
     'Firebase non consente l’elenco dei partecipanti: pubblica le regole Firestore di transizione (tutto il testo) e riavvia l’app',
     'Firebase does not allow the member list: publish the transition Firestore rules (the whole text) and restart the app'),
    ('Объект:', 'Cantiere:', 'Site:'),
    ('Ищу GPS…', 'Cerco il GPS…', 'Looking for GPS…'),
    ('Нет доступа к GPS', 'Nessun accesso al GPS', 'No access to GPS'),
    ('точно', 'preciso', 'accurate'),
    ('почти точно', 'quasi preciso', 'almost accurate'),
    ('ждите, GPS уточняется', 'attendi, il GPS si sta precisando', 'wait, GPS is improving'),
    ('Координаты: ищу GPS…', 'Coordinate: cerco il GPS…', 'Coordinates: looking for GPS…'),
    ('Ожидание адреса из интернета…', 'In attesa dell’indirizzo da internet…', 'Waiting for the address from the internet…'),
    ('Нет интернета — адрес не определить', 'Niente internet: indirizzo non disponibile', 'No internet — the address is unavailable'),
    ('Снять', 'Scatta', 'Take photo'),
    ('Отметить', 'Segna', 'Mark'),
    ('тяните точки пальцем', 'trascina i punti col dito', 'drag the points with a finger'),
    ('было', 'era', 'was'),
    ('Назад', 'Indietro', 'Back'),
    ('Удалить точку', 'Elimina punto', 'Delete point'),
    ('Тяните точку пальцем. Нажмите ＋ между точками — новая точка', 'Trascina un punto col dito. Tocca ＋ tra i punti per un nuovo punto', 'Drag a point with a finger. Tap ＋ between points for a new point'),
    ('В линии должно остаться хотя бы 2 точки', 'La linea deve avere almeno 2 punti', 'The line must keep at least 2 points'),
    ('Эта точка на развилке — от неё идут другие линии, её не убрать', 'Questo punto è su una diramazione: non si può togliere', 'This point is on a junction — it cannot be removed'),
    ('Эта точка на развилке — от неё идут другие линии, её не двигаем', 'Questo punto è su una diramazione: non si sposta', 'This point is on a junction — it does not move'),
    ('Выйти без сохранения? Линия останется как была.', 'Uscire senza salvare? La linea resta com’era.', 'Leave without saving? The line stays as it was.'),
    ('Выйти', 'Esci', 'Leave'),
    ('Линию только что изменили на другом телефоне — откройте изменение заново', 'La linea è appena stata modificata su un altro telefono: riapri la modifica', 'The line was just changed on another phone — open editing again'),
    ('Линию изменили на другом телефоне — изменение отменено', 'La linea è stata modificata su un altro telefono: modifica annullata', 'The line was changed on another phone — editing cancelled'),
    ('Длина слоёв изменится', 'La lunghezza degli strati cambierà', 'Layer lengths will change'),
    ('Линия сохранена', 'Linea salvata', 'Line saved'),
    ('Точки', 'Punti', 'Points'),
    ('Карты', 'Mappe', 'Maps'),
    ('Изменить точки на карте', 'Modifica i punti sulla mappa', 'Edit points on the map'),
    ('Закрепить наверху', 'Fissa in alto', 'Pin to top'),
    ('Открепить', 'Sblocca', 'Unpin'),
    ('Объект будет первым в списке', 'Il cantiere sarà il primo della lista', 'The site will be first in the list'),
    ('Объект закреплён', 'Cantiere fissato in alto', 'Site pinned'),
    ('Объект откреплён', 'Cantiere sbloccato', 'Site unpinned'),
    ('Настройки объекта', 'Impostazioni del cantiere', 'Site settings'),
    ('Переименовать', 'Rinomina', 'Rename'),
    ('Переименовать объект', 'Rinomina il cantiere', 'Rename the site'),
    ('Название сохранено', 'Nome salvato', 'Name saved'),
    ('Впишите название', 'Scrivi il nome', 'Type a name'),
    ('Объект удалён. Вернуть можно в «Корзине»', 'Cantiere eliminato. Si può recuperare dal «Cestino»', 'Site deleted. You can restore it from the “Trash”'),
    ('Объект удалён', 'Cantiere eliminato', 'Site deleted'),
    ('Закреплено', 'Fissato', 'Pinned'),
    ('Общие', 'Generali', 'General'),
    ('Обновления', 'Aggiornamenti', 'Updates'),
    ('Пробные версии', 'Versioni di prova', 'Test versions'),
    ('Цвет по режиму', 'Colore per fase', 'Colour by stage'),
    ('Проект — красный, выполнено — зелёный. Меняется только цвет', 'Progetto rosso, eseguito verde. Cambia solo il colore', 'Project red, done green. Only the colour changes'),
    ('Для Google Earth и других карт', 'Per Google Earth e altre mappe', 'For Google Earth and other maps'),
    ('Экспорт данных', 'Esporta dati', 'Export data'),
    ('Объекты, фото, кабели — копия всего', 'Cantieri, foto, cavi: copia di tutto', 'Sites, photos, cables — a copy of everything'),
    ('Проверить, есть ли новая версия', 'Controlla se c’è una nuova versione', 'Check for a new version'),
    ('Получать обновления раньше всех (для проверки)', 'Ricevi gli aggiornamenti prima di tutti (per prova)', 'Get updates before everyone (for testing)'),
    ('Чтобы работать с общей картой', 'Per lavorare sulla mappa condivisa', 'To work on the shared map'),
    ('У фото нет места съёмки — показан маркер', 'La foto non ha il luogo dello scatto: ecco il marcatore', 'The photo has no location — showing the marker'),
    ('У фото нет места съёмки — показана линия', 'La foto non ha il luogo dello scatto: ecco la linea', 'The photo has no location — showing the line'),
    ('Удалить фото', 'Elimina foto', 'Delete photo'),
    ('Удалить это фото?', 'Eliminare questa foto?', 'Delete this photo?'),
    ('Фото удалено', 'Foto eliminata', 'Photo deleted'),
    ('Фото ещё не загрузилось', 'La foto non è ancora caricata', 'The photo has not loaded yet'),
    ('Отметки на фото', 'Segni sulla foto', 'Marks on the photo'),
    ('Надпись', 'Scritta', 'Text'),
    ('Стрелка', 'Freccia', 'Arrow'),
    ('Круг', 'Cerchio', 'Circle'),
    ('Цвет', 'Colore', 'Colour'),
    ('Меньше', 'Più piccolo', 'Smaller'),
    ('Больше', 'Più grande', 'Bigger'),
    ('Повернуть', 'Ruota', 'Rotate'),
    ('Текст', 'Testo', 'Text'),
    ('Убрать', 'Togli', 'Remove'),
    ('Включить камеру', 'Accendi la fotocamera', 'Turn on the camera'),
    ('Камера ещё не готова', 'La fotocamera non è ancora pronta', 'The camera is not ready yet'),
    ('Нет доступа к камере', 'Nessun accesso alla fotocamera', 'No access to the camera'),
    ('Не удалось сохранить фото', 'Impossibile salvare la foto', 'Could not save the photo'),
    ('Не закрывайте приложение', 'Non chiudere l’app', 'Do not close the app'),
    ('Приложение обновлено: версия', 'App aggiornata: versione', 'App updated: version'),
    ('Приложение', 'App', 'App'),
    ('Версия', 'Versione', 'Version'),
    ('проверить обновление', 'controlla aggiornamenti', 'check for updates'),
    ('Пробные версии: получать обновления раньше всех (для проверки)', 'Versioni di prova: ricevi gli aggiornamenti prima di tutti (per verifica)', 'Test versions: get updates before everyone else (for checking)'),
]
for lang, col in (('it', 1), ('en', 2)):
    m = re.search(r'\n "' + lang + r'": \{\n(.*?)\n \}', s, re.S)
    block = m.group(1)
    lines = []
    for t in T:
        key = '"' + t[0].replace('\\', '\\\\').replace('"', '\\"') + '":'
        if ('\n  ' + key) in ('\n' + block):
            continue
        val = t[col].replace('\\', '\\\\').replace('"', '\\"')
        lines.append(f'  {key} "{val}",\n')
    s = s[:m.start(1)] + ''.join(lines) + s[m.start(1):]

# ---------------------------------------------------------------- «я» и роли: роли пока скрыты, у всех права админа
rep("  function people() { return Array.isArray(S.people) ? S.people : []; }\n  function personById(id) { return people().find((p) => p.id === id) || null; }\n",
    "  // в приложении «я» — вошедший Google-аккаунт; ролей и бригад пока нет (у всех права админа), журнал у каждого телефона свой\n"
    "  const AU = typeof Auth !== 'undefined' ? Auth : null;\n"
    "  function people() { return [me()]; }\n"
    "  function personById(id) { return id ? me() : null; }\n")
rep("  function me() { return personById(S.meId) || { id: S.meId || 'me', name: 'Я', role: 'admin', status: 'active' }; }\n",
    "  function me() {\n"
    "    const u = AU && AU.user;\n"
    "    return { id: (u && u.uid) || 'me', name: (u && u.google && u.name) || tr('Я'), role: 'admin', status: 'active', team: null };\n"
    "  }\n")
rep("""  function initRoles() {
    if (!Array.isArray(S.people) || !S.people.length) S.people = [{ id: 'me', name: tr('Я'), role: 'admin', status: 'active', createdAt: Date.now() }];
    if (!Array.isArray(S.teams)) S.teams = [];
    if (!personById(S.meId)) S.meId = (activeAdmins()[0] || S.people[0]).id;
  }""", """  function initRoles() {
    // люди и бригады прототипа в приложении не используются (роли — потом, через участников общей карты)
    S.people = []; S.teams = []; delete S.meId; delete S.reportCrew;
  }""")

# ---------------------------------------------------------------- данные: Store (js/store.js) и общая карта
rep("""  // ---------- данные (хранятся только в этом браузере) ----------
  function seed() {
    return {
      folders: [{ id: 'f1', name: 'Пример', color: PALETTE[0] }, { id: 'f2', name: 'Объект по умолчанию', color: PALETTE[1] }],
      markers: [{ id: 'm1', folderId: 'f1', name: 'Точка 1', color: null, lat: 44.5480, lng: 8.9670, createdAt: Date.now() }],
      lines: [{ id: 'l1', folderId: 'f1', name: 'Линия 1', color: null, createdAt: Date.now(), points: [[44.5488, 8.9660], [44.5493, 8.9680], [44.5482, 8.9700]] }],
      activeFolderId: 'f1',
    };
  }
  function loadData() {
    try {""", """  // ---------- данные ----------
  // В приложении данные сохраняет Store (js/store.js): он же передаёт изменения на общую карту (js/sync.js).
  // Без этих файлов страница работает как прототип: данные только в этом браузере.
  const ST = typeof Store !== 'undefined' ? Store : null;
  const SY = typeof Sync !== 'undefined' ? Sync : null;
  const KM = typeof Kml !== 'undefined' ? Kml : null;
  // первый запуск: пусто, объект создаётся при первом маркере или линии
  function seed() {
    return { folders: [], markers: [], lines: [], reels: [], activeFolderId: null };
  }
  function loadData() {
    if (ST) return ST.load() || seed();
    try {""")
rep("""  function saveData() {
    dataVer++;
    logWork();
    try { localStorage.setItem(KEY, JSON.stringify(S)); }
    catch (e) { toast('Память браузера заполнена, часть данных не сохранена'); }
  }
  let S = loadData();
""", """  function saveData() {
    dataVer++;
    logWork();
    if (ST) { if (!ST.save()) toast('Память браузера заполнена, часть данных не сохранена'); return; }
    try { localStorage.setItem(KEY, JSON.stringify(S)); }
    catch (e) { toast('Память браузера заполнена, часть данных не сохранена'); }
  }
  let S = loadData();
  // активный объект мог пропасть (удалили на другом телефоне): берём первый объект верхнего уровня
  function fixActiveFolder() {
    if (S.activeFolderId && !S.folders.some((f) => f.id === S.activeFolderId)) {
      const f = S.folders.find((x) => !x.parentId) || S.folders[0];
      S.activeFolderId = f ? f.id : null;
    }
  }
  fixActiveFolder();
  if (ST) { ST.setUser(AU && AU.google() ? AU.user.uid : null); ST.attach(S); }
""")

# ---------------------------------------------------------------- подложка: Google схема/спутник, белая CARTO; вид запоминается
rep("""  // фото-подложка: приблизительная привязка к Бузалле (нужна калибровка по двум точкам)
  const BG = { lat: 44.5475, lng: 8.9680, z: 18 };
  const bgImg = $('bgImg');
  let mapMode = 'photo';   // photo | white | grid
  const V = { lat: BG.lat, lng: BG.lng, z: BG.z, rot: 0 };   // rot — поворот карты (радианы, по часовой)
""", """  // тип подложки: road — Google схема, sat — Google спутник, white — белая карта (CARTO); запоминается на телефоне.
  // grid — только запасной вариант для PDF, если подложку нельзя сохранить картинкой
  const MAP_MODES = ['road', 'sat', 'white'];
  let mapMode = (() => { try { const v = localStorage.getItem('fieldmap_maptype'); if (MAP_MODES.includes(v)) return v; } catch (e) { /* ignore */ } return 'road'; })();
  // вид карты запоминается на телефоне; при первом запуске — Италия, потом объекты или GPS
  const VIEW_KEY = 'fieldmap_view';
  let viewFresh = false;
  const V = (() => {   // rot — поворот карты (радианы, по часовой)
    try {
      const v = JSON.parse(localStorage.getItem(VIEW_KEY));
      if (v && [v.lat, v.lng, v.z].every(Number.isFinite)) return { lat: clamp(v.lat, -85, 85), lng: v.lng, z: clamp(v.z, 3, 20), rot: Number.isFinite(v.rot) ? v.rot : 0 };
    } catch (e) { /* ignore */ }
    viewFresh = true;
    return { lat: 42.8, lng: 12.5, z: 6, rot: 0 };
  })();
  let viewTimer = null;
  function saveView() {
    clearTimeout(viewTimer);
    viewTimer = setTimeout(() => {
      try { localStorage.setItem(VIEW_KEY, JSON.stringify({ lat: V.lat, lng: V.lng, z: V.z, rot: V.rot || 0 })); } catch (e) { /* ignore */ }
    }, 400);
  }
  // тайлы Google: схема (m) или спутник с подписями улиц (y). crossOrigin — чтобы карту можно было сохранить в PDF
  const gTileCache = new Map();                  // ключ -> Image; порядок вставки — для вытеснения старых
  let gTileRaf = null;
  const gTileReady = (img) => !!(img && img.complete && img.naturalWidth);
  function gTile(z, x, y, load) {
    const lyr = mapMode === 'sat' ? 'y' : 'm';
    const key = lyr + LANG + '/' + z + '/' + x + '/' + y;
    let img = gTileCache.get(key);
    if (img) { gTileCache.delete(key); gTileCache.set(key, img); return img; }
    if (!load) return null;
    img = new Image();
    img.crossOrigin = 'anonymous';
    img.onload = () => { if (!gTileRaf) gTileRaf = requestAnimationFrame(() => { gTileRaf = null; draw(); }); };
    img.onerror = () => setTimeout(() => { if (gTileCache.get(key) === img) gTileCache.delete(key); }, 10000);   // без сети: повторим позже
    img.src = `https://mt${(x + y) % 4}.google.com/vt/lyrs=${lyr}&hl=${LANG}&x=${x}&y=${y}&z=${z}` + (DPR > 1.5 ? '&scale=2' : '');
    gTileCache.set(key, img);
    if (gTileCache.size > 500) gTileCache.delete(gTileCache.keys().next().value);
    return img;
  }
  // рисуется без поворота (холст поворачивает withMapRotation): при повороте закрываем круг вокруг центра
  function drawGoogle(W, H) {
    const tz = clamp(Math.round(V.z), 0, 20);
    const k = Math.pow(2, V.z - tz), n = Math.pow(2, tz);
    const size = TILE * k + (V.rot ? 0.6 : 0);   // при повороте тайлы чуть внахлёст — без светлых швов
    const c = worldPx(V.lat, V.lng, tz);
    const R = V.rot ? Math.hypot(W, H) / 2 : 0, hw = V.rot ? R : W / 2, hh = V.rot ? R : H / 2;
    const x0 = Math.floor((c[0] - hw / k) / TILE), x1 = Math.floor((c[0] + hw / k) / TILE);
    const y0 = Math.max(0, Math.floor((c[1] - hh / k) / TILE)), y1 = Math.min(n - 1, Math.floor((c[1] + hh / k) / TILE));
    for (let y = y0; y <= y1; y++) {
      for (let x = x0; x <= x1; x++) {
        const xx = ((x % n) + n) % n;
        const sx = W / 2 + (x * TILE - c[0]) * k, sy = H / 2 + (y * TILE - c[1]) * k;
        const img = gTile(tz, xx, y, true);
        if (gTileReady(img)) { ctx.drawImage(img, sx, sy, size + 0.5, size + 0.5); continue; }
        // пока тайл грузится — увеличенный кусок уже загруженного тайла крупнее
        for (let d = 1; d <= 6 && tz - d >= 0; d++) {
          const pimg = gTile(tz - d, xx >> d, y >> d, false);
          if (!gTileReady(pimg)) continue;
          const m = 1 << d, sw = pimg.naturalWidth / m, sh = pimg.naturalHeight / m;
          ctx.drawImage(pimg, (xx % m) * sw, (y % m) * sh, sw, sh, sx, sy, size + 0.5, size + 0.5);
          break;
        }
      }
    }
    ctx.save();
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);   // подпись не поворачивается вместе с картой
    ctx.font = '11px system-ui, sans-serif'; ctx.textBaseline = 'bottom'; ctx.textAlign = 'left';
    ctx.fillStyle = mapMode === 'sat' ? 'rgba(255,255,255,.85)' : 'rgba(0,0,0,.6)';
    ctx.fillText('© Google', 8, H - 6);
    ctx.restore();
  }
""")
rep("""    } else if (mapMode === 'photo' && bgImg.complete && bgImg.naturalWidth) {
      // фото: масштаб относительно уровня BG.z, центр фото — в BG.lat/BG.lng (без поворота — его делает холст)
      const k = Math.pow(2, V.z - BG.z), pb = worldPx(BG.lat, BG.lng, V.z), cc = [W / 2 + pb[0] - c[0], H / 2 + pb[1] - c[1]];
      const w = bgImg.naturalWidth * k, hh = bgImg.naturalHeight * k;
      ctx.drawImage(bgImg, cc[0] - w / 2, cc[1] - hh / 2, w, hh);
    } else {
      // запасной вариант: сетка""", """    } else if (mapMode !== 'grid') {
      drawGoogle(W, H);
    } else {
      // запасной вариант (PDF без подложки): сетка""")
rep("  function toggleBg() { mapMode = mapMode === 'photo' ? 'white' : mapMode === 'white' ? 'grid' : 'photo'; renderDrawer(); draw(); }\n"
    "  function mapModeName() { return mapMode === 'photo' ? tr('Фото: Бузалла') : mapMode === 'white' ? tr('Белая карта') : tr('Сетка'); }\n",
    """  function toggleBg() {
    mapMode = MAP_MODES[(MAP_MODES.indexOf(mapMode) + 1) % MAP_MODES.length];
    try { localStorage.setItem('fieldmap_maptype', mapMode); } catch (e) { /* ignore */ }
    renderDrawer(); draw();
  }
  function mapModeName() { return mapMode === 'sat' ? tr('Спутник Google') : mapMode === 'white' ? tr('Белая карта') : tr('Схема Google'); }
""")
rep("  bgImg.addEventListener('load', () => draw());\n", "")
# вид карты запоминается: после сдвига и поворота
rep("  function onMove() {\n    lastMoveAt = performance.now();\n", "  function onMove() {\n    saveView();\n    lastMoveAt = performance.now();\n")
rep("""    const n = b.querySelector('svg');
    if (n) n.style.transform = `rotate(${V.rot}rad)`;
  }""", """    const n = b.querySelector('svg');
    if (n) n.style.transform = `rotate(${V.rot}rad)`;
    saveView();
  }""")

# ---------------------------------------------------------------- GPS
rep("    drawPhotoPins();\n    if (mode === 'line' && LS.layerMode", "    drawPhotoPins();\n    drawGps();\n    if (mode === 'line' && LS.layerMode")
GPS = r"""  // ---------- GPS: синяя точка и круг точности; кнопка ◎ переводит карту к текущей позиции ----------
  const GPS = { pos: null, acc: 0, t: 0, watch: null, center: false, denied: false };
  function gpsStart() {
    if (GPS.watch !== null || !navigator.geolocation) return;
    try {
      GPS.watch = navigator.geolocation.watchPosition(gpsFix, gpsErr, { enableHighAccuracy: true, maximumAge: 5000, timeout: 30000 });
    } catch (e) { GPS.watch = null; }
  }
  function gpsStop() {
    if (GPS.watch === null) return;
    try { navigator.geolocation.clearWatch(GPS.watch); } catch (e) { /* ignore */ }
    GPS.watch = null;
  }
  function gpsFix(p) {
    GPS.pos = [p.coords.latitude, p.coords.longitude];
    GPS.acc = p.coords.accuracy || 0;
    GPS.t = Date.now();
    GPS.denied = false;
    // при самом первом запуске карта сама переходит к текущему месту
    if (GPS.center || viewFresh) { GPS.center = false; viewFresh = false; flyTo(GPS.pos[0], GPS.pos[1], Math.max(V.z, 17)); } else draw();
  }
  function gpsErr(e) {
    if (e && e.code === 1) { GPS.denied = true; gpsStop(); }
    if (!GPS.center) return;
    GPS.center = false;
    toast(e && e.code === 1 ? 'Нет доступа к геолокации. Разрешите его в настройках телефона'
      : e && e.code === 2 ? 'Местоположение недоступно: включите GPS' : 'Не удалось определить местоположение');
  }
  function gpsButton() {
    if (!navigator.geolocation) { toast('Геолокация недоступна на этом устройстве'); return; }
    if (GPS.pos) { flyTo(GPS.pos[0], GPS.pos[1], Math.max(V.z, 17)); gpsStart(); return; }
    GPS.center = true;
    toast('Ищу местоположение…');
    // в приложении: доступа нет — заново спрашиваем разрешение у Android, ответ придёт в __onLocationPermission
    if (GPS.denied && window.AndroidBridge && window.AndroidBridge.requestLocationPermission) {
      window.AndroidBridge.requestLocationPermission();
      return;
    }
    gpsStop(); gpsStart();
    // разовый запрос вдобавок к слежению: на некоторых телефонах так первая точка приходит быстрее
    navigator.geolocation.getCurrentPosition(gpsFix, gpsErr, { enableHighAccuracy: true, maximumAge: 10000, timeout: 20000 });
  }
  // вызывается из MainActivity после ответа на системный запрос разрешения
  window.__onLocationPermission = (ok) => {
    if (ok) { GPS.denied = false; gpsStop(); gpsStart(); return; }
    if (GPS.center) { GPS.center = false; toast('Нет доступа к геолокации. Разрешите его в настройках телефона'); }
  };
  function drawGps() {
    if (!GPS.pos) return;
    const [x, y] = screenOf(GPS.pos[0], GPS.pos[1]);
    const mpp = 156543.03392 * Math.cos(GPS.pos[0] * Math.PI / 180) / Math.pow(2, V.z);   // метров в пикселе
    const r = GPS.acc / mpp;
    ctx.save();
    if (r > 10) {
      ctx.beginPath(); ctx.arc(x, y, Math.min(r, 5000), 0, Math.PI * 2);
      ctx.fillStyle = 'rgba(59,130,246,.16)'; ctx.fill();
      ctx.lineWidth = 1.5; ctx.strokeStyle = 'rgba(59,130,246,.65)'; ctx.stroke();
    }
    ctx.beginPath(); ctx.arc(x, y, 8, 0, Math.PI * 2);
    ctx.fillStyle = '#3b82f6'; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = '#fff'; ctx.stroke();
    ctx.restore();
  }

"""
insert_before("  // ---------- переходы по карте ----------\n", GPS)
rep("  $('fabGps').onclick = () => notYet('GPS');\n", "  $('fabGps').onclick = gpsButton;\n")

# ---------------------------------------------------------------- «Поделиться» маркером: отправить, Google Карты, копировать
rep_re(r"  // поделиться координатами маркера: системное меню «Поделиться».*?\n  function shareMarker\(m\) \{\n.*?\n    toast\(coords\);\n  \}\n", r"""  // копирование текста: буфер обмена, если нельзя — через скрытое поле
  function copyText(text) {
    const fallback = () => {
      const t = h('textarea', { style: 'position:fixed;opacity:0' }); t.value = text;
      document.body.append(t); t.select();
      try { document.execCommand('copy'); } catch (e) { /* ignore */ }
      t.remove();
    };
    try { navigator.clipboard.writeText(text).catch(fallback); } catch (e) { fallback(); }
    toast('Скопировано');
  }
  // поделиться маркером: отправить точку (WhatsApp, Telegram, почта…) или открыть её в Google Картах
  function shareMarker(m) {
    const name = m.name || tr('Маркер');
    const lat = m.lat.toFixed(6), lng = m.lng.toFixed(6);
    const url = `https://www.google.com/maps/search/?api=1&query=${lat},${lng}`;
    const text = `${name}\n${lat}, ${lng}\n${url}`;
    const B = window.AndroidBridge;
    // в приложении — сразу системное окно «Поделиться» со списком приложений (WhatsApp, Telegram, Карты, копировать…)
    if (B && B.shareText) { B.shareText(text); return; }
    if (navigator.share) { navigator.share({ title: name, text }).catch(() => {}); return; }
    openSheet(
      h('h3', { text: name }),
      h('div', { class: 'share-coords', text: `${lat}, ${lng}` }),
      h('button', { class: 'btn primary', text: 'Отправить (WhatsApp, Telegram…)', onclick: () => {
        closeSheet();
        if (B && B.shareText) B.shareText(text);
        else if (navigator.share) navigator.share({ title: name, text }).catch(() => {});
        else copyText(text);
      } }),
      h('button', { class: 'btn', text: 'Открыть в Google Картах', onclick: () => {
        closeSheet();
        if (B && B.openMap) B.openMap(Number(lat), Number(lng), name); else window.open(url, '_blank');
      } }),
      h('button', { class: 'btn', text: 'Скопировать координаты', onclick: () => { closeSheet(); copyText(`${lat}, ${lng}`); } }),
      h('button', { class: 'btn ghost', text: 'Отмена', onclick: closeSheet }));
  }
""", re.S)

# ---------------------------------------------------------------- фото: общее хранилище Store, скачивание по запросу
rep("  const PhotoStore = (() => {\n",
    "  // в приложении картинки хранит Store (IndexedDB «fieldmap»): чужие фото он скачивает с общей карты, только когда их открывают\n"
    "  const PhotoStore = ST ? {\n"
    "    put: (id, src) => ST.photoPut(id, src),\n"
    "    get: (id) => ST.photoGet(id),\n"
    "    del: (id) => ST.photoDel(id),\n"
    "    keys: () => ST.photoKeys(),\n"
    "  } : (() => {\n")
rep("""  function photoSrc(p) {
    if (!isShot(p)) return Promise.resolve(p || null);""", """  function photoSrc(p) {
    if (typeof p === 'string' && p.startsWith('photo:')) return PhotoStore.get(p.slice(6));   // фото из галереи и старые фото
    if (!isShot(p)) return Promise.resolve(p || null);""")
rep("""  function gpsOnce() {
    return new Promise((res) => {""", """  function gpsOnce() {
    // свежая точка от слежения GPS — сразу
    if (GPS.pos && Date.now() - GPS.t < 20000) return Promise.resolve({ lat: GPS.pos[0], lng: GPS.pos[1], acc: GPS.acc });
    return new Promise((res) => {""")
rep("toast(p.gps ? 'Фото сохранено' : 'Фото сохранено. Место — по карте (GPS — в приложении)');",
    "toast(p.gps ? 'Фото сохранено' : 'Фото сохранено. Место — по карте (нет GPS)');")
rep("""    S.markers.concat(S.lines).forEach((it) => (it.photos || []).forEach((p) => { if (isShot(p)) used.add(p.id); }));""",
    """    S.markers.concat(S.lines).forEach((it) => (it.photos || []).forEach((p) => {
      const id = isShot(p) ? p.id : typeof p === 'string' && p.startsWith('photo:') ? p.slice(6) : null;
      if (id) used.add(id);
    }));""")
# поделиться фото — через AndroidBridge
rep("""    const blob = new Blob([bytes], { type: 'image/jpeg' });
    let file = null;
    try { file = new File([blob], name, { type: 'image/jpeg' }); } catch (e) { file = null; }
    if (file && navigator.canShare && navigator.canShare({ files: [file] })) {
      try { await navigator.share({ files: [file], title: name }); return; } catch (e) { if (e && e.name === 'AbortError') return; }
    }""", """    const blob = new Blob([bytes], { type: 'image/jpeg' });
    if (hasFileBridge()) { await giveBlob(name, 'image/jpeg', blob, true); return; }
    let file = null;
    try { file = new File([blob], name, { type: 'image/jpeg' }); } catch (e) { file = null; }
    if (file && navigator.canShare && navigator.canShare({ files: [file] })) {
      try { await navigator.share({ files: [file], title: name }); return; } catch (e) { if (e && e.name === 'AbortError') return; }
    }""")

# ---------------------------------------------------------------- защита работы: кто добавил, корзина
# карточка маркера и линии: кто добавил и кто менял; просмотр фото: кто снял
rep("""        h('div', { class: 'tb-dt', text: fmtDate(date) }),
        desc ? h('div', { class: 'tb-desc', text: desc }) : null,""", """        h('div', { class: 'tb-dt', text: fmtDate(date) }),
        authorText(owner) ? h('div', { class: 'tb-dt tb-by', text: authorText(owner) }) : null,
        desc ? h('div', { class: 'tb-desc', text: desc }) : null,""")
rep("""    $('vCount').textContent = `${viewer.i + 1} / ${viewer.list.length}`;""",
    """    $('vCount').textContent = `${viewer.i + 1} / ${viewer.list.length}` + (shotAuthor(p) ? ` · ${shotAuthor(p)}` : '');""")
# фото удалённых объектов (в корзине) не выбрасываем
rep("""    (await PhotoStore.keys()).forEach((k) => { if (!used.has(k)) PhotoStore.del(k); });""",
    """    if (ST && ST.trashPhotoIds) (await ST.trashPhotoIds()).forEach((id) => used.add(id));
    (await PhotoStore.keys()).forEach((k) => { if (!used.has(k)) PhotoStore.del(k); });""")

# ---------------------------------------------------------------- адрес на фото и место в отчёте (OpenStreetMap)
# третья строка подписи фото — адрес места съёмки; без сети — как раньше, объект и название
rep("""    const src = await stampPhoto(file, { t, at, place: photoPlace(it, kind) });""",
    """    const addr = await GEO.address(at[0], at[1], 5000);
    const src = await stampPhoto(file, { t, at, place: addr || photoPlace(it, kind) });""")
# место в отчёте: вписанное вручную главнее, иначе — по первому маркеру дня
rep("""  function placeOf(ds) {
    const P = S.reportPlace || {};
    if (P[ds] != null) return P[ds];""", """  function placeOf(ds) {
    const P = S.reportPlace || {};
    if (P[ds] != null && P[ds] !== '') return P[ds];
    const A = S.reportAuto || {};
    if (A[ds]) return A[ds];""")
rep("""    placeIn.addEventListener('change', () => { setPlace(day, placeIn.value); if (!edited) fill(); });""",
    """    placeIn.addEventListener('change', () => { setPlace(day, placeIn.value); if (!edited) fill(); });
    // место не вписано — определяется само по первому маркеру дня (нужен интернет)
    if (!(S.reportPlace || {})[day] && d.list.length) {
      const shown = placeIn.value, note = h('div', { class: 'pg-note', text: 'Определяю место по первому маркеру дня…' });
      placeIn.after(note);
      autoPlaceFor(day).then((v) => {
        if (v && placeIn.value === shown && document.activeElement !== placeIn) { placeIn.value = v; if (!edited) fill(); }
        note.textContent = tr(v ? 'Определено по первому маркеру дня. Можно исправить вручную' : 'Не удалось определить место: нет интернета');
      });
    }""")

# ---------------------------------------------------------------- камера внутри приложения (CAM в app_part.js)
# подпись: на строке координат — точность GPS и направление съёмки
rep("""          const lines = [fmtStamp(info.t), `${info.at[0].toFixed(5)}, ${info.at[1].toFixed(5)}`, info.place].filter(Boolean);""",
    """          const lines = [fmtStamp(info.t), `${info.at[0].toFixed(5)}, ${info.at[1].toFixed(5)}` + (info.acc ? ` ±${Math.round(info.acc)} м` : '') + (info.dir ? `  ${info.dir}` : ''), info.place].filter(Boolean);""")
rep("""  function takePhoto(it, kind) {
    if (!canEditIn(it.folderId)) { noRights(); return; }
""", """  function takePhoto(it, kind) {
    if (!canEditIn(it.folderId)) { noRights(); return; }
    if (CAM.ok() && !takePhoto.native) {
      CAM.open(it, kind, (p) => {
        it.photos = it.photos || [];
        it.photos.push(p);
        commit();
        closeMSheet();
        openViewer(it.photos, it.photos.length - 1, it);
        toast(p.gps ? 'Фото сохранено' : 'Фото сохранено. Место — по карте (нет GPS)');
      }, () => { takePhoto.native = true; try { takePhoto(it, kind); } finally { takePhoto.native = false; } });
      return;
    }
""")
rep("""        h('label', { class: 'pg-row accent add', onpointerdown: () => { camFix = gpsOnce(); } },""",
    """        CAM.ok() ? h('button', { type: 'button', class: 'pg-row accent add', onclick: () => CAM.open(d, 'm', (p) => { d.photos.push(p); redraw(); if (persist) persist(); }, () => cam.click()) },
          ico('camera'), h('span', { text: 'Снять фото' })) :
        h('label', { class: 'pg-row accent add', onpointerdown: () => { camFix = gpsOnce(); } },""")

# ---------------------------------------------------------------- «Слои карты»: цифры — только по активному объекту
rep("""  function layerTotals() {
    const t = { cable: 0, tube: 0, custom: 0 };
    S.lines.forEach((l) => { if (!inView(l)) return;""", """  // объект, по которому считаются цифры в «Слоях карты»: активный (вместе с подпапками линий); нет активного — что видно
  function statFolders() {
    const a = folderById(S.activeFolderId);
    if (!a) return null;
    return new Set(folderTree(topFolderId(a.id)));
  }
  const inStat = (fid, set) => (set ? set.has(fid) : inViewFolder(fid));
  function layerTotals() {
    const t = { cable: 0, tube: 0, custom: 0 }, st = statFolders();
    S.lines.forEach((l) => { if (!inStat(l.folderId, st)) return;""")
rep("""      h('div', { class: 'mp-head', text: tr('Слои карты') }),
      mapPopRow('markers', markerSampleURL(), tr('Маркеры'), String(S.markers.filter((m) => inViewFolder(m.folderId)).length)),
      mapPopRow('lines', layerSampleURL('custom', '#a3a3a3'), tr('Линии'), fmtLen(S.lines.filter((l) => inViewFolder(l.folderId)).reduce((a, l) => a + pathLen(l.points || []), 0))),""",
    """      h('div', { class: 'mp-head', text: tr('Слои карты') }),
      statFolders() ? h('div', { class: 'mp-obj', text: `${tr('Объект:')} ${topFolderName(S.activeFolderId)}` }) : null,
      mapPopRow('markers', markerSampleURL(), tr('Маркеры'), String(S.markers.filter((m) => inStat(m.folderId, statFolders())).length)),
      mapPopRow('lines', layerSampleURL('custom', '#a3a3a3'), tr('Линии'), fmtLen(S.lines.filter((l) => inStat(l.folderId, statFolders())).reduce((a, l) => a + pathLen(l.points || []), 0))),""")
rep("""    const g = new Map();
    S.lines.forEach((l) => { if (!inViewFolder(l.folderId)) return; (l.layers || []).forEach((ly) => {""",
    """    const g = new Map(), st = statFolders();
    S.lines.forEach((l) => { if (!inStat(l.folderId, st)) return; (l.layers || []).forEach((ly) => {""")

# ---------------------------------------------------------------- просмотр фото: «Отметить» и «Удалить» (MARK в app_part.js)
rep("""    h('button', { type: 'button', id: 'vWhere', class: 'v-act', onclick: photoWhere }, ico('target'), h('span', { text: 'Где снято' }))));""",
    """    h('button', { type: 'button', id: 'vWhere', class: 'v-act', onclick: photoWhere }, ico('target'), h('span', { text: 'Где снято' })),
    h('button', { type: 'button', id: 'vMark', class: 'v-act', onclick: () => markViewerPhoto() }, ico('pencil'), h('span', { text: 'Отметить' }))));
$('viewer').querySelector('.v-top').insertBefore(h('button', { type: 'button', id: 'vDel', class: 'v-del', 'aria-label': 'Удалить фото', onclick: () => deleteViewerPhoto() }, ico('trash')), $('vClose'));""")
rep("""    const w = $('vWhere');
    if (w) w.hidden = !(viewer.owner && isShot(p) && typeof p.lat === 'number');""",
    """    const w = $('vWhere');
    if (w) w.hidden = !viewer.owner;   // место съёмки, а если его нет — сам маркер или линия
    const can = !!(viewer.owner && canEditIn(viewer.owner.folderId));
    if ($('vMark')) $('vMark').hidden = !can;
    if ($('vDel')) $('vDel').hidden = !can;""")

# ---------------------------------------------------------------- PDF: «Поделиться» и «Сохранить» через AndroidBridge
rep("""    const blob = new Blob([pdf], { type: 'application/pdf' });
    if (share) {
      // «Поделиться» — системное меню телефона (WhatsApp, почта…); где его нет — файл сохраняется""", """    const blob = new Blob([pdf], { type: 'application/pdf' });
    if (hasFileBridge()) { if (await giveBlob(name, 'application/pdf', blob, share)) endAreaPdf(); return; }
    if (share) {
      // «Поделиться» — системное меню телефона (WhatsApp, почта…); где его нет — файл сохраняется""")
rep("""  async function deliverPdf(pdf, name, share) {
    const blob = new Blob([pdf], { type: 'application/pdf' });
""", """  async function deliverPdf(pdf, name, share) {
    const blob = new Blob([pdf], { type: 'application/pdf' });
    if (hasFileBridge()) return giveBlob(name, 'application/pdf', blob, share);
""")

# ---------------------------------------------------------------- меню: общая карта, тип карты, аккаунт; без «Люди и роли»
rep("""        row('☁️', 'Общая карта', 'Синхронизация не запускается в прототипе', () => notYet('Синхронизация')),""",
    """        UPD.offer ? row(ico('import'), `${tr('Доступно обновление')} ${UPD.offer.name || ''}`, tr('Нажмите, чтобы обновить'), () => { closeDrawer(); UPD.show(); }) : null,
        row('☁️', 'Общая карта', syncSubtitle(), () => { closeDrawer(); openSyncPage(); }),
        ST && ST.mapId && AU && AU.google() ? row(ico('people'), 'Участники карты', tr('Кто работает с этой картой'), () => { closeDrawer(); openMembers(); }) : null,""")
rep("""        row(ico('user'), `${tr('Вы:')} ${me().name}`, `${personSub(Object.assign({}, me(), { id: null }))} · ${tr('Смотреть как…')}`, openWhoAmI),
        isManager() ? row(ico('people'), 'Люди и роли', peopleSummary(), () => { closeDrawer(); openPeople(); }) : null,""",
    """        AU && AU.google() ? row(ico('user'), `${tr('Вы:')} ${me().name}`, tr('Аккаунт'), () => { closeDrawer(); openAccount(); })
          : row(ico('user'), 'Войти через Google', tr('Не вошли — общая карта недоступна'), () => { closeDrawer(); signInFlow(); }),""")
rep("""      lbl('Данные'),
      toggleRow('Импорт KML', false, () => notYet('Импорт')),
      toggleRow('Экспорт KML', false, () => notYet('Экспорт')),
      toggleRow('Экспорт данных в приложение', false, exportForApp),
    ]);""", """      lbl('Данные'),
      actRow('import', 'Импорт данных или KML', importFile),
      actRow('export', 'Экспорт KML', exportKml),
      actRow('export', 'Экспорт данных (объекты, фото, кабели)', exportData),
      lbl('Аккаунт'),
      AU && AU.google() ? actRow('user', `${tr('Вы:')} ${me().name}`, () => { closePage(); openAccount(); })
        : actRow('user', 'Войти через Google', () => { closePage(); signInFlow(); }),
      lbl('Приложение'),
      actRow('import', `${tr('Версия')} ${UPD.version()} — ${tr('проверить обновление')}`, () => UPD.check(true)),
      toggleRow('Пробные версии: получать обновления раньше всех (для проверки)', UPD.channel() === 'test',
        () => { UPD.setChannel(UPD.channel() === 'test' ? 'stable' : 'test'); openSettings(); }),
    ]);""")
rep("""    const toggleRow = (text, on, onclick) => h('button', { class: 'lang-row' + (on ? ' sel' : ''), onclick },
      h('span', { class: 'lang-name', text }), h('span', { class: 'lang-dot' }));
    openPage('Настройки',""", """    const toggleRow = (text, on, onclick) => h('button', { class: 'lang-row' + (on ? ' sel' : ''), onclick },
      h('span', { class: 'lang-name', text }), h('span', { class: 'lang-dot' }));
    const actRow = (icon, text, onclick) => h('button', { class: 'lang-row act-row', onclick },
      h('span', { class: 'lang-name', text }), ico(icon));
    openPage('Настройки',""")
rep("""        row(ico('settings'), 'Настройки', 'Язык, подписи, импорт и экспорт', () => { closeDrawer(); openSettings(); })));""",
    """        ST ? row(ico('trash'), 'Корзина', 'Удалённое можно вернуть в течение 30 дней', () => { closeDrawer(); openTrash(); }) : null,
        row(ico('settings'), 'Настройки', 'Язык, подписи, импорт и экспорт', () => { closeDrawer(); openSettings(); })));""")
rep("    document.title = tr('FieldMap прототип');\n", "    document.title = 'FieldMap';\n")

# ---------------------------------------------------------------- отчёт: место вписывают сами; рапорт можно отправить
rep("""    nodes.push(pgSec('Место (ближайший город)'), pgCard(placeIn,
      h('div', { class: 'pg-note', text: 'В приложении город определится сам — по тому, где стоят маркеры' })));""",
    """    nodes.push(pgSec('Место (ближайший город)'), pgCard(placeIn));""")
rep("""      try { navigator.clipboard.writeText(txt.value).then(done, manual); } catch (e) { manual(); }
    }, 'accent')));""",
    """      try { navigator.clipboard.writeText(txt.value).then(done, manual); } catch (e) { manual(); }
    }, 'accent'), window.AndroidBridge && window.AndroidBridge.shareText ? pgRow('export', tr('Поделиться рапортом'), () => {
      if (placeIn.value.trim() !== placeOf(day)) { setPlace(day, placeIn.value); if (!edited) fill(); }
      window.AndroidBridge.shareText(txt.value);
    }, 'accent') : null));""")

# ---------------------------------------------------------------- файлы, общая карта, аккаунт, присланные точки, «Назад»
APP = open(sys.argv[3] if len(sys.argv) > 3 else __file__.replace('port.py', 'app_part.js'), encoding='utf-8').read()
insert_before("  // ---------- подключение кнопок ----------\n", APP)

# ---------------------------------------------------------------- старт
rep("""  // проект и выполнение: один раз всё красное (как оно выглядело) становится проектом, цвет остаётся
  if (!S.stageV1) {""", """  // обновление со старого приложения (3.x): там объект без своего цвета рисовался цветом своего объекта (папки),
  // а здесь — красным. Один раз прописываем цвет объекта, и всё старое остаётся «Выполнено» с прежним видом
  // (миграция «красное — это проект» не запускается)
  if (!S.apkV4) {
    if (!S.stageV1) {
      const fc = (fid) => { const f = folderById(fid); return f && f.color ? safeColor(f.color) : PALETTE[0]; };
      S.markers.forEach((m) => { if (!m.color) m.color = fc(m.folderId); });
      S.lines.forEach((l) => { if (!l.color) l.color = fc(l.folderId); });
      S.stageV1 = true;
    }
    S.apkV4 = true;
  }
  // проект и выполнение: один раз всё красное (как оно выглядело) становится проектом, цвет остаётся
  if (!S.stageV1) {""")
rep("""  applyStatic();
  saveData();
  resize();
  updateFolderChip();
  renderDrawer();
})();""", """  applyStatic();
  saveData();
  resize();
  updateCompass();
  if (viewFresh && allPoints().length) { viewFresh = false; fitPoints(allPoints()); }
  updateFolderChip();
  renderDrawer();
  appStart();
})();""")

# ---------------------------------------------------------------- фото линии в карточке, как у маркера; «Где снято» — всегда
rep("""      // у линии фото не показываем сразу (не загружаем) — только кнопка «Где сняты фото»
      title: l.name, date: l.createdAt, photos: [], desc: l.description, owner: l,""",
    """      // фото линии видны в карточке, как у маркера (пользователь просил); «Где сняты фото» — все места на карте
      title: l.name, date: l.createdAt, photos: l.photos || [], desc: l.description, owner: l,""")
rep("""  function photoWhere() {
    const p = viewer.list[viewer.i], it = viewer.owner;
    if (!isShot(p) || typeof p.lat !== 'number' || !it) return;
    closeViewer(); closeMSheet();
    photoPins = { it, focus: p.id };
    flyTo(p.lat, p.lng, Math.max(V.z, 18));
  }""", """  function photoWhere() {
    const p = viewer.list[viewer.i], it = viewer.owner;
    if (!it) return;
    const isLine = Array.isArray(it.points);
    closeViewer(); closeMSheet();
    // маркер или линия, к которым относится фото, подсвечиваются
    if (isLine) selectedLineId = it.id; else selectedMarkerId = it.id;
    if (isShot(p) && typeof p.lat === 'number') {
      photoPins = { it, focus: p.id };
      flyTo(p.lat, p.lng, Math.max(V.z, 18));
    } else if (!isLine && typeof it.lat === 'number') {
      flyTo(it.lat, it.lng, Math.max(V.z, 18));
      toast('У фото нет места съёмки — показан маркер');
    } else if (isLine && it.points && it.points.length) {
      fitPoints(it.points);
      toast('У фото нет места съёмки — показана линия');
    }
    draw();
  }""")

# ---------------------------------------------------------------- новый экран настроек (openSettings2 в app_part.js)
rep("  function openSettings() {\n", "  function openSettings() { return openSettings2(); }\n  function openSettingsOld() {\n")

# ---------------------------------------------------------------- закреплённые объекты (PINS, folderMenu в app_part.js)
rep("""    folderBranch(parentId).filter((f) => canSee(f.id)).forEach((f) => {""",
    """    const branch = folderBranch(parentId).filter((f) => canSee(f.id));
    const list = parentId ? branch : PINS.sort(branch);
    const nPinned = parentId ? 0 : list.filter((f) => PINS.has(f.id)).length;
    list.forEach((f, i) => {
      if (nPinned && i === nPinned && i < list.length) nodes.push(h('div', { class: 'd-pinsep' }));""")
rep("""        h('div', { class: 'txt' }, h('div', { class: 'ttl', text: f.name })));""",
    """        h('div', { class: 'txt' }, h('div', { class: 'ttl', text: f.name })));
      if (!parentId && PINS.has(f.id)) { fr.classList.add('pinned'); const pi = ico('pin'); pi.classList.add('pin-ic'); pi.setAttribute('aria-label', tr('Закреплено')); fr.querySelector('.txt').after(pi); }""")
rep("""      if (isManager()) longPress(fr, () => { closeDrawer(); editFolder(f); });""",
    """      // удержание: закрепить наверху (может каждый — это только для своего телефона) и настройки объекта
      longPress(fr, () => folderMenu(f));""")

# ---------------------------------------------------------------- изменение точек линии (LEDIT в app_part.js)
rep("""  function draw() {
    const W = innerWidth, H = innerHeight;
    parkedReels = [];""", """  var LEDIT_ON = null;   // идёт изменение точек линии: кадр рисуется с новой формой линии (LEDIT в app_part.js)
  function draw() { if (LEDIT_ON) { LEDIT_ON.render(drawReal); return; } drawReal(); }
  function drawReal() {
    const W = innerWidth, H = innerHeight;
    parkedReels = [];""")
# карточка маркера: «Карты» — сразу открыть маркер в Google Картах (системное «Поделиться» Google Карты не показывает)
rep("""        { label: 'Поделиться', icon: 'target', onclick: () => shareMarker(m) },""",
    """        { label: 'Карты', icon: 'gmaps', onclick: () => openInMaps(m) },
        { label: 'Поделиться', icon: 'target', onclick: () => shareMarker(m) },""")
rep("""      actions: canModify(l) ? [
        { label: 'Настройки', icon: 'pencil', onclick: () => { closeMSheet(); editLine(l); } },""",
    """      actions: canModify(l) ? [
        { label: 'Настройки', icon: 'pencil', onclick: () => { closeMSheet(); editLine(l); } },
        { label: 'Точки', icon: 'editpts', onclick: () => LEDIT.start(l) },""")
rep("""      h('div', { class: 'note', text: `${tr('Длина:')} ${fmtLen(pathLen(d.points))} · ${d.points.length} ${pw(d.points.length, 'point')}` }),""",
    """      h('div', { class: 'note', text: `${tr('Длина:')} ${fmtLen(pathLen(d.points))} · ${d.points.length} ${pw(d.points.length, 'point')}` }),
      isNew ? null : h('button', { class: 'btn le-open', onclick: () => LEDIT.start(S.lines.find((x) => x.id === src.id)) }, ico('editpts'), h('span', { text: tr('Изменить точки на карте') })),""")
# «продолжить линию»: точки старой линии можно убрать кнопкой ↶ — слои пересчитываем по тем точкам, что остались
rep("""    LS.pts = pts; LS.editId = L.id; LS.pick = null;
    updateLine();""", """    LS.pts = pts; LS.editId = L.id; LS.pick = null; LS.editKeep = pts.length;   // сколько старых точек ещё осталось (↶ их убирает)
    updateLine();""")
rep("""      if (LS.editRev) flipLineS(ex, LS.editRev);   // продлили от начала — линия теперь идёт в обратную сторону
      ex.points = pts;""", """      // продлили (от начала — линия теперь идёт в обратную сторону) или убрали старые точки кнопкой ↶:
      // положения слоёв переносим по оставшимся старым точкам
      const nb = ex.points.length, keep = Math.min(nb, LS.editKeep == null ? nb : LS.editKeep), rv = !!LS.editRev;
      const ids = pts.map((p, k) => (k < keep ? (rv ? nb - 1 - k : k) : -1));
      LEDIT_REMAP(ex, pts, ids, { reversed: rv, markers: false });""")

rep("""    LS.pts.pop(); updateLine();
  }
  function updateLine() {""", """    LS.pts.pop();
    if (LS.editId && LS.editKeep != null) LS.editKeep = Math.min(LS.editKeep, LS.pts.length);
    updateLine();
  }
  function updateLine() {""")

open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s), s.count('\n'))
