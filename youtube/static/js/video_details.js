(function () {
  // Read Django-passed paths from data attributes
  const dataEl = document.getElementById("video-data");

  const hlsSrc = dataEl.dataset.hls;
  const videoPaths = {
    "360": dataEl.dataset["360"],
    "480": dataEl.dataset["480"],
    "720": dataEl.dataset["720"],
  };

  const video         = document.getElementById("video");
  const container     = document.getElementById("video-container");
  const overlay       = document.getElementById("fs-overlay");
  const backBtn       = document.getElementById("back-btn");
  const qualitySelect = document.getElementById("quality");
  const downloadPanel = document.getElementById("download-panel");
  const downloadBtn   = document.getElementById("download-btn");

  // Init HLS
  const hls = new Hls({ enableWorker: true, lowLatencyMode: true });
  hls.loadSource(hlsSrc);
  hls.attachMedia(video);
  hls.autoLevelEnabled = true;

  hls.on(Hls.Events.MANIFEST_PARSED, function () {
    video.play().catch(err => console.warn("Autoplay blocked:", err));
  });

  // Fullscreen on overlay click
  overlay.addEventListener("click", function () {
    overlay.style.display = "none";

    const requestFS =
      container.requestFullscreen ||
      container.webkitRequestFullscreen ||
      container.mozRequestFullScreen ||
      container.msRequestFullscreen;

    if (requestFS) {
      requestFS.call(container).catch(err => console.warn("Fullscreen error:", err));
    }

    showControls();
  });

  // Hide container on fullscreen exit
  document.addEventListener("fullscreenchange", () => {
    if (!document.fullscreenElement) {
      container.style.display = "none";
    }
  });

  // HLS quality switching
  qualitySelect.addEventListener("change", function () {
    const level = parseInt(this.value);
    if (level === -1) {
      hls.autoLevelEnabled = true;
      hls.currentLevel = -1;
    } else {
      hls.autoLevelEnabled = false;
      hls.currentLevel = level;
    }
  });

  // Download selected quality
  downloadBtn.addEventListener("click", function () {
    const selected = document.querySelector('input[name="dl-quality"]:checked').value;
    const path = videoPaths[selected];

    if (!path) {
      alert("Download path not available for this quality.");
      return;
    }

    const a = document.createElement("a");
    a.href = path;
    a.download = `video_${selected}p.mp4`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
  });

  // Auto-hide controls after 3s
  let hideTimer;

  function showControls() {
    backBtn.style.opacity = "1";
    qualitySelect.style.opacity = "1";
    downloadPanel.style.opacity = "1";
    clearTimeout(hideTimer);
    hideTimer = setTimeout(() => {
      backBtn.style.opacity = "0";
      qualitySelect.style.opacity = "0";
      downloadPanel.style.opacity = "0";
    }, 3000);
  }

  container.addEventListener("mousemove", showControls);
  container.addEventListener("touchstart", showControls);
})();