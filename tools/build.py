import sys, json
def build(config_js, env, out, mock_js=None):
    head = open('src/head.html', encoding='utf-8').read()
    app = open('src/app.js', encoding='utf-8').read()
    if mock_js:
        fb = '<script>' + mock_js + '</script>'
    else:
        fb = ('<script src="https://www.gstatic.com/firebasejs/9.23.0/firebase-app-compat.js"></script>'
              '<script src="https://www.gstatic.com/firebasejs/9.23.0/firebase-auth-compat.js"></script>'
              '<script src="https://www.gstatic.com/firebasejs/9.23.0/firebase-database-compat.js"></script>')
    init = ('<script>window.LMP_ENV=%s;window.LMP_DB_ROOT="v2";firebase.initializeApp(%s);</script>'
            % (json.dumps(env), config_js))
    html = (head + '<div id="root">Cargando...</div><script src="react.js"></script><script src="react-dom.js"></script>'
            + fb + init + '<script>' + app + '</script></body></html>')
    open(out, 'w', encoding='utf-8').write(html)
    print('built', out, len(html))
if __name__ == '__main__':
    cfg = open(sys.argv[1]).read().strip()
    build(cfg, sys.argv[2], sys.argv[3])
