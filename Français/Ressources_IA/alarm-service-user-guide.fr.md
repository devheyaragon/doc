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
- [Capteurs d'eau et autres capteurs KNX](#capteurs-deau-et-autres-capteurs-knx)
- [Alarmes et e-mails de routines](#alarmes-et-e-mails-de-routines)
- [Si quelque chose ne fonctionne pas](#si-quelque-chose-ne-fonctionne-pas)
- [Bon à savoir](#bon-à-savoir)

## Ce dont vous avez besoin

- **aragon-maestro 2.11.0** et **aragon-ai 2.3.26** ou plus récent.
- **Pushover** sur le téléphone de chaque personne à alerter, et un API Token : voir
  [Configurer Pushover](pushover-setup-guide.fr.md).
- Facultatif, pour les e-mails : un compte Gmail avec un mot de passe d'application, voir
  [Configurer Gmail](gmail-setup-guide.fr.md).
- **Un accès au Maestro en tant que root.** Le service d'alarme n'a pas encore de page dans
  l'interface web du Maestro. Pour l'instant, il se configure dans un fichier sur le
  Maestro. Si vous n'en avez pas l'habitude, demandez à votre installateur.

## Ce qui déclenche une alarme

| Événement | Priorité au départ | Condition |
|--------|----|-------|
| **Appel à l'aide** : quelqu'un dit « aide » et le confirme, ou ne répond pas | emergency | Voice Application du 19/12/2026 ou plus récente |
| **Capteur KNX**, par exemple d'eau | emergency | passerelle entièrement KNX (all-KNX) avec le service KNX Aragon |
| **Absence** : aucun mouvement depuis longtemps alors qu'une activité était attendue | high | surveillance de l'activité configurée sur le Maestro |
| **Routine** avec une alarme | comme dans la routine, sinon high | AI Boost pour créer la routine |
| **Son inhabituel** | off | détection des sons |

La priorité détermine à quel point l'alarme se fait entendre :

| Priorité | Sur le téléphone |
|---|---------|
| `normal` | un message ; sans son pendant les heures calmes réglées dans Pushover |
| `high` (haute) | un message avec son, aussi pendant les heures calmes |
| `emergency` (urgence) | se répète jusqu'à ce que quelqu'un confirme |
| `off` (désactivé) | pas d'alarme |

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

### Étape 1 : Créer le fichier de réglages

Connectez-vous au Maestro en tant que root et tapez :

```
cd /opt/aragon-maestro/aragon-alarm
ls /etc/aragon-alarm/config.json
```

Si le fichier n'existe pas encore, créez-le à partir de l'exemple. (S'il existe, sautez
cette commande : elle remplacerait vos réglages.)

```
install -m 600 config.example.json /etc/aragon-alarm/config.json
```

### Étape 2 : Saisir vos réglages

Ouvrez le fichier :

```
nano /etc/aragon-alarm/config.json
```

Remplissez-le ainsi. Remplacez les textes en majuscules par vos propres codes :

```json
{
  "enabled": true,
  "app_token": "VOTRE-API-TOKEN-PUSHOVER",
  "home_name": "Maison Dupont",
  "language": "fr",
  "gmail": {
    "address": "dupont.maison@gmail.com",
    "app_password": "VOTRE-MOT-DE-PASSE-D-APPLICATION"
  },
  "email_only": [],
  "contacts": [
    {
      "name": "Anna",
      "user_key": "USER-KEY-D-ANNA",
      "email": "anna@example.com"
    },
    {
      "name": "Ben",
      "user_key": "USER-KEY-DE-BEN",
      "email": ""
    }
  ],
  "types": {
    "help_call": "emergency",
    "absence": "high",
    "sound": "off",
    "custom": "high"
  },
  "knx": []
}
```

- **Sans e-mail :** laissez vides (`""`) `address`, `app_password` et le champ `email` des
  contacts.
- Chaque texte est entre guillemets droits (`"`). Il y a une virgule entre deux éléments,
  mais aucune après le dernier.

Enregistrez avec **Ctrl+O** et **Entrée**, fermez avec **Ctrl+X**. Les réglages
s'appliquent en quelques secondes, sans redémarrage.

Vérifiez-les ensuite, à chaque modification. Rien n'est envoyé :

```
venv/bin/python alarm_cmd.py check
```

Chaque ligne doit commencer par `OK` :

```
OK    Anna: devices annas-phone
OK    Ben: devices pixel
OK    Gmail login, 1 contact(s), 0 other recipient(s)
```

### Étape 3 : Tester

Prévenez d'abord vos contacts : **un test est envoyé à tous.**

1. Mettez un téléphone en mode silencieux, comme il le serait la nuit.
2. Envoyez une urgence de test :

   ```
   venv/bin/python alarm_cmd.py test emergency
   ```

3. Les téléphones affichent « Alarme de test ». Attendez une minute : elle sonne encore.
4. Confirmez-la sur un téléphone. Les autres reçoivent « Confirmé par ... ».
5. Regardez le résultat :

   ```
   venv/bin/python alarm_cmd.py list
   ```

   La dernière ligne affiche `acknowledged by` et le nom.

`alarm_cmd.py test` sans « emergency » envoie un seul message normal, par exemple après
l'ajout d'un contact.

Refaites le test de temps en temps, et quand quelqu'un a un nouveau téléphone.

## Tous les réglages

| Réglage | Signification |
|---|------------|
| `enabled` | `true` : activé. `false` : le service n'envoie rien |
| `app_token` | l'API Token de Pushover |
| `home_name` | affiché au début de chaque titre, utile avec plusieurs maisons. Peut rester vide |
| `language` | langue des messages : `en`, `de` ou `fr` |
| `gmail` | adresse Gmail et mot de passe d'application pour l'envoi. Sans e-mail, laissez les deux vides |
| `email_only` | adresses auxquelles les routines peuvent écrire, mais qui ne reçoivent pas d'alarmes, par exemple `["service@example.com"]` |
| `contacts` | jusqu'à 10 personnes. `name` est affiché à la confirmation ; `user_key` pour les alarmes sur le téléphone ; `email` pour les copies. Un contact a besoin d'au moins l'un des deux |
| `types` | priorité de chaque type d'alarme : `off`, `normal`, `high` ou `emergency`. `custom` est une alarme d'une routine qui n'indique pas de priorité |
| `knx` | capteurs qui déclenchent une alarme, voir plus bas |

Au moins un contact a besoin d'une `user_key`. L'e-mail seul ne déclenche pas d'alarme sur
un téléphone, et personne ne pourrait la confirmer.

Utilisez la User Key de chaque personne, pas la clé d'un groupe Pushover : vous voyez ainsi
qui a confirmé.

## Capteurs d'eau et autres capteurs KNX

Ajoutez un élément par capteur sous `knx` :

```json
"knx": [
  {
    "address": "1/2/3",
    "name": "Capteur d'eau cuisine",
    "alarm_value": true,
    "priority": "emergency"
  },
  {
    "address": "1/2/4",
    "name": "Capteur d'eau cave",
    "alarm_value": true,
    "priority": "emergency"
  }
]
```

- `address` : l'adresse de groupe sur laquelle le capteur envoie son état. Votre
  installateur la trouve dans ETS.
- `name` : affiché dans l'alarme, par exemple « Capteur d'eau cuisine signale une
  alarme. »
- `alarm_value` : `true` si le capteur envoie 1 en cas d'alarme, `false` s'il envoie 0.
- `priority` : comme dans le tableau ci-dessus.

Un capteur déclenche une seule alarme jusqu'à son retour à la normale. Ce retour n'arrête
pas une alarme que personne n'a confirmée : quelqu'un doit aller voir.

Testez chaque capteur pour de vrai, par exemple avec un chiffon humide sur le capteur
d'eau.

## Alarmes et e-mails de routines

Dans le chat Aragon, vous pouvez créer des routines qui envoient une alarme ou un e-mail :

- « Quand le congélateur de la cave dépasse -10 degrés pendant 30 minutes, envoie une
  alarme "Le congélateur se réchauffe". »
- « Chaque jour à 6h, envoie un e-mail à anna@example.com avec un rapport sur les problèmes
  du système Aragon. »

Une alarme va à tous les contacts. Un e-mail ne va qu'aux adresses des réglages : le champ
`email` d'un contact, ou une adresse sous `email_only`. Plus d'exemples :
[Aragon Routines](routines-user-guide.fr.md#alarmes-sur-le-téléphone).

- Pour un capteur d'eau, utilisez soit le réglage `knx`, soit une routine, pas les deux.
  Sinon, chaque alarme arrive deux fois. Le réglage `knx` est plus sûr : il remarque aussi
  une fuite qui a commencé pendant un redémarrage du Maestro.
- La même routine ne déclenche pas de deuxième alarme dans les 10 minutes.
- Les routines peuvent envoyer jusqu'à 10 e-mails par heure.

Pour essayer le rapport sans routine :

```
venv/bin/python alarm_cmd.py report anna@example.com
```

Il arrive en une à trois minutes. Ajoutez `detailed` à la fin pour le rapport avec chaque
contrôle.

## Si quelque chose ne fonctionne pas

Lancez d'abord la vérification :

```
cd /opt/aragon-maestro/aragon-alarm
venv/bin/python alarm_cmd.py check
```

| Ce que vous voyez | Que faire |
|------|---------|
| `config.json is not valid JSON (line 12)` | regardez cette ligne et la précédente : souvent, il manque une virgule ou un guillemet |
| `app_token must be 30 letters and digits` | l'API Token est incomplet, ou le texte d'exemple est encore là |
| `switched off, or app_token or contacts are missing` | mettez `enabled` sur `true` ; saisissez le token et au moins une `user_key` |
| `FAIL` à côté du nom d'un contact | la User Key est fausse, l'API Token est faux (alors pour tous), ou la personne n'a aucun appareil actif dans Pushover |
| `Gmail refused the address or app password` | créez un nouveau mot de passe d'application. Il cesse de fonctionner quand le mot de passe Google a été changé |
| `email contacts, but gmail address or app_password is missing` | remplissez `gmail`, ou supprimez l'`email` des contacts |
| Tout est `OK`, mais le téléphone reste muet | voir [Configurer Pushover, étape 3](pushover-setup-guide.fr.md#étape-3-entendre-une-urgence-même-la-nuit) |
| Tout est `OK`, mais aucun message n'arrive | vérifiez dans Pushover que le téléphone est actif et que l'essai n'est pas terminé |
| Chaque alarme arrive deux fois | le Maestro envoie aussi des messages Pushover depuis un de vos onglets Node-RED : désactivez cet onglet |
| L'e-mail n'arrive pas | regardez dans le dossier spam |

**Lancez la vérification après chaque modification.** Si le fichier de réglages contient une
erreur, le service n'utilise les derniers réglages corrects que jusqu'au prochain
redémarrage, et le Maestro redémarre chaque nuit. Ensuite, aucune alarme ni aucun e-mail
n'est envoyé tant que l'erreur n'est pas corrigée. Le rapport du système dans le chat Aragon
affiche une telle erreur (« Est-ce que tout va bien avec le Maestro ? »). Si votre rapport
quotidien par e-mail n'arrive plus, posez-y la question.

Plus de détails pour l'assistance :

```
systemctl status aragon-alarm
journalctl -u aragon-alarm -n 50
```

## Bon à savoir

- **Pas d'internet à la maison :** le Maestro réessaie pendant une journée. Le message
  indique quand l'événement a eu lieu, pas seulement quand il est arrivé.
- **Redémarrage du Maestro :** une alarme en cours continue ensuite.
- **Un capteur en panne ou sans connexion ne déclenche pas d'alarme.**
- **Vos données :** le nom de la maison, la pièce et l'événement passent par Pushover, et avec
  l'e-mail par Google. Dites à vos contacts que vous avez saisi leurs données.
- **Vos codes** sont dans le fichier de réglages, que seul root peut lire. Ne copiez pas ce
  fichier dans des e-mails ou des chats.
- **Désactiver :** mettez `enabled` sur `false`.
