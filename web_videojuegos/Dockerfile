FROM node:22-alpine AS build-stage
WORKDIR /app

#Copiamos los archivos de dependencias
COPY package*.json ./
RUN npm install

#Copiamos el resto del código fuente
COPY . .

RUN npm run build


#Servidor web ligero para producción
FROM nginx:alpine AS production-stage

#Copiamos únicamente los archivos estáticos generados en la etapa anterior a la ruta de Nginx
COPY --from=build-stage /app/dist /usr/share/nginx/html

EXPOSE 80

#Arrancamos Nginx en primer plano
CMD ["nginx", "-g", "daemon off;"]
