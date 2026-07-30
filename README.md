# SmartPocket — Student Budgeting App
### Product internship portfolio: survey → insight → market → design → analytics → build

SmartPocket is a budgeting app concept for university students living on a fixed monthly
allowance. Over a one-month internship I took it through a complete product cycle: primary
research, data analysis, market sizing, competitor analysis, product design, two analytics
dashboards that quantify the problem, and a working prototype app (built beyond the internship roadmap).

![Power BI dashboard](docs/screenshots/powerbi_dashboard.png)
<img width="622" height="346" alt="image" src="https://github.com/user-attachments/assets/0551e81e-c0d8-4ccb-bb8d-8b17fb0c3ea4" />


## The problem

University students receive a fixed allowance, rarely track small purchases, and run out of
money before the month ends. In my survey of 9 students:

- **8 of 9 save nothing** at all each month (average savings: Rs 1,111)
- Students spend **at or beyond their income** (~104–116% of allowance + earnings), with the
  gap covered by asking parents for more — 5 of 9 report doing so regularly
- **Food is the largest expense (30%)**, followed by travel (26%) and shopping (21%)
- In their own words: *"I end up spending most of the money at the beginning of the month"*,
  *"I end up broke in the last few days"*

## What's in this repository

| Folder | Contents |
|---|---|
| `01-research/` | Anonymized survey responses, Python exploratory data analysis, and research summary |
| `02-market-analysis/` | TAM/SAM/SOM market sizing, competitor analysis (Wallet, Money Manager, YNAB), and freemium revenue model |
| `03-product-design/` | Product concept, must-have features, user journey, and prototype screens designed in Canva |
| `04-dashboards/` | Excel dashboard (pivot tables, SUMIF-driven KPIs) and Power BI dashboards (DAX measures, cross-filtering) |
| `05-app/` | Working prototype app — scaffolded with Lovable from my designs, customized in Cursor, with a Supabase backend. See the [smartpocket-finance-hub]
| `06-presentation/` | Final pitch deck presenting the full project (PDF + PowerPoint) |
(https://github.com/zainabwaqar1/smartpocket-finance-hub) repository |
| `docs/screenshots/` | Dashboard and prototype images used in this README |

## The design

Six app screens designed in Canva, later implemented as the working prototype:

<img width="933" height="247" alt="ps" src="https://github.com/user-attachments/assets/4d4e1936-db4d-4126-84f1-c5c76cfa9f10" />

## The dashboards

The analytics dashboards model a 20-student month at transaction level — 10 expense entries
per student, category shares matched to the survey (food 30%, travel 26%, shopping 21%).
Headline findings, consistent across Excel and Power BI:

- Students spend **92% of their income** on average (conservative vs. the survey's ~104%+)
- **16 of 20 miss their savings goal**
- Spending is front-loaded: ~60% of the month's spending happens in weeks 1–2 — matching
  survey verbatims, and the direct motivation for SmartPocket's weekly budgeting feature

> **Data note:** survey data (9 respondents) is real and anonymized; the 20-student dashboard
> dataset is modeled to reflect the survey's observed distributions. All figures are in PKR.

## Skills demonstrated

Survey design · Python (pandas) EDA · Excel (pivot tables, SUMIF, INDEX/MATCH, dashboard
design) · Power BI (DAX measures, context transition, Top N filters, cross-filtering) ·
Market sizing · Competitive analysis · UX prototyping · AI-assisted app development (Lovable, Cursor, Supabase)

---
*Built during a product internship, 2026. Prototype and app are concept work, not a released product.*
