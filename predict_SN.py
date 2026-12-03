from pathlib import Path
import argparse

import numpy as np
import pandas as pd
import tensorflow as tf
import warnings


warnings.filterwarnings(
    "ignore",
    message="Do not pass an `input_shape`/`input_dim` argument to a layer"
)


def main():

    # --------------------------------------------------
    # Command-line arguments
    # --------------------------------------------------

    parser = argparse.ArgumentParser(
        description="Predict sunspot number (SN) from OSF data."
    )

    parser.add_argument(
        "input",
        help="Input OSF file, e.g. OSF_O24_NM.txt"
    )

    parser.add_argument(
        "output",
        help="Output file, e.g. OSF_SN_pred.txt"
    )

    parser.add_argument(
        "--model",
        default="m_5_9_solar.h5",
        help="TensorFlow model file (default: m_5_9_solar.h5)"
    )

    args = parser.parse_args()


    # --------------------------------------------------
    # Load model
    # --------------------------------------------------

    model = tf.keras.models.load_model(args.model, compile=False)


    # --------------------------------------------------
    # Load OSF
    # --------------------------------------------------

    df_osf = pd.read_csv(
        Path(args.input),
        sep=r"\s+",
        header=None,
        names=["year", "OSF"]
    )


    # --------------------------------------------------
    # Prepare model input
    # --------------------------------------------------

    years = df_osf["year"].values
    osf = df_osf["OSF"].values

    X_range = range(0, 9)
    Y_index = 4

    window_size = len(X_range)
    n_samples = len(osf) - window_size + 1

    if n_samples <= 0:
        raise ValueError(
            f"At least {window_size} OSF values are required."
        )

    X = np.column_stack([
        osf[i:i + n_samples]
        for i in X_range
    ])

    X = X[:, ::-1]


    # --------------------------------------------------
    # Year corresponding to each prediction
    # --------------------------------------------------

    pred_year = years[
        Y_index:Y_index + n_samples
    ]

    print("X shape:", X.shape)
    print("Number of prediction years:", len(pred_year))


    # --------------------------------------------------
    # Prediction
    # --------------------------------------------------

    Y_pred = model.predict(X, verbose=0).flatten()

    Y_pred /= 0.6


    # --------------------------------------------------
    # Predicted SN dataframe
    # --------------------------------------------------

    df_pred = pd.DataFrame({
        "year": pred_year,
        "SN_pred": Y_pred
    })


    # --------------------------------------------------
    # Combine OSF and predicted SN by year
    # --------------------------------------------------

    df_all = (
        df_osf
        .merge(df_pred, on="year", how="outer")
        .sort_values("year")
        .reset_index(drop=True)
    )


    # --------------------------------------------------
    # Save result
    # --------------------------------------------------

    df_all.to_csv(
        args.output,
        sep="\t",
        index=False,
        header=False
    )

    print(f"Saved: {args.output}")


if __name__ == "__main__":
    main()