# Node.js

## Les supports du cours (dossier `Leçons`)

1. [Introduction à Node.js](Leçons/01_Nodejs_Introduction.pdf)
2. [Asynchrone et modules natifs](Leçons/02_Nodejs_Asynchrone_Modules_Natifs.pdf)
3. [Express](Leçons/03_Express.pdf)
4. [Exercice Boutique : export / import](Leçons/Enonce_Boutique_modules_export_import.pdf)

## Mes dossiers

| Dossier | Contenu | État |
|---|---|---|
| `intro2` | Modules : `export` / `import` (carre, mini, sumArray) | `sumArray` à terminer dans `sum.js` |
| `server` | Serveur HTTP natif (`http.createServer`) | Code du formateur |
| `api-produits` | API REST avec Express ([consigne](api-produits/consigne.md)) | Étape 0 faite, étapes 1 à 6 à faire |
| `produits` | API Produits avec un Router (`routes/`) | Correction du formateur |
| `async` | Promesses et `async` / `await` (chercherLivre) | Code du formateur, à tester |
| `films` | Express + MySQL (`models/`, `controllers/`, `routes/`) | Code du formateur ; il faut la base `dic_film` |

## Lancer un projet

```
cd NODE\api-produits
npm install
node --watch app.js
```

Puis ouvrir http://127.0.0.1:4000 dans le navigateur.

## Plan de rattrapage

1. Terminer `sumArray` dans `intro2/sum.js`.
2. Relire le support Express (PDF 3) : routes, `req`, `res`.
3. Faire API Produits, une étape à la fois.
4. Plus tard : poids idéal et touche clavier (JavaScript, dossier `evenements`).
