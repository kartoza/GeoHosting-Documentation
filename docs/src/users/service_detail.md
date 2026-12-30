---
title: Hosted Product Details
---

# Hosted Product Details

Each product you host on GeoSpatialHosting (GSH) has its own details page. It shows how to reach the product and, through its <span class="ui-page-label">Monitoring</span> page, how much CPU, memory and storage it uses.

This page explains how to:

- [open the details of a product](#open-the-details-of-a-product);
- [get your password](#get-your-password);
- [find the PostGIS connection details](#find-the-postgis-connection-details);
- [connect from QGIS](#connect-from-qgis);
- [check how your product is doing](#check-how-your-product-is-doing);
- [check how much storage is used](#check-how-much-storage-is-used);
- [read the CPU, memory and network panels](#read-the-cpu-memory-and-network-panels).

## Open the details of a product

1. Click <span class="ui-page-label">Dashboard</span> in the top navigation bar. The [Hosted Products](dashboard.md#hosted-products) list opens.
2. Click <span class="ui-generic-label">View details</span> on the card of your product.

<div class="image-with-caption">
  <img src="../img/service-detail-page.png" alt="The details page of a PostGIS product with the Monitoring button and the Connection detail link">
</div>

<br>

**Product Information** shows the status of the product, its address, its package, its name and the date it was created. Below that is one row for each application of the product. A PostGIS product has a row for the database and a row for pgAdmin. The applications show once the product has finished deploying and starting up.

## Get your password

Each application row shows the username next to <span class="ui-generic-label">Get password</span>.

1. Click <span class="ui-generic-label">Get password</span> in the row of the application you want to sign in to.
2. Wait for the message "Your credentials have been successfully copied to the clipboard."
3. Paste the password where you need it.

The password is copied without being shown on the page. If your browser does not allow GSH to copy it, the password shows in a message instead, so you can copy it yourself.

Each row has its own password. Use the **PostGIS** row to connect to the database, and the **pgAdmin** row to sign in to pgAdmin. To work in the browser, see [pgAdmin Basics](../products/postgis/manual/pgadmin.md) and [Navigating the pgAdmin Dashboard](../products/postgis/guide/dashboard.md).

!!! note
    Change your password inside the application for security.

## Find the PostGIS connection details

You need these values to connect to your database from a program on your computer, such as QGIS or `psql`. They are only available for PostGIS products.

1. Open the details of your PostGIS product.
2. Click <span class="ui-generic-label">Connection detail</span> in the **PostGIS** row.

<div class="image-with-caption">
  <img src="../img/service-connection-detail.png" alt="The Connection detail popup with host, port, database, username, SSL mode and connection string">
</div>

<br>

<table class="my-table-style">
  <thead>
    <tr>
      <th>Value</th>
      <th>What it is</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Host</td>
      <td>The address of your database server</td>
    </tr>
    <tr>
      <td>Port</td>
      <td>The port of the database server, 5432</td>
    </tr>
    <tr>
      <td>Database</td>
      <td>The name of your database</td>
    </tr>
    <tr>
      <td>Username</td>
      <td>The database user you sign in as</td>
    </tr>
    <tr>
      <td>SSL mode</td>
      <td><code>require</code>, which means the connection is encrypted</td>
    </tr>
    <tr>
      <td>Connection string</td>
      <td>All of the above in one line, for programs that accept a PostgreSQL address</td>
    </tr>
  </tbody>
</table>

To copy a value, click the copy icon next to it.

The popup does not show the password, and the connection string does not contain it. Use <span class="ui-generic-label">Get password</span> in the **PostGIS** row. For example, to connect with `psql`, paste the connection string in quotes after the command and enter the password when asked:

```bash
psql "<your connection string>"
```

## Connect from QGIS

1. In the QGIS <span class="ui-page-label">Browser</span> panel, right-click **PostgreSQL** and choose **New Connection**.
2. Type a **Name** for the connection.
3. Copy **Host**, **Port** and **Database** from the <span class="ui-generic-label">Connection detail</span> popup.
4. Set **SSL mode** to **require**.
5. Under authentication, open the **Basic** tab. Enter the **Username** from the popup, and the password from <span class="ui-generic-label">Get password</span>.
6. Click **Test Connection**, then **OK**.

To load layers from the database, follow [Connecting QGIS](../products/postgis/manual/qgis.md). Where the example values on that page differ from your popup, use the values in your popup.

## Check how your product is doing

1. Open the details of your product.
2. Click <span class="ui-generic-label">Monitoring</span>. The button shows when the product is **Online** or **Offline**.
3. Choose how far back the charts go: **1h**, **6h**, **24h** or **7d**. The page starts on **24h**.

The page refreshes every minute. Click the back arrow to return to the details of the product.

<div class="image-with-caption">
  <img src="../img/service-monitoring-summary.png" alt="The CPU, Memory and Storage summary cards on the Monitoring page">
</div>

<br>

The three cards at the top show what the whole product uses now:

<table class="my-table-style">
  <thead>
    <tr>
      <th>Card</th>
      <th>What it compares</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>CPU</td>
      <td>CPU in use, in cores, against the CPU limit of the product</td>
    </tr>
    <tr>
      <td>Memory</td>
      <td>Memory in use against the memory limit of the product</td>
    </tr>
    <tr>
      <td>Storage</td>
      <td>Storage in use across all volumes against the quota of your package</td>
    </tr>
  </tbody>
</table>

Each card shows the amount used, the limit, a percentage bar and a small chart of the chosen period. The colour tells you how close you are to the limit:

- **green**: below 70%;
- **orange**: 70% or more;
- **red**: 90% or more.

A volume is a separate disk of your product, and each one can fill up on its own. The **Storage** card names the fullest volume, and takes the colour of that volume when it is fuller than the total.

Sizes use binary units: 1 GiB is 1024 MiB.

## Check how much storage is used

On the <span class="ui-page-label">Monitoring</span> page, the storage panels are below the cards.

<div class="image-with-caption">
  <img src="../img/service-monitoring-storage.png" alt="The Storage Usage chart and the Storage by Source table with the Postgres row open">
</div>

<br>

**Storage Usage** shows how storage grew over the chosen period. The table next to the chart lists the latest size, the quota and the percentage used of each source. Click a row of that table to show only its line, and click it again to show all lines.

**Storage by Source** splits your storage by what it holds:

<table class="my-table-style">
  <thead>
    <tr>
      <th>Source</th>
      <th>What it holds</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Postgres</td>
      <td>Database volumes</td>
    </tr>
    <tr>
      <td>Media</td>
      <td>Application data and uploaded files</td>
    </tr>
    <tr>
      <td>Buckets</td>
      <td>S3 buckets (MinIO)</td>
    </tr>
  </tbody>
</table>

A source your product does not have shows "Not used by this instance".

Click a source to see its volumes. Under **Postgres**, the line starting with **Databases:** gives the size of each database, when that information is available. The volume uses more than the databases themselves, because it also holds the Postgres logs (WAL) and system files.

If a volume turns orange or red, remove data you no longer need, or [log a support ticket](support_center.md) to ask about more storage.

## Read the CPU, memory and network panels

The rest of the page breaks usage down by workload. A workload is one of the programs that make up your product, such as the database or pgAdmin.

<div class="image-with-caption">
  <img src="../img/service-monitoring-cpu.png" alt="The CPU Usage chart, the CPU Quota table and the CPU Throttling chart">
</div>

<br>

<table class="my-table-style">
  <thead>
    <tr>
      <th>Panel</th>
      <th>How to read it</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>CPU Usage</td>
      <td>CPU cores each workload used over the period. Short peaks are normal.</td>
    </tr>
    <tr>
      <td>CPU Quota</td>
      <td>Current CPU use of each workload against its requests and limits.</td>
    </tr>
    <tr>
      <td>CPU Throttling</td>
      <td>How often a workload was slowed down because it reached its CPU limit. A value that stays high means the workload needs more CPU than it may use.</td>
    </tr>
    <tr>
      <td>Memory Usage</td>
      <td>Memory each workload used over the period. A line that keeps rising towards the limit is worth watching.</td>
    </tr>
    <tr>
      <td>Memory Quota</td>
      <td>Current memory use of each workload against its requests and limits. A workload that reaches its memory limit can be restarted.</td>
    </tr>
    <tr>
      <td>Current Network Usage</td>
      <td>Data each workload receives and sends now, in bits per second (b/s), and packets per second (p/s).</td>
    </tr>
  </tbody>
</table>

The **requests** of a workload are the CPU or memory set aside for it. The **limits** are the most it may use. Using more than the requests is allowed, so **CPU Requests %** or **Memory Requests %** above 100% is not a problem by itself. Watch the **Limits %** columns.

If your product stays close to its limits or is often throttled, [log a support ticket](support_center.md).
