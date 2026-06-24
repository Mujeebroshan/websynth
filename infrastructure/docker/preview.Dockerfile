FROM node:20-alpine
WORKDIR /app
RUN npm i -g pnpm
COPY apps/preview/package.json .
RUN pnpm install
COPY apps/preview/ .
CMD ["pnpm", "start"]
