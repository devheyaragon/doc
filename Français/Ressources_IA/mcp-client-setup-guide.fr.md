# Aragon Control MCP : faire piloter votre maison par un assistant IA

Ce guide vous accompagne pour connecter un assistant IA — Mistral Vibe,
Claude, ChatGPT ou une autre application compatible — à votre serveur Aragon Control MCP,
afin de contrôler votre maison en parlant ou en écrivant à votre assistant
(« Allume la lumière du salon », « Ferme les volets du bureau »).

## Ce dont vous avez besoin avant de commencer

- **Aragon Control MCP installé et actif** sur votre appareil Aragon
  Maestro. Si ce n'est pas encore fait, consultez les instructions
  d'installation fournies avec votre logiciel.
- **L'adresse (URL) de votre serveur et votre mot de passe propriétaire.**
  Vous trouverez les deux dans la section Aragon Control MCP de votre
  application Aragon Maestro — elle affiche l'adresse de votre serveur et
  vous permet d'y définir le mot de passe que vous utiliserez pour vous
  connecter lorsqu'un assistant demande à se connecter. Ce n'est pas le
  mot de passe de votre compte Mistral/Claude/ChatGPT/etc.

## La seule règle qui compte partout

Chaque fois qu'un client vous demande une **URL de serveur**, ajoutez
toujours `/mcp` à la fin de votre adresse :

```
https://nom-de-votre-appareil.votre-tailnet.ts.net/aragon-control/mcp
```

Oublier `/mcp` est l'erreur de configuration la plus fréquente — l'assistant
affichera alors une erreur de connexion ou de type « introuvable » qui
donne l'impression que quelque chose est cassé, alors qu'il manque
simplement le dernier élément de l'adresse. Vérifiez ce point en premier
si une connexion échoue.

---

## Mistral Vibe (anciennement Le Chat)

Mistral Vibe est l'assistant de Mistral AI, une entreprise française basée à
Paris. Il s'appelait Le Chat jusqu'en mai 2026 et reste à la même adresse,
[chat.mistral.ai](https://chat.mistral.ai).

**Testé :** fonctionnement confirmé avec un Aragon Maestro et le forfait Mistral **Free** (décembre 2026).

**Pourquoi Mistral en premier :**

- **Une entreprise européenne soumise au droit de l'UE.** Mistral AI est
  établie dans l'UE ; elle est donc directement soumise à la législation
  européenne, y compris le RGPD (la loi européenne sur la protection des
  données).
- **Données hébergées dans l'UE.** Selon Mistral, vos données sont
  hébergées par défaut dans l'Union européenne. Lorsque Mistral fait appel à
  des prestataires hors de l'UE, elle indique que ces contrats comportent les
  garanties exigées par le RGPD.
- **Aucun forfait payant nécessaire.** Les connecteurs personnalisés
  peuvent être ajoutés avec les forfaits Free, Pro et Student.
- **Un simple navigateur web.** Aucune application de bureau Mistral n'est
  nécessaire.

(Les libellés de menu de Mistral sont indiqués ici en anglais, leur
traduction exacte dans l'interface française n'étant pas confirmée.)

### Étape 1 : se connecter à Mistral Vibe

1. Dans votre navigateur, allez sur [chat.mistral.ai](https://chat.mistral.ai).
2. Connectez-vous, ou cliquez sur **Sign up** et créez un compte gratuit.

### Étape 2 : ouvrir la page Connectors

Dans la **barre latérale gauche**, ouvrez **Connectors**. Selon votre
compte, elle peut se trouver plutôt sous **Context → Connectors** ou sous
votre **avatar de compte → Settings → Connectors**.

Avec les forfaits Free, Pro et Student, vous êtes l'administrateur de votre
compte et pouvez ajouter des connecteurs vous-même. Avec un forfait **Team**
ou **Enterprise**, un administrateur doit ajouter le connecteur (voir « Pour
les administrateurs » plus bas).

### Étape 3 : ajouter le connecteur

1. Cliquez sur **+ Add Connector** et passez à l'onglet **Custom MCP
   Connector** (pas la liste des connecteurs prêts à l'emploi).
2. **Connector name :** saisissez un nom **sans espaces ni caractères
   spéciaux**, par exemple `AragonControl`.
3. **Server URL :** saisissez votre adresse avec `/mcp` à la fin, comme
   ci-dessus.
4. **Description** est facultatif.
5. Cliquez sur **Connect** (certains comptes affichent **Add connector**).

### Étape 4 : se connecter avec votre mot de passe propriétaire

Vibe détecte lui-même la méthode de connexion. Vous êtes redirigé vers une
page de connexion **Aragon Maestro** : saisissez-y votre **mot de passe
propriétaire** (pas votre mot de passe Mistral). Une fois connecté, vous êtes
renvoyé vers Vibe, la connexion établie.

### Étape 5 : vérifier que cela fonctionne

Ouvrez une **nouvelle conversation** et demandez : *« Liste les outils du
connecteur AragonControl. »* Vous devriez voir les outils Aragon. Ensuite,
demandez simplement en langage naturel, par exemple *« Allume la lumière du
salon. »* Vibe choisit lui-même le connecteur.

**Approuver les actions (facultatif) :** ouvrez **Connectors → My
Connectors**, cliquez sur votre carte Aragon et ouvrez l'onglet
**Functions**. Vous pouvez y activer **Always allow** pour certains outils,
afin que Vibe ne demande pas à chaque fois. Ne l'activez que pour les actions
avec lesquelles vous êtes à l'aise.

### Si Mistral Vibe ne se connecte pas

| Problème | Que faire |
|---|---|
| « Connection failed » ou rien ne se passe | Saisissez à nouveau l'URL du serveur : elle doit commencer par `https://`, se terminer par `/mcp` et n'avoir aucun espace avant ou après |
| Le nom est refusé | Retirez les espaces et caractères spéciaux du nom du connecteur |
| Pas d'option Connectors | Vous avez un forfait Team ou Enterprise : demandez à votre administrateur d'ajouter le connecteur |
| Les outils n'apparaissent pas dans la conversation | Ouvrez une **nouvelle** conversation ; les outils du connecteur sont chargés au début d'une conversation |
| La page de connexion échoue | Fermez-la et cliquez à nouveau sur **Connect** |
| Déconnecter plus tard | **Connectors → My Connectors** → déconnecter |

### Pour les administrateurs (forfaits Team et Enterprise uniquement)

1. Allez sur [console.mistral.ai](https://console.mistral.ai) (Mistral
   Studio) et connectez-vous en tant qu'administrateur.
2. Ouvrez **Connectors** et cliquez sur **+ Add Connector**.
3. Choisissez **Custom MCP Connector**, saisissez le nom et l'URL du serveur
   avec `/mcp`, puis enregistrez.
4. Le connecteur est alors disponible pour les membres de votre espace de
   travail. Chaque membre se connecte la première fois avec le mot de passe
   propriétaire Aragon.

## Claude (claude.ai et Claude Desktop)

1. Ouvrez **Paramètres → Connecteurs → Ajouter un connecteur
   personnalisé.**
2. **URL du serveur :** saisissez votre adresse avec `/mcp` à la fin,
   comme ci-dessus.
3. **Authentification :** laissez l'option détectée automatiquement
   (« Toujours requis » / « Se connecter maintenant ») — aucun changement
   nécessaire ici.
4. **Client OAuth :** choisissez **« Aucun ID client — en enregistrer un
   automatiquement »** (peut aussi être intitulé « Enregistrement
   automatique »). Ne choisissez **pas** « Utiliser les métadonnées client
   hébergées par Anthropic », même si cette option est marquée
   « Recommandé » — elle ne fonctionne pas avec ce serveur.
5. Laissez le champ **En-têtes de requête supplémentaires** vide.
6. Validez. Vous serez redirigé vers une page de connexion **Aragon
   Maestro** — saisissez-y votre **mot de passe propriétaire** (ce n'est
   pas une connexion à un compte Claude). Une fois connecté, vous serez
   renvoyé vers Claude, la connexion établie.

Une fois connecté, vous pouvez parler à votre assistant en langage naturel
— en anglais ou, si votre assistant le prend en charge, dans une autre
langue que vous parlez, car l'assistant traduit votre demande avant
qu'elle n'atteigne votre système Maestro. Demandez-lui de lister vos
pièces, de vérifier l'état d'une lumière, ou d'allumer ou d'éteindre
quelque chose.

**Si une connexion qui fonctionnait auparavant affiche « Problème de
connexion » ou « Connexion impossible » :** ne vous contentez pas de
cliquer sur Reconnecter — essayez plutôt de supprimer le connecteur et de
le rajouter entièrement si quelques tentatives de reconnexion ne
résolvent pas le problème.

**Remarque :** la page de connexion vers laquelle vous êtes redirigé
porte la marque « Aragon Maestro », alors que le connecteur lui-même est
nommé « Aragon Control MCP » dans votre liste de connecteurs. C'est normal
— la page de connexion concerne le système domotique auquel vous accordez
l'accès, pas le nom du connecteur.

**Si vous aviez précédemment configuré ce connecteur dans Claude Desktop
via un fichier de configuration modifié manuellement** (une méthode plus
ancienne et non officielle) : supprimez cette ancienne entrée et
redémarrez complètement Claude Desktop avant d'ajouter le connecteur
officiel comme décrit ci-dessus. Faire fonctionner les deux en même temps
peut causer des problèmes.

## ChatGPT

**Activez d'abord le mode développeur :** dans [ChatGPT](https://chatgpt.com/),
ouvrez **Settings → Security and login** et activez **Developer mode** —
les connecteurs personnalisés n'apparaissent qu'une fois cette option
activée. (Les libellés de menu sont indiqués ici en anglais, leur
traduction exacte dans l'interface française de ChatGPT n'étant pas
confirmée.) Utilisez ensuite la même URL de serveur (avec `/mcp`) et
choisissez l'enregistrement OAuth automatique/dynamique, comme ci-dessus.

**Exigence de forfait :** testé et confirmé fonctionnel avec un forfait
personnel ChatGPT **Free**, contrôle complet inclus (pas seulement la
lecture de l'état) — un forfait payant ne devrait pas être nécessaire
pour cela.

**Si la création du connecteur échoue à la première tentative** avec une
erreur du type « ne prend pas en charge Dynamic Client Registration » :
supprimez le connecteur et ajoutez-le à nouveau. Il a été observé que
cela échoue une première fois puis fonctionne immédiatement à la seconde
tentative sans aucun autre changement — cela semble venir du fait que
ChatGPT lui-même ne termine pas son processus de découverte la première
fois, plutôt que d'un problème avec votre serveur ou votre adresse.

**Lors de la toute première utilisation, juste après l'installation et la
connexion :** utilisez le bouton **« Try in chat »** sur la page du
plugin Aragon, sous **Installed Plugins**.

**Si une commande dans votre propre langue ne fonctionne pas du premier
coup** (« Jag kunde inte tända lamporna just nu — anslutningen till
hemstyrningen misslyckades » / « impossible d'allumer les lumières pour le
moment — la connexion au système domotique a échoué »), essayez la même
demande une fois en anglais, puis réessayez dans votre propre langue.

## Perplexity

Perplexity prend en charge les connecteurs distants personnalisés selon
le même type de connexion que ci-dessus (OAuth avec enregistrement
automatique du client).

**Exigence de forfait :** la configuration d'un connecteur MCP
*personnalisé* dans Perplexity nécessite un **compte Perplexity payant**
— ce n'est pas disponible sur l'offre gratuite.

## Grok

Selon la documentation officielle de xAI, le forfait **gratuit** de Grok
inclut les connecteurs, et des connecteurs MCP personnalisés peuvent être
ajoutés en saisissant une URL de serveur — cela ne nécessiterait donc pas
forcément un forfait SuperGrok payant, contrairement à ce qui avait été
supposé précédemment. **Cela n'a pas encore été testé de bout en bout
avec Aragon Control MCP**, à considérer donc comme non confirmé plutôt
que comme une garantie. Si vous l'essayez, les mêmes étapes devraient
s'appliquer : saisissez votre URL de serveur avec `/mcp` à la fin et
choisissez l'enregistrement automatique/dynamique du client OAuth.

## Autres assistants

Si votre assistant prend en charge la connexion à des serveurs MCP
distants personnalisés avec OAuth 2.0/2.1 et l'enregistrement automatique
(dynamique) du client, les mêmes étapes devraient s'appliquer : saisissez
votre URL de serveur avec `/mcp` à la fin, choisissez l'enregistrement
automatique du client OAuth, et connectez-vous avec votre mot de passe
propriétaire Aragon Maestro lorsque cela vous est demandé. Si vous
rencontrez un problème avec un assistant non listé ici, merci de nous
contacter pour nous indiquer ce qui s'est passé.
