CUSTOMER

&#x20;   │

&#x20;   │ 1 : Many

&#x20;   ▼

TRANSPORT\_ORDER

&#x20;   │

&#x20;   │ 1 : Many

&#x20;   ▼

TRIP

&#x20;   │

&#x20;   ├──────────────► VEHICLE

&#x20;   │

&#x20;   ├──────────────► DRIVER

&#x20;   │

&#x20;   ▼

INVOICE



customers

&#x20;   │

&#x20;   ├── customer\_contacts

&#x20;   ├── customer\_addresses

&#x20;   │

&#x20;   ▼

transport\_orders

&#x20;   │

&#x20;   ├── order\_stops

&#x20;   ├── order\_cargo

&#x20;   │

&#x20;   ▼

trips

&#x20;   │

&#x20;   ├── trip\_stops

&#x20;   │

&#x20;   ├── vehicle\_id ─────► vehicles

&#x20;   │

&#x20;   ├── trailer\_id ─────► trailers

&#x20;   │

&#x20;   └── driver\_id ──────► drivers

&#x20;   │

&#x20;   ▼

invoices



\# FleetFlow MVP Tables



\## Security

\- users

\- roles

\- permissions

\- user\_roles



\## CRM

\- customers

\- customer\_contacts

\- customer\_addresses



\## Fleet

\- vehicles

\- trailers



\## Drivers

\- drivers



\## Orders

\- transport\_orders

\- order\_stops

\- order\_cargo



\## Dispatch

\- trips

\- trip\_stops



\## Finance

\- quotations

\- invoices



id UUID PRIMARY KEY

created\_at TIMESTAMP

updated\_at TIMESTAMP



deleted\_at TIMESTAMP NULL



CREATE TABLE users (

&#x20;   id UUID PRIMARY KEY,

&#x20;   username VARCHAR(100) UNIQUE NOT NULL,

&#x20;   email VARCHAR(255) UNIQUE NOT NULL,

&#x20;   password\_hash TEXT NOT NULL,

&#x20;   status VARCHAR(20) DEFAULT 'active',

&#x20;   created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,

&#x20;   updated\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP

);



CREATE TABLE roles (

&#x20;   id UUID PRIMARY KEY,

&#x20;   name VARCHAR(100) UNIQUE NOT NULL,

&#x20;   description TEXT

);



CREATE TABLE permissions (

&#x20;   id UUID PRIMARY KEY,

&#x20;   name VARCHAR(100) UNIQUE NOT NULL

);



CREATE TABLE user\_roles (

&#x20;   user\_id UUID REFERENCES users(id),

&#x20;   role\_id UUID REFERENCES roles(id),

&#x20;   PRIMARY KEY(user\_id, role\_id)

);



CREATE TABLE customers (

&#x20;   id UUID PRIMARY KEY,



&#x20;   account\_number VARCHAR(50) UNIQUE,



&#x20;   company\_name VARCHAR(255) NOT NULL,



&#x20;   registration\_number VARCHAR(100),



&#x20;   vat\_number VARCHAR(100),



&#x20;   email VARCHAR(255),



&#x20;   phone VARCHAR(50),



&#x20;   status VARCHAR(20) DEFAULT 'active',



&#x20;   created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,



&#x20;   updated\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP

);



CREATE TABLE customer\_contacts (

&#x20;   id UUID PRIMARY KEY,



&#x20;   customer\_id UUID NOT NULL

&#x20;       REFERENCES customers(id),



&#x20;   first\_name VARCHAR(100),



&#x20;   last\_name VARCHAR(100),



&#x20;   email VARCHAR(255),



&#x20;   phone VARCHAR(50),



&#x20;   position VARCHAR(100),



&#x20;   created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP

);



CREATE TABLE customer\_addresses (

&#x20;   id UUID PRIMARY KEY,



&#x20;   customer\_id UUID NOT NULL

&#x20;       REFERENCES customers(id),



&#x20;   address\_type VARCHAR(50),



&#x20;   address\_line\_1 TEXT,



&#x20;   city VARCHAR(100),



&#x20;   province VARCHAR(100),



&#x20;   country VARCHAR(100),



&#x20;   postal\_code VARCHAR(20)

);



CREATE TABLE vehicles (

&#x20;   id UUID PRIMARY KEY,



&#x20;   fleet\_number VARCHAR(50) UNIQUE,



&#x20;   registration VARCHAR(50) UNIQUE,



&#x20;   make VARCHAR(100),



&#x20;   model VARCHAR(100),



&#x20;   year INTEGER,



&#x20;   status VARCHAR(20),



&#x20;   created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP

);



CREATE TABLE trailers (

&#x20;   id UUID PRIMARY KEY,



&#x20;   fleet\_number VARCHAR(50),



&#x20;   registration VARCHAR(50),



&#x20;   trailer\_type VARCHAR(50),



&#x20;   status VARCHAR(20)

);



CREATE TABLE drivers (

&#x20;   id UUID PRIMARY KEY,



&#x20;   employee\_number VARCHAR(50),



&#x20;   first\_name VARCHAR(100),



&#x20;   last\_name VARCHAR(100),



&#x20;   id\_number VARCHAR(50),



&#x20;   license\_number VARCHAR(50),



&#x20;   phone VARCHAR(50),



&#x20;   status VARCHAR(20),



&#x20;   created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP

);



CREATE TABLE transport\_orders (

&#x20;   id UUID PRIMARY KEY,



&#x20;   order\_number VARCHAR(50) UNIQUE,



&#x20;   customer\_id UUID

&#x20;       REFERENCES customers(id),



&#x20;   status VARCHAR(50),



&#x20;   requested\_date DATE,



&#x20;   notes TEXT,



&#x20;   created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP

);



CREATE TABLE order\_stops (

&#x20;   id UUID PRIMARY KEY,



&#x20;   order\_id UUID

&#x20;       REFERENCES transport\_orders(id),



&#x20;   stop\_sequence INTEGER,



&#x20;   stop\_type VARCHAR(20),



&#x20;   address TEXT,



&#x20;   city VARCHAR(100)

);



CREATE TABLE order\_cargo (

&#x20;   id UUID PRIMARY KEY,



&#x20;   order\_id UUID

&#x20;       REFERENCES transport\_orders(id),



&#x20;   cargo\_type VARCHAR(100),



&#x20;   description TEXT,



&#x20;   weight NUMERIC(12,2),



&#x20;   volume NUMERIC(12,2)

);



CREATE TABLE trips (

&#x20;   id UUID PRIMARY KEY,



&#x20;   trip\_number VARCHAR(50) UNIQUE,



&#x20;   order\_id UUID

&#x20;       REFERENCES transport\_orders(id),



&#x20;   vehicle\_id UUID

&#x20;       REFERENCES vehicles(id),



&#x20;   trailer\_id UUID

&#x20;       REFERENCES trailers(id),



&#x20;   driver\_id UUID

&#x20;       REFERENCES drivers(id),



&#x20;   status VARCHAR(50),



&#x20;   planned\_departure TIMESTAMP,



&#x20;   planned\_arrival TIMESTAMP,



&#x20;   created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP

);



CREATE TABLE trip\_stops (

&#x20;   id UUID PRIMARY KEY,



&#x20;   trip\_id UUID

&#x20;       REFERENCES trips(id),



&#x20;   stop\_sequence INTEGER,



&#x20;   stop\_type VARCHAR(20),



&#x20;   address TEXT,



&#x20;   actual\_arrival TIMESTAMP,



&#x20;   actual\_departure TIMESTAMP

);



CREATE TABLE quotations (

&#x20;   id UUID PRIMARY KEY,



&#x20;   quote\_number VARCHAR(50) UNIQUE,



&#x20;   customer\_id UUID

&#x20;       REFERENCES customers(id),



&#x20;   amount NUMERIC(12,2),



&#x20;   status VARCHAR(50),



&#x20;   created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP

);



CREATE TABLE invoices (

&#x20;   id UUID PRIMARY KEY,



&#x20;   invoice\_number VARCHAR(50) UNIQUE,



&#x20;   customer\_id UUID

&#x20;       REFERENCES customers(id),



&#x20;   trip\_id UUID

&#x20;       REFERENCES trips(id),



&#x20;   amount NUMERIC(12,2),



&#x20;   status VARCHAR(50),



&#x20;   invoice\_date DATE,



&#x20;   created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP

);





