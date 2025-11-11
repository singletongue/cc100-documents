# cc100-documents

This dataset is a restructured version of the [CC-100](https://huggingface.co/datasets/statmt/cc100) dataset.

In the original dataset, each instance corresponds to a single paragraph (or a document boundary).
In this version, the data has been reformed so that each instance corresponds to a single, complete document.

This document-level structure makes it more convenient for processing using the `map()` and `filter()` methods in the Hugging Face Datasets library.

The dataset is available on [Hugging Face Hub](https://huggingface.co/datasets/singletongue/cc100-documents).

This repository contains the code used to generate the dataset.
For details on the dataset itself, including specifications and usage examples, please refer to the Hugging Face Hub page.

## Dataset creation process

### Download the original datasets

Download the original dataset text files from https://data.statmt.org/cc-100/.

### Set up virtual environment

[uv](https://github.com/astral-sh/uv) (v0.9.7) is used.

```sh
uv sync
```

### Process the dataset and upload to Hugging Face Hub

Example for processing the `ja` (Japanese) file:

```sh
uv run main.py \
--dataset_file ja.txt.xz \
--dataset_repo_id singletongue/cc100-documents \
--dataset_config_name ja \
--output_dir outputs/ja \
--cache_dir cache
```

**Note**: This process will create large directories (tens to hundreds of GB) in both `output_dir` and `cache_dir`.
You can safely delete the contents of `cache_dir` after processing is complete.

The approximate output sizes for major languages are as follows:

|Language|Number of examples|Size |
|:-------|-----------------:|----:|
|ar      |        15,039,879| 29GB|
|de      |        69,023,867| 69GB|
|en      |       247,588,106|311GB|
|es      |        60,542,096| 56GB|
|fr      |        62,112,712| 59GB|
|it      |        24,674,591| 32GB|
|ja      |        65,613,665| 72GB|
|ko      |        35,678,358| 56GB|
|pt      |        38,999,388| 51GB|
|ru      |       123,181,529|285GB|
|zh-Hans |        40,002,855| 49GB|
|zh-Hant |        12,328,227| 17GB|

## License

- Code: [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- Dataset: Please refer to the [dataset page](https://huggingface.co/datasets/singletongue/cc100-documents) on Hugging Face Hub for licensing information.
