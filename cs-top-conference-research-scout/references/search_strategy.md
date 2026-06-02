# Search Strategy

Default window: most recent 5 years. Add foundational papers only when they are needed to explain the topic, and label them as background.

## Query Expansion

Expand by:

- Task: classification, retrieval, forecasting, segmentation, recommendation, code generation
- Method: transformer, diffusion, graph neural network, contrastive learning, retrieval-augmented generation
- Dataset: MIMIC-CXR, ImageNet, MS MARCO, BEIR, ETT, METR-LA, PEMS, UniProt
- Domain: medical imaging, bioinformatics, software engineering, HCI, databases
- Synonyms and abbreviations

## Search Modes

- Venue-constrained: `site:openaccess.thecvf.com CVPR 2024 "topic"`
- Year-constrained: include years or proceedings pages
- Task-oriented: combine problem terms with benchmark/dataset names
- Method-oriented: combine architecture terms with task terms
- Dataset-oriented: search dataset plus venue
- Citation expansion: backward references and forward citations
- Code search: Papers with Code, GitHub, project pages
- Benchmark search: leaderboards, datasets, benchmark papers

## Stop Conditions

Stop expanding when new results are mostly duplicates, peripheral, unverified, or outside scope. Record residual uncertainty.
