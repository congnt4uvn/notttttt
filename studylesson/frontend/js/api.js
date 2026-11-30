const Api = {
  request(opts) {
    return $.ajax(Object.assign({ dataType: "json" }, opts));
  },
  getLevels() {
    return this.request({ url: "/api/levels", method: "GET" });
  },
  getLessons(level) {
    return this.request({ url: "/api/lessons", method: "GET", data: level ? { level: level } : {} });
  },
  getLesson(id) {
    return this.request({ url: "/api/lessons/" + encodeURIComponent(id), method: "GET" });
  },
  tts(text, voice) {
    const body = { text: text };
    if (voice) body.voice = voice;
    return this.request({
      url: "/api/tts",
      method: "POST",
      contentType: "application/json",
      data: JSON.stringify(body),
    });
  },
};

function showSpinner($container) {
  $container.empty().append('<div class="text-center py-5"><div class="spinner-border text-primary" role="status"><span class="visually-hidden">Loading...</span></div></div>');
}

function showLoadError($container, message, onRetry) {
  const $alert = $('<div class="alert alert-danger d-flex align-items-center justify-content-between gap-3" role="alert"></div>');
  $alert.append($("<span></span>").text(message));
  $alert.append($('<button type="button" class="btn btn-sm btn-outline-danger">Retry</button>').on("click", onRetry));
  $container.empty().append($alert);
}

function showToast(message, type) {
  type = type || "danger";
  let $container = $("#toastContainer");
  if (!$container.length) {
    $container = $('<div id="toastContainer" class="toast-container position-fixed top-0 end-0 p-3"></div>').appendTo("body");
  }
  const $toast = $('<div class="toast align-items-center border-0" role="alert"></div>').addClass("text-bg-" + type);
  const $row = $('<div class="d-flex"></div>');
  $row.append($('<div class="toast-body"></div>').text(message));
  $row.append('<button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast" aria-label="Close"></button>');
  $toast.append($row).appendTo($container);
  $toast.on("hidden.bs.toast", function () { $toast.remove(); });
  new bootstrap.Toast($toast[0], { delay: 4000 }).show();
}
