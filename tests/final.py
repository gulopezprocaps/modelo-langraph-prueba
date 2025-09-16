"""Prueba integral (placeholder).

Ejecuta extracción sobre archivos de ejemplo y verifica que se generen JSON.
"""

from __future__ import annotations
import os
from extractor.config.container import build_service
from extractor.llm.prompts import build_structuring_prompt


def main():
    svc = build_service(use_llm=False)
    samples_dir = os.path.join(os.path.dirname(__file__), "..", "tmp_files")
    samples_dir = os.path.abspath(samples_dir)
    out = os.path.join(samples_dir, "out")
    os.makedirs(out, exist_ok=True)
    # Coloca archivos de prueba en tmp_files/ para probar manualmente
    for name in os.listdir(samples_dir):
        if name.lower().endswith((".docx", ".xlsx", ".pdf")):
            path = os.path.join(samples_dir, name)
            print("Procesando:", path)
            print(svc.extract(path, out, build_prompt=build_structuring_prompt, use_llm=False))


if __name__ == "__main__":
    main()

