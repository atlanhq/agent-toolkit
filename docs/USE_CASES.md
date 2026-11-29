# Use cases

What you can do with Atlan from an AI client (Claude Code, Cursor, Codex, Claude
Desktop, or any MCP client) once it is connected to the hosted Atlan MCP server at
`https://mcp.atlan.com/mcp`.

Each section lists the kinds of questions and tasks the server handles, with example
prompts you can paste into your client. You don't need to name a tool; the agent
picks one. Tool names are given for reference.

> [!NOTE]
> The tools available depend on your Atlan tenant. Some are enabled per tenant
> (for example SQL querying), and write actions respect your Atlan permissions.
> If a tool reports that it is not enabled, ask your Atlan admin.

## Contents

- [Discover data](#discover-data)
- [Count and break down assets](#count-and-break-down-assets)
- [Understand an asset](#understand-an-asset)
- [Trace lineage and assess impact](#trace-lineage-and-assess-impact)
- [Curate and certify assets](#curate-and-certify-assets)
- [Build a business glossary](#build-a-business-glossary)
- [Organize data with domains and data products](#organize-data-with-domains-and-data-products)
- [Manage data quality rules](#manage-data-quality-rules)
- [Query data in the source](#query-data-in-the-source)
- [Find people and teams](#find-people-and-teams)
- [Learn how Atlan works](#learn-how-atlan-works)

## Discover data

Find assets by topic, in plain language, or by exact filters such as connector,
type, owner, certificate, tag, domain, or glossary term.

- *"What data do we have about customer churn?"*
- *"Which table has the monthly retention rate?"*
- *"Find verified Snowflake tables owned by the finance team."*
- *"Show me dashboards tagged PII."*
- *"List the tables in the `analytics` schema that start with `dim_`."*

Typical tools: `semantic_search` for questions, `search_assets` for exact filters.

## Count and break down assets

Get totals and breakdowns for audits and catalog health checks, without listing
every asset.

- *"How many tables are verified versus draft?"*
- *"How many assets does each connector have?"*
- *"Which domains have the most dashboards?"*
- *"How many columns have no description?"*

Typical tool: `search_assets` with counts or aggregations.

## Understand an asset

Get the details of an asset you already found: columns, description, README,
owners, certificate, tags, glossary terms, and custom metadata.

- *"Describe the `orders` table and its columns."*
- *"Who owns this dashboard, and is it certified?"*
- *"What custom metadata is set on `fct_revenue`?"*
- *"Which attributes does a Looker dashboard have?"*

Typical tools: `get_assets`, `describe_asset_type`.

## Trace lineage and assess impact

Follow data upstream to its sources or downstream to everything that consumes it.

- *"Where does the data in `fct_revenue` come from?"*
- *"What dashboards break if I drop the `customer_id` column?"*
- *"Show the pipeline that loads `stg_orders`."*
- *"List every downstream asset of this table, two hops deep."*

Typical tool: `traverse_lineage` (direction `UPSTREAM` or `DOWNSTREAM`).

## Curate and certify assets

Update descriptions, certificates, READMEs, and term links from the chat.

- *"Write a description for `dim_customer` based on its columns."*
- *"Mark the `orders` table as VERIFIED."*
- *"Deprecate the old `revenue_v1` dashboard."*
- *"Add a README to this table explaining how it is refreshed."*
- *"Link the glossary term Active Customer to `dim_customer`."*

Certificate statuses are `VERIFIED`, `DRAFT`, and `DEPRECATED`.

Typical tool: `update_assets_tool`.

## Build a business glossary

Create glossaries, categories, and terms. The agent searches first so it doesn't
create duplicates.

- *"Create a Finance glossary."*
- *"Add the terms ARR, MRR, and Churn Rate to the Finance glossary, with definitions."*
- *"Create a Revenue category under Finance and move the revenue terms into it."*
- *"Which glossary terms are linked to `fct_revenue`?"*

Typical tools: `create_glossaries`, `create_glossary_categories`,
`create_glossary_terms`.

## Organize data with domains and data products

Create domains and subdomains, and data products that link to existing assets.

- *"Create a Marketing domain with Campaigns and Attribution subdomains."*
- *"Create a Customer 360 data product in the Marketing domain with these three tables."*
- *"Which data products belong to the Finance domain?"*

Typical tools: `create_domains`, `create_data_products`.

## Manage data quality rules

Create, update, schedule, and remove data quality checks, and find which checks
exist or are failing.

- *"Add a null check on `orders.customer_id`."*
- *"Make sure `order_id` is unique in `orders`."*
- *"Check that `email` matches a valid email pattern."*
- *"Run the quality rules on `orders` every day at 6 AM UTC."*
- *"Which tables have failing quality checks?"*

Typical tools: `create_dq_rules_tool`, `update_dq_rules_tool`,
`schedule_dq_rules_tool`, `delete_dq_rules_tool`.

## Query data in the source

Run read-only SQL against a connected source to look at actual rows, not just
metadata. Enabled per tenant.

- *"Show 10 sample rows from `orders`."*
- *"What was total revenue last month in `fct_revenue`?"*

Typical tool: `query_assets`.

## Find people and teams

Look up users and groups, for example to find an owner or filter by team.

- *"Who is in the data-platform group?"*
- *"What assets does Priya own?"*

Typical tools: `get_users`, `get_groups`.

## Learn how Atlan works

Ask how an Atlan feature works. Answers come from the Atlan documentation.

- *"How do I set up a Snowflake connection in Atlan?"*
- *"What is the difference between a domain and a data product?"*

Typical tool: `search_atlan_docs`.

## See also

- [Atlan MCP overview](https://docs.atlan.com/product/capabilities/atlan-ai/how-tos/remote-mcp-overview)
- [`atlan-search` skill](../skills/atlan-search/SKILL.md): how the agent picks a search
  tool and filters
