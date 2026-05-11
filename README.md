# REST API GRC Data Integration Project

## Overview

This project is a Python-based REST API integration tool that simulates how GRC teams can pull security or compliance findings from an external system, process the data, assign governance risk levels, and generate reporting outputs.

The project demonstrates how API integrations can support compliance automation, governance reporting, and risk prioritization workflows.

## Business Problem

GRC teams often rely on data from multiple systems such as ticketing tools, security platforms, vendor systems, and compliance monitoring tools.

Manually collecting and organizing this information can create delays, inconsistent reporting, and weak visibility into risk posture.

This project shows how Python can automate the process of collecting external data through a REST API and transforming it into governance-ready outputs.

## What the Tool Does

The Python script:

- Connects to a REST API
- Pulls JSON data from the API
- Processes the data into structured findings
- Assigns risk levels
- Assigns governance owners
- Exports processed findings to CSV
- Creates a governance summary report

## API Used

This project uses a public demo API:

```text
https://jsonplaceholder.typicode.com/todos