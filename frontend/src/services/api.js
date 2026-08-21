const API_URL = "http://localhost:8000";


// ==========================================
// LOGIN
// ==========================================

export async function loginUser(email, password) {

  const response = await fetch(
    `${API_URL}/auth/login`,
    {
      method: "POST",

      headers: {
        "Content-Type": "application/json",
      },

      body: JSON.stringify({
        email,
        password,
      }),
    }
  );


  const data = await response.json();


  if (!response.ok || !data.success) {

    throw new Error(
      data.message || "Login failed"
    );

  }


  localStorage.setItem(
    "access_token",
    data.access_token
  );

  localStorage.setItem(
    "user_id",
    data.user_id
  );


  return data;
}


// ==========================================
// SESSION ID
// ==========================================

function getSessionId() {

  let sessionId =
    localStorage.getItem("session_id");

  if (!sessionId) {

    sessionId =
      crypto.randomUUID();

    localStorage.setItem(
      "session_id",
      sessionId
    );
  }

  return sessionId;
}


// ==========================================
// SEND CHAT MESSAGE
// ==========================================

export async function sendMessage(message) {

  const token =
    localStorage.getItem("access_token");


  if (!token) {

    throw new Error(
      "User is not authenticated"
    );

  }


  const sessionId =
    getSessionId();


  const response = await fetch(
    `${API_URL}/chat/message`,
    {
      method: "POST",

      headers: {
        "Content-Type": "application/json",

        "Authorization": `Bearer ${token}`,
      },

      body: JSON.stringify({
        message,
        session_id: sessionId,
      }),
    }
  );


  const data = await response.json();


  if (!response.ok) {

    throw new Error(
      data.detail ||
      data.message ||
      "Something went wrong"
    );

  }


  return data;
}