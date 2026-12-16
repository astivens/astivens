# GitHub Profile Personalization — notas

## Objetivo
Personalizar el perfil publico de GitHub de `astivens` (Anuar Sierra).

## Estado: COMPLETADO Y VERIFICADO

## Perfil de usuario
- name: Anuar Sierra
- bio: Ingeniero de software. Construyo sistemas completos — Rust, TypeScript, Python, Dart. Arquitectura hexagonal, Docker y CI.
- company / location / blog / twitter: vacios (a proposito, perfil minimalista)

## Repo de perfil
- astivens/astivens (publico, main, MIT)
- README minimalista: 93 lineas, 3928 bytes, solo Markdown (sin HTML, sin badges)
- Commits con email real: anuar.sierra.dev@gmail.com

## Repos destacados (featured)
- TLLBDA, TempoSageMovil, GitTeamII, MiniClassBDF

## Repos publicos con descripcion + topics
GitTeamII (Rust), TempoSageMovil (Dart/Flutter), TLLBDA (SQL/Trino/Docker),
SmartDinningRoom (JS/TS), MiniClassBDF (Trino/PostgreSQL/MySQL/MongoDB),
RedRBF (Python ML), Garzon (HTML)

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

## Verificacion ejecutada (endpoint publico, sin token)
- name y bio presentes
- 6/6 links del README resuelven a repos PUBLIC
- 0 fugas de nombres de repos privados
- 0 placeholders ni emails inventados
- 4 commits remotos con el email real
- 4 repos destacados presentes
