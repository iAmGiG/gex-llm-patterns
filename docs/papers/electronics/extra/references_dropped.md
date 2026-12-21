# References: dropped works and the reasons for keeping works older than 2015 (Paper A, issue #318, part A2)

Rule 4 of issue #318: at most 40 works (45 with a written reason); a work older than 2015 only if it is pivotal, with a one-line reason;
each work cited once. Decision of the owner (2026-12-21): older works stay where they carry the motivation or define a method.
Before: 41 cited works, 13 older than 2015. After: 36 cited works, 11 older than 2015.

## Older than 2015 and kept

| Key | Year | Why it stays |
|---|---|---|
| `frey1997feedback` | 1997 | hedging feedback on the volatility of the underlying: the mechanism that a GEX figure assumes |
| `ni2005stock` | 2005 | measured price effects of option hedging on the underlying: the empirical ground for reading GEX at all |
| `garleanu2009demand` | 2009 | end-user demand moves option prices: dealers hold net option positions, the premise of GEX |
| `hamilton1989new` | 1989 | the original regime-switching model, against which the label of this paper is set apart |
| `cronbach1955construct` | 1955 | construct validity, the frame of the paper's argument about inputs |
| `black1973pricing` | 1973 | the source of the gamma of the Black-Scholes-gamma series (method source) |
| `mcnemar1947note` | 1947 | the exact paired test used in Methods (method source) |
| `cohen1960coefficient` | 1960 | Cohen's kappa, the agreement statistic used in Methods (method source) |
| `kunsch1989jackknife` | 1989 | the moving-block bootstrap used in Methods (method source) |
| `newcombe1998interval` | 1998 | the interval for a difference of proportions used in Methods (method source) |
| `brown2001interval` | 2001 | the Wilson interval used in Methods (method source) |

## Dropped or removed (the entries as they were in `latex/references.bib`)

### `grossman1988liquidity`

dropped: general background on market making (rule 4, older than 2015 and not needed for the argument).

```bibtex
@article{grossman1988liquidity,
  author = {Grossman, Sanford J. and Miller, Merton H.},
  title = {Liquidity and Market Structure},
  journal = {Journal of Finance},
  year = {1988},
  volume = {43},
  number = {3},
  pages = {617--633},
  doi = {10.1111/j.1540-6261.1988.tb04594.x}
}
```

### `ang2002regime`

dropped: a second regime-switching application next to Hamilton (1989) and Nystrup et al.; not pivotal (rule 4).

```bibtex
@article{ang2002regime,
  author = {Ang, Andrew and Bekaert, Geert},
  title = {International Asset Allocation with Regime Shifts},
  journal = {Review of Financial Studies},
  year = {2002},
  volume = {15},
  number = {4},
  pages = {1137--1187},
  doi = {10.1093/rfs/15.4.1137}
}
```

### `wei2022chain`

dropped: generic chain-of-thought prompting; the paper does not rely on it.

```bibtex
@article{wei2022chain,
  author = {Wei, Jason and Wang, Xuezhi and Schuurmans, Dale and Bosma, Maarten and Ichter, Brian and Xia, Fei and Chi, Ed and Le, Quoc and Zhou, Denny},
  title = {Chain-of-Thought Prompting Elicits Reasoning in Large Language Models},
  journal = {Advances in Neural Information Processing Systems},
  year = {2022},
  volume = {35},
  pages = {24824--24837}
}
```

### `kojima2022large`

dropped: generic zero-shot reasoning; the paper does not rely on it.

```bibtex
@article{kojima2022large,
  author = {Kojima, Takeshi and Gu, Shixiang Shane and Reid, Machel and Matsuo, Yutaka and Iwasawa, Yusuke},
  title = {Large Language Models are Zero-Shot Reasoners},
  journal = {Advances in Neural Information Processing Systems},
  year = {2022},
  volume = {35},
  pages = {22199--22213}
}
```

### `cboe2025spx0dte`

dropped: duplicates the 0DTE growth that the Cboe 2024 source already supports.

```bibtex
@misc{cboe2025spx0dte,
  author = {{CBOE Global Markets}},
  title = {{SPX} 0{DTE} Options Jump to Record 62\% Share in August},
  year = {2025},
  howpublished = {CBOE Insights},
  url = {https://www.cboe.com/insights/posts/spx-0-dte-options-jump-to-record-62-share-in-august/}
}
```

### `openai2025gptoss`

removed from Paper A's bibliography: not cited here; Paper B's bibliography holds the same entry.

```bibtex
@misc{openai2025gptoss,
  author       = {{OpenAI}},
  title        = {gpt-oss-120b \& gpt-oss-20b Model Card},
  year         = {2025},
  howpublished = {arXiv preprint arXiv:2508.10925},
  url          = {https://arxiv.org/abs/2508.10925}
}
```

### `grattafiori2024llama3`

removed from Paper A's bibliography: not cited here; Paper B's bibliography holds the same entry.

```bibtex
@misc{grattafiori2024llama3,
  author       = {Grattafiori, Aaron and Dubey, Abhimanyu and Jauhri, Abhinav and others},
  title        = {The {Llama} 3 Herd of Models},
  year         = {2024},
  howpublished = {arXiv preprint arXiv:2407.21783},
  doi          = {10.48550/arXiv.2407.21783},
  url          = {https://arxiv.org/abs/2407.21783}
}
```

### `yang2025qwen3`

removed from Paper A's bibliography: not cited here; Paper B's bibliography holds the same entry.

```bibtex
@misc{yang2025qwen3,
  author       = {Yang, An and Li, Anfeng and Yang, Baosong and others},
  title        = {{Qwen3} Technical Report},
  year         = {2025},
  howpublished = {arXiv preprint arXiv:2505.09388},
  doi          = {10.48550/arXiv.2505.09388},
  url          = {https://arxiv.org/abs/2505.09388}
}
```

### `kwon2023vllm`

removed from Paper A's bibliography: not cited here; Paper B's bibliography holds the same entry.

```bibtex
@inproceedings{kwon2023vllm,
  author    = {Kwon, Woosuk and Li, Zhuohan and Zhuang, Siyuan and Sheng, Ying and Zheng, Lianmin and Yu, Cody Hao and Gonzalez, Joseph E. and Zhang, Hao and Stoica, Ion},
  title     = {Efficient Memory Management for Large Language Model Serving with {PagedAttention}},
  booktitle = {Proceedings of the 29th Symposium on Operating Systems Principles (SOSP '23)},
  year      = {2023},
  pages     = {611--626},
  publisher = {ACM},
  address   = {Koblenz, Germany},
  doi       = {10.1145/3600006.3613165}
}
```
