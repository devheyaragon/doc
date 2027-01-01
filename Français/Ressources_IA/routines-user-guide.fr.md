# Aragon Routines : créer des automatisations dans le chat

Avec Aragon Routines, vous créez des automatisations pour votre maison en les
décrivant avec vos propres mots dans le chat Aragon de votre Maestro :

- « Chaque jour de semaine à 6h45, allume la lumière de la cuisine. »
- « Au coucher du soleil, ferme les volets du salon. »
- « Quand la porte d'entrée s'ouvre après 22h, dis "La porte d'entrée est
  ouverte" dans la chambre. »

Le chat transforme votre demande en routine, la vérifie, vous montre ce
qu'elle fera, et ne l'enregistre qu'avec votre accord. La routine s'exécute
ensuite sur le Maestro lui-même, jour et nuit, que le chat soit ouvert ou non.
Pour s'exécuter, une routine n'a pas besoin d'AI Boost.

Cette première version du guide couvre le chat Aragon de votre Maestro avec AI Boost. Les routines nécessitent aragon-ai 2.3.6 ou plus récent ; les dates et les attentes entre deux actions nécessitent 2.3.14 ou plus récent.
Les déclencheurs sur un appel à l'aide, sur la réponse à une question et sur un événement sonore nécessitent
aragon-ai 2.3.15 et la Voice Application du 19/12/2026 ou plus récente. Les questions et les phrases pour l'IA
nécessitent aragon-ai 2.3.16 et la Voice Application du 20/12/2026 ou plus récente. Les conditions jour et nuit,
et la question du chat quand l'heure ou les appareils manquent, nécessitent aragon-ai 2.3.19 ou plus récent.
Le mot d'activation comme déclencheur, « une fenêtre est ouverte » et l'annonce des fenêtres ouvertes nécessitent
aragon-ai 2.3.22 ; attendre la fin de la conversation nécessite aussi la Voice Application du 24/12/2026 ou plus
récente. Remettre un appareil comme avant nécessite aragon-ai 2.3.23. Les heures au hasard, les périodes, le comptage
et les attentes de plus d'une heure nécessitent aragon-ai 2.3.25. Les alarmes sur le téléphone et les e-mails
nécessitent aragon-ai 2.3.26 et aragon-maestro 2.11.0. Les adresses de groupe KNX avec une passerelle qui n'est
pas entièrement KNX nécessitent aragon-ai 2.3.32 et aragon-maestro 2.15.1. N'importe quelle lumière d'une pièce
comme déclencheur nécessite aragon-ai 2.3.38 et aragon-maestro 2.16.0.
Les boutons pour enregistrer nécessitent aragon-ai 2.3.39.

## Sommaire

- [Ce dont vous avez besoin](#ce-dont-vous-avez-besoin)
- [Créer une routine](#créer-une-routine)
  - [Comment commencer](#comment-commencer)
  - [Votre langue](#votre-langue)
- [De quoi se compose une routine](#de-quoi-se-compose-une-routine)
- [Exemples par cas d'usage](#exemples-par-cas-dusage)
  - [À une heure de la journée](#à-une-heure-de-la-journée)
  - [Pendant une période, ou à une heure au hasard](#pendant-une-période-ou-à-une-heure-au-hasard)
  - [Au lever ou au coucher du soleil, à l'aube, à midi ou au crépuscule](#au-lever-ou-au-coucher-du-soleil-à-laube-à-midi-ou-au-crépuscule)
  - [Quand un appareil change](#quand-un-appareil-change)
  - [Quand une lumière s'allume ou s'éteint dans une pièce](#quand-une-lumière-sallume-ou-séteint-dans-une-pièce)
  - [Quand une valeur franchit un seuil](#quand-une-valeur-franchit-un-seuil)
  - [Quand une adresse de groupe KNX reçoit une valeur (pour les installateurs)](#quand-une-adresse-de-groupe-knx-reçoit-une-valeur-pour-les-installateurs)
  - [Sur une phrase prononcée de votre choix](#sur-une-phrase-prononcée-de-votre-choix)
  - [Pendant que vous parlez à Aragon (mot d'activation)](#pendant-que-vous-parlez-à-aragon-mot-dactivation)
  - [Remettre comme avant](#remettre-comme-avant)
  - [Seulement si une condition est remplie](#seulement-si-une-condition-est-remplie)
  - [Si une fenêtre est ouverte, et lesquelles](#si-une-fenêtre-est-ouverte-et-lesquelles)
  - [Compter combien de fois quelque chose arrive](#compter-combien-de-fois-quelque-chose-arrive)
  - [Avec un délai, une fois par jour, ou pas trop souvent](#avec-un-délai-une-fois-par-jour-ou-pas-trop-souvent)
  - [Après un appel à l'aide](#après-un-appel-à-laide)
  - [Poser une question](#poser-une-question)
  - [La météo, une recherche ou les actualités](#la-météo-une-recherche-ou-les-actualités)
  - [Sur un événement sonore](#sur-un-événement-sonore)
  - [Ce qu'une routine peut faire](#ce-quune-routine-peut-faire)
- [Exemples à essayer](#exemples-à-essayer)
  - [Matin et soir](#matin-et-soir)
  - [Une seule fois ou à quelques dates](#une-seule-fois-ou-à-quelques-dates)
  - [Lumières, volets et climat](#lumières-volets-et-climat)
  - [Portes, fenêtres et présence](#portes-fenêtres-et-présence)
  - [Appel à l'aide et soins](#appel-à-laide-et-soins)
  - [Alarmes sur le téléphone](#alarmes-sur-le-téléphone)
  - [E-mails](#e-mails)
  - [Questions pour l'IA (AI Boost)](#questions-pour-lia-ai-boost)
  - [Sons (détection des sons)](#sons-détection-des-sons)
  - [Attentes et délais](#attentes-et-délais)
  - [Pour les installateurs (adresses de groupe)](#pour-les-installateurs-adresses-de-groupe)
- [Gérer vos routines](#gérer-vos-routines)
- [Avertissements dans l'aperçu](#avertissements-dans-laperçu)
- [Sécurité intégrée](#sécurité-intégrée)
- [Pas encore possible](#pas-encore-possible)
- [Bon à savoir](#bon-à-savoir)

## Ce dont vous avez besoin

- **AI Boost configuré et activé** sur votre Maestro. Si ce n'est pas
  encore fait, voir [Configurer AI Boost](cloud-ai-server-setup-guide.fr.md).
- **Vos pièces, appareils et satellites configurés** sur la page du Maestro.
  Une routine ne peut utiliser que ce que le Maestro connaît.
- Pour les routines qui réagissent à des **appareils ou à des valeurs KNX**
  (une lumière allumée, une température, un contact de fenêtre) : une
  passerelle tout-KNX (all-KNX) avec le service KNX d'Aragon. Les routines qui
  s'exécutent à une heure, au lever ou au coucher du soleil, ou sur une phrase
  prononcée fonctionnent avec toutes les passerelles.
- Pour les routines sur une **adresse de groupe KNX** avec une autre passerelle : une
  **interface KNX**, configurée sur la page du Maestro sous **Passerelle et appareils**.

## Créer une routine

1. Ouvrez le chat avec **Chat IA Aragon** en haut de la page du Maestro.
   **Aragon Routines** est déjà activé dans chaque nouvelle conversation.
2. Décrivez ce qui doit se passer, quand et où. Nommez la pièce, l'appareil
   et le satellite comme sur la page du Maestro.
3. Le chat consulte vos pièces, appareils et satellites, vérifie chaque
   commande auprès du Maestro et vous montre un **aperçu** : quand la routine
   s'exécute, ce qu'elle fait, et d'éventuels avertissements.
4. Lisez l'aperçu. Si quelque chose ne va pas, dites-le (« mets plutôt 7h »,
   « seulement en semaine »). Le chat modifie la routine et montre un nouvel
   aperçu.
5. Quand tout est juste, cliquez sur **Oui, enregistre-la** au-dessus de la
   zone de texte, ou répondez **oui**, dans n'importe quelle langue (« oui »,
   « yes », « ja », « sí »...). Ce n'est qu'alors que la routine est
   enregistrée, et elle est active immédiatement.

Le chat vous montre l'aperçu avant d'enregistrer une routine. Il ne
l'enregistre tout de suite que si votre demande le dit déjà, par exemple
« ... et enregistre-la directement ».

### Comment commencer

Une demande qui dit quand quelque chose doit se passer (« chaque jour à 7h »,
« quand je dis ... », « dans 10 minutes ») devient une routine sans rien de
plus. Une demande que le chat peut exécuter tout de suite est exécutée tout de
suite : « Allume la lumière de la cuisine et dis bonjour » allume la lumière
maintenant. Pour être sûr d'obtenir une routine, commencez par « Crée une
routine : » ou « Crée une routine qui ... » :

- « Crée une routine : quand je dis "bonjour", allume la lumière de la cuisine
  et dis "bonjour". »
- « Crée une routine qui éteint les lumières partout chaque jour à 23h. »
- Dans d'autres langues aussi : « Skapa en rutin: ... », « Crea una rutina:
  ... », « Maak een routine: ... ».

Si la demande ne dit pas quand ou avec quels appareils, le chat pose la
question avant de préparer une routine, au lieu de choisir à votre place.
« Allume la lumière le matin » reçoit une question : à quelle heure, quels
jours et quelles lumières. Le matin et le soir sont toujours demandés, car ils
suivent votre journée, pas le soleil. « La nuit » et « quand il fait nuit » ne
demandent pas de question (voir
[Seulement si une condition est remplie](#seulement-si-une-condition-est-remplie)).

### Votre langue

Vous pouvez écrire dans toutes les langues prises en charge par AI Boost. Le
chat répond dans votre langue. Les commandes que la routine envoie au Maestro
sont traduites dans la langue du Maestro et vérifiées avant l'enregistrement
de la routine.

Les textes que la routine **prononce** gardent vos propres mots. Ils sont dits
avec la voix de cette langue, si le Maestro en a une : les voix propres du
Maestro (anglais, allemand, français) et la voix de la langue parlée à la
maison (sur la page Voix). S'il n'y a pas de voix pour la langue du
texte, l'aperçu vous en avertit, et le texte serait lu avec la voix anglaise.
Vous pouvez alors écrire le texte dans une langue qui a une voix, ou choisir
cette langue comme langue parlée à la maison.

Toutes ces demandes créent une routine, chacune dans sa langue :

- « Skapa en rutin: varje vardag kl. 6:45, tänd lampan i köket. » (suédois)
- « Todos los días a las 7:00, abre las persianas del dormitorio. » (espagnol)
- « Make a routine: when I say 'good night', turn off all the lights. »
  (anglais)
- « Quando la porta d'ingresso si apre dopo le 22:00, accendi la luce nel
  corridoio. » (italien)

## De quoi se compose une routine

Chaque routine a :

| Partie | Ce que c'est | Exemples |
| --- | --- | --- |
| **Un déclencheur** | Ce qui la lance | une heure fixe ou au hasard (chaque semaine, pendant une période ou aux dates que vous indiquez), le lever ou le coucher du soleil, un appareil qui change, une valeur qui franchit un seuil, une phrase prononcée, le mot d'activation, la réponse à un appel à l'aide, la réponse à une question, un événement sonore |
| **Conditions** (facultatif) | Ce qui doit aussi être vrai au lancement | seulement entre 22h et 6h ; seulement la nuit (entre le coucher et le lever du soleil) ; seulement si le volet est ouvert ; seulement si l'une des fenêtres est ouverte |
| **Options** (facultatif) | Comment elle s'exécute | attendre d'abord 10 minutes ; au plus une fois par jour ; au moins une heure entre deux exécutions |
| **Actions** (une ou plusieurs) | Ce qu'elle fait | une commande du Maestro, un message parlé, une question oui/non, une phrase pour l'IA (la météo, une recherche), une valeur KNX, une attente entre deux actions, compter |

## Exemples par cas d'usage

Les exemples utilisent des pièces et appareils comme « Salon » ou « Sofa ».
Utilisez vos propres noms.

### À une heure de la journée

- « Chaque jour à 7h, ouvre les volets de la chambre. »
- « Chaque jour de semaine à 6h45, allume la lumière de la cuisine. »
- « Le samedi et le dimanche à 9h, ouvre tous les volets. »
- « Chaque jour à 23h, éteins les lumières partout. »

Les jours peuvent être tous les jours, les jours de semaine (du lundi au
vendredi) ou les jours de la semaine que vous nommez.

- « Demain à 8h, ouvre les volets de la chambre. »
- « Les 22 et 24 décembre à 17h, allume les lumières du jardin. »
- « Dans 10 minutes, éteins la lumière du bureau. »

Au lieu des jours de la semaine, une routine peut s'exécuter aux dates que vous
indiquez (jusqu'à 31, dans l'année qui vient) : une seule fois ou à quelques
dates. Cela marche aussi avec le lever et le coucher du soleil. Pour « allumer
à 17h et éteindre à 23h », le chat crée deux routines avec les mêmes dates.
Avant l'enregistrement, le chat demande ce qui doit se passer après la dernière
date : la routine peut se supprimer elle-même, ou rester dans la liste comme
terminée. Une routine terminée est en pause ; donnez-lui de nouvelles dates pour
la réutiliser, ou supprimez-la.

### Pendant une période, ou à une heure au hasard

- « Pendant les deux prochaines semaines, allume les lumières du salon entre 17h
  et 19h chaque jour. Éteins-les 3 heures plus tard. »
- « Jusqu'au 15 janvier, ferme les volets chaque jour au coucher du soleil. »
- « Du 1er au 26 février, les jours de semaine à 6h30, allume la lumière de la
  cuisine. »

« Entre 17h et 19h » veut dire une fois par jour à une heure au hasard,
différente chaque jour. La maison paraît ainsi habitée pendant votre absence. La
plage doit tenir dans une même journée. Si vous voulez « allumer à 17h et
éteindre à 19h », dites-le ainsi.

« 3 heures plus tard » compte à partir de l'heure tirée au hasard. Si vous mettez
la routine en pause ou la supprimez pendant ces 3 heures, les lumières restent
allumées.

Une période peut couvrir tous les jours ou les jours de la semaine que vous
nommez. Le premier et le dernier jour sont compris, et l'aperçu indique les deux
dates. Après le dernier jour, la routine se supprime elle-même ou reste dans la
liste comme terminée, selon votre choix.

### Au lever ou au coucher du soleil, à l'aube, à midi ou au crépuscule

- « Chaque jour au coucher du soleil, ferme les volets du salon. »
- « 30 minutes après le lever du soleil, dis "Bonjour, il est l'heure de se
  lever" sur le satellite de la chambre. »
- « 15 minutes avant le coucher du soleil, allume la lumière du jardin. »
- « Les jours de semaine au lever du soleil, ouvre les volets de la cuisine,
  mais pas avant 6h et pas après 7h30. »

Les heures du soleil sont calculées chaque jour pour le lieu enregistré sur
votre Maestro. « Pas avant » et « pas après » gardent une routine solaire dans
les heures que vous voulez, par exemple en été et en hiver.

### Quand un appareil change

- « Quand la lumière Sofa du salon est allumée, dis "Lumière allumée" sur le
  satellite du salon. »
- « Quand le volet du bureau descend, éteins la lampe du bureau. »
- « Quand la lumière du couloir est allumée à l'interrupteur, allume la
  lumière de l'escalier. »

« À l'interrupteur » (actionné à la main) signifie que la routine ne réagit
qu'au bouton-poussoir ou à l'interrupteur, pas aux commandes vocales, aux
applications ou aux autres automatisations. Sans cette précision, la routine
réagit à chaque changement.

Un redémarrage du Maestro n'est pas un changement : si la fenêtre était ouverte avant et
l'est encore après, « Quand la fenêtre s'ouvre, … » ne s'exécute pas de nouveau.

### Quand une lumière s'allume ou s'éteint dans une pièce

- « Quand une lumière s'allume dans la cuisine, mets-y de la musique. »
- « Quand toutes les lumières de la cuisine sont éteintes, arrête la musique. »
- « Quand une lumière s'allume dans le couloir après 23h, dis "Quelqu'un est
  debout" dans la chambre. »

Vous ne nommez aucune lampe : toutes les lumières et tous les variateurs de la
pièce comptent, peu importe qui les actionne. Les lumières ajoutées plus tard
comptent aussi. L'aperçu nomme les lumières trouvées.

- **Une lumière s'allume** : la routine s'exécute une fois, pour la première
  lumière. Une deuxième lumière ou un variateur réglé autrement ne la relance
  pas. Elle est de nouveau prête quand toutes les lumières de la pièce sont
  éteintes.
- **Toutes les lumières sont éteintes** : la routine s'exécute une fois, quand
  la dernière lumière s'éteint.
- « À l'interrupteur » fonctionne ici aussi : seule compte alors une lumière
  actionnée à la main.
- Un redémarrage du Maestro alors qu'une lumière est allumée ne lance pas la
  routine.
- Une prise ne compte pas comme une lumière, même avec une lampe branchée. L'installateur
  peut définir cet appareil comme lumière.

Il faut pour cela une passerelle all-KNX. Pour une seule lampe, nommez-la
(« Quand la lumière Sofa est allumée, … »).

### Quand une valeur franchit un seuil

Pour les capteurs et les variateurs : température, luminosité, vent, niveau
d'un variateur.

- « Quand la température du salon dépasse 26 degrés, ferme les volets du
  salon. »
- « Quand la luminosité extérieure reste sous 50 lux pendant 5 minutes,
  allume la lumière du couloir. »
- « Quand la vitesse du vent dépasse 10 m/s, remonte le store. »

Une routine de seuil s'exécute une fois quand la valeur franchit le seuil, et
est de nouveau prête après le retour de la valeur (vous pouvez nommer le
niveau auquel elle se réarme, par exemple « et seulement de nouveau après
être redescendue sous 24 degrés »). « Pendant 5 minutes » signifie que la
valeur doit d'abord rester au-delà du seuil aussi longtemps.

### Quand une adresse de groupe KNX reçoit une valeur (pour les installateurs)

- « Quand l'adresse de groupe 1/5/4 reçoit 1, allume la lumière du bureau. »
- « Quand 3/1/10 dépasse 800, ferme tous les volets. »

N'utilisez une adresse de groupe que pour ce qui n'est pas un appareil de la
maison, par exemple un bouton mural ou une adresse centrale. Pour une lampe, un
volet ou un autre appareil, décrivez plutôt l'appareil (« Quand la lumière Sofa
est allumée, … ») : le chat surveille l'appareil lui-même et n'a pas besoin
d'adresse. Le chat demande l'adresse de groupe et son type de point de données
(DPT) ; l'installateur les trouve dans le projet ETS. Une adresse marche/arrêt
nécessite aragon-ai 2.3.8 ou plus récent.

« Reçoit » signifie qu'une valeur est envoyée à l'adresse, même si c'est la même valeur
qu'avant. Si l'adresse est seulement lue, par exemple avec **Lire la valeur** sur la page
**Alarmes**, la routine ne s'exécute pas.

Avec une passerelle qui n'est pas entièrement KNX, il faut une interface KNX, voir
[Ce dont vous avez besoin](#ce-dont-vous-avez-besoin).

### Sur une phrase prononcée de votre choix

- « Quand je dis "soirée cinéma", ferme les volets du salon et règle la
  lumière Sofa à 20 pour cent. »
- « Quand quelqu'un dit "bonne nuit", éteins toutes les lumières et dis "Dors
  bien" sur le satellite qui l'a entendu. »

Dites la phrase en entier, telle que vous l'avez écrite. Si la phrase est
aussi une commande ordinaire du Maestro, le Maestro exécute la commande et la
routine s'exécute en plus. Une réponse parlée peut aller au satellite qui a
entendu la phrase.

### Pendant que vous parlez à Aragon (mot d'activation)

Une routine peut se lancer dès qu'un satellite entend le mot d'activation,
avant que vous ne disiez la commande, et attendre la fin de la conversation :

- « Quand le mot d'activation est entendu dans le salon et que le ventilateur
  est allumé, éteins le ventilateur, attends la fin de la conversation, puis
  rallume-le. »

La conversation est terminée quand la réponse a été dite, même si AI Boost a
besoin de quelques secondes, ou quand plus rien ne sera dit. Après une commande
sans réponse parlée, cela prend quelques secondes. La routine attend au plus
une minute, ou jusqu'à 10 minutes si vous le demandez.

Si vous ne nommez pas de satellite, la routine se lance sur tous. Dans
l'exemple, « et que le ventilateur est allumé » évite d'allumer un ventilateur
qui était éteint.

### Remettre comme avant

Une routine peut retenir l'état d'un appareil et le rétablir plus tard : la
luminosité d'un variateur, la position d'un volet, la température de consigne,
ou allumé et éteint.

- « Quand le mot d'activation est entendu dans le salon, baisse la lumière de la
  table à 10 pour cent pendant que je parle à Aragon, puis remets-la comme
  avant. »
- « Quand la fenêtre du salon s'ouvre, règle le chauffage du salon sur 7 degrés.
  Quand elle se ferme, remets le chauffage comme avant. »

Le deuxième exemple donne deux routines qui vont ensemble : gardez-les ou
supprimez-les toutes les deux.

Si vous ou autre chose changez l'appareil entre-temps, il reste comme il est
maintenant : une lumière que vous éteignez pendant la conversation reste
éteinte.

Le chauffage est toujours remis à la température retenue, pour qu'une pièce ne
reste pas froide par erreur. Cela remplace aussi une température réglée pendant
que la fenêtre est ouverte : réglez la température voulue après l'avoir fermée.

Vous pouvez demander l'autre comportement dans votre demande ; l'aperçu indique
lequel s'applique.

Cela marche avec les appareils KNX de la liste du Maestro, pas avec la musique,
les scènes ou un téléviseur.

### Seulement si une condition est remplie

- « Quand la porte d'entrée s'ouvre entre 22h et 6h, allume la lumière du
  couloir. »
- « À 8h, ouvre les volets de la chambre, mais seulement si le contact de
  fenêtre est fermé. »
- « Quand la porte d'entrée s'ouvre la nuit, allume la lumière du couloir. »
- « Quand le détecteur de mouvement du couloir voit quelqu'un et qu'il fait
  nuit, règle la lumière du couloir sur 20 pour cent. »

Toutes les conditions doivent être remplies au moment du déclenchement.

« La nuit » et « quand il fait nuit » veulent dire entre le coucher et le lever
du soleil ; « le jour » ou « dans la journée », entre le lever et le coucher du
soleil. Les heures du soleil sont calculées chaque jour pour le lieu enregistré
sur votre Maestro : la nuit est donc plus longue en hiver qu'en été. Pour des
limites plus sombres, dites « après le crépuscule » ou « quand il fait
complètement nuit » : la nuit va alors du crépuscule à l'aube. Vous pouvez
aussi décaler les deux limites : « la nuit, à partir de 30 minutes après le
coucher du soleil » fait commencer la nuit 30 minutes après le coucher du
soleil et finir 30 minutes avant son lever (jusqu'à 2 heures). L'aperçu indique
les limites, par exemple « seulement la nuit, entre le coucher et le lever du
soleil ».

« Sombre dans la pièce » utilise un capteur de luminosité de cette pièce, si le
Maestro en connaît un. Le jour et la nuit des Super Scenes sont des heures
fixes réglées sur la page du Maestro ; le jour et la nuit d'une routine suivent
le soleil.

### Si une fenêtre est ouverte, et lesquelles

Une condition peut porter sur plusieurs appareils et être remplie quand au
moins l'un d'eux est dans un état donné. Un texte parlé peut nommer ceux qui le
sont :

- « Quand la porte d'entrée s'ouvre et que l'une des fenêtres est ouverte, dis
  dans le couloir quelles fenêtres sont ouvertes. »
- « Chaque jour à 22h, dis dans le salon quelles lumières sont encore allumées.
  Si aucune n'est allumée, dis "Toutes les lumières sont éteintes." »

La routine dit alors, par exemple : « Encore ouvertes : la fenêtre de la
cuisine, la fenêtre de la salle de bain et la porte du balcon. » Sans texte
pour « aucune », rien n'est dit quand rien n'est ouvert.

Le chat choisit les appareils d'après leurs noms sur la page du Maestro et
écrit comment ils sont prononcés, dans la langue du texte. L'aperçu les
énumère : vérifiez que toutes vos fenêtres y sont. Une fenêtre ajoutée plus
tard n'est pas incluse tant que vous ne modifiez pas la routine. Il faut pour
cela des contacts de fenêtre ou de porte connus du Maestro ; s'il n'y en a pas,
le chat vous le dit.

### Compter combien de fois quelque chose arrive

- « Compte combien de fois la porte d'entrée s'ouvre chaque jour, et dis-le-moi à
  21h dans le salon. »

Le chat crée deux routines qui vont ensemble : l'une compte, l'autre dit le
nombre, par exemple « Ouvertures de la porte d'entrée aujourd'hui : 5. »
Gardez-les ou supprimez-les toutes les deux.

Le compteur repart de 0 chaque jour à minuit. Compter sur une semaine ou un mois
n'est pas possible.

### Avec un délai, une fois par jour, ou pas trop souvent

- « Si la lumière Sofa est allumée entre 22h et 6h, éteins-la de nouveau après
  10 minutes. »
- « Quand la lumière de la salle de bain s'allume, allume la ventilation 2
  minutes plus tard, mais pas si la lumière a été éteinte entre-temps. »
- « Quand le détecteur de mouvement du couloir se déclenche, allume la
  lumière du couloir, au plus une fois par jour. »
- « Quand on sonne à la porte, dis "Quelqu'un est à la porte" sur tous les
  satellites, au plus une fois toutes les 5 minutes. »

Après un délai, les conditions sont vérifiées de nouveau avant que la routine
n'agisse.

### Après un appel à l'aide

Un appel à l'aide commence quand quelqu'un dit « aide » à un satellite : le
Maestro demande « Dois-je appeler à l'aide maintenant ? ». Une routine peut se
lancer sur la réponse :

- « Quand on répond non à un appel à l'aide, attends 10 minutes et dis
  "J'espère que tout va toujours bien. Si vous avez besoin de quelque chose,
  appelez simplement à l'aide" sur le satellite qui a posé la question. »
- « Quand on répond oui à un appel à l'aide, allume toutes les lumières. »
- « Quand un appel à l'aide reste sans réponse, allume la lumière du
  couloir. »
- « Quand l'aide est appelée, ouvre les volets de la chambre. »

« Le satellite qui a posé la question » est celui où l'appel à l'aide a
commencé. Une routine se lance sur l'appel à l'aide, elle ne le remplace pas :
l'appel à l'aide lui-même fonctionne comme avant.

### Poser une question

Une routine peut poser une question oui/non sur un satellite et dire quelque
chose après la réponse :

- « Chaque soir à 20h, demande dans la cuisine "As-tu pris ton médicament ?".
  Si oui, dis "Bien.", si non, dis "Prends-le maintenant, s'il te plaît.", si
  personne ne répond, dis "N'oublie pas ton médicament." »
- « Chaque jour de semaine à 7h30, demande dans le couloir "As-tu tes clés ?".
  Si non, dis "Elles sont sur l'étagère." »

Tout cela forme une seule routine. Sans texte pour une réponse, rien n'est dit
après cette réponse. La personne répond par oui ou par non ; avec AI Boost
aussi dans la langue parlée à la maison, et une réponse plus longue comme
« Oui, je l'ai pris » compte aussi. Si personne ne répond dans les 10 secondes
environ, la question est considérée comme sans réponse.

Pour faire autre chose que parler après une réponse, par exemple allumer une
lumière, le chat crée une seconde routine qui se lance sur cette réponse :

- « Si la réponse à la question du médicament est non, allume la lumière de la
  cuisine. »

La question est dite avec la voix de la langue parlée à la maison (sinon avec
la voix propre du Maestro) : écrivez-la donc dans cette langue. L'aperçu vous
avertit si ce n'est pas le cas.

### La météo, une recherche ou les actualités

Une routine peut dire une phrase au Maestro comme si vous l'aviez dite sur un
satellite. La réponse y est dite :

- « Quand je dis "Bonjour", allume la lumière de la cuisine, dis "Bonjour",
  puis lis la météo du jour. »
- « Chaque jour à 7h, donne-moi la météo du jour sur le satellite de la
  chambre. »
- « Chaque dimanche à 10h, demande au Maestro les dernières actualités, sur le
  satellite de la cuisine. »

Avec AI Boost, cela marche pour tout ce que vous pouvez demander à la voix :
la météo, une recherche, les actualités, un calcul ou une commande dans la
langue parlée à la maison. Sans AI Boost, seules les commandes propres du
Maestro marchent ; l'aperçu vous le signale.

### Sur un événement sonore

Avec la détection des sons (Sound Event Detection) activée, une routine peut se
lancer quand le Maestro entend une alarme (détecteur de fumée, sirène), un son
humain, un son domestique ou un animal :

- « Quand un son d'alarme est entendu, dis "Une alarme sonne" sur tous les
  satellites. »
- « Quand un chien aboie un moment, allume la lumière du jardin. »

Les événements sonores valent pour toute la maison : pour un son, une routine
ne peut pas répondre « sur le satellite qui l'a entendu ».

### Ce qu'une routine peut faire

- **Toute commande du Maestro** : lumières, variateurs, volets, scènes,
  chauffage, musique, comme vous le diriez au Maestro. « Éteins les lumières
  partout », « Règle le chauffage du bureau à 21 degrés », « Lance la scène
  Soirée ».
- **Plusieurs actions dans l'ordre** : « ferme les volets, puis baisse la
  lumière à 30 pour cent ».
- **Toutes les pièces sauf certaines** : « Ferme les volets dans toutes les
  pièces sauf la chambre. »
- **Dire un message** : sur un satellite, sur le satellite qui a entendu une
  phrase prononcée ou posé la question de l'appel à l'aide, ou sur tous les
  satellites.
- **Poser une question oui/non** sur un satellite, avec ce qu'il faut dire
  après oui, non ou sans réponse (voir [Poser une question](#poser-une-question)).
- **Dire une phrase au Maestro** comme si elle était dite sur un satellite,
  avec la réponse dite là : la météo, une recherche, les actualités (voir [La météo, une recherche ou les actualités](#la-météo-une-recherche-ou-les-actualités) ;
  AI Boost).
- **Écrire une valeur KNX** sur un appareil, par appareil et commande. Écrire
  directement sur une adresse de groupe n'est possible que dans ce chat, pour
  les installateurs.
- **Attendre entre deux actions** : « allume la lumière du couloir, attends
  5 minutes, éteins-la ». Toutes les attentes d'une routine durent au plus
  12 heures au total. Si le Maestro redémarre pendant une attente, la routine
  continue ensuite. Une routine peut aussi attendre la fin de la conversation
  sur un satellite (voir
  [Pendant que vous parlez à Aragon (mot d'activation)](#pendant-que-vous-parlez-à-aragon-mot-dactivation)). Le chat lui-même ne peut pas attendre : pour « allume la
  lumière, attends 5 secondes, éteins-la », il allume la lumière et propose une
  routine pour la suite.

## Exemples à essayer

Des demandes prêtes à copier dans le chat. Utilisez vos propres noms de pièces,
d'appareils et de satellites. Chaque exemple indique ce qu'il lui faut, s'il
faut plus qu'un Maestro habituel.

### Matin et soir

- « Chaque jour de semaine à 6h30, ouvre les volets de la chambre et dis
  "Bonjour, il est l'heure de se lever" sur le satellite de la chambre. »
- « Le samedi et le dimanche à 9h, ouvre tous les volets. »
- « Chaque jour au coucher du soleil, ferme les volets partout sauf dans le
  bureau. »
- « Chaque jour à 23h30, éteins les lumières partout. »
- « Quand je dis "Bonjour", ouvre les volets de la chambre, allume la lumière
  de la cuisine et lis la météo du jour. » (AI Boost)
- « Crée une routine : quand je dis "Bonne nuit", éteins toutes les lumières,
  ferme tous les volets et dis "Dors bien" sur le satellite qui l'a entendu. »
- « Todos los días laborables a las 6:30, abre las persianas del dormitorio. »
  (en espagnol)

### Une seule fois ou à quelques dates

- « Dans 20 minutes, éteins la lumière de la chambre des enfants. »
- « Demain à 6h, dis "Pense au vol de 9h" sur le satellite de la chambre. »
- « Les 24, 25 et 26 décembre à 16h, allume les lumières du jardin, et à 23h
  éteins-les. » (deux routines avec les mêmes dates)
- « Chaque jour du 1er au 7 janvier à 8h, règle le chauffage de la chambre
  d'amis à 21 degrés. » (commande du chauffage)
- « Nous sommes absents jusqu'au 9 janvier : allume la lumière du bureau entre 18h
  et 20h chaque jour, et éteins-la 2 heures plus tard. » (heure au hasard)

### Lumières, volets et climat

- « Quand la lumière Sofa est allumée à l'interrupteur après 22h, baisse-la à
  30 pour cent. »
- « Quand la lumière du couloir est allumée, éteins-la de nouveau après 5
  minutes. »
- « Quand une lumière s'allume dans la cuisine entre 6h et 9h, mets-y la radio. »
- « Quand la lumière Sofa est allumée la nuit, éteins-la de nouveau après une
  heure. »
- « Quand la température du salon dépasse 26 degrés, ferme les volets du
  salon. » (capteur de température)
- « Quand le vent dépasse 10 m/s, remonte le store, au plus une fois par
  heure. » (station météo)
- « Quand la luminosité extérieure passe sous 30 lux, allume la lumière du
  jardin. » (capteur de luminosité)

### Portes, fenêtres et présence

- « Quand la porte d'entrée s'ouvre entre 22h et 6h, allume la lumière du
  couloir et dis "La porte d'entrée est ouverte" dans la chambre. » (contact
  de porte)
- « Quand le détecteur de présence du couloir voit quelqu'un entre 18h et 6h,
  allume la lumière du couloir et éteins-la de nouveau 3 minutes plus tard. »
  (détecteur de présence)
- « À 22h, si la fenêtre de la salle de bain est encore ouverte, dis "La
  fenêtre de la salle de bain est ouverte" dans le salon. » (contact de
  fenêtre)
- « Quand la porte d'entrée s'ouvre et qu'il fait nuit, allume la lumière du
  couloir et de l'allée. » (contact de porte)
- « À 22h30, si l'une des fenêtres est ouverte, dis dans la chambre quelles
  fenêtres sont ouvertes. » (contacts de fenêtre)
- « Quand la fenêtre du bureau s'ouvre, règle le chauffage du bureau sur 7 degrés ;
  quand elle se ferme, remets-le comme avant. » (contact de fenêtre, thermostat)

### Appel à l'aide et soins

- « Quand on répond non à un appel à l'aide, attends 10 minutes et dis
  "J'espère que tout va toujours bien" sur le satellite qui a posé la
  question. »
- « Quand on répond oui à un appel à l'aide, allume les lumières de toute la
  maison. »
- « Chaque soir à 20h, demande dans le salon "As-tu pris ton médicament ?". Si
  oui, dis "Bien.", si non, dis "Prends-le maintenant, s'il te plaît.", si
  personne ne répond, dis "N'oublie pas ton médicament." »
- « Chaque jour à 15h, demande dans la cuisine "As-tu bu quelque chose ?". Si
  non, dis "Bois un verre d'eau, s'il te plaît." »
- « Skapa en rutin: fråga varje kväll kl. 20 i köket 'Har du tagit din
  medicin?'. Om ja, säg 'Bra.', om nej, säg 'Ta den nu.' » (en suédois ; les
  textes sont dits en suédois, le suédois doit donc être la langue parlée à la
  maison)
- « Si personne ne répond à la question du médicament, dis "Pense à ton
  médicament du soir" sur tous les satellites. »

### Alarmes sur le téléphone

Le service d'alarme doit être configuré avec vos contacts, sur la page **Alarmes** du Maestro :
voir
[Service d'alarme Aragon](alarm-service-user-guide.fr.md).

- « Quand le capteur d'eau de la cuisine détecte de l'eau, envoie une alarme
  d'urgence "Fuite d'eau dans la cuisine". » (capteur d'eau KNX) Une alarme
  d'urgence se répète sur les téléphones jusqu'à ce que quelqu'un la confirme.
- « Quand le congélateur de la cave dépasse -10 degrés pendant 30 minutes, envoie
  une alarme "Le congélateur se réchauffe". » (capteur de température)

### E-mails

Gmail doit être configuré sur la page **Alarmes** du Maestro. Une routine ne peut écrire qu'à
l'adresse e-mail d'un contact de cette page, ou à une adresse sous **E-mails des routines** :
voir [Service d'alarme Aragon](alarm-service-user-guide.fr.md#alarmes-et-e-mails-de-routines).

- « Chaque jour à 6h, envoie un e-mail à anna@example.com avec un rapport sur les
  problèmes du système Aragon. » Vous recevez un court résumé, même sans problème :
  si aucun e-mail n'arrive, vérifiez le Maestro ou sa connexion internet.
- « Chaque lundi à 6h, envoie un rapport technique détaillé du système Aragon à
  service@example.com. » Le rapport détaillé indique chaque contrôle.
- « Le 31 décembre à 18h, envoie un e-mail à anna@example.com : "Pensez à arrêter la
  pompe". »

### Questions pour l'IA (AI Boost)

- « Chaque jour à 7h, lis la météo du jour sur le satellite de la cuisine. »
- « Quand je dis "Quoi de neuf", donne-moi les dernières actualités sur le
  satellite qui l'a entendu. »
- « Chaque vendredi à 17h, demande au Maestro le temps qu'il fera ce week-end,
  sur le satellite du salon. »

### Sons (détection des sons)

- « Quand un son d'alarme est entendu, allume toutes les lumières et dis "Une
  alarme sonne" sur tous les satellites. »
- « Quand un chien aboie un moment entre 23h et 6h, allume la lumière du
  jardin. »

### Attentes et délais

- « Quand on sonne à la porte, dis "Quelqu'un est à la porte" sur tous les
  satellites, au plus une fois toutes les 5 minutes. » (sonnette sur le KNX)
- « Quand la lumière de la salle de bain s'allume, allume la ventilation 2
  minutes plus tard, mais pas si la lumière a été éteinte entre-temps. »
- « Allume la lumière de la terrasse, attends 10 minutes, puis éteins-la. »

### Pour les installateurs (adresses de groupe)

- « Quand l'adresse de groupe 1/5/4 reçoit 1, allume la lumière du bureau. »
- « Quand 3/1/10 dépasse 800, ferme tous les volets. »

## Gérer vos routines

Demandez au chat avec vos propres mots :

- « Quelles routines ai-je ? »
- « Montre-moi la routine "Volets du matin". »
- « Passe la routine du matin à 7h15. »
- « Mets en pause la routine du coucher du soleil pendant nos vacances. » /
  « Reprends-la. »
- « Supprime la routine "Soirée cinéma". »

Une routine supprimée l'est définitivement : le Maestro n'en garde aucune
copie. Pour la retrouver, décrivez-la à nouveau.

Une modification passe par le même aperçu et le même « oui » qu'une nouvelle
routine.

## Avertissements dans l'aperçu

- **D'autres automatisations sur les mêmes appareils** : par exemple une
  Super Scene qui commande aussi ces lumières. Les deux continuent de
  fonctionner ; l'avertissement vous signale qu'elles peuvent se croiser. Une
  Super Scene réglée sur « Never » n'est pas comptée.
- **Une routine qui ne fait que parler après une réponse** : mettez le texte
  dans la question elle-même (une seule routine).
- **Une attente fixe après le mot d'activation** : l'aperçu propose d'attendre
  plutôt la fin de la conversation, car une question plus longue dépasserait
  l'attente fixe. Il vous avertit aussi quand la routine parlerait au moment où
  vous allez dire la commande.
- **Rien ne dit encore le compteur**, ou rien ne le compte encore : la deuxième
  des deux routines qui vont ensemble manque encore. Si vous enregistrez les
  deux, tout va bien.
- **Rien ne rétablit encore l'appareil**, ou rien ne le retient encore : la
  deuxième des deux routines qui vont ensemble manque encore. Si vous
  enregistrez les deux, tout va bien.
- **Aucune lumière ne signale son état**, ou **les lumières n'indiquent pas si elles sont
  allumées** : une routine sur n'importe quelle lumière d'une pièce ne peut pas fonctionner ici et
  n'est pas enregistrée. Il faut une passerelle all-KNX et aragon-maestro 2.16.0 ou plus récent.
- **Lumières sans adresse d'état** (pour les installateurs) : elles ne sont vues que si elles sont
  actionnées par leur propre adresse de groupe, pas par une fonction centrale ou une scène.
  Ajoutez l'adresse d'état à la liste d'appareils KNX.
- **KNX n'est pas connecté** : une routine sur une adresse de groupe ou sur les lumières d'une pièce ne s'exécute pas avant
  qu'il le soit. Avec une passerelle qui n'est pas entièrement KNX, configurez d'abord
  l'interface KNX, voir [Ce dont vous avez besoin](#ce-dont-vous-avez-besoin).
- **Une Voice Application plus ancienne** : attendre la fin de la conversation
  prend alors toujours la durée maximale. Mettez-la à jour sur la page du
  Maestro.
- **Une phrase pour l'IA alors qu'AI Boost est désactivé** : seules les
  commandes propres du Maestro marcheraient.
- **Une question qui n'est pas dans la langue parlée à la maison** : elle est
  lue avec la voix de cette langue ; écrivez-la dans cette langue.
- **Pas de voix pour la langue d'un texte parlé** : voir « Votre langue »
  ci-dessus.
- **« Tous les satellites »** : la routine parle sur les satellites connus au
  moment de l'enregistrement ; un satellite ajouté plus tard n'est pas inclus
  tant que vous ne modifiez pas la routine.
- **Un satellite ou un appareil que le Maestro ne connaît pas** : la routine
  n'est pas enregistrée tant que ce n'est pas corrigé. Vérifiez le nom sur la
  page du Maestro.
- **Une commande que le Maestro ne comprend qu'en partie** : le chat la
  reformule et la vérifie de nouveau. Il n'enregistre que des commandes que
  le Maestro comprend entièrement.

## Sécurité intégrée

- **Aperçu et oui** : rien n'est enregistré sans votre réponse à l'aperçu.
- **Pas d'écho** : pendant 10 secondes après avoir agi, une routine ignore
  les changements des appareils qu'elle a elle-même commandés, pour ne pas se
  relancer elle-même.
- **Fusible** : une routine qui s'exécute plus de 10 fois en 10 minutes (par
  exemple deux routines qui se lancent l'une l'autre) est mise en pause. Le
  chat l'affiche comme en pause ; « Reprends la routine ... » la relance une
  fois la cause corrigée.
- **Uniquement ce que le Maestro connaît** : les routines utilisent vos
  pièces, appareils et satellites configurés, et des commandes que le Maestro
  comprend.

## Pas encore possible

- Plusieurs déclencheurs dans une même routine : créez deux routines.
- Les prévisions météo et les jours fériés comme déclencheurs ou conditions.
  Une routine peut lire la météo à voix haute (voir [La météo, une recherche ou les actualités](#la-météo-une-recherche-ou-les-actualités)).
- Modifier les Super Scenes ou les anciennes règles créées avec ha-rules. Une
  routine peut lancer une Super Scene par sa commande vocale.
- Des rapports par e-mail sur la maison, par exemple la consommation d'énergie ou les
  températures.

Le chat vous le dit quand vous demandez quelque chose qu'une routine ne peut
pas faire, au lieu de construire quelque chose d'approchant.

## Bon à savoir

- **Où se trouvent les routines** : chaque routine est un onglet nommé
  « Routine: ... » dans le Node-RED du Maestro. Modifiez les routines par le
  chat, pas dans Node-RED : un onglet modifié à la main n'est plus mis à jour
  par le chat. Si l'éditeur Node-RED est ouvert pendant l'enregistrement d'une
  routine, rechargez-le avant de déployer vous-même quoi que ce soit.
- **Mises à jour** : quand une mise à jour d'Aragon améliore les briques des
  routines, vos routines sont reconstruites automatiquement à partir de ce que
  vous avez accepté. Elles reviennent aussi d'elles-mêmes après une nouvelle
  installation des flows Aragon.
- **Coûts** : créer et modifier des routines utilise AI Boost, comme chaque
  message du chat. Exécuter une routine n'utilise pas AI Boost.
- **Le chat sans les routines** : ouvrez **Serveurs MCP**, désactivez **Aragon
  Routines** et démarrez une **Nouvelle conversation**. Ouvrir le chat depuis
  la page du Maestro le réactive.
