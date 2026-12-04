# Mini Games & Paare

## Dauerhafte Datenspeicherung auf Streamlit Community Cloud

Die App verwendet Supabase als dauerhaften Speicher. Auf Streamlit Community Cloud
können lokale Dateien bei einem Neustart zurückgesetzt werden; deshalb startet die
App ohne Supabase-Konfiguration nicht.

1. Erstelle ein Supabase-Projekt.
2. Öffne den SQL Editor im Projekt und führe dieses SQL aus:

   ```sql
   create table public.app_state (
     storage_key text primary key,
     payload jsonb not null
   );

   alter table public.app_state enable row level security;
   grant all on public.app_state to service_role;
   ```

3. Kopiere die Project URL und den `service_role`-Key aus den API-Einstellungen
   des Projekts. Trage beide in den Streamlit-Cloud-App-Einstellungen unter
   **Settings → Secrets** ein:

   ```toml
   supabase_url = "https://<project-ref>.supabase.co"
   supabase_service_role_key = "<service_role-key>"
   ```

   Der `service_role`-Key ist ein geheimes Server-Zugangsmittel. Speichere ihn
   ausschließlich in den Streamlit Secrets, niemals im Repository oder im
   Browser.

4. Starte die App neu. Fehlt der jeweilige Datensatz in Supabase, importiert die
   App die vorhandenen JSON-Dateien einmalig als Startdaten. Ein bereits in Supabase
   vorhandener Datensatz wird nicht durch lokale Daten ersetzt. Alle folgenden
   Lese- und Schreibvorgänge verwenden ausschließlich Supabase.

Die JSON-Dateien werden nach erfolgreichem Import nicht mehr aktualisiert und dienen
nur als Migrationsquelle. Daten, die bereits durch einen Hosting-Neustart verloren
gingen, lassen sich nicht aus Supabase wiederherstellen; falls vorhanden, importiere
eine zuvor exportierte CSV-Datei über die App.
