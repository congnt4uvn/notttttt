const AudioPlayer = {
  urlCache: {},
  current: null,
  resolveCurrent: null,
  token: 0,

  fetchUrl(text, voice) {
    const key = (voice || "") + "|" + text;
    if (this.urlCache[key]) return Promise.resolve(this.urlCache[key]);
    const self = this;
    return Promise.resolve(Api.tts(text, voice)).then(function (res) {
      self.urlCache[key] = res.url;
      return res.url;
    });
  },

  playUrl(url) {
    const self = this;
    return new Promise(function (resolve, reject) {
      const audio = new window.Audio(url);
      self.current = audio;
      self.resolveCurrent = resolve;
      audio.onended = function () { resolve(); };
      audio.onerror = function () { reject(new Error("Audio playback failed")); };
      audio.play().catch(reject);
    });
  },

  stop() {
    this.token++;
    if (this.current) {
      this.current.pause();
      this.current = null;
    }
    if (this.resolveCurrent) {
      this.resolveCurrent();
      this.resolveCurrent = null;
    }
  },

  // items: [{ text, voice, $el }] played one after another; $el gets the "playing" class.
  async playSequence(items) {
    this.stop();
    const token = ++this.token;
    for (const item of items) {
      if (token !== this.token) return;
      if (item.$el) item.$el.addClass("playing loading");
      try {
        const url = await this.fetchUrl(item.text, item.voice);
        if (token !== this.token) return;
        if (item.$el) item.$el.removeClass("loading");
        await this.playUrl(url);
      } finally {
        if (item.$el) item.$el.removeClass("playing loading");
      }
    }
  },

  play(items) {
    return this.playSequence(items).catch(function () {
      showToast("Could not play audio. Please try again.");
    });
  },

  createButton(text, voice, $extra) {
    const self = this;
    const $btn = $('<button type="button" class="btn btn-outline-primary btn-sm audio-btn" aria-label="Play audio"><i class="bi bi-volume-up-fill"></i><span class="spinner-border spinner-border-sm" aria-hidden="true"></span></button>');
    const $el = $extra ? $btn.add($extra) : $btn;
    $btn.on("click", function () {
      if ($btn.hasClass("playing")) {
        self.stop();
        return;
      }
      self.play([{ text: text, voice: voice, $el: $el }]);
    });
    return $btn;
  },
};
