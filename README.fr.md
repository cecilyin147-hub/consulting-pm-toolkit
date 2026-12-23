<div align="center">

[English](README.md) · [简体中文](README.zh-CN.md) · **Français** · [한국어](README.ko.md) · [日本語](README.ja.md)

<br/>

<img src="assets/hero-banner.svg" alt="Consulting PM Toolkit — Bannière éditoriale" width="100%" />

<br/>

# Consulting PM Toolkit

**Gestion de projet de niveau comité de direction pour Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI et Antigravity.**  
9 principes MBB · 7 guides à la demande · 13 suivis opérationnels · Zéro remplissage générique.

<p>
  <a href="https://agentskills.io/specification"><img src="https://img.shields.io/badge/Agent_Skills-Open_Spec-1B365D?style=flat-square" alt="Agent Skills Open Spec"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Licence-MIT-166534?style=flat-square" alt="Licence MIT"/></a>
  <img src="https://img.shields.io/badge/Guides-7_%C3%A0_la_demande-4A4843?style=flat-square" alt="7 guides"/>
  <img src="https://img.shields.io/badge/Mod%C3%A8les-13_CLI-4A4843?style=flat-square" alt="13 modèles CLI"/>
  <img src="https://img.shields.io/badge/Langues-EN_|_ZH_|_FR_|_KO_|_JA-1B365D?style=flat-square" alt="5 langues"/>
  <a href="https://www.patreon.com/c/cecilyin"><img src="https://img.shields.io/badge/Patreon-Soutenir_Cecil-FF424D?style=flat-square&logo=patreon&logoColor=white" alt="Soutenir sur Patreon"/></a>
</p>

```bash
npx skills add cecilyin147-hub/consulting-pm-toolkit
```

</div>

---

## Pourquoi ce Skill existe

Demandez un plan de projet ou un point d'avancement à un assistant IA classique et vous obtiendrez du remplissage poli : titres vagues (*« Point d'avancement »*), listes de tâches construites sans vision d'ensemble, hors-périmètre absent, retards noyés dans le texte et aucun responsable nommé.

**Consulting PM Toolkit** intègre la rigueur des grands cabinets de conseil en stratégie dans un Agent Skill léger à **divulgation progressive (Progressive Disclosure)** — pour que chaque charte, tableau RAG, matrice RACI, atelier et support de COMEX soit directement exploitable pour décider.

<p align="center">
  <img src="assets/before-after.svg" alt="Comparaison Avant / Après" width="100%" />
</p>

---

## Exemple de livrable : Synthèse RAG 1 page (Comité de Pilotage)

Même sous forte pression (*« L'API fournisseur a 2 semaines de retard, le VP déteste les mauvaises nouvelles, le COPIL est dans 2 heures »*), le Skill refuse de masquer le risque, explicite les hypothèses à confirmer, présente 3 scénarios chiffrés avec une recommandation claire, verrouille le hors-périmètre qualité et conclut par un tableau `Action | Responsable | Échéance`.

<p align="center">
  <img src="assets/rag-dashboard-preview.svg" alt="Exemple de tableau de bord RAG 1 page" width="100%" />
</p>

---

## Installation

### Installation en une ligne (recommandée)

```bash
npx skills add cecilyin147-hub/consulting-pm-toolkit
```

<details>
<summary><strong>Installation manuelle par environnement Agent (Claude Code, Cursor, Codex, Copilot, Gemini CLI, Antigravity)</strong></summary>

```bash
git clone https://github.com/cecilyin147-hub/consulting-pm-toolkit.git
```

| Environnement Agent | Répertoire cible | Commande |
|---|---|---|
| **Claude Code** | `~/.claude/skills/` | `cp -r consulting-pm-toolkit/skills/consulting-pm-toolkit ~/.claude/skills/` |
| **Codex / Gemini CLI / Copilot / Antigravity** | `~/.agents/skills/` | `mkdir -p ~/.agents/skills && cp -r consulting-pm-toolkit/skills/consulting-pm-toolkit ~/.agents/skills/` |
| **Cursor / Installation projet** | `.agents/skills/` | `mkdir -p .agents/skills && cp -r consulting-pm-toolkit/skills/consulting-pm-toolkit .agents/skills/` |

</details>

---

## Architecture à divulgation progressive

`SKILL.md` reste sous la barre des **95 lignes** afin de préserver votre fenêtre de contexte. Lorsqu'il est activé, le routeur ne charge que les **1 à 2 guides** réellement utiles à votre demande.

<p align="center">
  <img src="assets/architecture-map.svg" alt="Architecture Progressive Disclosure" width="100%" />
</p>

### Les 7 guides à la demande

| Module | Fichier | Méthodologies & livrables clés |
|---|---|---|
| **01. Lancement & Charte** | [`01-kickoff-and-charter.md`](skills/consulting-pm-toolkit/references/01-kickoff-and-charter.md) | Trame de Kickoff en 6 blocs, Charte 1 page, périmètre `In / Out of Scope`, rétroplanning par *Dummy Deliverable*, règles d'équipe |
| **02. Avancement & Gouvernance** | [`02-status-and-governance.md`](skills/consulting-pm-toolkit/references/02-status-and-governance.md) | Tableau de bord RAG 1 page (Délais / Budget / Qualité), suivi OKR, écart Budget/AC/EAC, Parking Lot, bilan de clôture |
| **03. Parties prenantes & Risques** | [`03-stakeholders-and-risks.md`](skills/consulting-pm-toolkit/references/03-stakeholders-and-risks.md) | Registre des parties prenantes, matrice Influence × Impact, styles de communication, RACI strict (un seul `A`), plan de com, matrice des risques 5×5 |
| **04. Ateliers & Réunions** | [`04-workshops-and-meetings.md`](skills/consulting-pm-toolkit/references/04-workshops-and-meetings.md) | Discipline de réunion en 5 étapes, test d'hypothèses en 12 dimensions, ateliers de co-création, exercices SCQ/Pyramide, 13 ordres du jour prêts à l'emploi |
| **05. COPIL & Conseil** | [`05-executive-and-board.md`](skills/consulting-pm-toolkit/references/05-executive-and-board.md) | Guides Sounding Board / COPIL / Board, 3 formats d'Executive Summary, Cockpit financier trimestriel, Working Sessions décisionnelles |
| **06. Modèles de suivi** | [`06-tracking-schemas.md`](skills/consulting-pm-toolkit/references/06-tracking-schemas.md) | Schémas normalisés pour 11 tableaux de suivi (activités, hypothèses, changements, demandes de données, budget, évaluation fournisseurs, retours) + 2 comptes rendus |
| **07. Storyline & QA** | [`07-storyline-and-qa.md`](skills/consulting-pm-toolkit/references/07-storyline-and-qa.md) | Principe de la Pyramide, titres d'action (*Action Titles*), test de lecture par les titres seuls, règle d'un message par slide, grilles de contrôle QA |

---

## Exemples de prompts

> **Lancement & Périmètre**  
> *« Rédige une charte projet d'une page et la trame du kickoff pour notre migration ERP sur 16 semaines (Finance, Supply Chain, IT), avec un tableau explicite du hors-périmètre. »*

> **Escalade sous pression**  
> *« L'API de notre fournisseur a 2 semaines de retard et menace la mise en production T3. Transforme ces notes brutes en synthèse COPIL statut ROUGE sur 1 page avec 3 options et une demande de décision claire. »*

> **Parties prenantes & Risques**  
> *« Cartographie nos 10 principales parties prenantes sur une matrice Influence × Impact, construis le RACI et évalue les 6 risques majeurs sur une matrice 5×5 pour le lancement de notre portail B2B. »*

> **Conception d'atelier**  
> *« Conçois un atelier de 2 heures de validation d'hypothèses en 12 dimensions pour notre nouvelle offre tarifaire entreprise, avec minuterie et règles d'animation. »*

---

## Générateur CLI de suivis (13 fichiers en une commande)

Générez instantanément vos suivis prêts à l'emploi en **CSV**, **Markdown** ou **Excel (`.xlsx`)** mis en forme (aucune dépendance externe pour CSV/Markdown ; `openpyxl` optionnel pour `.xlsx`) :

```bash
# Générer les 11 tableaux de suivi + 2 modèles Markdown
python skills/consulting-pm-toolkit/scripts/generate_trackers.py \
  --project "Projet Apollo" --phase all --format csv --out ./apollo-trackers

# Générer uniquement les fichiers Excel (.xlsx) de la phase d'exécution
python skills/consulting-pm-toolkit/scripts/generate_trackers.py \
  --project "Projet Apollo" --phase execute --format xlsx --out ./apollo-xlsx
```

---

## Support multilingue

- **Documentation :** Disponible en [English](README.md), [简体中文](README.zh-CN.md), [Français](README.fr.md), [한국어](README.ko.md) et [日本語](README.ja.md).
- **Livrables natifs :** Interrogez l'agent dans votre langue — le Skill adapte automatiquement tous les livrables tout en conservant les standards exécutifs du conseil.

---

## 📊 Statistiques du projet

<div align="center">

<p>
  <a href="https://github.com/cecilyin147-hub/consulting-pm-toolkit/stargazers"><img src="https://img.shields.io/github/stars/cecilyin147-hub/consulting-pm-toolkit?style=flat-square&color=1B365D" alt="GitHub Stars"/></a>
  <a href="https://github.com/cecilyin147-hub/consulting-pm-toolkit/network/members"><img src="https://img.shields.io/github/forks/cecilyin147-hub/consulting-pm-toolkit?style=flat-square&color=1B365D" alt="GitHub Forks"/></a>
  <a href="https://github.com/cecilyin147-hub/consulting-pm-toolkit/issues"><img src="https://img.shields.io/github/issues/cecilyin147-hub/consulting-pm-toolkit?style=flat-square&color=4A4843" alt="GitHub Issues"/></a>
  <a href="https://github.com/cecilyin147-hub/consulting-pm-toolkit/commits/main"><img src="https://img.shields.io/github/last-commit/cecilyin147-hub/consulting-pm-toolkit?style=flat-square&color=166534" alt="Last Commit"/></a>
  <img src="https://img.shields.io/github/repo-size/cecilyin147-hub/consulting-pm-toolkit?style=flat-square&color=4A4843" alt="Repo Size"/>
</p>

<a href="https://www.star-history.com/#cecilyin147-hub/consulting-pm-toolkit&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=cecilyin147-hub/consulting-pm-toolkit&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=cecilyin147-hub/consulting-pm-toolkit&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=cecilyin147-hub/consulting-pm-toolkit&type=Date" width="100%" />
  </picture>
</a>

</div>

---

## 🎁 Soutenir le projet

Si **Consulting PM Toolkit** vous fait gagner des heures de préparation exécutive, n'hésitez pas à ajouter une **Star** au dépôt ou à soutenir Cecil via **Patreon** (international) ou **WeChat** (Chine) !

<div align="center">

| 🌍 International · Patreon | 🇨🇳 Chine · Soutien WeChat |
| :---: | :---: |
| <a href="https://www.patreon.com/c/cecilyin"><img src="https://img.shields.io/badge/Become_a_Patron-Patreon-FF424D?style=for-the-badge&logo=patreon&logoColor=white" alt="Soutenir sur Patreon"/></a><br/><br/>[patreon.com/c/cecilyin](https://www.patreon.com/c/cecilyin)<br/><br/>*Soutien par carte bancaire ou PayPal* ☕ | <img src="assets/wechat-reward.jpg" alt="Code de soutien WeChat - Cecil" width="200" /><br/>*Scanner avec WeChat pour offrir un café* ☕ |

</div>

---

## Contribution & Licence

Les Pull Requests sont les bienvenues. Gardez `SKILL.md` sous 120 lignes, placez les guides détaillés dans `references/` et testez toute évolution sur des scénarios sous pression.

Distribué sous [licence MIT](LICENSE).
