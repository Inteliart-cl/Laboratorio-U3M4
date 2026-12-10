"""Compara máscaras circulares desplazadas para la Actividad 3."""

import argparse
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--radio', type=int, choices=(25, 20), default=25)
    parser.add_argument('--sin-mostrar', action='store_true',
                        help='Guarda la figura sin abrir una ventana.')
    args = parser.parse_args()
    if args.sin_mostrar:
        matplotlib.use('Agg')
    import matplotlib.pyplot as plt

    resultados = Path(__file__).resolve().parents[1] / 'resultados'
    resultados.mkdir(parents=True, exist_ok=True)
    sufijo = '_radio20' if args.radio == 20 else ''
    desplazamientos = (0, 4, 12, 24)
    y, x = np.ogrid[:100, :100]
    real = (x - 48) ** 2 + (y - 50) ** 2 <= 25 ** 2

    filas = []
    fig, axs = plt.subplots(2, 4, figsize=(10, 5))
    for j, d in enumerate(desplazamientos):
        pred = (x - (48 + d)) ** 2 + (y - 50) ** 2 <= args.radio ** 2
        interseccion = np.logical_and(real, pred).sum()
        union = np.logical_or(real, pred).sum()
        iou = interseccion / union
        dice = 2 * interseccion / (real.sum() + pred.sum())
        filas.append({'desplazamiento': d, 'IoU': round(iou, 3), 'Dice': round(dice, 3)})

        axs[0, j].imshow(real, cmap='gray', vmin=0, vmax=1)
        axs[0, j].set_title('Real')
        axs[1, j].imshow(pred, cmap='gray', vmin=0, vmax=1)
        axs[1, j].set_title(f'Predicción a {d} px')
        for ax in axs[:, j]:
            ax.axis('off')

    tabla = pd.DataFrame(filas)
    print(tabla.to_string(index=False))
    tabla.to_csv(resultados / f'segmentacion_experimento{sufijo}.csv', index=False)
    fig.suptitle(f'Máscaras de 100 × 100 px\nRadio real 25 px y radio predicho {args.radio} px')
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    fig.savefig(resultados / f'mascaras_act3{sufijo}.png', dpi=150)
    if not args.sin_mostrar:
        plt.show()
    plt.close(fig)


if __name__ == '__main__':
    main()
