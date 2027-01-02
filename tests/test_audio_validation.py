import unittest

from audio_validation import is_mp3_audio


class Mp3ValidationTests(unittest.TestCase):
    def test_accepts_mpeg_frame(self):
        self.assertTrue(is_mp3_audio(b"\xff\xf3\x80\x64" + b"\x00" * 20))

    def test_accepts_id3_tag_followed_by_mpeg_frame(self):
        tag = b"ID3\x04\x00\x00\x00\x00\x00\x00"
        self.assertTrue(is_mp3_audio(tag + b"\xff\xf3\x80\x64" + b"\x00" * 20))

    def test_rejects_html_or_truncated_downloads(self):
        self.assertFalse(is_mp3_audio(b"<html>not an audio file"))
        self.assertFalse(is_mp3_audio(b"\xff\xf3"))

    def test_rejects_reserved_mpeg_header_fields(self):
        self.assertFalse(is_mp3_audio(b"\xff\xfb\x0c\x64" + b"\x00" * 20))


if __name__ == "__main__":
    unittest.main()
