const state = {
  sessionId: null,
  busy: false,
};

const startButton = document.querySelector("#start-button");
const sendButton = document.querySelector("#send-button");
const actionForm = document.querySelector("#action-form");
const actionInput = document.querySelector("#action-input");
const sceneText = document.querySelector("#scene-text");
const sceneImage = document.querySelector("#scene-image");
const scenePlaceholder = document.querySelector("#scene-placeholder");
const choices = document.querySelector("#choices");
const statusMessage = document.querySelector("#status-message");
const sessionLabel = document.querySelector("#session-label");
const connectionDot = document.querySelector("#connection-dot");

function setBusy(isBusy, message = "") {
  state.busy = isBusy;
  startButton.disabled = isBusy;
  sendButton.disabled = isBusy || !state.sessionId;
  actionInput.disabled = isBusy || !state.sessionId;
  choices.querySelectorAll("button").forEach((button) => {
    button.disabled = isBusy;
  });
  setStatus(message);
}

function setStatus(message, isError = false) {
  statusMessage.textContent = message;
  statusMessage.classList.toggle("is-error", isError);
}

function updateSessionLabel() {
  if (!state.sessionId) {
    sessionLabel.textContent = "Aucune session active";
    connectionDot.classList.remove("is-active");
    return;
  }

  sessionLabel.textContent = `Session ${state.sessionId.slice(0, 8)}`;
  connectionDot.classList.add("is-active");
}

function renderScene(data) {
  state.sessionId = data.session_id;
  updateSessionLabel();

  sceneText.textContent = data.state || "Scene indisponible.";
  renderImage(data.image_url);
  renderChoices(data.choices || []);
  sendButton.disabled = false;
  actionInput.disabled = false;
}

function renderImage(imageUrl) {
  if (!imageUrl) {
    sceneImage.hidden = true;
    scenePlaceholder.hidden = false;
    return;
  }

  sceneImage.src = imageUrl;
  sceneImage.hidden = false;
  scenePlaceholder.hidden = true;
}

function renderChoices(nextChoices) {
  choices.replaceChildren();

  nextChoices.forEach((choice) => {
    const button = document.createElement("button");
    button.className = "choice-button";
    button.type = "button";
    button.textContent = choice;
    button.addEventListener("click", () => play(choice));
    choices.append(button);
  });
}

async function requestJson(url, options) {
  const response = await fetch(url, options);
  const data = await response.json();

  if (!response.ok || data.error) {
    throw new Error(data.error || "Erreur API");
  }

  return data;
}

async function createSession() {
  setBusy(true, "Generation de la premiere scene...");

  try {
    const data = await requestJson("/create_session", { method: "POST" });
    renderScene(data);
    setStatus("Scene prete.");
  } catch (error) {
    setStatus(error.message, true);
  } finally {
    setBusy(false);
  }
}

async function play(userInput) {
  if (!state.sessionId || !userInput.trim()) {
    return;
  }

  const params = new URLSearchParams({
    session_id: state.sessionId,
    user_input: userInput.trim(),
  });

  setBusy(true, "La scene reagit...");

  try {
    const data = await requestJson(`/play?${params.toString()}`, {
      method: "POST",
    });
    renderScene(data);
    actionInput.value = "";
    setStatus("Nouveau fragment recu.");
  } catch (error) {
    setStatus(error.message, true);
  } finally {
    setBusy(false);
  }
}

startButton.addEventListener("click", createSession);

actionForm.addEventListener("submit", (event) => {
  event.preventDefault();
  play(actionInput.value);
});

updateSessionLabel();
