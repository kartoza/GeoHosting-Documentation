---
title: Documentation
summary: GeoSpatialHosting Documentation
date: 2026-12-30
some_url: https://github.com/kartoza/GeoHosting-Documentation.git
copyright: Copyright 2026, Kartoza
contact:
license: This program is free software; you can redistribute it and/or modify it under the terms of the GNU Affero General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.
---

# Sync Hosted Products to CloudBench

CloudBench adds your hosted GeoServer, GeoNode, and PostGIS products as connections. If one of them does not show up in CloudBench, use the sync button.

## When to use the sync button

Use it when:

- A hosted GeoServer, GeoNode, or PostGIS product is missing from the CloudBench connection tree.
- A product you deleted still appears in the connection tree.

The sync sends your GeoServer, GeoNode, and PostGIS products, with their login details, to CloudBench again, and removes the ones you have deleted. It does not change the products themselves. Other product types and external connections are not affected.

## Sync your products

1. Sign in to GeoSpatialHosting and open your dashboard.
2. In the left-hand menu, find **CloudBench**.
3. Click the circular arrows icon on the right of the **CloudBench** row. Hovering over it shows **Sync your hosted products to CloudBench (if one isn't showing there yet)**.

    ![The CloudBench menu row with the sync icon and its tooltip](../img/cloudbench-222-sync-button.png)

4. Wait while the icon spins. The message **Synced to CloudBench** confirms that the sync is done.

    ![The Synced to CloudBench message in the top right corner of the dashboard](../img/cloudbench-222-synced.png)

If you are on the CloudBench page when the sync finishes, the page reloads so that the connection tree is up to date. Otherwise, open **CloudBench** from the menu.

## If the sync fails

The message **Failed to sync to CloudBench:** is followed by the reason. Try again after a few minutes. If it keeps failing, [create a support ticket](https://geospatialhosting.com/#/dashboard/support).
