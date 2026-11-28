import axios from "axios";
//Axios is a library used to make HTTP requests (GET, POST, PUT, DELETE).
const API = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:5000/api', // backend URL
});

API.interceptors.request.use((cfg) => {
  const token = localStorage.getItem("token");
  if (token) cfg.headers.Authorization = `Bearer ${token}`;
  return cfg;
});

export default API;

//After login, the backend returns a JWT. The frontend stores it so the user remains authenticated across page refreshes, and it can be attached to future requests.
//An interceptor is a function that runs before a request is sent or after a response is received.
