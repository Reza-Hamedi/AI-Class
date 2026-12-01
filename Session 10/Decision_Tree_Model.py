import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree, export_text
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


def plot_heatmaps(df: pd.DataFrame, y_test, y_pred, accuracy: float) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(15, 6), dpi=130)

    # 1) هیت‌مپ همبستگی ویژگی‌ها
    corr = df.corr()
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", ax=axes[0], cbar_kws={"shrink": 0.8})
    axes[0].set_title("Feature Correlation Heatmap", fontsize=12, fontweight="bold")

    # 2) هیت‌مپ ماتریس درهم‌ریختگی نرمال‌شده (Normalized Results)
    cm_norm = confusion_matrix(y_test, y_pred, normalize="true")
    sns.heatmap(
        cm_norm,
        annot=True,
        fmt=".2%",
        cmap="Blues",
        xticklabels=["Not Promoted", "Promoted"],
        yticklabels=["Not Promoted", "Promoted"],
        ax=axes[1],
    )
    axes[1].set_title(f"Normalized Confusion Matrix (Accuracy: {accuracy:.2%})", fontsize=12, fontweight="bold")
    axes[1].set_xlabel("Predicted Label")
    axes[1].set_ylabel("True Label")

    plt.tight_layout()
    plt.savefig("heatmaps.png", dpi=130, bbox_inches="tight")
    plt.show()


def plot_decision_tree(model: DecisionTreeClassifier, feature_names: list[str]) -> None:
    plt.figure(figsize=(20, 10), dpi=150)
    plot_tree(
        model,
        feature_names=feature_names,
        class_names=["Not Promoted", "Promoted"],
        filled=True,
        rounded=True,
        fontsize=10,
        impurity=True,
    )
    plt.title("Decision Tree - Mashhad Fire Dept. Firefighter Promotion (Rank 2 -> Rank 3)", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.savefig("decision_tree.png", dpi=150, bbox_inches="tight")
    plt.show()


def main() -> None:
    # ۱. خواندن دیتاست
    df = pd.read_csv("firefighter_promotion.csv")
    X = df.drop(columns=["Promoted"])
    y = df["Promoted"]

    # ۲. تقسیم داده‌ها به آموزش و تست (۸۰٪ به ۲۰٪)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # ۳. ساخت و آموزش مدل درخت تصمیم
    model = DecisionTreeClassifier(
        criterion="entropy",
        max_depth=5,
        min_samples_leaf=10,
        random_state=42,
    )
    model.fit(X_train, y_train)

    # ۴. پیش‌بینی و محاسبه دقت
    y_pred = model.predict(X_test)
    train_acc = float(accuracy_score(y_train, model.predict(X_train)))
    test_acc = float(accuracy_score(y_test, y_pred))

    print(f"Train Accuracy: {train_acc:.2%}")
    print(f"Test Accuracy:  {test_acc:.2%}\n")
    print("Classification Report:\n", classification_report(y_test, y_pred, target_names=["Not Promoted", "Promoted"]))
    print("Decision Tree Rules:\n", export_text(model, feature_names=list(X.columns)))

    # ۵. رسم هیت‌مپ‌ها و نمودار درخت
    plot_heatmaps(df, y_test, y_pred, test_acc)
    plot_decision_tree(model, list(X.columns))


if __name__ == "__main__":
    main()