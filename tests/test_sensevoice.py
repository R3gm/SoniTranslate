import os
import unittest
from unittest.mock import patch

from soni_translate.sensevoice import _transcript, transcribe_sensevoice


class SenseVoiceTest(unittest.TestCase):
    def setUp(self):
        self.result = {
            "text": "<|zh|><|NEUTRAL|>你好 <|yue|>早晨",
            "sentence_info": [
                {"start": 210, "end": 1250, "text": "<|zh|>你好"},
                {"start": 3100, "end": 4200, "text": " 早晨 "},
            ],
        }

    def test_segment_times_preserve_silence_and_clip_to_audio(self):
        self.assertEqual(
            _transcript(self.result, None, 4),
            {
                "language": "zh",
                "segments": [
                    {"start": 0.21, "end": 1.25, "text": "你好"},
                    {"start": 3.1, "end": 4, "text": "早晨"},
                ],
            },
        )

    def test_language_choice(self):
        for tag, code in {"yue": "zh", "en": "en", "ja": "ja", "ko": "ko"}.items():
            self.result["text"] = f"<|{tag}|>"
            self.assertEqual(_transcript(self.result, None, 5)["language"], code)
        self.result["text"] = "<|en|><|ja|><|ja|>"
        self.assertEqual(_transcript(self.result, None, 5)["language"], "ja")
        self.assertEqual(_transcript(self.result, "zh-TW", 5)["language"], "zh-TW")

    def test_missing_tags_and_times(self):
        self.result["text"] = "hello"
        with self.assertRaisesRegex(ValueError, "manually"):
            _transcript(self.result, None, 5)
        with self.assertRaisesRegex(ValueError, "timestamps"):
            _transcript({"text": "hello"}, "en", 5)

    def test_no_active_speech(self):
        for result in ({}, {"sentence_info": [{"start": 0, "end": 99, "text": "<|BGM|>"}]}):
            with self.assertRaisesRegex(ValueError, "No active speech"):
                _transcript(result, None, 5)

    def test_empty_audio_before_loading_the_worker(self):
        with self.assertRaisesRegex(ValueError, "No active speech"):
            transcribe_sensevoice([], None, True, 15)

    @patch.dict(os.environ, {}, clear=True)
    @patch("soni_translate.sensevoice.find_spec", return_value=None)
    def test_setup_errors_before_starting_a_model(self, _):
        with self.assertRaisesRegex(ValueError, "Whisper"):
            transcribe_sensevoice([0], "fr", True, 15)
        with self.assertRaisesRegex(RuntimeError, "SONITR_FUNASR_PYTHON"):
            transcribe_sensevoice([0], "en", True, 15)
