# CHANGELOG

## [0.2.0] - 2026-12-17

## Removed
- Removed self.storage as a data holder: now self.freq is the sole and primary data structure used internally.
- As a consequence, removed self.\_\_getitem\_\_.

### Changed
**Breaking**: Attributes are now copies of the iterable passed into the constructor, so that self.freq is no longer attached to an external variable.

- Changed indentation to 4 spaces, as per PEP 8 standards.
- LinFrame.\_\_len\_\_ now returns self.size.

## Fixed
- LinFrame.mode() now returns a list of all elements with maximum frequency, allowing for multimodal distributions.
- LinFrame.reps() now returns 0 for keys not in self.freq (used to crash with KeyError before)

## Added
- Raise ValueError when the iterable passed in is empty
- Raise ValueError when any of the frequencies are negative, and removes keys whose frequencies are zero, for cleanliness.
- Added LinFrame.__str__ - prints out self.freq
- self.size is precomputed during initialization, and returned when len(LinFrame) is called.