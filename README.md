# Machine Learning Coursework (Python)

Selected work from Purdue ECE 20875, Spring 2026. Emphasis on implementing methods from
scratch before reaching for a library.

| Directory | What it does |
|---|---|
| `regression/` | Polynomial regression solved from the normal equations by hand, plus a ridge pipeline with a 51-point log-spaced lambda sweep on AAPL and cross-ticker transfer to GOOG |
| `clustering/` | k-means (Lloyd's algorithm) built on `Point` / `Cluster` classes, plus GMM model selection by BIC |
| `ngrams-tfidf/` | Character n-gram language identification across 8 languages, and TF-IDF extraction of distinctive terms from lecture transcripts |
| `poisoning-and-denoising/` | Gaussian data-poisoning attack against Naive Bayes, KNN, and MLP, with KernelPCA denoising as the defense |
| `classifiers/` | FMNIST classification with KNN / SVM / MLP, hand-written confusion matrix, one-vs-rest AUROC |
| `histograms-and-distributions/` | Optimal histogram bin width by cross-validated risk minimization; distribution identification via QQ-plot deviation |
| `regex/` | Pattern validation and extraction, including `re.sub` with a callback |
| `higher-order-functions/` | `compose`, `repeater`, sliding-window stencil, and a closure-based 1-D convolution filter |

## Highlights

**Regression** â€” normalization constants are fit on the training split only and then
applied to test, which is the part most implementations get wrong. The same AAPL-fitted
model and normalization are then applied to GOOG to see how far a model transfers across
tickers.

**Poisoning and denoising** â€” Gaussian noise at sigma = 10 is injected into the training
images, accuracy loss is measured across all three classifiers, then KernelPCA with
`fit_inverse_transform` reconstructs the training set and accuracy is re-measured.
Attack, damage, defense, recovery.

**Language ID** â€” builds top-N character n-gram profiles per language and matches an
unknown sample by set overlap, with underscore padding to capture word-boundary n-grams.

## Setup

```
pip install numpy pandas scikit-learn matplotlib scipy nltk
python -c "import nltk; nltk.download('stopwords')"
```
