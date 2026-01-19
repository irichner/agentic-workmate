# Summary: Dockerfile for React frontend. Builds the app with npm and serves it using nginx for production-like serving in dev. This resolves the missing Dockerfile error during docker-compose up.

FROM node:18 as build

WORKDIR /app

COPY package.json package-lock.json ./

RUN npm install

COPY . .

RUN npm run build

FROM nginx:alpine

COPY --from=build /app/build /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]