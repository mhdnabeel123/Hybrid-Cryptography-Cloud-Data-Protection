import boto3
import argparse

def upload_files(bucket, files, prefix=""):
    s3 = boto3.client("s3")
    for f in files:
        key = prefix + f
        print(f"Uploading {f} to s3://{bucket}/{key}")
        s3.upload_file(f, bucket, key)
    print("Upload(s) done.")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("bucket")
    p.add_argument("files", nargs="+")
    p.add_argument("--prefix", default="")
    args = p.parse_args()
    upload_files(args.bucket, args.files, args.prefix)
