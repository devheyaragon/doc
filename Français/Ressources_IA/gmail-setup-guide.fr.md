# Configurer Gmail pour les e-mails Aragon

Le service d'alarme de votre Maestro peut envoyer des e-mails : une copie de chaque
alarme, et des e-mails de routines, par exemple un rapport quotidien sur le Maestro. Il
les envoie depuis un compte Gmail qui vous appartient. Ce guide explique comment préparer
le compte.

L'e-mail est facultatif. Les alarmes sur le téléphone fonctionnent sans lui. Le Maestro
envoie uniquement par Gmail, mais les e-mails peuvent aller à n'importe quelle adresse.
Pourquoi il faut un compte : voir
[Pourquoi le Maestro ne peut-il pas simplement envoyer des e-mails lui-même ?](#pourquoi-le-maestro-ne-peut-il-pas-simplement-envoyer-des-e-mails-lui-même)

À la fin, il vous faut deux choses :

- l'**adresse Gmail**
- un **mot de passe d'application** : 16 caractères que Google crée pour le Maestro. Ce
  n'est pas votre mot de passe Google.

Ensuite, continuez avec le [guide du service d'alarme](alarm-service-user-guide.fr.md).

## Étape 1 : Choisir le compte

**Nous recommandons un compte Gmail réservé au Maestro.** Un mot de passe d'application donne accès à toute la boîte
aux lettres, et il est enregistré sur le Maestro. Avec un compte séparé, vos e-mails
privés ne sont pas concernés.

Exemple d'adresse : *dupont.maison@gmail.com*

Pour en créer un :

1. Déconnectez-vous de vos autres comptes Google, ou utilisez une fenêtre de navigation
   privée.
2. Ouvrez <https://accounts.google.com/signup>.
3. Cliquez sur **Créer un compte**, choisissez l'usage personnel et suivez les étapes.
   Google peut demander un numéro de téléphone.

Vous pouvez aussi utiliser un compte Gmail que vous avez déjà. Ces comptes **ne peuvent
pas** créer de mots de passe d'application :

- les comptes d'une entreprise, d'une école ou d'une autre organisation
- les comptes avec la Protection Avancée de Google
- les comptes dont la validation en deux étapes utilise uniquement des clés de sécurité

## Étape 2 : Activer la validation en deux étapes

Google ne donne des mots de passe d'application qu'aux comptes avec la validation en deux
étapes.

1. Connectez-vous sur <https://myaccount.google.com>.
2. Ouvrez **Sécurité et connexion**.
3. Sous « Comment vous connecter à Google », choisissez **Activer la validation en deux
   étapes** et suivez les étapes.

## Étape 3 : Créer le mot de passe d'application

1. Ouvrez <https://myaccount.google.com/apppasswords> avec le même compte.
2. Saisissez un nom, par exemple *Aragon*, et cliquez sur **Créer**.
3. Google affiche 16 caractères en quatre groupes. Copiez-les : Google ne les affiche que
   cette seule fois.
4. Saisissez l'adresse Gmail et le mot de passe d'application sur la page web du Maestro :
   **Alarmes**, **Comptes**, **Gmail pour les e-mails**, puis **Enregistrer**. Avec ou sans
   les espaces, les deux fonctionnent.

Si la page indique que les mots de passe d'application ne sont pas disponibles, vérifiez
l'étape 2 et la liste de l'étape 1.

## Pourquoi le Maestro ne peut-il pas simplement envoyer des e-mails lui-même ?

Il pourrait essayer, mais vous ne pourriez pas compter sur l'arrivée des e-mails.

- **Les services de messagerie se méfient des connexions de particuliers.** Des
  ordinateurs infectés à la maison servent souvent à envoyer du spam. De nombreux
  fournisseurs d'accès bloquent donc l'envoi direct, et de nombreux services de
  messagerie refusent les e-mails qui viennent directement d'une connexion privée.
- **L'expéditeur doit être vérifiable.** Gmail, par exemple, attend un expéditeur avec son
  propre domaine internet, configuré pour que ses e-mails puissent être vérifiés. Sinon,
  ils arrivent dans le spam ou sont refusés. Un Maestro à la maison n'a pas de tel
  domaine.
- **Une alarme ne doit pas se perdre sans que personne ne le remarque.** Avec votre propre
  compte, Gmail accepte l'e-mail d'un expéditeur connu, et le Maestro voit tout de suite
  si la connexion échoue.

**Pourquoi pas par un serveur de messagerie d'Aragon ?** Les e-mails sur votre maison
passeraient alors par notre serveur. Chaque Maestro aurait aussi besoin d'un accès à ce
serveur, et si un seul accès servait à envoyer du spam, les e-mails de toutes les maisons
pourraient être bloqués. Avec votre propre compte, vous gardez le contrôle et pouvez
retirer l'accès à tout moment.

**Le plus simple est de se passer de l'e-mail.** Les alarmes sur le téléphone n'ont besoin
que de Pushover. Gmail n'est nécessaire que pour les copies par e-mail et les e-mails de
routines.

## Bon à savoir

- **Si vous changez votre mot de passe Google, tous les mots de passe d'application cessent
  de fonctionner.** Créez-en un nouveau et inscrivez-le dans le Maestro. D'ici là, aucun
  e-mail n'est envoyé. Les alarmes sur le téléphone fonctionnent toujours.
- Pour retirer l'accès, ouvrez la page de l'étape 3 et supprimez *Aragon*.
- Google recommande la fonction « Se connecter avec Google » plutôt que les mots de passe
  d'application, quand une application la propose. Le service d'alarme ne la propose pas.
- Les e-mails apparaissent dans le dossier **Messages envoyés** du compte.
- Les premiers e-mails peuvent arriver dans le dossier spam du destinataire. Marquez-les
  comme « non-spam ».

Aide de Google : [validation en deux étapes](https://support.google.com/accounts/answer/185839?hl=fr),
[mots de passe d'application](https://support.google.com/accounts/answer/185833?hl=fr),
[règles pour les expéditeurs](https://support.google.com/mail/answer/81126?hl=fr).
