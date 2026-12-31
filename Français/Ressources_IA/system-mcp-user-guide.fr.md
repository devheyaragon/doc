# Aragon System MCP : faire vérifier votre Maestro par un assistant IA

Avec l'Aragon System MCP, un assistant IA, le chat Aragon de votre Maestro ou un assistant comme
Claude, peut examiner votre
Aragon Maestro et trouver pourquoi quelque chose ne fonctionne pas : un
satellite qui ne réagit pas, des commandes vocales sans effet, un système
lent après une mise à jour. Vous décrivez le problème avec vos propres mots ;
l'assistant vérifie lui-même le Maestro et explique ce qu'il trouve.

Il ne fait que lire. Il ne modifie jamais un réglage, ne redémarre rien et
n'actionne aucun appareil.

Il y a deux façons de l'utiliser :

1. **Le chat Aragon de votre Maestro** (recommandé). La page de chat du
   Maestro, propulsée par AI Boost, intègre le System MCP. Il y est
   toujours actif et activé, et ne nécessite aucun compte supplémentaire.
2. **Votre propre assistant IA**, comme Mistral Vibe, Claude ou ChatGPT,
   via un connecteur. Il faut Remote Connect et un compte chez cet assistant. Cet
   accès reste désactivé tant que vous ne l'activez pas, et se désactive de
   lui-même au bout de 48 heures.

## Ce qu'il peut vérifier

| Domaine | Ce que l'assistant peut voir |
| ----------- | ------------------------------------------------------------ |
| État | Le contrôle complet du Maestro : paquets, services, ports, modèles vocaux, la passerelle, l'assistant IA, AI Boost, le service d'alarme, espace disque et mémoire ; l'emplacement réglé sur la page du Maestro |
| Erreurs | Avertissements et erreurs dans les journaux de chaque service Aragon, avec le moment de chacun |
| Changements | Changements de langue, entraînement vocal, réglages d'AI Boost enregistrés, redémarrages (et leur cause), connexions, la dernière mise à jour et ce qu'elle a changé |
| Performances | Processeur, mémoire, swap et température des dernières heures, et le programme à l'origine d'un pic |
| Parole | Nombre de commandes vocales envoyées à AI Boost, rapidité des réponses, nouvelles tentatives (nombres uniquement) |
| Passerelle KNX | Type et adresse de la passerelle, état de la connexion, les appareils et pièces qu'Aragon en a chargés ; l'interface KNX à côté d'une autre passerelle |
| Satellites | Pièce, mot d'activation, firmware et connexion réseau de chaque satellite ; les satellites que le Maestro ne trouve pas |
| Mise en service | Les étapes de mise en service du guide de l'utilisateur, chacune avec l'état de ce Maestro, et la prochaine étape |
| Guides | Les guides et vidéos d'Aragon, pour que la réponse vous renvoie à la bonne page |

## Ce qui est partagé, et ce qui ne l'est jamais

L'assistant voit des informations système : états, versions, réglages sans
leurs valeurs secrètes, et lignes de journal. Dans le chat Aragon, ces
informations vont au service d'AI Boost (Scaleway à Paris, UE) ; avec Mistral Vibe, à Mistral AI
(une entreprise établie dans l'UE, qui héberge les données dans l'UE par
défaut) ; avec Claude, à Anthropic ; avec un autre assistant, à l'entreprise
qui le fournit.

Cela comprend l'emplacement réglé sur la page du Maestro, uniquement la ville et le pays
(depuis aragon-ai 2.3.26). Il figure aussi dans le rapport de support.

Jamais partagés :

- **Mots de passe et clés.** Ils sont retirés de tout ce que le connecteur
  renvoie, y compris le nom d'utilisateur et le mot de passe de votre
  passerelle KNX.
- **Ce qui a été dit à la maison.** La parole n'est rapportée qu'en nombres
  et en durées, jamais en texte.
- **Les enregistrements.** Le connecteur n'a aucun accès à l'audio.

## Option 1 : le chat Aragon de votre Maestro (recommandé)

La façon la plus rapide. Dans la page de chat du Maestro, propulsée par AI Boost, le System MCP est toujours actif et activé. Aucun compte
supplémentaire n'est nécessaire : ni compte Mistral, Claude ou ChatGPT, ni Remote
Connect, ni interrupteur Assistance à distance.

**Ce qu'il vous faut :** AI Boost configuré et activé sur votre Maestro.
Si ce n'est pas encore fait, consultez [Configuration d'AI Boost](cloud-ai-server-setup-guide.fr.md).

1. Ouvrez le chat avec **Chat IA Aragon** en haut de la page du Maestro.
   **Aragon System** est déjà activé dans chaque nouvelle conversation.
2. Décrivez le problème comme vous le feriez à une personne. Par exemple :

   - « Mon Maestro ne réagit plus aux commandes vocales. Trouve pourquoi et
     dis-moi ce que tu as vérifié. »
   - « Le satellite du salon ne réagit pas. Qu'est-ce qui ne va pas ? »
   - « Les commandes vocales n'allument aucune lumière. Ma passerelle KNX
     est-elle connectée ? »
   - « Depuis la dernière mise à jour, quelque chose ne marche plus. Qu'est-ce
     qui a changé ? »
   - « Y a-t-il eu quelque chose d'inhabituel sur mon Maestro hier entre 18 h et
     22 h ? »
   - « Comment changer le mot d'activation d'un satellite ? »
   - « Aide-moi à mettre en service le système Aragon : quelles sont les étapes,
     et que reste-t-il à faire ? »

L'assistant choisit lui-même les vérifications à lancer. Une bonne réponse
indique ce qui a été vérifié, ce qui est normal et ce qui ne l'est pas, et
renvoie au guide Aragon adapté.

Comme les descriptions des vérifications accompagnent chaque message, chaque
message envoyé à AI Boost coûte un peu plus. Tant que les vérifications sont
proposées, le chat ne peut pas ouvrir de pages web. Pour une conversation sans
elles, ouvrez **Serveurs MCP**, désactivez **Aragon System** et démarrez une
**Nouvelle conversation**. Ouvrir le chat depuis la page du Maestro le réactive.

## Option 2 : Mistral Vibe, Claude, ChatGPT ou un autre assistant IA

Votre propre assistant IA peut lancer les mêmes vérifications via un
connecteur. Cet accès reste désactivé tant que vous ne l'activez pas, et se
désactive de lui-même au bout de 48 heures.

### Ce dont vous avez besoin avant de commencer

- **Remote Connect configuré** sur votre Maestro, avec un mot de passe
  propriétaire. C'est le même mot de passe que pour Aragon Control MCP. Si ce
  n'est pas encore fait, consultez [Aragon Control MCP : faire piloter votre
  maison par un assistant IA](mcp-client-setup-guide.fr.md).
- **Un assistant IA qui prend en charge les connecteurs personnalisés**, par
  exemple Mistral Vibe (tout forfait, y compris Free), Claude (claude.ai ou
  Claude Desktop) ou ChatGPT avec le Developer mode activé.

### Étape 1 : l'activer

1. Ouvrez la page du Maestro et choisissez **Accès à distance** dans le menu. La
   carte s'appelle **ASSISTANCE À DISTANCE**.
2. Cliquez sur **Activer pour 48 heures** et saisissez votre mot de passe
   propriétaire.
3. La section indique jusqu'à quand l'accès est activé, ainsi que l'adresse
   de votre connecteur avec un bouton de copie.

Vous pouvez cliquer sur **Désactiver maintenant** à tout moment. L'assistant
perd alors immédiatement l'accès. Le réactiver ouvre une nouvelle période de
48 heures et déconnecte tout assistant connecté auparavant : il doit se
reconnecter. Changer le mot de passe propriétaire dans la section Aragon
Control MCP a le même effet.

### Étape 2 : connecter votre assistant

L'adresse de votre connecteur se termine par `/aragon-system/mcp` :

```
https://nom-de-votre-appareil.votre-tailnet.ts.net/aragon-system/mcp
```

Copiez-la depuis la section Assistance à distance. Oublier `/mcp` à la fin est
l'erreur de configuration la plus fréquente.

**Mistral Vibe (anciennement Le Chat)**

**Testé :** fonctionnement confirmé avec un Aragon Maestro et le forfait
Mistral **Free** (décembre 2026).

Mistral AI est une entreprise européenne basée à Paris. Elle est directement
soumise au droit de l'UE, y compris le RGPD, et héberge vos données dans l'UE
par défaut. Un simple navigateur web suffit, et le forfait Free est suffisant.
(Les libellés de menu sont indiqués en anglais, leur traduction dans
l'interface française n'étant pas confirmée.)

1. Allez sur [chat.mistral.ai](https://chat.mistral.ai), connectez-vous et
   ouvrez **Connectors** dans la barre latérale gauche (sur certains comptes :
   **Context → Connectors**, ou **avatar de compte → Settings →
   Connectors**).
2. Cliquez sur **+ Add Connector** et passez à l'onglet **Custom MCP
   Connector**.
3. **Connector name :** un nom sans espaces ni caractères spéciaux, par
   exemple `AragonSystem`.
4. **Server URL :** votre adresse, avec `/mcp` à la fin. Cliquez sur
   **Connect**.
5. Sur la page de connexion **Aragon Maestro**, saisissez votre **mot de
   passe propriétaire** (pas votre mot de passe Mistral). Vous êtes renvoyé
   vers Vibe, connecté.

Avec un forfait Team ou Enterprise, un administrateur ajoute le connecteur
dans [console.mistral.ai](https://console.mistral.ai). Pour plus de détails,
voir la section Mistral Vibe de [Aragon Control MCP : faire piloter votre
maison par un assistant IA](mcp-client-setup-guide.fr.md).

**Claude (claude.ai et Claude Desktop)**

1. Ouvrez **Paramètres → Connecteurs → Ajouter un connecteur personnalisé**
   et donnez-lui un nom, par exemple « Aragon System ».
2. **URL du serveur :** votre adresse, avec `/mcp` à la fin.
3. **Client OAuth :** choisissez **« Aucun ID client — en enregistrer un
   automatiquement »**. Ne choisissez **pas** « Utiliser les métadonnées
   client hébergées par Anthropic ».
4. Laissez **En-têtes de requête supplémentaires** vide et validez.
5. Sur la page de connexion **Aragon Maestro**, saisissez votre **mot de
   passe propriétaire** (pas votre mot de passe Claude). Vous êtes renvoyé
   vers Claude, connecté.

**ChatGPT :** activez le **Developer mode** dans **Settings → Security and
login**, puis ajoutez un connecteur avec la même adresse et l'enregistrement
OAuth automatique.

Aragon Control MCP et le System MCP sont deux connecteurs distincts, avec deux
adresses. Vous pouvez avoir les deux : l'un pilote votre maison, l'autre la
vérifie.

### Étape 3 : poser votre question

Ouvrez une nouvelle conversation, vérifiez que le connecteur y est activé, et
posez votre question comme dans l'option 1.

**Voir chaque vérification avant qu'elle ne s'exécute :** comme les
vérifications ne font que lire, votre assistant peut les lancer sans demander.
Dans Mistral Vibe, ouvrez **Connectors → My Connectors**, cliquez sur le
connecteur et, dans l'onglet **Functions**, laissez **Always allow** désactivé
pour les vérifications que vous voulez approuver. Dans Claude, ouvrez les
paramètres du connecteur et réglez les outils voulus, par exemple **Recent errors** et **Support report**, sur
**Approbation requise** (dans l'interface anglaise **Needs approval**).

## Envoyer un rapport au support Aragon

Demandez à l'assistant : *« Fais un rapport de support et donne-le-moi sous
forme de texte à envoyer au support Aragon. »* Le rapport contient les mêmes
faits que ceux vus par l'assistant, avec la date et l'heure, pour que le
support voie exactement ce qui a été vérifié. Faites un second rapport après
une correction pour montrer ce qui a changé.

## Si votre assistant ne se connecte pas

- **« Connexion impossible » ou « service indisponible » :** l'assistance à
  distance est désactivée, ou ses 48 heures sont écoulées. Réactivez-la sur la page du
  Maestro et reconnectez-vous.
- **La connexion fonctionnait et demande maintenant de se reconnecter :**
  l'assistance à distance a été réactivée ou le mot de passe propriétaire a été
  changé, ce qui déconnecte les connexions précédentes. Connectez-vous avec
  votre mot de passe propriétaire.
- **Se reconnecter ne suffit pas :** supprimez le connecteur dans votre
  assistant et ajoutez-le à nouveau.
- **Mistral Vibe : les outils n'apparaissent pas :** ouvrez une nouvelle
  conversation ; Vibe charge les outils du connecteur au début d'une
  conversation.
- **La section indique « Remote Connect n'est pas connecté » :** le Maestro
  n'est pas connecté à Tailscale pour le moment. L'assistance à distance
  refonctionne d'elle-même dès que Remote Connect est connecté ; inutile de la
  désactiver puis de la réactiver.
- **L'adresse ne répond pas du tout :** Remote Connect doit être configuré et
  joignable. Vérifiez l'état de la Connexion à distance sur la page du
  Maestro.

## Limites

- L'assistant explique ; il ne répare pas. C'est vous ou le support Aragon
  qui faites la modification.
- Il ne peut pas vérifier un Maestro éteint ou sans connexion Internet.
- Il voit la passerelle KNX, les satellites et le flux Node-RED du point de
  vue du Maestro : s'ils répondent et ce qu'ils signalent, pas leurs propres
  réglages internes.
