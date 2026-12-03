import { Router } from "express";
import {
  artiste,
  creer,
  listeArtistes,
} from "../controllers/artiste.controller.js";

const router = Router();

router.get("/", listeArtistes);
router.get("/:id", artiste);
router.post("/", creer);

export default router;
