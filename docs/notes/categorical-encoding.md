# Categorical Encoding

Neighbourhood and similar text columns must become numbers before modelling.

- One-hot encoding suits low-cardinality columns and keeps categories unordered.
- Use `handle_unknown='ignore'` so a category seen only at prediction time does not crash the pipeline.
- Ordinal encoding is only appropriate when the order is real, such as overall quality ratings.

Never label-encode a nominal column for a linear model: it invents a false ordering.
