"""
MinIO S3-compatible storage
"""
from datetime import timedelta
from minio import Minio
from minio.error import S3Error
from typing import Optional
from io import BytesIO
from app.core.config import settings
from app.core.logger import logger


class StorageClient:
    """MinIO storage client wrapper"""
    
    def __init__(self):
        """Initialize MinIO client"""
        self.client = Minio(
            settings.MINIO_ENDPOINT,
            access_key=settings.MINIO_ROOT_USER,
            secret_key=settings.MINIO_ROOT_PASSWORD,
            secure=False
        )
        self.bucket_name = settings.MINIO_BUCKET_NAME
        self._bucket_ensured = False
    
    def _ensure_bucket_exists(self):
        """Ensure bucket exists"""
        if self._bucket_ensured:
            return
        try:
            if not self.client.bucket_exists(self.bucket_name):
                self.client.make_bucket(self.bucket_name)
                logger.info(f"Created bucket: {self.bucket_name}")
            self._bucket_ensured = True
        except Exception as e:
            logger.error(f"MinIO bucket check/creation error: {e}")
            # We don't set _bucket_ensured to True here so it retries later
    
    def upload_file(self, file_name: str, file_path: str, content_type: str = "application/octet-stream") -> bool:
        """Upload file to MinIO"""
        self._ensure_bucket_exists()
        try:
            self.client.fput_object(self.bucket_name, file_name, file_path, content_type)
            logger.info(f"Uploaded file: {file_name}")
            return True
        except S3Error as e:
            logger.error(f"MinIO upload error: {e}")
            return False
    
    def upload_object(self, object_name: str, data: BytesIO, length: int, content_type: str = "application/octet-stream") -> bool:
        """Upload object to MinIO"""
        self._ensure_bucket_exists()
        try:
            self.client.put_object(self.bucket_name, object_name, data, length, content_type)
            logger.info(f"Uploaded object: {object_name}")
            return True
        except S3Error as e:
            logger.error(f"MinIO upload error: {e}")
            return False
    
    def download_file(self, file_name: str, file_path: str) -> bool:
        """Download file from MinIO"""
        self._ensure_bucket_exists()
        try:
            self.client.fget_object(self.bucket_name, file_name, file_path)
            logger.info(f"Downloaded file: {file_name}")
            return True
        except S3Error as e:
            logger.error(f"MinIO download error: {e}")
            return False
    
    def get_file_url(self, file_name: str, expiry: int = 604800) -> Optional[str]:
        """Get presigned URL for file"""
        self._ensure_bucket_exists()
        try:
            url = self.client.get_presigned_download_url(self.bucket_name, file_name, expires=timedelta(seconds=expiry))
            return url
        except S3Error as e:
            logger.error(f"MinIO URL error: {e}")
            return None
    
    def delete_file(self, file_name: str) -> bool:
        """Delete file from MinIO"""
        self._ensure_bucket_exists()
        try:
            self.client.remove_object(self.bucket_name, file_name)
            logger.info(f"Deleted file: {file_name}")
            return True
        except S3Error as e:
            logger.error(f"MinIO delete error: {e}")
            return False


# Global storage instance
storage_client = StorageClient()
