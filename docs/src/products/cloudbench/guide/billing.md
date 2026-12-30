---
title: Documentation
summary: GeoSpatialHosting Documentation
date: 2026-12-30
some_url: https://github.com/kartoza/GeoHosting-Documentation.git
copyright: Copyright 2026, Kartoza
contact:
license: This program is free software; you can redistribute it and/or modify it under the terms of the GNU Affero General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.
---

# Server on Demand and Billing

Some CloudBench conversions run on a temporary server, called a **Server on Demand**. You pay for the time that server exists.

Server on Demand is charged in South African rand (ZAR) to a Paystack card.

## Set up your payment method

CloudBench opens only after you have a Paystack payment method. If you used Stripe before, you still need to add a Paystack card.

1. In the left-hand menu, click **CloudBench**.
2. If a form asks you to complete your billing information, fill it in first.
3. Click **Set Up Payment**.
4. Enter your card details in the Paystack window.

![The CloudBench page asking you to set up a Paystack payment method, with the Set Up Payment button](../img/cloudbench-222-payment-setup.png)

## How Server on Demand works

A server is started only when one of your CloudBench conversions needs it. One server can run more than one of your conversion jobs.

When you start a conversion, you can turn on the auto-destroy option to remove the server once the work is done. Otherwise the server keeps running, and you keep paying for it, until you delete it.

## How the price is calculated

- You are billed per started hour, from when the server is created until it is deleted. A server that exists for 4 hours 48 minutes is billed as 5 hours.
- The hourly rate, in ZAR, depends on the server type. Each amount is rounded up to the cent. For example, 5 billed hours at R0.45 per hour cost R2.25.
- A server is added to your bill after it is deleted. A running server is not part of the upcoming payment yet.
- A server with the status **failed** is not billed.

## View and delete your servers

In the left-hand menu, click **Server on Demand**.

![The Server on Demand page listing one running server and five deleted servers, with prices in ZAR](../img/cloudbench-222-server-on-demand.png)

The table has these columns:

- **ID**: the server's identifier. Use **Search by instance ID** to find one.
- **Server Type**: the location, CPUs, memory, and disk.
- **Status**: **provisioning**, **running**, **deleting**, **deleted**, or **failed**. Use **Filter by status** to show only one.
- **Jobs**: the number of conversion jobs given to the server.
- **Started**: when the server was created.
- **Duration**: how long it has existed, with the billed hours in brackets.
- **Price**: the amount, with the hourly rate below it. For a running server, this is the amount so far.

The column after **Price** shows **Charged at next payment** with a date, **Paid**, or **Not charged**.

To delete a server:

1. Click **Delete** on its row.
2. Read the confirmation message. A conversion that is still running on the server fails.
3. Click **Delete** to confirm.

## See what you will pay

1. In the left-hand menu, click **Billing**.
2. Go to **On Demand Payment**. The **Upcoming** heading shows the date of the next payment, which is the 1st of the next month, and the card that will be charged. Click **Update** to change the card.
3. On the **Server on Demand** row, click **Reveal** to list the servers in the upcoming payment. Click **Hide** to close the list.

![The On Demand Payment section with the Server on Demand row expanded to show three servers and a total of R8.70](../img/cloudbench-222-billing-on-demand.png)

The list contains the servers deleted since your last payment that have not been billed yet.

The **Subscriptions** table at the top of the page is for your hosted products, not for Server on Demand.

## Past payments and invoices

The **Payments** table, below **Upcoming**, has one row for each billing period.

![The Payments table with one paid Server on Demand period of R14.80](../img/cloudbench-222-billing-payments.png)

- **Period**: the dates the payment covers.
- **Organisations**: what was billed. **Server on Demand** is listed here when servers are included.
- **Status**: **Waiting Reconciliate**, **Waiting Payment**, **Waiting Invoice**, or **Paid**.
- **Amount**: the total for the period.
- **Invoice**: a button to download the invoice, shown once the invoice is available.
