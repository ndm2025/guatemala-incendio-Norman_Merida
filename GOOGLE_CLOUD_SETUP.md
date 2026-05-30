# Google Cloud Console Setup - Earth Engine API

Ya tenés acceso al proyecto **incendios** (ID: `incendios-488801`) en Google Cloud Console. Ahora necesitás habilitar y configurar Earth Engine API.

---

## 🎯 Objetivo

Habilitar **Earth Engine API** para acceder a datos satelitales (Landsat, MODIS, Sentinel) desde Python.

---

## 📋 Pasos en Google Cloud Console

### 1. Habilitar Earth Engine API

Desde tu captura de pantalla, ya estás en **APIs y servicios habilitados**. Ahora:

1. **Buscá Earth Engine API**:
   - En la barra de búsqueda superior, escribí: `Earth Engine API`
   - O andá directo a: https://console.cloud.google.com/apis/library/earthengine.googleapis.com

2. **Seleccioná el proyecto correcto**:
   - Asegurate que arriba diga **incendios** (proyecto seleccionado)
   - Si no, hacé click en el selector de proyecto y elegí **incendios**

3. **Habilitá la API**:
   - Click en **"Earth Engine API"** (va a aparecer una card)
   - Click en botón azul **"HABILITAR"** (o "ENABLE")
   - Esperá 30-60 segundos mientras se habilita

4. **Verificá que está habilitada**:
   - Deberías ver "Earth Engine API" en tu lista de APIs habilitadas
   - Estado: **Habilitada** (verde)

---

### 2. Registrarte en Earth Engine (Autenticación de Usuario)

Earth Engine requiere registro separado (además de Google Cloud):

1. **Andá a Earth Engine**:
   - Abrí: https://signup.earthengine.google.com/

2. **Registrá tu proyecto**:
   - Click en **"Register a Noncommercial or Commercial Cloud project"**
   - Tipo de proyecto: **Noncommercial** (para uso académico)
   - Project type: **Academia & Research**
   - Organization: **Universidad Mariano Gálvez** (o tu universidad)
   - Project ID: **incendios-488801** (copiá del console)

3. **Completá el formulario**:
   - **Project name**: Guatemala Fire Detection System
   - **Description**: Academic research project for wildfire prediction using satellite imagery and machine learning
   - **Expected usage**: Low to medium (< 1TB processing per month)
   - Aceptá los términos de servicio

4. **Esperá aprobación** (usualmente 1-2 días):
   - Google te va a mandar un email de confirmación
   - Estado: **Pending** → **Approved**

---

### 3. Autenticar Earth Engine en tu máquina (DESPUÉS de aprobación)

Una vez que te aprueben el registro:

```bash
# Activar venv
source venv/bin/activate

# Instalar gcloud CLI (si no lo tenés)
# macOS:
brew install --cask google-cloud-sdk

# Inicializar gcloud
gcloud init

# Seleccionar proyecto incendios
gcloud config set project incendios-488801

# Autenticar Earth Engine
earthengine authenticate

# Esto va a abrir el browser, logueate con tu cuenta de Google
# Copiá el código de autorización que te dan
# Pegalo en la terminal
```

**Verificación**:
```python
import ee
ee.Initialize()  # Si no da error, estás autenticado OK
```

---

## 🚫 ALTERNATIVA: Usar Earth Engine SIN autenticación (SOLO para desarrollo local)

Si no querés esperar la aprobación de Earth Engine, podés:

1. **Comentar Earth Engine del requirements.txt** temporalmente
2. **Usar solo NASA FIRMS data** (que ya tenés con tu API key)
3. **Procesar con Pandas/GeoPandas** (sin Earth Engine)

Para el **MVP de 7 días**, Earth Engine NO es estrictamente necesario:
- NASA FIRMS data es suficiente para entrenar Random Forest
- Earth Engine se usaría para features adicionales (NDVI, precipitación, etc.)
- Eso es Phase 2+ (mejoras post-MVP)

---

## ✅ ¿Qué API necesitás AHORA para el MVP?

**SOLO NASA FIRMS** (que ya configuraste):
- ✅ MAP_KEY configurado en `.env`
- ✅ Script `download_firms_data.py` listo
- ✅ No requiere Google Cloud (es API de NASA directa)

**Earth Engine** es OPCIONAL para MVP:
- ❌ Requiere aprobación de Google (1-2 días)
- ❌ Autenticación adicional con gcloud
- ❌ Solo mejora features, no crítico

---

## 🎯 Recomendación: ARRANCAR SIN EARTH ENGINE

**Opción 1 - Fast Track (para cumplir deadline 7 días)**:
```bash
# Comentar Earth Engine del requirements.txt
# Usar SOLO NASA FIRMS data
# Entrenar modelo con features temporales + geoespaciales básicas
```

**Opción 2 - Full Setup (si tenés tiempo)**:
```bash
# Registrar Earth Engine hoy
# Esperar aprobación (1-2 días)
# Mientras tanto, trabajar con NASA FIRMS
# Cuando te aprueben, agregar features de Earth Engine
```

---

## 📞 Status Check

Después de habilitar Earth Engine API en Google Cloud:

```bash
# Verificar APIs habilitadas
gcloud services list --enabled --project=incendios-488801 | grep earth

# Debería mostrar:
# earthengine.googleapis.com  Earth Engine API
```

---

## 🚀 Next Steps AHORA (sin esperar Earth Engine)

Ya tenés todo configurado para arrancar:

```bash
# 1. Verificar setup
source venv/bin/activate
python scripts/setup_environment.py

# 2. Descargar NASA FIRMS data
python scripts/download_firms_data.py

# 3. Comenzar Phase 1
```

¿Querés arrancar YA con NASA data, o preferís esperar Earth Engine aprobación?
