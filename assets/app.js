const ICON_PLAY='<svg viewBox="0 0 24 24" fill="currentColor" style="transform:translateX(-8.3%)"><path d="M8 5.2v13.6c0 .9 1 1.5 1.8 1L20 13a1.15 1.15 0 0 0 0-2L9.8 4.2C9 3.7 8 4.3 8 5.2Z"/></svg>';
const ICON_PAUSE='<svg viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="5" width="4.4" height="14" rx="1.6"/><rect x="13.6" y="5" width="4.4" height="14" rx="1.6"/></svg>';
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
  $("btn-play").innerHTML = playing ? ICON_PAUSE : ICON_PLAY;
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
const PY_OVERRIDE = {
 "ai-jiangshan-geng-ai-meiren":{1:{"不":"bú"},8:{"一":"yí"},14:{"个":"ge","宁":"nìng"},17:{"个":"ge"},
  18:{"不":"bú"},19:{"边":"bian","哪":"na"},20:{"边":"bian"},21:{"个":"ge"},22:{"不":"bú"}},
 "wushinian-yihou":{3:{"不":"bú","一":"yí","个":"ge"},4:{"一":"yì"},11:{"地":"de"},
  12:{"聊":["liáo","liao"],"子":"zi","候":"hou"},13:{"还":"hái","头":["tóu","tou"]},
  15:{"个":"ge","不":"bú","长":"cháng"}},
 "wo-yuan-tian-yuan-di-bu-yuan-ni":{2:{"一":"yì"},5:{"过":"guo"},8:{"一":"yì"},9:{"个":"ge"}}};
function charPinyin(line, ch, idx){
  const o = (PY_OVERRIDE[S.slug]||{})[line.id];
  if(o && o[ch]){
    if(Array.isArray(o[ch])){
      const nth = [...line.zh].slice(0, idx).filter(c => c === ch).length;
      return o[ch][Math.min(nth, o[ch].length - 1)];
    }
    return o[ch];
  }
  const c = S.chars[ch];
  return c ? c.pinyin.split(" ")[0].split("(")[0] : "";
}
function karaokeHTML(line){
  return [...line.zh].map((ch, i) =>
    `<span class="kch"><span class="kpy">${esc(charPinyin(line,ch,i))}</span>${esc(ch)}</span>`).join("");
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
      $("now-py").textContent = "";
      $("now-hv").textContent = l.hanviet;
      $("now-vi").textContent = l.vi;
    }else{
      $("now-zh").textContent = "♪";
      $("now-py").textContent = t < occ[0].start ? "Dạo đầu — chuẩn bị nghe câu đầu tiên" : "Đoạn nhạc dạo";
      $("now-hv").textContent = "";
      $("now-vi").textContent = "";
    }
  }
  if(stopAt !== null && t >= stopAt){
    if(loopSentence && studyPlay){
      const l = S.lines[studyIdx];
      pSeek(Math.max(0, firstOcc(l.id).start - 0.45));
    }else{
      pPause(); stopAt = null;
      if(studyPlay){
        studyPlay = false;
        if(studyIdx < S.lines.length - 1) showStudy(studyIdx + 1);
      }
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
  if(e.target.closest("button, input, .sections, .mode-tabs, .study-actions, .jump, .study-return")) return;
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
  $("btn-speed").textContent=speeds[speedIdx]+"×";
});
$("btn-sub").addEventListener("click", e=>{ e.stopPropagation(); $("sub-menu").hidden = !$("sub-menu").hidden; });
document.addEventListener("click", e=>{ if(!e.target.closest(".sub-menu-wrap")) $("sub-menu").hidden = true; });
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
  document.querySelector(".stage-controls").style.display = name === "study" ? "none" : "";
  if(name === "study"){ pPause(); startLesson(); } else stopLesson();
}
$("tab-listen").addEventListener("click", ()=>{ studyPlay=false; $("study-return").hidden=true; showView("listen"); });
$("tab-study").addEventListener("click", ()=>showView("study"));
$("btn-back-study").addEventListener("click", ()=>{ studyPlay=false; $("study-return").hidden=true; showView("study"); });
$("btn-next-after").addEventListener("click", ()=>{
  studyPlay=false; $("study-return").hidden=true;
  showStudy(Math.min(S.lines.length-1, studyIdx+1));
  showView("study");
});
/* ---------- Stage 2: sentence by sentence ---------- */
function firstOcc(lineId){ return occ.find(o=>o.line===lineId); }
const jumpEl=$("jump");
$("btn-jump").addEventListener("click", e=>{ e.stopPropagation(); jumpEl.hidden=!jumpEl.hidden; });
document.addEventListener("click", e=>{ if(!e.target.closest(".study-actions")) jumpEl.hidden=true; });
S.lines.forEach((l,i)=>{
  const b=document.createElement("button");
  b.textContent=l.id; b.title=l.zh;
  b.addEventListener("click", ()=>{ jumpEl.hidden=true; showStudy(i); });
  jumpEl.appendChild(b);
});
/* ---------- Bài học như video: cảnh tự chạy ----------
   Mỗi câu là một chuỗi cảnh: giới thiệu câu -> từng từ -> ngữ pháp ->
   văn hoá -> nghe lại câu hát. Người học chỉ xem/nghe, không vuốt màn hình.
   Lời thuyết minh (narration) của từng cảnh đã soạn sẵn: sau này gắn file
   voice ElevenLabs vào scene.voice là cảnh tự chạy theo độ dài file voice,
   hiện tại cảnh chạy theo thời gian ước tính từ độ dài lời thuyết minh. */
let scenes = [], sceneIdx = 0, lessonPlaying = false, sceneElapsed = 0, sceneTimer = null;
function buildScenes(l){
  const list = [];
  list.push({kind:"Câu hát", narration:
    `Câu ${l.id}. ${l.zh}, đọc là ${l.pinyin}. Nghĩa là: ${l.vi}. Bây giờ mình học từng từ trong câu nhé.`,
    html:`<div class="s-zh ruby">${karaokeHTML(l)}</div>
      <div class="s-hv">Hán Việt: ${esc(l.hanviet)}</div>
      <div class="s-vi">${esc(l.vi)}</div>
      ${l.literal?`<div class="s-note">Dịch sát: ${esc(l.literal)}</div>`:""}`});
  l.vocab.forEach((w,wi)=>{
    const chars=[...w.zh].map(ch=>{
      const c=S.chars[ch]; if(!c) return "";
      return `<div class="s-char"><b>${esc(ch)}</b><span>${esc(c.pinyin)} · ${esc(c.hanviet)} · bộ ${esc(c.radical)}</span><span>Chiết tự: ${esc(c.decomp)}</span><span>Cách nhớ: ${esc(c.mnemonic)}</span></div>`;
    }).join("");
    list.push({kind:`Từ ${wi+1}/${l.vocab.length}`, narration:
      `${w.zh}, đọc là ${w.pinyin}, Hán Việt là ${w.hanviet}. Đây là ${w.pos}, nghĩa là ${w.vi}. ${w.note||""}`,
      html:`<div class="s-sentence">${esc(l.zh).replace(esc(w.zh), `<span class="hl">${esc(w.zh)}</span>`)}</div>
        <div class="s-zh ruby">${[...w.zh].map((ch,ci)=>`<span class="kch"><span class="kpy">${esc(charPinyin(l,ch,l.zh.indexOf(w.zh)+ci))}</span>${esc(ch)}</span>`).join("")}</div>
        <div class="s-py">Hán Việt: ${esc(w.hanviet)}</div>
        <div><span class="s-pos">${esc(w.pos)}</span></div>
        <div class="s-vi">${esc(w.vi)}</div>
        ${w.note?`<div class="s-note">${esc(w.note)}</div>`:""}
        <div class="s-chars">${chars}</div>`});
  });
  (l.grammar||[]).forEach(g=>{
    list.push({kind:"Ngữ pháp", narration:
      `Ngữ pháp. ${g.title}. Mẫu câu: ${g.pattern}. ${g.explain} ${g.exampleZh?`Ví dụ: ${g.exampleZh}, nghĩa là ${g.exampleVi}.`:""}`,
      html:`<div class="s-pattern">${esc(g.pattern)}</div>
        <div class="s-vi">${esc(g.title)}</div>
        <div class="s-note">${esc(g.explain)}</div>
        ${g.exampleZh?`<div class="s-example">${esc(g.exampleZh)}</div><div class="s-note">${esc(g.exampleVi)}</div>`:""}`});
  });
  if(l.culture) list.push({kind:"Văn hoá", narration:`Hình ảnh và văn hoá. ${l.culture}`,
    html:`<div class="s-zh ruby" style="font-size:clamp(30px,4.6vw,46px)">${karaokeHTML(l)}</div>
      <div class="s-note" style="font-size:18px">${esc(l.culture)}</div>`});
  list.push({kind:"Nghe lại câu", narration:
    `Đã học xong các từ của câu ${l.id}. Bây giờ nghe lại câu hát nhé.`,
    html:`<div class="s-zh ruby">${karaokeHTML(l)}</div>
      <div class="s-vi">${esc(l.vi)}</div>
      <div class="s-note">Chuẩn bị nghe lại câu hát…</div>`, final:true});
  list.forEach((sc,si)=>{
    sc.duration = Math.max(4.5, Math.min(13, sc.narration.length/15));
    const vf = `cau-${String(l.id).padStart(2,"0")}-canh-${String(si+1).padStart(2,"0")}.mp3`;
    sc.voice = (S.voiceFiles||[]).includes(vf) ? "voice/"+vf+"?v=20261219c" : null;
  });
  return list;
}
function renderScene(){
  const sc=scenes[sceneIdx]; if(!sc) return;
  $("scene-kind").textContent = sc.kind;
  const body=$("scene-body");
  body.innerHTML=sc.html;
  body.style.animation="none"; void body.offsetWidth; body.style.animation="";
  $("narration").textContent=sc.narration;
  const va=$("voice-audio");
  va.pause(); va.removeAttribute("src"); va.load();
  if(sc.voice && lessonPlaying){ va.src=sc.voice; va.play().catch(()=>{}); }
  const prog=$("scene-progress");
  prog.innerHTML=scenes.map((_,i)=>`<i class="${i<sceneIdx?"done":""}" data-scene="${i}" title="Cảnh ${i+1}"><b></b></i>`).join("");
  sceneElapsed=0;
}
function lessonTick(){
  if(!lessonPlaying || $("view-study").hidden) return;
  const sc=scenes[sceneIdx]; if(!sc) return;
  const va=$("voice-audio");
  if(sc.voice && va.duration){
    sceneElapsed = va.currentTime;
    sc.duration = va.duration;
    if(va.ended) sceneElapsed = sc.duration;
  } else sceneElapsed += 0.1;
  const bar=$("scene-progress").children[sceneIdx];
  if(bar) bar.firstChild.style.width=Math.min(100, sceneElapsed/sc.duration*100)+"%";
  if(sceneElapsed >= sc.duration){
    if(sc.final){ stopLesson(); playSentence(); }
    else { sceneIdx++; renderScene(); }
  }
}
function startLesson(){
  lessonPlaying=true;
  const sc=scenes[sceneIdx], va=$("voice-audio");
  if(sc && sc.voice && $("view-study").hidden===false){
    if(!va.src) va.src=sc.voice;
    va.play().catch(()=>{});
  }
  $("btn-lesson-play").innerHTML=ICON_PAUSE;
  if(!sceneTimer) sceneTimer=setInterval(lessonTick,100);
}
function stopLesson(){
  lessonPlaying=false;
  $("voice-audio").pause();
  $("btn-lesson-play").innerHTML=ICON_PLAY;
}
function showStudy(i, keepScene){
  studyPlay = false; stopAt = null; pPause();
  studyIdx=Math.max(0,Math.min(S.lines.length-1,i));
  const l=S.lines[studyIdx];
  $("study-no").textContent=`Câu ${l.id} / ${S.lines.length}` + (learned.has(l.id)?" · đã thuộc ✓":"");
  $("study-count").textContent=`Đã thuộc ${learned.size}/${S.lines.length} câu`;
  $("btn-learned").textContent = "✓";
  $("btn-learned").classList.toggle("on", learned.has(l.id));
  [...jumpEl.children].forEach((b,bi)=>{
    b.classList.toggle("cur", bi===studyIdx);
    b.classList.toggle("done", learned.has(S.lines[bi].id));
  });
  if(!keepScene){
    scenes=buildScenes(l); sceneIdx=0; renderScene();
    if(!$("view-study").hidden) startLesson();
  }
}
$("btn-lesson-play").addEventListener("click", ()=> lessonPlaying ? stopLesson() : startLesson());
$("btn-scene-next").addEventListener("click", ()=>{
  if(sceneIdx < scenes.length-1){ sceneIdx++; renderScene(); }
  else { stopLesson(); playSentence(); }
});
$("btn-scene-prev").addEventListener("click", ()=>{
  if(sceneIdx>0){ sceneIdx--; renderScene(); }
});
function playSentence(){
  const l=S.lines[studyIdx], o=firstOcc(l.id);
  stopLesson();
  sceneIdx = scenes.length - 1; renderScene();
  $("narration").textContent = "♪ Đang nghe lại câu hát…";
  studyPlay = true;
  stopAt = o.end - 0.05;
  pSeek(Math.max(0, o.start - 0.45));
  pPlay();
}
$("btn-sentence").addEventListener("click", playSentence);
$("btn-learned").addEventListener("click", ()=>{
  const id=S.lines[studyIdx].id;
  learned.has(id) ? learned.delete(id) : learned.add(id);
  saveLearned(); showStudy(studyIdx,true);
});
document.addEventListener("keydown", e=>{
  if(e.target.matches("input,textarea")) return;
  if($("view-study").hidden) return;
  if(e.key==="ArrowRight") $("btn-scene-next").click();
  if(e.key==="ArrowLeft") $("btn-scene-prev").click();
});
$("scene-progress").addEventListener("click", e=>{
  const seg=e.target.closest("i[data-scene]"); if(!seg) return;
  sceneIdx=+seg.dataset.scene; lessonPlaying=true;
  $("btn-lesson-play").innerHTML=ICON_PAUSE;
  renderScene();
  if(!sceneTimer) sceneTimer=setInterval(lessonTick,100);
});
showStudy(0);
updateNow();
})();
