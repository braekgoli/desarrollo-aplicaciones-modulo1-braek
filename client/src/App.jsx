import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { Toaster } from 'react-hot-toast';
import { Navigation } from './components/Navigation';
import { VideojuegosPage } from './pages/VideojuegosPage';
import { VideojuegoFormPage } from './pages/VideojuegoFormPage';

// Componente raíz que configura el enrutamiento del Frontend en Vite.js + React
function App() {
  return (
    <BrowserRouter>
      <div className="container">
        <Navigation />

        <Routes>
          {/* Redirección automática desde la raíz hacia el listado */}
          <Route path="/" element={<Navigate to="/videojuegos" />} />
          <Route path="/videojuegos" element={<VideojuegosPage />} />
          <Route path="/videojuegos-crear" element={<VideojuegoFormPage />} />
          <Route path="/videojuegos/:id" element={<VideojuegoFormPage />} />
        </Routes>

        {/* Contenedor global de notificaciones emergentes */}
        <Toaster />
      </div>
    </BrowserRouter>
  );
}

export default App;