const express = require("express");
const app = express();

app.use(express.json());

const users = [];

// Validation middleware
function validateUser(req, res, next) {
  const { name, email, age } = req.body;

  if (!name || !email || typeof age !== "number") {
    return res.status(400).json({ error: "Invalid user data" });
  }

  next();
}

app.post("/users", validateUser, (req, res) => {
  const user = {
    id: users.length + 1,
    ...req.body,
    createdAt: new Date()
  };

  users.push(user);
  res.status(201).json(user);
});

app.get("/users", (req, res) => {
  res.json(users);
});

app.listen(3000, () => {
  console.log("User API running on port 3000");
});
