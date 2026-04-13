# Data: Pima Indians Diabetes Dataset

## Description

This dataset is originally from the **National Institute of Diabetes and Digestive and Kidney Diseases**. It contains diagnostic measurements for 768 female patients of Pima Indian heritage, aged 21 and older, collected to predict the onset of diabetes.

The file `diabetes.csv` is included in this repository — no download required.

## Variables

| Column | Description | Units |
|--------|-------------|-------|
| `Pregnancies` | Number of pregnancies | Count |
| `Glucose` | Plasma glucose concentration (2-hour oral glucose tolerance test) | mg/dL |
| `BloodPressure` | Diastolic blood pressure | mm Hg |
| `SkinThickness` | Triceps skinfold thickness | mm |
| `Insulin` | 2-hour serum insulin | mu U/mL |
| `BMI` | Body mass index | kg/m² |
| `DiabetesPedigreeFunction` | Diabetes pedigree function (genetic risk score) | — |
| `Age` | Age | Years |
| `Outcome` | Diabetes diagnosis (1 = positive, 0 = negative) | Binary |

## Known Data Quality Issues

Several variables use `0` to represent missing values. This is **not** a valid physiological reading for BMI, Blood Pressure, Glucose, Skin Thickness, or Insulin. The analysis script filters these before visualization.

## Verify the File

Confirm the file is in the correct location:

```bash
ls -l data/diabetes.csv
head -5 data/diabetes.csv
```

Expected output:

```
Pregnancies,Glucose,BloodPressure,SkinThickness,Insulin,BMI,DiabetesPedigreeFunction,Age,Outcome
6,148,72,35,0,33.6,0.627,50,1
1,85,66,29,0,26.6,0.351,31,0
8,183,64,0,0,23.3,0.672,32,1
1,89,66,23,94,28.1,0.167,21,0
```

## Citation

Smith, J. W., Everhart, J. E., Dickson, W. C., Knowler, W. C., & Johannes, R. S. (1988). Using the ADAP learning algorithm to forecast the onset of diabetes mellitus. *Proceedings of the Annual Symposium on Computer Application in Medical Care*, 261–265.

## License

This dataset is in the public domain and widely redistributed for educational and research purposes via the UCI Machine Learning Repository and Kaggle.
