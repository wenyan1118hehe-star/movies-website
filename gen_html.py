#!/usr/bin/env python3
import json
with open('movies.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

js_movies = json.dumps(data['movies'], ensure_ascii=False)

CSS = '''*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
html{font-size:16px;-webkit-font-smoothing:antialiased}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;background:#0b0f17;color:#e4e7ed;min-height:100vh;line-height:1.6}
.app-header{position:sticky;top:0;z-index:50;background:rgba(11,15,23,0.85);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid rgba(255,255,255,0.04);padding:1.25rem 2rem}
.header-inner{max-width:1200px;margin:0 auto;display:flex;align-items:center;gap:2rem}
.app-title{font-size:1.35rem;font-weight:700;letter-spacing:-0.02em;color:#fff;white-space:nowrap}
.app-title span{color:#5b7fff}
.search-wrapper{flex:1;position:relative;max-width:480px}.search-wrapper svg{position:absolute;left:14px;top:50%;transform:translateY(-50%);width:18px;height:18px;color:#5a6072}
.search-input{width:100%;padding:0.65rem 1rem 0.65rem 2.75rem;background:#181e2a;border:1px solid #252b39;border-radius:10px;color:#e4e7ed;font-size:0.9rem;outline:none;transition:border-color .2s,box-shadow .2s}
.search-input::placeholder{color:#4a5062}.search-input:focus{border-color:#5b7fff;box-shadow:0 0 0 3px rgba(91,127,255,0.12)}
.stats{margin-left:auto;font-size:.8rem;color:#5a6072;white-space:nowrap}
.app-main{max-width:1200px;margin:0 auto;padding:2rem}
.movie-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:1.25rem}
.movie-card{background:#131926;border-radius:14px;padding:1.5rem;border:1px solid rgba(255,255,255,0.04);cursor:pointer;transition:transform .2s,box-shadow .25s,border-color .2s;display:flex;flex-direction:column;gap:.6rem;text-decoration:none;color:inherit}
.movie-card:hover{transform:translateY(-3px);box-shadow:0 12px 32px rgba(0,0,0,0.4);border-color:rgba(91,127,255,0.2)}
.movie-title{font-size:1.1rem;font-weight:600;color:#fff;line-height:1.4}
.movie-meta{display:flex;align-items:center;gap:.75rem;font-size:.85rem;color:#6b7282}
.movie-rating{display:inline-flex;align-items:center;gap:.3rem;color:#f1c40f;font-weight:600}.movie-rating svg{width:16px;height:16px}
.movie-year{padding:.15rem .5rem;background:#1c2333;border-radius:6px;font-size:.78rem;color:#7a8296}
.movie-genres{display:flex;flex-wrap:wrap;gap:.4rem;margin-top:.2rem}
.genre-tag{padding:.2rem .55rem;background:#1a2131;border-radius:6px;font-size:.75rem;color:#7e8aa6}
.empty-state{text-align:center;padding:4rem 2rem;color:#5a6072}
.detail-view{display:none;animation:fadeSlideIn .35s ease;max-width:800px;margin:0 auto}
@keyframes fadeSlideIn{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:translateY(0)}}
.detail-back{display:inline-flex;align-items:center;gap:.4rem;padding:.5rem 1rem;background:#1c2333;border:none;border-radius:8px;color:#9aa2b6;font-size:.85rem;cursor:pointer;transition:background .2s,color .2s;margin-bottom:1.5rem}
.detail-back:hover{background:#242c40;color:#e4e7ed}
.detail-header{display:flex;gap:2rem;flex-wrap:wrap}
.detail-poster{width:260px;height:380px;border-radius:14px;background:linear-gradient(145deg,#1a2131,#0f1520);display:flex;align-items:center;justify-content:center;flex-shrink:0;overflow:hidden;border:1px solid rgba(255,255,255,0.05)}
.detail-poster svg{width:64px;height:64px;color:#2a3348}
.detail-info{flex:1;min-width:240px}.detail-info h1{font-size:1.8rem;font-weight:700;color:#fff;letter-spacing:-0.02em;line-height:1.3;margin-bottom:.75rem}
.detail-info .sub-meta{display:flex;flex-wrap:wrap;align-items:center;gap:.75rem;font-size:.9rem;color:#6b7282;margin-bottom:1rem}
.detail-info .sub-meta .rating-lg{color:#f1c40f;font-weight:700;font-size:1.2rem}
.detail-summary{margin-top:1.5rem;padding-top:1.5rem;border-top:1px solid rgba(255,255,255,0.06);font-size:.95rem;line-height:1.8;color:#b0b8cc}
.detail-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:1.25rem;margin-top:1.5rem}
.detail-item{background:#131926;padding:1rem 1.25rem;border-radius:10px;border:1px solid rgba(255,255,255,0.04)}
.detail-item .label{font-size:.7rem;color:#5a6072;text-transform:uppercase;letter-spacing:.05em}
.detail-item .value{font-size:.95rem;color:#e4e7ed;margin-top:.25rem;font-weight:500}
@media (max-width:640px){.header-inner{flex-wrap:wrap;gap:1rem}.search-wrapper{max-width:100%;order:3;flex:0 0 100%}.stats{display:none}.app-main{padding:1.25rem}.movie-grid{grid-template-columns:1fr}.detail-header{flex-direction:column}.detail-poster{width:100%;height:240px}}'''

JS_FUNC = r'''var movies=%s;
function renderList(list){var g=document.getElementById("movieGrid"),e=document.getElementById("emptyState");g.innerHTML="";if(list.length===0){e.style.display="block";return}e.style.display="none";list.forEach(function(m){var c=document.createElement("div");c.className="movie-card";c.innerHTML='<div class="movie-title">'+esc(m.title)+'</div><div class="movie-meta"><span class="movie-rating"><svg viewBox="0 0 24 24" fill="#f1c40f" stroke="none" width="16" height="16"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg> '+m.rating+'</span><span class="movie-year">'+m.year+'</span></div><div class="movie-genres">'+(m.genre||[]).map(function(g){return '<span class="genre-tag">'+esc(g)+'</span>'}).join('')+'</div>';c.addEventListener("click",function(){showDetail(m)});g.appendChild(c)});document.getElementById("stats").textContent=list.length+" 部电影"}
function filterMovies(kw){if(!kw.trim()){renderList(movies);return}var q=kw.trim().toLowerCase(),f=movies.filter(function(m){return m.title.toLowerCase().includes(q)||(m.director&&m.director.name&&m.director.name.toLowerCase().includes(q))||(m.genre&&m.genre.some(function(g){return g.toLowerCase().includes(q)}))});renderList(f)}
function showDetail(m){document.getElementById("listView").style.display="none";var dv=document.getElementById("detailView");dv.style.display="block";var reg=Array.isArray(m.region)?m.region.join(" / "):m.region||"",gen=Array.isArray(m.genre)?m.genre.join(" / "):m.genre||"",dur=m.duration?m.duration+" 分钟":"",dR=m.director&&m.director.region?"("+m.director.region+")":"";document.getElementById("detailContent").innerHTML='<div class="detail-header"><div class="detail-poster"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2"><rect x="2" y="2" width="20" height="20" rx="2.18"/><line x1="8" y1="2" x2="8" y2="22"/><line x1="16" y1="2" x2="16" y2="22"/><line x1="2" y1="8" x2="22" y2="8"/><line x1="2" y1="16" x2="22" y2="16"/></svg></div><div class="detail-info"><h1>'+esc(m.title)+'</h1><div class="sub-meta"><span class="rating-lg">\u2605 '+m.rating+'</span><span>'+m.year+'</span><span>'+esc(m.director?m.director.name:"")+dR+'</span><span>'+esc(dur)+'</span></div><div class="detail-summary">'+esc(m.summary||"")+'</div><div class="detail-grid"><div class="detail-item"><div class="label">\u5bfc\u6f14</div><div class="value">'+esc(m.director?m.director.name:"\u672a\u77e5")+'</div></div><div class="detail-item"><div class="label">\u7c7b\u578b</div><div class="value">'+esc(gen)+'</div></div><div class="detail-item"><div class="label">\u5730\u533a</div><div class="value">'+esc(reg)+'</div></div><div class="detail-item"><div class="label">\u7247\u957f</div><div class="value">'+esc(dur||"\u672a\u77e5")+'</div></div></div></div></div>';window.scrollTo({top:0,behavior:"smooth"})}
function esc(s){if(typeof s!="string")return String(s||"");var d=document.createElement("div");d.textContent=s;return d.innerHTML}
document.getElementById("searchInput").addEventListener("input",function(e){filterMovies(e.target.value)});document.getElementById("backBtn").addEventListener("click",function(){document.getElementById("detailView").style.display="none";document.getElementById("listView").style.display="block"});
renderList(movies);'''

page = '<!DOCTYPE html>\n<html lang="zh-CN">\n<head>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width,initial-scale=1.0">\n<title>电影档案</title>\n<style>' + CSS + '</style>\n</head>\n<body>\n<header class="app-header"><div class="header-inner"><div class="app-title">&#127916; 电影<span>档案</span></div><div class="search-wrapper"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg><input class="search-input" id="searchInput" type="text" placeholder="搜索片名、导演、类型…" autocomplete="off"></div><div class="stats" id="stats"></div></div></header>\n<main class="app-main"><div id="listView"><div class="movie-grid" id="movieGrid"></div><div class="empty-state" id="emptyState" style="display:none"><p>没有找到匹配的电影</p></div></div><div class="detail-view" id="detailView"><button class="detail-back" id="backBtn"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="19" y1="12" x2="5" y2="12"/><polyline points="12 19 5 12 12 5"/></svg>返回列表</button><div id="detailContent"></div></div></main>\n<script>\n' + (JS_FUNC % js_movies) + '\n</script>\n</body>\n</html>'

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(page)
print('OK - generated index.html')
