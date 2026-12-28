
import { useState } from "react";
import Login from "./components/login.jsx";
import Register from "./components/register.jsx";

function App() {
  const [page, setPage] = useState("login");

  return (
    <div className="app">
      {page === "login" ? (
        <Login onSignup={() => setPage("register")} />
      ) : (
        <Register onLogin={() => setPage("login")} />
      )}
    </div>
  );
}

export default App;




