const API_BASE = "http://127.0.0.1:8000/api";

const articlesList = document.querySelector("#articlesList");
const tagSelect = document.querySelector("#tagSelect");
const searchInput = document.querySelector("#searchInput");
const orderingSelect = document.querySelector("#orderingSelect");
const counter = document.querySelector("#counter");
const formMessage = document.querySelector("#formMessage");

async function apiRequest(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });

  if (!response.ok) {
    const errorText = await response.text();
    throw new Error(errorText || `Ошибка запроса: ${response.status}`);
  }

  if (response.status === 204) {
    return null;
  }

  return response.json();
}

function buildQuery() {
  const params = new URLSearchParams();
  if (searchInput.value.trim()) {
    params.set("search", searchInput.value.trim());
  }
  if (tagSelect.value) {
    params.set("tag", tagSelect.value);
  }
  if (orderingSelect.value) {
    params.set("ordering", orderingSelect.value);
  }
  const query = params.toString();
  return query ? `?${query}` : "";
}

function renderTags(tags) {
  tagSelect.innerHTML = '<option value="">Все теги</option>';
  tags.forEach((tag) => {
    const option = document.createElement("option");
    option.value = tag.slug;
    option.textContent = tag.name;
    tagSelect.append(option);
  });
}

function renderArticles(data) {
  const articles = data.results || data;
  counter.textContent = `Найдено: ${data.count ?? articles.length}`;
  articlesList.innerHTML = "";

  if (articles.length === 0) {
    articlesList.innerHTML = '<p class="meta">Статьи не найдены.</p>';
    return;
  }

  articles.forEach((article) => {
    const card = document.createElement("article");
    card.className = "card";

    const tagsHtml = article.tags
      .map((tag) => `<span class="tag">${tag.name}</span>`)
      .join("");

    card.innerHTML = `
      <h3>${article.title}</h3>
      <p class="meta">Автор: ${article.author_name} · ${new Date(article.created_at).toLocaleDateString("ru-RU")}</p>
      <p>${article.summary || article.content.slice(0, 130) + "..."}</p>
      <div class="tags">${tagsHtml || '<span class="tag">без тегов</span>'}</div>
      <details>
        <summary>Читать текст</summary>
        <p>${article.content}</p>
      </details>
      <div class="card-actions">
        <button class="secondary" data-edit="${article.id}">Сделать черновиком</button>
        <button class="danger" data-delete="${article.id}">Удалить</button>
      </div>
    `;

    articlesList.append(card);
  });
}

async function loadTags() {
  const data = await apiRequest("/tags/");
  renderTags(data.results || data);
}

async function loadArticles() {
  const data = await apiRequest(`/articles/${buildQuery()}`);
  renderArticles(data);
}

async function createArticle(event) {
  event.preventDefault();
  formMessage.textContent = "Сохраняю статью...";

  const tagNames = document
    .querySelector("#tagsInput")
    .value.split(",")
    .map((tag) => tag.trim())
    .filter(Boolean);

  const payload = {
    title: document.querySelector("#titleInput").value,
    summary: document.querySelector("#summaryInput").value,
    content: document.querySelector("#contentInput").value,
    author_name: document.querySelector("#authorInput").value || "Студент",
    tag_names: tagNames,
  };

  try {
    await apiRequest("/articles/", {
      method: "POST",
      body: JSON.stringify(payload),
    });
    event.target.reset();
    document.querySelector("#authorInput").value = "Студент";
    formMessage.textContent = "Статья сохранена. Данные попали в backend и базу данных.";
    await loadTags();
    await loadArticles();
  } catch (error) {
    formMessage.textContent = "Ошибка: " + error.message;
  }
}

async function handleArticleAction(event) {
  const deleteId = event.target.dataset.delete;
  const editId = event.target.dataset.edit;

  if (deleteId) {
    await apiRequest(`/articles/${deleteId}/`, { method: "DELETE" });
    await loadArticles();
  }

  if (editId) {
    await apiRequest(`/articles/${editId}/`, {
      method: "PATCH",
      body: JSON.stringify({ status: "draft" }),
    });
    await loadArticles();
  }
}

async function init() {
  try {
    await loadTags();
    await loadArticles();
  } catch (error) {
    articlesList.innerHTML = `<p class="meta">Не удалось подключиться к backend. Проверьте, что Django запущен на http://127.0.0.1:8000</p>`;
  }
}

document.querySelector("#applyFilters").addEventListener("click", loadArticles);
document.querySelector("#articleForm").addEventListener("submit", createArticle);
articlesList.addEventListener("click", handleArticleAction);

init();
