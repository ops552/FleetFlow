\# FleetFlow Database Overview



\## Database Engine



PostgreSQL



\## Architecture



FleetFlow uses a modular database design.



Each business module owns its own set of tables while maintaining relationships through foreign keys.



Modules:



1\. Security \& Users

2\. CRM

3\. Locations

4\. Fleet

5\. Drivers

6\. Transport Orders

7\. Dispatch \& Planning

8\. GPS \& Tracking

9\. Fuel Management

10\. Maintenance

11\. Documents

12\. Finance

13\. Notifications

14\. Compliance

15\. Reporting



\## Total Tables



96



\## Core Business Entities



\* Customers

\* Vehicles

\* Drivers

\* Transport Orders

\* Trips

\* Invoices



\## Key Relationships



Customer

→ Transport Order

→ Trip

→ POD

→ Invoice



Vehicle

→ Trip



Driver

→ Trip



Trip

→ Revenue



Trip

→ Costs



Revenue - Costs = Profitability



\## Database Standards



\* UUID Primary Keys

\* Foreign Key Constraints

\* Soft Deletes

\* Audit Logging

\* Created Date

\* Updated Date

\* Status Fields



