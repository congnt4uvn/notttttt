function loadLessons() {
  const level = (new URLSearchParams(location.search).get("level") || "").toUpperCase();

  showSpinner($("#status"));
  Api.getLessons()
    .done(function (all) {
      $("#status").empty();
      const list = all.filter(function (l) { return l.level === level; });
      const $list = $("#lessonList").empty();
      $("#levelTitle").text(level ? "Level " + level : "Lessons");
      $("#levelCrumb").text(level);

      if (!list.length) {
        $list.append('<p class="text-muted">No lessons found for this level.</p>');
        return;
      }

      list.forEach(function (lesson) {
        const completed = Progress.isCompleted(lesson.id);

        const $item = $('<a class="list-group-item list-group-item-action d-flex align-items-center gap-3"></a>')
          .attr("href", "lesson.html?id=" + encodeURIComponent(lesson.id));

        $item.append($('<span class="badge rounded-pill text-bg-secondary lesson-number"></span>').text(lesson.order));
        const $text = $('<div class="flex-grow-1"></div>');
        $text.append($('<div class="fw-semibold"></div>').text(lesson.title));
        $text.append($('<small class="text-muted"></small>').text(lesson.description));
        $item.append($text);

        if (completed) {
          $item.append($('<span class="badge text-bg-success"></span>').text("Completed " + Progress.getScore(lesson.id) + "%"));
        } else {
          $item.append('<span class="badge text-bg-primary">Start</span>');
        }
        $list.append($item);
      });
    })
    .fail(function () {
      showLoadError($("#status"), "Cannot load lessons. Is the server running?", loadLessons);
    });
}

$(loadLessons);
