# CAPTCHA CNN Predictor — Documentación

## ¿Qué hace?

Resuelve automáticamente CAPTCHAs de 6 caracteres, especificamente de la URL https://servicioscf.afip.gob.ar/publico/comprobantes/cae.aspx

Recibe una imagen del CAPTCHA codificada en **base64**, la preprocesa y devuelve un **string de 6 caracteres** con la predicción (letras minúsculas + dígitos).

---

## Integración con Automation Anywhere

### Paso 1 — Configurar el entorno en la máquina del bot

Asegurarse de que la máquina runner tenga:

- Python 3.13 instalado
- Los paquetes `tensorflow` y `pillow` instalados:

```bash
py -3.11 -m venv venv_captcha
venv_captcha\Scripts\activate
pip install tensorflow pillow
```

- La carpeta del módulo con los siguientes archivos:

```
cnnCaptchaCAE/
├── script.py
└── captcha_cnn_CAE.keras
```

---

### Paso 2 — Agregar el Python Script task en el bot

En Automation Anywhere, usar la acción **Run Script > Python Script** con el siguiente código:

```python
import sys
sys.path.insert(0, r"C:\ruta\a\cnnCaptchaCAE")

from script import predict_captcha

resultado = predict_captcha(inputs[0])
return_variables.append(resultado)
```

| Campo | Valor |
|---|---|
| **Input parameters** | Variable con el base64 del CAPTCHA |
| **Output variable** | Variable de salida, ej: `strCaptcha` |

---

### Paso 3 — Usar el resultado

El valor de `strCaptcha` contiene el string de 6 caracteres resuelto, listo para usarse con **Set Text** o **Keystrokes** sobre el campo del CAPTCHA.

---

### Notas

- El modelo aún esta en desarrollo y puede fallar. Se recomienda utilizar varios reintentos para que, en caso de que falle la primera vez, no se detenga la ejecución del Bot.