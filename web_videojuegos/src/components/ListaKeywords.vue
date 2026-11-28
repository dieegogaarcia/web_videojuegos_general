<script setup>

import {computed} from 'vue'

const props = defineProps({
  juegos: {
    type: Array,
    required: true
  }
})
const emit = defineEmits(['palabraClickada'])
const lista_palabras_inutil = ["el", "la", "de", "en", "que", "y", "a", "los", 
            "las", "un", "una", "con", "para", "por", "su", "al", "debe", "es", "del", "cada", "mientras", "se"]

function limpiarPalabras(lista) {
    let conteo = {}

    for (const juego of lista) {
        const texto = juego.descripcion
        let texto_limpio = texto.toLowerCase()
        texto_limpio = texto_limpio.replace(/[.,]/g, "")
        const palabras_sueltas = texto_limpio.split(" ")

        for (const palabra of palabras_sueltas) {
            if (!lista_palabras_inutil.includes(palabra) && palabra.length >= 2) {
                if (palabra in conteo) {
                    conteo[palabra]++
                } else {
                    conteo[palabra] = 1
                }
            }
        }
    }

    const conteo_lista = Object.entries(conteo)
    const conteo_ordenado = conteo_lista.sort((a, b) => b[1] - a[1])
    const final = conteo_ordenado.slice(0, 25)
    return final
}

const keywords = computed(() => limpiarPalabras(props.juegos))
</script>

<template>
  <div class="keywords-seccion">
    <hr class="separador">
    <h2>Temáticas más populares</h2>
    <div class="keywords-lista">
      <span v-for="[palabra] in keywords" :key="palabra" class="keyword" @click="$emit('palabraClickada', palabra)">
        {{ palabra }}
      </span>
    </div>
  </div>
</template>

<style scoped>

  .keywords-seccion {
    margin-top: 60px;
    text-align: center;
  }
  
  .separador {
    border: none;
    border-top: 1px solid #ff6000;
    margin-bottom: 20px;
  }
  
  .keywords-lista {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 10px;
  }
  
  .keyword {
    background-color: #1e1e1e;
    color: #ff6000;
    border: 1px solid #ff6600;
    padding: 6px 14px;
    border-radius: 20px;
    font-size: 16px;
    cursor: pointer;
    transition: all 0.3s ease;
  }

  .keyword:hover{
    background-color: #ff6600;
    color: #121212;
    box-shadow: 0 0 10px rgba(255, 102, 0, 0.8);
    transform: scale(1.05);
  }
</style>