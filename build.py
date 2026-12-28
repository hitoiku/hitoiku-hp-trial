import os

ROOT = os.path.dirname(os.path.abspath(__file__))

HEAD_TOP = """<!doctype html>
<html lang="ja">
<head>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-0TDRGVELFF"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-0TDRGVELFF');
</script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 32 32%22><rect width=%2232%22 height=%2232%22 rx=%229%22 fill=%22%230E7C6E%22/><path d=%22M9 17l5 5 9-11%22 stroke=%22white%22 stroke-width=%223%22 fill=%22none%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22/></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@500;700;900&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/styles.css">
<noscript><style>
.reveal{{opacity:1 !important; transform:none !important;}}
.intro-splash{{display:none !important;}}
.story-visual{{display:none;}}
.story-scroll{{height:auto !important; padding:60px 0;}}
.story-panels{{position:static !important;}}
.story-panel{{height:auto !important; position:static !important; padding:26px 8vw !important; justify-content:flex-start !important; text-align:left !important;}}
.story-panel-inner{{opacity:1 !important; transform:none !important; max-width:640px !important;}}
.story-tags{{justify-content:flex-start !important;}}
.story-skip{{display:none;}}
.about-teaser-shapes .shape-a, .about-teaser-shapes .shape-b{{transform:rotate(-24deg) !important;}}
.slide-in-left{{opacity:1 !important; transform:none !important;}}
.fade-in-scroll{{opacity:1 !important;}}
.hero-v2-logo-reveal{{display:none !important;}}
.mv-item[hidden]{{display:block !important;}}
#mission[hidden], #company[hidden]{{display:block !important;}}
.message-full[hidden]{{display:block !important;}}
.message-toggle{{display:none !important;}}
</style></noscript>
</head>
<body{body_class}>
"""

def header(active):
    def cls(key):
        return " active" if active == key else ""
    return f"""<header class="site-header">
  <div class="header-inner">
    <a href="index.html" class="logo"><img src="images/logo.png" alt="ヒトイク" class="logo-img" onerror="this.style.display='none';this.nextElementSibling.style.display='flex';" loading="eager"><span class="logo-fallback" style="display:none;"><span class="mark"></span><span>ヒトイク<small>UPDATE HUMAN</small></span></span></a>
    <nav class="main-nav">
      <ul>
        <li><a class="nav-link{cls('home')}" href="index.html">ホーム</a></li>
        <li class="has-dropdown">
          <a class="nav-link{cls('about')}" href="about.html">私たちについて</a>
          <ul class="dropdown">
            <li><a href="about.html#mission">経営理念</a></li>
            <li><a href="about.html#company">会社概要</a></li>
          </ul>
        </li>
        <li class="has-dropdown">
          <a class="nav-link{cls('service')}" href="recruiting.html">事業内容</a>
          <ul class="dropdown">
            <li><a href="recruiting.html#recruiting">採用伴走支援</a></li>
            <li><a href="recruiting.html#training">研修・人材育成</a></li>
            <li><a href="recruiting.html#hr-system">人事制度・組織開発</a></li>
          </ul>
        </li>
        <li><a class="nav-link{cls('works')}" href="works.html">支援実績</a></li>
      </ul>
    </nav>
    <div class="header-cta">
      <a href="contact.html" class="btn btn-primary btn-sm">Contact</a>
      <button class="nav-toggle" aria-label="メニュー"><span></span></button>
    </div>
  </div>
</header>
"""

FOOTER = """<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <a href="index.html" class="logo"><img src="images/logo.png" alt="ヒトイク" class="logo-img" onerror="this.style.display='none';this.nextElementSibling.style.display='flex';" loading="lazy"><span class="logo-fallback" style="display:none;"><span class="mark"></span><span>ヒトイク</span></span></a>
        <p>採用を入口に、定着・育成・組織づくりまで伴走する。人と組織の可能性が動き出す瞬間を<br>つくります。</p>
      </div>
      <div>
        <h4>会社情報</h4>
        <ul>
          <li><a href="about.html#mission">経営理念</a></li>
          <li><a href="about.html#company">会社概要</a></li>
        </ul>
      </div>
      <div>
        <h4>事業内容</h4>
        <ul>
          <li><a href="recruiting.html#recruiting">採用伴走支援</a></li>
          <li><a href="recruiting.html#training">研修・人材育成</a></li>
          <li><a href="recruiting.html#hr-system">人事制度・組織開発</a></li>
          <li><a href="works.html">支援実績</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="contact.html">お問い合わせフォーム</a></li>
          <li><a href="mailto:hitoiku0110@gmail.com">hitoiku0110@gmail.com</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; 2024 Hitoiku. All rights reserved.</span>
      <span>愛知県名古屋市中村区名駅4丁目24番5号 第2森ビル401 / Est. 2024.1.10</span>
    </div>
  </div>
</footer>
<script src="js/main.js"></script>
</body>
</html>
"""

def page(filename, title, desc, active, content, extra_css=None, extra_js=None, body_class=None):
    bc = f' class="{body_class}"' if body_class else ""
    head = HEAD_TOP.format(title=title, desc=desc, body_class=bc)
    if extra_css:
        head = head.replace("</head>", f'<link rel="stylesheet" href="{extra_css}">\n</head>')
    footer = FOOTER
    if extra_js:
        footer = footer.replace('<script src="js/main.js"></script>',
                                 f'<script src="js/main.js"></script>\n<script src="{extra_js}"></script>')
    html = head + header(active) + content + footer
    with open(os.path.join(ROOT, filename), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", filename)
