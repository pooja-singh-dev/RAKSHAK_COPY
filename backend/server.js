const express = require("express");
const app = express();
app.use(express.static(__dirname));
const cors = require("cors");
app.use(cors());
app.use(express.json());

let alerts = [];
let students = [];

app.post("/api/check-url", (req, res) => {
  const url = req.body.url || "";
  let result = "SAFE";
  if (url.includes("@") || url.length > 100) {
    result = "PHISHING";
  }
  res.json({ url: url, result: result });
});

app.post("/api/alert", (req, res) => {
  alerts.push(req.body);
  console.log("ALERT:", req.body);
  res.json({ message: "Alert Saved" });
});

app.get("/api/alerts", (req, res) => {
  res.json(alerts);
});

// NEW: Student Login Capture
app.post("/api/student-login", (req, res) => {
  const student = {
    name: req.body.name,
    roll: req.body.roll,
    mobile: req.body.mobile,
    loginTime: new Date().toLocaleTimeString(),
    status: "LOGGED IN",
    warnings: 0
  };
  students.push(student);
  console.log("STUDENT LOGIN:", student);
  res.json({ message: "Student Login Saved", student: student });
});

app.get("/api/students", (req, res) => {
  res.json(students);
});

app.listen(5000, () => {
  console.log("RAKSHAK Backend Running on http://localhost:5000");
});