# Evaluación test

Manifiesto: `/home/irving/projects/sargazo_dpt_large/dataset_manifest_v28_for_segmentation.json`
Carpeta: `/home/irving/projects/sargazo_dpt_large/predictions/dpt-large/42`
Imágenes comprobadas: 314

Global es el promedio sobre todas las imágenes. Por clase es el promedio sobre las imágenes que contienen esa clase. El macro no pondera por tamaño de clase.

## Global

| clase | n | IoU | F1 | Precisión | Recall | Accuracy |
|---|---:|---:|---:|---:|---:|---:|
| background | 314 | 0.437 | 0.522 | 0.550 | 0.546 | 0.976 |
| sand | 314 | 0.740 | 0.808 | 0.844 | 0.804 | 0.965 |
| vegetation | 314 | 0.803 | 0.855 | 0.877 | 0.851 | 0.987 |
| sky | 314 | 0.970 | 0.983 | 0.986 | 0.981 | 0.991 |
| person | 314 | 0.584 | 0.645 | 0.672 | 0.660 | 0.998 |
| sea | 314 | 0.865 | 0.919 | 0.911 | 0.938 | 0.974 |
| sargassum | 314 | 0.617 | 0.676 | 0.733 | 0.674 | 0.984 |
| macro | 7 | 0.717 | 0.773 | 0.796 | 0.779 | 0.982 |

## Por clase

| clase | n | IoU | F1 | Precisión | Recall | Accuracy |
|---|---:|---:|---:|---:|---:|---:|
| background | 299 | 0.426 | 0.515 | 0.545 | 0.540 | 0.975 |
| sand | 275 | 0.754 | 0.832 | 0.873 | 0.827 | 0.962 |
| vegetation | 181 | 0.691 | 0.782 | 0.819 | 0.774 | 0.978 |
| sky | 304 | 0.969 | 0.982 | 0.986 | 0.980 | 0.991 |
| person | 175 | 0.374 | 0.484 | 0.531 | 0.509 | 0.996 |
| sea | 310 | 0.866 | 0.921 | 0.913 | 0.941 | 0.974 |
| sargassum | 179 | 0.501 | 0.606 | 0.706 | 0.602 | 0.974 |
| macro | 7 | 0.654 | 0.732 | 0.768 | 0.739 | 0.979 |

