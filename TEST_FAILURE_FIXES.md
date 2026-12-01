# Test failure fixes

This update aligns the visible template copy with the assertions in the existing tests. No tests were removed or weakened, and no backend routes or database models were changed for these copy fixes.

- Login page heading: `Welcome Back`
- Empty book catalogue/search state: `No books found.`
- Exchange form submit button: `Send Exchange Request`
- Empty favorites state: `No favorites found.`
- Empty personal listings state: `You have no listings yet.`

The HTML templates were parsed with Jinja2 after the changes. Run the full pytest suite in the project's `.venv` to verify the application in its normal environment.
