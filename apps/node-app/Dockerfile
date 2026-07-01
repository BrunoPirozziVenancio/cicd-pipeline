FROM node:18-alpine

WORKDIR /app

COPY package.json .
RUN npm install

COPY index.js .
COPY __tests__ ./__tests__

EXPOSE 3000

CMD ["node", "index.js"]
