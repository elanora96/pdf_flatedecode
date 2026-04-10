import re
import zlib

PDF_PATH = "a.pdf"
# Mac OS 9 default encoding
PDF_ENCODING = "mac_roman"


def kinda_readable_string(stream: object):
    return f"""===BEGIN STREAM===\n
{stream}
\n===END STREAM==="""


def get_streams():
    with open(PDF_PATH, "rb") as pdf_file_object:
        pdf_bytes = pdf_file_object.read()
        # Regex captures data in FlateDecode streams
        stream_regex_pattern = re.compile(
            rb".*?FlateDecode.*?stream(.*?)endstream",
            # DOTALL flag lets "." capture newlines
            re.DOTALL,
        )

        # .findall returns list[any], type explicitly
        matches: list[bytes] = stream_regex_pattern.findall(pdf_bytes)

        decoded_streams = [
            # First strip and then decompress binary
            zlib.decompress(s.strip(b"\r\n"))
            # Then decode to a string
            .decode(PDF_ENCODING)
            for s in matches
        ]

        for dstream in decoded_streams:
            print(kinda_readable_string(dstream))


if __name__ == "__main__":
    get_streams()
