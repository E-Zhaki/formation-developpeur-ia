import express from "express";

import artisteRoute from "./routes/artiste.route.js";

const app = express();
app.use(express.json());

// LES ROUTES
app.use("/artistes", artisteRoute);
// app.use("/films", filmRoute);

app.listen(4000, () => {
  console.log(`Serveur lancé ur le port http://localhost:4000/artistes`);
});

// let person = { prenom: "toto", age: 25 };

// function aff({ prenom, age }) {
//   console.log(prenom, age);
// }

// aff(person);
