# Maintenance fixes

This update contains focused fixes to the existing BookLoop application.

## Changes
- Added a 6 MiB maximum request size in Flask configuration. Listing image files retain their separate 5 MiB limit.
- Updated WTForms select-field declarations and database-driven book choices to use `SelectChoice`, matching the pinned WTForms 3.3.2 API and avoiding legacy tuple choices.
- Added the expected empty-image message to listing details.
- Standardized favorite action labels to `Add to Favorites` and `Remove from Favorites`.
- Updated listing-search tests to assert rendered listing content and card counts rather than depending on obsolete heading markup.
- Added a regression test for oversized requests.

## Validation
- All Python source and test files passed Python AST syntax parsing.
- All 19 Jinja templates passed template parsing.
- The full pytest suite could not be executed in the build environment because Flask is not installed there. Run `python -m pytest -v` inside the project's `.venv` to verify with the project's pinned dependencies.
