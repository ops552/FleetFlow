\# FleetFlow Architecture



\## System Overview



FleetFlow is a modular Transport Management System (TMS) and Fleet Management Platform.



Architecture Style:



\* API First

\* Modular Monolith (Version 1)

\* Microservice Ready (Future)



\---



\# Technology Stack



\## Frontend



Framework:



\* Next.js



Language:



\* TypeScript



UI Framework:



\* Tailwind CSS



State Management:



\* Zustand



HTTP Client:



\* Axios



\---



\## Backend



Framework:



\* FastAPI



Language:



\* Python



ORM:



\* SQLAlchemy



Authentication:



\* JWT



Validation:



\* Pydantic



\---



\## Database



Database Engine:



\* PostgreSQL



Database Naming Convention:



\* snake\_case



Primary Keys:



\* UUID



Timestamps:



\* created\_at

\* updated\_at



Soft Delete:



\* deleted\_at



\---



\# Backend Structure



backend/



app/

api/

models/

schemas/

services/

repositories/

core/

utils/



modules/



security/

crm/

locations/

fleet/

drivers/

orders/

dispatch/

tracking/

fuel/

maintenance/

documents/

finance/

notifications/

compliance/

reporting/



\---



\# Frontend Structure



frontend/



src/



components/

pages/

layouts/

hooks/

services/

stores/

types/

utils/



\---



\# Core Business Flow



Customer

→ Quotation

→ Transport Order

→ Planning

→ Dispatch

→ Trip

→ POD

→ Invoice

→ Payment



\---



\# MVP Modules



Version 1 Includes:



\* Security

\* CRM

\* Fleet

\* Drivers

\* Orders

\* Dispatch

\* Finance



Version 1 Excludes:



\* WhatsApp

\* Mobile App

\* AI Assistant

\* Accounting Integrations



\---



\# Authentication



User Login



↓



JWT Token



↓



Role Verification



↓



Permission Verification



↓



Access Granted



\---



\# API Standard



Example:



GET /api/customers



POST /api/customers



PUT /api/customers/{id}



DELETE /api/customers/{id}



\---



\# Development Standards



Naming:



\* snake\_case database

\* PascalCase classes

\* camelCase variables



Documentation:



\* Every API documented

\* Every module documented



Testing:



\* Unit Tests

\* Integration Tests



Version Control:



\* Git



Branch Strategy:



main

develop

feature/\*

bugfix/\*



\---



\# Deployment



Docker



↓



Ubuntu Server



↓



NGINX



↓



FleetFlow

