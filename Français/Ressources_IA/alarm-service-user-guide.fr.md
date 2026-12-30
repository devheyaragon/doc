# Service d'alarme Aragon : des alarmes sur votre téléphone

Le service d'alarme de votre Maestro envoie des alarmes sur les téléphones des personnes
que vous choisissez, par exemple quand quelqu'un appelle à l'aide ou qu'un capteur d'eau
signale une fuite. Une urgence sonne encore et encore jusqu'à ce que quelqu'un la
confirme.

> **Attention :** le service d'alarme informe vos contacts. Il **n'appelle pas** les
> secours, les pompiers ou la police, et il ne remplace pas un service professionnel de
> téléassistance. Il lui faut du courant et internet à la maison, et un téléphone
> connecté. Testez-le régulièrement.

## Sommaire

- [Ce dont vous avez besoin](#ce-dont-vous-avez-besoin)
- [Ce qui déclenche une alarme](#ce-qui-déclenche-une-alarme)
- [Ce qui se passe en cas d'urgence](#ce-qui-se-passe-en-cas-durgence)
- [Configuration](#configuration)
- [Tous les réglages](#tous-les-réglages)
- [Alarmes et e-mails de routines](#alarmes-et-e-mails-de-routines)
- [Capteurs d'eau et autres capteurs KNX](#capteurs-deau-et-autres-capteurs-knx)
- [Si quelque chose ne fonctionne pas](#si-quelque-chose-ne-fonctionne-pas)
- [Bon à savoir](#bon-à-savoir)

## Ce dont vous avez besoin

- **aragon-maestro 2.15.1** et **aragon-ai 2.3.32** ou plus récent.
- **Pushover** sur le téléphone de chaque personne à alerter, et un API Token : voir
  [Configurer Pushover](pushover-setup-guide.fr.md).
- Facultatif, pour les e-mails : un compte Gmail avec un mot de passe d'application, voir
  [Configurer Gmail](gmail-setup-guide.fr.md).
- Pour les capteurs d'eau et les autres capteurs KNX : leurs adresses de groupe, que votre
  installateur trouve dans le projet ETS, voir
  [Capteurs d'eau et autres capteurs KNX](#capteurs-deau-et-autres-capteurs-knx).

## Ce qui déclenche une alarme

| Événement | Priorité au départ | Condition |
|--------|----|-------|
| **Appel à l'aide** : quelqu'un dit « aide » et le confirme, ou ne répond pas | Urgence | Voice Application du 19/12/2026 ou plus récente |
| **Capteur KNX**, par exemple d'eau | Urgence | une connexion à KNX : une passerelle entièrement KNX (all-KNX), ou une interface KNX à côté d'une autre passerelle |
| **Absence** : aucun mouvement depuis longtemps alors qu'une activité était attendue | Haute | surveillance de l'activité configurée sur le Maestro |
| **Routine** avec une alarme | comme dans la routine, sinon Haute | AI Boost pour créer la routine |
| **Son inhabituel** | Désactivé | détection des sons |

La priorité détermine à quel point l'alarme se fait entendre :

| Priorité | Sur le téléphone |
|---|---------|
| **Normale** | un message ; sans son pendant les heures calmes réglées dans Pushover |
| **Haute** | un message avec son, aussi pendant les heures calmes |
| **Urgence** | se répète jusqu'à ce que quelqu'un confirme |
| **Désactivé** | pas d'alarme |

Les heures calmes (« Quiet Hours ») sont un réglage de Pushover. Le mode silencieux et le
mode « Ne pas déranger » du téléphone sont autre chose : voir
[Configurer Pushover, étape 3](pushover-setup-guide.fr.md#étape-3-entendre-une-urgence-même-la-nuit).

## Ce qui se passe en cas d'urgence

1. Tous les contacts avec Pushover reçoivent l'alarme en même temps.
2. Elle sonne encore jusqu'à ce que quelqu'un la confirme, de moins en moins souvent :

   | Temps depuis le début | Sonne toutes les |
   |---|---|
   | 15 premières minutes | 1 minute |
   | jusqu'à 45 minutes | 2 minutes |
   | jusqu'à 1 heure 30 | 3 minutes |
   | jusqu'à environ 6 heures | 5 minutes |

3. Pour confirmer, ouvrez le message dans Pushover et appuyez sur **Acknowledge**.
   L'alarme s'arrête alors chez tout le monde, et les autres reçoivent le message
   « Confirmé par Anna. »
4. Si personne ne confirme en 6 heures environ, l'alarme se termine.

**Confirmez seulement si vous vous en occupez.** Ensuite, plus personne n'est appelé.

Pendant une longue alarme, Pushover affiche jusqu'à cinq messages pour la même alarme.
Confirmez le plus récent.

Si l'e-mail est configuré, les contacts avec une adresse e-mail reçoivent une copie au
début, puis un deuxième e-mail quand l'alarme a été confirmée ou que personne ne l'a
confirmée. Une alarme ne peut pas être confirmée par e-mail.

## Configuration

Ouvrez la page web de votre Maestro et choisissez **Alarmes** dans le menu.

### Étape 1 : Saisir vos réglages

1. **Comptes, API Token de Pushover :** saisissez le token et cliquez sur
   **Enregistrer**.
2. **Contacts, Ajouter un contact :** le nom, la User Key de Pushover et, si vous le
   souhaitez, une adresse e-mail. Répétez cela pour chaque personne.
3. **Les messages :** le nom de votre maison et la langue des alarmes, puis
   **Enregistrer**.
4. Seulement pour les e-mails, **Comptes, Gmail pour les e-mails :** l'adresse Gmail et le
   mot de passe d'application, puis **Enregistrer**.

La page n'affiche plus jamais le token, les User Keys et le mot de passe d'application.
Elle indique seulement qu'ils sont définis. Pour modifier un contact plus tard, cliquez sur
**Modifier** ; laissez le champ de la User Key vide pour conserver la clé.

### Étape 2 : Activer et vérifier

1. Activez **Envoyer les alarmes**. Après quelques secondes, l'état affiche « Activé,
   téléphones : 2 ».
2. Cliquez sur **Vérifier les réglages**. Rien n'est envoyé. Chaque ligne doit être verte :

   - Anna : OK, appareils : annas-phone
   - Ben : OK, appareils : pixel
   - Gmail : OK

Faites cette vérification à chaque modification.

### Étape 3 : Tester

Prévenez d'abord vos contacts : **un test est envoyé à tous.**

1. Mettez un téléphone en mode silencieux, comme il le serait la nuit.
2. Cliquez sur **Tester une urgence** et confirmez.
3. Les téléphones affichent « Alarme de test ». Attendez une minute : elle sonne encore.
4. Confirmez-la sur un téléphone. Les autres reçoivent « Confirmé par ... ».
5. Regardez **Dernières alarmes** sur la page : « Confirmée par » et le nom.

**Envoyer un message de test** envoie un seul message normal, par exemple après l'ajout
d'un contact.

Refaites le test de temps en temps, et quand quelqu'un a un nouveau téléphone.

## Tous les réglages

| Sur la page | Signification |
|---|------------|
| **Envoyer les alarmes** | désactivé : le service n'envoie rien, pas non plus les e-mails des routines. Une alarme déjà en cours continue jusqu'à ce que quelqu'un la confirme |
| **Contacts** | jusqu'à 10 personnes. Le nom est affiché à la confirmation, la User Key sert aux alarmes sur le téléphone, l'adresse e-mail aux copies. Un contact a besoin d'au moins l'une des deux |
| **Nom de la maison** | affiché au début de chaque titre, utile avec plusieurs maisons. Peut rester vide |
| **Langue des messages** | anglais, allemand ou français. Elle est indépendante de la langue de la page |
| **API Token de Pushover** | identifie votre Maestro comme expéditeur. Un seul pour la maison |
| **Gmail pour les e-mails** | le compte qui envoie les copies des alarmes et les e-mails des routines. Peut rester vide |
| **E-mails des routines** | d'autres adresses e-mail auxquelles les routines peuvent écrire, 10 au maximum, séparées par des virgules. Elles ne reçoivent pas d'alarmes. Peut rester vide |
| **Capteurs KNX** | voir [Capteurs d'eau et autres capteurs KNX](#capteurs-deau-et-autres-capteurs-knx) |
| **Ce qui déclenche une alarme** | la priorité de chaque type d'alarme, voir [Ce qui déclenche une alarme](#ce-qui-déclenche-une-alarme). **Routine** est une alarme d'une routine qui n'indique pas de priorité. Une modification est enregistrée aussitôt |

Au moins un contact a besoin d'une User Key. L'e-mail seul ne déclenche pas d'alarme sur
un téléphone, et personne ne pourrait la confirmer.

Utilisez la User Key de chaque personne, pas la clé d'un groupe Pushover : vous voyez ainsi
qui a confirmé.

## Alarmes et e-mails de routines

Dans le chat Aragon, vous pouvez créer des routines qui envoient une alarme ou un e-mail :

- « Quand le congélateur de la cave dépasse -10 degrés pendant 30 minutes, envoie une
  alarme "Le congélateur se réchauffe". »
- « Chaque jour à 6h, envoie un e-mail à anna@example.com avec un rapport sur les problèmes
  du système Aragon. »

Une alarme va à tous les contacts. Un e-mail ne va qu'à l'adresse e-mail d'un contact,
ou à une adresse que vous avez saisie sous **Comptes**, **E-mails des routines**.
Plus d'exemples : [Aragon Routines](routines-user-guide.fr.md#alarmes-sur-le-téléphone).

- La même routine ne déclenche pas de deuxième alarme dans les 10 minutes.
- Les routines peuvent envoyer jusqu'à 10 e-mails par heure.

## Capteurs d'eau et autres capteurs KNX

Un capteur KNX peut déclencher une alarme de deux façons. N'en utilisez qu'une par capteur,
sinon chaque alarme arrive deux fois.

- **La page Alarmes**, carte **Capteurs KNX**. C'est le choix le plus sûr : une fuite qui a
  commencé pendant un redémarrage du Maestro est aussi remarquée.
- **Une routine** (voir plus haut), si Aragon connaît le capteur par une passerelle
  entièrement KNX (all-KNX). Utilisez-la si l'alarme dépend d'autre chose, par exemple
  seulement la nuit.

### La connexion à KNX

Avec une passerelle entièrement KNX (all-KNX), la connexion existe déjà. Avec toute autre
passerelle, il faut au Maestro une **interface KNX** à côté : ouvrez **Passerelle et
appareils**, saisissez sous **Interface KNX** l'adresse IP d'une interface KNX IP et
activez-la. L'état doit être **Connecté**. KNX Secure n'est pas pris en charge.

### Ajouter un capteur

1. Ouvrez **Alarmes** et cliquez sur **Ajouter un capteur** sous **Capteurs KNX**.
2. **Nom :** il figure dans l'alarme, par exemple « Capteur d'eau cave signale une
   alarme. »
3. **Adresse de groupe :** l'adresse sur laquelle le capteur envoie son état, par exemple
   4/1/12. Ce doit être une adresse avec des valeurs marche/arrêt.
4. Cliquez sur **Lire la valeur** tant que le capteur est sec (ou au repos), et comparez :

   | Réponse | Signification |
   |----|-------|
   | « Pas d'alarme. » | c'est juste |
   | « Cela déclencherait une alarme maintenant. » | le capteur fonctionne à l'inverse : choisissez **0 (inversé)** sous **Le capteur signale une alarme avec** |
   | « Cette adresse n'a pas de valeurs marche/arrêt. » | c'est une autre adresse du capteur, par exemple pour sa température |
   | « Pas de réponse. » | l'adresse est fausse, ou le capteur ne peut pas être lu : votre installateur peut activer le drapeau de lecture dans l'ETS. Vous pouvez quand même enregistrer, mais une fuite qui a commencé pendant un redémarrage n'est alors remarquée que lorsque le capteur envoie de nouveau |

5. **Priorité :** **Urgence** se répète jusqu'à ce que quelqu'un confirme.
6. Cliquez sur **Enregistrer**. Le réglage s'applique aussitôt : un capteur qui signale une
   alarme à ce moment la déclenche immédiatement.

30 capteurs sont possibles au maximum.

### Ce qui se passe

Un capteur déclenche une seule alarme jusqu'à son retour à la normale. Ce retour n'arrête
pas une alarme que personne n'a confirmée : quelqu'un doit aller voir.

Si la connexion à KNX est interrompue, les capteurs ne peuvent pas déclencher d'alarme. La
page **Alarmes** l'indique alors, et la tuile **Alarmes** de l'**Aperçu** est jaune. Vos
contacts ne reçoivent pas de message à ce sujet.

Testez chaque capteur pour de vrai, par exemple avec un chiffon humide sur le capteur
d'eau.

## Si quelque chose ne fonctionne pas

Regardez l'état en haut de la page **Alarmes** et cliquez sur **Vérifier les réglages**. La
tuile **Alarmes** de l'**Aperçu** montre le même état : elle est jaune quand les alarmes sont
activées mais ne peuvent pas être envoyées, ou quand personne n'a encore confirmé une alarme
en cours.

| Ce que vous voyez | Que faire |
|------|---------|
| « Pas d'alarmes sur les téléphones : l'API Token de Pushover manque » ou « ... aucun contact n'a de User Key » | saisissez-les |
| « Pushover refuse la User Key ... » à côté d'un contact | la User Key est fausse, ou la personne n'a aucun appareil actif dans Pushover |
| « Pushover refuse l'API Token » | saisissez de nouveau l'API Token. Il se trouve sur la page de votre application sur pushover.net, la User Key est un autre code |
| « Google refuse l'adresse ou le mot de passe d'application » | créez un nouveau mot de passe d'application. Il cesse de fonctionner quand le mot de passe Google a été changé |
| « Les alarmes sont envoyées, mais pas les e-mails » | vérifiez les réglages de Gmail |
| « KNX n'est pas connecté : les capteurs KNX ne peuvent pas déclencher d'alarme » | regardez sous **Passerelle et appareils** l'interface KNX, ou la passerelle si elle est entièrement KNX. L'avertissement disparaît de lui-même, en général moins d'une minute après le retour de KNX |
| « Le service d'alarme ne fonctionne pas » | redémarrez le Maestro. Si cela persiste, contactez l'assistance |
| « Le fichier de réglages sur le Maestro contient une erreur » | le fichier a été modifié à la main : demandez à votre installateur de le corriger |
| Tout est OK, mais le téléphone reste muet | voir [Configurer Pushover, étape 3](pushover-setup-guide.fr.md#étape-3-entendre-une-urgence-même-la-nuit) |
| Tout est OK, mais aucun message n'arrive | vérifiez dans Pushover que le téléphone est actif et que l'essai n'est pas terminé |
| Chaque alarme arrive deux fois | vos codes Pushover sont aussi dans le flow Node-RED (onglet HOOKS, nœud « Token & Key ») : supprimez-les à cet endroit. Ou un capteur est dans une routine et sous **Capteurs KNX** : n'en gardez qu'un des deux |
| L'e-mail n'arrive pas | regardez dans le dossier spam |

Le rapport du système dans le chat Aragon indique aussi quand quelque chose ne va pas avec le
service d'alarme ou l'interface KNX (« Est-ce que tout va bien avec le Maestro ? »). Si votre rapport quotidien
par e-mail n'arrive plus, posez-y la question.

## Bon à savoir

- **Pas d'internet à la maison :** le Maestro réessaie pendant une journée. Le message
  indique quand l'événement a eu lieu, pas seulement quand il est arrivé.
- **Redémarrage du Maestro :** une alarme en cours continue ensuite.
- **Un capteur en panne ou sans connexion ne déclenche pas d'alarme.**
- **Vos données :** le nom de la maison, la pièce et l'événement passent par Pushover, et avec
  l'e-mail par Google. Dites à vos contacts que vous avez saisi leurs données.
- **Vos codes** sont sur le Maestro dans un fichier que seul root peut lire.
- **Désactiver :** désactivez **Envoyer les alarmes**.
