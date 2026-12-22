"""Optional network audit of public tabular metadata. Persist aggregate counts only."""

import csv
import hashlib
import io
import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path
from urllib.request import urlopen

ROOT = "https://isic-archive.s3.amazonaws.com/challenges/"
FILES = {
    "2016-train": "2016/ISBI2016_ISIC_Part3_Training_GroundTruth.csv",
    "2016-test": "2016/ISBI2016_ISIC_Part3_Test_GroundTruth.csv",
    "2017-train": "2017/ISIC-2017_Training_Part3_GroundTruth.csv",
    "2017-validation": "2017/ISIC-2017_Validation_Part3_GroundTruth.csv",
    "2017-test": "2017/ISIC-2017_Test_v2_Part3_GroundTruth.csv",
    "2018-train": "2018/ISIC2018_Task3_Training_LesionGroupings.csv",
    "2018-test": "2018/ISIC2018_Task3_Test_Supplement.csv",
    "2019-train": "2019/ISIC_2019_Training_GroundTruth.csv",
    "2019-test": "2019/ISIC_2019_Test_GroundTruth.csv",
    "2020-train": "2020/ISIC_2020_Training_GroundTruth.csv",
    "2020-test": "2020/ISIC_2020_Test_Metadata.csv",
}


def collect(key):
    url = ROOT + FILES[key]
    with urlopen(url, timeout=45) as f:
        raw = f.read(12_000_000)
    records = list(csv.reader(io.StringIO(raw.decode("utf-8-sig"))))
    ids = [
        x[0].strip()
        for x in records
        if x and re.fullmatch(r"ISIC_\d+(?:_downsampled)?", x[0].strip())
    ]
    if (
        len(ids)
        != dict(
            zip(
                FILES,
                [900, 379, 2000, 150, 600, 10015, 1512, 25331, 8238, 33126, 10982],
            )
        )[key]
    ):
        raise ValueError(key)
    extra = {}
    if key == "2018-train":
        assert records[0][1] == "lesion_id"
        extra["distinct_lesion_ids"] = len({x[1] for x in records[1:] if x[1]})
    return (
        dict(
            **extra,
            url=url,
            sha256=hashlib.sha256(raw).hexdigest(),
            rows=len(ids),
            distinct=len(set(ids)),
        ),
        set(ids),
    )


def main():
    data = {}
    pools = {}
    with ThreadPoolExecutor(5) as workers:
        jobs = {k: workers.submit(collect, k) for k in FILES}
        for k, j in jobs.items():
            try:
                data[k], pools[k] = j.result()
            except Exception as e:
                print(k, e)
    norm = {k: {x.removesuffix("_downsampled") for x in v} for k, v in pools.items()}
    pairs = [
        dict(
            left=a,
            right=b,
            common=len(pools[a] & pools[b]),
            normalized=len(norm[a] & norm[b]),
        )
        for a, b in combinations(pools, 2)
    ]
    result = dict(manifests=data, intersections=pairs)
    print({k: v["distinct"] for k, v in data.items()})
    print([x for x in pairs if x["common"]])
    if len(data) != len(FILES):
        raise RuntimeError("Incomplete audit. Existing snapshot unchanged.")
    Path("data/verified/isic_overlap.json").write_bytes(
        (json.dumps(result, indent=2) + "\n").encode()
    )


if __name__ == "__main__":
    main()
