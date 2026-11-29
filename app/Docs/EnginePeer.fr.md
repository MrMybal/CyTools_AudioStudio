# Moteurs de calcul CyEIP

Opérations compatibles : generate_sfx, transcribe_audio.

Installez ce Tool, ses moteurs et ses modèles sur l’hôte. Définissez
CYTOOLS_ENGINE_PEER_TOKEN dans l’environnement privé des deux machines. Démarrez
l’hôte sans interface depuis le dossier du Tool :

    runtime/python/Scripts/python.exe app/tool.py --engine-host --listen 127.0.0.1:7777

Choisissez une adresse d’écoute joignable pour héberger sur un autre ordinateur.
La première ligne indique le port et l’empreinte TLS. Dans Options → Moteurs de
calcul (CyEIP), choisissez Machine distante, indiquez l’adresse wss:// et
l’empreinte. Enregistrez puis redémarrez. Pour un nouvel essai local,
sélectionnez Local et redémarrez. Enregistrez ou exportez les résultats avant
de terminer la tâche. Le choix Local utilise les moteurs existants.

Les paramètres sélectionnent les modèles installés sur l’hôte. Utilisez des
fichiers autonomes comme le GLB pour les maillages. Le binaire livré cible
Windows x64. Pour une autre plateforme, compilez engine_peer_native avec
CyEIP 0.1.0 et JSON_INCLUDE pointant vers le dossier contenant nlohmann/json.hpp.
