import boto3
import uuid

def create_s3_bucket():
    s3_client = boto3.client('s3')
    
    # Generate unique bucket name
    bucket_name = f"my-bucket-{uuid.uuid4().hex[:8]}"
    
    try:
        s3_client.create_bucket(Bucket=bucket_name)
        print(f"Successfully created bucket: {bucket_name}")
        return bucket_name
    except Exception as e:
        print(f"Error creating bucket: {e}")
        return None

if __name__ == "__main__":
    create_s3_bucket()