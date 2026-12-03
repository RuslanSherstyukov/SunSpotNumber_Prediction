


from pathlib import Path
import argparse

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def main():

    # --------------------------------------------------
    # Command-line arguments
    # --------------------------------------------------

    parser = argparse.ArgumentParser(
        description="Compare predicted and observed sunspot numbers."
    )

    parser.add_argument(
        "prediction",
        help="Prediction file, e.g. OSF_SN_pred.txt"
    )

    parser.add_argument(
        "observed",
        help="Observed SN file, e.g. SN.txt"
    )

    parser.add_argument(
        "--plot",
        default="SN_validation.png",
        help="Output plot filename (default: SN_validation.png)"
    )

    args = parser.parse_args()


    # --------------------------------------------------
    # Load predicted SN
    # Columns: year, OSF, SN_pred
    # --------------------------------------------------

    df_pred = pd.read_csv(
        Path(args.prediction),
        sep=r"\s+",
        header=None,
        names=["year", "OSF", "SN_pred"]
    )


    # --------------------------------------------------
    # Load observed SN
    # --------------------------------------------------

    df_sn = pd.read_csv(
        Path(args.observed),
        sep=r"\s+",
        header=None,
        names=["year", "SN"]
    )



    # --------------------------------------------------
    # Combine by year
    # --------------------------------------------------

    df_all = (
        df_pred
        .merge(df_sn, on="year", how="outer")
        .sort_values("year")
        .reset_index(drop=True)
    )


    # --------------------------------------------------
    # Keep only years with both observed and predicted SN
    # --------------------------------------------------

    valid = df_all[
        ["year", "SN", "SN_pred"]
    ].dropna()


    # --------------------------------------------------
    # Calculate statistics
    # --------------------------------------------------

    mae = np.mean(
        np.abs(valid["SN"] - valid["SN_pred"])
    )

    std = np.std(
        valid["SN"] - valid["SN_pred"]
    )

    print("Number of compared values:", len(valid))
    print("MAE:", mae)
    print("STD:", std)


    # --------------------------------------------------
    # Plot
    # --------------------------------------------------

    plt.figure(figsize=(12, 5))

    plt.plot(
        valid["year"],
        valid["SN"],
        label="SN"
    )

    plt.plot(
        valid["year"],
        valid["SN_pred"],
        label="Predicted SN"
    )

    plt.xlabel("Year")
    plt.ylabel("Sunspot number")
    plt.legend()
    plt.tight_layout()


    # --------------------------------------------------
    # Save plot
    # --------------------------------------------------

    plt.savefig(
        args.plot,
        dpi=300,
        bbox_inches="tight"
    )

    print("Plot saved:", args.plot)

    plt.show()


if __name__ == "__main__":
    main()