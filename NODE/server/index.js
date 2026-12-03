import http from "http";
import fs from "node:fs";
const PORT = 4000;

const server = http.createServer((req, res) => {
  const html = fs.readFileSync("index.html");
  res.end("");
});

server.listen(PORT, () => {
  console.log(`Serveur disponible sur http://127.0.0.1:${PORT}`);
});
