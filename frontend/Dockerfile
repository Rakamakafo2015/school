# Используем официальный образ Node.js
FROM node:20-alpine

# Устанавливаем рабочую директорию в контейнере
WORKDIR /app

# Копируем файлы package.json и package-lock.json (или yarn.lock)
COPY package*.json ./

# Устанавливаем зависимости
RUN npm install

# Копируем остальной код проекта в контейнер
COPY . .

# Открываем порт, на котором будет работать dev-сервер Vite
EXPOSE 3000

# Команда для запуска приложения React
CMD ["npm", "run", "dev"]