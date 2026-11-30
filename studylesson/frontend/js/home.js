const LEVEL_NAMES = {
  A1: "Beginner",
  A2: "Elementary",
  B1: "Intermediate",
  B2: "Upper Intermediate",
  C1: "Advanced",
  C2: "Proficiency",
};

function loadLevels() {
  showSpinner($("#status"));
  $.when(Api.getLevels(), Api.getLessons())
    .done(function (levelsRes, lessonsRes) {
      $("#status").empty();
      const levels = levelsRes[0];
      const lessons = lessonsRes[0];
      const $row = $("#levels").empty();

      levels.forEach(function (info) {
        const inLevel = lessons.filter(function (l) { return l.level === info.level; });
        const done = inLevel.filter(function (l) { return Progress.isCompleted(l.id); }).length;
        const percent = inLevel.length ? Math.round((done / inLevel.length) * 100) : 0;

        const $card = $('<a class="card level-card h-100 text-decoration-none shadow-sm"></a>')
          .attr("href", "lessons.html?level=" + encodeURIComponent(info.level));
        const $body = $('<div class="card-body"></div>');
        const $title = $('<h2 class="h4 mb-1"></h2>').text(info.level);
        $body.append($title);
        $body.append($('<p class="text-muted"></p>').text(LEVEL_NAMES[info.level] || ""));
        const $bar = $('<div class="progress" role="progressbar" aria-label="Level progress"></div>')
          .attr("aria-valuenow", percent).attr("aria-valuemin", 0).attr("aria-valuemax", 100);
        $bar.append($('<div class="progress-bar"></div>').css("width", percent + "%"));
        $body.append($bar);
        $body.append($('<small class="text-muted"></small>').text(done + " / " + info.lesson_count + " lessons completed"));
        $row.append($('<div class="col-md-6 col-lg-4"></div>').append($card.append($body)));
      });

      if (!levels.length) $row.append('<p class="text-muted">No lessons available yet.</p>');
    })
    .fail(function () {
      showLoadError($("#status"), "Cannot load levels. Is the server running?", loadLevels);
    });
}

$(loadLevels);
