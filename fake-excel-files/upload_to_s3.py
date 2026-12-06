import boto3


def upload_to_s3(filepath):
    s3_object = boto3.client('s3')

    s3_object.upload_file(
        Filename=filepath,
        Bucket="excel-github-project-automation-810249679153-us-east-2-an",
        Key=f"excel/{filepath.split('/')[-1]}"
    )