# Mixed-type practical tabular

[Dataset atlas](../README.md) · [Full metadata](../manifest.json)

All files are generated, not observations of real people or systems. Exclude metadata columns from model features; respect the fixed split. See the manifest for exact feature and target names.

| ID | CSV | Mechanism | Learning objective | Rows |
|---|---|---|---|---:|
| S091 | [housing](S091_housing.csv) | Price=50+2.5*area-1.2*age+zone effect+noise | Synthetic property prices | 160 |
| S092 | [salary](S092_salary.csv) | Salary=20+3*experience+education effect+noise | Synthetic salary | 160 |
| S093 | [energy](S093_energy.csv) | Energy=20+0.8*area+3*occupants+0.6*abs(temp-20)+noise | Synthetic energy consumption | 160 |
| S094 | [vehicle](S094_vehicle.csv) | Price=35-1.5*age-.00008*mileage+brand effect+noise | Synthetic resale | 160 |
| S095 | [crop](S095_crop.csv) | Yield=2+.04*rain+.03*fertilizer-.002*(temp-25)^2+noise | Synthetic yield | 160 |
| S096 | [manufacturing](S096_manufacturing.csv) | Strength=40+0.7*temperature-0.2*pressure+material effect+noise | Synthetic material strength | 160 |
| S097 | [delivery](S097_delivery.csv) | Minutes=8+2*distance+traffic effect+noise | Synthetic delivery duration | 160 |
| S098 | [retail](S098_retail.csv) | Demand=100-3*price+20*promotion+season effect+noise | Synthetic retail demand | 160 |
| S099 | [battery](S099_battery.csv) | Range=4*capacity-0.6*speed-0.2*abs(temp-20)+noise | Synthetic range | 160 |
| S100 | [education](S100_education.csv) | Score=35+4*study+0.2*attendance+course effect+noise | Synthetic score | 160 |

<!-- SYNTHETIC_GALLERY:START -->
## Dataset plots

![Mixed-type practical tabular contact sheet](../../../assets/synthetic-atlas/10_tabular/contact_sheet.png)

### S091 · housing

[CSV](S091_housing.csv) · [Full PNG](../../../assets/synthetic-atlas/10_tabular/S091.png)

![S091 data plot](../../../assets/synthetic-atlas/10_tabular/S091.png)

### S092 · salary

[CSV](S092_salary.csv) · [Full PNG](../../../assets/synthetic-atlas/10_tabular/S092.png)

![S092 data plot](../../../assets/synthetic-atlas/10_tabular/S092.png)

### S093 · energy

[CSV](S093_energy.csv) · [Full PNG](../../../assets/synthetic-atlas/10_tabular/S093.png)

![S093 data plot](../../../assets/synthetic-atlas/10_tabular/S093.png)

### S094 · vehicle

[CSV](S094_vehicle.csv) · [Full PNG](../../../assets/synthetic-atlas/10_tabular/S094.png)

![S094 data plot](../../../assets/synthetic-atlas/10_tabular/S094.png)

### S095 · crop

[CSV](S095_crop.csv) · [Full PNG](../../../assets/synthetic-atlas/10_tabular/S095.png)

![S095 data plot](../../../assets/synthetic-atlas/10_tabular/S095.png)

### S096 · manufacturing

[CSV](S096_manufacturing.csv) · [Full PNG](../../../assets/synthetic-atlas/10_tabular/S096.png)

![S096 data plot](../../../assets/synthetic-atlas/10_tabular/S096.png)

### S097 · delivery

[CSV](S097_delivery.csv) · [Full PNG](../../../assets/synthetic-atlas/10_tabular/S097.png)

![S097 data plot](../../../assets/synthetic-atlas/10_tabular/S097.png)

### S098 · retail

[CSV](S098_retail.csv) · [Full PNG](../../../assets/synthetic-atlas/10_tabular/S098.png)

![S098 data plot](../../../assets/synthetic-atlas/10_tabular/S098.png)

### S099 · battery

[CSV](S099_battery.csv) · [Full PNG](../../../assets/synthetic-atlas/10_tabular/S099.png)

![S099 data plot](../../../assets/synthetic-atlas/10_tabular/S099.png)

### S100 · education

[CSV](S100_education.csv) · [Full PNG](../../../assets/synthetic-atlas/10_tabular/S100.png)

![S100 data plot](../../../assets/synthetic-atlas/10_tabular/S100.png)
<!-- SYNTHETIC_GALLERY:END -->
