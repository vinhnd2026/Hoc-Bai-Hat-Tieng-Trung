(function(){
"use strict";
const S = window.SONG_DATA;
if(!S) return;
const $ = id => document.getElementById(id);
const audio = $("audio");
/* Lớp phát: mode "youtube" nhúng MV chính thức (bản live public),
   mode "audio" dùng mp3 nhúng sẵn (file HTML độc lập, offline).
   Mọi mốc thời gian trong dữ liệu là thời gian bài hát; YouTube lệch youtubeOffset. */
const useYT = S.mode === "youtube" && !!S.youtubeId;
const YT_OFF = S.youtubeOffset || 0;
let ytPlayer = null, ytReady = false, ytState = -1;
function pTime(){ return useYT ? (ytReady ? Math.max(0, ytPlayer.getCurrentTime() - YT_OFF) : 0) : audio.currentTime; }
function pDuration(){ return useYT ? (ytReady ? Math.max(0, ytPlayer.getDuration() - YT_OFF) : 0) : audio.duration; }
function pPaused(){ return useYT ? ytState !== 1 : audio.paused; }
function pPlay(){ if(useYT){ if(ytReady) ytPlayer.playVideo(); } else audio.play(); }
function pPause(){ if(useYT){ if(ytReady) ytPlayer.pauseVideo(); } else audio.pause(); }
function pSeek(t){ t = Math.max(0, t); if(useYT){ if(ytReady) ytPlayer.seekTo(t + YT_OFF, true); } else audio.currentTime = t; }
function pRate(r){ if(useYT){ if(ytReady) ytPlayer.setPlaybackRate(r); } else audio.playbackRate = r; }
function onPlayState(playing){
  $("btn-play").textContent = playing ? "⏸ Tạm dừng" : "▶ Nghe trọn bài";
  const st = $("video-stage"); if(st) st.classList.toggle("playing", playing);
}
if(useYT){
  document.body.classList.add("yt-mode");
  const tag = document.createElement("script");
  tag.src = "https://www.youtube.com/iframe_api";
  document.head.appendChild(tag);
  window.onYouTubeIframeAPIReady = function(){
    ytPlayer = new YT.Player("yt-player", {
      videoId: S.youtubeId,
      playerVars: {controls:0, rel:0, modestbranding:1, playsinline:1, iv_load_policy:3, disablekb:1, fs:0},
      events: {
        onReady: function(){
          ytReady = true;
          ytPlayer.seekTo(YT_OFF, true); ytPlayer.pauseVideo();
          $("time-dur").textContent = fmt(pDuration());
          updateNow();
        },
        onStateChange: function(e){
          ytState = e.data;
          onPlayState(e.data === 1);
          updateNow();
        }
      }
    });
  };
  setInterval(updateNow, 120);
}
const linesById = {};
S.lines.forEach(l => linesById[l.id] = l);
const occ = S.occurrences;
let curOcc = -1, studyIdx = 0, stopAt = null, loopSentence = false;
const storeKey = "song-" + S.slug + "-learned";
let learned = new Set();
try{ learned = new Set(JSON.parse(localStorage.getItem(storeKey) || "[]")); }catch(e){}
function saveLearned(){ try{ localStorage.setItem(storeKey, JSON.stringify([...learned])); }catch(e){} }
function fmt(t){ if(!isFinite(t)) return "0:00"; t=Math.max(0,Math.floor(t)); return Math.floor(t/60)+":"+String(t%60).padStart(2,"0"); }
function esc(s){ return String(s??"").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c])); }
/* pinyin của từng chữ trong đúng câu (biến điệu / đọc nhẹ) */
const PY_OVERRIDE = {1:{"不":"bú"},8:{"一":"yí"},14:{"个":"ge","宁":"nìng"},17:{"个":"ge"},
  18:{"不":"bú"},19:{"边":"bian","哪":"na"},20:{"边":"bian"},21:{"个":"ge"},22:{"不":"bú"}};
function charPinyin(line, ch){
  const o = PY_OVERRIDE[line.id];
  if(o && o[ch]) return o[ch];
  const c = S.chars[ch];
  return c ? c.pinyin.split(" ")[0].split("(")[0] : "";
}
function karaokeHTML(line){
  return [...line.zh].map(ch =>
    `<span class="kch"><span class="kpy">${esc(charPinyin(line,ch))}</span>${esc(ch)}</span>`).join("");
}
function paintKaraoke(container, frac){
  const els = container.querySelectorAll(".kch, .ch");
  if(!els.length) return;
  const pos = Math.max(0, Math.min(1, frac)) * els.length;
  els.forEach((el,i)=>{
    el.classList.toggle("sung", i < Math.floor(pos));
    el.classList.toggle("current", i === Math.floor(pos) && pos < els.length);
  });
}
/* cánh hoa rơi trong khung video */
(function petals(){
  const box = $("petals"); if(!box) return;
  for(let i=0;i<26;i++){
    const el=document.createElement("i");
    const sz = 7+Math.random()*9;
    el.style.left = (Math.random()*104)+"%";
    el.style.width = sz+"px"; el.style.height = (sz*.72)+"px";
    el.style.opacity = .35+Math.random()*.5;
    el.style.animationDuration = (9+Math.random()*10)+"s";
    el.style.animationDelay = (-Math.random()*14)+"s";
    box.appendChild(el);
  }
})();

/* ---------- Stage 1: whole song ---------- */

const secEl = $("sections");
S.sections.forEach(sec=>{
  const b=document.createElement("button");
  b.textContent = sec.name + " · " + fmt(sec.start);
  b.addEventListener("click", ()=>seekPlay(sec.start));
  secEl.appendChild(b);
});

function seekPlay(t){ stopAt=null; pSeek(t); pPlay(); }
function sectionAt(t){
  let name = S.sections[0] ? S.sections[0].name : "";
  S.sections.forEach(s=>{ if(t>=s.start) name=s.name; });
  return name;
}
function updateNow(){
  const t = pTime();
  $("time-cur").textContent = fmt(t);
  const dur = pDuration(); if(dur) $("progress").value = Math.round(t/dur*1000);
  const secName = sectionAt(t);
  $("now-section").textContent = secName;
  const stage = $("video-stage");
  if(stage) stage.dataset.scene =
    /Điệp khúc/.test(secName) ? "chorus" :
    /Kết/.test(secName) ? "tail" :
    /Đoạn/.test(secName) ? "verse" : "intro";
  let idx = -1;
  for(let i=0;i<occ.length;i++){ if(t>=occ[i].start && t<occ[i].end){ idx=i; break; } }
  if(idx !== curOcc){
    curOcc = idx;
    if(idx>=0){
      const l = linesById[occ[idx].line];
      $("now-zh").innerHTML = karaokeHTML(l);
      $("now-py").textContent = l.pinyin;
      $("now-hv").textContent = l.hanviet;
      $("now-vi").textContent = l.vi;
    }else{
      $("now-zh").textContent = "♪";
      $("now-py").textContent = t < occ[0].start ? "Dạo đầu — chuẩn bị nghe câu đầu tiên" : "Đoạn nhạc dạo";
      $("now-hv").textContent = "";
      $("now-vi").textContent = "";
    }
  }
  if(curOcc >= 0){
    const o = occ[curOcc];
    paintKaraoke($("now-zh"), (t-o.start)/(o.end-o.start));
    if(o.line === S.lines[studyIdx].id)
      paintKaraoke($("study-zh"), (t-o.start)/(o.end-o.start));
  }
  if(stopAt !== null && t >= stopAt){
    if(loopSentence){
      const l = S.lines[studyIdx];
      pSeek(Math.max(0, firstOcc(l.id).start - 0.15));
    }else{
      pPause(); stopAt = null;
    }
  }
}
if(!useYT){
  audio.addEventListener("timeupdate", updateNow);
  audio.addEventListener("loadedmetadata", ()=>{ $("time-dur").textContent = fmt(pDuration()); updateNow(); });
  audio.addEventListener("play", ()=>onPlayState(true));
  audio.addEventListener("pause", ()=>onPlayState(false));
}
$("big-play").addEventListener("click", e=>{ e.stopPropagation(); stopAt=null; pPlay(); });
$("video-stage").addEventListener("click", e=>{
  if(e.target.closest("button, input, .sections, .mode-tabs, .study-panel, .study-actions, .jump, .study-return")) return;
  if(!$("view-study").hidden) return;
  if(pPaused()){ stopAt=null; pPlay(); } else pPause();
});
$("btn-full").addEventListener("click", ()=>{
  const st=$("video-stage");
  if(document.fullscreenElement) document.exitFullscreen();
  else if(st.requestFullscreen) st.requestFullscreen();
});
$("btn-play").addEventListener("click", ()=>{
  if(pPaused()){ stopAt=null; pPlay(); } else pPause();
});
$("progress").addEventListener("input", e=>{
  const dur=pDuration(); if(dur){ stopAt=null; pSeek(e.target.value/1000*dur); updateNow(); }
});
$("btn-prev-line").addEventListener("click", ()=>{
  const t=pTime();
  const prev=[...occ].reverse().find(o=>o.start < t-1.2);
  seekPlay(prev ? Math.max(0,prev.start-0.15) : 0);
});
$("btn-next-line").addEventListener("click", ()=>{
  const t=pTime();
  const next=occ.find(o=>o.start > t+0.3);
  if(next) seekPlay(Math.max(0,next.start-0.15));
});
$("btn-replay-line").addEventListener("click", ()=>{
  const o = curOcc>=0 ? occ[curOcc] : occ.find(x=>x.start>pTime()) || occ[0];
  seekPlay(Math.max(0,o.start-0.15));
});
const speeds=[0.5,0.75,1,1.25]; let speedIdx=2;
$("btn-speed").addEventListener("click", ()=>{
  speedIdx=(speedIdx+1)%speeds.length;
  pRate(speeds[speedIdx]);
  $("btn-speed").textContent="Tốc độ "+speeds[speedIdx]+"×";
});
[["tog-py","hide-py"],["tog-vi","hide-vi"],["tog-hv","hide-hv"]].forEach(([id,cls])=>{
  $(id).addEventListener("click", ()=>{
    document.body.classList.toggle(cls);
    $(id).classList.toggle("on", !document.body.classList.contains(cls));
  });
});

/* ---------- Chuyển khung: nghe trọn bài <-> học từng câu (trong cùng khung video) ---------- */
let studyPlay = false;
function showView(name){
  $("view-listen").hidden = name !== "listen";
  $("view-study").hidden = name !== "study";
  $("tab-listen").classList.toggle("on", name === "listen");
  $("tab-study").classList.toggle("on", name === "study");
  if(name === "study") pPause();
}
$("tab-listen").addEventListener("click", ()=>{ studyPlay=false; $("study-return").hidden=true; showView("listen"); });
$("tab-study").addEventListener("click", ()=>showView("study"));
$("btn-back-study").addEventListener("click", ()=>{ studyPlay=false; $("study-return").hidden=true; showView("study"); });
$("btn-next-after").addEventListener("click", ()=>{
  studyPlay=false; $("study-return").hidden=true;
  showStudy(Math.min(S.lines.length-1, studyIdx+1), false);
  showView("study");
});
/* ---------- Stage 2: sentence by sentence ---------- */
function firstOcc(lineId){ return occ.find(o=>o.line===lineId); }
const jumpEl=$("jump");
S.lines.forEach((l,i)=>{
  const b=document.createElement("button");
  b.textContent=l.id; b.title=l.zh;
  b.addEventListener("click", ()=>showStudy(i,false));
  jumpEl.appendChild(b);
});
function charCard(ch){
  const c=S.chars[ch];
  if(!c) return `<div class="char-card"><div class="cz">${esc(ch)}</div><p>Chưa có dữ liệu chiết tự.</p></div>`;
  const trad = c.traditional && c.traditional!==ch ? ` <small>phồn thể ${esc(c.traditional)}</small>` : "";
  return `<div class="char-card">
    <div class="cz">${esc(ch)}${trad}</div>
    <div class="cp">${esc(c.pinyin)} · ${esc(c.hanviet)}</div>
    <div>${esc(c.vi)}</div>
    <dl>
      <dt>Bộ thủ</dt><dd>${esc(c.radical)}</dd>
      <dt>Chiết tự</dt><dd>${esc(c.decomp)}</dd>
      <dt>Cấu tạo</dt><dd>${esc(c.type)}</dd>
      <dt>Cách nhớ</dt><dd>${esc(c.mnemonic)}</dd>
    </dl></div>`;
}
function showChars(text, title){
  const panel=$("char-panel");
  panel.innerHTML=`<h3>Chiết tự — ${esc(title)}</h3><div class="char-grid">${[...text].map(charCard).join("")}</div>`;
  panel.classList.add("show");
  panel.scrollIntoView({block:"nearest", behavior:"smooth"});
}
function showStudy(i, scroll){
  studyIdx=Math.max(0,Math.min(S.lines.length-1,i));
  const l=S.lines[studyIdx];
  $("study-no").textContent=`Câu ${l.id} / ${S.lines.length}` + (learned.has(l.id)?" · đã thuộc ✓":"");
  $("study-zh").innerHTML=[...l.zh].map(ch=>`<span class="ch" data-ch="${esc(ch)}" title="Bấm xem chiết tự">${esc(ch)}</span>`).join("");
  $("study-zh").querySelectorAll(".ch").forEach(el=>
    el.addEventListener("click", ()=>showChars(el.dataset.ch, el.dataset.ch)));
  $("study-py").textContent=l.pinyin;
  $("study-hv").textContent=l.hanviet;
  $("study-vi").textContent=l.vi;
  $("study-literal").textContent=l.literal ? "Dịch sát: "+l.literal : "";
  $("vocab").innerHTML=l.vocab.map((w,wi)=>`
    <button class="word" data-w="${wi}">
      <span class="wz">${esc(w.zh)}</span>
      <div class="wp">${esc(w.pinyin)}</div>
      <div class="wh">${esc(w.hanviet)}</div>
      <span class="wpos">${esc(w.pos)}</span>
      <div class="wv">${esc(w.vi)}</div>
      ${w.note?`<div class="wn">${esc(w.note)}</div>`:""}
    </button>`).join("");
  $("vocab").querySelectorAll(".word").forEach(el=>
    el.addEventListener("click", ()=>{
      const w=l.vocab[+el.dataset.w];
      showChars(w.zh, w.zh+" · "+w.pinyin);
    }));
  $("grammar").innerHTML = l.grammar && l.grammar.length
    ? l.grammar.map(g=>`<div class="grammar">
        <div class="pat">${esc(g.pattern)}</div><h4>${esc(g.title)}</h4>
        <p>${esc(g.explain)}</p>
        ${g.exampleZh?`<p class="ex">Ví dụ: ${esc(g.exampleZh)}<br><span style="color:var(--muted)">${esc(g.exampleVi)}</span></p>`:""}
      </div>`).join("")
    : `<p style="color:var(--muted)">Câu này không có điểm ngữ pháp mới đáng tách riêng — tập trung vào từ vựng và hình ảnh của câu.</p>`;
  $("culture").innerHTML = l.culture
    ? `<div class="culture"><b>Hình ảnh &amp; văn hoá:</b> ${esc(l.culture)}</div>` : "";
  $("char-panel").classList.remove("show");
  $("btn-learned").textContent = learned.has(l.id) ? "✓ Đã thuộc" : "Đã thuộc";
  $("btn-learned").classList.toggle("on", learned.has(l.id));
  [...jumpEl.children].forEach((b,bi)=>{
    b.classList.toggle("cur", bi===studyIdx);
    b.classList.toggle("done", learned.has(S.lines[bi].id));
  });
  $("study-bar").style.width = Math.round(learned.size/S.lines.length*100)+"%";
  $("study-count").textContent = `Đã thuộc ${learned.size}/${S.lines.length} câu`;
  const panel=$("study-panel"); if(panel) panel.scrollTop = 0;
}
function playSentence(){
  const l=S.lines[studyIdx], o=firstOcc(l.id);
  studyPlay = true;
  showView("listen");
  $("study-return-label").textContent = "Câu " + l.id + " · " + l.zh;
  $("study-return").hidden = false;
  stopAt=o.end+0.25;
  pSeek(Math.max(0,o.start-0.15));
  pPlay();
}
$("btn-sentence").addEventListener("click", playSentence);
$("btn-loop").addEventListener("click", ()=>{
  loopSentence=!loopSentence;
  $("btn-loop").classList.toggle("on", loopSentence);
  if(loopSentence) playSentence();
});
$("btn-study-prev").addEventListener("click", ()=>showStudy(studyIdx-1,false));
$("btn-study-next").addEventListener("click", ()=>showStudy(studyIdx+1,false));
$("btn-learned").addEventListener("click", ()=>{
  const id=S.lines[studyIdx].id;
  learned.has(id) ? learned.delete(id) : learned.add(id);
  saveLearned(); showStudy(studyIdx,false);
});
document.addEventListener("keydown", e=>{
  if(e.target.matches("input,textarea")) return;
  if(e.key==="ArrowRight") showStudy(studyIdx+1,false);
  if(e.key==="ArrowLeft") showStudy(studyIdx-1,false);
});
showStudy(0,false);
updateNow();
})();
