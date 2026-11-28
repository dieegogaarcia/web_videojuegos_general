<script setup>
import { ref, computed } from 'vue'

// 1. ESTADO DEL JUEGO
// Creamos un array reactivo de 9 posiciones inicializado a 'null'
const tablero = ref(Array(9).fill(null))

// Empezamos siempre con el jugador 'X'
const jugadorActual = ref('X')

// 2. LÓGICA DE VICTORIA
const ganador = computed(() => {
  // Estas son todas las combinaciones de índices que dan la victoria
  const lineasGanadoras = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8], // Filas
    [0, 3, 6], [1, 4, 7], [2, 5, 8], // Columnas
    [0, 4, 8], [2, 4, 6]             // Diagonales
  ]

  // Comprobamos si alguna línea ganadora tiene el mismo valor (X o O)
  for (let i = 0; i < lineasGanadoras.length; i++) {
    const [a, b, c] = lineasGanadoras[i]
    if (
      tablero.value[a] && 
      tablero.value[a] === tablero.value[b] && 
      tablero.value[a] === tablero.value[c]
    ) {
      return tablero.value[a] // Devuelve 'X' o 'O'
    }
  }
  return null // No hay ganador aún
})

// Verificamos si hay empate (no hay ganador y no quedan casillas libres)
const empate = computed(() => {
  return !ganador.value && tablero.value.every(casilla => casilla !== null)
})

// 3. ACCIONES DEL USUARIO
const hacerMovimiento = (indice) => {
  // Si la casilla ya está ocupada o ya hay un ganador, no hacemos nada
  if (tablero.value[indice] || ganador.value) return

  // Marcamos la casilla con el jugador actual
  tablero.value[indice] = jugadorActual.value

  // Cambiamos el turno
  jugadorActual.value = jugadorActual.value === 'X' ? 'O' : 'X'
}

const reiniciarJuego = () => {
  tablero.value = Array(9).fill(null)
  jugadorActual.value = 'X'
}
</script>

<template>
  <div class="tres-en-raya-contenedor">
    
    <!-- Panel de Estado -->
    <div class="estado-juego">
      <h3 v-if="ganador">¡Ha ganado el jugador {{ ganador }}!</h3>
      <h3 v-else-if="empate">¡Empate!</h3>
      <h3 v-else>Turno del jugador: {{ jugadorActual }}</h3>
    </div>

    <!-- Tablero -->
    <div class="tablero">
      <div 
        v-for="(casilla, indice) in tablero" 
        :key="indice"
        class="casilla"
        :class="{ 'casilla-x': casilla === 'X', 'casilla-o': casilla === 'O' }"
        @click="hacerMovimiento(indice)"
      >
        {{ casilla }}
      </div>
    </div>

    <!-- Botón de Reinicio -->
    <button @click="reiniciarJuego" class="btn-reiniciar">
      Reiniciar Partida
    </button>
    
  </div>
</template>

<style scoped>
.tres-en-raya-contenedor {
  display: flex;
  flex-direction: column;
  align-items: center;
  font-family: 'Times New Roman', Times, serif;
}

.estado-juego {
  margin-bottom: 20px;
  height: 30px;
}

/* Creamos una cuadrícula de 3x3 */
.tablero {
  display: grid;
  grid-template-columns: repeat(3, 100px);
  grid-template-rows: repeat(3, 100px);
  gap: 5px;
  background-color: #333;
  padding: 5px;
  border-radius: 10px;
}

/* Estilos individuales para cada casilla */
.casilla {
  background-color: white;
  display: flex;
  justify-content: center;
  align-items: center;
  font-size: 3rem;
  font-weight: bold;
  cursor: pointer;
  transition: background-color 0.2s;
}

.casilla:hover {
  background-color: #f0f0f0;
}

/* Colores específicos para la X y la O */
.casilla-x {
  color: #e74c3c;
}

.casilla-o {
  color: #3498db;
}

.btn-reiniciar {
  margin-top: 25px;
  padding: 10px 20px;
  font-size: 16px;
  background-color: #2c3e50;
  color: white;
  border: none;
  border-radius: 5px;
  cursor: pointer;
}

.btn-reiniciar:hover {
  background-color: #1a252f;
}
</style>