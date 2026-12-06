import axios from 'axios';

// Instancia de Axios apuntando a la URL base de nuestra API REST en Django
const videojuegosApi = axios.create({
  baseURL: 'http://127.0.0.1:8000/api/v1/videojuegos/',
});

// GET: Consultar el listado completo de videojuegos
export const getAllVideojuegos = () => videojuegosApi.get('/');

// GET: Consultar un videojuego específico mediante su ID
export const getVideojuego = (id) => videojuegosApi.get(`/${id}/`);

// POST: Registrar un nuevo videojuego en la base de datos
export const createVideojuego = (videojuego) => videojuegosApi.post('/', videojuego);

// PUT: Actualizar los datos de un videojuego existente
export const updateVideojuego = (id, videojuego) => videojuegosApi.put(`/${id}/`, videojuego);

// DELETE: Eliminar un videojuego por su ID
export const deleteVideojuego = (id) => videojuegosApi.delete(`/${id}/`);