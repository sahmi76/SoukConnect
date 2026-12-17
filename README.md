
# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.

Projet fil rouge du module M114 · Développement web et génie logiciel (INNIA, Settat).

## Équipe

| Nom | Compte GitHub | Rôle au TP1 |
|---|---|---|
| Yassine Sahmi | @sahmi76 | Pilote (travail individuel) |

## Installer le projet

```bash
git clone https://github.com/sahmi76/SoukConnect.git
cd SoukConnect
python -m venv .venv
```

Windows (PowerShell) :

```powershell
.\.venv\Scripts\Activate.ps1
```

Installer les dépendances :

```bash
python -m pip install -r requirements.txt
```

## Lancer les tests

```bash
python -m pytest
```

## Structure du dépôt

```text
soukconnect/   code de l'application (paquet Python)
tests/         tests automatisés (pytest)
web/           pages web (ateliers A1 à A3, interface du TP8)
docs/          conception, mesures, documentation
mesures/       scripts de mesure de performance (TP4, TP5)
IA.md          journal d'utilisation de l'IA
```

## Avancement

- [ ] TP1 · Environnement et Git
- [ ] TP2 · Modèle objet
- [ ] TP3 · Héritage et interfaces
- [x] TP4 · Structures linéaires
- [x] TP5 · Arbres et complexité
- [ ] TP6 · Tests et qualité
- [ ] TP7 · Travail collaboratif
- [ ] TP8 · API web et volet IA
