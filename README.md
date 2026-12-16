# 🛡️ ScamSense

**Detecting and evading detection in Roman Urdu scam messages.**

ScamSense checks a message written in Roman Urdu (Urdu typed in English letters) and says whether it looks like a **Scam** or **Safe**, with a scam score from 0 to 1. It was built as a university Information Security project, and it also tests how scammers can trick the detector.

**Live demo:** https://scamsense-2026.streamlit.app/

> ⚠️ ScamSense is a student project. It misses about 1 in 4 scams and can wrongly flag normal messages. Do not rely on it for real protection.

---

## Why this project exists

Scam messages in Pakistan (fake prize, fake BISP/Ehsaas funds, fake bank alerts) are often written in Roman Urdu. Most spam filters are built for English, and Roman Urdu has no fixed spelling (kya, kia, kiya), so these messages are hard to catch.

## What it does

- Takes one pasted message and returns **Scam or Safe** with a confidence score.
- Cleans common scammer tricks before checking (`1naam` becomes `inaam`, `i.n.a.a.m` becomes `inaam`).
- Does not store any message you enter.

## How it works

1. **Clean** the text: lowercase it and fix tricks such as digits used for letters and dots between letters.
2. **Turn text into numbers** with TF-IDF (counts small letter pieces such as "ina" or "naam").
3. **Classify** with Logistic Regression, which gives a scam score. A score of 0.50 or higher is flagged as scam.

### Detectors we compared

| Detector | Method |
|---|---|
| A | TF-IDF (character n-grams 2 to 5) + Logistic Regression |
| B | BGE-M3 embeddings + Logistic Regression |
| B2 | multilingual-e5-base embeddings + Logistic Regression |
| C | Average of A and B |
| **A3 (final)** | **A, retrained with 40 extra safe messages and 20 AI-written scams added** |

BGE-M3 and e5-base are pretrained models that we only used. We trained only the Logistic Regression on top of them.

## Data

- **Main dataset:** 1,000 Roman Urdu/English SMS messages from Zenodo (595 safe, 405 scam). It is not included in this repository. Please get it from its original source.
- **Finding:** the dataset has no Template ID, so we created one. The 1,000 messages turn out to be only **79 templates** (19 safe, 60 scam), so scores on the dataset's own test split are too easy to trust.
- **Our own messages:** 21 real scam messages and 25 normal messages, with phone numbers, names, links and passwords hidden. They are not published here.
- **AI-written scams:** 20 scam messages written with an AI tool, used for testing and later for training A3.

## Results

Test split scores are near perfect because of the 79 templates, so we tested on messages the models never saw.

| Test | A (TF-IDF) | B (BGE-M3) | B2 (e5-base) | C (A + B) |
|---|---|---|---|---|
| Dataset test split, accuracy | 100% | 100% | 99% | not scored |
| Own Roman Urdu scams caught (of 11) | 10 | 9 | 2 | 9 |
| Own normal messages wrongly flagged (of 14) | 5 | 5 | 8 | 7 |
| AI-written scams caught (of 20) | 17 | 13 | 13 | 15 |

### Attack tests (24 scam messages, percent still caught)

Each cell shows the result before and after our cleaning step. One message is worth about 4 points.

| Detector | No attack | Leet (1naam) | Dots (i.n.a.a.m) | Spelling change | Mixed English |
|---|---|---|---|---|---|
| A (TF-IDF) | 96 | 88 → 96 | 75 → 96 | 96 → 96 | 92 → 92 |
| B (BGE-M3) | 92 | 83 → 92 | 83 → 92 | 88 → 88 | 79 → 79 |
| B2 (e5-base) | 58 | 62 → 58 | 25 → 58 | 62 → 62 | 54 → 54 |
| C (A + B) | 92 | 96 → 92 | 88 → 92 | 96 → 96 | 88 → 88 |

### Improving the model

| Version | Own scams caught (of 11) | Own false alarms (of 14) | Other test |
|---|---|---|---|
| A | 10 | 5 | AI-written scams: 17/20; fresh set: 24/35 (69%) |
| A2 (safe messages only added) | 1 | 0 | AI-written scams: 9/20 |
| **A3 (final)** | 9 | 0 | **Fresh set: 29/35 (83%)** |

The fresh set is 35 new messages (20 scams, 15 normal) written after the method was chosen. No model had seen them.

### Main findings

•	Our data is small and repetitive (79 templates), so models may fail on new message styles.
•	Pretrained models may not understand Roman Urdu well.
•	50-100 own messages give a rough result, not an exact one.
•	A scammer can always find new tricks, so we do not claim full protection.
•	Messages are anonymous and used only for research. Attack messages are used only to improve defense.


## Limitations

- Only 79 templates, so the model sees little variety.
- The safe training messages are only bank and service alerts, so everyday messages are sometimes flagged as scams.
- About 1 in 4 scams are missed. For example, a real Ehsaas scam with unusual spelling scored 0.44 and was missed.
- Our test set is small (11 real Roman Urdu scams), and the normal and extra training messages were written by us, so real-world accuracy may be lower.
- English and Urdu-script scams are outside the scope, and the detectors mostly failed on them.
- The cleaning step covers only the attacks we tested.

## Repository structure

```
.
├── app.py                # Streamlit app
├── detector_A3.joblib    # trained model (vectorizer + classifier)
├── requirements.txt      # Python packages
└── README.md
```

## Run it locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

The app opens at `http://localhost:8501`. Use the same scikit-learn version as in `requirements.txt`. A different version can cause errors when loading the model file.

## Privacy

Messages typed into the app are not stored. Our own collected messages had personal details hidden and are not part of this repository.

## References

- Pedregosa, F. et al. (2011). Scikit-learn: Machine Learning in Python. *Journal of Machine Learning Research*, 12.
- Reimers, N. and Gurevych, I. (2019). Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks. *EMNLP*.
- Chen, J. et al. (2024). BGE M3-Embedding: Multi-Lingual, Multi-Functionality, Multi-Granularity Text Embeddings. *arXiv*.
- Wang, L. et al. (2024). Multilingual E5 Text Embeddings: A Technical Report. *arXiv*.
- Roman Urdu/English SMS messages dataset, obtained from Zenodo.

## Authors

Wajeeha Tahir and Tayyaba Aslam, BSCS, University of Sargodha (UOS). Course: Information Security. 
This project is created for educational purposes. Please give proper credit to the original author when using or referencing this work.



