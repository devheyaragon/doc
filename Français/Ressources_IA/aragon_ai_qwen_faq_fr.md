# Aragon AI Assistant — FAQ Sécurité & Sûreté

**Système :** Aragon Maestro | Modèle : Qwen (via llama.cpp) ; avec AI Boost aussi DeepSeek (Scaleway) | Interface : llama-ui + serveurs MCP personnalisés  
**Audience :** Clients et utilisateurs finaux  
**Dernière mise à jour :** Décembre 2026

---

## Présentation

Ce document répond aux questions les plus fréquentes des clients concernant le modèle d'IA utilisé dans l'assistant Aragon, son profil de sécurité, et les mesures spécifiques mises en place pour protéger les données des utilisateurs et l'intégrité du système. Il se veut honnête, transparent et techniquement précis.

> **Les questions 1 à 5 concernent l'IA du Maestro lui-même, la question 6 concerne AI Boost.** Avec l'option **AI Boost**, les commandes vocales qu'Aragon ne comprend pas lui-même et les questions du Chat IA Aragon vont à un service d'IA à Paris (Scaleway). AI Boost est désactivé tant que vous ne l'activez pas avec votre propre clé API. Ce qui est envoyé : [guide d'installation d'AI Boost](cloud-ai-server-setup-guide.fr.md#ce-qui-est-envoyé-à-scaleway).

---

## Q1 — Quel modèle d'IA Aragon utilise-t-il, et pourquoi est-il parfois qualifié d'« unsafe » (non sécurisé) ?

### Le modèle

Aragon utilise **Qwen**, une famille de grands modèles de langage (LLM) développée par **Alibaba Cloud** et publiée sous forme de modèles open-weight sous licences permissives. La variante utilisée s'exécute localement via **llama.cpp**, un moteur d'inférence open-source largement répandu.

### Ce que signifie réellement « unsafe »

Le terme « unsafe » dans la littérature sur la sécurité de l'IA ne signifie **pas** que le système est dangereux à utiliser ou que vos données sont à risque. Il désigne spécifiquement des **faiblesses dans les garde-fous de contenu** — c'est-à-dire que le modèle peut parfois être manipulé (via des entrées adversariales appelées « jailbreaks ») pour générer du texte nuisible comme du code malveillant, des recettes dangereuses ou du contenu frauduleux.

Des évaluations indépendantes ont jugé les modèles Qwen critiquement faibles sur cette dimension. Des problèmes comparables existent dans des modèles comme DeepSeek et, dans une moindre mesure, dans des modèles occidentaux tels que GPT-4 et Llama. Aucun LLM commercial n'est aujourd'hui considéré comme totalement sûr face à toutes les entrées adversariales.

### Ce que cela signifie en pratique

Pour le déploiement Aragon :

- Le modèle ne reçoit que les **outils proposés par Aragon** ; la demande d'un autre outil n'est pas exécutée
- Toutes les sorties du modèle sont encadrées par des **serveurs MCP personnalisés** qui restreignent les actions possibles
- Le modèle n'a **aucun accès à Internet par lui-même** ; les recherches, comme la météo ou une recherche web, sont effectuées par des outils distincts
- L'assistant **n'est pas adapté aux décisions critiques ou à haut risque** (conseils médicaux, juridiques ou financiers nécessitant une conformité réglementaire)

---

## Q2 — Qwen est-il un modèle chinois ? Mes données risquent-elles de partir en Chine ?

### Origine du modèle vs. destination des données

Qwen est développé par Alibaba Cloud, une entreprise chinoise, et est soumis à la juridiction chinoise dans sa version cloud. Cependant, le déploiement Aragon utilise la **version open-weight** de Qwen — les poids du modèle sont téléchargés une seule fois et s'exécutent entièrement sur une infrastructure locale.

Cela signifie :

- Aucune requête, prompt ou réponse n'est envoyé aux serveurs d'Alibaba Cloud
- Le modèle lui-même n'appelle aucun service externe
- Alibaba n'a aucune capacité technique d'accéder aux données de conversation

### Implications RGPD

Tant qu'AI Boost est désactivé, l'IA traite tout localement. Le déploiement satisfait ainsi à l'**Article 25 du RGPD** (protection des données dès la conception) et évite les obligations de l'**Article 44** sur les transferts transfrontaliers de données. L'opérateur agit en tant qu'**utilisateur d'un modèle open-weight**, et non en tant qu'abonné à un service cloud — un rôle juridiquement distinct et moins risqué au sens de la loi sur l'IA de l'UE.

---

## Q3 — Le système est-il sûr à 100 % ?

### La réponse honnête

Aucun système d'IA n'est sûr à 100 % — et tout fournisseur affirmant le contraire doit être questionné. L'assistant Aragon offre des garanties solides et vérifiables, mais comme tous les systèmes basés sur des LLM, il comporte des limites inhérentes que les clients doivent comprendre.

**Ce qui est garanti :**

- Les données des utilisateurs ne quittent pas l'infrastructure locale, tant qu'AI Boost est désactivé. Seule exception : pour une question sur la météo, l'actualité ou des faits, le lieu ou les mots de la recherche vont au service consulté
- Les poids du modèle ne contiennent pas de code exécutable ni de mécanismes d'exfiltration cachés — le format GGUF (utilisé par llama.cpp) est un format de poids non exécutable
- L'accès aux outils (système de fichiers, API, commandes shell) est contrôlé exclusivement via des serveurs MCP à périmètre défini ; le système n'expose pas de commandes au niveau OS
- L'intégrité des checkpoints du modèle est vérifiable via des hachages SHA-256 comparés aux versions officielles Qwen sur HuggingFace

**Ce qui ne peut pas être garanti :**

- L'exactitude factuelle de toutes les réponses — les LLM peuvent halluciner ou produire des informations incorrectes mais plausibles
- Une résistance parfaite aux prompts adversariaux — un utilisateur déterminé peut obtenir des sorties inattendues
- L'adéquation pour des décisions à enjeux élevés — l'assistant est conçu pour un usage général, non pour des domaines réglementés ou critiques

---

## Q4 — Comment les clients peuvent-ils vérifier ces affirmations ?

Des preuves techniques sont disponibles sur demande pour chaque affirmation :

| Affirmation | Méthode de vérification |
|---|---|
| Pas de transmission de données sortantes par le modèle | Capture du trafic réseau (Wireshark/tcpdump) lors d'une session d'inférence en direct, sans connexion externe |
| Poids du modèle propres | Hachage SHA-256 des fichiers GGUF comparé aux checksums officiels Qwen sur HuggingFace |
| Poids non exécutables | Revue du code source de llama.cpp confirmant que le GGUF est interprété uniquement, sans chemin d'exécution shell depuis les poids |
| Accès aux outils MCP délimité | Revue de la configuration du serveur MCP indiquant les limites de permissions explicites |
| Pas d'exposition shell au niveau OS | Confirmation que llama.cpp ne s'exécute pas avec le flag `--tools all`, qui exposerait `exec_shell_command` et les outils I/O fichiers |
| Seuls les outils proposés sont exécutés | Revue du code confirmant que la demande d'un autre outil n'est pas exécutée |

---

## Q5 — Quels risques subsistent et comment sont-ils gérés ?

### Risques résiduels

| Risque | Probabilité | Mesure d'atténuation |
|---|---|---|
| Hallucination (réponses fausses mais confiantes) | Moyenne | Revue humaine recommandée pour toute décision ; l'assistant ne doit pas être la seule source de vérité |
| Injection de prompt via entrée adversariale | Faible–Moyenne | Les serveurs MCP limitent ce que le modèle peut faire ; une routine n'est enregistrée qu'après votre confirmation |
| Comportement agentique inattendu | Faible | Pas d'accès à Internet par lui-même ; seulement les outils proposés par Aragon |
| Biais du modèle ou sorties filtrées politiquement | Faible (modèle local) | Pas de filtrage de contenu en direct par Alibaba ; le comportement du modèle est statique après déploiement |
| Compromission de la chaîne d'approvisionnement GGUF | Très faible | Seuls les fichiers officiels Qwen sont utilisés ; leurs sommes de contrôle peuvent être comparées à celles publiées |

### Ce qui n'est pas un risque dans ce déploiement

- **Données envoyées en Chine** : Le modèle du Maestro n'établit aucune connexion par lui-même ; avec AI Boost, les modèles fonctionnent à Paris (voir la question 6)
- **Surveillance en temps réel** : Le modèle n'a pas de mémoire persistante entre les sessions sauf si explicitement implémentée
- **Malware dans les poids** : Le format GGUF ne peut pas exécuter de code arbitraire ; llama.cpp est le seul runtime

---

## Q6 — AI Boost utilise aussi Qwen et DeepSeek. Ces modèles peuvent-ils communiquer avec leur fabricant ?

### Les modèles utilisés par AI Boost

AI Boost est une option, désactivée au départ. Actuellement (décembre 2026), il utilise ces modèles open-weight :

| Tâche | Modèle | Fabricant |
|---|---|---|
| Comprendre la parole | Whisper large v3 | OpenAI (États-Unis) |
| Commandes vocales, questions, chat | Qwen3 235B | Alibaba Cloud (Chine) |
| Vérifier le Maestro et créer des routines dans le chat | DeepSeek V4 Flash, DeepSeek V4.1 Flash | DeepSeek (Chine) |

Les modèles ne fonctionnent pas chez leurs fabricants. **Scaleway**, une entreprise française, les exploite sur ses propres serveurs à Paris. Selon la [politique de confidentialité de Scaleway](https://www.scaleway.com/en/docs/generative-apis/reference-content/data-privacy/), les fabricants des modèles n'ont pas accès à vos données, et vos données ne servent pas à entraîner les modèles. Scaleway n'enregistre pas ce que vous dites ou demandez. Il peut seulement conserver certaines requêtes pendant deux semaines au maximum, pour analyser des erreurs ou des abus.

### Pourquoi nous sommes convaincus qu'aucun modèle ne communique avec son fabricant

Un modèle est un fichier de nombres. Il ne peut que produire du texte. Il ne peut ni ouvrir une connexion, ni lancer un programme, ni envoyer quoi que ce soit par lui-même. Seuls les programmes qui l'entourent le peuvent, et nous n'avons laissé aucune porte ouverte vers son fabricant :

- **Le modèle du Maestro** fonctionne dans llama.cpp, qui ne répond qu'aux programmes du Maestro lui-même.
- **Les modèles d'AI Boost** fonctionnent chez Scaleway, sans connexion à des services tiers, selon Scaleway.
- **Chaque modèle ne reçoit que les outils proposés par Aragon**, par exemple pour commander la maison, la météo, une calculatrice, Wikipédia ou une recherche web. Aucun outil n'exécute de commandes ou de programmes, et aucun n'envoie de fichiers.
- **Une routine peut envoyer un e-mail**, mais seulement aux adresses que vous avez saisies vous-même, et seulement après votre confirmation de la routine.
- **Ouvrir une page web** est le seul outil pour lequel un modèle choisit lui-même l'adresse Internet, par exemple pour lire une page d'un résultat de recherche. Il peut seulement lire des pages, et les adresses d'Alibaba et de DeepSeek sont bloquées. Avec AI Boost, les commandes vocales n'ont jamais cet outil. Le Chat IA Aragon ne l'a que si vous désactivez les outils **Aragon System** dans ce chat. La petite IA du Maestro lui-même peut l'utiliser pour répondre à une question.

---

## Résumé pour les clients

L'assistant Aragon utilise Qwen, un modèle open-weight s'exécutant entièrement sur une infrastructure locale, sans transmission de données vers l'extérieur tant que l'option AI Boost est désactivée. L'étiquette « unsafe » dans les benchmarks de sécurité IA désigne des faiblesses de garde-fous de contenu partagées par pratiquement tous les LLM actuels — et non des risques liés à la sécurité des données ou à la surveillance. L'architecture de déploiement local élimine les principales préoccupations associées aux modèles d'origine chinoise. Des preuves techniques vérifiables pour toutes les affirmations de sécurité sont disponibles sur demande.

> **Pour toute décision critique, exercez toujours votre jugement humain. L'assistant est un outil, pas une autorité.**

