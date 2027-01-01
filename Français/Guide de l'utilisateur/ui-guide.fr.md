# Aragon Maestro : guide de l'interface utilisateur

Ce guide explique la page web du Maestro : ce que fait chaque page et chaque
carte, et où les trouver. Il est écrit pour vous et pour les assistants IA qui
répondent aux questions sur Aragon. Les noms en **gras** sont les mots affichés
sur la page en français ; la page existe aussi en anglais et en allemand.

Il décrit la page d'Aragon Maestro à partir de la version 2.15.1, avec le menu à
gauche. Si votre page est différente, mettez d'abord Aragon à jour : menu
**SYSTÈME** → **À propos et mises à jour**, puis le bouton de mise à jour de la
première ligne.

## Ouvrir la page

| Où vous êtes | Ce que vous ouvrez |
| ------------- | ------------------------------ |
| À la maison | Tapez `find.heyaragon.com` dans le navigateur et indiquez votre réseau (par exemple `192.168.1.`). La recherche affiche le Maestro ; cliquez dessus. Vous pouvez aussi taper directement l'adresse IP du Maestro. |
| En déplacement | Avec la connexion à distance configurée (page **Accès à distance**), ouvrez l'adresse Tailscale du Maestro. |

## Comment la page est organisée

Le menu à gauche a douze entrées. Chacune ouvre une page avec une ou plusieurs
cartes. Le bouton Retour du navigateur revient à la page précédente.

- **Sur un ordinateur**, le bouton de menu en haut à gauche réduit le menu à des
  icônes. Le navigateur s'en souvient.
- **Sur un téléphone**, le menu est masqué. Le bouton de menu l'ouvre.

La ligne du haut est la même sur chaque page :

| En haut à droite | Ce que cela fait |
| ------------- | ------------------------------ |
| **Chat IA Aragon** | Ouvre le Chat IA Aragon dans une nouvelle fenêtre. |
| **EN**, **DE**, **FR** | La langue de cette page. La langue dans laquelle vous parlez à Aragon est indépendante, voir [Reconnaissance vocale](#reconnaissance-vocale). |
| **Se déconnecter** | Met fin à votre session dans ce navigateur. |

Quand le Maestro est occupé, par exemple quand il apprend de nouveaux mots, une
ligne en dessous l'indique sur chaque page. Une flèche (↗) sur un bouton signifie
qu'il ouvre une nouvelle fenêtre.

## Le menu

| Groupe | Page | Ce que vous y trouvez |
| ------------- | ------------- | ------------------------------ |
| | **Aperçu** | L'état des éléments les plus importants en un coup d'œil |
| **Maison** | **Passerelle et appareils** | Connexion à votre maison connectée, nouveaux mots, interface KNX, type de passerelle |
| | **Satellites** | Satellites et événements sonores |
| | **Lieu et heure** | Ville, fuseau horaire et heure |
| **Voix** | **Reconnaissance vocale** | Ce qu'Aragon entend, langue des commandes vocales, réglages fins |
| | **Voix** | Voix du Maestro, voix de la langue parlée à la maison, voix en ligne |
| **IA** | **AI Boost** | Service d'IA sur Internet, recherche web |
| | **Assistants IA** | Chat IA Aragon, Talk to Home, Aragon Control MCP |
| **Automatisation** | **Automatisations** | Routines, Super Scènes, règles, présence |
| | **Alarmes** | Alarmes sur les téléphones de vos contacts, par exemple quand quelqu'un appelle à l'aide |
| **Système** | **Accès à distance** | Connexion à distance, assistance à distance |
| | **Système** | Mises à jour, versions, réseau, Node-RED, journaux, redémarrage |
| | **Aide** | Dépannage, commandes vocales, guides, installation, vie privée |

## Aperçu

Chaque tuile montre l'état d'un élément et mène à ses réglages. Vert : tout
fonctionne. Jaune : il y a quelque chose à faire ou à vérifier. Gris : désactivé
ou inconnu.

| Tuile | Jaune signifie |
| ------------- | ------------------------------ |
| **Passerelle** | Il n'y a pas de connexion à la passerelle. |
| **Interface KNX** | Le Maestro n'a pas de connexion à l'interface KNX. La tuile n'existe que si l'interface est activée. |
| **Satellites** | Aucun satellite n'a été trouvé, ou l'un d'eux est à vérifier, par exemple parce qu'il n'a pas de pièce. |
| **Lieu** | Aucun lieu n'est défini, ou il reste à vérifier. |
| **Langue des commandes vocales** | Ce n'est pas la langue de cette page. C'est normal si vous le souhaitez ainsi. |
| **Alarmes** | Les alarmes sont activées mais ne peuvent pas être envoyées, les capteurs KNX n'ont pas de connexion, ou personne n'a encore confirmé une alarme en cours. |
| **Mises à jour** | Une nouvelle version est disponible. |

## Passerelle et appareils

- **Configuration de la passerelle** : la boîte de dialogue de votre passerelle domotique,
  avec son adresse IP (les passerelles trouvées sont affichées), le nom
  d'utilisateur et le mot de passe si nécessaire, et l'état de la connexion.
  Après un changement, comptez jusqu'à deux minutes.
- **Apprentissage de nouveaux mots** : apprend à Aragon les noms de vos pièces, appareils et
  scènes. À lancer après avoir ajouté ou renommé une pièce ou un appareil dans la
  passerelle. Cela prend une à deux minutes. Vous pouvez y inclure vos favoris
  SONOS.
- **Interface KNX** : une deuxième connexion, directement à KNX, à côté de votre
  passerelle, voir [ci-dessous](#interface-knx). La carte n'existe pas avec une passerelle
  entièrement KNX (all-KNX), qui est elle-même connectée à KNX.
- **Changer le type** : passe à un autre type de passerelle.
- **Oublier les paramètres** : efface les paramètres de toutes les passerelles
  (adresses, noms d'utilisateur, mots de passe).

### Interface KNX

Avec une passerelle qui n'est pas entièrement KNX, par exemple un Jung SVS ou un Gira X1,
le Maestro peut aussi écouter KNX directement. Alors

- des capteurs KNX, par exemple des capteurs d'eau, peuvent déclencher des
  [alarmes](#alarmes), et
- des [routines](#automatisations) peuvent réagir à une adresse de groupe KNX. Les routines
  qui réagissent à un appareil, ou à n'importe quelle lumière d'une pièce, nécessitent une
  passerelle entièrement KNX (all-KNX).

Les commandes vocales passent toujours par votre passerelle.

Saisissez l'adresse IP d'une interface KNX IP et activez **Utiliser une interface KNX**. Ce
peut être la même adresse que celle de la passerelle, si celle-ci est aussi une interface
KNX IP. Après quelques secondes, l'état indique **Connecté**. Sinon :

| État | Que faire |
| ------------- | ------------------------------ |
| Injoignable | Vérifiez l'adresse IP et que l'interface est sous tension. KNX Secure n'est pas pris en charge. |
| Plus de connexion libre | Une interface KNX IP ne sert que quelques appareils ou programmes à la fois. Fermez-en un, par exemple l'ETS, ou utilisez une autre interface. |
| Le service KNX ne fonctionne pas | Redémarrez le Maestro. Si cela persiste, contactez l'assistance. |

## Satellites

1. Branchez le satellite (câble PoE, ou alimentation USB et Ethernet pour le
   modèle WL). Après environ une minute, il émet un son.
2. Cliquez sur **Rafraîchir le Satellite**. La liste en dessous affiche les
   satellites trouvés, chacun avec sa pièce et son adresse IP. Une ligne jaune
   indique ce qu'il faut vérifier : aucune pièce n'est attribuée, un autre
   satellite a la même pièce, la pièce n'est pas dans la liste des pièces de
   la passerelle, ou le satellite ne répond pas.
3. Cliquez sur **Paramètres** à côté d'un satellite. La boîte de dialogue
   **Paramètres du satellite** s'ouvre.
4. **Événements Sonores** : choisissez la pièce où les sons sont détectés
   (une seule).
   Il faut au moins un satellite dont le **Système de mots-clés** est réglé
   sur centralisé.
   **Événements Audio** affiche les sons détectés.

Dans **Paramètres du satellite** :

| Réglage ou bouton | Ce qu'il fait |
| ------------- | ------------------------------ |
| **Pièce** | La pièce où se trouve le satellite. Chaque satellite a besoin de sa propre pièce. |
| **Volume** | Le volume du satellite. |
| **Mot clé** | Le mot qui réveille le satellite. Choisissez-en un dont la langue correspond à celle du satellite. |
| **Système de mots-clés**, **Prononciation mot clé**, **Sensibilité:** | Comment le mot clé est détecté. |
| **Réponse d'un seul appareil** | Seul le premier satellite qui vous a entendu répond. |
| **Émettre un son à l'activation** | Un bip quand le satellite se réveille : attendez-le avant de parler. |
| **Pas de retour visuel** | Pas de lumière bleue. |
| **Utiliser la suppression de bruit DeepFilterNet** | Meilleure compréhension dans les pièces bruyantes. |
| **Wi-Fi** | Connecte le satellite au Wi-Fi (2,4 GHz uniquement). |
| **Ouvrir l'application**, **Redémarrer l'application**, **Redémarrer**, **Éteindre** | Ouvre la page du satellite, redémarre son application, le redémarre ou l'éteint (pour le rallumer, débranchez puis rebranchez le câble). |
| **Mise à jour** | Met à jour le logiciel du satellite (plusieurs minutes, ne pas interrompre). |
| **Télécharger mots-clés** | Charge les mots clés disponibles. |
| **Test audio**, **Jouer un son de test** | Enregistre 5 secondes et les rejoue, ou joue un son de test. |

## Lieu et heure

**Paramètres de localisation** : la grande ville la plus proche. Elle est utilisée pour la
météo, pour le lever et le coucher du soleil, et pour les règles et les routines.
**Modifier** ouvre la recherche d'une ville. Lancez ensuite **Apprentissage de nouveaux
mots** (page [Passerelle et appareils](#passerelle-et-appareils)) : Aragon comprend alors
aussi le nom de la ville dans « Quel temps fait-il à ... ? »

Certains Maestros ont été livrés avec Valbonne, France comme lieu. La page demande
alors si c'est exact : cliquez sur **Oui, c'est exact**, ou changez le lieu.

**Fuseau horaire et heure** : affiche l'heure et le fuseau horaire. **Changer** règle le
fuseau horaire, et si l'heure est réglée automatiquement ou à la main.

## Reconnaissance vocale

**Les deux langues.** La langue de la page et celle des commandes vocales sont
indépendantes. Vous pouvez utiliser la page en anglais et parler français. Seul ce
que vous écrivez pour Aragon, dans les Super Scènes et les règles, doit être dans la
langue des commandes vocales ; la page l'indique à cet endroit. Avec AI Boost, les
commandes peuvent aussi être dites dans d'autres langues.

| Bouton | Ce qu'il fait |
| ------------- | ------------------------------ |
| **Voir ce qui a été entendu** | Ouvre une page qui montre ce qu'Aragon a entendu et comment il l'a compris. Utile quand une commande n'est pas exécutée. |
| **Apprentissage de nouveaux mots** | Apprend de nouveaux noms à Aragon, voir [Passerelle et appareils](#passerelle-et-appareils). |
| **Redémarrer l'application vocale** | Redémarre l'application vocale sans redémarrer le Maestro. La première chose à essayer quand la commande vocale ne réagit plus. |
| **Changer la langue** | Change la langue dans laquelle vous parlez à Aragon : anglais, allemand ou français. L'assistant vocal de cette langue est installé ; Aragon ne réagit pas pendant quelques minutes. |
| **Configurer en mode rapide ou réfléchi** | Règle combien de temps Aragon attend que vous ayez fini de parler. Conseillé : expérimenté 0-1, moyen 1-3, débutant 2-4. |
| **Affiner la reconnaissance** | Règle le degré de certitude que doit avoir la reconnaissance vocale intégrée (0,95 par défaut ; plus bas est plus rapide, plus haut est plus précis). Non utilisé tant que **Toujours utiliser AI Boost** est activé. |

## Voix

- **Voix du Maestro** : le bouton **Voix** ouvre la boîte de dialogue pour
  choisir la voix et l'essayer avec un texte de votre choix. Les réponses peuvent
  aussi être dites par l'enceinte SONOS de la même pièce.
- **Voix de la langue parlée à la maison** : pour une maison où l'on parle une
  autre langue que celle du Maestro. Il faut AI Boost, où vous choisissez cette
  langue. Ici, vous installez, choisissez et testez la voix.
- **VOIX EN LIGNE** : une voix naturelle de KugelAudio (maintenant elbic), payée à l'usage,
  avec votre propre clé API. Tout ce que dit le Maestro est alors envoyé à KugelAudio
  sous forme de texte. **Utiliser** choisit une voix pour une langue,
  **Tester** la fait entendre.

## AI Boost

- **AI BOOST** : un service d'IA sur Internet (Scaleway, Paris) qui
  comprend les commandes vocales et y répond. **Utiliser AI Boost** l'active. Il
  faut une clé API de votre propre compte Scaleway, voir le
  **Guide d'installation**.
- **Toujours utiliser AI Boost** : toutes les commandes vont au service d'IA. Sinon,
  seulement celles que le Maestro ne comprend pas lui-même.
- **Langue parlée à la maison** : parlez aussi une autre langue que l'anglais,
  l'allemand ou le français, et recevez les réponses dans cette langue. La voix pour
  cette langue est sur la page **Voix**.
- **RECHERCHE WEB** : recherches sur Internet via Mojeek, payées à l'usage,
  avec votre propre clé API.

## Assistants IA

- **Ouvrir le Chat IA** : poser des questions, commander la maison, créer des
  routines ou faire vérifier le Maestro. Tout sauf les questions nécessite AI Boost.
- **Talk to Home** : une page où vous tapez ou dites une commande. Elle montre
  comment la commande a été comprise. La saisie vocale fonctionne dans Chrome,
  Safari et Samsung Internet.
- **ARAGON CONTROL MCP** : permet à un assistant IA extérieur, comme Claude,
  ChatGPT ou Mistral Vibe, de commander votre maison. Il faut la connexion à distance
  et un **Mot de passe propriétaire**, que vous tapez sur la page de
  connexion du Maestro (ce n'est pas le mot de passe de votre compte Claude ou
  ChatGPT). Le **Guide d'installation** explique chaque étape.

Pour commander la maison depuis le Chat IA Aragon, aucun de ces réglages n'est
nécessaire. N'arrêtez pas le service pour autant : AI Boost et le chat l'utilisent
aussi.

### La page d'accueil du Chat IA

Le chat s'ouvre avec des exemples pour votre maison, avec les noms de vos pièces.
Ce qui suit nécessite aragon-ai 2.3.39 ou plus récent.

- **Exemples** : un clic en place un dans la zone de texte. Modifiez-le si vous le
  souhaitez, puis envoyez-le. Les exemples correspondent au bouton qui a ouvert le
  chat : commander la maison, routines ou vérification.
- **Que peux-tu faire ?** : montre tout de suite en quoi le chat peut vous aider.
- **Langue** : la page utilise la **Langue parlée à la maison** (page **AI
  Boost**) si c'est l'allemand, l'anglais, l'arabe, le danois, l'espagnol,
  l'estonien, le finnois, le français, l'islandais, l'italien, le letton, le
  lituanien, le néerlandais, le norvégien, le polonais ou le suédois, sinon la
  langue de la page du Maestro. Un lien sous les exemples permet de passer à
  l'autre. Vous pouvez toujours écrire dans votre langue, quelle que soit celle
  de la page.
- **Note jaune** : la passerelle n'a pas d'adresse ou n'est pas connectée.
  **Vérifie mon installation** place cette demande dans la zone de texte.
- **Boutons de réponse** : quand le chat demande une pièce, vos pièces
  apparaissent sous forme de boutons au-dessus de la zone de texte. Après
  l'aperçu d'une routine, ce sont **Oui, enregistre-la** et **Non, ne
  l'enregistre pas**. Un clic envoie la réponse tout de suite.

Sans AI Boost, le chat ne répond qu'aux questions du quotidien, et sa page
d'accueil est en français, en anglais ou en allemand. Une fois AI Boost désactivé,
le chat a besoin de quelques minutes pour se préparer quand vous l'ouvrez.

## Automatisations

Tout ce qui se passe tout seul ou en une phrase :

| Carte | À quoi elle sert |
| ------------- | ------------------------------ |
| **Routines dans le Chat IA** | La manière recommandée tant qu'AI Boost est activé ; la carte n'est affichée que dans ce cas. Décrivez avec vos propres mots ce qui doit se passer et quand, par exemple « Au coucher du soleil, ferme les volets du salon » ou « Quand une lumière s'allume dans la cuisine, mets-y de la musique ». |
| **SUPER SCENES** | Bonjour, Bonne nuit, Je suis à la maison, Je pars : plusieurs commandes en une phrase. |
| **RÈGLES D'AUTOMATISATION** | Règles horaires écrites en langage courant. |
| **Surveillance de présence** | Ouvre la page de surveillance de présence. |

Les Super Scènes et les règles continuent de fonctionner quand vous utilisez des
routines.

**Super Scènes.** Chacun des quatre boutons ouvre une boîte de dialogue. Saisissez
jusqu'à trois commandes vocales exécutées quand vous dites la Super Scène, et si
besoin une condition, par exemple jour ou nuit. **Réinitialiser les Super Scènes** rétablit les
commandes d'origine des quatre.

**Règles.** **Gérer les règles** ouvre la liste. Ajoutez une règle, tapez-la en langage
courant (par exemple « Ferme tous les volets à 22 h le week-end »), vérifiez-la, puis
enregistrez-la. Les règles se répètent ; ce ne sont pas des actions uniques. Les
règles au lever ou au coucher du soleil ont besoin du [lieu](#lieu-et-heure).

## Alarmes

Le service d'alarme envoie des alarmes sur les téléphones des personnes que vous
choisissez, avec l'application Pushover. Une urgence sonne encore et encore jusqu'à ce que
quelqu'un la confirme. Le service informe vos contacts. Il n'appelle pas les secours, les
pompiers ou la police.

| Carte | À quoi elle sert |
| ------------- | ------------------------------ |
| **Service d'alarme** | L'état et l'interrupteur **Envoyer les alarmes**. **Vérifier les réglages** interroge Pushover et Gmail et n'envoie rien ; **Envoyer un message de test** et **Tester une urgence** s'adressent à tous les contacts. |
| **Contacts** | Jusqu'à 10 personnes avec leur User Key de Pushover et, pour les copies, leur adresse e-mail. En dessous : le nom de la maison et la langue des messages. |
| **Comptes** | L'API Token de Pushover pour le Maestro et, pour les e-mails, un compte Gmail avec un mot de passe d'application. Une fois enregistrés, la page ne les affiche plus jamais. En dessous : d'autres adresses e-mail auxquelles les routines peuvent écrire. |
| **Ce qui déclenche une alarme** | La priorité de chaque type d'alarme : **Désactivé**, **Normale**, **Haute** ou **Urgence**. Une modification est enregistrée aussitôt. |
| **Capteurs KNX** | Des capteurs qui déclenchent une alarme, par exemple des capteurs d'eau : nom, adresse de groupe et priorité. **Lire la valeur** montre ce qu'un capteur signale en ce moment. Il faut une passerelle entièrement KNX (all-KNX) ou une [interface KNX](#interface-knx). |
| **Dernières alarmes** | Les dix dernières alarmes et qui les a confirmées. |

Le [guide du service d'alarme](../Ressources_IA/alarm-service-user-guide.fr.md) explique
chaque étape, aussi pour les capteurs d'eau.

## Accès à distance

- **CONNEXION À DISTANCE** : joindre le Maestro de n'importe où via Tailscale (créez
  d'abord un compte Tailscale gratuit). **Activer la connexion à distance** la démarre. D'autres
  sous-réseaux de votre réseau peuvent être ajoutés, par exemple `192.168.9.0/24`.
- **ASSISTANCE À DISTANCE** : permet au support, ou à votre assistant IA, de
  vérifier le Maestro. Il peut seulement lire. **Activer pour 48 heures** nécessite
  le mot de passe propriétaire ; **Désactiver maintenant** y met fin tout de suite.
  Tant qu'elle est activée, un bandeau le signale sur chaque page.

## Système

Les mises à jour, et tout ce qui concerne le Maestro lui-même :

| Carte | Ce qu'elle fait |
| ------------- | ------------------------------ |
| **Versions et mises à jour** | Trois parties, chacune avec son bouton : **Aragon** (le logiciel du Maestro), **Application vocale** (ce qui se passe après une commande) et **Assistant vocal** (comment les mots sont compris). Ne redémarrez pas et n'éteignez pas le Maestro pendant une mise à jour. L'installation de l'application vocale remplace l'onglet Aragon dans Node-RED : sauvegardez d'abord vos propres modifications. **Versions installées** affiche toutes les versions. |
| **Logiciel système** | Système d'exploitation, Node-RED et ZRAM (mémoire compressée). Seulement en cas de problème ou à la demande de l'assistance. |
| **Réseau** | Les adresses IP du Maestro, et comment ouvrir cette page sur un autre appareil. |
| **Node-RED** | Ouvre l'éditeur de flux et le tableau de bord, redémarre ou réinitialise Node-RED, rétablit son mot de passe. |
| **Journaux et surveillance** | **Fichiers journaux** télécharge les fichiers journaux en un seul fichier ZIP. **Netdata Dashboard** affiche en direct des graphiques du processeur, de la mémoire et du réseau. |
| **Redémarrage et déconnexion** | **Redémarrer l'Aragon** redémarre le Maestro après confirmation ; cela prend quelques minutes. **Eteindre l'Aragon** l'arrête : attendez que le voyant rouge (PWR) soit complètement éteint (jusqu'à 3 minutes) avant de le débrancher. **Se déconnecter partout** met fin aux sessions dans tous les navigateurs. |

## Aide

- **DEPANNAGE** : ce qu'il faut essayer, dans l'ordre, quand quelque
  chose ne fonctionne pas ou qu'Aragon ne vous comprend pas.
- **UTILISATION** : comment parler à Aragon (mot clé, une courte pause, puis la
  commande), et la liste des commandes vocales avec de courtes vidéos.
- **Guides** : les guides et vidéos d'Aragon, enregistrés sur le Maestro et mis
  à jour chaque nuit.
- **Installation** et **A propos** : installer le Maestro, et ce qui reste
  à la maison ou non.

## Comment faire pour... ?

| Tâche | Où |
| ------------- | ------------------------------ |
| Redémarrer le Maestro | **Système** → **Redémarrer l'Aragon**. Si seule la commande vocale est bloquée, essayez d'abord **Reconnaissance vocale** → **Redémarrer l'application vocale**. |
| Éteindre le Maestro | **Système** → **Eteindre l'Aragon** ; ne débranchez que lorsque le voyant rouge PWR est éteint. |
| Changer le mot clé d'un satellite | **Satellites** : **Rafraîchir le Satellite**, **Paramètres** à côté du satellite, **Mot clé**. |
| Commander à la voix une nouvelle pièce ou un nouvel appareil | Le nommer dans la passerelle, puis **Passerelle et appareils** → **Apprentissage de nouveaux mots**. |
| Voir pourquoi une commande n'a pas été comprise | **Reconnaissance vocale** → **Voir ce qui a été entendu**. |
| Parler une autre langue à Aragon | **Reconnaissance vocale** → **Changer la langue**. Pour d'autres langues que l'anglais, l'allemand et le français : **AI Boost** → **Langue parlée à la maison**. |
| Changer la langue de la page | **EN**, **DE** ou **FR** en haut à droite. |
| Changer la voix du Maestro | **Voix** → **Voix**. |
| Mettre à jour Aragon | **Système** → **Versions et mises à jour**. |
| Changer le type de passerelle | **Passerelle et appareils** → **Changer le type**. |
| Régler le lieu ou le fuseau horaire | **Lieu et heure**. |
| Obtenir les fichiers journaux | **Système** → **Fichiers journaux**. |
| Créer une automatisation | Avec AI Boost : **Chat IA Aragon** en haut. Sans : **Automatisations**. |
| Recevoir des alarmes sur le téléphone | **Alarmes**, voir le [guide du service d'alarme](../Ressources_IA/alarm-service-user-guide.fr.md). |
| Recevoir une alarme d'un capteur d'eau ou d'un autre capteur KNX | **Alarmes** → **Capteurs KNX** → **Ajouter un capteur**. |
| Connecter le Maestro à KNX à côté d'une autre passerelle | **Passerelle et appareils** → **Interface KNX**. |
| Joindre le Maestro à distance | **Accès à distance** → **Activer la connexion à distance**. |
| Commander la maison par chat | **Chat IA Aragon** en haut (nécessite AI Boost). |
| Voir ce que le chat peut faire | **Chat IA Aragon** → **Que peux-tu faire ?** |
| Avoir la page d'accueil du chat dans ma langue | **AI Boost** → **Langue parlée à la maison**. |
| Commander la maison depuis Claude ou ChatGPT | **Assistants IA** → **ARAGON CONTROL MCP**, et son **Guide d'installation**. |
| Faire vérifier le Maestro par le support ou un assistant IA | **Accès à distance** → **ASSISTANCE À DISTANCE**. |
| Trouver les guides | **Aide** → **Aide et documentation**, ou doc.heyaragon.com. |
