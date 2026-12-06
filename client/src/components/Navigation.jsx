import { Link } from 'react-router-dom';

// Barra de navegación principal con acceso al listado, creación y documentación Swagger
export function Navigation() {
  return (
    <nav className="navbar">
      <Link to="/videojuegos" className="navbar-brand">
        🎮 Catálogo PS5 — API REST
      </Link>

      <div className="navbar-actions">
        {/* Enlace directo a la documentación Swagger generada por Django */}
        <a
          href="http://127.0.0.1:8000/api/docs/"
          target="_blank"
          rel="noreferrer"
          className="btn btn-outline"
        >
          📄 Docs API
        </a>

        <Link to="/videojuegos-crear" className="btn btn-primary">
          + Agregar Videojuego
        </Link>
      </div>
    </nav>
  );
}