(function () {
  "use strict";

  var widget = document.querySelector("[data-wiki-search]");
  if (!widget) return;

  var form = widget.querySelector("form");
  var input = widget.querySelector("input");
  var status = widget.querySelector("[role='status']");
  var results = widget.querySelector("ol");
  var retry = widget.querySelector(".wiki-search__retry");
  var documents;
  var pendingIndex;
  var timer;
  var revision = 0;
  var composing = false;
  var limit = 10;

  // 한글 결합 문자를 정규화하고 영문 대소문자를 구분하지 않습니다.
  function normalize(text) {
    return text.normalize("NFC").toLowerCase();
  }

  function plainText(text) {
    return text.normalize("NFC").replace(/\s+/gu, " ").trim();
  }

  function clearResults() {
    results.replaceChildren();
    results.hidden = true;
    retry.hidden = true;
  }

  function loadIndex() {
    if (documents) return Promise.resolve(documents);
    if (pendingIndex) return pendingIndex;

    pendingIndex = fetch(widget.dataset.indexUrl)
      .then(function (response) {
        if (!response.ok) throw new Error("Search index request failed");
        return response.json();
      })
      .then(function (index) {
        if (!Array.isArray(index)) throw new Error("Invalid search index");
        documents = index.reduce(function (valid, item) {
          if (!item || typeof item.title !== "string" ||
              typeof item.content !== "string" || typeof item.url !== "string") {
            return valid;
          }
          var url;
          try {
            url = new URL(item.url, window.location.href);
          } catch (error) {
            return valid;
          }
          if (url.origin !== window.location.origin) return valid;
          var title = plainText(item.title);
          var content = plainText(item.content);
          valid.push({
            title: title,
            content: content,
            url: url.href,
            titleText: normalize(title),
            searchText: normalize(title + " " + content)
          });
          return valid;
        }, []);
        return documents;
      })
      .finally(function () {
        pendingIndex = null;
      });

    return pendingIndex;
  }

  // 제목이 일치하는 문서를 우선하며, 여러 검색어를 모두 포함해야 합니다.
  function score(document, query, terms) {
    if (!terms.every(function (term) {
      return document.searchText.indexOf(term) !== -1;
    })) return 0;

    var value = 1;
    if (document.titleText === query) value += 100;
    if (document.titleText.indexOf(query) !== -1) value += 20;
    terms.forEach(function (term) {
      if (document.titleText.indexOf(term) !== -1) value += 5;
    });
    return value;
  }

  function snippet(content, terms) {
    var text = normalize(content);
    var positions = terms.map(function (term) { return text.indexOf(term); })
      .filter(function (position) { return position !== -1; });
    var first = positions.length ? Math.min.apply(null, positions) : 0;
    var start = Math.max(0, first - 35);
    var end = Math.min(content.length, start + 130);
    return (start ? "…" : "") + content.slice(start, end) +
      (end < content.length ? "…" : "");
  }

  // 검색어와 문서 내용을 HTML로 삽입하지 않고 텍스트로 강조합니다.
  function highlight(target, text, terms) {
    var escaped = terms.slice().sort(function (a, b) { return b.length - a.length; })
      .map(function (term) { return term.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); });
    var pattern = new RegExp(escaped.join("|"), "giu");
    var cursor = 0;
    var match;
    while ((match = pattern.exec(text)) !== null) {
      target.append(document.createTextNode(text.slice(cursor, match.index)));
      var mark = document.createElement("mark");
      mark.textContent = match[0];
      target.append(mark);
      cursor = match.index + match[0].length;
    }
    target.append(document.createTextNode(text.slice(cursor)));
  }

  function render(matches, terms) {
    var fragment = document.createDocumentFragment();
    matches.slice(0, limit).forEach(function (match) {
      var entry = match.document;
      var item = document.createElement("li");
      item.className = "wiki-search__result";
      var link = document.createElement("a");
      link.className = "wiki-search__link";
      link.href = entry.url;
      highlight(link, entry.title, terms);
      item.append(link);
      if (entry.content) {
        var description = document.createElement("p");
        description.className = "wiki-search__snippet";
        highlight(description, snippet(entry.content, terms), terms);
        item.append(description);
      }
      fragment.append(item);
    });
    results.replaceChildren(fragment);
    results.hidden = matches.length === 0;
    status.textContent = matches.length === 0 ? "검색 결과가 없습니다." :
      matches.length + "개 문서를 찾았습니다." +
      (matches.length > limit ? " 상위 " + limit + "개를 표시합니다." : "");
  }

  async function search(currentRevision) {
    if (currentRevision !== revision) return;
    var query = normalize(input.value.trim());
    clearResults();
    widget.removeAttribute("aria-busy");
    if (!query) {
      status.textContent = "제목과 본문을 검색합니다.";
      return;
    }
    var terms = Array.from(new Set(query.split(/\s+/u)));
    status.textContent = "검색 중입니다…";
    widget.setAttribute("aria-busy", "true");
    try {
      var index = await loadIndex();
      if (currentRevision !== revision) return;
      var matches = index.map(function (entry) {
        return { document: entry, score: score(entry, query, terms) };
      }).filter(function (match) {
        return match.score > 0;
      }).sort(function (a, b) {
        return b.score - a.score || a.document.title.localeCompare(b.document.title, "ko");
      });
      render(matches, terms);
    } catch (error) {
      if (currentRevision !== revision) return;
      status.textContent = "검색 문서를 불러오지 못했습니다. 다시 시도해 주세요.";
      retry.hidden = false;
    } finally {
      if (currentRevision === revision) widget.removeAttribute("aria-busy");
    }
  }

  function schedule() {
    revision += 1;
    clearTimeout(timer);
    if (composing) return;
    var currentRevision = revision;
    timer = setTimeout(function () { search(currentRevision); }, 150);
  }

  input.addEventListener("compositionstart", function () { composing = true; });
  input.addEventListener("compositionend", function () {
    composing = false;
    schedule();
  });
  input.addEventListener("input", schedule);
  form.addEventListener("submit", function (event) {
    event.preventDefault();
    if (composing) return;
    clearTimeout(timer);
    revision += 1;
    search(revision);
  });
  form.addEventListener("reset", function (event) {
    event.preventDefault();
    clearTimeout(timer);
    revision += 1;
    input.value = "";
    clearResults();
    widget.removeAttribute("aria-busy");
    status.textContent = "제목과 본문을 검색합니다.";
    input.focus();
  });
  retry.addEventListener("click", function () {
    revision += 1;
    search(revision);
  });
}());
