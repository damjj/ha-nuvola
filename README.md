# Nuvola Registro Elettronico – Home Assistant

Integrazione custom non ufficiale per Nuvola Madisoft.

## Versione 0.9.5

Questa versione mantiene gli endpoint, la logica di lettura, i sensori e il supporto pagamenti della 0.9.4. Aggiunge una seconda modalità di autenticazione per account che richiedono SPID/CIE: il login viene completato nel browser e Home Assistant utilizza il cookie di sessione Nuvola per ottenere il token API tramite `login-from-web`.

### Autenticazione username/password
Compilare i campi Nome utente e Password. Il flusso preesistente resta disponibile.

### Autenticazione SPID/CIE
1. Accedere a Nuvola nel browser tramite SPID/CIE.
2. In Firefox aprire Strumenti sviluppatore → Rete e selezionare una richiesta verso `nuvola.madisoft.it` successiva al login.
3. Nelle intestazioni della richiesta individuare `Cookie` e copiare esclusivamente il valore associato a `nuvola` (non il testo `Cookie:`, non altri cookie).
4. In Home Assistant configurare l'integrazione lasciando vuoti username e password e incollando il valore nel campo Cookie di sessione.

Il cookie è una credenziale equivalente a una sessione autenticata: conservarlo segreto e non condividerlo. Se la sessione web scade, sarà necessario rifare SPID/CIE e aggiornare il cookie nella configurazione. Il token API viene invece riottenuto automaticamente finché la sessione web resta valida.

### Limiti e test
La modalità SPID/CIE usa un cookie fornito manualmente: questa versione non esegue il login interattivo SPID/CIE direttamente da Home Assistant e non aggira eventuali scadenze/revoche della sessione. Il codice è stato verificato staticamente e compilato; non è stato possibile testare l'accesso con l'account Nuvola dell'utente.

## Installazione manuale
Copiare `custom_components/nuvola` in `/config/custom_components/nuvola/` e riavviare Home Assistant. Conservare prima una copia della cartella attuale per il rollback.
