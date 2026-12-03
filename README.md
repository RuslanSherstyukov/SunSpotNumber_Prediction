# Reconstruction of Sunspot Number from Open Solar Flux

This repository contains Python scripts and a trained neural-network model for reconstructing the sunspot number (SN) from Open Solar Flux (OSF) data.

The reconstruction and validation are separated into two independent steps:

1. `predict_sn.py` reconstructs SN from OSF data using the trained neural-network model.
2. `validate_sn.py` optionally compares the reconstructed SN with observed SN data, calculates error statistics, and produces a validation plot.

The reconstruction does **not** require observed sunspot numbers.

## Files

- `predict_sn.py` – reconstructs SN from OSF data.
- `validate_sn.py` – compares reconstructed and observed SN and calculates validation statistics.
- `m_5_9_solar.h5` – trained TensorFlow/Keras model.
- `requirements.txt` – required Python packages.
- `OSF_O24_NM.txt` – example/input OSF dataset.
- `SN.txt` – observed SN dataset used for optional validation.

## Requirements

The code was tested with Python 3.10.

The required Python packages are listed in `requirements.txt`, for example:

```text
numpy==1.26.4
pandas==2.3.3
tensorflow==2.16.2
matplotlib==3.7.1
```

It is recommended to run the code in a Python virtual environment.

---

# macOS / Linux

## 1. Open Terminal and go to the project directory

For example:

```bash
cd /path/to/Zenodo_OSF_SN
```

Example on macOS:

```bash
cd /Users/username/Documents/Zenodo_OSF_SN
```

## 2. Create a virtual environment

```bash
python3.10 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

The terminal should now show `(venv)` before the command prompt.

You can verify the Python version with:

```bash
python --version
```

## 3. Install the required packages

First, optionally upgrade `pip`:

```bash
python -m pip install --upgrade pip
```

Then install the dependencies:

```bash
pip install -r requirements.txt
```

## 4. Reconstruct SN from OSF

Run:

```bash
python predict_sn.py OSF_O24_NM.txt OSF_SN_pred.txt
```

The general syntax is:

```bash
python predict_sn.py INPUT_OSF_FILE OUTPUT_FILE
```

The script uses `m_5_9_solar.h5` as the default trained model.

The resulting file contains:

```text
year    OSF    SN_pred
```

where `SN_pred` is the reconstructed sunspot number.

Because the model uses a 9-year input window and predicts the value corresponding to its central year, predictions cannot be obtained for the first four and last four OSF values.

## 5. Optional: validate against observed SN

If observed sunspot numbers are available, run:

```bash
python validate_sn.py OSF_SN_pred.txt SN.txt
```

The script:

- compares observed and reconstructed SN for years where both are available;
- calculates the mean absolute error (MAE);
- calculates the standard deviation of the differences;
- plots observed and reconstructed SN;
- saves the validation plot.

To specify the name of the output plot:

```bash
python validate_sn.py OSF_SN_pred.txt SN.txt --plot SN_validation.png
```

This validation step is optional. `predict_sn.py` works independently and does not require `SN.txt`.

## 6. Deactivate the virtual environment

When finished:

```bash
deactivate
```

---

# Windows

## 1. Open Command Prompt or PowerShell and go to the project directory

For example:

```cmd
cd C:\Users\username\Documents\Zenodo_OSF_SN
```

If the directory path contains spaces, use quotation marks:

```cmd
cd "C:\Users\username\Documents\Zenodo OSF SN"
```

## 2. Create a virtual environment

If Python 3.10 is installed:

```cmd
py -3.10 -m venv venv
```

Alternatively:

```cmd
python -m venv venv
```

### Activate in Command Prompt

```cmd
venv\Scripts\activate
```

### Activate in PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

Verify the Python version:

```cmd
python --version
```

## 3. Install the required packages

Optionally upgrade `pip`:

```cmd
python -m pip install --upgrade pip
```

Then install the dependencies:

```cmd
pip install -r requirements.txt
```

## 4. Reconstruct SN from OSF

Run:

```cmd
python predict_sn.py OSF_O24_NM.txt OSF_SN_pred.txt
```

Alternatively, if your Windows installation uses the `py` launcher:

```cmd
py predict_sn.py OSF_O24_NM.txt OSF_SN_pred.txt
```

The resulting file contains:

```text
year    OSF    SN_pred
```

Observed SN data are **not required** for the reconstruction.

## 5. Optional: validate against observed SN

If `SN.txt` with observed sunspot numbers is available:

```cmd
python validate_sn.py OSF_SN_pred.txt SN.txt
```

To specify the output figure name:

```cmd
python validate_sn.py OSF_SN_pred.txt SN.txt --plot SN_validation.png
```

The validation script prints the number of compared values, MAE, and standard deviation and saves a figure comparing observed and reconstructed SN.

## 6. Deactivate the environment

```cmd
deactivate
```

---

# Input OSF format

The input OSF file should contain two whitespace-separated columns:

```text
year    OSF
```

For example:

```text
1960.5    5.21
1961.5    5.43
1962.5    5.78
...
```

No header is required.

# Output format

The reconstruction output contains three whitespace/tab-separated columns:

```text
year    OSF    SN_pred
```

The first and last four `SN_pred` entries are empty because the neural network requires a 9-point OSF window centered on the year being reconstructed.

# Typical workflow

### macOS / Linux

```bash
source venv/bin/activate
python predict_sn.py OSF_O24_NM.txt OSF_SN_pred.txt
python validate_sn.py OSF_SN_pred.txt SN.txt --plot SN_validation.png
deactivate
```

### Windows

```cmd
venv\Scripts\activate
python predict_sn.py OSF_O24_NM.txt OSF_SN_pred.txt
python validate_sn.py OSF_SN_pred.txt SN.txt --plot SN_validation.png
deactivate
```

If observed SN data are unavailable, simply omit the validation command:

```bash
python predict_sn.py OSF_O24_NM.txt OSF_SN_pred.txt
```
