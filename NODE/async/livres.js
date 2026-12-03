const livres = [{ id: 1, titre: "Oui commandant" }];

function chercherLivre(id) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      const livre = livres.find((l) => l.id === id);
      if (livre) resolve(livre);
      else reject(new Error(`Le livre id ${id} introuvable !`));
    }, 3000);
  });
}

// console.log(await chercherLivre(10));

async function afficherLivre() {
  console.log(await chercherLivre(1));
}

afficherLivre();
