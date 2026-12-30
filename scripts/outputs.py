import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def table(root,name,caption,rows):
    path = root/"tables"/name
    with path.with_suffix(".csv").open("w",newline="",encoding="utf8") as f:
        csv.writer(f).writerows(rows)
    with path.with_suffix(".csv").open(encoding="utf8",newline="") as f:
        assert list(csv.reader(f))==[list(map(str,r)) for r in rows]
    def escape(x):
        return str(x).replace("_",r"\_").replace(">",r"$>$")
    body = [r"\begin{table*}[ht]",r"\centering\small",r"\caption{"+caption+"}",
            r"\resizebox{\linewidth}{!}{\begin{tabular}{"+"l"*len(rows[0])+"}",r"\hline"]
    for i,row in enumerate(rows):
        body.append(" & ".join(map(escape,row))+r" \\")
        if not i:
            body.append(r"\hline")
    body.extend([r"\hline",r"\end{tabular}}",r"\end{table*}"])
    path.with_suffix(".tex").write_text("\n".join(body)+"\n",encoding="utf8")


def plot(root,h,selected,peak):
    plt.rcParams.update({"svg.hashsalt":"foreground","svg.fonttype":"none",
                         "pdf.fonttype":42,"font.size":10,"axes.spines.top":False,
                         "axes.spines.right":False,"axes.edgecolor":"#728397"})
    fig,axs=plt.subplots(1,2,figsize=(10,4.3))
    fig.subplots_adjust(left=.085,right=.975,bottom=.18,top=.73,wspace=.26)
    fig.text(.08,.89,"Checkpoint selection and foreground overlap",weight="bold",size=16,color="#122c46")
    fig.text(.08,.805,f"Minimum validation loss at epoch {selected}    /    Highest validation soft Dice at epoch {peak}",color="#364c65")
    epochs=[int(r["epoch"]) for r in h]
    for ax,key,title,mark in zip(axs,["loss","dice_coefficient_metric"],
                                 ["Cross-entropy loss","Soft Dice"],[selected,peak]):
        ax.set(xlabel="Epoch",ylabel=title,xticks=epochs[::4])
        ax.grid(axis="y",color="#dce4eb")
        for prefix,style,color,label in [("","o-","#165786","Training"),("val_","s--","#ad4015","Validation")]:
            y=[float(r["raw_"+prefix+key]) for r in h]
            line,=ax.plot(epochs,y,style,color=color,label=label,ms=4,lw=1.65)
            assert list(line.get_ydata())==y and list(line.get_xdata())==epochs
        ax.set_ylim(0,max(ax.get_ylim()[1],max(y)*1.16))
        ax.scatter(mark,y[mark-1],s=115,edgecolor="#111827",facecolor="none",zorder=5)
        ax.annotate(str(mark),(mark,y[mark-1]),xytext=(0,11),textcoords="offset points",ha="center",weight="bold")
    axs[0].legend(frameon=False)
    for ext in ("png","svg","pdf"):
        fig.savefig(root/"figures"/("figure1."+ext),dpi=320,metadata={"Title":"Training and reused validation across epochs"})
    plt.close(fig)

