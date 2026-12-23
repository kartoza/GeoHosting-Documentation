---
title: ERP Integration
summary: How GeoHosting reads data from ERPNext and writes data back
author: Zulfikar Akbar Muzakki
date: 2026-12-23
some_url: https://github.com/kartoza/GeoHosting-Documentation.git
copyright: Copyright 2026, Kartoza
contact:
license: This program is free software; you can redistribute it and/or modify it under the terms of the GNU Affero General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.
---

# ERP Integration

GeoHosting uses ERPNext for its product catalogue, customers, orders, invoices and support tickets. All paths on this page are relative to `django_project/` in the GeoHosting repository.

This page describes what the GeoHosting code does. Custom fields, naming rules, print formats, mandatory fields and permissions are configured in ERPNext and are not visible in this code.

## Overview

GeoHosting always starts the call. It reads items, prices, companies, issues and PDFs from the ERPNext REST API, and writes customers, orders, invoices and issues to it. The GeoHosting code has no endpoint for ERPNext to push changes to, so a change made in ERPNext shows up only after GeoHosting pulls it.

```mermaid
flowchart TB
    Triggers["Web requests, admin actions, Celery tasks"]
    Client["geohosting/utils/erpnext.py"]
    ERP["ERPNext REST API"]
    DB[("Django database")]
    Log[("ErpRequestLog")]

    Triggers --> Client
    Triggers <--> DB
    Client <-->|"GET, POST, PUT"| ERP
    Client -->|"some calls only"| Log
```

## Configuration and authentication

### Settings

`core/settings/project.py` reads three environment variables.

| Setting | Meaning |
|---|---|
| `ERPNEXT_BASE_URL` | Base URL of the ERPNext site, without a trailing slash, for example `https://erp.example.com` |
| `ERPNEXT_API_KEY` | API key of the ERPNext user GeoHosting acts as |
| `ERPNEXT_API_SECRET` | API secret of that user |

Every request sends this header, built by `headers()` in `geohosting/utils/erpnext.py`:

```text
Authorization: token <ERPNEXT_API_KEY>:<ERPNEXT_API_SECRET>
```

Two records in the Django admin also affect what is sent:

| Where | Field | Used for |
|---|---|---|
| Preferences (`core/models/preferences.py`) | `erpnext_project_code` | Project on support tickets, and the filter when tickets are pulled |
| Erp companies | `payment_method` | Picks the company of an order by how it is paid |

### Test the connection

- Open **Preferences** in the Django admin and read **Erp next test**.
- Or request `GET /api/health/erp/`. It returns status 200 with `{"status": "OK"}`, or status 503 with the reason.

Both use `Preferences.erp_next_test`, which checks that the three settings are set and then calls `test_connection()`, a `GET /api/resource/Item?limit=1`. Checkout (`PaymentAPI.check` in `geohosting/api/payment.py`) runs the same test and refuses to continue unless it returns `OK`.

## The HTTP client

All calls go through `geohosting/utils/erpnext.py`. In the table, `{base}` is `ERPNEXT_BASE_URL`.

| Function | Method and URL | On success | Logged in `ErpRequestLog` |
|---|---|---|---|
| `test_connection` | `GET {base}/api/resource/Item?limit=1` | the `requests` response | No |
| `fetch_erpnext_data` | `GET {base}/api/resource/{doctype}`, paged | list of records | No |
| `fetch_erpnext_detail_data` | `GET {base}/api/resource/{doctype}` | the `data` value of the response, or the whole body | No |
| `get_erpnext_data` | `GET {base}/api/resource/{doctype}/{id}` | `{"status": "success", "data": ...}` | Yes |
| `post_to_erpnext` | `POST {base}/api/resource/{doctype}`, or `{base}/{url_input}` | `{"status": "success", "id": ..., "response_data": ...}` | Yes |
| `put_to_erpnext` | `PUT {base}/api/resource/{doctype}/{id}` | `{"status": "success", "data": ...}` | Yes |
| `upload_attachment_to_erp` | `POST {base}/api/method/upload_file`, multipart | `{"status": "success", "id": ...}` | Yes |
| `add_erp_next_comment` | `POST {base}/api/method/frappe.desk.form.utils.add_comment` | `{"status": "success", "data": ...}` | No |
| `download_erp_file` | `GET {base}{path}` | path of the saved file in Django storage | No |

### What failure looks like

The functions do not agree on how to report a failure. Check this before you use a return value.

| Function | `ERPNEXT_BASE_URL` empty | HTTP error | Network error or timeout |
|---|---|---|---|
| `fetch_erpnext_data`, `fetch_erpnext_detail_data` | dict with `"status": "error"` | **a string** starting with `Error:` | **a string** starting with `Exception occurred:` |
| `post_to_erpnext`, `upload_attachment_to_erp` | dict with `"status": "error"` | `"status": "conflict"` for 409, otherwise `"error"` | exception raised |
| `get_erpnext_data`, `put_to_erpnext` | dict with `"status": "error"` | dict with `"status": "error"` | exception raised |
| `add_erp_next_comment` | dict with `"status": "error"` | dict with `"status": "error"` | exception raised |
| `download_erp_file` | not checked | `None` | exception raised |
| `test_connection` | not checked | the response | exception raised |

- No call sets a timeout. A hanging ERPNext holds the web request or the worker.
- No call is retried by the client.
- A response that is not JSON raises an exception in the POST, PUT and `get_erpnext_data` calls.
- URLs are built with f-strings. Record names are not URL-encoded by GeoHosting.

### Paging

`fetch_erpnext_data` requests 20 records at a time with `limit_start` and `limit_page_length`, until a page has fewer than 20. If any page fails, it returns the error string and drops the records already read. It has a `max_try` counter that is reset after each good page, so it never stops the loop.

`fetch_erpnext_detail_data` sends no paging parameters. When you use it for a list (it is used for `Item Price`), you get only the page size ERPNext applies by default.

### What `ErpRequestLog` holds

The model is in `geohosting_event/models/erp.py` and is listed in the Django admin. Each row has `url`, `method`, `data` (the request body), `request_at` (labelled **Order Date** in the admin), `response_code` and `response_text`.

- The row is created before the request is sent.
- `response_text` is filled only for HTTP errors. Successful responses are not stored.
- A row with an empty `response_code` means the request raised before a status was recorded, for example a connection error.
- A response with a good status that cannot be parsed as JSON also leaves `response_code` empty.
- Pulls, comments, downloads and the connection test never appear here.

## ErpModel

`geohosting/models/erp_model.py` holds the abstract base class for models that map to a doctype. It adds two fields:

- `erpnext_code`: the ERPNext record name. Empty means the record has not been created from this row.
- `created_at`: copied from the ERPNext `creation` field. `Ticket` redefines it as the local creation time.

### Attributes a subclass sets

| Attribute | Purpose |
|---|---|
| `doc_type` | ERPNext doctype. A class attribute or a property |
| `id_field_in_erpnext` | Default `id`. Used for two things, see below |
| `erp_payload_for_create` | Body of the `POST` |
| `erp_payload_for_edit` | Body of the `PUT` |

The base properties do `raise NotImplemented`. `NotImplemented` is not an exception class, so a missing override fails with a `TypeError`.

`id_field_in_erpnext` is both the key read from the result of `post_to_erpnext` (which has `id`) and the key read from each pulled record (which has `name`). Models that are pulled set it to `name`. Calling the base `post_to_erpnext` on such a model to create a record raises `KeyError` after ERPNext has accepted it.

### post_to_erpnext

`ErpModel.post_to_erpnext` decides by `erpnext_code`:

- Empty: `POST` the create payload. On success it stores the returned id and calls `self.save()`.
- Set: `PUT` the edit payload to that record.

It returns the client result. Then, if `created_at` is empty, `sync_creation` reads the record back and saves the `creation` value. Any error in `sync_creation` is ignored.

`SalesOrder` and `SalesOrderOnDemand` push from their own `save()`. The `self.save()` calls above therefore push again. A first save of one of these sends a `POST`, a `PUT`, a `GET` (for `creation`) and another `PUT`. Expect these extra rows in `ErpRequestLog`.

### sync_data

`ErpModel.sync_data` pulls every record of `doc_type`, then runs `update_or_create` by `erpnext_code`. It copies each ERPNext key that has the same name as an editable model field. It never deletes local rows.

The whole method is inside `try` with `except Exception: pass`. A failed pull, a wrong `id_field_in_erpnext` or one bad record ends the sync with no log message.

## Pulling data

### What triggers a pull

| Data | Trigger |
|---|---|
| Support tickets (`Issue`) | Celery beat task `sync_all_erp_data`, every minute (`core/celery.py`) |
| Products and packages | **Fetch products** button on the product admin list, `GET /api/fetch-products/`, or `manage.py load_data` |
| Product images | When a product is first created, or the **Sync media** admin action |
| Companies, payment term templates, countries, tickets | **Fetch from ERPNext** button on their admin lists, which calls `GET /api/sync-erp-data/?class-name=<Model>`. `load_data` also pulls companies and countries |
| Organisation contacts | **Sync contacts from ERPNext** admin action |
| `MachineTier`, `GIBMonthPackage` | **Sync from ERP** admin buttons |

Products are **not** on the beat schedule in `core/celery.py`. The scheduler reads from the database, so a periodic task can be added in the admin, but the code does not add one for products.

Both endpoints need a staff user. They queue a Celery task (`fetch_products_from_erpnext_task` or `sync_erp_data`) and return at once, so a success message only means the task was queued. `sync_erp_data` only finds models of the `geohosting` app.

### Order on a new installation

`Command.handle` in `geohosting/management/commands/load_data.py` runs:

1. `ErpCompany.sync_data()`, then sets `payment_method` to Paystack for companies whose code contains `(Pty) Ltd`.
2. `fetch_products_from_erpnext()`.
3. `sync_media()` on every product.
4. Fills vault and credential fields for GeoServer, GeoNode and G3W products, sets the cluster vault URL, and fills package group configuration.
5. Disables packages whose price list does not contain `geohosting`.
6. `Country.sync_data()`.

The command does more than pull from ERPNext. It overwrites the fields in steps 1, 4 and 5 on every run.

### Companies, taxes and cost centres

`ErpCompany.sync_data` copies matching keys of the `Company` doctype. Saving a company fires `erp_company_post_save` in `geohosting/models/erp_company.py`, which pulls two more doctypes filtered by that company:

| Doctype | Model | Fields set on first import |
|---|---|---|
| `Sales Taxes and Charges Template` | `TaxesAndCharges` | `erpnext_code` from `name`, `tax_category` |
| `Cost Center` | `CostCenter` | `erpnext_code` from `name` |

Both use `get_or_create`, so later changes in ERPNext do not update existing rows. New rows have `is_active` off.

After a first import, check these in the admin:

- `payment_method` on each company. The default is Stripe. `SalesOrder.erp_company` uses `.get(payment_method=...)`, so two companies with the same method raise `MultipleObjectsReturned`, and no company gives an order without `company`.
- Which tax and cost centre are active, and the **ERP company taxes** rows (`ErpCompanyTax`) that map a user tax type to a tax template.
- Which payment term template is active. A new template named `Website Sales` is activated automatically.

If the tax or cost centre pull fails, the signal tries to loop over an error string and raises. `sync_data` swallows it, so the remaining companies are skipped.

### Products and packages

`fetch_products_from_erpnext` in `geohosting/views/products.py` does all of this. If there are no clusters it first generates default regions and a cluster.

#### 1. List the items

It lists `Item` records of two item groups:

| `item_group` | Can create packages |
|---|---|
| `GeoHosting` | Yes |
| `QGIS Cloud Desktop` | No. Its prices go to `MachineTier` |

The groups are hard coded. There is no error check on the result. If the pull returns an error, the task fails with an `AttributeError` on a string.

#### 2. Decide what each item is

| Item | Condition |
|---|---|
| Package candidate | Group `GeoHosting` and `item_code` ends with `DO` |
| Product | `description` parses to a non-empty `short_description` |

The two checks are independent. A package also needs its `variant_of` to be the `name` of an item that passed the product check in the same run, otherwise it is skipped. A variant with its own `short_description` also becomes a product.

#### 3. Parse the description

`parse_description` reads pairs of this exact HTML shape from the item `description`:

```html
<p><strong>Short description</strong></p><p>Text of the value.</p>
```

- The title becomes the key: lower case, spaces replaced by `_`.
- The next paragraph is the value. HTML entities are decoded, inner tags are kept.
- `</p><p>` must be adjacent. An attribute on the second `<p>`, or a line break between them, means no match.
- A colon in the title stays in the key, so `Short description:` does not count as `short_description`.

An item without a match is silently not a product.

#### 4. Read the host specifications

For each product it fetches `Item/{item_code}` and looks through `attributes` for names containing `host specifications`. For each, it fetches `Item Attribute/{attribute}` and builds a map from `abbr` (lower case) to `attribute_value` over `item_attribute_values`.

#### 5. Write the product

The product is matched by `upstream_id`.

| ERPNext `Item` | Django field | Note |
|---|---|---|
| `name` | `Product.upstream_id` | match key |
| `item_name` | `Product.name` | overwritten on every fetch |
| `short_description` in `description` | `Product.description` | overwritten on every fetch |
| `available_in_geohosting` equals 1 | `Product.available` | custom field, overwritten on every fetch |
| every pair in `description` | `ProductMetadata` (`key`, `value`) | keys removed in ERPNext stay in Django |

`Product.name` matters. `Product.save` calls `apply_credential_metadata` and `generate_data`, which look up the lower-cased name in the JSON files under `geohosting_controller/default_data/` to set credentials, activity types, cluster, checkout option fields and add-ons. Renaming an item in ERPNext can stop these from matching.

Fields such as `order`, `is_add_on` and `vault_path` are not read from ERPNext.

#### 6. Write the packages

For each package candidate it fetches `Item/{name}`, finds the product through `variant_of`, then:

- Builds `feature_list`. If an attribute abbreviation from step 4 appears anywhere in the item name, the value is split on `;` into `{"spec": [...]}`. The last match wins.
- Creates or updates a `PackageGroup` named after the item.
- Fetches `Item Price` records filtered by `item_code`.
- Writes one `Package` per price, matched by product and price name.

| ERPNext `Item Price` | `Package` field |
|---|---|
| `name` | `erpnext_code` |
| `item_code` | `erpnext_item_code` |
| `item_name` | `name` |
| `price_list_rate` (default 0) | `price` |
| `currency` (default `USD`) | `currency` |
| `price_list` | `price_list` |

Things to know:

- `Package.erpnext_code` is the **Item Price** name, not the item code.
- All price lists are imported. Only `load_data` disables those outside the GeoHosting price lists.
- `periodicity` (default `monthly`), `enabled` and `order` are not read from ERPNext.
- Packages and products removed in ERPNext are not removed in Django.
- A changed price does not clear `stripe_id`. `Package.get_stripe_price_id` keeps returning the Stripe price created for the old amount. Paystack plans are created per checkout from the current price.
- `PackageGroup.save` takes `package_code` and `conf_github_path` from `package-group.json` by group name. When the path changes, it reads the specification from the DevOps GitHub repository, not from ERPNext.

#### Example

This data is invented to show the mapping. It is not real catalogue data, and only the keys the code reads are shown.

```json
{
  "Item/EXM": {
    "name": "EXM",
    "item_code": "EXM",
    "item_name": "ExampleMap",
    "item_group": "GeoHosting",
    "available_in_geohosting": 1,
    "description": "<p><strong>Short description</strong></p><p>A hosted example map server.</p><p><strong>Overview header</strong></p><p>Publish maps</p>",
    "attributes": [{"attribute": "ExampleMap Host Specifications"}]
  },
  "Item Attribute/ExampleMap Host Specifications": {
    "item_attribute_values": [
      {"abbr": "SMALL", "attribute_value": "2 vCPU; 4 GB RAM; 20 GB disk"}
    ]
  },
  "Item/EXM-SMALL-DO": {
    "name": "EXM-SMALL-DO",
    "item_code": "EXM-SMALL-DO",
    "variant_of": "EXM",
    "item_group": "GeoHosting"
  },
  "Item Price?item_code=EXM-SMALL-DO": [
    {
      "name": "example-price-1",
      "item_code": "EXM-SMALL-DO",
      "item_name": "ExampleMap Small",
      "price_list": "GeoHosting - EUR",
      "price_list_rate": 10.0,
      "currency": "EUR"
    }
  ]
}
```

Result:

- `Product`: `upstream_id="EXM"`, `name="ExampleMap"`, `description="A hosted example map server."`, `available=True`
- `ProductMetadata`: `short_description` and `overview_header`
- `PackageGroup`: `name="EXM-SMALL-DO"`
- `Package`: `name="ExampleMap Small"`, `erpnext_code="example-price-1"`, `erpnext_item_code="EXM-SMALL-DO"`, `price=10.0`, `currency="EUR"`, `feature_list={"spec": ["2 vCPU", "4 GB RAM", "20 GB disk"]}`

#### Images

`Product.sync_media` in `geohosting/models/product.py` fetches `Item/{upstream_id}`:

- `image`: downloaded into `product_images/` and set as `Product.image`. If the download returns an HTTP error, `Product.image` is set to empty.
- A `ProductMedia` entry from the metadata keys `overview_header` (title) and `overview_description`.
- A second entry from `overview_continuation_header` and `overview_continuation`.

`save_product_image` in `geohosting/utils/media.py` tries two paths for each entry and uses the first that downloads:

1. `/assets/geohosting/images/Product_Images/{name}/main.png` (`secondary.png` for the second entry)
2. `/files/{upstream_id}-overview_header.png` (`-overview_continuation_header.png` for the second entry)

Without both metadata keys, or without a file, the entry is skipped silently. An item with no `description` makes `sync_media` fail.

A later product fetch does not refresh images. Use the **Sync media** action.

#### Change a product field

1. Add the field to the model and make a migration.
2. Read it in `fetch_products_from_erpnext`: add it to `defaults` for `Product` or `Package`. A new `Item` field is already in the response because the client asks for `fields=["*"]`.
3. Add it to the serializer if the frontend needs it.
4. Run **Fetch products** and check the row.

If the value only needs to be a text shown with the product, add a title and paragraph pair to the item description. It lands in `ProductMetadata` with no code change.

### QGIS Cloud Desktop prices

| Function | Reads | Writes |
|---|---|---|
| `MachineTier.sync_data_from_erp` (`qgis_cloud_desktop/models/machine_tier.py`) | `Item` in group `QGIS Cloud Desktop` that has `variant_of`, and its `Item Price` | one `MachineTier` per size and currency, `code` such as `qgis-small-eur` |
| `GIBMonthPackage.sync_data_from_erp` (`qgis_cloud_desktop/models/gib_month_package.py`) | `Item/QGIS-Cloud-Desktop-GIB-Month` and its `Item Price` | one `GIBMonthPackage` per currency |

Both keep only price lists whose name contains `geohosting`. For tiers, the item name must contain `small`, `medium` or `large`, and the attribute `QGIS Cloud Desktop Host Specification` must hold JSON with `vcpu`, `ram_gib` and `ephemeral_disk_gib`.

### Support tickets

`Ticket.sync_data` in `geohosting/models/support.py` pulls `Issue` records whose `project` equals `Preferences.erpnext_project_code`. For each one, `Ticket._sync_ticket`:

- Finds the owner. If `customer` is an organisation's `erpnext_code`, the organisation is set and the user is matched by `raised_by` email. Otherwise the user is matched by `UserProfile.erpnext_code`.
- Creates a missing ticket from `subject`, `description`, `raised_by` and `modified`.
- For an existing ticket, updates only `status`, `organisation` and `updated_at`.
- Maps the status: `Open` to `open`, `On Hold` and `Replied` to `pending`, `Closed` to `closed`, `Resolved` to `resolved`, anything else to `open`.

Errors are printed to the worker output and end the run.

The list of requested fields has no `creation`, but `_sync_ticket` parses `creation` for a new ticket. It raises after the row is created, so the tickets after it wait for the next run. Each run therefore imports at most one new ticket, and `created_at` holds the import time.

### Organisation contacts

`Organisation.sync_contact` lists `Contact` records with `company_name` equal to the organisation name. A contact becomes an `OrganisationOwner` only if it has exactly two links: the organisation's Customer and a known user's Customer. All errors are ignored, and the admin action reports success anyway.

## Pushing data

### Summary

| What | Doctype | Trigger | Payload | Returned id stored in |
|---|---|---|---|---|
| User | `Customer` | registration, profile or billing update, ticket creation, admin **Push to erpnext** | `UserProfile.erp_payload_for_create` | `UserProfile.erpnext_code` |
| Organisation | `Customer` | organisation create or update, admin push | `Organisation.erp_payload_for_create` | `Organisation.erpnext_code` |
| Billing address | `Address` | after its Customer is pushed | `BillingInformation.erp_payload_for_create` | billing information `erpnext_code` |
| Organisation owner | `Contact` | after the user or organisation Customer is pushed | `OrganisationOwner.erp_payload_for_create` | `OrganisationOwner.erpnext_code` |
| Order | `Sales Order` | every `SalesOrder.save()` | `SalesOrder.erp_payload_for_create` and `_for_edit` | `SalesOrder.erpnext_code` |
| Order comment | comment on `Sales Order` | `SalesOrder.add_comment` | `add_erp_next_comment` | not stored |
| Repeat schedule | `Auto Repeat` | next order edit, or admin push | `SalesOrderAutoRepeat.erp_payload_for_create` | `SalesOrderAutoRepeat.erpnext_code` |
| Invoice | `Sales Invoice` | a later save of a submitted order | built by ERPNext, then adjusted | `SalesOrderInvoice.erpnext_code` |
| On-demand order | `Sales Order` | billing schedule, admin, command | `SalesOrderOnDemand.erp_payload_for_create` | `SalesOrderOnDemand.erpnext_code` |
| On-demand invoice | `Sales Invoice` | after a successful charge | built by ERPNext, then adjusted | `SalesOrderOnDemand.invoice_id` |
| Ticket | `Issue` | ticket create or update in the API, admin push | `Ticket.erp_payload_for_create` | `Ticket.erpnext_code` |
| Attachment | file on `Issue` | attachment upload in the API | `Attachment.post_to_erpnext` | not stored |
| Server type | `Item`, `Item Price` | enabling or syncing a Hetzner server type | `HetznerServerType.sync_to_erp` | `HetznerServerType.erpnext_code` |

GeoHosting does not create a payment record (such as a `Payment Entry`) in ERPNext. Payment shows in ERPNext only through the status fields on the Sales Order and through the Sales Invoice.

### Users and organisations

`UserProfile.post_to_erpnext` pushes, in order, the Customer, the billing Address (`UserBillingInformation`) and a Contact for each organisation the user owns. `Organisation.post_to_erpnext` does the same for the organisation. Both include the owner rows.

Registration (`RegisterView` in `geohosting/views/auth.py`) queues `push_user_profile_to_erpnext`. Profile and billing updates (`geohosting/api/user.py`) push inside the request. Organisation create and update (`geohosting/api/organisation.py`) push only when `ERPNEXT_BASE_URL` is set, and a failure does not fail the request. A user created another way, for example in the admin, is not pushed automatically.

| Customer field | User | Organisation |
|---|---|---|
| `customer_name` | full name | `name` |
| `customer_type` (create only) | `Individual` | `Company` |
| `customer_group` | `GeoHosting` | `GeoHosting` |
| `territory`, `tax_category` (create only) | `All Territories`, `VAT` | same |
| `tax_id` | billing `tax_number` | billing `tax_number` |

The Address has `address_type` `Billing`, the billing fields, the email, and a link to the Customer. It is sent even when the address is empty. The Contact has two links: the organisation's Customer and the owner's Customer.

Behaviour to watch:

- Users whose username starts with `enduser-` are skipped.
- `UserProfile.post_to_erpnext` returns `None`. The admin action reads `result['status']`, so it shows **Look on the LogTracker** even when the push worked. Check `erpnext_code` instead.
- `OrganisationOwner.post_to_erpnext` pushes the user first when the user has no code, and the user push pushes the owner rows. If the user's Customer cannot be created and the user owns an organisation, the two call each other until Python raises `RecursionError`. `ErpRequestLog` then fills with repeated `Customer` requests.

### Sales orders

`SalesOrder.save` picks the tax (`assign_erp_company_tax`), saves, then pushes. The status of the order decides the ERPNext status fields:

| `order_status` | `billing_status` | `status` | `per_billed` | `docstatus` |
|---|---|---|---|---|
| Waiting Payment | Not Billed | To Bill | 0 | 0 |
| Waiting Configuration | Fully Billed | On Hold | 100 | 0 |
| Waiting Deployment | Fully Billed | To Deliver | 100 | 1 |
| Deployed | Fully Billed | Completed | 100 | 1 |

The create payload does not send `docstatus`. It sends `customer` (the organisation's code if there is one, else the user's), `date`, `selling_price_list`, `currency`, `company`, and one item with `item_code` from `Package.erpnext_item_code`, `name` from `Package.erpnext_code`, `qty` 1 and `uom` `Month`. When there is a tax template, `apply_taxes_to_payload` reads it with `get_erpnext_data` and copies its tax rows with `included_in_print_rate` and `included_in_paid_amount` set to 1. If that read fails, the next line raises `KeyError`.

The edit payload sends the status fields, `docstatus`, any discount and `auto_repeat`. It does not resend items, customer or company.

A change of `order_status` is pushed because it is saved. A failed push raises no error to the caller unless the network call itself raises.

### Sales invoices

When a saved order has `docstatus` 1 and no invoice row, a `SalesOrderInvoice` row is created. Nothing is sent yet. The next save of the order calls `SalesOrderInvoice.post_to_erpnext`:

1. `POST` to `erpnext.selling.doctype.sales_order.sales_order.make_sales_invoice` with `source_name`. ERPNext returns a draft in `message`.
2. Add the company's active cost centre and, if a payment term template is active, its terms with `due_date` set to today.
3. `POST` the draft as a `Sales Invoice`.
4. Store the code and send the purchase email.

The code sends no `docstatus` for the invoice. If step 1 or 3 fails, the next save of the order tries again. Nothing schedules that save.

PDFs are downloaded on first use from `frappe.utils.print_format.download_pdf` by `SalesOrder.invoice_url` or `SalesOrderInvoice.invoice_url`, then cached on the row.

### Purchase flow

```mermaid
sequenceDiagram
    participant U as Customer browser
    participant G as GeoHosting
    participant P as Payment gateway
    participant E as ERPNext

    Note over G,E: Earlier, at registration, Customer and Address are pushed
    U->>G: Checkout
    G->>E: Connection test on Item
    G->>E: POST Sales Order, docstatus not sent
    E-->>G: Sales Order name
    G->>E: PUT and GET from nested saves
    G->>P: Start payment
    G->>E: PUT Sales Order with the current status
    G-->>U: Payment key
    U->>P: Pay
    U->>G: Open the order
    G->>P: Verify payment
    G->>E: PUT Sales Order, Waiting Configuration
    Note over G: auto_deploy runs when app_name is set
    G->>E: PUT Sales Order, Waiting Deployment, docstatus 1
    Note over G: SalesOrderInvoice row created
    G->>E: POST make_sales_invoice on a later save
    E-->>G: Draft invoice
    G->>E: POST Sales Invoice
    E-->>G: Invoice name
    G->>E: GET Sales Invoice for the purchase email
```

The diagram leaves out some requests. Most saves of the order send another `PUT`.

Payment is checked by `SalesOrder.update_payment_status`, which runs when an order is read through the API (`SalesOrderSetView.get_object` and the sales order serializer) or from the admin action.

For subscription renewals, `save_to_subscription` in `geohosting/utils/subscription.py` copies the last order into a new one, which is pushed as a new Sales Order. The copy keeps `order_status` and `created_at` of the old order, so `creation` is not read for it. It also creates or updates the `SalesOrderAutoRepeat` row.

### On-demand billing

`geohosting/services/on_demand_billing.py` bills each paying user for a time window: the usage of the organisations they are first owner of, and their deleted Server on Demand servers. The row is `SalesOrderOnDemand`.

| Step | Schedule in `core/celery.py` | What happens in ERPNext |
|---|---|---|
| `push_on_demand_billing_task` | 1st of the month, 02:00 | `POST Sales Order` draft |
| `reconcile_on_demand_billing_task` | daily, 03:00 | reads the order and compares `grand_total` with the local total |
| `retry_on_demand_payment_task` | daily, 04:00 | nothing until a charge succeeds |

| `status` | `status` sent to ERPNext | `docstatus` |
|---|---|---|
| Waiting Reconciliate | To Bill | 0 |
| Waiting Payment | On Hold | 0 |
| Waiting Configuration | To Deliver | 1 |
| Paid | Completed | 1 |

1. `push_on_demand_invoice` creates the row. Its `save()` pushes the Sales Order. The lines come from `_line_items_from_summary` (`qgis_cloud_desktop/services/erp_billing.py`) and `line_items` (`geohosting_controller/billing.py`). The customer is the user's `erpnext_code`. This step does not push the user first.
2. `reconcile` moves the row to Waiting Payment if the difference is at most `DRIFT_THRESHOLD` (0.01). Otherwise the row is held with `error` set.
3. `attempt_auto_payment` charges the saved card and records a `SalesOrderOnDemandPayment`.
4. On success the order is submitted, `publish_invoice` calls `make_sales_invoice` and creates the `Sales Invoice`, and the row becomes Paid.

Behaviour to watch:

- A user with a row that is not Paid gets no new window until it is resolved, or forced.
- The push runs inside a database transaction. If a later request raises, the local row is rolled back and the Sales Order already created in ERPNext stays.
- Failures of ERPNext calls that return a result are written to `SalesOrderOnDemand.error`.

### Support tickets and attachments

`TicketSetView.perform_create` (`geohosting/api/support.py`) refuses new tickets when `erpnext_project_code` is empty, and pushes the user first if needed. `TicketSerializer.save` then calls `post_to_erpnext`.

- Create sends `raised_by`, `owner`, `subject`, `description`, `status` `Open`, `issue_type`, `project` and `customer`.
- Edit sends only `subject` and `description`. Status changes go from ERPNext to GeoHosting.
- The serializer ignores the result. A ticket whose push returned an error stays in Django without `erpnext_code` and nothing retries it. Use the admin **Push to erpnext** action.

`AttachmentSerializer.save` uploads the file with `upload_attachment_to_erp` and ignores the result. If the ticket has no `erpnext_code`, the upload is sent with an empty `docname`. The admin push of a ticket does not upload its attachments again.

### Server types

`HetznerServerType.sync_to_erp` (`geohosting_controller/models/hetzner_server_type.py`) creates the `Item` in group `Hetzner Server` if it is missing, then creates or updates its `Item Price`. It raises `ErpSyncError`, which the admin shows as a message. It runs when an enabled server type is saved in the admin, from **Sync to ERPNext**, and after **Sync from Hetzner**.

## Reference

| Django model | ERPNext doctype | Direction | File |
|---|---|---|---|
| `Product`, `ProductMetadata`, `ProductMedia` | `Item`, `Item Attribute` | pull | `geohosting/views/products.py`, `geohosting/models/product.py` |
| `Package`, `PackageGroup` | `Item`, `Item Price` | pull | `geohosting/views/products.py`, `geohosting/models/package.py` |
| `ErpCompany` | `Company` | pull | `geohosting/models/erp_company.py` |
| `TaxesAndCharges` | `Sales Taxes and Charges Template` | pull | `geohosting/models/erp_company.py` |
| `CostCenter` | `Cost Center` | pull | `geohosting/models/erp_company.py` |
| `ErpPaymentTermTemplate` | `Payment Terms Template` | pull | `geohosting/models/erp_model.py` |
| `Country` | `Country` | pull | `geohosting/models/country.py` |
| `MachineTier` | `Item`, `Item Price` | pull | `qgis_cloud_desktop/models/machine_tier.py` |
| `GIBMonthPackage` | `Item`, `Item Price` | pull | `qgis_cloud_desktop/models/gib_month_package.py` |
| `UserProfile` | `Customer` | push | `geohosting/models/user_profile.py` |
| `Organisation` | `Customer` | push | `geohosting/models/organisation.py` |
| `UserBillingInformation`, `OrganisationBillingInformation` | `Address` | push | `geohosting/models/billing_information.py` |
| `OrganisationOwner` | `Contact` | both | `tenant_management/models/organisation_owner.py` |
| `SalesOrder` | `Sales Order` | push | `geohosting/models/sales_order.py` |
| `SalesOrderAutoRepeat` | `Auto Repeat` | push | `geohosting/models/sales_order.py` |
| `SalesOrderInvoice` | `Sales Invoice` | push, PDF pull | `geohosting/models/sales_order.py` |
| `SalesOrderOnDemand` | `Sales Order`, `Sales Invoice` | push, total and PDF pull | `geohosting/models/sales_order_on_demand.py` |
| `Ticket` | `Issue` | both | `geohosting/models/support.py` |
| `Attachment` | file on `Issue` | push | `geohosting/models/support.py` |
| `HetznerServerType` | `Item`, `Item Price` | push | `geohosting_controller/models/hetzner_server_type.py` |

`Schema` (`geohosting/models/schema.py`) inherits `ErpModel` but no code syncs it with ERPNext.

## Troubleshooting

### Where to look

| Place | What it shows |
|---|---|
| Django admin, `ErpRequestLog` | POST, PUT, upload and `get_erpnext_data` requests, with the body and the error text |
| Celery worker output | pull URLs and status codes, ticket sync errors, product fetch tracebacks |
| `LogTracker` (admin, and the logs on a sales order) | checkout, deployment and email errors |
| `SalesOrderOnDemand.error` | why an on-demand row is stuck |
| Django application log | `erp.*` messages from on-demand billing |

To find why a record did not reach ERPNext: check `erpnext_code` on the row, then search `ErpRequestLog` for the doctype in `url` around that time, then open the row and read `response_text`.

To debug a pull, which is not logged, call the client from `manage.py shell` and look at the type of the result. A string is an error.

```python
from geohosting.utils.erpnext import fetch_erpnext_data
result = fetch_erpnext_data('Item', {'item_group': 'GeoHosting'})
print(type(result), result[:500])
```

### Management commands

| Command | Options | Use |
|---|---|---|
| `load_data` | none | pull companies, products, images and countries, and apply local defaults |
| `erp_push_invoice` | `user_pk` or `--all`, `--until <ISO datetime>`, `--force` | push an on-demand billing window |
| `erp_reconcile_invoices` | `--pk <id>`, `--force`, `--retry-payment` | reconcile waiting rows, or retry failed charges |

`--force` on `erp_push_invoice` opens a new window although the previous one is unresolved. `--force` on `erp_reconcile_invoices` accepts a difference above the threshold, which leads to a charge.

The admin action **Next step** on on-demand orders advances one row by hand.

### Common failures

| Symptom | Likely cause |
|---|---|
| Checkout says the payment system is unavailable | `erp_next_test` is not `OK` |
| Checkout says the profile is not recognised | the user has no `erpnext_code`, push the user |
| An item is missing after a product fetch | wrong item group, or `description` does not match the parsed HTML shape |
| A product has no packages | `item_code` does not end with `DO`, `variant_of` is not a parsed product, or there is no `Item Price` |
| A pull button reports success but nothing changes | the task only got queued, or `sync_data` swallowed an error |
| Order has no `company` or no tax | no company for the payment method, or no active tax template |
| `MultipleObjectsReturned` on an order | two companies with the same `payment_method` |
| Invoice missing on a paid order | the order was not saved again after it got `docstatus` 1, or the invoice `POST` failed |
| Support is reported as down | `erpnext_project_code` is empty |
| New tickets arrive one per minute | see [Support tickets](#support-tickets) |
| Many repeated `Customer` requests | see [Users and organisations](#users-and-organisations) |
| A request hangs | no timeout on ERPNext calls |

## Add a synced doctype

1. Make a model that inherits `ErpModel`. Set `doc_type`.
2. Decide the direction. For pull only, set `id_field_in_erpnext = 'name'`. For push, keep `id`. For both, keep `id` and write your own `sync_data`, as `Ticket` does.
3. Add the migration.
4. For pull: give model fields the same names as the ERPNext fields, or map them in your own `sync_data`. Check that the result of `fetch_erpnext_data` is a list, and log errors.
5. For push: write `erp_payload_for_create` and `erp_payload_for_edit`. Call `post_to_erpnext` from the place that changes the data. Nothing calls it for you.
6. If you override `post_to_erpnext`, return the result dict. The `push_to_erp` admin action reads `result['status']`.
7. If you push from `save()`, remember that `ErpModel.post_to_erpnext` calls `save()` again.
8. For admin buttons: add the `push_to_erp` action, and for pulls set `change_list_template = 'admin/erp_change_list.html'` with `class_name` in the context, as `CountryAdmin` does. The pull endpoint only finds `geohosting` models.
9. For a scheduled pull, add the class name to the list in `sync_all_erp_data` (`geohosting/tasks/erp.py`).
10. In tests, mock the client where it is imported, for example `geohosting.models.erp_model.post_to_erpnext`.
11. Confirm in ERPNext that the API user may read or write the doctype.
12. Add the model to the [reference table](#reference).
