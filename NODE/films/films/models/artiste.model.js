import { connect } from "../db.js";

export async function listeArtistes() {
  const [lignes] = await connect.execute("SELECT * FROM artiste");

  return lignes;
}

export async function artiste(id) {
  const [ligne] = await connect.execute("SELECT * FROM artiste WHERE id = ?", [
    id,
  ]);

  return ligne[0];
}

export async function creer({ prenom, ville }) {
  const res = await connect.execute(
    "INSERT INTO artiste (prenom, ville) VALUES(?, ?)",
    [prenom, ville],
  );

  return res;
}
