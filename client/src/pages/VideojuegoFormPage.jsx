import { useEffect } from 'react';
import { useForm } from 'react-hook-form';
import { useNavigate, useParams } from 'react-router-dom';
import { toast } from 'react-hot-toast';
import {
  createVideojuego,
  deleteVideojuego,
  getVideojuego,
  updateVideojuego,
} from '../api/videojuegos.api';

// Página de formulario reutilizable para crear, actualizar o eliminar videojuegos
export function VideojuegoFormPage() {
  const {
    register,
    handleSubmit,
    formState: { errors },
    setValue,
  } = useForm({
    defaultValues: {
      plataforma: 'PS5',
      disponible: true,
    },
  });

  const navigate = useNavigate();
  const params = useParams(); // Si existe params.id, estamos en modo Edición

  // Envío del formulario (POST para crear o PUT para actualizar)
  const onSubmit = handleSubmit(async (data) => {
    try {
      if (params.id) {
        await updateVideojuego(params.id, data);
        toast.success('Videojuego actualizado correctamente', {
          position: 'bottom-right',
          style: { background: '#1e293b', color: '#fff' },
        });
      } else {
        await createVideojuego(data);
        toast.success('Videojuego registrado en la API', {
          position: 'bottom-right',
          style: { background: '#1e293b', color: '#fff' },
        });
      }
      navigate('/videojuegos');
    } catch (error) {
      console.error('Error al guardar en la API:', error);
      toast.error('Error al guardar. Revisa los campos (ej. que la URL sea válida).', {
        position: 'bottom-right',
      });
    }
  });

  // Si la URL trae un ID, consulta ese juego en Django y rellena los campos del formulario
  useEffect(() => {
    async function cargarVideojuego() {
      if (params.id) {
        try {
          const { data } = await getVideojuego(params.id);
          setValue('titulo', data.titulo);
          setValue('plataforma', data.plataforma);
          setValue('categoria', data.categoria);
          setValue('imagen', data.imagen || '');
          setValue('sinopsis', data.sinopsis || '');
          setValue('disponible', data.disponible);
        } catch (error) {
          console.error('Error al cargar el videojuego:', error);
          toast.error('No se pudo cargar el videojuego');
        }
      }
    }
    cargarVideojuego();
  }, [params.id, setValue]);

  // Acción para eliminar el registro mediante petición DELETE
  const handleDelete = async () => {
    const confirmado = window.confirm(
      '¿Seguro que deseas eliminar este videojuego del catálogo?'
    );
    if (confirmado) {
      try {
        await deleteVideojuego(params.id);
        toast.success('Videojuego eliminado', {
          position: 'bottom-right',
          style: { background: '#1e293b', color: '#fff' },
        });
        navigate('/videojuegos');
      } catch (error) {
        console.error('Error al eliminar:', error);
        toast.error('No se pudo eliminar el videojuego');
      }
    }
  };

  return (
    <div className="form-container">
      <h2 className="form-title">
        {params.id ? '✏️ Editar Videojuego' : '🎮 Registrar Nuevo Videojuego'}
      </h2>

      <form onSubmit={onSubmit}>
        <div className="form-group">
          <label>Título del Videojuego *</label>
          <input
            type="text"
            placeholder="Ej: God of War Ragnarök"
            className="form-input"
            {...register('titulo', { required: 'El título es obligatorio' })}
          />
          {errors.titulo && (
            <span className="error-msg">{errors.titulo.message}</span>
          )}
        </div>

        <div className="form-group">
          <label>Plataforma *</label>
          <input
            type="text"
            placeholder="Ej: PS5"
            className="form-input"
            {...register('plataforma', { required: 'La plataforma es obligatoria' })}
          />
          {errors.plataforma && (
            <span className="error-msg">{errors.plataforma.message}</span>
          )}
        </div>

        <div className="form-group">
          <label>Categoría *</label>
          <select
            className="form-input"
            {...register('categoria', { required: 'Selecciona una categoría' })}
          >
            <option value="">-- Selecciona una categoría --</option>
            <option value="Acción y Aventura">Acción y Aventura</option>
            <option value="Battle Royale">Battle Royale</option>
            <option value="Sandbox y Supervivencia">Sandbox y Supervivencia</option>
            <option value="Supervivencia y Drama">Supervivencia y Drama</option>
            <option value="Deportes">Deportes</option>
            <option value="Lucha">Lucha</option>
          </select>
          {errors.categoria && (
            <span className="error-msg">{errors.categoria.message}</span>
          )}
        </div>

        <div className="form-group">
          <label>URL de Portada (opcional)</label>
          <input
            type="url"
            placeholder="https://..."
            className="form-input"
            {...register('imagen')}
          />
        </div>

        <div className="form-group">
          <label>Sinopsis</label>
          <textarea
            rows="4"
            placeholder="Describe brevemente la historia o mecánica del juego..."
            className="form-input"
            {...register('sinopsis')}
          ></textarea>
        </div>

        <div className="form-check">
          <input type="checkbox" id="disponible" {...register('disponible')} />
          <label htmlFor="disponible">Disponible en el catálogo</label>
        </div>

        <div className="form-actions">
          <button type="submit" className="btn btn-primary">
            {params.id ? 'Guardar Cambios' : 'Guardar Videojuego'}
          </button>

          {/* El botón de eliminar solo aparece cuando se está editando un registro existente */}
          {params.id && (
            <button
              type="button"
              onClick={handleDelete}
              className="btn btn-danger"
            >
              Eliminar
            </button>
          )}
        </div>
      </form>
    </div>
  );
}