# From Digital Public Infrastructure (DPI) to the AI Stack

Replication materials for the research article **"From Digital Public Infrastructure (DPI) to the AI Stack: Reframing the Political Economy of Digital Development"**, prepared for the *Cambridge Forum on Technology and Global Affairs* themed issue *Who Builds? Who Benefits? Power, Politics and Competition in Digital Public Infrastructure*.

The repository contains the document corpus and its coding, the evidence matrix behind the agenda-setting network (Figure A1), the scripts that rebuild the figure from the data, and an interactive version of the network.

**Interactive network:** https://marianabeselga.github.io/dpi-ai-convergence/

![The interactive DPI–AI agenda-setting network](docs/screenshots/overview.png)

## The interactive network

The interface shows the 33 actors and 31 documented ties in Figure A1, arranged in six layers: states and the EU, arenas, other states, knowledge brokers, standards and networks, and funders.

- **Hover** over an actor to trace its ties.
- **Select** an actor to list each of its ties, the tie type, and the corpus documents that support it, with links to the sources.
- **Filter** ties by type, or search for an actor by name. Press `Esc` to return to the full network.

| Selecting an actor | Filtering by tie type |
|---|---|
| ![Brazil selected, with its ties and supporting documents](docs/screenshots/actor_view.png) | ![Network filtered to presidency, frame, and cooperation ties](docs/screenshots/filtered_view.png) |

The page is keyboard-accessible and respects the reduced-motion setting of the operating system.

## Repository structure

```
dpi-ai-convergence/
├── index.html                  Interactive network (served by GitHub Pages)
├── data/
│   ├── corpus.csv              101 screened documents and their coding
│   ├── codebook.csv            Inclusion criteria (C1–C5), dimensions, corpus status
│   ├── coverage_by_group.csv   Table 1: documents by actor group
│   ├── coverage_by_year.csv    Documents by year of publication
│   ├── corpus_gaps.csv         Known gaps in the corpus and how they were handled
│   ├── network_nodes.csv       Actors in Figure A1, with layer and layout position
│   ├── network_edges.csv       Evidence matrix: each tie, its type, and its corpus documents
│   └── LICENSE.md              Licence for the data (CC BY 4.0)
├── scripts/
│   ├── make_network.py         Rebuilds Figure A1 (SVG) from the network CSVs
│   ├── export_figures.py       Exports the SVG to PNG, PDF, and outlined SVG
│   └── build_interface.py      Rebuilds index.html from the CSVs
├── interface/template.html     Template for the interactive network
├── figures/                    Figure A1 in SVG, PNG, PDF, and outlined SVG
└── docs/screenshots/           Images used in this README
```

## Data

### Corpus (`data/corpus.csv`)

The corpus covers documents published between 2022 and 2026 by multilateral organizations, transnational initiatives, philanthropic funders, and governments. Screening produced 101 documents, of which 73 form the main corpus. Of the 101 screened documents, 31 explicitly address the DPI–AI relationship (criterion C1): 27 in the main corpus, 2 contextual, and 2 borderline. The C1 counts in `coverage_by_group.csv` and `coverage_by_year.csv` cover all screened documents.

| Column | Description |
|---|---|
| `id` | Document identifier. The prefix gives the actor group: `M` multilateral, `T` transnational, `P` philanthropy/funder, `G` government |
| `document`, `actor`, `actor_group`, `year`, `document_type` | Bibliographic information |
| `dpi_ai_relationship_summary` | Summary of how the document treats the DPI–AI relationship |
| `dim_design`, `dim_investment`, `dim_governance` | `TRUE` when the document treats the dimension substantively |
| `criteria` | Inclusion criteria met (C1–C5; see `codebook.csv`) |
| `corpus_status` | `Main`, `Contextual`, `Borderline`, or `Gap` |
| `priority` | Analytical priority assigned during screening (`High`, `Medium`, `Low`) |
| `verification_notes` | How existence, authorship, and date were checked |
| `source_url` | Link to the source |

All fields are in English. Official titles of documents published in other languages are kept in the original, with an English translation in square brackets.

### Coding (`data/codebook.csv`)

A document enters the corpus if it meets at least one of five criteria:

| Code | Criterion |
|---|---|
| C1 | Explicitly addresses the relationship between DPI and AI |
| C2 | Sets out principles, components, or requirements of digital infrastructure relevant to AI |
| C3 | Addresses financing, implementation, or capacity-building related to DPI or AI infrastructure |
| C4 | Sets out proposals on governance, public interest, accountability, or the distribution of AI benefits |
| C5 | Records the participation of relevant actors in shaping or promoting the international DPI–AI agenda |

Each document is also coded for three analytical dimensions: design, investment, and governance.

### Network and evidence matrix (`data/network_nodes.csv`, `data/network_edges.csv`)

An actor enters the network only if a corpus document shows it doing one of four things:
- convening or presiding over an arena;
- proposing a text within an arena;
- formulating a frame or instrument that another arena took up;
- funding that work.

Ties fall into five types:

| `tie_type` | Meaning |
|---|---|
| `pres` | Presidency, proposal, or host |
| `frame` | Frame taken up by an arena |
| `part` | Partnership, standard, or convening |
| `fund` | Funding |
| `coop` | Troika or bilateral cooperation |

For each tie, `network_edges.csv` records the supporting corpus documents (`evidence_corpus_ids`), whether at least one of them belongs to the main corpus (`evidence_in_main_corpus`), the references cited in the article, and the source links. Every tie is supported by at least one document in the main corpus.

## Replication

The scripts use only the Python standard library (Python 3.9 or later). Exporting to PNG and PDF requires either [CairoSVG](https://cairosvg.org/) or `rsvg-convert` (librsvg).

From the repository root:

```bash
python scripts/make_network.py      # figures/figure_A1_network.svg
python scripts/export_figures.py    # PNG, PDF, and outlined SVG
python scripts/build_interface.py   # index.html
```

`make_network.py` reproduces the published Figure A1 exactly from the two network CSVs. To change the network, edit the CSVs and run the three commands again.

To serve the interface locally, run `python -m http.server` and open `http://localhost:8000`.

## Notes

- **Third-party documents are not redistributed.** The corpus lists each document with a link to its source.
- **Snapshot.** The corpus reflects documents available up to November 2026. Some links may change over time.
- **Use of AI.** Claude Opus 5.5 (Anthropic) was used to organize this repository and to generate the code that renders Figure A1 and the interactive network from the author's data. The selection, coding, and interpretation of documents are the author's.

## Citation

If you use these materials, please cite the article (citation details will be added on publication) and this repository. See [`CITATION.cff`](CITATION.cff).

## Licence

- Code (`scripts/`, `interface/`, `index.html`): [MIT License](LICENSE).
- Data, figures, and documentation (`data/`, `figures/`, `docs/`): [Creative Commons Attribution 4.0 International](data/LICENSE.md).
