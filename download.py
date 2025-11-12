import boto3
import argparse

def download_files(bucket, keys):
    s3 = boto3.client("s3")
    for key in keys:
        local = key.split("/")[-1]
        print(f"Downloading s3://{bucket}/{key} -> {local}")
        s3.download_file(bucket, key, local)
    print("Download(s) done.")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("bucket")
    p.add_argument("keys", nargs="+")
    args = p.parse_args()
    download_files(args.bucket, args.keys)
