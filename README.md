# DeepFake Detection Platform

A full-stack deep learning system for detecting manipulated (deepfake) images and video, with visual explainability built in — the model doesn't just say "fake," it shows you where and why.

<div align="center">

**Status:** 🚧 In active development

</div>

---

## Overview

Deepfakes are getting harder to spot with the naked eye. This project explores how modern computer vision architectures (CNNs, EfficientNet, Vision Transformers) can detect subtle manipulation artifacts in faces — and uses **Grad-CAM** to visualize the exact regions driving each prediction, making the model's decisions interpretable rather than a black box.

The system is built as a real, deployable product rather than a notebook experiment: a trained model served through a REST API, with a web interface for uploads, results, and prediction history.

## Features

- 🖼️ Image & 🎥 video upload for real/fake classification
- 📊 Confidence scoring on every prediction
- 🔍 Grad-CAM heatmaps for explainability — see *where* the model looked
- 🕓 Prediction history and dashboard
- ⚡ REST API built for real-world integration

## Tech Stack

| Layer | Tools |
|---|---|
| Deep Learning | PyTorch, torchvision, timm |
| Explainability | Grad-CAM |
| Backend | FastAPI, Pydantic |
| Frontend | React, Tailwind CSS |
| Deployment | Docker |

## Architecture

```
React Frontend  →  FastAPI Backend  →  Vision Model  →  Grad-CAM  →  Prediction + Heatmap
```

Uploads are preprocessed, passed through a fine-tuned vision model, and returned with a confidence score and a visual explanation of the result.

## Project Structure

```
deepfake-detection/
├── backend/       # FastAPI app, routes, services
├── ml/            # training, inference, explainability
├── frontend/      # React client
├── notebooks/     # experimentation & model development
└── README.md
```

## Roadmap

This project is being built in structured phases — from core deep learning fundamentals through model development, explainability, and deployment. Development is ongoing; see commit history for progress.

## Progress

- [x] Project setup & environment
- [x] Neural network fundamentals (from scratch + PyTorch)
- [x] CNN architecture experiments
- [ ] DeepFake model training
- [ ] Transfer learning & model comparison
- [ ] Explainability (Grad-CAM)
- [ ] Backend API
- [ ] Frontend interface
- [ ] Deployment

## Author

Built as a hands-on ML engineering project — from first-principles neural networks to a deployed, explainable AI application.