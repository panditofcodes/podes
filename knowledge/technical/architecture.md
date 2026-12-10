# Frappe Application Architecture

Piyush's development work includes reusable application components, shared utilities, client-specific extensions, hooks and environment separation.

## Shared-core approach
A shared core application, referred to in the work context as `pinnacle_erpnext_core`, was used as a reusable foundation. Separate client applications imported shared methods and activated client-specific behavior through hooks.

The approach includes keeping reusable logic in a shared app, isolating client-specific workflows, maintaining stable import paths/APIs, activating behavior through hooks and overrides, avoiding duplicated logic and considering version compatibility.

## Frappe extension points
Document events, custom controllers/services, whitelisted methods, permission query conditions, client/list scripts, custom DocTypes, reports/pages, fixtures, custom fields, Property Setters, migration routines and background jobs.

## Environments
The work context includes separate development, QA and production benches/sites, Git-based app updates, migrations, dependency management and Nginx/site configuration.

Do not disclose client-specific app names, domains, site names, hostnames, IP addresses or internal infrastructure details. Do not claim a complete automated deployment pipeline.
