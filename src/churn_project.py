from pathlib import Path
import argparse, json, sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix, classification_report, RocCurveDisplay
import joblib

ROOT=Path(__file__).resolve().parents[1]
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--data", default=str(ROOT/"data/raw/telco.csv"))
    ap.add_argument("--exclude-satisfaction", action="store_true",
                    help="Also drop Satisfaction Score (a post-outcome survey field) from the predictors.")
    args=ap.parse_args()
    tag="_no_satisfaction" if args.exclude_satisfaction else ""
    out=ROOT/"outputs"; fig=out/"figures"; proc=ROOT/"data/processed"
    for p in [fig,proc,ROOT/"models",out/"reports"]: p.mkdir(parents=True,exist_ok=True)
    df=pd.read_csv(args.data)
    if not {"Customer ID","Churn Label"}.issubset(df.columns):
        raise ValueError("Expected Customer ID and Churn Label columns.")
    df["Churn"]=df["Churn Label"].map({"Yes":1,"No":0})
    df=df.dropna(subset=["Churn"]).copy()
    df["Churn"]=df["Churn"].astype(int)
    # Remove identifiers and post-outcome fields to avoid target leakage.
    excluded=["Customer ID","Churn Label","Churn","Customer Status","Churn Score","Churn Category","Churn Reason"]
    if args.exclude_satisfaction: excluded.append("Satisfaction Score")
    X=df.drop(columns=[c for c in excluded if c in df.columns]); y=df["Churn"]
    nums=X.select_dtypes(include="number").columns.tolist()
    cats=X.select_dtypes(exclude="number").columns.tolist()
    prep=ColumnTransformer([
      ("numeric",Pipeline([("impute",SimpleImputer(strategy="median")),("scale",StandardScaler())]),nums),
      ("categorical",Pipeline([("impute",SimpleImputer(strategy="most_frequent")),("encode",OneHotEncoder(handle_unknown="ignore"))]),cats)
    ])
    model=Pipeline([("prep",prep),("classifier",LogisticRegression(max_iter=1500,class_weight="balanced",random_state=42))])
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42,stratify=y)
    model.fit(Xtr,ytr); pred=model.predict(Xte); prob=model.predict_proba(Xte)[:,1]
    metrics={"dataset_rows":int(len(df)),"dataset_columns":int(df.shape[1]),
      "churned_customers":int(y.sum()),"retained_customers":int((y==0).sum()),
      "churn_rate_percent":round(float(y.mean()*100),2),
      "train_rows":len(Xtr),"test_rows":len(Xte),
      "test_accuracy":round(float(accuracy_score(yte,pred)),4),
      "test_precision":round(float(precision_score(yte,pred,zero_division=0)),4),
      "test_recall":round(float(recall_score(yte,pred,zero_division=0)),4),
      "test_f1":round(float(f1_score(yte,pred,zero_division=0)),4),
      "test_roc_auc":round(float(roc_auc_score(yte,prob)),4)}
    (out/f"reports/model_metrics{tag}.json").write_text(json.dumps(metrics,indent=2))
    (out/f"reports/classification_report{tag}.txt").write_text(classification_report(yte,pred,zero_division=0))
    joblib.dump(model,ROOT/f"models/churn_model{tag}.joblib")
    df.to_csv(proc/"cleaned_telco_data.csv",index=False)
    pd.DataFrame({"Customer ID":df.loc[Xte.index,"Customer ID"].values,"Actual Churn":yte.values,
      "Predicted Churn":pred,"Churn Probability":prob.round(4)}).to_csv(proc/f"test_customer_predictions{tag}.csv",index=False)
    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(6,4)); df["Churn Label"].value_counts().reindex(["No","Yes"]).plot(kind="bar")
    plt.title("Customer Churn Distribution"); plt.xlabel("Churn Label"); plt.ylabel("Customers")
    plt.tight_layout(); plt.savefig(fig/"churn_distribution.png",dpi=160); plt.close()
    cm=confusion_matrix(yte,pred)
    plt.figure(figsize=(6,4)); sns.heatmap(cm,annot=True,fmt="d",cmap="Blues",xticklabels=["Stayed","Churned"],yticklabels=["Stayed","Churned"])
    plt.title("Confusion Matrix"); plt.xlabel("Predicted"); plt.ylabel("Actual"); plt.tight_layout(); plt.savefig(fig/f"confusion_matrix{tag}.png",dpi=160); plt.close()
    RocCurveDisplay.from_predictions(yte,prob); plt.title("ROC Curve"); plt.tight_layout(); plt.savefig(fig/f"roc_curve{tag}.png",dpi=160); plt.close()
    with sqlite3.connect(out/"telco_churn.db") as conn: df.to_sql("telco_customers",conn,if_exists="replace",index=False)
    print(json.dumps(metrics,indent=2))
if __name__=="__main__": main()
