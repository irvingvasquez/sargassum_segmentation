# Evaluación test

Manifiesto: `/home/irving/projects/sargazo_dpt_large/dataset_manifest_v28_for_segmentation.json`
Carpeta: `/home/irving/projects/sargazo_dpt_large/predictions/dpt-large-intel-ade/42`
Imágenes comprobadas: 314

Global es el promedio sobre todas las imágenes. Por clase es el promedio sobre las imágenes que contienen esa clase. El macro no pondera por tamaño de clase.

## Global

| clase | n | IoU | F1 | Precisión | Recall | Accuracy |
|---|---:|---:|---:|---:|---:|---:|
| background | 314 | 0.420 | 0.500 | 0.584 | 0.490 | 0.975 |
| sand | 314 | 0.752 | 0.817 | 0.853 | 0.822 | 0.963 |
| vegetation | 314 | 0.806 | 0.858 | 0.851 | 0.884 | 0.987 |
| sky | 314 | 0.971 | 0.984 | 0.987 | 0.982 | 0.992 |
| person | 314 | 0.592 | 0.651 | 0.680 | 0.657 | 0.998 |
| sea | 314 | 0.871 | 0.921 | 0.926 | 0.930 | 0.974 |
| sargassum | 314 | 0.638 | 0.696 | 0.776 | 0.684 | 0.984 |
| macro | 7 | 0.722 | 0.775 | 0.808 | 0.778 | 0.982 |

## Por clase

| clase | n | IoU | F1 | Precisión | Recall | Accuracy |
|---|---:|---:|---:|---:|---:|---:|
| background | 299 | 0.408 | 0.491 | 0.579 | 0.482 | 0.976 |
| sand | 275 | 0.753 | 0.827 | 0.868 | 0.833 | 0.960 |
| vegetation | 181 | 0.702 | 0.792 | 0.780 | 0.837 | 0.978 |
| sky | 304 | 0.970 | 0.983 | 0.986 | 0.981 | 0.991 |
| person | 175 | 0.366 | 0.471 | 0.524 | 0.482 | 0.997 |
| sea | 310 | 0.872 | 0.923 | 0.928 | 0.933 | 0.974 |
| sargassum | 179 | 0.488 | 0.590 | 0.730 | 0.568 | 0.973 |
| macro | 7 | 0.651 | 0.725 | 0.771 | 0.731 | 0.978 |

