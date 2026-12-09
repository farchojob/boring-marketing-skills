# Farcholabs Marketing

Fork privado de [boring-marketing-skills](https://github.com/boringmarketer/boring-marketing-skills) (MIT, James Dickerson) adaptado a los productos de Farcholabs LLC: TT Lossbeater, SliceStats, OmniClinic y el sitio madre farcholabs.com.

Qué cambia frente al original:

- **Sin APIs de terceros ni keys.** Se quitaron los scripts que llamaban a Firecrawl, Replicate, Facebook Ad Library y Google Places; `site-audit` ya no llama a PageSpeed ni a CrUX. Ver [PRIVACY.md](PRIVACY.md).
- **Sin el pack de negocio local.** Fuera `google-business-profile`, `local-seo-plan`, `service-area-pages`, `reviews`, `google-ads-tracking`, `ads-incrementality-check`, `meta-ads` y `speed-to-lead`.
- **Una carpeta por producto** en `brands/`, con reglas propias que mandan sobre las skills. El hook impide escribir en la carpeta de otro producto.
- **Guardia en CI** (`tests/test_privacy.py`): falla si aparece un host nuevo, un script que lea keys o un `.env` en el repo.

## Uso

```bash
echo slicestats > brands/active     # producto con el que se trabaja
```

Luego `/start-here`, `/site-audit`, `/programmatic-seo`, etc. Cada skill lee primero `MARKETING.md` (reglas de toda la casa) y `brands/<producto>/preferences.md` (reglas del producto).

## Las skills (24)

### Base
| Skill | Qué hace |
|---|---|
| `start-here` | Reads the business (yours or a client's), writes the brand files, and routes you to the next skill |
| `brand-voice` | Pulls the voice from the site and reviews so every page and post sounds like the business |
| `positioning-angles` | Finds the angle and the offer that make them the obvious call |
| `audience-research` | Reads reviews, forums and competitors for the words customers actually use |
| `competitive-intel` | Sizes up the rivals that show up first, including what their customers complain about |

### Que nos encuentren
| Skill | Qué hace |
|---|---|
| `ai-search` | Checks whether ChatGPT, Perplexity and Google's AI name the business, and what to fix if they don't |
| `site-audit` | Crawls the site like Google and the AI crawlers do and ranks the few technical fixes that stop it being found |
| `keyword-research` | Maps what people search, from free autocomplete data, as topics instead of a 5,000-row list |
| `seo-content` | Writes the articles and guides that answer those searches |
| `programmatic-seo` | Builds many pages from one template and a data set, without thin pages |

### Que nos elijan
| Skill | Qué hace |
|---|---|
| `first-screen-check` | Looks at the site on a phone the way a customer does: is the number, the promise and the proof on the first screen? |
| `landing-page` | Builds a page for one service and one offer, phone first |
| `direct-response-copy` | Writes headlines, offers and pages that get the call |
| `lead-magnet` | Makes the checklist, quote calculator or guide people trade an email for |

### Anuncios
| Skill | Qué hace |
|---|---|
| `paid-ads` | Writes Google and Meta ads and the test plan for them |
| `creative` | Escribe briefs y prompts para imágenes y video de anuncios (sin generar nada por API) |

### Que vuelvan
| Skill | Qué hace |
|---|---|
| `email-sequences` | Writes the welcome, quote follow-up, review ask and seasonal emails |
| `newsletter` | Plans and writes a newsletter people open |
| `performance-review` | Reads the numbers each month and says what to keep, cut and test |

### Clientes B2B (OmniClinic)
| Skill | Qué hace |
|---|---|
| `find-local-clients` | OmniClinic: elige una especialidad y una ciudad y ordena las clínicas que más pacientes pierden (búsqueda web propia, sin Google Places API) |
| `pitch-the-fix` | OmniClinic: un correo corto por clínica sobre una sola cosa rota y cómo la resuelve OmniClinic |

### Contenido
| Skill | Qué hace |
|---|---|
| `social-content` | Writes posts from your own best posts, not generic hooks |
| `long-form-article` | Plans and drafts a long guide with real numbers and named sources |
| `content-atomizer` | Turns one piece into posts for every platform |

## Licencia

MIT. Copyright del código original: James Dickerson. Ver [LICENSE](LICENSE).
