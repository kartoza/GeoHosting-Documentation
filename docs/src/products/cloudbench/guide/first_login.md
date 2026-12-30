---
title: Documentation
summary: GeoSpatialHosting Documentation
author: Lindie Strijdom
date: 2026-11-02
some_url: https://github.com/kartoza/GeoHosting-Documentation.git
copyright: Copyright 2026, Kartoza
contact:
license: This program is free software; you can redistribute it and/or modify it under the terms of the GNU Affero General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.
---

# First Log In & Accessing CloudBench

CloudBench is included with your GeoSpatialHosting account and gives you a central place to work with your hosted geospatial services and datasets.

Unlike some of the other GeoSpatialHosting products, CloudBench does not require you to create a separate instance or register for another account. You can access it directly through your existing GeoSpatialHosting dashboard.

<br>

## Step 1: Sign In to GSH

1. Open the [GeoSpatialHosting website](https://geospatialhosting.com/).
2. Click **Sign in** and use your existing GSH account.
3. Navigate to the dashboard.

<br>

<div class="image-with-caption">
  <img src="../../img/cloudbench-222-sign-in.png" alt="The GeoSpatialHosting Sign in window">
</div>

<br>

## Step 2: Open CloudBench

CloudBench uses your existing GeoSpatialHosting authentication, so you do not need to enter your login credentials again.

1. Find <span class="ui-page-label">CloudBench</span> in the left-hand menu of your dashboard.
2. Select <span class="ui-generic-label">CloudBench</span> to open the application.

Accounts that are billed outside GeoSpatialHosting under a service agreement do not have this menu entry.

The first time, you may see **Set up your Paystack payment method to use CloudBench.** Click **Set Up Payment** and complete the steps in [Set up your payment method](./billing.md#set-up-your-payment-method).

<br>

<div class="image-with-caption">
  <img src="../../img/cloudbench-222-sync-button.png" alt="The CloudBench entry in the dashboard menu, with the sync icon and its tooltip">
</div>

<br>

## Step 3: Accept the Disclaimer

When you open CloudBench, the **Welcome to Kartoza Cloud Bench** window explains its experimental status.

Read through the information and select <span class="ui-generic-label">Continue</span> to proceed. The window appears each time you open CloudBench unless you tick **Do not show this again!** before continuing.

<br>

<div class="image-with-caption">
  <img src="../../img/cloudbench-222-disclaimer.png" alt="The Welcome to Kartoza Cloud Bench window with the Do not show this again checkbox and Continue button">
</div>

<div class="alert alert-note">
  <div class="alert-icon">ℹ️</div>
  <div class="alert-text">
    CloudBench is currently an early preview and is not yet covered by GeoSpatialHosting's customer Service Level Agreement (SLA). Some features may change as the platform develops.
  </div>
</div>

<br>

## Step 4: Explore Your Connections

Once CloudBench has loaded, you will see the main interface.

The left-hand panel contains a connection tree where you can browse the services and resources available to your account.

<br>

Depending on your GeoSpatialHosting setup, you may see connections for:

<table class="my-table-style">
  <thead>
    <tr>
      <th>Connection</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>GeoServer</td>
      <td>Browse workspaces, data stores, layers, styles, and other GeoServer resources.</td>
    </tr>
    <tr>
      <td>PostgreSQL/PostGIS</td>
      <td>Browse database schemas and tables and execute SQL queries.</td>
    </tr>
    <tr>
      <td>GeoNode</td>
      <td>Access datasets available through your connected GeoNode site.</td>
    </tr>
    <tr>
      <td>S3 Storage</td>
      <td>Browse and manage files stored in connected object storage buckets.</td>
    </tr>
  </tbody>
</table>

<br>

Expand a connection in the tree to see the available resources.

<br>

<div class="image-with-caption">
  <img src="../../img/cloudbench-img-7.png" alt="Explore Your Connections">
</div>

<br>

## Step 5: Check Your Connections

When using CloudBench through GeoSpatialHosting, connections to your hosted instances are generally configured automatically.

Before getting started, check that your expected services are visible in the connection tree. If you have additional services or external storage locations you want to use, you can add your own connections.

If a hosted product is missing, [sync your hosted products to CloudBench](./sync.md).

<br>

---

**Next up:** Follow the Quickstart to get familiar with the complete workflow.

<br>
