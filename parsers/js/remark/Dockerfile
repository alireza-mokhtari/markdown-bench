FROM node:20-alpine
WORKDIR /work
COPY runner.js /runner.js
RUN npm init -y && npm install unified remark remark-parse remark-html
ENTRYPOINT ["node", "/runner.js"]
