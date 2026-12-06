import { useEffect, useState } from 'react';
import { getAllVideojuegos } from '../api/videojuegos.api';
import { VideojuegoCard } from './VideojuegoCard';

// Componente que consulta la API de Django al cargar y renderiza el catálogo filtrable
export function VideojuegosList() {
  const [videojuegos, setVideojuegos] = useState([]);
  const [categoriaActiva, setCategoriaActiva] = useState('Todas');
  const [cargando, setCargando] = useState(true);

  useEffect(() => {
    // Petición asíncrona GET hacia Django REST Framework
    async function cargarVideojuegos() {
      try {
        const res = await getAllVideojuegos();
        setVideojuegos(res.data);
      } catch (error) {
        console.error('Error al consumir la API de videojuegos:', error);
      } finally {
        setCargando(false);
      }
    }
    cargarVideojuegos();
  }, []);

  // Extrae dinámicamente las categorías únicas existentes en la base de datos
  const categorias = ['Todas', ...new Set(videojuegos.map((j) => j.categoria))];

  const juegosFiltrados =
    categoriaActiva === 'Todas'
      ? videojuegos
      : videojuegos.filter((j) => j.categoria === categoriaActiva);

  if (cargando) {
    return <p className="empty-state">Cargando catálogo desde la API de Django...</p>;
  }

  if (videojuegos.length === 0) {
    return (
      <div className="empty-state">
        <h3>Aún no hay videojuegos registrados en la API</h3>
        <p style={{ marginTop: '0.5rem' }}>
          Haz clic en <strong>"+ Agregar Videojuego"</strong> arriba para crear el primero.
        </p>
      </div>
    );
  }

  return (
    <div>
      {/* Botones dinámicos para filtrar por categoría */}
      <div className="filtros">
        {categorias.map((cat) => (
          <button
            key={cat}
            className={`btn-filtro ${categoriaActiva === cat ? 'activo' : ''}`}
            onClick={() => setCategoriaActiva(cat)}
          >
            {cat}
          </button>
        ))}
      </div>

      {/* Grilla de tarjetas */}
      <div className="grid-juegos">
        {juegosFiltrados.map((videojuego) => (
          <VideojuegoCard key={videojuego.id} videojuego={videojuego} />
        ))}
      </div>
    </div>
  );
}