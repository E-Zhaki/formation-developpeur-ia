import express from "express";
import { produits } from "./produits.js";

const PORT = 4000;

// création de l'application
const app = express();

// transforme le body en JSON
app.use(express.json());

// ===== Étape 1 : lire les produits =====

// Code du formateur : renvoie tous les produits sur la route "/"
// La consigne demande la route "/produits" : à adapter
app.get("/", (req, res) => {
  res.json(produits);
});

// Code du formateur (commencé en cours) : un produit par son id
app.get("/produits/:id", (req, res) => {
  const id = parseInt(req.params.id);
  const prod = produits.find((p) => p.id === id);
  // À compléter : 404 si le produit n'existe pas, sinon 200 et le produit
});

// ===== Étape 2 : créer, modifier, supprimer =====
// À faire : POST /produits, PUT /produits/:id, DELETE /produits/:id

// ===== Étape 3 : valider les données =====
// À faire : la fonction validerProduit

// ===== Étape 4 : filtrer avec req.query =====

// ===== Étape 5 : deux routes avancées =====

app.listen(PORT, () => {
  console.log(`Serveur disponible sur http://127.0.0.1:${PORT}`);
});
