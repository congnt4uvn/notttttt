const Progress = {
  KEY: "progress",

  load() {
    try {
      const data = JSON.parse(localStorage.getItem(this.KEY));
      if (data && typeof data.completed === "object" && data.completed) return data;
    } catch (e) { /* corrupted value: start fresh */ }
    return { completed: {} };
  },

  save(data) {
    localStorage.setItem(this.KEY, JSON.stringify(data));
  },

  isCompleted(id) {
    return Object.prototype.hasOwnProperty.call(this.load().completed, id);
  },

  getScore(id) {
    const entry = this.load().completed[id];
    return entry ? entry.score : null;
  },

  markCompleted(id, score) {
    const data = this.load();
    const previous = data.completed[id];
    data.completed[id] = {
      score: previous ? Math.max(previous.score, score) : score,
      date: new Date().toISOString().slice(0, 10),
    };
    this.save(data);
  },

  nextLesson(id, lessons) {
    const index = lessons.findIndex(function (l) { return l.id === id; });
    return index >= 0 && index + 1 < lessons.length ? lessons[index + 1] : null;
  },
};
