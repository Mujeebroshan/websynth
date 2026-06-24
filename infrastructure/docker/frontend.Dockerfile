FROM node:20-alpine
WORKDIR /app
RUN npm i -g pnpm
COPY apps/frontend/package.json .
RUN pnpm install
COPY apps/frontend/ .
RUN pnpm build
CMD ["pnpm", "start"]
