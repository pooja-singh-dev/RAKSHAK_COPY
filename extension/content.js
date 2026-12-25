(function(){
if(window.location.href.includes("dashboard")) return;
let count = parseInt(localStorage.getItem("cheatCount") || "0");
function jarvisSpeak(text){
  window.speechSynthesis.cancel();
  let msg = new SpeechSynthesisUtterance(text);
  msg.rate = 0.9; msg.pitch = 0.6;
  window.speechSynthesis.speak(msg);
}
function blockExam(){
  document.body.innerHTML = "<div style='background:#0f172a;color:white;height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:sans-serif;text-align:center;'><h1 style='font-size:60px;margin:0;'>EXAM CLOSED</h1><p style='font-size:22px;margin-top:15px;'>Cheating detected 5 times.<br>Please contact your teacher.</p></div>";
}
if(count >= 5){ blockExam(); }
document.addEventListener("visibilitychange", () => {
  if (document.hidden) {
    count++; localStorage.setItem("cheatCount", count);
    fetch("http://localhost:5000/api/alert", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ student_id: "Pooja", type: "TAB_SWITCH", time: new Date().toLocaleString() })
    });
  } else {
  if(count >= 5){
    jarvisSpeak("Exam closed. Five cheating attempts detected.");
    blockExam();
  } else {
    jarvisSpeak("Warning. Attempt number " + count + ". Only " + (5-count) + " chances left.");
    alert("Warning " + count + "/5 - Only " + (5-count) + " chances left.");
  }
}
  }
);
})();