<?php
session_start();

// Fake database
$users = [
    "admin@example.com" => password_hash("secret123", PASSWORD_DEFAULT)
];

function login($email, $password, $users) {
    if (!isset($users[$email])) {
        return false;
    }

    if (password_verify($password, $users[$email])) {
        $_SESSION["user"] = $email;
        return true;
    }

    return false;
}

if ($_SERVER["REQUEST_METHOD"] === "POST") {
    $email = $_POST["email"];
    $password = $_POST["password"];

    if (login($email, $password, $users)) {
        echo "Login successful";
    } else {
        echo "Invalid credentials";
    }
}
