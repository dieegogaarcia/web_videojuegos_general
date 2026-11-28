import axios from 'axios';

//Instancia apuntando al servidor FLASK
const api = axios.create({
  baseURL: `https://backend-production-455fc14c.up.railway.app`,
});

//Configuramos el que intercepta el Token de acceso
api.interceptors.request.use((config) => {
    const token = sessionStorage.getItem("token_vip")

    if (token) {
        config.headers['Authorization'] = `Bearer ${token}`;
    }

    return config
  }, 
  (error) => {
    return Promise.reject(error)
});

export default api;

