# TensorTonic Solutions

Welcome to my TensorTonic solutions repository!

Here you'll find my solutions to various machine learning and deep learning problems from [TensorTonic](https://tensortonic.com).

## What is TensorTonic?

TensorTonic is a platform where you can implement core algorithms of Machine Learning from scratch.

This repository contains my personal solutions to these problems, automatically synchronized from the platform.

<!-- tensortonic:start -->
# Josselin's TensorTonic Solutions

Verified machine learning implementations completed on [TensorTonic](https://www.tensortonic.com/?utm_source=github&utm_medium=community&utm_campaign=solutions).

<p align="center">
  <img src="https://www.tensortonic.com/api/badge/josselin_robert78.svg" alt="TensorTonic Verified Solutions" width="100%" />
</p>

| Problem | Description |
|---|---|
| [Implement BM25 Ranking Score](https://www.tensortonic.com/problems/bm25?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement BM25 document ranking with term frequency saturation, inverse document frequency, and length normalization. |
| [Area Under the ROC Curve via Trapezoidal Rule](https://www.tensortonic.com/problems/calculus-roc-auc?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute ROC curve points and area under the curve with threshold ordering and trapezoidal integration. |
| [Compute Accuracy, Precision, Recall, F1](https://www.tensortonic.com/problems/classification-metrics?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute binary accuracy, precision, recall, and F1 score from predicted and true class labels. |
| [Expected Calibration Error](https://www.tensortonic.com/problems/expected-calibration-error?utm_source=github&utm_medium=community&utm_campaign=solutions) | Calculate expected calibration error by binning prediction confidence and weighting accuracy-confidence gaps. |
| [AUC-ROC from Scratch](https://www.tensortonic.com/problems/ml-auc-roc?utm_source=github&utm_medium=community&utm_campaign=solutions) | Build an AUC-ROC evaluator by ranking prediction scores, computing TPR and FPR, and integrating with the trapezoidal rule. |
| [Precision-Recall Curve & Average Precision](https://www.tensortonic.com/problems/ml-precision-recall-ap?utm_source=github&utm_medium=community&utm_campaign=solutions) | Build a precision-recall curve and compute average precision from ranked binary-classification scores. |
| [Perplexity Computation](https://www.tensortonic.com/problems/nlp-perplexity-computation?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute sequence perplexity from token IDs and precomputed next-token logits using stable log probabilities. |
| [Minimum of a Univariate Quadratic](https://www.tensortonic.com/problems/optim-quadratic-minimum?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute the minimizer and minimum value of a strictly convex univariate quadratic from its coefficients. |
| [Column Selection](https://www.tensortonic.com/problems/pandas-column-selection?utm_source=github&utm_medium=community&utm_campaign=solutions) | Select a named pandas column and return its values in row order along with the length of the list. |
| [Drop Duplicates](https://www.tensortonic.com/problems/pandas-drop-duplicates?utm_source=github&utm_medium=community&utm_campaign=solutions) | Keep the first occurrence of each distinct row and return the row counts before and after deduplication along with the retained column lists. |
| [GroupBy Basics](https://www.tensortonic.com/problems/pandas-groupby-basics?utm_source=github&utm_medium=community&utm_campaign=solutions) | Create a DataFrame and compute the sum, mean, and count of the value column for each group. |
| [Handle Missing Values](https://www.tensortonic.com/problems/pandas-handle-missing?utm_source=github&utm_medium=community&utm_campaign=solutions) | Create a pandas DataFrame, count missing entries per column, and replace every null with a supplied fill value. |
| [Head and Tail Operations](https://www.tensortonic.com/problems/pandas-head-tail?utm_source=github&utm_medium=community&utm_campaign=solutions) | Return the first and last n rows of a pandas DataFrame as two dictionaries of column lists. Keep the original row order even when the selections overlap. |
| [Multi-Level GroupBy](https://www.tensortonic.com/problems/pandas-multi-level-groupby?utm_source=github&utm_medium=community&utm_campaign=solutions) | Group a pandas table by multiple columns and return the sorted group labels and aggregated values as a dictionary of lists. |
| [Create DataFrame from Dict](https://www.tensortonic.com/problems/pandas-read-csv?utm_source=github&utm_medium=community&utm_campaign=solutions) | Build a pandas DataFrame and return its column lists, shape and ordered column names. |
| [Point-in-Time Feature Join](https://www.tensortonic.com/problems/point-in-time-feature-join?utm_source=github&utm_medium=community&utm_campaign=solutions) | Join feature rows to events using only values that were available at each event time and within a time to live window. |
| [Attention Mechanism from Scratch](https://www.tensortonic.com/problems/pytorch-attention-from-scratch?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement the scaled dot-product attention mechanism, a core building block of the Transformer architecture. |
| [Basic Autograd](https://www.tensortonic.com/problems/pytorch-basic-autograd?utm_source=github&utm_medium=community&utm_campaign=solutions) | Use PyTorch autograd to evaluate a scalar function and return its derivative at every supplied input value. |
| [Simple Neural Network](https://www.tensortonic.com/problems/pytorch-build-simple-nn-from-scratch?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement a class SimpleNet subclassing nn.Module with two linear layers and ReLU between them. |
| [Mini Training Loop](https://www.tensortonic.com/problems/pytorch-mini-training?utm_source=github&utm_medium=community&utm_campaign=solutions) | Run one complete PyTorch training epoch over a DataLoader and return the mean batch loss. |
| [Tensor Operations](https://www.tensortonic.com/problems/pytorch-tensor-arithmetic?utm_source=github&utm_medium=community&utm_campaign=solutions) | Perform common element-wise and matrix tensor operations: add, multiply, matmul, power, and max. |
| [Tensor Factory](https://www.tensortonic.com/problems/pytorch-tensor-creation?utm_source=github&utm_medium=community&utm_campaign=solutions) | Create PyTorch tensors with zeros, ones, or a constant fill value using the requested shape and dtype. |
| [Tensor Shape Manipulation](https://www.tensortonic.com/problems/pytorch-tensor-reshape?utm_source=github&utm_medium=community&utm_campaign=solutions) | Reshape tensors using three common PyTorch operations: flatten to collapse into 1D, squeeze to remove size-1 dimensions. |
| [Implement Sigmoid in NumPy](https://www.tensortonic.com/problems/sigmoid-numpy?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement a vectorized sigmoid activation in NumPy for scalars, lists, vectors, and matrices, including large positive and negative inputs. |
| [Auxiliary-Loss-Free Balancing with a Bias](https://www.tensortonic.com/projects/mixture-of-experts/moe-bias-balancing?utm_source=github&utm_medium=community&utm_campaign=solutions) |  |
| [Expert Capacity and Dropped Tokens](https://www.tensortonic.com/projects/mixture-of-experts/moe-capacity-dispatch?utm_source=github&utm_medium=community&utm_campaign=solutions) |  |
| [Dispatch Tokens to Experts and Combine](https://www.tensortonic.com/projects/mixture-of-experts/moe-dispatch-combine?utm_source=github&utm_medium=community&utm_campaign=solutions) |  |
| [Total versus Active Parameters](https://www.tensortonic.com/projects/mixture-of-experts/moe-parameter-count?utm_source=github&utm_medium=community&utm_campaign=solutions) |  |
| [Load-Balancing Loss and Router z-loss](https://www.tensortonic.com/projects/mixture-of-experts/moe-router-losses?utm_source=github&utm_medium=community&utm_campaign=solutions) |  |
| [Top-k Routing with Renormalized Gates](https://www.tensortonic.com/projects/mixture-of-experts/moe-top-k-gating?utm_source=github&utm_medium=community&utm_campaign=solutions) |  |
| [Class Token \[CLS\]](https://www.tensortonic.com/research/vit/vit-class-token?utm_source=github&utm_medium=community&utm_campaign=solutions) | Prepend a learned classification token to each Vision Transformer patch sequence for image-level prediction. |
| [Classification Head](https://www.tensortonic.com/research/vit/vit-mlp-head?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement the Vision Transformer classification head by normalizing and projecting the final class-token representation. |
| [Patch Embedding](https://www.tensortonic.com/research/vit/vit-patch-embedding?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement Vision Transformer patch embeddings by splitting images into fixed patches and linearly projecting each patch. |
| [Position Embedding](https://www.tensortonic.com/research/vit/vit-position-embedding?utm_source=github&utm_medium=community&utm_campaign=solutions) | Add learned positional embeddings to Vision Transformer patch-token sequences while preserving batch dimensions. |

View my verified ML profile: [TensorTonic profile](https://www.tensortonic.com/profile/josselin_robert78?utm_source=github&utm_medium=community&utm_campaign=solutions)
<!-- tensortonic:end -->
