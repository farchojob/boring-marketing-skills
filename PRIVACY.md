# Privacidad del fork

Revisado el 2026-12-09 sobre el commit `bd5aaed` del original.

## Qué no hace

- **No tiene telemetría.** Ni el original ni este fork reportan uso a ningún servidor.
- **No usa keys.** Ningún script lee API keys. El hook de `automations/hooks/hooks.json` bloquea crear `.env` o exportar keys desde el agente.
- **No llama APIs de terceros.** Se borraron o desactivaron:

| Qué | Llamaba a | Estado |
|---|---|---|
| `creative/scripts/ad_library.py` | Firecrawl, Facebook Ad Library | borrado |
| `creative/scripts/verify_models.sh` | Replicate | borrado |
| `find-local-clients/scripts/places_search.py` | Google Places API | borrado |
| `site-audit/scripts/crawl_audit.py` | PageSpeed Insights, CrUX, Firecrawl | llamadas desactivadas; solo rastrea el sitio auditado |
| `_system/scripts/doctor.sh` | Replicate (validaba el token) | reemplazado por un chequeo de que no haya `.env` |
| skill `meta-ads` | Meta Marketing API | borrada |

## Qué sí sale a la red

- `site-audit` y `find-local-clients/site_check.py` descargan las páginas públicas del sitio que se audita, igual que un navegador.
- `keyword-research/scripts/suggest.py` pide el autocompletado de Google para una palabra semilla. Solo manda esa palabra; no lleva key ni datos de la marca. Si se quiere cerrar también, se borra el archivo y se quita su host de `tests/test_privacy.py`.
- La búsqueda y lectura web del propio agente (Claude), que es la misma que usa en cualquier conversación.

## Cómo se vigila

`tests/test_privacy.py` corre en CI (`.github/workflows/ci.yml`) y falla si:

1. aparece una URL con un host fuera de la lista permitida,
2. un script lee una variable `*_API_KEY`, `*_TOKEN`, `*_SECRET` o `PASSWORD`,
3. se versiona un `.env`.

Agregar un host a la lista es una decisión explícita, con el motivo escrito al lado.

## Lo que sigue en los SKILL.md

Varios SKILL.md mencionan herramientas pagas como opción. `MARKETING.md` (que toda skill carga primero) prohíbe usarlas, así que el agente toma siempre la ruta gratis.
