// import { artiste, listeArtistes } from "./models/artiste.model.js";
import * as Artiste from "../models/artiste.model.js";

export async function listeArtistes(req, res) {
  const artistes = await Artiste.listeArtistes();

  res.json(artistes);
}

export async function artiste(req, res) {
  const id = req.params.id;
  const liste = await Artiste.artiste(id);

  res.json(liste);
}

export async function creer(req, res) {
  const { prenom, ville } = req.body;

  const [result] = await Artiste.creer({ prenom, ville }); // Artiste.creer(req.body)

  res.json(result);
}
