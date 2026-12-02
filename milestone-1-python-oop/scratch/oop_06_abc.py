from abc import ABC, abstractmethod

class VideoStorage(ABC):
    @abstractmethod
    def save(self, filename: str, data: bytes) -> str:
        pass

    @abstractmethod
    def url(self, filename: str) -> str:
        pass

class LocalStorage(VideoStorage):
    def save(self, filename: str, data: bytes) -> str:
        # Save the file to local storage
        with open(filename, 'wb') as f:
            f.write(data)
        return filename

    def url(self, filename: str) -> str:
        # Return the local file path as URL
        return f"file://{filename}"

    
def publish(storage: VideoStorage, filename: str, data: bytes) -> str:
    # Save the file using the provided storage
    storage.save(filename, data)
    return storage.url(filename)

storage = LocalStorage()
print(publish(storage, "video.mp4", b"video data"))


class S3Storage(VideoStorage):
    def save(self, filename: str, data: bytes) -> str:
        return filename # predict (i): ei class define-e error?
    
    def url(self, filename: str) -> str:
            # Return the local file path as URL
            return f"file://{filename}"
    
storage2 = S3Storage()
print(publish(storage2, "video2.mp4", b"video data"))