const nav = document.getElementById("nav");
const flashline = document.getElementById("flashline");

window.addEventListener("scroll", () => {
  nav.classList.toggle("scrolled", window.scrollY > 80);
});

setInterval(() => {
  flashline.classList.add("hit");
  setTimeout(() => flashline.classList.remove("hit"), 160);
}, 3000);

const observer = new IntersectionObserver(
  (entries) => entries.forEach((entry) => entry.isIntersecting && entry.target.classList.add("show")),
  { threshold: 0.15 }
);
document.querySelectorAll(".reveal").forEach((el) => observer.observe(el));

let activePack = "pain";
const reactions = ["OW!", "STOP!", "WHY?!", "NOT OK!", "HELP!", "PAIN!", "RUDE!"];
const rageLevels = ["😐", "😤", "😠", "🤬", "💀"];
let slapCount = Number(localStorage.getItem("slappc_count") || 0);

const countEl = document.getElementById("count");
const rageEl = document.getElementById("rage");
const reactionEl = document.getElementById("reaction");

function renderCounter() {
  countEl.textContent = String(slapCount);
  rageEl.textContent = rageLevels[Math.min(4, Math.floor(slapCount / 5))];
  localStorage.setItem("slappc_count", String(slapCount));
}
renderCounter();

function flashShake() {
  document.body.classList.add("flash", "shake");
  setTimeout(() => document.body.classList.remove("flash", "shake"), 120);
}

function playScream(type, intensity) {
  const AudioCtx = window.AudioContext || window.webkitAudioContext;
  const ctx = new AudioCtx();
  const now = ctx.currentTime;
  const output = ctx.createGain();
  output.gain.value = Math.max(0.05, Math.min(1, intensity));
  output.connect(ctx.destination);

  if (type === "pain") {
    const osc = ctx.createOscillator();
    const dist = ctx.createWaveShaper();
    const gain = ctx.createGain();
    osc.type = "sawtooth";
    osc.frequency.setValueAtTime(200, now);
    osc.frequency.linearRampToValueAtTime(800, now + 0.6);
    dist.curve = new Float32Array(256).map((_, i) => Math.tanh((i - 128) / 18) * 32767);
    gain.gain.setValueAtTime(0.55, now);
    gain.gain.exponentialRampToValueAtTime(0.01, now + 0.6);
    osc.connect(dist);
    dist.connect(gain);
    gain.connect(output);
    osc.start();
    osc.stop(now + 0.61);
  }

  if (type === "rage") {
    const oscA = ctx.createOscillator();
    const oscB = ctx.createOscillator();
    const dist = ctx.createWaveShaper();
    const gain = ctx.createGain();
    oscA.type = "sawtooth";
    oscB.type = "square";
    oscA.frequency.value = 80;
    oscB.frequency.value = 160;
    dist.curve = new Float32Array(512).map((_, i) => Math.tanh((i - 256) / 12) * 32767);
    gain.gain.setValueAtTime(0.9, now);
    gain.gain.exponentialRampToValueAtTime(0.01, now + 0.8);
    oscA.connect(dist);
    oscB.connect(dist);
    dist.connect(gain);
    gain.connect(output);
    oscA.start();
    oscB.start();
    oscA.stop(now + 0.81);
    oscB.stop(now + 0.81);
  }

  if (type === "goat") {
    const osc = ctx.createOscillator();
    const lfo = ctx.createOscillator();
    const lfoGain = ctx.createGain();
    const gain = ctx.createGain();
    osc.type = "sine";
    osc.frequency.value = 400;
    lfo.frequency.value = 18;
    lfoGain.gain.value = 80;
    lfo.connect(lfoGain);
    lfoGain.connect(osc.frequency);
    gain.gain.setValueAtTime(0.8, now);
    gain.gain.exponentialRampToValueAtTime(0.01, now + 0.5);
    osc.connect(gain);
    gain.connect(output);
    osc.start();
    lfo.start();
    osc.stop(now + 0.51);
    lfo.stop(now + 0.51);
  }

  if (type === "dramatic") {
    const osc = ctx.createOscillator();
    const delay = ctx.createDelay();
    const feedback = ctx.createGain();
    const gain = ctx.createGain();
    osc.type = "triangle";
    osc.frequency.setValueAtTime(100, now);
    osc.frequency.linearRampToValueAtTime(600, now + 1.2);
    delay.delayTime.value = 0.22;
    feedback.gain.value = 0.4;
    delay.connect(feedback);
    feedback.connect(delay);
    gain.gain.setValueAtTime(0.7, now);
    gain.gain.exponentialRampToValueAtTime(0.01, now + 1.2);
    osc.connect(gain);
    gain.connect(output);
    gain.connect(delay);
    delay.connect(output);
    osc.start();
    osc.stop(now + 1.21);
  }

  setTimeout(() => ctx.close(), 1500);
}

function trigger(intensity = 0.9) {
  slapCount += 1;
  renderCounter();
  reactionEl.textContent = reactions[Math.floor(Math.random() * reactions.length)];
  setTimeout(() => {
    reactionEl.textContent = "";
  }, 550);
  flashShake();
  playScream(activePack, intensity);
}

document.getElementById("slapBtn").addEventListener("click", () => trigger(1));

document.querySelectorAll(".chip").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".chip").forEach((chip) => chip.classList.remove("active"));
    btn.classList.add("active");
    activePack = btn.dataset.pack;
    playScream(activePack, 0.75);
  });
});

let micStream;
let micCtx;
let analyser;
let dataArray;
let micRaf;
const micToggle = document.getElementById("micToggle");
const micLevel = document.getElementById("micLevel");

async function startMic() {
  micStream = await navigator.mediaDevices.getUserMedia({ audio: true });
  const AudioCtx = window.AudioContext || window.webkitAudioContext;
  micCtx = new AudioCtx();
  const source = micCtx.createMediaStreamSource(micStream);
  analyser = micCtx.createAnalyser();
  analyser.fftSize = 512;
  dataArray = new Uint8Array(analyser.frequencyBinCount);
  source.connect(analyser);
  let prev = 0;

  const loop = () => {
    analyser.getByteTimeDomainData(dataArray);
    let sum = 0;
    for (let i = 0; i < dataArray.length; i += 1) {
      const v = (dataArray[i] - 128) / 128;
      sum += v * v;
    }
    const rms = Math.sqrt(sum / dataArray.length);
    micLevel.style.width = `${Math.min(100, rms * 300)}%`;
    const spike = rms - prev;
    if (rms > 0.16 && spike > 0.03) {
      trigger(Math.min(1, rms * 3));
    }
    prev = rms;
    micRaf = requestAnimationFrame(loop);
  };

  loop();
}

function stopMic() {
  cancelAnimationFrame(micRaf);
  if (micStream) micStream.getTracks().forEach((track) => track.stop());
  if (micCtx) micCtx.close();
  micLevel.style.width = "0%";
}

micToggle.addEventListener("change", async (event) => {
  if (event.target.checked) {
    try {
      await startMic();
    } catch {
      event.target.checked = false;
      alert("Microphone permission denied.");
    }
  } else {
    stopMic();
  }
});

const tabs = document.querySelectorAll(".tab");
const panels = document.querySelectorAll(".panel");
const tabline = document.getElementById("tabline");

function moveTabline(el) {
  tabline.style.left = `${el.offsetLeft}px`;
  tabline.style.width = `${el.offsetWidth}px`;
}

moveTabline(document.querySelector(".tab.active"));

tabs.forEach((tab) => {
  tab.addEventListener("click", () => {
    tabs.forEach((el) => el.classList.remove("active"));
    tab.classList.add("active");
    panels.forEach((panel) => panel.classList.remove("active"));
    document.getElementById(tab.dataset.tab).classList.add("active");
    moveTabline(tab);
  });
});

document.getElementById("copyBtn").addEventListener("click", async () => {
  const linuxCmd = document.getElementById("linuxCmd").textContent.trim();
  await navigator.clipboard.writeText(linuxCmd);
  const copied = document.getElementById("copied");
  copied.textContent = "Copied";
  setTimeout(() => {
    copied.textContent = "";
  }, 1200);
});
