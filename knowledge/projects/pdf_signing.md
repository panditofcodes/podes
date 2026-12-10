# Digital PDF Signing and Local DSC

## ERPNext PDF-signing application

Source includes central API/FTPS signing configuration, DocType-to-Print-Format and Email Template mapping, signing job enqueueing on configured Sales Invoice submission, PDF generation, API/FTPS signing paths, optional local DSC URL, signed PDF download, optional customer email delivery, Digital Signing Email Log/status records and a configuration page.

## Local DSC service

A separate FastAPI service contains health, certificate discovery and PDF-signing routes; PKCS#11 token/library discovery; certificate enumeration and selection by serial; pyHanko PDF signing; base64 request/response models; and structured errors for missing token/certificate, invalid PIN and signing failures.

## Verification boundaries

The presence of configuration, controllers, background jobs and service routes establishes source-level development, not successful end-to-end execution.

The empty/invalid automated-signing JSON artifact is an additional source-integrity issue. Do not assume that all DocTypes and migrations are ready for deployment.

External API/FTPS endpoints were not exercised. A compatible token, driver/library and certificate were not available for live testing. End-to-end ERPNext-to-local-service connectivity was not verified. The supplied signing archive also contained an empty/invalid automated-signing JSON artifact.
