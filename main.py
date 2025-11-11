# Copyright 2025 Masatoshi Suzuki (@singletongue)
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
import argparse
import lzma
from typing import Iterator

from datasets import Dataset, config
from loguru import logger


config.MAX_ROW_GROUP_SIZE = "50MB"


def generate_examples(dataset_file: str) -> Iterator[dict[str, int | str]]:
    with lzma.open(dataset_file, "rt") as f:
        idx = 0
        start_ln = 1
        text = ""

        for ln, line in enumerate(f, start=1):
            if line == "\n":
                yield {"idx": idx, "start_ln": start_ln, "text": text}

                idx += 1
                start_ln = ln + 1
                text = ""
            else:
                text += line

        assert text == ""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset_file", type=str, required=True)
    parser.add_argument("--dataset_repo_id", type=str)
    parser.add_argument("--dataset_config_name", type=str)
    parser.add_argument("--private", action="store_true")
    parser.add_argument("--output_dir", type=str)
    parser.add_argument("--cache_dir", type=str)
    args = parser.parse_args()

    logger.info("Processing dataset file: {}", args.dataset_file)
    dataset: Dataset = Dataset.from_generator(
        generate_examples,
        cache_dir=args.cache_dir,
        gen_kwargs={"dataset_file": args.dataset_file},
    )
    logger.info("Finished processing dataset")
    logger.info("Number of examples: {}", len(dataset))

    if args.dataset_repo_id is not None:
        if args.dataset_config_name is not None:
            logger.info("Pushing dataset to {} (config={})", args.dataset_repo_id, args.dataset_config_name)
        else:
            logger.info("Pushing dataset to {}", args.dataset_repo_id)

        dataset.push_to_hub(args.dataset_repo_id, config_name=args.dataset_config_name, private=args.private)
        logger.info("Finished pushing dataset")

    if args.output_dir is not None:
        logger.info("Saving dataset to disk: {}", args.output_dir)
        dataset.save_to_disk(args.output_dir)
        logger.info("Finished saving dataset")


if __name__ == "__main__":
    main()
