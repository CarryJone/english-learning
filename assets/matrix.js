(() => {
  const section = document.querySelector('#matrix');
  if (!section) return;
  const root = section.querySelector('#mx-practice');
  const ids = section.dataset.patterns.split(',');
  const srs = window.SentenceSrs;
  const config = {filePath: 'vocabulary/patterns.json'};
  const ratings = {remembered:'自己說出來', hinted:'需要提示', forgot:'想不起來'};
  const key = 'pattern_srs_v1';
  let store, timer, busy = false;
  const el = (parent, tag, text = '', cls = '') => {
    const child = document.createElement(tag);
    child.textContent = text;
    child.className = cls;
    parent.append(child);
    return child;
  };
  function button(parent, text, action, cls) {
    const b = el(parent, 'button', text, cls);
    b.type = 'button';
    b.onclick = action;
    return b;
  }
  function combine(pattern, picks) {
    const parts = pattern.columns.map((col, i) => col[picks[i]]);
    return {
      audio: '../../assets/matrix/' + pattern.id + '/' + picks.join('') + '.mp3',
      en: parts.map(p => p[0]).join(' ') + pattern.end,
      zh: pattern.zh.replace(/\{(\d+)\}/g, (_, i) => parts[i][1])
    };
  }
  let playing = null;
  function stopAudio() {
    if (!playing) return;
    const {audio, control} = playing;
    playing = null;
    audio.pause();
    control.textContent = '聽英文';
  }
  function showAnswer(parent, pair) {
    const box = el(parent, 'div', '', 'mx-answer');
    el(box, 'b', pair.en).lang = 'en';
    el(box, 'span', pair.zh);
    const row = el(box, 'div', '', 'mx-buttons');
    const control = button(row, '聽英文', () => {
      const toggleOff = playing?.control === control;
      stopAudio();
      if (toggleOff) return;
      document.querySelectorAll('audio').forEach(audio => audio.pause());
      window.stopSentencePlayback?.();
      const audio = new Audio(pair.audio);
      playing = {audio, control};
      control.textContent = '停止播放';
      audio.onended = () => {
        if (playing?.audio === audio) stopAudio();
      };
      audio.play().catch(() => {
        if (playing?.audio !== audio) return;
        stopAudio();
        control.textContent = '播放失敗，點此重試';
      });
    });
  }
  function matrix(parent, pattern) {
    const grid = el(parent,'div','','mx-columns');
    const result = el(parent,'div');
    result.setAttribute('aria-live','polite');
    const picks = pattern.columns.map(() => 1);
    function update() {
      stopAudio();
      result.replaceChildren();
      showAnswer(result, combine(pattern,picks));
    }
    pattern.columns.forEach(([label,...choices], i) => {
      const group = el(grid,'div');
      el(group,'small',(i+1)+' · '+label);
      choices.forEach(([en,zh], j) => {
        if (choices.length === 1) {
          el(el(group,'div',en,'mx-fixed'),'small',zh);
          return;
        }
        const b = button(group,en,() => {
          picks[i] = j+1;
          group.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed',x===b));
          update();
        });
        b.lang = 'en';
        el(b,'small',zh).lang = 'zh-TW';
        b.setAttribute('aria-pressed',j===0);
      });
    });
    update();
  }

  // Keep only scheduling fields locally. Never overwrite lesson content on sync.
  function state() {
    return JSON.parse(localStorage.getItem(key) || '{"saved":{},"pending":[]}');
  }
  function save(data) {
    localStorage.setItem(key,JSON.stringify(data));
  }
  function replay(target, pending) {
    for (const entry of pending) {
      const item = target.items.find(p => p.id === entry.id);
      if (!item) throw new Error('找不到句型 '+entry.id);
      if (item.lastReviewedDate >= entry.date || item.nextReview > entry.date) continue;
      srs.applySentenceResults(target,[entry],{today:entry.date});
    }
  }
  function progress() {
    const data = state();
    const copy = structuredClone(store);
    for (const item of copy.items) {
      const cached = data.saved[item.id];
      if (cached && (!item.lastReviewedDate || cached.lastReviewedDate > item.lastReviewedDate)) {
        Object.assign(item,cached);
      }
    }
    replay(copy,data.pending);
    return copy.items;
  }
  async function sync() {
    if (busy) return;
    busy = true;
    try {
      const token = srs.getOrPromptToken({promptMessage:'請輸入與句子複習共用的 GitHub Token，取消可保留本機紀錄。'});
      render('同步中…');
      const remote = await srs.readRemoteSentenceStore(token,config);
      const batch = state().pending;
      const before = JSON.stringify(remote.store);
      replay(remote.store,batch);
      if (JSON.stringify(remote.store) !== before) {
        await srs.writeRemoteSentenceStore(token,remote.store,remote.sha,'Pattern SRS update '+srs.localYmd(),config);
      }
      const data = state();
      data.pending = data.pending.filter(x => !batch.some(y => x.date===y.date && x.id===y.id));
      for (const {id,lastReviewedDate,reviewCount,nextReview,lastRating} of remote.store.items) {
        if (lastReviewedDate) data.saved[id] = {lastReviewedDate,reviewCount,nextReview,lastRating};
      }
      save(data);
      store = remote.store;
      busy = false;
      render('已同步 GitHub。');
    } catch (e) {
      busy = false;
      render('未同步，已保留本機紀錄。'+e.message.replace('sentences.json','patterns.json'));
    }
  }
  function challenge(item,day) {
    stopAudio();
    const pair = combine(item,item.columns.map(c => 1+Math.floor(Math.random()*(c.length-1))));
    root.replaceChildren();
    const heading = el(root,'h3','看中文說英文');
    heading.tabIndex = -1;
    heading.focus();
    section.scrollIntoView();
    el(root,'p',pair.zh,'mx-answer');
    let seconds = 5;
    const clock = el(root,'p','剩 5 秒');
    clock.setAttribute('role','status');
    const answer = el(root,'div');
    button(root,'返回練習',() => render());
    timer = setInterval(() => {
      if (--seconds) {
        clock.textContent = '剩 '+seconds+' 秒';
        return;
      }
      clearInterval(timer);
      clock.textContent = '參考說法';
      showAnswer(answer,pair);
      if (item.nextReview > day || item.lastReviewedDate === day) {
        el(answer,'p','額外練習，不改變下次複習日。');
        return;
      }
      const group = el(answer,'div','','mx-buttons');
      Object.entries(ratings).forEach(([rating,text]) => button(group,text,() => {
        if (day!==srs.localYmd()) return render('日期已變更，請重新練習。');
        try {
          const data = state();
          if (!data.pending.some(x => x.id===item.id && x.date===day)) {
            data.pending.push({id:item.id,rating,date:day});
            save(data);
          }
          render('已儲存到本機。');
        } catch {
          el(answer,'p','無法寫入本機儲存空間，請確認瀏覽器設定。');
        }
      }));
    },1000);
  }
  function render(message='') {
    clearInterval(timer);
    const returning = !!root.querySelector('h3[tabindex]');
    root.replaceChildren();
    const today = srs.localYmd();
    const items = progress().filter(x => x.firstSeen<=today || ids.includes(x.id));
    const due = items.filter(x => x.nextReview<=today).sort((a,b)=>a.nextReview.localeCompare(b.nextReview));
    const completed = items.filter(x=>x.lastReviewedDate===today).length;
    const count = state().pending.length;
    const status = el(root,'div','','mx-status');
    status.setAttribute('role','status');
    el(status,'p','已練 '+items.filter(x=>x.lastRating).length+' / '+items.length+' 個句型 · 今天完成 '+completed+' · 待練 '+due.length);
    el(status,'p',message || (count?'自評已存在這台裝置，請同步以跨裝置複習。':'每個到期句型每天只記第一次自評。'));
    if (returning) {
      status.tabIndex = -1;
      status.focus();
      section.scrollIntoView();
    }
    const actions = el(root,'div','','mx-buttons');
    if (due.length) button(actions,'開始到期複習',()=>challenge(due[0],today),'mx-primary').disabled=busy;
    button(actions,count?'同步句型進度（'+count+'）':'從 GitHub 更新進度',sync).disabled=busy;
    const details = el(root,'details');
    el(details,'summary','所有句型與下次複習日');
    el(details,'p','自己說出來升一級，依序隔 1、3、7、14、30、60、90 天複習。需要提示維持等級，想不起來回到第 0 級，兩者明天再練。','mx-status');
    for (const item of items) {
      el(details,'strong',item.title);
      el(details,'p',combine(item,item.columns.map(()=>1)).en);
      el(details,'p',(ratings[item.lastRating]||'未練習')+' · 第 '+Math.min(7,item.reviewCount)+' 級 · 下次 '+item.nextReview,'mx-status');
    }
    ids.forEach((id,i) => {
      const item = items.find(x=>x.id===id);
      el(root,'h3','0'+(i+1)+'　'+item.title);
      matrix(root,item);
      const row = el(root,'div','','mx-buttons');
      button(row,item.nextReview<=today?'挑戰 5 秒口說':'再練一次',()=>challenge(item,today),'mx-primary').disabled=busy;
      el(root,'p','第 '+Math.min(7,item.reviewCount)+' 級 · '+(item.nextReview<=today?'待練':'下次 '+item.nextReview),'mx-status');
    });
  }
  async function start() {
    try {
      const response = await fetch('../../'+config.filePath,{cache:'no-store'});
      if (!response.ok) throw new Error(String(response.status));
      store = await response.json();
      render();
    } catch {
      root.textContent = '句型載入失敗，請確認網路和瀏覽器本機儲存設定。';
      button(root,'重新載入',start);
    }
  }
  document.addEventListener('play', stopAudio, true);
  document.addEventListener('click', event => {
    if (event.target.closest('.sent-btn, #core-drill button')) stopAudio();
  }, true);
  window.addEventListener('pagehide', stopAudio);
  start();
})();
