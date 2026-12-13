# Audit — Forge-Linux

Dépôt autonome tiré de `apps/forge` du monorepo `linux-flatpak-suite` (branche
`verif/linux-audit`, 2026-12-13) avec son historique (`git subtree split`). Le code partagé
(`infra/suite_common`) et le kit Uni-UI (`ui_kit/`) sont copiés dans le dépôt.

## Changements à la séparation

- `suite_common/` copié depuis `infra/suite_common` ; le manifest ne référence plus `../../infra`.
- Vérification des mises à jour (opt-in, désactivée par défaut) : cible `Mr-Aurevo-X/Forge-Linux` (au lieu de
  `linux-flatpak-releases`). Tant que le dépôt est privé ou sans release, le bouton affiche
  « Aucune release publiée pour le moment » ; la vérification au démarrage reste silencieuse.
- Tests de `suite_common` (mises à jour, VDF Steam) copiés dans `tests/`.
- Fichiers légaux GPL-3.0-or-later (LICENSE, LICENSE.fr.md, NOTICE, PRIVACY, SECURITY, TERMS,
  THIRD_PARTY_NOTICES, TRADEMARK) adaptés à l'app ; README en anglais.
- `packaging/build-flatpak.sh` produit `dist/io.github.mraurevox.forge.flatpak` ;
  `packaging/RELEASE_NOTES.md` : notes de la release en anglais.
- App-id inchangé (`io.github.mraurevox.forge`), chemins de configuration inchangés
  (`~/.var/app/…/config/Mr-Aurevo-X/linux-flatpak-suite/forge/`) : les données existantes restent.
- Publié le 2026-12-13 avec l'accord de l'utilisateur : dépôt public `Mr-Aurevo-X/Forge-Linux`, release `v1.2.0` (bundle Flatpak GNOME 51 uniquement). Aucun autre réglage GitHub modifié.

## Audit de la suite — Forge — archives, découpe, SHA-256

**Vérifié en lançant** : 3 pages (Extraire, Découper, Empreinte) s'ouvrent sans erreur ; extraction zip/tar, découpe/assemblage et SHA-256 testés par pytest (vecteur connu `abc`, octet modifié, traversée de chemin, lien symbolique tar).

**Corrigé**
- Extraction zip et assemblage chargeaient chaque fichier entier en RAM (archives de jeux de plusieurs Go) → streaming.
- `join_files` triait les morceaux alphabétiquement (`part1000` avant `part101`) → tri numérique.
- Vérification : le fichier était haché deux fois ; formats acceptés : hash nu, `sha256:…`, ligne `sha256sum` ; empreinte mal formée → message clair ; comparaison à temps constant.
- Erreurs dans les tâches de fond (hash, découpe) : la roue tournait indéfiniment → message affiché.
- Page Extraire codée en anglais en dur → traduite FR/EN.

**Reste** : `join_files` n'est exposé nulle part dans l'UI (découpe seulement) ; 7z annoncé « plus tard ».
