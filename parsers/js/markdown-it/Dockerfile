FROM node:20-alpine
WORKDIR /work
COPY runner.js /runner.js
RUN npm init -y && npm install markdown-it@13
ENTRYPOINT ["node", "/runner.js"]
