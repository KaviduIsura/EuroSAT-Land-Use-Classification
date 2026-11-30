# CW2 Theory Report: Antigravity Instruction Pack

One document to give to Antigravity so it can help draft the NB6057CEM CW2 report from your finished CW1 project (EuroSAT land-use classification).

## 1. How to use this document

1. Download this doc (Word or Markdown) and save it inside your CW1 repo, for example as `CW2_instructions.md` in the project root. Also put the CW assessment PDF (`ANN_Courseworks.pdf`) in the same folder, so the agent can read the exact marking criteria.
2. Open the repo in Antigravity.
3. Paste the **Master Prompt** (Section 2) into the agent chat. It tells the agent to read this file, the brief and your repo.
4. Then paste the stage prompts (Sections 4 to 9) **one at a time**, in order. Check each answer before moving to the next.
5. Verify everything yourself (Section 10) before you submit.

**Important rules**

- The brief requires you to declare any generative-tool use under your institution's assessment policy, and you must be able to explain every claim and calculation. Treat output as a draft to understand and rewrite in your own words.
- Never accept a citation you have not opened and checked. AI tools can invent references.
- Never accept a number that is not in your CW1 files.

## 2. Master prompt (paste this first)

```
You are helping me write CW2 (theory report, about 2500 words) for module NB6057CEM Artificial Neural Networks.

Files to read first:
1. ANN_Courseworks.pdf (the official brief: use its CW2 section Q1 to Q4 and the report requirements as the marking criteria).
2. CW2_instructions.md (this instruction pack).
3. My completed CW1 project in this repo: README, configs/, splits/, metrics/, figures/, src/, numpy_mlp/, notebooks/.

Project context: EuroSAT RGB land-use classification (27,000 images, 10 classes, 64x64). Models: HOG + colour-histogram logistic-regression baseline, a PyTorch MLP with two hidden layers, a PyTorch CNN, and a NumPy one-hidden-layer MLP with a finite-difference gradient check.

Rules for the whole task:
- Use ONLY results that exist in my files. Never invent or estimate numbers, logs or citations. If something is missing, write [MISSING: ...] and tell me.
- Only cite sources you can actually open and confirm; give DOI or URL for each. Flag any you are unsure about.
- Write clear academic English at undergraduate level.
- Respect the word budgets (excluding references, equations, tables, appendices): Q1 about 450, Q2 about 750, Q3 about 700, Q4 about 600.
- Do not write the whole report in one go. Do exactly the stage I ask for, then stop and wait.
- Keep a file AI_USE_LOG.md recording what you drafted at each stage, so I can declare it.

First task: confirm you have read the three items above, then summarise in 10 lines what CW2 asks for and how each question links to my CW1 evidence. Do not write any report text yet.
```

## 3. How CW2 links to CW1

| CW2 question | What it needs from CW1 |
| --- | --- |
| Q1 Fundamentals and numerical backpropagation | Mostly self-contained calculation; related to your T2 NumPy backprop and gradient check |
| Q2a and Q2b Architectures and learning paradigms | General theory; supported by T2 and T3 |
| Q2c Applied judgement | Must relate one recommendation to your CW1 problem |
| Q3a Design argument | Your two neural models, learning curves, ablation, error analysis |
| Q3b Experimental validity | Your splitting, leakage control, tuning fairness, three seeds, metric choice |
| Q3c Framework limitations | Project-specific evidence on autodiff, reproducibility, compute and deployment |
| Q4 Developments and extension | Literature, plus an extension proposed for your CW1 project |

CW2 must not repeat the CW1 technical record. It explains why your choices work and where they fail, and cross-references your numbered figures and results.

## 4. Stage 0: Build the evidence file

```
Stage 0. Read my whole CW1 repo and create CW2_evidence.md.

List, with exact file paths, every result I can cite in CW2:
- per-seed validation and test macro-F1 and accuracy for baseline, MLP and CNN, with mean and standard deviation
- parameter counts and measured inference time (with batch size and hardware)
- training and validation loss curves (figure paths)
- ablation setup and result
- error analysis (which images, which classes confused)
- stress-test protocol and results
- NumPy MLP: loss curve, gradient-check table (absolute and relative errors, epsilon, tolerance), tiny-batch overfit result
- tuning trials and budget, split method and seed, preprocessing details
- framework versions, compute environment, any nondeterminism I observed
- unsuccessful experiments I kept

Add a section MISSING for anything CW2 needs that I do not have. Do not fill gaps with guesses. Show me the file when done.
```

## 5. Stage 1: Q1 Fundamentals and numerical backpropagation (10 marks)

```
Stage 1. Write Q1 of CW2 (about 450 words plus calculations).

(a) Foundations (3 marks): explain biological inspiration and two limitations of the analogy; distinguish a single-layer perceptron from an MLP; explain why a linear decision boundary cannot solve XOR; show how nonlinear hidden units change representational capacity (include a small XOR network with explicit weights).

Use this example for (b) to (d): input x = [1, 2]^T, target y = 1. Network: z = Wx + b; h = ReLU(z); y_hat = v^T h + c; linear output; loss L = 0.5 (y_hat - y)^2. The rows of W are [0.2, -0.1] and [0.1, 0.3]; b = [0.1, -0.2]^T; v = [0.4, -0.5]^T; c = 0.2; learning rate 0.1.

(b) Forward pass (2 marks): both pre-activations, both activations, the prediction and the scalar loss. Show intermediate values and distinguish prediction error from loss.
(c) Backward pass and update (4 marks): derive and calculate gradients for EVERY element of W, b, v and c using the chain rule. Do one simultaneous gradient-descent update using gradients at the ORIGINAL parameters. Recompute prediction and loss. Explain the three factors in a hidden-unit error signal, and why backward gradient computation does not make this a recurrent network.
(d) Interpretation (1 mark): why one loss-reducing step does not establish convergence or generalisation, and one relevant stopping criterion.

Then verify every number with a short NumPy script saved as numpy_mlp/q1_check.py and report any mismatch. Link (c) to my CW1 T2 gradient check only where it genuinely helps, citing the figure or table from CW2_evidence.md.
```

**Self-check before accepting (do the calculation by hand first):** pre-activations z = \[0.1, 0.5\]; activations h = \[0.1, 0.5\]; prediction = -0.01; loss is about 0.510. After one update the new prediction is about 0.353 and the new loss about 0.209. If the agent's numbers differ, find the mistake before going on.

## 6. Stage 2: Q2 Architectures and learning approaches (12 marks)

```
Stage 2. Write Q2 of CW2 (about 750 words plus a matrix table).

(a) 6 marks: a concise comparison matrix of MLP, RBF, Kohonen SOM, Elman recurrent network and spiking neural network. Columns: information representation; connectivity or state; learning mechanism; supervision; a suitable application; a limitation. Distinguish temporal state from backpropagation. Do not imply all spiking networks use one learning rule (mention several, for example STDP-style local rules, surrogate-gradient training, and ANN-to-SNN conversion).
(b) 3 marks: contrast supervised learning (MLP backpropagation) with unsupervised competitive learning (SOM): objectives, label requirements, appropriate evaluation (for example quantisation error and topographic error versus accuracy or F1), and why a SOM cluster identifier is not automatically a class prediction.
(c) 3 marks: recommend and defend architectures for (i) static tabular prediction and (ii) online sequential sensor analysis. Explain the role of temporal information, name an unsuitable alternative for each, and relate ONE recommendation to my CW1 problem. EuroSAT is static image data, so use facts from CW2_evidence.md to explain why a CNN's local spatial structure fits and why temporal state is not needed.

Argue, do not catalogue: explain why each choice works and where it fails. Cite only sources you can confirm, and flag each so I can verify it.
```

## 7. Stage 3: Q3 Justify the design and interpret evidence (10 marks)

```
Stage 3. Write Q3 of CW2 (about 700 words). Use ONLY evidence in CW2_evidence.md and my repo, and cross-reference my numbered figures and tables.

(a) Design argument, 4 marks: for my two neural models (MLP and CNN), justify loss, output activation, hidden activations, depth, width, initialisation, optimiser and regularisation. Explain mechanisms such as gradient flow and model capacity. Support each argument with my learning curves, ablation result or error analysis, not generic definitions. Discuss the parameter-count gap between my MLP and CNN and what it implies.
(b) Experimental validity, 3 marks: critically appraise splitting, leakage control, tuning fairness, three-seed repeats and metric choice. Distinguish validation-based selection from final testing. Identify at least two threats to validity of my model comparison and their possible effects. Candidates from my project: EuroSAT has no group or location IDs, so spatial correlation between patches may inflate test scores; only three seeds and a small tuning budget limit the variance estimates; baseline preprocessing differs from the neural models. Add any others you find in my files.
(c) Framework limitations, 3 marks: what my framework made easier and what it can conceal. Cover automatic differentiation (contrast with my NumPy implementation and gradient check), reproducibility or nondeterminism (use what I actually observed), and one computational or deployment constraint (use my measured inference time, hardware and parameter counts).

If evidence is missing, write [MISSING: ...] instead of inventing it.
```

## 8. Stage 4: Q4 Critically evaluate developments (8 marks)

**Step A: find the papers first**

```
Stage 4A. Do NOT write the answer yet. Find candidate peer-reviewed papers for Q4.

I need at least four sources, with at least two published in 2021 or later. Choose two developments beyond a conventional MLP: at least one hybrid or modular (for example CNN-RNN system, mixture of experts, neuro-symbolic), and the other may be residual or densely connected networks, attention-based models (for example vision transformers), self-supervised learning, or neuromorphic learning.

For each paper give: full citation, DOI or URL, venue, and one sentence on why it is relevant to satellite image classification. Only list papers you can actually open and confirm. If you cannot confirm a paper exists, leave it out. I will verify each one myself.
```

**Step B: after you have opened and confirmed the papers**

```
Stage 4B. Using only the papers I confirmed, write Q4 of CW2 (about 600 words).

(a) 4 marks: compare the two developments on contribution, empirical evidence, limitations and relevance to my EuroSAT project.
(b) 3 marks: propose ONE technically plausible extension to my CW1. Specify how components exchange representations or outputs, how the system would be trained, and a falsifiable hypothesis. Define a fair comparator (my existing CNN), a metric (macro-F1) and an experiment (same splits, three seeds, frozen configuration) that could show the extension does NOT help.
(c) 1 mark: one trade-off involving efficiency, interpretability, data requirements or responsible use. Clearly separate published evidence from my own proposed benefits. Do not claim that a newer architecture is automatically better.

Use Harvard referencing consistently.
```

## 9. Stage 5: Assemble and audit

```
Stage 5. Assemble the full CW2 report from the Q1 to Q4 text I approved.

- Title page: student ID [I WILL ADD], project title "EuroSAT Land Use Classification with Neural Networks", word count.
- Sections in order Q1 to Q4, with labelled figures and tables, proper equation notation, and cross-references to my CW1 figures.
- Count words excluding references, equations, tables and appendices. Aim for about 2500 and give me the per-question counts.
- Reference list: every in-text citation must appear in it and vice versa. Also cite the EuroSAT dataset (Helber et al., 2019), PyTorch, scikit-learn and any reused diagrams.
- Add an AI-use declaration paragraph based on AI_USE_LOG.md.
- Finally run an audit: list every number in the report with the file it came from, and flag any claim not supported by my files.
```

## 10. Your own checks before submitting

- [ ] Redo the Q1 calculation by hand so you can explain it in a viva.
- [ ] Open every cited paper and confirm what the report says about it.
- [ ] Rewrite passages in your own voice; be able to explain every sentence.
- [ ] Every CW1 number in CW2 matches your CW1 submission exactly.
- [ ] No result, log or citation in the report is invented.
- [ ] Title page has student ID, project title and word count.
- [ ] AI-use declaration is included and matches AI\_USE\_LOG.md.
- [ ] Final report exported as a single PDF.

## 11. If the agent goes wrong

| Problem | What to say |
| --- | --- |
| It invents a number | "This number is not in my files. Show me the exact file and line, or mark it \[MISSING\]." |
| It cites a paper you cannot find | "I cannot find this paper. Remove it unless you can give a working DOI." |
| It writes too much | "Cut this to N words without losing the argument; keep calculations and tables." |
| It is too generic | "Replace generic definitions with evidence from my learning curves, ablation or error analysis, and cite the figure number." |
| It changes earlier approved text | "Only edit the stage I asked for. Do not touch earlier sections." |

## 12. Reference list for CW2 (Harvard style)

This section gives you real sources to cite, so the agent does not invent any. It has two tables.

- **Table A** entries were checked against online records (publisher page, DOI record or proceedings page) while preparing this pack.
- **Table B** entries are standard references I know well but did **not** re-check just now. Open each one (type the DOI into doi.org, or search the title on Google Scholar) and confirm authors, year, volume and pages before you cite it.

You still need to read each paper yourself. Only cite a claim if you have seen it in the paper.

### Table A: checked sources

| # | Reference | Use in CW2 and caution |
| --- | --- | --- |
| A1 | Helber, P., Bischke, B., Dengel, A. and Borth, D. (2019) 'EuroSAT: a novel dataset and deep learning benchmark for land use and land cover classification', *IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing*, 12(7), pp. 2217–2226. doi:10.1109/JSTARS.2019.2918242. | Dataset citation (Q3b, Q4). Dataset page: https://github.com/phelber/eurosat. Check the licence on the source yourself; a Hugging Face mirror lists MIT, but confirm it at the original repository or Zenodo record. |
| A2 | Bazi, Y., Bashmal, L., Al Rahhal, M.M., Al Dayil, R. and Al Ajlan, N. (2021) 'Vision transformers for remote sensing image classification', *Remote Sensing*, 13(3), article 516. doi:10.3390/rs13030516. | Attention-based development (Q4a). The paper reports results on Merced, AID, Optimal31 and NWPU, **not EuroSAT**, so say it is relevant by analogy. Copy the author name format from the publisher page. |
| A3 | Fedus, W., Zoph, B. and Shazeer, N. (2022) 'Switch transformers: scaling to trillion parameter models with simple and efficient sparsity', *Journal of Machine Learning Research*, 23(120), pp. 1–39. | Mixture-of-experts, a modular development (Q4a). It is a **language-model** paper, so relevance to EuroSAT images is by analogy only. Say this openly. |
| A4 | Cong, Y., Khanna, S., Meng, C., Liu, P., Rozi, E., He, Y., Burke, M., Lobell, D.B. and Ermon, S. (2022) 'SatMAE: pre-training transformers for temporal and multi-spectral satellite imagery', *Advances in Neural Information Processing Systems 35 (NeurIPS 2022)*. | Self-supervised learning on satellite data (Q4a, Q4b). Good for the Q4c efficiency or data trade-off, because the authors' own code instructions describe multi-GPU training, which is far beyond a CPU project. Check this in the repository yourself. |
| A5 | Roberts, D.R., Bahn, V., Ciuti, S., Boyce, M.S., Elith, J., Guillera-Arroita, G., Hauenstein, S., Lahoz-Monfort, J.J., Schröder, B., Thuiller, W., Warton, D.I., Wintle, B.A., Hartig, F. and Dormann, C.F. (2017) 'Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure', *Ecography*, 40(8), pp. 913–929. doi:10.1111/ecog.02881. | Q3b threat to validity: dependent data and random splits can underestimate prediction error, which supports your point about EuroSAT's missing location IDs. It is about ecological data, so apply it by analogy. |

### Table B: standard references (confirm before citing)

| Topic | Reference | Use |
| --- | --- | --- |
| Backpropagation | Rumelhart, D.E., Hinton, G.E. and Williams, R.J. (1986) 'Learning representations by back-propagating errors', *Nature*, 323, pp. 533–536. | Q1 |
| Perceptron limits, XOR | Minsky, M. and Papert, S. (1969) *Perceptrons*. Cambridge, MA: MIT Press. | Q1a |
| Universal approximation | Hornik, K., Stinchcombe, M. and White, H. (1989) 'Multilayer feedforward networks are universal approximators', *Neural Networks*, 2(5), pp. 359–366. | Q1a |
| General textbook | Goodfellow, I., Bengio, Y. and Courville, A. (2016) *Deep Learning*. Cambridge, MA: MIT Press. | Q1 to Q3 |
| Elman network | Elman, J.L. (1990) 'Finding structure in time', *Cognitive Science*, 14(2), pp. 179–211. | Q2 |
| Kohonen SOM | Kohonen, T. (1982) 'Self-organized formation of topologically correct feature maps', *Biological Cybernetics*, 43(1), pp. 59–69. | Q2 |
| RBF network | Broomhead, D.S. and Lowe, D. (1988) 'Multivariable functional interpolation and adaptive networks', *Complex Systems*, 2, pp. 321–355. | Q2 |
| Spiking networks | Maass, W. (1997) 'Networks of spiking neurons: the third generation of neural network models', *Neural Networks*, 10(9), pp. 1659–1671. | Q2 |
| Residual networks | He, K., Zhang, X., Ren, S. and Sun, J. (2016) 'Deep residual learning for image recognition', *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, pp. 770–778. | Q4 |
| Vision Transformer | Dosovitskiy, A. et al. (2021) 'An image is worth 16x16 words: transformers for image recognition at scale', *International Conference on Learning Representations (ICLR)*. | Q4 |
| Optimiser | Kingma, D.P. and Ba, J. (2015) 'Adam: a method for stochastic optimization', *International Conference on Learning Representations (ICLR)*. | Q3a |
| Dropout | Srivastava, N., Hinton, G., Krizhevsky, A., Sutskever, I. and Salakhutdinov, R. (2014) 'Dropout: a simple way to prevent neural networks from overfitting', *Journal of Machine Learning Research*, 15, pp. 1929–1958. | Q3a |
| Initialisation | Glorot, X. and Bengio, Y. (2010) 'Understanding the difficulty of training deep feedforward neural networks', *Proceedings of AISTATS*, 9, pp. 249–256. | Q3a |
| He initialisation | He, K., Zhang, X., Ren, S. and Sun, J. (2015) 'Delving deep into rectifiers: surpassing human-level performance on ImageNet classification', *Proceedings of the IEEE International Conference on Computer Vision (ICCV)*, pp. 1026–1034. | Q3a |
| Batch normalisation | Ioffe, S. and Szegedy, C. (2015) 'Batch normalization: accelerating deep network training by reducing internal covariate shift', *Proceedings of ICML*, PMLR 37, pp. 448–456. | Q3a (your CNN uses it) |
| HOG features | Dalal, N. and Triggs, B. (2005) 'Histograms of oriented gradients for human detection', *Proceedings of CVPR*, 1, pp. 886–893. | Baseline in Q3 |
| PyTorch | Paszke, A. et al. (2019) 'PyTorch: an imperative style, high-performance deep learning library', *Advances in Neural Information Processing Systems 32*, pp. 8024–8035. | Q3c |
| scikit-learn | Pedregosa, F. et al. (2011) 'Scikit-learn: machine learning in Python', *Journal of Machine Learning Research*, 12, pp. 2825–2830. | Q3c, baseline |
| NumPy | Harris, C.R. et al. (2020) 'Array programming with NumPy', *Nature*, 585, pp. 357–362. | T2 and Q3c |

### Important notes on Q4 sources

- The brief needs **at least four peer-reviewed sources, including two published in the five years before submission**. Work out that cut-off from your actual submission date. A 2021 paper (A2) may fall outside the window if you submit late in 2026, while A3 and A4 (both 2022) are safer. Check with your lecturer if unsure.
- Journal and conference papers (A2 to A4) count as peer-reviewed. A preprint on arXiv alone does not, so cite the published version.
- Aim for at least one more recent (2022 or later) remote-sensing or image-classification paper that you find yourself on Google Scholar, IEEE Xplore or MDPI, for example by searching 'hybrid CNN transformer remote sensing scene classification' or 'self-supervised remote sensing classification'. Open it and confirm it is real before adding it.
- Do not use a source only because the agent suggested it. Add a source to your list only after you have opened it.

### Add this to the master prompt

```
Referencing rule: cite ONLY sources listed in Section 12 (Tables A and B) of CW2_instructions.md, plus any extra source I explicitly add to that list after verifying it. Do not add other references, do not change authors, years, volumes or pages, and do not attach a claim to a paper unless I have confirmed the paper says it. If a claim needs a source that is not on the list, write [NEEDS SOURCE] instead of citing one. Use Harvard style in the text, for example (Helber et al., 2019).
```

## 13. Writing CW2 so it stands alone (no viva, no code reading)

CW2 is a written report only. The brief does not describe a viva for CW2, so the assessor judges you from the PDF alone. The brief says the report must make its main arguments without the assessor reading your source code, so **everything must be explained inside the report**. (The brief's integrity section still says you remain responsible for explaining your calculations and claims, so keep your own working. If you are unsure whether you could be asked about it, check with your lecturer.)

This section replaces the 'be ready for a viva' idea in Section 10. Treat it as the rule for every stage prompt.

### 13.1 Report structure

| Part | What it must contain |
| --- | --- |
| Title page | Report title, module code NB6057CEM, student ID, CW1 project title ('EuroSAT land use classification with neural networks'), word count (excluding references, equations, tables and appendices), date |
| Q1 | Fundamentals and the numerical example (about 450 words plus calculations) |
| Q2 | Architecture and learning-paradigm comparison (about 750 words plus the matrix) |
| Q3 | Design justification and evidence from your CW1 results (about 700 words) |
| Q4 | Developments, proposed extension and trade-off (about 600 words) |
| AI-use declaration | Short paragraph, matching your AI\_USE\_LOG.md |
| Reference list | Harvard style, alphabetical, every in-text citation listed and vice versa |
| Appendices (optional) | Extra tables or calculations. The assessor must not need them to follow your argument |

Organise the body under the headings Q1 to Q4, with sub-headings (a), (b), (c) and (d) where the question uses them.

### 13.2 What to explain in the text for each question

**Q1.** Define every symbol (x, W, b, v, c, z, h, y-hat, L, eta) before using it. Show each intermediate value, not just final answers, and say in words what each step means. Explain the three factors in the hidden-unit error signal in plain language. Use the check key in Section 5 to confirm your numbers, but write the derivation yourself.

**Q2.** Explain each of the five architectures in one or two sentences before putting it in the matrix, so the matrix is not the only place the reader meets them. After the matrix, write a short paragraph that argues from it (for example, why state in an Elman network is not the same as backpropagation).

**Q3.** The first time you use a term, define it in one sentence and cite a source: macro-F1, early stopping, dropout, batch normalisation, He initialisation, Adam, random seed, ablation, stratified split. Then state your own result with its CW1 figure or table number, for example 'mean macro-F1 of the CNN over three seeds (CW1 Table X)'. Describe what each figure shows in the text; do not rely on the figure alone. Use mean and standard deviation with the number of seeds stated (n = 3).

**Q4.** Summarise each paper's contribution, evidence and limits in your own words. Keep published results and your own proposed benefits clearly separate, for example 'Cong et al. (2022) report...' versus 'I expect... (untested)'.

### 13.3 What must be cited, and where

The brief asks you to cite **datasets, software, reused diagrams and external claims**. Use the reference numbers from Section 12.

| Item | Cite | Where it first appears |
| --- | --- | --- |
| EuroSAT dataset | Helber et al. (2019), A1. Also name the Sentinel-2 / Copernicus source you actually consulted | Q2c or Q3b, first time you mention the data |
| PyTorch | Paszke et al. (2019) | Q3c |
| scikit-learn (baseline) | Pedregosa et al. (2011) | Q3b or Q3c |
| NumPy (T2 implementation) | Harris et al. (2020) | Q1 or Q3c |
| Google Colab and Antigravity | State them as tools in the text. Declare any AI assistance in the AI-use declaration. Cite the Colab page with an access date if your institution's referencing guide asks for software citations | Q3c and declaration |
| HOG features (baseline) | Dalal and Triggs (2005) | Q3 |
| Adam, dropout, batch normalisation, initialisation | Kingma and Ba (2015); Srivastava et al. (2014); Ioffe and Szegedy (2015); He et al. (2015) and Glorot and Bengio (2010) | Q3a |
| Backpropagation, XOR, universal approximation | Rumelhart et al. (1986); Minsky and Papert (1969); Hornik et al. (1989) | Q1a |
| Elman, SOM, RBF, spiking | Elman (1990); Kohonen (1982); Broomhead and Lowe (1988); Maass (1997) | Q2a |
| Spatial dependence in splits | Roberts et al. (2017), A5 | Q3b |
| Q4 developments | Bazi et al. (2021); Fedus et al. (2022); Cong et al. (2022); He et al. (2016); Dosovitskiy et al. (2021) | Q4a |
| Any diagram you did not draw | Caption must say 'Adapted from Author (Year)'. Drawing your own is safer | Wherever used |
| Statements about published results | The paper itself, in the same sentence | Anywhere |
| Statements about your own results | The CW1 figure or table number, not a paper | Anywhere |

**Style rules:** use Harvard consistently, with in-text citations as (Author, Year) and a full alphabetical reference list. Give DOIs where they exist. Cite only sources you have opened. Do not cite a paper for a claim it does not make.

### 13.4 Cross-referencing your CW1 results

The assessor has your CW1 submission, so point to it by number instead of re-explaining it. Before writing, make one table linking each CW2 claim to its CW1 evidence, and ask the agent to keep it up to date.

| CW2 claim (example) | CW1 evidence to cite |
| --- | --- |
| Learning curves show the MLP overfits earlier than the CNN | CW1 learning-curve figure (give its number) |
| Removing dropout changes validation macro-F1 by X | CW1 ablation table (give its number) |
| Gradient check agrees within tolerance | CW1 T2 gradient-check table (give its number) |
| Three seeds vary by SD of X | CW1 results table (give its number) |
| Inference time and parameter counts differ | CW1 T5 comparison table (give its number) |

Fill the right-hand column with the real figure and table numbers from your CW1 technical record, and the real values from your files. Never type a number you cannot find in CW1.

### 13.5 Rules for a self-contained report

1. Do not write 'see the code' or give file names as evidence. Summarise what the code does in words, or in a short appendix table.
2. Define each technical term once, at first use, in one sentence.
3. Number every figure, table and equation, give each a caption with labelled axes and units, and refer to it in the text.
4. Describe the pattern a figure shows in the text (for example 'validation loss rises after epoch N while training loss keeps falling').
5. Give mean and standard deviation with n stated, and keep validation results and final test results clearly separate.
6. State limits openly. Do not claim deployment readiness from one benchmark.
7. Keep to the word budgets. Equations, tables, references and appendices do not count, but the main argument must not depend on them.

### 13.6 Prompt to paste into Antigravity

```
Standalone-report rule for every stage of CW2: the assessor reads only the PDF and will not read my code and there is no viva. So:
- Define every symbol and technical term at first use, in one sentence, with a citation from Section 12 where one exists.
- Cite the EuroSAT dataset, PyTorch, scikit-learn, NumPy, HOG and every external claim; never cite something unlisted. Use (Author, Year) Harvard style and keep the reference list in step with the text.
- Refer to my CW1 results only by their real figure or table number and real value from my files. If a number or figure is missing, write [MISSING] and tell me.
- Do not write 'see the code' or use file names as evidence; describe in words what was done.
- Describe in the text what each figure or table shows.
- Keep a table 'CW2 claim -> CW1 evidence' in CW2_evidence.md and update it as you write.
- Title page must have student ID [I WILL ADD], project title, and word count excluding references, equations, tables and appendices.
Confirm you understand, then continue with the stage I ask for.
```

### 13.7 Final standalone check

- [ ] Someone who has not seen my code could follow every argument.
- [ ] Every term is defined once, and every symbol in Q1 is defined.
- [ ] Every dataset, software package, borrowed diagram and external claim has a citation.
- [ ] Every CW1 number is cited by figure or table number and matches my CW1 submission.
- [ ] The reference list matches the in-text citations exactly.
- [ ] Title page includes student ID, project title and word count.
