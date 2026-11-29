<script setup>
import { ref, computed, onMounted } from 'vue'
import api from './services/api.js'

import TarjetaJuego from './components/TarjetaJuego.vue'
import ListaKeywords from './components/ListaKeywords.vue'
import TresEnRaya from './components/TresEnRaya.vue'

const juegos = ref([])
const textoBusqueda = ref("")
const criterioOrden = ref("sin_orden")
const mostrarJuego = ref(false)
const usuarioInput = ref("")
const passwordInput = ref("")
const logueado = ref(false)
const esAdmin = ref(false)
const idEditando = ref(null) // Si es null creamos (POST), si tiene número editamos (PUT)
const formJuego = ref({ nombre: "", descripcion: "", anyo: "", imagen_url: "", url_juego: "" })


//Cargar catálogo al abrir la web
const obtenerJuegos = async () => {
  const respuesta = await api.get("/juegos")
  juegos.value = respuesta.data
}

//Hacemos el GET, si recargamos la página mantenemos el tipo de usuario que somos
onMounted(() => {
  obtenerJuegos()
  if (sessionStorage.getItem("token_vip")) {
    logueado.value = true
    esAdmin.value = sessionStorage.getItem("es_admin") === "true"
  }
})

const iniciarSesion = async () => {
  try {
    const respuesta = await api.post("/login", {
      usuario: usuarioInput.value,
      password: passwordInput.value
    })
    sessionStorage.setItem("token_vip", respuesta.data.token)
    sessionStorage.setItem("es_admin", usuarioInput.value === "admin" ? "true" : "false")
    logueado.value = true
    esAdmin.value = (usuarioInput.value === "admin")
  } catch (error) {
    alert("Credenciales incorrectas")
  }
}

const cerrarSesion = () => {
  sessionStorage.removeItem("token_vip")
  sessionStorage.removeItem("es_admin")
  logueado.value = false
  esAdmin.value = false

  usuarioInput.value = ""
  passwordInput.value = ""
}

//Guardar el juego: hacer PUT para editar y POST para subirlo por primera vez
const guardarJuego = async () => {
  try {
    if (idEditando.value) {
      await api.put(`/juegos/${idEditando.value}`, formJuego.value)
      idEditando.value = null
    } else {
      await api.post("/juegos", formJuego.value)
    }
    // Limpiamos el formulario y recargamos la lista con un GET
    formJuego.value = { nombre: "", descripcion: "", anyo: "", imagen_url: "", url_juego: "" }
    obtenerJuegos()
  } catch (error) {
    alert("Error al guardar el juego")
  }
}

// Preparar edición del juego
const prepararEdicion = (juego) => {
  idEditando.value = juego.id
  formJuego.value = { ...juego } // Copia los datos del juego al formulario
  window.scrollTo({ top: 0, behavior: "smooth" })
}

const eliminarJuego = async (id) => {
  if (confirm("¿Seguro que quieres borrar este juego?")) {
    await api.delete(`/juegos/${id}`)
    obtenerJuegos()
  }
}

const juegosFiltrados = computed(() => {
  const busqueda = textoBusqueda.value.toLowerCase()

  const filtrados = juegos.value.filter(j =>
    j.nombre.toLowerCase().includes(busqueda) ||
    j.descripcion.toLowerCase().includes(busqueda)
  )

  const copia = filtrados.slice()
  if (criterioOrden.value === "ascendente") copia.sort((a, b) => a.anyo - b.anyo)
  if (criterioOrden.value === "descendente") copia.sort((a, b) => b.anyo - a.anyo)

  return copia
})
</script>

<template>
  <main class="contenedor-principal">
    <h1>Portal de Juegos Retro</h1>

    <!-- Panel de Login -->
    <div v-if="!logueado" class="panel-retro">
      <h3>Iniciar Sesión</h3>
      <div class="fila-controles">
        <input v-model="usuarioInput" placeholder="Usuario..." class="input-retro">
        <input v-model="passwordInput" type="password" placeholder="Contraseña..." class="input-retro">
        <button @click="iniciarSesion" class="boton-retro">Entrar</button>
      </div>
    </div>

    <!-- Panel de Usuario / Admin -->
    <div v-else class="panel-retro">
      <div class="cabecera-sesion">
        <span>Sesión iniciada {{ esAdmin ? '(Administrador)' : '' }}</span>
        <button @click="cerrarSesion" class="boton-retro boton-peligro">Cerrar Sesión</button>
      </div>

      <form v-if="esAdmin" @submit.prevent="guardarJuego" class="form-admin">
        <h3>{{ idEditando ? 'Editar Juego' : 'Añadir Nuevo Juego' }}</h3>
        <div class="grid-admin">
          <input v-model="formJuego.nombre" placeholder="Nombre" class="input-retro" required>
          <input v-model="formJuego.descripcion" placeholder="Descripción" class="input-retro" required>
          <input v-model.number="formJuego.anyo" type="number" placeholder="Año" class="input-retro" required>
          <input v-model="formJuego.imagen_url" placeholder="URL Imagen" class="input-retro">
          <input v-model="formJuego.url_juego" placeholder="URL Juego" class="input-retro">
        </div>
        <div class="fila-controles">
          <button type="submit" class="boton-retro">
            {{ idEditando ? 'Actualizar (PUT)' : 'Crear (POST)' }}
          </button>
          <button
            v-if="idEditando"
            type="button"
            class="boton-retro boton-secundario"
            @click="idEditando = null; formJuego = { nombre: '', descripcion: '', anyo: '', imagen_url: '', url_juego: '' }"
          >
            Cancelar edición
          </button>
        </div>
      </form>
    </div>

    <!-- Vista Tres en Raya -->
    <div v-if="mostrarJuego">
      <button @click="mostrarJuego = false" class="boton-volver">Volver al catálogo</button>
      <TresEnRaya />
    </div>

    <!-- Catálogo -->
    <div v-else>
      <div class="controles-visualizar">
        <input v-model="textoBusqueda" placeholder="Buscar juego..." class="input-retro buscador">
        <select v-model="criterioOrden" class="orden">
          <option value="sin_orden">Sin orden</option>
          <option value="ascendente">Ascendente por año</option>
          <option value="descendente">Descendente por año</option>
        </select>
      </div>

      <div class="catalogo">
        <TarjetaJuego
          v-for="juego in juegosFiltrados"
          :key="juego.id"
          :juego="juego"
          :esAdmin="esAdmin"
          @jugar="mostrarJuego = true"
          @borrar="eliminarJuego"
          @editar="prepararEdicion"
        />
      </div>

      <ListaKeywords :juegos="juegosFiltrados" @palabraClickada="textoBusqueda = $event" />
    </div>
  </main>

  <footer class="footer">
    <p>Práctica desarrollada por: Gonzalo Ramírez, Diego García, Lucas Franco</p>
  </footer>
</template>

<style scoped>
  .contenedor-principal {
    max-width: 1600px;
    margin: 0 auto;
    padding: 20px;
    font-family: 'Times New Roman', Times, serif;
  }

  h1 {
    text-align: center;
    color: #ffffff;
    font-size: 2.8rem;
    margin-bottom: 30px;
    text-shadow: 0 0 10px rgba(255, 102, 0, 0.8), 0 0 20px rgba(255, 102, 0, 0.4);
  }

  /* Paneles de Login y Admin con estética retro-neón */
  .panel-retro {
    background-color: #1e1e1e;
    border: 2px solid #333333;
    border-radius: 15px;
    padding: 20px 25px;
    margin-bottom: 30px;
    box-shadow: 0 0 12px rgba(255, 102, 0, 0.15);
    transition: border-color 0.3s ease;
  }

  .panel-retro:hover {
    border-color: #ff6600;
  }

  .panel-retro h3 {
    margin-top: 0;
    color: #ff6600;
    text-shadow: 0 0 8px rgba(255, 102, 0, 0.5);
  }

  .cabecera-sesion {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 18px;
  }

  .form-admin {
    margin-top: 20px;
    padding-top: 20px;
    border-top: 1px solid #333333;
  }

  .fila-controles {
    display: flex;
    flex-wrap: wrap;
    gap: 15px;
    align-items: center;
  }

  .grid-admin {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 15px;
    margin-bottom: 15px;
  }

  /* Inputs y Buscador con bordes redondeados y brillo naranja */
  .input-retro, .orden {
    padding: 12px 20px;
    font-size: 16px;
    font-family: inherit;
    color: #ffffff;
    background-color: #121212;
    border: 2px solid #ff6600;
    border-radius: 25px;
    outline: none;
    transition: all 0.3s ease;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
  }

  .input-retro::placeholder {
    color: #888888;
  }

  .input-retro:focus, .orden:focus {
    box-shadow: 0 0 12px rgba(255, 102, 0, 0.7);
    transform: translateY(-1px);
  }

  .orden {
    cursor: pointer;
  }

  .orden:hover {
    box-shadow: 0 0 12px rgba(255, 102, 0, 0.5);
    transform: translateY(-2px);
  }

  .buscador {
    flex: 1;
    min-width: 260px;
  }

  /* Botones retro con efecto 3D al pulsar */
  .boton-retro, .boton-volver {
    padding: 12px 22px;
    font-size: 16px;
    font-family: inherit;
    cursor: pointer;
    text-align: center;
    color: #ffffff;
    background-color: #ff6600;
    border: none;
    border-radius: 15px;
    transition: all 0.2s ease;
  }

  .boton-retro:hover, .boton-volver:hover {
    box-shadow: 0 0 12px rgba(255, 102, 0, 0.8);
  }

  .boton-retro:active, .boton-volver:active {
    box-shadow: 0 5px #b3b3b3;
    transform: translateY(4px);
  }

  .boton-volver {
    display: block;
    margin: 0 auto 25px auto;
  }

  .boton-peligro {
    background-color: #c0392b;
  }

  .boton-peligro:hover {
    box-shadow: 0 0 12px rgba(192, 57, 43, 0.8);
  }

  .boton-secundario {
    background-color: #444444;
  }

  /* Controles de búsqueda y orden */
  .controles-visualizar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
    margin-bottom: 30px;
    flex-wrap: wrap;
  }

  /* Cuadrícula fija de 2 juegos por línea */
  .catalogo {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 25px;
  }

  .footer {
    text-align: center;
    padding: 30px 20px;
    margin-top: 50px;
    border-top: 1px solid #333333;
    color: #888888;
    font-size: 14px;
    font-family: 'Times New Roman', Times, serif;
  }

  .footer p {
    margin: 5px 0;
  }

  @media (max-width: 768px) {
    .catalogo {
      grid-template-columns: 1fr;
    }
  }
  
</style>

<style>
  body {
    background-color: #121212;
    color: #ffffff;
    margin: 0;
  }
</style>
