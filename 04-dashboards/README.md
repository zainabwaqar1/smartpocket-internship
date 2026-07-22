# Dashboards

**Excel** (`excel/SmartPocket_Student_Budget_Dashboard.xlsx`): a 200-row transaction dataset
(20 students × 10 monthly expense entries), SUMIF-driven student summary, pivot tables feeding
four charts, and formula-driven KPI cards. Fully data-driven: changing the dataset updates
everything on refresh.

**Power BI** (`powerbi/`):
- `survey_insights.pbix` — the week-1 research dashboard: survey overview, insights,
  problem statement and pain points, target user, user groups, and personas.
- `student_budget_dashboard.pbix` — the analytics dashboard: DAX measures with per-student
  context transition (SUMX + CALCULATE), Top N filtering, a savings goal-miss counter,
  weekly spending breakdown, and full cross-filtering. Data source:
  `sample_dataset_for_powerbi.xlsx`.

The modeled dataset follows the survey's observed distributions: per-student spending matches
the ~92%-of-income pattern, and category shares mirror the survey (food 30% / travel 26% /
shopping 21%). Entries are semi-aggregated line items (groceries, ride-hailing, one mobile
package per month) at realistic prices.
