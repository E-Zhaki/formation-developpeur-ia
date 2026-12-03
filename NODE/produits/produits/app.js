import express from "express";
import prodruitsRouter from "./routes/produits.js";

// création de l'application
const app = express();

// transforme le body en JSON
app.use(express.json());

app.use("/produits", prodruitsRouter);

// app.use("/clients", client);

app.listen(3000, () => {
  console.log("serveur lancé !");
});
