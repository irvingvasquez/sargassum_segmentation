# Evaluación test

Manifiesto: `/home/irving/projects/sargazo_dpt_large/dataset_manifest_v28_for_segmentation.json`
Carpeta: `/home/irving/projects/sargazo_dpt_large/predictions/yolo26l-sem`
Imágenes comprobadas: 314

Global es el promedio sobre todas las imágenes. Por clase es el promedio sobre las imágenes que contienen esa clase. El macro no pondera por tamaño de clase.

## Global

| clase | n | IoU | F1 | Precisión | Recall | Accuracy |
|---|---:|---:|---:|---:|---:|---:|
| background | 314 | 0.448 | 0.533 | 0.591 | 0.547 | 0.976 |
| sand | 314 | 0.733 | 0.798 | 0.851 | 0.785 | 0.962 |
| vegetation | 314 | 0.803 | 0.853 | 0.871 | 0.857 | 0.988 |
| sky | 314 | 0.965 | 0.977 | 0.985 | 0.974 | 0.990 |
| person | 314 | 0.629 | 0.692 | 0.742 | 0.691 | 0.998 |
| sea | 314 | 0.860 | 0.910 | 0.907 | 0.931 | 0.969 |
| sargassum | 314 | 0.558 | 0.619 | 0.707 | 0.611 | 0.983 |
| macro | 7 | 0.714 | 0.769 | 0.808 | 0.771 | 0.981 |

## Por clase

| clase | n | IoU | F1 | Precisión | Recall | Accuracy |
|---|---:|---:|---:|---:|---:|---:|
| background | 299 | 0.444 | 0.533 | 0.594 | 0.548 | 0.974 |
| sand | 275 | 0.754 | 0.827 | 0.888 | 0.812 | 0.959 |
| vegetation | 181 | 0.719 | 0.806 | 0.838 | 0.813 | 0.980 |
| sky | 304 | 0.967 | 0.979 | 0.988 | 0.976 | 0.990 |
| person | 175 | 0.483 | 0.597 | 0.685 | 0.593 | 0.997 |
| sea | 310 | 0.867 | 0.919 | 0.916 | 0.940 | 0.969 |
| sargassum | 179 | 0.494 | 0.599 | 0.755 | 0.585 | 0.972 |
| macro | 7 | 0.675 | 0.752 | 0.809 | 0.753 | 0.977 |

