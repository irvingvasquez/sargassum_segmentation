# Evaluación test

Manifiesto: `C:\Users\vagop\projects\sargazo_segmentation_v28\dataset_manifest_v28_for_segmentation.json`
Carpeta: `C:\Users\vagop\projects\sargazo_segmentation_v28\predictions\PAN\43\eval_masks`
Imágenes comprobadas: 314

Global es el promedio sobre todas las imágenes. Por clase es el promedio sobre las imágenes que contienen esa clase. El macro no pondera por tamaño de clase.

## Global

| clase | n | IoU | F1 | Precisión | Recall | Accuracy |
|---|---:|---:|---:|---:|---:|---:|
| background | 314 | 0.395 | 0.483 | 0.544 | 0.504 | 0.970 |
| sand | 314 | 0.711 | 0.781 | 0.829 | 0.780 | 0.961 |
| vegetation | 314 | 0.784 | 0.839 | 0.872 | 0.842 | 0.986 |
| sky | 314 | 0.961 | 0.976 | 0.980 | 0.974 | 0.988 |
| person | 314 | 0.561 | 0.616 | 0.673 | 0.614 | 0.998 |
| sea | 314 | 0.838 | 0.896 | 0.898 | 0.912 | 0.969 |
| sargassum | 314 | 0.569 | 0.626 | 0.711 | 0.618 | 0.983 |
| macro | 7 | 0.689 | 0.745 | 0.787 | 0.749 | 0.979 |

## Por clase

| clase | n | IoU | F1 | Precisión | Recall | Accuracy |
|---|---:|---:|---:|---:|---:|---:|
| background | 299 | 0.385 | 0.477 | 0.542 | 0.499 | 0.970 |
| sand | 275 | 0.729 | 0.808 | 0.863 | 0.807 | 0.957 |
| vegetation | 181 | 0.669 | 0.765 | 0.823 | 0.771 | 0.976 |
| sky | 304 | 0.963 | 0.978 | 0.983 | 0.977 | 0.990 |
| person | 175 | 0.321 | 0.420 | 0.521 | 0.415 | 0.996 |
| sea | 310 | 0.846 | 0.904 | 0.907 | 0.921 | 0.969 |
| sargassum | 179 | 0.462 | 0.563 | 0.710 | 0.549 | 0.971 |
| macro | 7 | 0.625 | 0.702 | 0.764 | 0.705 | 0.975 |

