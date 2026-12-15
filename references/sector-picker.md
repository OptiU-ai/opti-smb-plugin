# Sector picker

Pass the owner's kind of business to `opti_profile` as `sector_pack`: a sector from the first column (its id or its name) or a sector pack id. Opti maps it to its sector pack. A sector in the second table is one Opti is not built for: `opti_profile` refuses it in plain words, the profile stays as it was, and nothing is charged. Say the refusal as it is; never tell the owner their business is wrong, only that Opti is not built for it.

## Sectors Opti is built for

| Sector | Id | Group | Sector pack |
|---|---|---|---|
| Cafe or coffee shop | `cafe` | Food and drink | `food_hospitality` |
| Restaurant | `restaurant` | Food and drink | `food_hospitality` |
| Food truck | `food_truck` | Food and drink | `food_trucks_bars` |
| Bakery | `bakery` | Food and drink | `food_trucks_bars` |
| Bar or taproom | `bar` | Food and drink | `food_trucks_bars` |
| Grocer or market | `grocer` | Retail | `retail` |
| Online shop or wholesale | `online_shop` | Retail | `retail` |
| Liquor store | `liquor_store` | Retail | `liquor_convenience` |
| Convenience store | `convenience_store` | Retail | `liquor_convenience` |
| Hardware or home store | `hardware_store` | Retail | `hardware_stores` |
| Boutique or gift shop | `boutique` | Retail | `boutiques` |
| Florist | `florist` | Retail | `florists` |
| HVAC | `hvac` | Trades and home services | `hvac` |
| Plumbing | `plumbing` | Trades and home services | `plumbing` |
| Electrical | `electrical` | Trades and home services | `electrical` |
| Landscaping or lawn care | `landscaping` | Trades and home services | `landscaping` |
| Pest control | `pest_control` | Trades and home services | `pest_control` |
| Pool service | `pool_service` | Trades and home services | `pool_service` |
| Cleaning crews | `cleaning` | Trades and home services | `cleaning_crews` |
| Roofing or another trade | `roofing` | Trades and home services | `trades` |
| General contractor | `general_contractor` | Trades and home services | `general_contractors` |
| Remodeler | `remodeler` | Trades and home services | `general_contractors` |
| Auto repair | `auto_repair` | Auto | `auto_repair` |
| Body shop | `body_shop` | Auto | `auto_repair` |
| Tire shop | `tire_shop` | Auto | `auto_repair` |
| Car wash | `car_wash` | Auto | `auto_logistics` |
| Hair salon | `hair_salon` | Personal care and local services | `salon_spa` |
| Barber | `barber` | Personal care and local services | `salon_spa` |
| Nail salon | `nail_salon` | Personal care and local services | `salon_spa` |
| Day spa (no medical services) | `day_spa` | Personal care and local services | `salon_spa` |
| Laundromat | `laundromat` | Personal care and local services | `personal_care` |
| Dry cleaner | `dry_cleaner` | Personal care and local services | `dry_cleaning` |
| Pet grooming | `pet_grooming` | Personal care and local services | `pet_grooming` |
| Gym | `gym` | Personal care and local services | `gym_studios` |
| Yoga, pilates or fitness studio | `studio` | Personal care and local services | `gym_studios` |
| Self-storage | `self_storage` | Personal care and local services | `self_storage` |
| Agency | `agency` | Professional services | `professional_services` |
| IT or managed services | `it_msp` | Professional services | `professional_services` |
| Engineering | `engineering` | Professional services | `professional_services` |
| Architecture | `architecture` | Professional services | `professional_services` |
| Bookkeeper or accountant | `bookkeeper` | Professional services | `professional_services` |
| Staffing | `staffing` | Professional services | `professional_services` |
| Security firm | `security_firm` | Professional services | `professional_services` |
| Home care (non-medical) | `home_care` | Professional services | `professional_services` |
| Maker or light manufacturing | `maker` | Other | `makers` |
| Nonprofit | `nonprofit` | Other | `nonprofits` |
| Another kind of business | `other` | Other | `any` |

## Sectors Opti is not built for

| Sector | Id | Why |
|---|---|---|
| Dental practice | `dental_clinic` | It would hold patient health records, which are regulated (HIPAA), and Opti is not built to hold them. |
| Medical clinic or doctor's office | `medical_clinic` | It would hold patient health records, which are regulated (HIPAA), and Opti is not built to hold them. |
| Physiotherapy or chiropractic practice | `physio` | It would hold patient health records, which are regulated (HIPAA), and Opti is not built to hold them. |
| Veterinary clinic | `veterinary` | It would hold animal-patient and owner health records, and Opti is not built to hold them. |
| Med spa (medical services) | `med_spa` | It would hold patient health records, which are regulated (HIPAA). A spa with no medical services is in the list. |
| Pharmacy | `pharmacy` | It would hold prescription and patient records, which are regulated (HIPAA), and Opti is not built to hold them. |
| Law firm with client trust accounts | `law_trust` | Client trust money has strict rules about how it is held and reported, and Opti is not built to read it. |
| Lender | `lender` | A lending business is regulated, and Opti is not built for its books. |
| Insurer or insurance agency | `insurer` | An insurance business is regulated, and Opti is not built for its books. |
| Financial adviser | `financial_adviser` | An advice business is regulated, and Opti is not built for its books. |
| Crypto business | `crypto` | A crypto business is regulated and its books are different, and Opti is not built for them. |
| Cannabis business | `cannabis` | Card and bank rules for this kind of business differ, and Opti is not built for it. |
| Firearms business | `firearms` | Card and bank rules for this kind of business differ, and Opti is not built for it. |
| Gambling business | `gambling` | Card and bank rules for this kind of business differ, and Opti is not built for it. |
