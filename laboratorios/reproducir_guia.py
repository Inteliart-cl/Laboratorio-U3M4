"""Ejecutar desde cualquier carpeta con las dependencias del repositorio."""
from pathlib import Path
import os
import sys
import subprocess
import platform
from importlib.metadata import version
import pandas as pd
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

root = Path(__file__).resolve().parents[1]
evidence = root / "evidencias"
evidence.mkdir(exist_ok=True)
env = dict(os.environ, PYTHONIOENCODING="utf-8", OMP_NUM_THREADS="1")
for script in sorted((root / "laboratorios").glob("lab[0-9][0-9]_*.py")):
    output = subprocess.check_output([sys.executable, str(script)], cwd=root, env=env, encoding="utf-8")
    (evidence / (script.stem + ".txt")).write_text(output, encoding="utf-8")
    print(output)

data = pd.read_csv(root / "datos/pedidos.csv")
X, _, y, _ = train_test_split(data.drop(columns="retraso"), data.retraso, test_size=.25,
                              stratify=data.retraso, random_state=42)
cv = StratifiedKFold(4, shuffle=True, random_state=42)
rows = []
for c, weight in [(1, None), (.1, None), (.1, "balanced")]:
    estimator = make_pipeline(StandardScaler(), LogisticRegression(C=c, class_weight=weight, max_iter=1000))
    scores = cross_val_score(estimator, X, y, cv=cv, scoring="f1")
    rows.append(dict(C=c, pesos=weight or "uniformes", F1_medio=scores.mean(),
                     **{f"pliegue_{i}": v for i,v in enumerate(scores,1)}))
table = pd.DataFrame(rows).round(4)
table.to_csv(root / "resultados/integracion_comparacion_cv.csv", index=False)
print(table.to_string(index=False))
(evidence / "versiones.txt").write_text("Python " + platform.python_version() + "\n" +
    "\n".join(f"{p} {version(p)}" for p in ("numpy","pandas","scikit-learn")), encoding="utf-8")
