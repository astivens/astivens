# GitHub Profile Personalization — notas

## Objetivo
Personalizar el perfil publico de GitHub de `astivens` (Anuar Sierra).

## Estado: COMPLETADO Y VERIFICADO

## Perfil de usuario
- name: Anuar Sierra
- bio (149/160 chars): Ingeniero de sistemas. Redes, automatización de infraestructura e integración de sistemas heterogéneos. Rust, C++, TypeScript, Python, Linux, Docker.
- company / location / blog / twitter: vacios (a proposito, perfil minimalista)

## Repo de perfil
- astivens/astivens (publico, main, MIT)
- README minimalista: 93 lineas, 3928 bytes, solo Markdown (sin HTML, sin badges)
- Commits con email real: anuar.sierra.dev@gmail.com

## Repos destacados (featured) — 6
- Simulador-de-creaci-n-de-galaxias, AnalisisNBA, TLLBDA, TempoSageMovil, GitTeamII, MiniClassBDF

## Repos publicos con descripcion + topics (10 repos publicos)
GitTeamII (Rust), TempoSageMovil (Dart/Flutter), TLLBDA (SQL/Trino/Docker),
SmartDinningRoom (JS/TS), MiniClassBDF (Trino/PostgreSQL/MySQL/MongoDB),
RedRBF (Python ML), Garzon (HTML), AnalisisNBA (Python/Streamlit/ML),
Simulador-de-creaci-n-de-galaxias (C++/OpenGL/ComputeShaders)

## Profile card (readmefetch) — IMPLEMENTADO
- Herramienta: aurelioochoa/readmefetch v0.2.0 (MIT), instalada via uv en venv
- Config: readmefetch.toml (dark) + readmefetch-light.toml (light)
- Output: readmefetch.svg + readmefetch-light.svg, ambos AUTOHOSPEDADOS en el repo
- Badges propios: assets/badges/github.svg, assets/badges/email.svg
- Workflow: .github/workflows/readmefetch.yml — cron diario 06:17 UTC, contents:write
- Verificado: run en CI = success, bot commiteo el refresh (539d812)
- Concurrencia: dos runs simultaneos provocaban race en el push de refs.
  Fix: retry con backoff (5 intentos) + `git pull --rebase --autostash`.
  Verificado con 2 runs simultaneos = ambos success.
  Ojo: al trabajar local con este repo, el bot commitea en origin/main.
  Usar `git pull --rebase origin main --autostash` antes de pushear.
- Iconos: solo usar los que existen en `readmefetch icons <nombre>`. NO existen:
  building_construction, plunger, satellite, package_manager, octocat. Usar en su lugar:
  briefcase, plug, globe, database, gear, package, mark-github, cpu, tools
- Los valores de `readmefetch init` son SUPUESTOS (Go, neovim, Host: Earth).
  Siempre reescribir la config con datos reales.

## CACHE DE IMAGENES EN GITHUB — IMPORTA
- GitHub sirve las imagenes del README via su proxy (camo), que cachea por URL.
- Un `?v=N` en el src NO alcanza: en la redireccion de /raw/ a
  raw.githubusercontent.com el query param SE PIERDE. Verificado con curl -I.
- La unica forma fiable de forzar imagen nueva es VERSIONAR EL NOMBRE DEL ARCHIVO:
  assets/cards/punchcard-v6.svg. El workflow bumpea la version y actualiza el README.
- Por eso los archivos se llaman profile-v6.svg, langs-v6.svg, punchcard-v6.svg.
- El HTML de la pagina se cachea tambien: usar cache-buster al verificar.
- Con el versionado no hace falta hard refresh: la URL es nueva, no hay cache previo.
- GOTCHA CRITICO: el sed de versionado debe ser IDEMPOTENTE. La primera regex
  (assets/cards/(profile|langs|punchcard)(\.svg\?v=[0-9]+)?) solo matcheaba el
  nombre plano o con ?v=, asi que al segundo run NO matcheaba el archivo ya
  versionado y le pegaba otro sufijo encima: profile-v6.svg-v5.svg-v4.svg.
  Patron correcto: assets/cards/(profile|langs|punchcard)[^"']*\.svg
  (matchea cualquier version y reemplaza todo el sufijo).
  SIEMPRE probar con dos pasadas antes de commitear el workflow.

## Selected work — TABLA (no cards)
- Tabla Markdown: Proyecto | Qué hace | Stack. 6 proyectos, una linea cada uno.
- Se descarto la card 'top-repos' de Github-Studio: corta las descripciones y
  limita a 6 repos, pierde informacion frente al Markdown.
- El skyline 3D se elimino: no comunicaba nada sobre el trabajo. El punch card
  si (ritmo horario real).

## NO ENLAZAR REPOS DE TERCEROS
- El usuario pidió eliminar la seccion "$ cat ~/.contribuciones" con los repos
  de terceros (KomCB/*, Dalan3010/ParcialP3, AmbUxx/*). Motivo: enlazar coursework
  o labs ajenos vincula el perfil a proyectos que no son suyos.
- Se elimino tambien el tile EXTERNAL de la telemetry y la linea MERGE de la
  man-page (merge rate de PRs de terceros).
- El tile EXTERNAL se reemplazo por LANGS (12 lenguajes distintos en tus repos).
- La GraphQL query del script ya no pide repositoriesContributedTo.
- Regla: las stats muestran volumen de trabajo propio, no nombres de terceros.

## STATS: INCLUYEN PUBLICOS Y PRIVADOS
- Github-Studio tiene privacy:PUBLIC hardcodeado en REPO_ARGS. No hay parametro
  para incluir privados. count_private esta en la lista IGNORED.
- Solucion: el script make_telemetry.py consulta la GraphQL API directamente con
  el PAT (scope repo), que SI ve los repos privados.
- El PAT se pasa como secret CARD_TOKEN (el token del runner NO alcanza).
- Datos actuales: 31 repos = 10 publicos + 21 privados, 509 commits, 50 PRs,
  44 mergeados, 6 repos de terceros.
- La card muestra el desglose publico/privado con dos barras de progreso.
- El SNAKE no puede incluir privados: usa el contribution calendar de GitHub,
  que es publico por definicion.
- El readmefetch tampoco: su API consulta repos publicos.

## TELEMETRY SVG (estilo btop) — propio, autohospedado
- scripts/make_telemetry.py genera telemetry.svg (880x336) con:
  borde doble, title bar con traffic lights, 4 tiles de metricas (COMMITS, PRS,
  REPOS, EXTERNAL) y barras de progreso con caracteres █░ por lenguaje.
- Paleta: exactamente la de readmefetch.svg (GitHub Dark): bg #0d1117, panel
  #161b22, fg #f0f6fc, muted #8b949e, accents #58a6ff/#3fb950/#d29922.
- Light/dark: CSS vars + @media (prefers-color-scheme:light). rsvg-convert NO
  soporta media queries (siempre muestra dark), pero GitHub los renderiza en el
  navegador y si funciona.
- GOTCHA: el caracter █ ocupa ~8.4px a font-size 12. Calcular la barra como
  pct/100*px da barras 3x mas largas que el canvas. Usar chars = px / 8.4.
- Los porcentajes de lenguaje vienen de Github-Studio (bytes de codigo real).
  NO usar diskUsage de la API: da JavaScript 71% por node_modules.
- Workflow: .github/workflows/telemetry.yml, corre a las 06:17 UTC.

## PROMPT ANIMADO (typing.svg)
- Generado con la card `typing` de Github-Studio: /api/typing?animation=true
  (el param `animation` no aparece en la lista de params pero los variants lo usan).
- 870x44, verde #A6E3A1, modo cycle, align left. Autohospedado.

## SNAKE (Platane/snk v3)
- .github/workflows/snake.yml -> dist/output.svg, output-dark.svg, output-light.svg
- GOTCHA: snk escribe los SVG sin permiso de escritura. git pull falla con
  "unable to unlink 'dist/output-dark.svg': Permission denied". Solucion:
  chmod -R u+w dist/ antes del pull y antes del commit.
- El README los referencia con <picture> para light/dark.

## FORMATO FINAL — UNIX man-page (decisión del usuario)
- Se eliminaron TODAS las cards rectangulares. El README es:
  1. readmefetch.svg (terminal animado, ancho completo)
  2. bloque ```text con ASTIVENS(7) / NAME / DESCRIPTION / FOCUS / ENVIRONMENT / ACTIVITY
  3. $ ls -la ~/selected-work con cada proyecto como **[nombre](url)** + stack inline
  4. $ cat ~/.contribuciones con los repos de terceros
  5. $ echo $CONTACT
- Motivo: las cards al 50% encogian la tipografia, rompian la verticalidad del
  terminal y parecian un dashboard web generico.
- Los bloques ```text NO permiten links clicables: por eso selected-work va
  FUERA del bloque, como texto normal con links en Markdown.
- Placeholders validos de readmefetch (verificados en el codigo): repos, stars,
  prs, commits, contributions, forks, followers, issues, reviews, streak,
  longest_streak, top_language, graph, heatmap, langbar, languages, uptime, user,
  host, cwd. NO existen: merged_prs, contributed_repos.
- Se elimino el workflow cards.yml y la carpeta assets/cards.
- La card de Impact aportaba datos unicos (90% PR merge rate, 6 repos ajenos).
  Esos datos se movieron al bloque ACTIVITY y a la seccion $ cat ~/.contribuciones.

## Cards que SÍ van y cards que NO (decisión del usuario)
- profile-card: ELIMINADA. Redundante con el sidebar de GitHub (nombre, bio,
  repos, followers) y su barra de languages duplicaba el donut.
- punchcard: ELIMINADA. El usuario la considero redundante.
- languages (donut): SE QUEDA. No esta en el sidebar.
- impact: SE QUEDA. Aporta 82-90% PR merge rate, PR reviews, discussion answers
  y contribuciones a repos de terceros (Dalan3010/ParcialP3, 7 commits).
  Es la unica card que muestra colaboracion con otros, no solo proyectos propios.
- El terminal readmefetch NO es redundante: el sidebar no muestra rol, foco ni stack.

## TOKEN PARA LAS CARDS — critico
- Las cards necesitan un PAT personal (secret CARD_TOKEN) para usar GraphQL.
- El token automatico del runner (secrets.GITHUB_TOKEN) NO alcanza: solo puede
  leer el repo donde corre, y devuelve "GitHub user or repository not found".
- Sin token, la card impact renderiza con CEROS y vacios, y dice
  "Top external projects need a GitHub token on the server". Se ve rota.
- Con token: 90% PR merge rate, 2 merged PRs, 6 repos contribuidos,
  Dalan3010/ParcialP3 con 7 commits.
- El secret se creo con:
  gh secret set CARD_TOKEN --repo astivens/astivens --body "$(gh auth token)"
- SIN token, languages estima el reparto por lenguaje principal del repo.
  CON token, calcula por BYTES reales: por eso aparece Dart 34.8% primero
  (TempoSageMovil domina). Es dato real, se puede excluir con el param `hide`.

## Layout de las cards — tamaño visual
- Una card se ve PEQUEÑA si su SVG tiene mucho espacio en blanco horizontal.
  GitHub la escala al 100% de la celda, pero el contenido no crece con el canvas.
- MEDIDO: languages layout=donut -> circulo de x=40 a x=140 en un canvas de 440.
  Solo usaba 100 de 440px de ancho -> se ve diminuta al lado de otra card.
- SOLUCION: layout=chips -> 440x180, usa de x=25 a x=415. Llena el ancho.
- Layouts disponibles en languages: bar, donut, donut-compact, pie, bars, chips, treemap.
  treemap devuelve "Something went wrong" (fallo).
- Ratios: chips 2.44 (plano) vs impact 1.90 (mas alto). En celdas 50/50 el
  impact queda visualmente mas alto que el chips.

## Profile cards (Github-Studio) — IMPLEMENTADO
- Fuente: SylvenOS/Github-Studio (MIT), clonado y corrido en CI con wrangler dev.
  El repo tiene 36 cards y 9 estilos de perfil (terminal/ide/editorial/dashboard/
  blueprint/retro/minimal/glass/poster).
- Cards usadas en assets/cards/: profile.svg, langs.svg, skyline.svg, punchcard.svg
- Tema: theme=auto -> un SOLO svg con prefers-color-scheme, se adapta al visitante.
- Params: profile-card(layout=wide,grade=false,details=false,links=false,chips=false,
  stats=contributions,commits,prs,repos,followers), languages(layout=donut,other=true),
  skyline(height=70,cell=11), punchcard(week_start=monday,hours=24h)
- Workflow: .github/workflows/cards.yml, cron 06:23 UTC, corre el server y commitea.
- INSTALAR CON PNPM, no npm: npm falla con "Cannot read properties of null
  (reading 'edgesOut')" por el pnpm-workspace.yaml. Usar `pnpm install` + `pnpm exec wrangler`.
- OJO: el endpoint /api/profile?design=X NO funciona (devuelve siempre lo mismo,
  sin datos). Usar las cards individuales /api/<card>.
- El parametro `theme` acepta `auto`; con `theme=dark` y `theme=light` genera el MISMO
  archivo (no hay dark/light por param). `auto` es la unica forma de adaptar.
- NO overridear `bg` con theme=auto: el override pisa el :root base Y el dark,
  dejando la card siempre oscura. Sin override, auto da blanco (claro) + #0d1117 (dark).
- El server necesita GITHUB_TOKEN en `.dev.vars` (NO en env vars: wrangler dev
  --local no las hereda del shell, hay que escribir .dev.vars). Sin token cae a REST,
  que da numeros incompletos (contributions 221 vs 558 con GraphQL) y puede
  quedar en rate limit (60/hora).
- CACHE: el cache persistente esta en `.wrangler/state/v3/cache/` (Workers Cache),
  NO en `.wrangler/state/v3/kv/`. Borrar solo el KV no limpia el dato viejo.
  Para refrescar datos: rm -rf .wrangler/state/v3/cache .wrangler/state/v3/kv y
  reiniciar el server.
- card_style=elevated da sombra y profundidad a la card.

## Widgets y badges (historico)
- Stats card: https://github-readme-stats-extended.vercel.app/api?username=astivens
- Top langs: .../api/top-langs?username=astivens&layout=compact
  (NO usar anuraghazra/github-readme-stats: esta abandonado, el propio README
  avisa usar el fork stats-organization/github-stats-extended)
- Badges de stack: shields.io flat-square
- Badges de CI: solo donde hay workflow real
  (GitTeamII: ci.yml + 2 releases; TempoSageMovil: build.yml + sonarqube.yml;
   SmartDinningRoom: workflow DISABLED por inactividad)
- Ningun repo de proyecto tiene licencia (solo el de perfil tiene MIT)

## Lecciones (importantes para repetir)
1. Los repos Royero-Labs (LIMS), Taller_Edgardo (Motolibro) y AnalisisNBA son PRIVADOS.
   El README publico NO debe nombrarlos: expone el dominio de terceros
   (laboratorio de control de calidad, taller mecanico).
2. El email real del usuario es anuar.sierra.dev@gmail.com (sacado de `git config`).
   NO usar astivens@pm.me: es un placeholder inventado y ademas un servicio de
   forwarding anónimo. Si se cuela en el historial, corregir con
   `git filter-branch --env-filter` + `git push --force`.
3. `PUT /user/starred/{owner}/{repo}` NO requiere scope `user` — asi se hacen los
   "Featured repositories" sin pain.
4. `PATCH /user` (name, bio) SI requiere scope `user` con token OAuth `gho_`.
5. El device flow de GitHub NO valida scopes: pide `scope=user`, autoriza bien,
   y emite un token `ghu_` de app installation con `x-oauth-scopes` vacio.
   Resultado: 403 "Resource not accessible by integration". NO sirve para PATCH /user.
6. `gh` v2.61.0 entra en PANIC (nil pointer) con TTY simulada via `script`.
7. `gh auth refresh` necesita TTY real: primero pregunta
   "Authenticate Git with your GitHub credentials?" (Y/n), despues da el device code.
   Sin TTY se cuelga en ese prompt y nunca llega a autorizar.
8. Para editar nombre/bio hay una via sin tokens: Settings -> Profile en el navegador.
9. El bio de GitHub tiene limite DURO de 160 caracteres (422 Validation Failed).
10. `gh repo edit --visibility public` requiere --accept-visibility-change-consequences.
11. El endpoint publico GET /users/{u} cachea: tras un PATCH puede devolver el valor
    viejo. Verificar con `gh api user` (autenticado) o cache-buster.
12. PATCH /user con -f falla al parsear cuando el valor trae caracteres especiales
    (em dash, etc). Usar --input archivo JSON.
13. El usuario es INGENIERO DE SISTEMAS, no de software.
14. NO usar anuraghazra/github-readme-stats: esta abandonado (su propio README lo
    avisa). Usar stats-organization/github-stats-extended.
15. readmefetch SVG embebido via <img> SI reproduce animaciones CSS en GitHub.
    El <desc> del SVG lleva el texto real accesible (buena practice SEO/accesibilidad).
16. La regla del post de r/github que si se aplica: alojar los SVG en el propio
    repo (no depender de servicios de terceros que se caen).
17. mikhailkhorokhorin/profile-graphics NO EXISTE (404 en API y web). El sitio
    profilegraphics.info sirve docs pero el repo no es accesible. No usarlo.
18. GitHub renderiza <table> con <td> e <img> lado a lado. Es la unica forma
    reliable de poner dos SVG en una fila en un README. El posicionamiento del
    perfil debe ser: redes, automatizacion de infraestructura, integracion de
    sistemas heterogenos. El software es el medio, no el fin.

## Verificacion ejecutada (endpoint publico, sin token)
- name y bio presentes
- 6/6 links del README resuelven a repos PUBLIC
- 0 fugas de nombres de repos privados
- 0 placeholders ni emails inventados
- 4 commits remotos con el email real
- 4 repos destacados presentes
