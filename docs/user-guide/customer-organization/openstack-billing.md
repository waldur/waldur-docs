---
requires:
  - offering_type:OpenStack.Tenant
---

# How VPCs and virtual machines are billed

You pay for the VPC. Virtual machines and volumes have no price of their own: their order form says
**Charged as part of** the VPC, and everything they use is on the VPC's line of the invoice.

## What you pay for

| | Limit-based plan | Usage-based plan |
|---|---|---|
| Cores, RAM, storage | The limits you ordered, every billing period, used or not | What your machines and volumes use, by the hour |
| GPUs, if the provider charges for them | By the hour | By the hour |

Creating a machine inside a limit-based VPC does not change the fee for cores, RAM and storage. A
machine with a GPU adds GPU hours on top.

The order form shows both parts. Here the VPC costs €308.00 a month, and each GPU adds €2.50 for
every hour a machine holds it:

![Order form of a VPC with a monthly fee and an hourly GPU price](../img/openstack-gpu-order-form.png)

## GPUs

A machine has GPUs when you create it with a GPU flavor. If your VPC has such flavors, the virtual
machine form has a **GPU** column with the number and model of GPUs in each flavor. Without the
column, none of the flavors listed has a GPU that Waldur knows of.

If the provider charges for the GPUs, selecting a flavor also shows what they add to the VPC's bill
per hour:

![GPU flavors and the hourly GPU price on the virtual machine form](../img/openstack-gpu-vm-form.png)

If a GPU flavor shows no hourly price, the provider does not charge for that GPU, or prices are hidden
from you.

GPU hours are the number of GPUs multiplied by the hours your machines hold them. One machine with
two GPUs uses 48 GPU hours in a day, busy or idle.

| Your machine is | GPUs are charged |
|---|---|
| Running or paused | Yes |
| **Stopped or suspended** | **Yes**, because the GPUs stay reserved for it |
| Shelved | Until OpenStack offloads it, which can be some time after shelving |
| Deleted | No |

!!! warning
    Stopping a machine does not stop the GPU charge. Delete the machine when you no longer need the
    GPU, and keep its volume if you want to keep the data.

## Checking what you have used

Open the VPC and select **Usage**, then the GPU. The bar is the number of GPU hours so far this month:

![GPU hours of a VPC on the Usage tab](../img/openstack-gpu-usage.png)

The figure at the top of the VPC page is something else: the number of GPUs your machines hold right
now, for example **1 GPU in use**.

## Reading the invoice

Expand the VPC on the invoice to see its lines. The monthly lines are limit × price, and the GPU line
is hours × price:

![Invoice lines of a VPC with GPUs](../img/openstack-gpu-invoice.png)

- The GPU line is the total of all machines in the VPC. Select **Show virtual machines** to see the
  hours and cost of each one, including machines deleted during the month. GPU hours billed before
  your Waldur was upgraded to a version with this list are not split.
- The invoice of the current month grows until the month ends.
- A monthly fee is charged in full, also when you order the VPC in the middle of the month.

If your provider starts charging for GPUs on a plan you already use, the price applies from the 1st
of the next month. The **Pricing** tab of the offering shows the new price and its date. GPU hours
before that are recorded on the **Usage** tab but not charged.

## Changing the plan

**Actions** → **Change plan** compares the plans for your VPC: its limits, the hourly prices, and the
price of the limits per month.

If both plans have a monthly fee for the limits, that month's invoice has the **full fee of both
plans**. The dialog warns you and names both amounts:

![Change plan dialog with the warning about the second monthly fee](../img/openstack-gpu-change-plan.png)
