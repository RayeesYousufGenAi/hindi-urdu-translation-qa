# Interview Preparation — `hindi-urdu-translation-qa`

- **Category:** Multilingual AI and Linguistics
- **Target Role:** Hindi/Urdu Language Expert
- **Problem Solved:** Verifies that numeric values from English source text are preserved in Hindi/Urdu translations alongside target script and length-ratio bounds.
- **Testing Strategy:** Deterministic offline tests (`1/1` passing via `PYTHONPATH=src python3 -m unittest discover -s tests -v`).
- **Security & Privacy:** No hardcoded credentials; operates on synthetic or isolated test fixtures.
