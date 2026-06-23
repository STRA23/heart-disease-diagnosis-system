import matplotlib.pyplot as plt
import seaborn as sns

def plots(df):

    # Disease Count
    plt.figure(figsize=(6,4))
    sns.countplot(x='target', data=df)
    plt.title("Disease Count")
    plt.savefig("../outputs/disease_count.png")
    plt.show()

    # Age Distribution
    plt.figure(figsize=(6,4))
    plt.hist(df['age'], bins=15)
    plt.title("Age Distribution")
    plt.savefig("../outputs/age_distribution.png")
    plt.show()

    # Cholesterol Distribution
    plt.figure(figsize=(6,4))
    plt.hist(df['chol'], bins=15)
    plt.title("Cholesterol Distribution")
    plt.savefig("../outputs/chol_distribution.png")
    plt.show()