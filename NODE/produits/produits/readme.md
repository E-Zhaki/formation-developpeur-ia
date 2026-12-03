# API Produits : une API REST avec Express

## Objectifs

* Créer une API REST avec Express.
* Associer chaque action à la bonne méthode HTTP : GET, POST, PUT, DELETE.
* Lire les paramètres de route (`req.params`), les paramètres de requête (`req.query`) et le corps de la requête (`req.body`).
* Renvoyer le bon code de statut : 200, 201, 400, 404.

## Contexte

Une boutique veut gérer son catalogue à distance. Tu vas écrire l'API qui permet de lister, chercher, créer, modifier et supprimer des produits. Les produits sont stockés en mémoire, dans le tableau `produits` du fichier `produits.js`.

Chaque produit a la forme suivante :

    { id: 1, libelle: "Clavier", prix: 45, stock: 12, categorie: "informatique" }

## Structure demandée

    api-produits/
    ├── package.json      (avec "type": "module")
    ├── produits.js       (le tableau des produits, fourni)
    └── app.js            (le serveur Express)

## Étape 0 : préparer le projet

Dans le dossier `api-produits` :

    npm init -y
    npm install express

Ajoute `"type": "module"` dans `package.json`, puis lance le serveur sur le port **4000** :

    node --watch app.js

L'option `--watch` redémarre le serveur à chaque modification du fichier.

## Étape 1 : lire les produits

| Méthode | Route | Rôle | Réponse |
|---|---|---|---|
| GET | `/produits` | tous les produits | 200 |
| GET | `/produits/:id` | un produit par son id | 200, ou 404 s'il n'existe pas |

Rappel : `req.params.id` est une **chaîne**. Convertis-le en nombre avant de le comparer.

## Étape 2 : créer, modifier, supprimer

| Méthode | Route | Rôle | Réponse |
|---|---|---|---|
| POST | `/produits` | créer un produit à partir du body | 201 et le produit créé |
| PUT | `/produits/:id` | remplacer un produit | 200 et le produit modifié, ou 404 |
| DELETE | `/produits/:id` | supprimer un produit | 200 et un message, ou 404 |

Règles :

* Le nouvel id vaut le plus grand id existant + 1.
* Le `stock` est facultatif : s'il n'est pas envoyé, il vaut 0.
* N'oublie pas `app.use(express.json())`, sinon `req.body` est `undefined`.

## Étape 3 : valider les données

Avant de créer ou de modifier un produit, vérifie les données reçues. En cas d'erreur, réponds **400** avec un message :

* le `libelle` est obligatoire ;
* le `prix` est un nombre positif ;
* le `stock`, s'il est fourni, est un entier positif ;
* la `categorie` est obligatoire.

Écris cette vérification **une seule fois**, dans une fonction `validerProduit`, utilisée par POST et par PUT.

## Étape 4 : filtrer avec les paramètres de requête

La route `GET /produits` accepte des filtres facultatifs, qui peuvent se combiner :

| Appel | Résultat attendu |
|---|---|
| `/produits?categorie=mobilier` | les produits de cette catégorie, sans tenir compte des majuscules |
| `/produits?min=10&max=100` | les produits dont le prix est entre 10 et 100 € inclus |
| `/produits?categorie=informatique&max=100` | les deux filtres à la fois |
| `/produits?categorie=jardin` | 200 et une liste vide (ce n'est pas une erreur) |

La réponse contient le nombre de produits, la somme de leurs prix et la liste :

    { "total": 264, "nbProduits": 2, "produits": [ ... ] }

## Étape 5 : deux routes avancées

| Méthode | Route | Rôle |
|---|---|---|
| GET | `/produits/moins-chers` | les produits dont le prix est inférieur au prix moyen, avec la moyenne |
| DELETE | `/produits?min=100&max=500` | supprime tous les produits dont le prix est dans l'intervalle |

Attention :

* Déclare `/produits/moins-chers` **avant** `/produits/:id`. Sinon, Express prendra « moins-chers » pour un id.
* `DELETE /produits` **sans aucun filtre** doit être refusé (400) : il viderait toute la boutique.
* La réponse du DELETE indique les noms des produits supprimés et le nombre de produits restants.

## Étape 6 : tester avec Postman

Teste chaque route avec Postman ou Thunder Client. Pour POST et PUT, envoie le body en **raw** au format **JSON** :

    { "libelle": "Agrafeuse", "prix": 12, "categorie": "papeterie" }

Vérifie à chaque fois le **code de statut** de la réponse, et pas seulement son contenu. Pense aussi aux cas d'erreur : un id inexistant, un prix négatif, une catégorie manquante.



