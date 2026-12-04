# Étape 1 : construction du bundle
FROM node:lts-alpine AS build

RUN npm install -g @vue/cli

WORKDIR /app

COPY package*.json ./
RUN npm install
COPY . .

# 5001 car le port 5000 est pris par AirPlay sur macOS
ENV VITE_API_URL=http://localhost:5001

RUN npm run build

# Étape 2 : Nginx sert les fichiers générés
FROM nginx
COPY --from=build /app/dist /usr/share/nginx/html
