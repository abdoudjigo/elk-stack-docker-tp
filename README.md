# Projet ELK — Real-Time Event Ingestion & Analytics

Pipeline de collecte, traitement, indexation et visualisation d'événements en temps réel avec **Elasticsearch**, **Logstash**, **Filebeat** et **Kibana**, entièrement conteneurisé avec **Docker Compose**.

---

## 📌 Présentation

Ce projet met en place une architecture ELK complète permettant de générer des événements étudiants en continu, de les collecter, les transformer, les router vers Elasticsearch, puis de les exploiter dans Kibana.

Le projet s'inspire du contexte **EduSmart** et simule quatre types d'événements métier :

- 🔐 `LOGIN`
- 📝 `QUIZ_SUBMITTED`
- 📚 `COURSE_VIEWED`
- 🎥 `VIDEO_WATCHED`

Les événements sont générés en continu par un script Python et écrits dans des fichiers `.log` et `.json`.

---

## 🏗️ Architecture

```
                         REAL-TIME EVENT STREAM
                                  │
                                  ▼
                    ┌────────────────────────┐
                    │   generate_events.py    │
                    │                         │
                    │ LOGIN                   │
                    │ QUIZ_SUBMITTED          │
                    │ COURSE_VIEWED           │
                    │ VIDEO_WATCHED           │
                    └───────────┬─────────────┘
                                │ écrit en continu
                                ▼
                    ┌────────────────────────┐
                    │       LOG FILES         │
                    │                         │
                    │ login.log               │
                    │ quiz.log                │
                    │ course_viewed.json      │
                    │ video_watched.json      │
                    └───────────┬─────────────┘
                                │ surveillance
                                ▼
                    ┌────────────────────────┐
                    │        FILEBEAT         │
                    │  Collecte des événements│
                    └───────────┬─────────────┘
                                │ Beats :5044
                                ▼
                    ┌────────────────────────┐
                    │        LOGSTASH         │
                    │                         │
                    │ Parsing                 │
                    │ Transformation          │
                    │ Normalisation           │
                    │ Routing                 │
                    └───────────┬─────────────┘
                                ▼
                    ┌────────────────────────┐
                    │  ELASTICSEARCH CLUSTER  │
                    │                         │
                    │   es-node-1  :9200      │
                    │   es-node-2  :9201      │
                    │                         │
                    │  ├── events-login       │
                    │  ├── events-quiz        │
                    │  ├── events-course      │
                    │  └── events-video       │
                    └───────────┬─────────────┘
                                ▼
                    ┌────────────────────────┐
                    │         KIBANA          │
                    │                         │
                    │ Discover  · Lens        │
                    │ KQL       · Dashboards  │
                    └────────────────────────┘
```

---

## 🧩 Technologies

| Technologie | Rôle |
|---|---|
| 🐍 Python | Génération des événements |
| 📡 Filebeat | Collecte des fichiers |
| 🔄 Logstash | Parsing, transformation et routing |
| 🔎 Elasticsearch | Stockage, indexation et recherche |
| 📊 Kibana | Exploration et visualisation |
| 🐳 Docker | Conteneurisation |
| ⚙️ Docker Compose | Orchestration des services |

---

## 📂 Structure du projet

```
BIg_TP/
│
├── compose.yml
│
├── generator/
│   ├── generate_events.py
│   └── logs/
│
├── logs/
│   ├── login.log
│   ├── quiz.log
│   ├── course_viewed.json
│   └── video_watched.json
│
├── filebeat/
│   └── filebeat.yml
│
└── logstash/
    └── logstash.conf
```

---

## ⚙️ Fonctionnement

### 1️⃣ Génération

Le script Python génère continuellement des événements :

```
generate_events.py → événement → fichier log/json
```

Chaque événement contient des champs communs :

- `event_id`
- `event_type`
- `student_id`
- `timestamp`

... ainsi que des champs spécifiques selon le type d'événement.

### 2️⃣ Collecte avec Filebeat

Filebeat surveille en continu :

- `login.log`
- `quiz.log`
- `course_viewed.json`
- `video_watched.json`

Dès qu'une nouvelle ligne apparaît, Filebeat la récupère et l'envoie à Logstash :

```
Files → Filebeat → Logstash
```

### 3️⃣ Traitement avec Logstash

Logstash reçoit les événements sur le port `5044`, puis :

- parse les logs texte avec **Grok**
- lit les événements déjà en **JSON**
- convertit les timestamps
- nettoie les champs
- détermine le type d'événement
- **route** chaque événement vers le bon index

| Type d'événement | Index cible |
|---|---|
| `LOGIN` | `events-login` |
| `QUIZ_SUBMITTED` | `events-quiz` |
| `COURSE_VIEWED` | `events-course` |
| `VIDEO_WATCHED` | `events-video` |

### 4️⃣ Elasticsearch

Elasticsearch reçoit les documents et les indexe. Le cluster est composé de **deux nœuds** :

```
projet_elk-cluster
├── es-node-1
└── es-node-2
```

Les données sont réparties dans plusieurs index (`events-login`, `events-quiz`, `events-course`, `events-video`), avec réplication des shards entre les deux nœuds pour la disponibilité.

### 5️⃣ Kibana

Kibana permet d'exploiter les données Elasticsearch :

- **Discover** → explorer les documents
- **KQL** → rechercher et filtrer
- **Lens** → créer des visualisations
- **Dashboards** → construire des tableaux de bord, avec suivi de l'arrivée des événements en temps réel

---

## 🐳 Lancement du projet

### Prérequis

- Docker
- Docker Compose

```bash
docker --version
docker compose version
```

### Démarrer tous les services

```bash
docker compose up -d
```

### Vérifier les conteneurs

```bash
docker ps
```

### Voir les logs

```bash
docker compose logs -f
```

Ou individuellement :

```bash
docker logs generator-tp1
docker logs filebeat-tp1
docker logs logstash-tp1
```

### Arrêter le projet

```bash
docker compose down
```

---

## 🌐 Accès aux services

| Service | Adresse |
|---|---|
| Elasticsearch | http://localhost:9200 |
| Kibana | http://localhost:5601 |

```bash
# Tester Elasticsearch
curl http://localhost:9200

# Vérifier la santé du cluster
curl http://localhost:9200/_cluster/health?pretty

# Lister les index
curl http://localhost:9200/_cat/indices?v
```

---

## 🔍 Exemples de recherche

```
event_type: LOGIN
student_id: 42
score > 15
```

---

## 📊 Dashboard Kibana

Le dashboard présente notamment :

- nombre d'événements dans le temps
- nombre de connexions
- nombre de quiz soumis
- score moyen
- événements par étudiant
- événements par type
- activité en temps réel

---

## 🎯 Objectifs pédagogiques

Ce projet permet de comprendre concrètement :

- le fonctionnement d'une architecture ELK
- la différence entre collecte, traitement, stockage et visualisation
- le rôle de Filebeat
- le rôle de Logstash
- le fonctionnement d'un index Elasticsearch
- le mapping, `text` vs `keyword`
- la chaîne Analyzer → Tokenizer → Tokens → Index inversé
- le routing vers plusieurs index
- le fonctionnement d'un cluster Elasticsearch (nodes, shards, replicas)
- la communication entre conteneurs Docker
- les réseaux et volumes Docker
- `depends_on` et `healthcheck`
- la visualisation temps réel avec Kibana

---

## 🚀 Roadmap du pipeline

```
Generate → Collect → Parse → Transform → Route → Index → Search → Visualize → Analyze
```

---

## 👨‍💻 Auteur

**Abdoulaye Djigo**
Projet réalisé dans le cadre de la formation Data Engineering — Orange Digital Center.