import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt


def plot(rows):
    fig, ax = plt.subplots(figsize=(9, 4.6))
    fig.subplots_adjust(left=0.17, right=0.94, top=0.73, bottom=0.25)
    gap = [r[4] for r in rows]
    ax.barh(
        range(len(rows)), gap, height=0.5, color=["#c95631" if v else "#305163" for v in gap]
    )
    ax.set_yticks(range(len(rows)), [r[0] for r in rows])
    ax.invert_yaxis()
    ax.axvline(0, lw=1, color="#607888")
    label_bars(ax, gap)
    ax.set_xlim(-1450, 1450)
    ax.spines[:].set_visible(False)
    caption(fig)
    fig.savefig("breaks.png", dpi=160)
    plt.close(fig)


def label_bars(ax, gap):
    for i, v in enumerate(gap):
        ax.text(
            v + (50 if v >= 0 else -50),
            i,
            f"{v:+,}" if v else "Agrees",
            va="center",
            ha="right" if v < 0 else "left",
        )


def caption(fig):
    fig.text(
        0.05,
        0.88,
        "Can a balanced total hide two errors?",
        weight="bold",
        fontsize=19,
        color="#152e46",
    )
    fig.text(
        0.05,
        0.80,
        "Detail less parent valuation (£)    /    Zero indicates agreement    /    Synthetic snapshot, 30 June 2026",
    )
    fig.text(
        0.05,
        0.06,
        "Source  •  Fictional holdings.csv, £100,000 control total. Amounts already reflect ownership.\nA break identifies rows to investigate. It cannot establish which valuation is correct.",
        fontsize=9,
        color="#475c6c",
    )
