FROM node:20-alpine AS build

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .
RUN npm run build

# 生产环境使用 nginx 提供静态文件
FROM nginx:alpine AS production

WORKDIR /usr/share/nginx/html

COPY --from=build /app/dist ./

# 可按需自定义 nginx 配置，这里使用默认配置
EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
