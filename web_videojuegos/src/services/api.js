import axios from 'axios';

//Instancia apuntando al servidor FLASK
const api = axios.create({
  baseURL: `http://${window.location.hostname}:5000`,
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

