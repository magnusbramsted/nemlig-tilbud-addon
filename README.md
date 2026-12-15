# Husbillede

Blender-renders af huset til husbilledet på Home Assistant-dashboardet.
Denne gren er adskilt fra add-on'et og indeholder kun billeder.

- `forside_*` / `have_*`: forsiden (med carport) og bagsiden, set i øjenhøjde og i samme målestok, med hegnet mod naboerne i begge sider. Forsiden findes også med Teslaen i carporten (`forside_bil_*`).
- `*_dag.webp` / `*_nat.webp`: huset om dagen og om natten med slukket lys (gennemsigtig himmel)
- `*_lys_<rum>.webp`: lyset fra hvert rum, spot eller carporten, lægges ovenpå med additiv blanding. Lagene er beskåret til det område, lyset rammer; placeringen står i kortet.

## Kreditering

Bilen bygger på "Tesla 2018 Model 3" (https://sketchfab.com/3d-models/tesla-2018-model-3-5ef9b845aaf44203b6d04e2c677e444f) af Ameer Studio (https://sketchfab.com/uchiha.321abc), licenseret under CC BY 4.0 (http://creativecommons.org/licenses/by/4.0/). Farver og materialer er ændret, og modellen er placeret i en scene.
