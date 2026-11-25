---
title: "Data science in Microsoft Fabric using Visual Studio Code: Use Fabric notebooks for data science"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/datascience/microsoft-fabric-quickstart.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Data science in Microsoft Fabric using Visual Studio Code: Use Fabric notebooks for data science."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-microsoft-fabric-quickstart.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-microsoft-fabric-quickstart-3.md
---

# Data science in Microsoft Fabric using Visual Studio Code

> Source: https://code.visualstudio.com/docs/datascience/microsoft-fabric-quickstart.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Data science in Microsoft Fabric using Visual Studio Code: Use Fabric notebooks for data science.

## Use Fabric notebooks for data science

A Fabric notebook is an interactive workbook in Microsoft Fabric for writing and running code, visualizations, and markdown side-by-side. Notebooks support multiple languages (Python, Spark, SQL, Scala, and more) and are ideal for data exploration, transformation, and model development in Fabric working with your existing data in OneLake.

### Example

The cell below reads a CSV with Spark, converts it to pandas, and trains a logistic regression model with scikit-learn. Replace column names and path with your dataset values.

```python
def train_logistic_from_spark(spark, csv_path):
    # Read CSV with Spark, convert to pandas
    sdf = spark.read.option("header", "true").option("inferSchema", "true").csv(csv_path)
    df = sdf.toPandas().dropna()

    # Adjust these to match your dataset
    X = df[['feature1', 'feature2']]
    y = df['label']

    from sklearn.model_selection import train_test_split
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import accuracy_score

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = LogisticRegression(max_iter=200)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    return {'accuracy': float(accuracy_score(y_test, preds))}

# Example usage in a Fabric notebook cell
# train_logistic_from_spark(spark, '/path/to/data.csv')
```

Refer to [Microsoft Fabric Notebooks](https://learn.microsoft.com/fabric/data-engineering/how-to-use-notebook) documentation to learn more.

## Git integration

Microsoft Fabric supports Git integration that enables version control and collaboration across data and analytics projects. You can connect a Fabric workspace to Git repositories, primarily Azure DevOps or GitHub, and only supported items are synced. This integration also supports CI/CD workflow to enable teams to manage releases efficiently and maintain high-quality analytics environments.

GIF that shows how to use Git integration with User data functions

## Next steps

Now that you have Microsoft Fabric extensions set up in VS Code, explore these resources to deepen your knowledge:

* [Learn about Microsoft Fabric for Data Science](https://learn.microsoft.com/en-us/fabric/data-science/tutorial-data-science-introduction).
* [Set up your Fabric trial capacity](https://learn.microsoft.com/fabric/fundamentals/fabric-trial)
* [Microsoft Fabric fundamentals](https://learn.microsoft.com/fabric/fundamentals/microsoft-fabric-overview)

To engage with the community and get support:

* [Microsoft Fabric community forums](https://community.fabric.microsoft.com/)
* [Fabric samples and templates](https://github.com/microsoft/fabric-samples)
* [Visual Studio Marketplace reviews and feedback](https://marketplace.visualstudio.com/items?itemName=fabric.vscode-fabric)
