# Configurer Pushover pour les alarmes Aragon

Pushover est une application qui reçoit les alarmes de votre Maestro sur le
téléphone. Ce guide explique comment créer les comptes et où trouver les deux codes
dont le Maestro a besoin :

| Code | Ce que c'est | Combien |
|---|---|---|
| **API Token** | identifie votre Maestro comme expéditeur | un pour la maison |
| **User Key** | identifie la personne qui reçoit les alarmes | un par personne |

Ensuite, continuez avec le [guide du service d'alarme](alarm-service-user-guide.fr.md).

Les noms des menus et des boutons de Pushover sont donnés ici en anglais.

## Ce que cela coûte

Pushover est un service de Pushover, LLC, et non d'Aragon. Vous avez votre propre
compte et payez directement à Pushover. En décembre 2026 :

- 30 jours d'essai gratuit.
- Ensuite 4,99 dollars américains, une seule fois, pour chaque plateforme
  (iPhone/iPad, Android ou ordinateur) utilisée par une personne. Il n'y a pas
  d'abonnement.
- 10 000 messages par mois sont compris.

Prix actuels : <https://pushover.net/pricing>.

**Après l'essai, un téléphone sans achat ne reçoit plus d'alarmes.** Achetez la
licence à temps, pour chaque personne à alerter.

## Étape 1 : Chaque personne : installer l'application et créer un compte

Chaque personne qui doit recevoir des alarmes le fait sur son propre téléphone.

1. Installez **Pushover** depuis l'App Store (iPhone) ou Google Play (Android).
2. Ouvrez l'application. Elle vous guide pour créer un compte et enregistrer le
   téléphone. Autorisez les notifications quand le téléphone le demande.
3. Trouvez votre **User Key** : 30 lettres et chiffres. Pushover l'envoie par e-mail.
   Elle se trouve aussi dans l'application sous **Settings** et, une fois connecté, en
   haut de la page <https://pushover.net>.
4. Donnez la User Key à la personne qui configure le Maestro. Elle se saisit sur la page web
   du Maestro : **Alarmes**, **Contacts**, **Ajouter un contact**.

Un compte peut avoir plusieurs appareils, par exemple un téléphone et une tablette.
Les alarmes arrivent sur tous.

## Étape 2 : Une personne : créer l'API Token du Maestro

Une seule personne le fait, pour toute la maison.

1. Connectez-vous sur <https://pushover.net>.
2. Ouvrez <https://pushover.net/apps/build> (ou **Create an Application/API Token** en
   bas de la page d'accueil).
3. **Name** : par exemple *Aragon*. Votre téléphone affiche ce nom comme expéditeur.
   Les autres champs et l'icône sont facultatifs.
4. Acceptez les conditions et cliquez sur **Create Application**.
5. Copiez l'**API Token** : 30 lettres et chiffres.
6. Saisissez-le sur la page web du Maestro : **Alarmes**, **Comptes**, **API Token de
   Pushover**, puis **Enregistrer**.

Ne confondez pas les deux codes : la User Key est sur la page d'accueil, l'API Token
est sur la page de l'application que vous venez de créer.

## Étape 3 : Entendre une urgence même la nuit

Un téléphone en mode silencieux ou en mode « Ne pas déranger » reste muet si vous
n'autorisez pas Pushover à émettre un son. Faites-le sur chaque téléphone.

**iPhone**

1. Dans l'application Pushover, ouvrez **Settings** et activez **Critical Alerts** pour
   la priorité « Emergency », et si vous le souhaitez aussi pour « High ».
2. Confirmez la question affichée par l'iPhone.
3. Choisissez dans l'application Pushover le volume de ces alertes. Elles ne suivent pas
   le volume du téléphone.

**Android**

1. Balayez l'écran du haut vers le bas, puis appuyez longuement sur **Ne pas
   déranger**.
2. Appuyez sur **Applications**, puis ajoutez **Pushover**.
3. Autorisez toutes les notifications et vérifiez que toutes les options sont activées.
4. Dans les réglages de batterie du téléphone, excluez Pushover de l'optimisation de la
   batterie. Sinon, les alarmes peuvent arriver en retard.
5. Dans les réglages de l'application Pushover, vous pouvez choisir que ses sons soient
   joués comme une alarme de réveil. On les entend alors aussi en mode silencieux.

Les menus varient selon le fabricant et la version. Aide de Pushover (en anglais) :
[« Ne pas déranger » sur Android](https://support.pushover.net/i258-overriding-do-not-disturb-on-android),
[aucune notification](https://support.pushover.net/i15-not-receiving-notifications-for-pushover-messages).

**Faites toujours un essai :** mettez le téléphone en mode silencieux et cliquez sur
**Tester une urgence** sur la page **Alarmes**, comme à l'étape 3 du
[guide du service d'alarme](alarm-service-user-guide.fr.md#étape-3-tester).

## Gardez les codes secrets

Toute personne qui possède les deux codes peut envoyer des messages sur votre téléphone.
Ne les publiez pas et ne les donnez à personne qui n'en a pas besoin. Si l'API Token a
été divulgué, créez-en un nouveau dans Pushover et inscrivez-le dans le Maestro.
