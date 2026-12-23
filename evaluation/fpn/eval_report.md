# Evaluación test

Manifiesto: `C:\Users\vagop\projects\sargazo_segmentation_v28\dataset_manifest_v28_for_segmentation.json`
Carpeta: `C:\Users\vagop\projects\sargazo_segmentation_v28\predictions\FPN\44\eval_masks`
Imágenes comprobadas: 314

Global es el promedio sobre todas las imágenes. Por clase es el promedio sobre las imágenes que contienen esa clase. El macro no pondera por tamaño de clase.

## Global

| clase | n | IoU | F1 | Precisión | Recall | Accuracy |
|---|---:|---:|---:|---:|---:|---:|
| background | 314 | 0.402 | 0.485 | 0.572 | 0.477 | 0.973 |
| sand | 314 | 0.708 | 0.778 | 0.818 | 0.778 | 0.960 |
| vegetation | 314 | 0.786 | 0.840 | 0.850 | 0.858 | 0.987 |
| sky | 314 | 0.968 | 0.982 | 0.984 | 0.981 | 0.991 |
| person | 314 | 0.553 | 0.616 | 0.644 | 0.629 | 0.998 |
| sea | 314 | 0.841 | 0.898 | 0.894 | 0.918 | 0.968 |
| sargassum | 314 | 0.578 | 0.636 | 0.714 | 0.627 | 0.982 |
| macro | 7 | 0.691 | 0.748 | 0.782 | 0.752 | 0.980 |

## Por clase

| clase | n | IoU | F1 | Precisión | Recall | Accuracy |
|---|---:|---:|---:|---:|---:|---:|
| background | 299 | 0.382 | 0.469 | 0.561 | 0.460 | 0.973 |
| sand | 275 | 0.736 | 0.816 | 0.861 | 0.815 | 0.957 |
| vegetation | 181 | 0.689 | 0.784 | 0.800 | 0.814 | 0.977 |
| sky | 304 | 0.967 | 0.981 | 0.983 | 0.981 | 0.990 |
| person | 175 | 0.353 | 0.465 | 0.515 | 0.488 | 0.996 |
| sea | 310 | 0.849 | 0.907 | 0.903 | 0.927 | 0.968 |
| sargassum | 179 | 0.466 | 0.568 | 0.705 | 0.552 | 0.970 |
| macro | 7 | 0.635 | 0.713 | 0.761 | 0.720 | 0.976 |

