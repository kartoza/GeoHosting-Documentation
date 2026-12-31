---
title: Application Names in Organisations
draft: true
---

# Application Names in Organisations

When you order a hosted product on GeoSpatialHosting (GSH), you give it an **application name**. The name becomes part of the product's web address.

With Activity v2, the new way GSH creates instances, a name only has to be unique inside your organisation, and the address includes your organisation. This applies to PostGIS, GeoNode, GeoServer, G3W Suite and GeoSight.

## What changes

| | Before | With Activity v2 |
| --- | --- | --- |
| Name must be unique | across all of GSH | inside your organisation |
| Web address | `name.product-domain` | `name.organisation.product-domain` |

For example, `city-map` ordered for Riverside Planning gets an address like `city-map.riverside.sites.geospatialhosting.com`. Another organisation can also have a `city-map`.

The organisation part of the address is a short form of the organisation's name, such as `hillside-surveys` for Hillside Surveys. It is set when the organisation is created and does not change if you rename the organisation.

Instances you already have keep their address.

!!! note
    A PostGIS database host name also starts with `db.`, such as `db.city-map.riverside.sites.geospatialhosting.com`. Copy the connection details of your instance rather than typing the address.

## Choose a name at checkout

1. Order a product and go to the checkout configuration page.
2. Under **Purchase Details**, select your organisation first. If you have none, click **Create**.
3. Under **Application Name**, type a name. The full address is shown next to the box.
4. Wait for the green check mark, then complete the other fields and click **Next**.

![The checkout step with Riverside Planning selected and the address field-map.riverside.sites.geospatialhosting.com](img/application-name-available.png)

If you select another organisation after typing the name, edit the name so that it is checked again.

### Name rules

- Start with a lowercase letter.
- Use only lowercase letters, numbers and dashes, and do not end with a dash.
- Use 50 characters or fewer.
- Offensive words are not allowed.

## "Application name is already taken"

![The name city-map refused for Riverside Planning](img/application-name-taken.png)

This message means one of these:

- the organisation you selected already has an instance with this name;
- an instance with this name is being set up right now, in any organisation.

Choose another name, or select the organisation you meant to order for. A name that is taken in one organisation can be free in another:

![The same name, city-map, accepted for Hillside Surveys](img/application-name-other-organisation.png)

After an instance is deleted, its name can be used again.
