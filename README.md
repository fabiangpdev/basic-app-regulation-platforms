# Analizador de cumplimiento legal - Cloud Audit (demo)

Demo de una aplicación en Python/Flask que simula una auditoría legal para servicios en la nube.

Requisitos:
- Docker y Docker Compose (opcional)
- Python 3.11 (si se ejecuta localmente)

Ejecutar con Docker Compose:

```powershell
# construir y ejecutar
docker compose up --build
# abre http://localhost:5000
```

Ejecutar localmente con Python:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Descripción:
- Formulario con opciones sobre país, proveedor, ubicación de servidores, políticas de backup y controles técnicos.
- Botón "Evaluar cumplimiento" que envía la información y muestra un resultado: Cumple / Parcial / No cumple, con explicaciones.
- Archivo `app.py` contiene la lógica de evaluación simplificada.

Notas educativas:
- Esta es una herramienta de demostración y no constituye asesoramiento legal.
