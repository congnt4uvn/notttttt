const VOICE_A = "en-US-AriaNeural";
const VOICE_B = "en-US-GuyNeural";

function loadLesson() {
  const id = new URLSearchParams(location.search).get("id");
  if (!id) {
    location.replace("index.html");
    return;
  }

  showSpinner($("#loading"));
  $.when(Api.getLessons(), Api.getLesson(id))
    .done(function (listRes, lessonRes) {
      const all = listRes[0];
      const lesson = lessonRes[0];
      initLesson(lesson, all);
    })
    .fail(function (xhr) {
      if (xhr && xhr.status === 404) {
        location.replace("index.html");
        return;
      }
      showLoadError($("#loading"), "Cannot load lesson. Is the server running?", loadLesson);
    });
}

$(loadLesson);

function initLesson(lesson, all) {
  document.title = lesson.title + " - Study English";
  $("#lessonTitle").text(lesson.title);
  $("#lessonDescription").text(lesson.description);
  $("#levelBadge").text(lesson.level);
  $("#levelCrumb").text(lesson.level).attr("href", "lessons.html?level=" + encodeURIComponent(lesson.level));
  $("#lessonCrumb").text(lesson.title);
  updateStatusBadge(lesson);

  renderVocabulary(lesson.vocabulary);
  renderConversation(lesson.conversation);
  renderSentences(lesson.sentences);
  renderGrammar(lesson.grammar);
  renderPractice(lesson, all);

  $("#loading").addClass("d-none");
  $("#content").removeClass("d-none");
  window.addEventListener("pagehide", function () { AudioPlayer.stop(); });
}

function updateStatusBadge(lesson) {
  const $badge = $("#statusBadge");
  if (Progress.isCompleted(lesson.id)) {
    $badge.removeClass("d-none").text("Completed " + Progress.getScore(lesson.id) + "%");
  } else {
    $badge.addClass("d-none");
  }
}

function emptyNote(text) {
  return $('<p class="text-muted"></p>').text(text);
}

function renderVocabulary(items) {
  const $box = $("#vocabulary").empty();
  if (!items.length) return $box.append(emptyNote("No vocabulary in this lesson."));
  items.forEach(function (item) {
    const $card = $('<div class="card mb-3"><div class="card-body"></div></div>');
    const $body = $card.find(".card-body");
    const $head = $('<div class="d-flex align-items-center gap-2 flex-wrap"></div>');
    $head.append(AudioPlayer.createButton(item.word, VOICE_A));
    $head.append($('<span class="h5 mb-0"></span>').text(item.word));
    if (item.phonetic) $head.append($('<span class="text-muted"></span>').text(item.phonetic));
    if (item.meaning) $head.append($('<span class="badge text-bg-light border ms-auto"></span>').text(item.meaning));
    $body.append($head);
    if (item.example) {
      const $ex = $('<div class="d-flex align-items-center gap-2 mt-2"></div>');
      $ex.append(AudioPlayer.createButton(item.example, VOICE_A));
      $ex.append($('<em></em>').text(item.example));
      $body.append($ex);
    }
    $box.append($card);
  });
}

function renderConversation(lines) {
  const $box = $("#conversation").empty();
  if (!lines.length) return $box.append(emptyNote("No conversation in this lesson."));

  const entries = lines.map(function (line) {
    const isA = line.speaker === "A";
    const voice = isA ? VOICE_A : VOICE_B;
    const $bubble = $('<div class="bubble"></div>').addClass(isA ? "bubble-a" : "bubble-b");
    $bubble.append($('<div class="small fw-semibold"></div>').text(line.speaker));
    $bubble.append($("<div></div>").text(line.text));
    const $btn = AudioPlayer.createButton(line.text, voice, $bubble);
    const $row = $('<div class="d-flex align-items-center gap-2 mb-2"></div>').addClass(isA ? "" : "flex-row-reverse");
    $row.append($bubble, $btn);
    $box.append($row);
    return { text: line.text, voice: voice, $el: $bubble.add($btn) };
  });

  const $playAll = $('<button type="button" class="btn btn-primary btn-sm mb-3"><i class="bi bi-play-fill"></i> Play all</button>');
  $playAll.on("click", function () { AudioPlayer.play(entries); });
  $box.prepend($playAll);
}

function sentenceItem(item) {
  const $li = $('<li class="list-group-item d-flex align-items-center gap-3"></li>');
  $li.append(AudioPlayer.createButton(item.text, VOICE_A));
  const $text = $("<div></div>");
  $text.append($('<div class="fw-semibold"></div>').text(item.text));
  if (item.meaning) $text.append($('<small class="text-muted"></small>').text(item.meaning));
  return $li.append($text);
}

function renderSentences(items) {
  const $box = $("#sentences").empty();
  if (!items.length) return $box.append(emptyNote("No sentences in this lesson."));
  const $list = $('<ul class="list-group"></ul>');
  items.forEach(function (item) { $list.append(sentenceItem(item)); });
  $box.append($list);
}

function renderGrammar(points) {
  const $box = $("#grammar").empty();
  if (!points.length) return $box.append(emptyNote("No grammar in this lesson."));
  points.forEach(function (point) {
    const $card = $('<div class="card mb-3"><div class="card-body"></div></div>');
    const $body = $card.find(".card-body");
    $body.append($('<h3 class="h5 text-primary"></h3>').text(point.title));
    if (point.explanation) $body.append($('<p class="grammar-explanation"></p>').text(point.explanation));
    if (point.examples.length) {
      const $list = $('<ul class="list-group list-group-flush"></ul>');
      point.examples.forEach(function (ex) { $list.append(sentenceItem(ex)); });
      $body.append($list);
    }
    $box.append($card);
  });
}

function renderPractice(lesson, all) {
  const $box = $("#practice").empty();

  if (!lesson.exercises.length) {
    const $btn = $('<button type="button" class="btn btn-success">Mark as completed</button>');
    $btn.on("click", function () {
      Progress.markCompleted(lesson.id, 100);
      updateStatusBadge(lesson);
      $box.empty().append(buildResult(lesson, all, 100, true, null));
    });
    $box.append(emptyNote("This lesson has no exercises."), $btn);
    return;
  }

  const $form = $('<form novalidate></form>');
  lesson.exercises.forEach(function (ex, i) {
    const $q = $('<div class="exercise mb-4"></div>');
    $q.append($('<p class="fw-semibold mb-2"></p>').text((i + 1) + ". " + ex.question));
    if (ex.type === "multiple_choice") {
      ex.options.forEach(function (opt, j) {
        const inputId = "q" + i + "o" + j;
        const $check = $('<div class="form-check"></div>');
        $check.append($('<input class="form-check-input" type="radio">').attr({ name: "q" + i, id: inputId, value: j }));
        $check.append($('<label class="form-check-label"></label>').attr("for", inputId).text(opt));
        $q.append($check);
      });
    } else {
      $q.append($('<input type="text" class="form-control" autocomplete="off" aria-label="Answer">').attr("name", "q" + i));
    }
    $q.append('<div class="feedback small mt-2"></div>');
    $form.append($q);
  });
  $form.append('<button type="submit" class="btn btn-primary">Check answers</button>');
  $form.on("submit", function (e) {
    e.preventDefault();
    gradePractice(lesson, all, $form, $box);
  });
  $box.append($form);
}

function readAnswers(lesson, $form) {
  return lesson.exercises.map(function (ex, i) {
    if (ex.type === "multiple_choice") {
      const v = $form.find('input[name="q' + i + '"]:checked').val();
      return v === undefined ? null : Number(v);
    }
    const v = String($form.find('input[name="q' + i + '"]').val() || "").trim();
    return v === "" ? null : v;
  });
}

function gradePractice(lesson, all, $form, $box) {
  const answers = readAnswers(lesson, $form);
  if (answers.indexOf(null) !== -1) {
    showToast("Please answer all questions.", "warning");
    return;
  }

  let correct = 0;
  lesson.exercises.forEach(function (ex, i) {
    const ok = ex.type === "multiple_choice"
      ? answers[i] === ex.answer
      : String(answers[i]).toLowerCase() === String(ex.answer).toLowerCase();
    if (ok) correct++;
    const $fb = $form.find(".exercise").eq(i).find(".feedback");
    if (ok) {
      $fb.addClass("text-success").text("Correct");
    } else {
      const expected = ex.type === "multiple_choice" ? ex.options[ex.answer] : ex.answer;
      $fb.addClass("text-danger").text("Correct answer: " + expected);
    }
  });

  $form.find("input, button").prop("disabled", true);
  const score = Math.round((correct / lesson.exercises.length) * 100);
  const passed = score >= lesson.pass_score;
  if (passed) {
    Progress.markCompleted(lesson.id, score);
    updateStatusBadge(lesson);
  }
  $box.append(buildResult(lesson, all, score, passed, function () { renderPractice(lesson, all); }));
}

function buildResult(lesson, all, score, passed, onRetry) {
  const $wrap = $('<div class="mt-3"></div>');
  const $alert = $('<div class="alert" role="alert"></div>').addClass(passed ? "alert-success" : "alert-danger");
  $alert.text(passed
    ? "Well done! Score: " + score + "%. Lesson completed."
    : "Score: " + score + "%. You need " + lesson.pass_score + "% to pass. Try again!");
  $wrap.append($alert);

  const $actions = $('<div class="d-flex gap-2 flex-wrap"></div>');
  if (!passed && onRetry) {
    $actions.append($('<button type="button" class="btn btn-primary">Try again</button>').on("click", onRetry));
  }
  if (passed) {
    const next = Progress.nextLesson(lesson.id, all);
    if (next) {
      const label = next.level !== lesson.level ? "Next level: " + next.title : "Next lesson: " + next.title;
      $actions.append($('<a class="btn btn-success"></a>')
        .attr("href", "lesson.html?id=" + encodeURIComponent(next.id)).text(label));
    } else {
      $wrap.append($('<p class="fw-semibold"></p>').text("You finished every available lesson!"));
    }
  }
  $actions.append($('<a class="btn btn-outline-secondary">Back to lessons</a>')
    .attr("href", "lessons.html?level=" + encodeURIComponent(lesson.level)));
  return $wrap.append($actions);
}
