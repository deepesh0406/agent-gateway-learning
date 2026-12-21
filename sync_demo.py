import time


def call_api(url):
    print(f"calling api for image --{url}")
    time.sleep(3)
    print(f"received api response for --{url}")


def download_image(name: str) -> None:
    print(f"starting download")
    call_api(f"images.com/download/{name}")
    print(f"done download ---{name}")


if __name__ == "__main__":
    start = time.time()

    download_image("image-1.jpg")
    download_image("image-2.jpg")

    print("total time taken", time.time() - start)
