# Data delivery project template

[Download the GitHub Projects field guide for data teams (PDF)](./docs/GitHub_Projects_Field_Guide_for_Data_Teams.pdf?raw=true)

A sales manager needs yesterday’s net sales by store for an 08:00 UTC call. This template shows a data analyst and a data engineer turning that request into a measurable objective, a source contract, a tested report and a supported service.

[Open the GitHub Project](https://github.com/users/Huzefaaa2/projects/3) · [Open the roadmap](https://github.com/users/Huzefaaa2/projects/3/views/4) · [Read the team playbook](docs/project-playbook.md) · [Read the solution design](docs/daily-sales-design.md)

[Explore the SQL walkthrough](sql/README.md) to trace a corrected refund into daily net sales and compare the result with Finance totals. Each SQL folder has its own guide.

[Open the **Daily Net Sales Power BI example**](powerbi/README.md) to refresh the editable report with fictional CSVs, then [check the expected results](powerbi/tests/README.md).

## Follow one delivery thread

| Work item | What to look for |
| --- | --- |
| [#1 · Replace the morning sales spreadsheet](https://github.com/Huzefaaa2/data-delivery-project-template/issues/1) | Intake · Sales Operations |
| [#2 · Cut daily sales preparation from 45 minutes to 10](https://github.com/Huzefaaa2/data-delivery-project-template/issues/2) | Objective · Sales Operations sponsor |
| [#3 · Discover the need and agree the solution](https://github.com/Huzefaaa2/data-delivery-project-template/issues/3) | Epic · Analytics lead |
| [#4 · Interview report users and set the scope](https://github.com/Huzefaaa2/data-delivery-project-template/issues/4) | Story · Data analyst |
| [#5 · Write the solution vision from five perspectives](https://github.com/Huzefaaa2/data-delivery-project-template/issues/5) | Story · Solution architect |
| [#6 · Agree the source contract, schema and target design](https://github.com/Huzefaaa2/data-delivery-project-template/issues/6) | Story · Data engineer |
| [#7 · Define functional and non-functional requirements](https://github.com/Huzefaaa2/data-delivery-project-template/issues/7) | Story · Data analyst + data engineer |
| [#8 · Build and reconcile the sales data product](https://github.com/Huzefaaa2/data-delivery-project-template/issues/8) | Epic · Engineering lead |
| [#9 · Load posted sales and refunds exactly once in the mart](https://github.com/Huzefaaa2/data-delivery-project-template/issues/9) | Story · Data engineer |
| [#10 · Test duplicate inputs and a corrected refund](https://github.com/Huzefaaa2/data-delivery-project-template/issues/10) | Task · Data engineer |
| [#11 · Publish a store-by-day report with freshness](https://github.com/Huzefaaa2/data-delivery-project-template/issues/11) | Story · Data analyst |
| [#12 · Reconcile report totals against the finance extract](https://github.com/Huzefaaa2/data-delivery-project-template/issues/12) | Task · Data analyst |
| [#13 · Release the report and operate the morning refresh](https://github.com/Huzefaaa2/data-delivery-project-template/issues/13) | Epic · Service owner |
| [#14 · Run user acceptance and rehearse rollback](https://github.com/Huzefaaa2/data-delivery-project-template/issues/14) | Story · Sales Operations + release owner |
| [#15 · Practice an 07:45 missed-refresh incident](https://github.com/Huzefaaa2/data-delivery-project-template/issues/15) | Task · Support engineer |
| [#16 · Add a week-over-week comparison to the sales report](https://github.com/Huzefaaa2/data-delivery-project-template/issues/16) | Feature request · Regional sales manager |
| [#17 · Review ten days of preparation time with the sponsor](https://github.com/Huzefaaa2/data-delivery-project-template/issues/17) | Task · Data analyst + sponsor |

## Try the acceptance test

Run `python3 examples/check_fixture.py` locally. It uses in-memory SQLite and Python’s standard library. Expected net is 80.00 for store A and −5.00 for store B. The test checks corrections, duplicate delivery and an unknown store. All business data, schedules and sign-offs described as samples are fictional. A completed training task can demonstrate a test without claiming a production release.

## Start another team project

1. Select **Use this template → Create a new repository** to copy the playbook, issue forms and example files. Choose visibility for your audience.
2. Open the [template board](https://github.com/users/Huzefaaa2/projects/3), choose **… → Make a copy**, name the new project and select **Draft issues will be copied**. This copies the bracketed starter cards, fields and views. The sales repository issues stay with their original board.
3. Link your new repository to the new project. In **Workflows**, configure auto-add for its issues, or add the issues to the project as you create them. Replace bracketed text and choose **Convert to issue** when a draft needs assignment or native sub-issues.
4. Use **Issues → New issue** for the six work-item forms. Set up the hierarchy under the business objective. Set dates on the new epics and confirm they appear on Roadmap. Reuse the [worked Wiki templates](https://github.com/Huzefaaa2/inventory-reorder-project-example/wiki) for the supporting records.

[GitHub’s project-copy reference](https://docs.github.com/en/issues/planning-and-tracking-with-projects/creating-projects/copying-an-existing-project)
