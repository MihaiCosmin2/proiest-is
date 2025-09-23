# stage 1: build (doesnt ship out entire node image)

FROM node:20-alpine AS build

# Install system tools for debugging - remove when deploying
# Install debugging tools in Alpine
RUN apk update && apk add curl iputils

WORKDIR /app

#dependencies and install

COPY package*.json ./
RUN npm ci 

#copy files and build

COPY . . 
RUN npm run build


#stage 2: serve (send compiled files)

FROM nginx:alpine

#copy built files from stage 1

COPY --from=build /app/dist /usr/share/nginx/html

#expose ports

EXPOSE 80
EXPOSE 443

#start nginx

CMD ["nginx", "-g", "daemon off;"]