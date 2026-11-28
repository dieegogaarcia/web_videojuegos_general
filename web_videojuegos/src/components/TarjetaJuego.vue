<script setup>

// Definimos este componente para que reciba un objeto llamado "juego"
const props = defineProps({
  juego: {
    type: Object,
    required: true
  },
  esAdmin: {
    type: Boolean,
    default: false
  }
})

const emit = defineEmits(['jugar', 'borrar', 'editar'])

function manejarClick(event) {
  if (props.juego.nombre === "Tres en raya") {
    event.preventDefault()
    emit('jugar', props.juego)
  }

}
</script>

<template>
  <div class="tarjeta">
    <img :src="props.juego.imagen_url" :alt="props.juego.nombre" class="portada">
    <div class="info">
      <h3>{{ props.juego.nombre}} - <span class="año">{{ props.juego.anyo }}</span></h3>
      <p>{{ props.juego.descripcion }}</p>
      <a :href="props.juego.url_juego" class="boton-jugar" @click="manejarClick">Jugar</a>

      <div v-if="esAdmin" class="acciones-admin">
        <button class="boton-borrar" @click="$emit('borrar', props.juego.id)"> Borrar</button>

        <button class="boton-editar" @click="$emit('editar', props.juego)">Editar</button>
      </div>
    </div>
  </div>
</template>

<style scoped>

  .tarjeta {
    background-color: #1e1e1e;
    border: 2px solid #333333;
    border-radius: 10px;
    overflow: hidden;
    color: #ffffff;
    transition: all 0.3s ease;
    display: flex;
    flex-direction: column;
  }

  .tarjeta:hover {
    border-color: #ff6600;
    box-shadow: 0 0 10px #ff6600, 0 0 20px rgba(255, 102, 0, 0.5);
    transform: translateY(-5px);
  }

  .portada {
    width: 100%;
    height: 320px;
    object-fit: contain;
    background-color: #121212;
  }

  .acciones-admin {
    display: flex;
    justify-content: center;
    gap: 10px;
    margin-top: 15px;
    padding-top: 15px;
    border-top: 1px solid #333;
  }

  .boton-editar, .boton-borrar {
    padding: 8px 14px;
    border: none;
    border-radius: 6px;
    color: #fff;
    font-weight: bold;
    cursor: pointer;
  }

  .boton-editar {
    background-color: #2980b9;
  }

  .boton-borrar {
    background-color: #c0392b;
  }

  .info {
    padding: 20px;
    text-align: justify;
    display: flex;
    flex-direction: column;
    flex-grow: 1;
  }

  .boton-jugar {
    display: block;
    margin: auto auto 0 auto;
    width: max-content;
    padding: 15px 20px;
    cursor: pointer;
    text-align: center;
    text-decoration: none;
    color: #fff;
    background-color: #ff6600;
    border: none;
    border-radius: 15px;
  }

  .boton-jugar:active {
    box-shadow: 0 5px #b3b3b3;
    transform: translateY(4px);
  }  

</style>