import { useNavigate } from 'react-router-dom';

// Componente que muestra la tarjeta de un videojuego y redirige a su edición al hacer clic
export function VideojuegoCard({ videojuego }) {
  const navigate = useNavigate();

  // Imagen por defecto en caso de que el registro no incluya URL de portada
  const imagenFallback =
    'https://placehold.co/600x400/1e293b/94a3b8?text=Sin+Portada+PS5';

  return (
    <div
      className="card-juego"
      onClick={() => navigate(`/videojuegos/${videojuego.id}`)}
    >
      <img
        src={videojuego.imagen || imagenFallback}
        alt={videojuego.titulo}
        className="card-img"
        onError={(e) => {
          e.target.src = imagenFallback;
        }}
      />

      <div className="card-body">
        <div className="badges">
          <span className="badge badge-ps5">{videojuego.plataforma}</span>
          <span className="badge badge-cat">{videojuego.categoria}</span>
        </div>

        <h3 className="card-title">{videojuego.titulo}</h3>

        <p className="card-sinopsis">
          {videojuego.sinopsis || 'Sin sinopsis registrada.'}
        </p>

        <div className="card-footer">
          <span>{videojuego.disponible ? '✅ Disponible' : '⛔ No disponible'}</span>
          <span>Clic para editar / eliminar →</span>
        </div>
      </div>
    </div>
  );
}