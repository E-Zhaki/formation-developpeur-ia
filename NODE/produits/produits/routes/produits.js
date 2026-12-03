import { Router } from "express";
import { produits } from "../produits.js";

const router = Router();

// localhost:3000/produits
router.get("/", (req, res) => {
  const resultat = filterProduits(req.query);
  const total = arrondir(resultat.reduce((somme, p) => somme + p.prix, 0));

  res.json({ total, nbProduits: resultat.length, produits: resultat });
});

//
function arrondir(v) {
  return Math.round(v * 100) / 100;
}

const estUnNbre = (n) => n !== undefined && !isNaN(n);

//
function filterProduits({ categorie, min, max }) {
  let prodFiltres = produits;

  if (categorie !== undefined) {
    prodFiltres = prodFiltres.filter(
      (p) => p.categorie.toLowerCase() === categorie.toLowerCase(),
    );
  }

  if (estUnNbre(min)) {
    prodFiltres = prodFiltres.filter((p) => p.prix >= Number(min));
  }

  if (estUnNbre(max)) {
    prodFiltres = prodFiltres.filter((p) => p.prix <= Number(max));
  }

  return prodFiltres;
}

// localhost:3000/produits/moins-cher
router.get("/moins-chers", (req, res) => {
  if (produits.length === 0) {
    return res.json({ moyenne: 0, nombreProd: 0, produits: [] });
  }

  let somme = produits.reduce((somme, p) => somme + p.prix, 0);
  let moyenne = arrondir(somme / produits.length);

  let prodMoinsCher = produits.filter((p) => p.prix < moyenne);

  res.status(200).json({
    moyenne,
    nombreProd: prodMoinsCher.length,
    produits: prodMoinsCher,
  });
});

// localhost:3000/produits/10
router.get("/:id", (req, res) => {
  const id = parseInt(req.params.id);
  const prod = produits.find((p) => p.id === id);

  if (!prod) {
    return res
      .status(404)
      .json({ erreur: `Pas de produit avec cet id: ${id}` });
  }

  res.json(prod);
});

router.delete("/:id", (req, res) => {
  const id = parseInt(req.params.id);
  const index = produits.findIndex((p) => p.id === id);

  if (index === -1) {
    return res
      .status(404)
      .json({ erreur: `Pas de produit avec cet id: ${id}` });
  }

  const [prod] = produits.splice(index, 1);
  res.json({ message: `Le produit ${prod.libelle} est supprimé !` });
});

// localhost:3000/produits?min=10&max=50
router.delete("/", (req, res) => {
  const { min, max } = req.query;

  if (estUnNbre(min) && estUnNbre(max)) {
    const prodAsup = produits.filter((p) => p.prix >= min && p.prix <= max);

    for (let prod of prodAsup) {
      produits.splice(produits.indexOf(prod), 1);
    }

    return res.status(200).json({
      message: `${prodAsup.length} produit(S) supprimé(s)`,
      produitsSupprimes: prodAsup.map((p) => p.libelle),
      prodRestants: produits.length,
    });
  }

  res.status(400).json({ message: `Erreur de paramètre de min et/ou max` });
});

router.post("/", (req, res) => {
  let nextId = Math.max(0, ...produits.map((p) => p.id)) + 1;
  const { libelle, prix, stock, categorie } = req.body;

  // tester les données reçu
  const erreur = validerProd(req.body);
  if (erreur) {
    return res.status(400).json({ erreur });
  }

  const prod = { id: nextId, libelle, prix, stock, categorie };
  produits.push(prod);

  res.status(201).json(prod);
});

router.put("/:id", (req, res) => {
  const id = parseInt(req.params.id);
  const index = produits.findIndex((p) => p.id === id);

  if (index === -1)
    return res.status(400).json({ erreur: `Pas de prod avec cet id : ${id}` });

  const erreur = validerProd(req.body);
  if (erreur) {
    return res.status(400).json({ erreur });
  }

  const { libelle, prix, stock, categorie } = req.body;

  produits[index] = { id, libelle, prix, stock, categorie };

  res.json({
    message: "Produit modifié avec succès",
    produit: produits[index],
  });
});

function validerProd({ libelle, prix, stock, categorie }) {
  if (libelle.trim() === "") return "Le libellé est obligatoire !";
  if (typeof prix !== "number" || prix < 0)
    return "le prix doit être numérique et positif !";
  if (typeof stock !== "number" || stock < 0)
    return "le stock doit être numérique et positif !";
  if (categorie.trim() === "") return "La catégorie est obligatoire !";

  return null;
}

export default router;
